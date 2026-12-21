"""Edges that lie in every 4-chromatic subgraph of Sh_2(N) (proof.md, Theorem G).

An edge e of Sh_2(N) lies in every 4-chromatic subgraph iff Sh_2(N) - e is 3-colourable: a subgraph
without e is a subgraph of Sh_2(N) - e, and Sh_2(N) - e is itself a subgraph without e.

Modes:
  find N OUT.json   for every edge e, a proper 3-colouring of Sh_2(N) - e if there is one (SAT); the edges
                    with a colouring are the forced ones, and the colourings are stored as certificates
  check IN.json     verify every stored colouring (proper on Sh_2(N) - e, with e monochromatic), print the
                    graph K of the forced edges, and check that K contains #65 (through a stored map) and
                    the graph L of Theorem G; no solver is used. L is also printed with integer labels,
                    for rep5.py graph and rules.py graph
  verify FILE.json  re-check a stored graph (JSON with 'N' and 'edges', vertices written 'a,b'): subgraph of
                    Sh_2(N), not 3-colourable, minimum degree, and whether it contains #65, #58 or L
  avoid N           is there a 4-chromatic subgraph of Sh_2(N), of minimum degree >= 3, that contains no copy
                    of #65, #58 or L?  SAT with one clause per copy and a loop over 3-colourings, as in
                    rep5.py shift (proof.md, Section 8: the proof of Theorem G does not carry over to N = 10)

Vertices of Sh_2(N) are pairs (a, b), 0 <= a < b < N; edges join (a, b) and (b, c) for a < b < c.
"""
import sys, json, itertools
from pysat.solvers import Cadical153

N65 = [(0, 1), (0, 4), (0, 7), (1, 2), (2, 3), (2, 5), (3, 7), (4, 5), (5, 6), (6, 7)]
# an embedding of #65 into Sh_2(9): vertex i of #65 -> pair
EMB65 = {0: (0, 1), 1: (1, 4), 2: (4, 5), 3: (3, 4), 4: (1, 5), 5: (5, 6), 6: (3, 5), 7: (1, 3)}
# the graph L of Theorem G (11 vertices, 16 edges), as edges of Sh_2(9)
L_EDGES = [((1, 3), (3, 4)), ((1, 3), (3, 5)), ((2, 3), (3, 4)), ((2, 3), (3, 5)), ((2, 3), (3, 7)),
           ((2, 4), (4, 5)), ((2, 4), (4, 7)), ((3, 4), (4, 5)), ((3, 4), (4, 7)), ((3, 5), (5, 6)),
           ((3, 5), (5, 7)), ((3, 7), (7, 8)), ((4, 5), (5, 6)), ((4, 5), (5, 7)), ((4, 7), (7, 8)),
           ((5, 7), (7, 8))]


def shift(N):
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    return V, E


def colour(V, E):
    idx = {v: i for i, v in enumerate(V)}
    lit = lambda v, c: 3 * idx[v] + c + 1
    s = Cadical153()
    for v in V: s.add_clause([lit(v, c) for c in range(3)])
    for (u, w) in E:
        for c in range(3): s.add_clause([-lit(u, c), -lit(w, c)])
    if not s.solve(): return None
    m = set(l for l in s.get_model() if l > 0)
    return {v: next(c for c in range(3) if lit(v, c) in m) for v in V}


def key(v): return '%d,%d' % v
def unkey(s): return tuple(map(int, s.split(',')))


def find(N, out):
    V, E = shift(N)
    forced = []
    for e in E:
        c = colour(V, [f for f in E if f != e])
        if c is not None:
            forced.append({'edge': [key(e[0]), key(e[1])], 'colouring': {key(v): c[v] for v in V}})
    print(f'Sh_2({N}): {len(V)} vertices, {len(E)} edges; forced edges (Sh_2(N) - e is 3-colourable): '
          f'{len(forced)}; for the other {len(E) - len(forced)} edges Sh_2(N) - e is not 3-colourable (SAT)')
    json.dump({'N': N, 'forced': forced}, open(out, 'w'), indent=0)


def check(path):
    D = json.load(open(path)); N = D['N']
    V, E = shift(N); Es = set(E)
    K = []
    for item in D['forced']:
        e = tuple(unkey(x) for x in item['edge'])
        c = {unkey(k): v for k, v in item['colouring'].items()}
        assert e in Es and set(c) == set(V) and set(c.values()) <= {0, 1, 2}
        mono = [f for f in E if c[f[0]] == c[f[1]]]
        assert mono == [e], (e, mono)
        K.append(e)
    KV = sorted(set(v for e in K for v in e))
    print(f'{len(K)} stored colourings verified: each is proper on Sh_2({N}) minus its edge, and that edge is '
          f'monochromatic; the forced graph K has {len(KV)} vertices and {len(K)} edges')
    print('K:', ' '.join('%d%d-%d%d' % (u + w) for (u, w) in sorted(K)))
    Ks = set(K)
    if N == 9:
        img = [tuple(sorted((EMB65[i], EMB65[j]))) for (i, j) in N65]
        ok65 = len(set(EMB65.values())) == 8 and all(e in Ks for e in img)
        okL = all(e in Ks for e in L_EDGES)
        print('#65 embeds in K by the stored map:', ok65)
        print('L (%d vertices, %d edges) is a subgraph of K:' % (len(set(v for e in L_EDGES for v in e)),
                                                              len(L_EDGES)), okL)
        LV = sorted(set(v for e in L_EDGES for v in e))
        lab = {v: i for i, v in enumerate(LV)}
        print('L with its vertices numbered in this order', ' '.join('%d%d' % v for v in LV) + ':',
              ','.join('%d-%d' % tuple(sorted((lab[u], lab[w]))) for (u, w) in L_EDGES))


N58 = [(0, 5), (0, 7), (1, 2), (1, 7), (2, 3), (2, 5), (3, 6), (3, 7), (4, 5), (4, 7), (5, 6)]


def avoid(N, mindeg=3):
    import time
    import networkx as nx
    from networkx.algorithms import isomorphism
    from pysat.card import CardEnc, EncType
    from pysat.formula import IDPool
    t0 = time.time()
    V, E = shift(N); G = nx.Graph(E)
    pool = IDPool(); y = {e: pool.id(('y', e)) for e in E}; cl = []
    for name, pat in (('#65', N65), ('#58', N58), ('L', L_EDGES)):
        P = nx.Graph(pat); copies = set()
        for m in isomorphism.GraphMatcher(G, P).subgraph_monomorphisms_iter():
            inv = {b: a for a, b in m.items()}
            copies.add(frozenset(tuple(sorted((inv[u], inv[w]))) for (u, w) in P.edges()))
        print(f'copies of {name} in Sh_2({N}): {len(copies)}', flush=True)
        for c in copies: cl.append([-y[e] for e in c])
    used = {v: pool.id(('u', v)) for v in V}; inc = {v: [] for v in V}
    for e in E:
        for v in e: inc[v].append(y[e]); cl.append([-y[e], used[v]])
    for v in V:
        if len(inc[v]) < mindeg: cl.append([-used[v]]); continue
        for c in CardEnc.atleast(lits=inc[v], bound=mindeg, vpool=pool, encoding=EncType.seqcounter).clauses:
            cl.append([-used[v]] + c)
    S = Cadical153(bootstrap_with=cl)
    nbr = {v: [] for v in V}
    for (u, w) in E: nbr[u].append(w); nbr[w].append(u)
    it = 0
    while True:
        if not S.solve():
            print(f'UNSAT after {it} colourings: every 4-chromatic subgraph of Sh_2({N}) contains #65, #58 or L',
                  round(time.time() - t0), 's'); return
        model = set(l for l in S.get_model() if l > 0)
        F = [e for e in E if y[e] in model]
        FV = sorted(set(v for e in F for v in e))
        c = colour(FV, F)
        if c is None:
            print(f'FOUND after {it} colourings: a 4-chromatic subgraph of Sh_2({N}) with {len(FV)} vertices and '
                  f'{len(F)} edges, minimum degree >= {mindeg}, containing no copy of #65, #58 or L',
                  round(time.time() - t0), 's')
            print('EDGES', ' '.join('%d%d-%d%d' % (u + w) for (u, w) in F))
            check_found(N, F, mindeg); return
        cf = dict(c)
        free = [v for v in V if v not in c]
        for v in free: cf[v] = 0
        for _ in range(4):
            changed = False
            for v in free:
                cnt = [0, 0, 0]
                for w in nbr[v]: cnt[cf[w]] += 1
                best = min(range(3), key=lambda k: (cnt[k], k != cf[v]))
                if best != cf[v]: cf[v] = best; changed = True
            if not changed: break
        S.add_clause([y[e] for e in E if cf[e[0]] == cf[e[1]]]); it += 1


def check_found(N, F, mindeg, detail=False):
    """Independent re-check: F is a subgraph of Sh_2(N), not 3-colourable (backtracking), of minimum degree
    >= mindeg, and contains no copy of #65, #58 or L (networkx, monomorphisms of the pattern into F).
    With detail, also say which of the three patterns F contains."""
    import networkx as nx
    from networkx.algorithms import isomorphism
    V, E = shift(N); Es = set(E)
    adj = {}
    for (u, w) in F: adj.setdefault(u, set()).add(w); adj.setdefault(w, set()).add(u)
    order = sorted(adj, key=lambda v: -len(adj[v])); col = {}
    def bt(i):
        if i == len(order): return True
        v = order[i]
        for c in range(3):
            if all(col.get(w) != c for w in adj[v]):
                col[v] = c
                if bt(i + 1): return True
                del col[v]
        return False
    G = nx.Graph(F)
    has = [isomorphism.GraphMatcher(G, nx.Graph(p)).subgraph_is_monomorphic() for p in (N65, N58, L_EDGES)]
    print('re-checked: subgraph of Sh_2(%d) %s, 3-colourable %s, minimum degree %d, no copy of #65, #58 or L %s'
          % (N, all(e in Es for e in F), bt(0), min(len(a) for a in adj.values()), not any(has)))
    if detail: print('contains a copy of #65: %s, of #58: %s, of L: %s' % tuple(has))


if __name__ == '__main__':
    if sys.argv[1] == 'find': find(int(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == 'check': check(sys.argv[2])
    elif sys.argv[1] == 'avoid': avoid(int(sys.argv[2]))
    elif sys.argv[1] == 'verify':
        D = json.load(open(sys.argv[2]))
        check_found(D['N'], [tuple(unkey(x) for x in e) for e in D['edges']], 3, detail=True)
    else: print(__doc__)
