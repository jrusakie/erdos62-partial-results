"""Random search: does some structure of K^{2,e} contain Sh_2(N) as a subgraph?
Structures are produced by random operation sequences (one-edge amalgamations with probability q)."""
import sys, random, time
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge
from shift_in_kne import shift_graph

def main():
    e, N, trials, seed, maxv = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed)
    T = shift_graph(2, N)
    T.remove_nodes_from([v for v in list(T) if T.degree(v) == 0])
    t0 = time.time()
    for it in range(trials):
        S = base(2); ops = []
        while True:
            m, tup, edges = S
            if len(tup) >= maxv: break
            if rng.random() < 0.7:
                y = rng.choice(sorted(tup)); S = oneedge(S, y, e); ops.append(('*', y))
            else:
                x = rng.randrange(m); S = edgeless(S, x); ops.append(('+', x))
            m, tup, edges = S
            if len(edges) >= T.number_of_edges():
                G = nx.Graph(); G.add_nodes_from(tup); G.add_edges_from(edges)
                if iso.GraphMatcher(G, T).subgraph_is_monomorphic():
                    print('FOUND Sh_2(%d) after ops' % N, ops, 'structure size', len(tup), flush=True)
                    return
        if it % 500 == 0:
            print(it, 'trials', round(time.time() - t0), 's', flush=True)
    print('not found in', trials, 'trials')

if __name__ == '__main__':
    main()
