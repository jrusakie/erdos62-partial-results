"""[heuristic] Probe Conjecture L (proof.md, Section 4) with the 5-vertex test of Section 4A: for random
H in K^{2,0110}, is every non-bipartite component of the line digraph L(D_H) 5-admissible?
A failure would refute Conjecture L (that component would not be in G^{2,0110}); passing proves nothing.

Usage: line_probe.py SEED N MAXV MAXC   (N random structures with at most about MAXV vertices; components
with more than MAXC vertices are skipped)."""
import sys, random, time, io, contextlib
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import networkx as nx
from kne import base, edgeless, oneedge
import rep5
def gen(rng, maxv):
    S = base(2); q = rng.choice([0.5, 0.6, 0.7, 0.8, 0.9]); target = rng.randint(20, maxv); style = rng.randrange(4)
    while len(S[1]) < target:
        m, tup, _ = S; vs = sorted(tup)
        if rng.random() < q:
            if style == 0: y = rng.choice(vs)
            elif style == 1: y = vs[-1 - min(len(vs) - 1, int(rng.expovariate(0.5)))]
            elif style == 2: y = vs[min(len(vs) - 1, int(rng.expovariate(0.3)))]
            else: y = vs[rng.randrange(len(vs) // 2, len(vs))] if len(vs) > 1 else vs[0]
            S = oneedge(S, y, '0110')
        else:
            x = max(0, m - 1 - int(rng.expovariate(0.3))) if style == 1 else rng.randrange(m)
            S = edgeless(S, x)
    return S
seed, N, maxv, maxc = map(int, sys.argv[1:5]); rng = random.Random(seed); t0 = time.time()
tested = 0; sizes = []
for it in range(N):
    m, tup, edges = gen(rng, maxv)
    arcs = [(u, w) if tup[u][0] < tup[w][0] else (w, u) for (u, w) in edges]
    L = nx.Graph(); L.add_nodes_from(arcs)
    byt = {}
    for a in arcs: byt.setdefault(a[0], []).append(a)
    for (u, w) in arcs:
        for b in byt.get(w, []): L.add_edge((u, w), b)
    for comp in nx.connected_components(L):
        Hc = L.subgraph(comp)
        if nx.is_bipartite(Hc) or Hc.number_of_nodes() > maxc: continue
        idx = {v: i for i, v in enumerate(sorted(Hc.nodes()))}
        arg = ','.join(f'{idx[a]}-{idx[b]}' for a, b in Hc.edges())
        with contextlib.redirect_stdout(io.StringIO()):
            ok = rep5.graph_mode(arg)
        tested += 1; sizes.append(Hc.number_of_nodes())
        if not ok:
            print('FAIL (Conjecture L refuted?)', arg, 'structure seed', seed, 'it', it, flush=True)
    if it % 100 == 0:
        print(it, 'components tested', tested, 'max size', max(sizes) if sizes else 0, round(time.time() - t0), 's', flush=True)
print('done: components tested', tested, 'sizes', sorted(sizes)[-10:])
