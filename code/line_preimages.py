"""Is a graph F a subgraph of a line digraph L(D) with D triangle-free?  (proof.md, Section 4A, Remark 3.)

An embedding of F into L(D) (vertices = arcs of D, (u,v) ~ (v,w)) sends each vertex v of F to an arc
t(v) -> h(v) and orients each edge of F: u -> v when h(u) = t(v).  For each of the 2^|E(F)| orientations
the forced identifications h(u) = t(v) give a smallest digraph D_0 (union-find on the 2|V(F)| arc ends);
it must have no loop and distinct arcs for distinct vertices.  Any D with F in L(D) contains a copy of a
quotient of such a D_0, and a quotient without loops keeps every triangle.  So if every admissible D_0 has
a triangle, F is a subgraph of no L(D) with D triangle-free, in particular of no L(D_H), H in K^{2,0110}
(Proposition E).
Usage: line_preimages.py
"""
import networkx as nx

GRAPHS = {'#65': (8, [(0,1),(0,4),(0,7),(1,2),(2,3),(2,5),(3,7),(4,5),(5,6),(6,7)]),
          '#58': (8, [(0,5),(0,7),(1,2),(1,7),(2,3),(2,5),(3,6),(3,7),(4,5),(4,7),(5,6)])}


def minimal_preimages(n, edges):
    out = []
    for bits in range(1 << len(edges)):
        par = list(range(2 * n))                 # 2v = t(v), 2v+1 = h(v)
        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]; a = par[a]
            return a
        for i, (a, b) in enumerate(edges):
            u, v = (a, b) if (bits >> i) & 1 == 0 else (b, a)
            ra, rb = find(2 * u + 1), find(2 * v)
            if ra != rb: par[ra] = rb
        arcs = [(find(2 * v), find(2 * v + 1)) for v in range(n)]
        if any(t == h for t, h in arcs) or len(set(arcs)) < n: continue
        out.append(arcs)
    return out


def main():
    for name, (n, E) in GRAPHS.items():
        P = minimal_preimages(n, E)
        tri = sum(1 for arcs in P if any(c > 0 for c in nx.triangles(nx.Graph(arcs)).values()))
        dag = sum(1 for arcs in P if nx.is_directed_acyclic_graph(nx.DiGraph(arcs)))
        print(f'{name}: {len(P)} orientations give a loopless D_0 with distinct arcs; '
              f'{tri} of them have a triangle; {dag} are acyclic')


if __name__ == '__main__':
    main()
