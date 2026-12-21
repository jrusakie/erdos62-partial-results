"""Exploration (not used in proof.md): a graph-level necessary condition for membership in G^{2,0110}
by "splitting" a structure of least level. It turned out to be too weak: graph #65 of special8.py passes it
(see RESEARCH.md). The argument below is a sketch, not part of the proved results.

If F lies in G^{2,0110} and has at least two vertices, take a structure H' of least level whose graph contains
F; H' = H *_x H or H +_x H.  With S the shared initial segment, C = F ∩ S and A_i = the vertices of F in the
private part of copy i:
  (s1) A_0 and A_1 are non-empty (minimality);
  (s2) at most one edge e joins A_0 and A_1, and then e = x^0 x^1, oriented from copy 0 to copy 1;
  (s3) no arc goes from C to A_0 ∪ A_1 (S is closed under out-neighbours: they are smaller points);
  (s4) phi = (copy 0 -> H) ∪ (copy 1 -> H) is injective on A_0 ∪ C and on A_1 ∪ C, identifies the ends of e,
       and is not injective (minimality); phi maps F - e onto a graph F' in G^{2,0110} with fewer vertices,
       preserving the orientation of Lemma C.1;
  (s5) hence F' is triangle-free (Remark E.1) and its pushed-forward orientation is nest-representable
       (Lemma C.5(1)); in particular two arcs of F with the same image edge have the same direction.
The script searches, for a given graph F, over all nest-representable orientations, all partitions
(A_0, C, A_1) and all identifications phi allowed by (s1)-(s4), and checks (s5) for the image.  If nothing
passes, F is not in G^{2,0110}.

Usage:
  split_nc.py test "0-1,1-2,..."     one graph
  split_nc.py check8                  the four 8-vertex special graphs never found by special8.py
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from interval_rep import representation


def orientations(n, edges):
    for bits in range(1 << len(edges)):
        arcs = [(u, v) if (bits >> i) & 1 else (v, u) for i, (u, v) in enumerate(edges)]
        if representation(n, arcs) is not None:
            yield arcs


def matchings(A0, A1, adj, forced):
    """Partial injective maps A1 -> A0 (pairs to identify), non-adjacent pairs only, containing `forced`."""
    A1 = list(A1)

    def rec(i, used, cur):
        if i == len(A1):
            yield dict(cur)
            return
        b = A1[i]
        if forced and forced[1] == b:
            a = forced[0]
            cur[b] = a
            yield from rec(i + 1, used | {a}, cur)
            del cur[b]
            return
        yield from rec(i + 1, used, cur)          # b not identified
        for a in A0:
            if a in used or a in adj[b] or (forced and a == forced[0]):
                continue
            cur[b] = a
            yield from rec(i + 1, used | {a}, cur)
            del cur[b]

    yield from rec(0, frozenset(), {})


def image_ok(n, arcs, phi, e):
    """Check (s5) for the image of F - e under phi (a map on vertex labels)."""
    labels = sorted(set(phi[v] for v in range(n)))
    idx = {l: i for i, l in enumerate(labels)}
    m = len(labels)
    dirs = {}
    for u, v in arcs:
        if e is not None and {u, v} == set(e):
            continue
        a, b = idx[phi[u]], idx[phi[v]]
        if a == b:
            return False                         # a loop: impossible
        key = (min(a, b), max(a, b))
        d = (a, b)
        if dirs.setdefault(key, d) != d:
            return False                         # conflicting directions
    img_arcs = list(dirs.values())
    adj = [set() for _ in range(m)]
    for a, b in img_arcs:
        adj[a].add(b); adj[b].add(a)
    for a, b in img_arcs:
        if adj[a] & adj[b]:
            return False                         # triangle
    return representation(m, img_arcs) is not None


def splits(n, edges, stop_at_first=True):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    found = []
    for arcs in orientations(n, edges):
        out = [set() for _ in range(n)]
        for u, v in arcs:
            out[u].add(v)
        for lab in itertools.product(range(3), repeat=n):      # 0: A_0, 1: C, 2: A_1
            A0 = [v for v in range(n) if lab[v] == 0]
            A1 = [v for v in range(n) if lab[v] == 2]
            if not A0 or not A1:
                continue
            if any(lab[w] != 1 for v in range(n) if lab[v] == 1 for w in out[v]):
                continue                                         # (s3)
            cross = [(u, v) for u, v in arcs if {lab[u], lab[v]} == {0, 2}]
            if len(cross) > 1:
                continue                                         # (s2)
            e = None
            forced = None
            if cross:
                u, v = cross[0]
                if lab[u] != 0:
                    continue                                     # oriented from copy 0 to copy 1
                e, forced = (u, v), (u, v)                       # identify u (A_0) with v (A_1)
            for M in matchings(A0, A1, adj, forced):
                if not M:
                    continue                                     # (s4): phi not injective
                phi = {v: v for v in range(n)}
                for b, a in M.items():
                    phi[b] = a
                if image_ok(n, arcs, phi, e):
                    found.append((arcs, lab, M, e))
                    if stop_at_first:
                        return found
    return found


def main():
    mode = sys.argv[1]
    if mode == 'test':
        edges = [tuple(map(int, s.split('-'))) for s in sys.argv[2].split(',')]
        n = 1 + max(max(e) for e in edges)
        res = splits(n, edges)
        print('passes the splitting condition:', bool(res))
        if res:
            arcs, lab, M, e = res[0]
            print(' orientation', arcs)
            print(' A_0', [v for v in range(n) if lab[v] == 0], 'C', [v for v in range(n) if lab[v] == 1],
                  'A_1', [v for v in range(n) if lab[v] == 2], 'new edge', e, 'identified (A_1 -> A_0)', M)
    elif mode == 'check8':
        import networkx as nx
        from special8 import triangle_free_8
        from special_small import special
        T = [nx.convert_node_labels_to_integers(H) for H in triangle_free_8() if special(H)]
        never = {58, 65, 75, 80}
        for i, H in enumerate(T):
            ok = bool(splits(8, list(H.edges())))
            tag = 'never found' if i in never else 'found'
            if i in never or not ok:
                print('#%d (%s): passes the splitting condition: %s' % (i, tag, ok), flush=True)
        print('done (graphs found by special8.py that pass are not listed)')


if __name__ == '__main__':
    main()
