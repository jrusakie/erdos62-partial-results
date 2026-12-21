"""Witnesses for small graphs in K^{2,e}, stored as operation sequences.

  find e seed maxv samples OUT.json EDGES   -- sample structures exactly as special_small.py does and
                                               save the first operation sequence whose graph contains
                                               the graph EDGES (e.g. "0-1,0-3,...") as a subgraph
  check IN.json                             -- rebuild the structure from the saved operations and
                                               verify the subgraph embedding stored in the file
  shift IN.json N                           -- test whether the stored target graph is a subgraph of Sh_2(N)

A '+' operation (x) is the edgeless amalgamation at point x, a '*' operation (y) the one-edge
amalgamation at vertex y, applied to the current structure (points 0..m-1, as in kne.py).
"""
import sys, json, random
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge
from fastmatch import find_subgraph, plan


def build(e, ops):
    S = base(len(e) // 2)
    for op, a in ops:
        S = oneedge(S, a, e) if op == '*' else edgeless(S, a)
    return S


def graph(S):
    m, tup, edges = S
    G = nx.Graph(); G.add_nodes_from(tup); G.add_edges_from(edges)
    return G


def parse(edges):
    return nx.Graph([tuple(map(int, p.split('-'))) for p in edges.split(',')])


def find(e, seed, maxv, samples, out, edges):
    H = parse(edges)
    pl = plan(H)
    rng = random.Random(seed)
    for it in range(samples):
        S = base(len(e) // 2); ops = []
        q = rng.choice([0.5, 0.6, 0.7, 0.8])
        target_size = rng.randint(10, maxv)
        while len(S[1]) < target_size:
            m, tup, _ = S
            if rng.random() < q:
                y = rng.choice(sorted(tup)); S = oneedge(S, y, e); ops.append(('*', y))
            else:
                x = rng.randrange(m); S = edgeless(S, x); ops.append(('+', x))
        G = graph(S)
        found = find_subgraph({v: set(G[v]) for v in G}, H, pl)   # exact (fastmatch.py selftest)
        if found is not None:
            emb = {int(h): int(g) for h, g in found.items()}
            json.dump({'pattern': e, 'ops': ops, 'target_edges': sorted(map(list, H.edges())),
                       'embedding_target_to_structure': emb, 'sample': it, 'seed': seed}, open(out, 'w'))
            print('found in sample', it, 'structure with', len(S[1]), 'vertices,', len(ops), 'operations ->', out)
            return
    print('not found in', samples, 'samples')


def check(path):
    d = json.load(open(path))
    S = build(d['pattern'], [tuple(o) for o in d['ops']])
    G = graph(S)
    emb = {int(k): v for k, v in d['embedding_target_to_structure'].items()}
    assert len(set(emb.values())) == len(emb), 'embedding not injective'
    for u, v in d['target_edges']:
        assert G.has_edge(emb[u], emb[v]), ('missing edge', u, v)
    m, tup, edges = S
    print('pattern %s: structure with %d points, %d vertices, %d edges rebuilt from %d operations;'
          % (d['pattern'], m, len(tup), len(edges), len(d['ops'])),
          'target graph with %d vertices and %d edges embeds: True' % (len(emb), len(d['target_edges'])))


def shift(path, N):
    d = json.load(open(path))
    H = nx.Graph([tuple(p) for p in d['target_edges']])
    T = nx.Graph()
    for a in range(N):
        for b in range(a + 1, N):
            for c in range(b + 1, N):
                T.add_edge((a, b), (b, c))
    print('target is a subgraph of Sh_2(%d):' % N, iso.GraphMatcher(T, H).subgraph_is_monomorphic())


if __name__ == '__main__':
    if sys.argv[1] == 'find':
        find(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7])
    elif sys.argv[1] == 'check':
        check(sys.argv[2])
    else:
        shift(sys.argv[2], int(sys.argv[3]))
