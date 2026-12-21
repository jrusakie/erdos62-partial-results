"""Stored witnesses for Theorem F(4): the 80 special 8-vertex graphs that lie in G^{2,0110}.

  find SEED MAXV SAMPLES OUT.json   sample random structures of K^{2,0110} as special8.py does, recording the
                                    operations, and store for each of the 84 connected, non-bipartite,
                                    special 8-vertex graphs the first structure that contains it
                                    (operation sequence + embedding)
  check IN.json                     rebuild every stored structure from its operations (kne.py), verify the
                                    stored embedding (injective, every edge of the graph goes to an edge of
                                    the structure), and verify that the stored graphs are pairwise
                                    non-isomorphic special graphs from the list of 84

A '+' operation (x) is the edgeless amalgamation at point x, a '*' operation (y) the one-edge amalgamation at
vertex y, applied to the current structure (points 0..m-1, as in kne.py and witness_special.py).
"""
import sys, json, random, time
import networkx as nx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge
from special_small import special
from special8 import triangle_free_8
from fastmatch import find_subgraph, plan
from witness_special import build

E = '0110'


def find(seed, maxv, samples, out):
    t0 = time.time()
    T = [H for H in triangle_free_8() if special(H)]
    plans = [plan(H) for H in T]
    rng = random.Random(seed)
    wit = {}
    for it in range(samples):
        S = base(2); ops = []
        q = rng.choice([0.5, 0.6, 0.7, 0.8])
        target_size = rng.randint(10, maxv)
        while len(S[1]) < target_size:
            m, tup, _ = S
            if rng.random() < q:
                y = rng.choice(sorted(tup)); S = oneedge(S, y, E); ops.append(('*', y))
            else:
                x = rng.randrange(m); S = edgeless(S, x); ops.append(('+', x))
        m, tup, edges = S
        G = nx.Graph(); G.add_nodes_from(tup); G.add_edges_from(edges)
        adj = {v: set(G[v]) for v in G}
        for i, H in enumerate(T):
            if i in wit or H.number_of_edges() > G.number_of_edges():
                continue
            f = find_subgraph(adj, H, plans[i])
            if f is not None:
                wit[i] = {'edges': sorted([sorted(e) for e in H.edges()]), 'ops': ops,
                          'embedding': {int(h): int(g) for h, g in f.items()}, 'sample': it}
        if it % 50 == 0:
            print(it, 'samples', len(wit), 'graphs with a witness', round(time.time() - t0), 's', flush=True)
    missing = [sorted([sorted(e) for e in T[i].edges()]) for i in range(len(T)) if i not in wit]
    json.dump({'pattern': E, 'seed': seed, 'maxv': maxv, 'samples': samples,
               'witnesses': [wit[i] for i in sorted(wit)], 'no_witness': missing}, open(out, 'w'))
    print(len(T), 'special graphs;', len(wit), 'with a witness;', len(missing), 'without:', missing,
          round(time.time() - t0), 's')


def check(path):
    t0 = time.time()
    D = json.load(open(path))
    T = [H for H in triangle_free_8() if special(H)]
    ok = 0; idx = set()
    for w in D['witnesses']:
        H = nx.Graph([tuple(e) for e in w['edges']])
        S = build(D['pattern'], [tuple(o) for o in w['ops']])
        m, tup, edges = S
        Es = {frozenset(e) for e in edges}
        emb = {int(h): int(g) for h, g in w['embedding'].items()}
        assert sorted(emb) == sorted(H.nodes()), 'embedding does not cover the graph'
        assert len(set(emb.values())) == len(emb), 'embedding not injective'
        assert all(g in tup for g in emb.values()), 'image is not a vertex of the structure'
        assert all(frozenset((emb[a], emb[b])) in Es for a, b in H.edges()), 'an edge is not mapped to an edge'
        j = [i for i, K in enumerate(T) if nx.is_isomorphic(H, K)]
        assert len(j) == 1 and j[0] not in idx, 'graph not in the list of 84, or repeated'
        idx.add(j[0]); ok += 1
    print(f'{ok} stored embeddings verified, into structures of K^2,{D["pattern"]} rebuilt from their operations;'
          f' {ok} pairwise non-isomorphic graphs out of the {len(T)} special ones;'
          f' graphs without a witness: {len(T) - ok}', round(time.time() - t0), 's')
    for i in range(len(T)):
        if i not in idx:
            print('  no witness:', ','.join(f'{a}{b}' for a, b in sorted(tuple(sorted(e)) for e in T[i].edges())))


if __name__ == '__main__':
    if sys.argv[1] == 'find': find(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif sys.argv[1] == 'check': check(sys.argv[2])
    else: raise SystemExit(__doc__)
