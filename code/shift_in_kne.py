"""Test whether small shift-graph pieces occur as (not necessarily induced) subgraphs
of graphs of structures in K^{n,e}_t, t <= T (Komjath-Shelah classes).
Usage: python shift_in_kne.py n e T r N
"""
import sys, itertools
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of

def shift_graph(r, N):
    G = nx.Graph()
    for t in itertools.combinations(range(N), r):
        for c in range(t[-1] + 1, N):
            G.add_edge(t, t[1:] + (c,))
    return G

def main():
    n, e, T, r, N = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    target = shift_graph(r, N)
    print('target', target.number_of_nodes(), 'vertices', target.number_of_edges(), 'edges', flush=True)
    levels = generate(n, e, T)
    seen = set()
    for t, L in enumerate(levels):
        found = 0; tested = 0
        for C in L:
            verts, edges = graph_of(C)
            G = nx.Graph(); G.add_nodes_from(verts); G.add_edges_from(edges)
            if G.number_of_edges() < target.number_of_edges():
                continue
            h = nx.weisfeiler_lehman_graph_hash(G)
            if h in seen:
                continue
            seen.add(h); tested += 1
            if iso.GraphMatcher(G, target).subgraph_is_monomorphic():
                found += 1
                print('FOUND at level', t, 'structure', C, flush=True)
                return
        print('level', t, 'structures', len(L), 'distinct graphs tested', tested, 'found', found, flush=True)

if __name__ == '__main__':
    main()
