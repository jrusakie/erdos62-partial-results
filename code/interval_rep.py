"""Exact test of a necessary condition for membership in G^{2,0110} (proof.md, Lemma C.5).

By Lemmas C.1 and C.4, every graph F in G^{2,0110} has an orientation and real intervals
J(v) = [l_v, r_v], l_v < r_v, such that
  (a) for every arc u -> v:  l_u < l_v  and  r_v < r_u      (strict nesting, Lemma C.1(1));
  (b) two distinct out-neighbours of the same vertex have disjoint intervals   (Lemma C.4).
Call such a graph "nest-representable".  (a) and (b) force the orientation to be a multitree.

Exact decision procedure.  For a fixed orientation, every pair {w1, w2} of out-neighbours of a common
vertex must satisfy  r_w1 < l_w2  or  r_w2 < l_w1.  Once one alternative is chosen for every such pair,
all constraints are strict inequalities between the 2n endpoint variables, and such a system has a real
solution iff the digraph "x < y" is acyclic.  The script tries all orientations and, for each, searches the
alternatives by backtracking on the transitive closure (bitsets).

Usage:
  interval_rep.py test "0-1,1-2,..."      decide one graph (edge list); prints a witness if representable
  interval_rep.py check8                   decide all 84 special graphs on 8 vertices of special8.py
  interval_rep.py linedigraph SEED         Lemma C.5 on a random structure of K^{2,0110}: build L(D_H)
                                           with the representation of the proof, and verify it
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])


def representation(n, arcs):
    """Return a list of 2n integer endpoints (l_v at 2v, r_v at 2v+1) or None."""
    N = 2 * n
    out = [[] for _ in range(n)]
    for u, v in arcs:
        out[u].append(v)
    base = [(2 * v, 2 * v + 1) for v in range(n)]
    for u, v in arcs:
        base.append((2 * u, 2 * v))          # l_u < l_v
        base.append((2 * v + 1, 2 * u + 1))  # r_v < r_u
    pairs = [(w1, w2) for u in range(n) for w1, w2 in itertools.combinations(out[u], 2)]
    reach = [1 << x for x in range(N)]       # reach[x]: set of y with x <= y (reflexive closure)

    def add(reach, x, y):
        """Add x < y; return new closure or None if it creates a cycle."""
        if (reach[y] >> x) & 1:
            return None
        new = reach[:]
        ry = reach[y]
        for z in range(N):
            if (reach[z] >> x) & 1:
                new[z] |= ry
        return new

    for x, y in base:
        reach = add(reach, x, y)
        if reach is None:
            return None

    def solve(reach, k):
        if k == len(pairs):
            return reach
        w1, w2 = pairs[k]
        a = (2 * w1 + 1, 2 * w2)   # r_w1 < l_w2
        b = (2 * w2 + 1, 2 * w1)   # r_w2 < l_w1
        for x, y in (a, b):
            if (reach[x] >> y) & 1:          # already implied
                return solve(reach, k + 1)
        for x, y in (a, b):
            r2 = add(reach, x, y)
            if r2 is not None:
                res = solve(r2, k + 1)
                if res is not None:
                    return res
        return None

    res = solve(reach, 0)
    if res is None:
        return None
    # numbering along a linear extension: value = number of strict predecessors
    val = [sum(1 for z in range(N) if z != x and (res[z] >> x) & 1) for x in range(N)]
    return val


def verify(n, arcs, val):
    """Independent check of a witness."""
    l = [val[2 * v] for v in range(n)]
    r = [val[2 * v + 1] for v in range(n)]
    if any(l[v] >= r[v] for v in range(n)):
        return False
    out = [[] for _ in range(n)]
    for u, v in arcs:
        if not (l[u] < l[v] and r[v] < r[u]):
            return False
        out[u].append(v)
    for u in range(n):
        for a, b in itertools.combinations(out[u], 2):
            if not (r[a] < l[b] or r[b] < l[a]):
                return False
    return True


def nest_representable(n, edges):
    for bits in range(1 << len(edges)):
        arcs = [(u, v) if (bits >> i) & 1 else (v, u) for i, (u, v) in enumerate(edges)]
        val = representation(n, arcs)
        if val is not None:
            assert verify(n, arcs, val)
            return arcs, val
    return None


def main():
    mode = sys.argv[1]
    if mode == 'test':
        edges = [tuple(map(int, s.split('-'))) for s in sys.argv[2].split(',')]
        n = 1 + max(max(e) for e in edges)
        res = nest_representable(n, edges)
        print('nest-representable:', res is not None)
        if res:
            arcs, val = res
            print('arcs', arcs)
            print('intervals', [(val[2 * v], val[2 * v + 1]) for v in range(n)])
    elif mode == 'linedigraph':
        line_digraph_demo(int(sys.argv[2]))
    elif mode == 'check8':
        from special8 import triangle_free_8
        from special_small import special
        cand = triangle_free_8()
        T = [H for H in cand if special(H)]
        print('special graphs on 8 vertices (connected, non-bipartite):', len(T))
        bad = []
        for i, H in enumerate(T):
            H = nx_int(H)
            res = nest_representable(8, list(H.edges()))
            if res is None:
                bad.append(i)
                print('NOT nest-representable: #%d' % i, sorted(H.edges()), flush=True)
        print('nest-representable: %d of %d' % (len(T) - len(bad), len(T)))


def line_digraph_demo(seed, size=60):
    """Lemma C.5 on one random structure H of K^{2,0110}: (1) the orientation of Lemma C.1 with
    J(v) = [h_1(v), v] satisfies (a), (b); (2) L(D_H) with the intervals J((a,b)) = J(b) of the proof
    satisfies (a), (b), and so does the perturbed version with distinct right endpoints; (3) L(D_H) maps
    injectively and edge-preservingly into Sh_2(|U|)."""
    import random
    from fractions import Fraction
    from kne import base, edgeless, oneedge
    rng = random.Random(seed)
    S = base(2)
    while len(S[1]) < size:
        m, tup, edges = S
        S = oneedge(S, rng.choice(sorted(tup)), '0110') if rng.random() < 0.7 else edgeless(S, rng.randrange(m))
    m, tup, edges = S
    verts = sorted(tup)
    idx = {v: i for i, v in enumerate(verts)}
    arcs = []
    for u, v in edges:                     # orient from smaller h_1 to larger h_1
        a, b = (u, v) if tup[u][0] < tup[v][0] else (v, u)
        arcs.append((idx[a], idx[b]))
    n = len(verts)
    val = []
    for v in verts:
        val += [tup[v][0], v]
    print('structure: %d points, %d vertices, %d edges; (a),(b) hold for J(v)=[h_1(v),v]: %s'
          % (m, n, len(arcs), verify(n, arcs, val)))
    L = list(arcs)
    lid = {a: i for i, a in enumerate(L)}
    larcs = [(lid[(a, b)], lid[(b, c)]) for (a, b) in L for (b2, c) in L if b2 == b]
    plain = []                       # J((a,b)) = J(b)
    for a, b in L:
        plain += [val[2 * b], val[2 * b + 1]]
    # perturbed version [l_b - eps_a, r_b + eps_a], eps_a distinct and < 1/2 (endpoints are integers)
    eps = [Fraction(i + 1, 2 * (n + 1)) for i in range(n)]
    pert = []
    for a, b in L:
        pert += [val[2 * b] - eps[a], val[2 * b + 1] + eps[a]]
    print('L(D_H): %d vertices, %d arcs; (a),(b) hold for J((a,b)) = J(b): %s; and for the perturbed intervals: %s'
          % (len(L), len(larcs), verify(len(L), larcs, plain), verify(len(L), larcs, pert)))
    # topological numbering of D_H (positions decrease along arcs, Lemma C.1(1)): tau(v) = -point
    tau = {i: -verts[i] for i in range(n)}
    image = [(tau[a], tau[b]) for a, b in L]
    ok = all(x < y for x, y in image) and len(set(image)) == len(image) and \
        all(image[i][1] == image[j][0] for i, j in larcs)
    print('L(D_H) -> Sh_2: injective, edge-preserving map (a,b) -> (tau a, tau b): %s' % ok)


def nx_int(H):
    import networkx as nx
    return nx.convert_node_labels_to_integers(H)


if __name__ == '__main__':
    main()
