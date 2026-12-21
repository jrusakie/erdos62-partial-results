"""Generate K^{n,e} levels with parent pointers and search a target shift graph;
print the sequence of operations that produced the first structure containing it."""
import sys, itertools
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, canon, from_canon, edgeless, oneedge, graph_of
from shift_in_kne import shift_graph

def main():
    n, e, T, r, N = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    target = shift_graph(r, N)
    print('target', target.number_of_nodes(), target.number_of_edges(), flush=True)
    b = canon(base(n))
    parent = {b: None}
    level = [b]
    for t in range(1, T + 1):
        nxt = []
        for C in level:
            S = from_canon(C)
            m, tup, edges = S
            ops = [('+', x, edgeless(S, x)) for x in range(m)] + [('*', y, oneedge(S, y, e)) for y in tup]
            for op, arg, S2 in ops:
                D = canon(S2)
                if D in parent:
                    continue
                parent[D] = (C, op, arg)
                nxt.append(D)
                verts, eds = graph_of(D)
                if len(eds) < target.number_of_edges():
                    continue
                G = nx.Graph(); G.add_nodes_from(verts); G.add_edges_from(eds)
                gm = iso.GraphMatcher(G, target)
                if gm.subgraph_is_monomorphic():
                    mapping = next(gm.subgraph_monomorphisms_iter())
                    chain = []; X = D
                    while parent[X] is not None:
                        P, o, a = parent[X]; chain.append((o, a, X)); X = P
                    print('FOUND at level', t)
                    for o, a, X in reversed(chain):
                        print(' op', o, a, '->', X)
                    inv = {v: k for k, v in mapping.items()}
                    print(' embedding (target vertex -> point):', sorted(inv.items()))
                    return
        print('level', t, 'new structures', len(nxt), flush=True)
        level = nxt

if __name__ == '__main__':
    main()
