"""Which small special (multitree-orientable) graphs occur in K^{2,e}?

1. List all connected graphs with at most KMAX vertices (networkx atlas, KMAX <= 7) that are
   non-bipartite and special (have an acyclic orientation with at most one directed path between
   any two vertices). Bipartite graphs are skipped: every finite bipartite graph lies in every
   class K^{n,e} (Erdos-Hajnal + Theorem 1.6 + absoluteness), so they carry no information.
2. Sample random structures of K^{2,e} (random sequences of the two amalgamations) and record
   which target graphs occur as (not necessarily induced) subgraphs.

Usage: special_small.py e KMAX samples seed maxv   (n = len(e)/2)
Heuristic evidence only.
"""
import sys, random, time, itertools
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge


def is_multitree(n, arcs):
    out = {v: [] for v in range(n)}
    for u, v in arcs:
        out[u].append(v)
    # count directed paths from each vertex by DFS; acyclicity checked via colours
    colour = [0] * n
    order = []

    def dfs(v):
        colour[v] = 1
        for w in out[v]:
            if colour[w] == 1:
                return False
            if colour[w] == 0 and not dfs(w):
                return False
        colour[v] = 2
        order.append(v)
        return True

    for v in range(n):
        if colour[v] == 0 and not dfs(v):
            return False
    # number of paths from s to t must be <= 1
    for s in range(n):
        cnt = [0] * n
        cnt[s] = 1
        for v in reversed(order):  # topological order
            if cnt[v]:
                for w in out[v]:
                    cnt[w] += cnt[v]
                    if cnt[w] > 1:
                        return False
    return True


def special(G):
    nodes = list(G.nodes())
    idx = {v: i for i, v in enumerate(nodes)}
    E = [(idx[u], idx[v]) for u, v in G.edges()]
    n = len(nodes)
    for bits in range(1 << len(E)):
        arcs = [(u, v) if (bits >> i) & 1 else (v, u) for i, (u, v) in enumerate(E)]
        if is_multitree(n, arcs):
            return True
    return False


def targets(KMAX):
    res = []
    for G in nx.graph_atlas_g():
        n = G.number_of_nodes()
        if n < 3 or n > KMAX or not nx.is_connected(G):
            continue
        if nx.is_bipartite(G):
            continue
        if any(nx.triangles(G).values()):
            continue  # triangles are never special
        if special(G):
            res.append(nx.convert_node_labels_to_integers(G))
    return res


def main():
    e, KMAX, samples, seed, maxv = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed)
    T = targets(KMAX)
    print('non-bipartite special connected graphs with <= %d vertices: %d' % (KMAX, len(T)), flush=True)
    found = {}
    t0 = time.time()
    for it in range(samples):
        S = base(len(e) // 2)
        q = rng.choice([0.5, 0.6, 0.7, 0.8])
        target_size = rng.randint(10, maxv)
        while len(S[1]) < target_size:
            m, tup, edges = S
            if rng.random() < q:
                S = oneedge(S, rng.choice(sorted(tup)), e)
            else:
                S = edgeless(S, rng.randrange(m))
        m, tup, edges = S
        G = nx.Graph(); G.add_nodes_from(tup); G.add_edges_from(edges)
        G.remove_nodes_from([v for v in list(G) if G.degree(v) == 0])
        for i, H in enumerate(T):
            if i in found or H.number_of_edges() > G.number_of_edges():
                continue
            if iso.GraphMatcher(G, H).subgraph_is_monomorphic():
                found[i] = (it, len(tup))
        if it % 200 == 0 or len(found) == len(T):
            print(it, 'samples', len(found), 'of', len(T), 'found', round(time.time() - t0), 's', flush=True)
        if len(found) == len(T):
            break
    print('NOT FOUND:')
    for i, H in enumerate(T):
        if i not in found:
            print(H.number_of_nodes(), sorted(H.edges()))
    print('FOUND (sample index, structure size):')
    for i in sorted(found):
        print(T[i].number_of_nodes(), sorted(T[i].edges()), found[i])


if __name__ == '__main__':
    main()
