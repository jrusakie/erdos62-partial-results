"""Iterate the one-edge amalgamation of Komjath-Shelah at a chosen vertex and test
which shift graphs Sh_r(N) occur in the resulting graphs.
Usage: python top_iter.py e K rmax Nmax [rule]
rule: 'top' (amalgamate at the maximal point, default)."""
import sys, itertools
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, oneedge
from shift_in_kne import shift_graph

def graph(S):
    m, tup, edges = S
    G = nx.Graph(); G.add_nodes_from(tup); G.add_edges_from(edges)
    return G

def main():
    e = sys.argv[1]; K = int(sys.argv[2]); rmax = int(sys.argv[3]); Nmax = int(sys.argv[4])
    n = len(e) // 2
    S = base(n)
    for k in range(1, K + 1):
        m, tup, edges = S
        y = max(tup)
        S = oneedge(S, y, e)
        G = graph(S)
        res = []
        for r in range(2, rmax + 1):
            best = 0
            for N in range(r + 2, Nmax + 1):
                T = shift_graph(r, N)
                if T.number_of_edges() > G.number_of_edges():
                    break
                if iso.GraphMatcher(G, T).subgraph_is_monomorphic():
                    best = N
                else:
                    break
            res.append((r, best))
        print(f'e={e} k={k} points={S[0]} vertices={G.number_of_nodes()} edges={G.number_of_edges()} largest Sh_r(N) found: {res}', flush=True)

if __name__ == '__main__':
    main()
