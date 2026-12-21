"""Tests for ks.canonical_form and the operations.
1. Level 1 by hand.
2. canonical_form is invariant under random relabelling (data cores and random graphs).
3. On random small graphs, 'same certificate' <=> networkx VF2 isomorphic.
"""
import json, random, time, itertools
import networkx as nx
from ks import (BASE, edgeless, one_edge, canonical_form, _adjlist)

# 1. level 1 by hand
assert edgeless(BASE, 0) == (4, (-1, 0, -1, 2), ())
assert edgeless(BASE, 1) == (3, (-1, 0, 0), ())
assert one_edge(BASE, 1) == (4, (-1, -1, 1, 0), ((2, 3),))
print("level 1 by hand: ok")

def relabel(n, edges, perm):
    return [(perm[a], perm[b]) for a, b in edges]

rng = random.Random(12345)
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', '')  # the repository's data/
cores = []
for fn in ('line_cores_L5.json', 'line_cores_L6.json'):
    for e in json.load(open(DATA + fn)):
        es = [tuple(x) for x in e['edges']]
        n = 1 + max(max(a, b) for a, b in es)
        cores.append((n, es))

t0 = time.time()
for (n, es) in cores:
    c0 = canonical_form(n, es)
    for _ in range(20):
        perm = list(range(n)); rng.shuffle(perm)
        assert canonical_form(n, relabel(n, es, perm)) == c0
print("data cores: invariance under 20 random relabellings each: ok (%d graphs, %.1fs)"
      % (len(cores), time.time() - t0))

# symmetric test graphs (large automorphism groups)
tests = []
tests.append((15, [(i, (i + 1) % 15) for i in range(15)]))                 # C15
P = nx.petersen_graph(); tests.append((10, list(P.edges())))
Q = nx.hypercube_graph(4); Q = nx.convert_node_labels_to_integers(Q); tests.append((16, list(Q.edges())))
K = nx.complete_bipartite_graph(4, 5); tests.append((9, list(K.edges())))
T = nx.Graph(); T.add_edges_from([(0, 2 + i) for i in range(7)] + [(1, 2 + i) for i in range(7)]); tests.append((9, list(T.edges())))
for (n, es) in tests:
    c0 = canonical_form(n, es)
    for _ in range(30):
        perm = list(range(n)); rng.shuffle(perm)
        assert canonical_form(n, relabel(n, es, perm)) == c0
print("symmetric graphs (C15, Petersen, Q4, K45, theta(7)): invariance ok")

# 3. random graphs vs VF2
t0 = time.time()
pairs = 0; iso = 0
for trial in range(4000):
    n = rng.randint(5, 9)
    m = rng.randint(n - 1, min(n * (n - 1) // 2, 2 * n))
    allp = list(itertools.combinations(range(n), 2))
    e1 = rng.sample(allp, m)
    if rng.random() < 0.5:
        perm = list(range(n)); rng.shuffle(perm)
        e2 = relabel(n, e1, perm)
        # perturb sometimes, keeping degree sequence possibly
        if rng.random() < 0.5:
            # double edge swap keeps degree sequence
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(e2)
            try:
                nx.double_edge_swap(G, nswap=1, max_tries=100, seed=rng.randint(0, 10**9))
            except Exception:
                pass
            e2 = list(G.edges())
    else:
        e2 = rng.sample(allp, m)
    G1 = nx.Graph(); G1.add_nodes_from(range(n)); G1.add_edges_from(e1)
    G2 = nx.Graph(); G2.add_nodes_from(range(n)); G2.add_edges_from(e2)
    a = canonical_form(n, e1) == canonical_form(n, e2)
    b = nx.is_isomorphic(G1, G2)
    assert a == b, (n, e1, e2)
    pairs += 1; iso += b
print("random pairs: certificate equality == VF2 isomorphism on %d pairs (%d isomorphic), %.1fs"
      % (pairs, iso, time.time() - t0))
