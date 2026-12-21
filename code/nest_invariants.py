"""For all structures in K^{2,e}_t (t<=T), orient each edge from the vertex whose h-interval
[h_1(x),x] is 'outer' (for 0110: contains the other) / 'earlier' (for 0101: starts first) and test
whether the orientation is a multitree (at most one directed path between any two vertices)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, from_canon

def is_multitree(verts, arcs):
    out = {v: [] for v in verts}
    for u, v in arcs: out[u].append(v)
    # count paths from each source with DP over topological order (DAG by construction)
    import functools
    order = []
    seen = set()
    def dfs(u):
        seen.add(u)
        for w in out[u]:
            if w not in seen: dfs(w)
        order.append(u)
    for v in verts:
        if v not in seen: dfs(v)
    order.reverse()
    for s in verts:
        cnt = {s: 1}
        for u in order:
            if u in cnt:
                for w in out[u]:
                    cnt[w] = cnt.get(w, 0) + cnt[u]
                    if cnt[w] > 1: return False
    return True

e, T = sys.argv[1], int(sys.argv[2])
levels = generate(2, e, T)
for t, L in enumerate(levels):
    bad = 0
    for C in L:
        m, tup, edges = from_canon(C)
        arcs = []
        for (u, v) in edges:
            hu, hv = tup[u][0], tup[v][0]
            arcs.append((u, v) if hu < hv else (v, u))   # from smaller h_1 to larger h_1
        if not is_multitree(list(tup), arcs): bad += 1
    print('level', t, 'structures', len(L), 'non-multitree', bad, flush=True)
