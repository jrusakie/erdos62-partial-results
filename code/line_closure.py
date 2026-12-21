"""Experiment: is the nested class K^{2,0110} closed under line digraphs?
For structures S (levels <= T1) orient each edge from smaller h_1 to larger h_1 (outer -> inner),
form the line digraph L(D) and test whether its underlying graph is a subgraph (monomorphism)
of some structure graph at level <= T2."""
import sys, time
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, from_canon

def orient(C):
    m, tups, edges = C
    tup = dict(tups)
    arcs = []
    for (u, v) in edges:
        arcs.append((u, v) if tup[u][0] < tup[v][0] else (v, u))
    return arcs

def line_graph_und(arcs):
    G = nx.Graph()
    G.add_nodes_from(arcs)
    out = {}
    for a in arcs: out.setdefault(a[0], []).append(a)
    for a in arcs:
        for b in out.get(a[1], []):
            G.add_edge(a, b)
    return G

def main():
    e, T1, T2, minv = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    t0 = time.time()
    levels = generate(2, e, max(T1, T2))
    print('generated', [len(L) for L in levels], round(time.time()-t0, 1), 's', flush=True)
    cands = {}
    for t in range(T1 + 1):
        for C in levels[t]:
            for rev in (False, True):
                arcs = orient(C)
                if rev: arcs = [(b, a) for (a, b) in arcs]
                L = line_graph_und(arcs)
                L.remove_nodes_from([v for v in list(L) if L.degree(v) == 0])
                if L.number_of_nodes() < minv or nx.is_forest(L): continue
                h = nx.weisfeiler_lehman_graph_hash(L)
                if h not in cands: cands[h] = (L, t, rev)
    print('candidate line graphs (non-forest, >=%d vertices):' % minv, len(cands), flush=True)
    hosts = []
    for t in range(T2 + 1):
        for C in levels[t]:
            m, tups, edges = C
            G = nx.Graph(); G.add_nodes_from([v for v, _ in tups]); G.add_edges_from(edges)
            hosts.append(G)
    hosts.sort(key=lambda G: G.number_of_edges())
    for h, (L, t, rev) in sorted(cands.items(), key=lambda kv: kv[1][0].number_of_nodes()):
        found = False
        for G in hosts:
            if G.number_of_edges() < L.number_of_edges(): continue
            if iso.GraphMatcher(G, L).subgraph_is_monomorphic():
                found = True; break
        print('L from level', t, 'rev' if rev else 'fwd', 'n=%d m=%d' % (L.number_of_nodes(), L.number_of_edges()),
              'FOUND' if found else 'not found up to level %d' % T2, flush=True)

if __name__ == '__main__':
    main()
