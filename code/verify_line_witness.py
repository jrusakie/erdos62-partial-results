"""Checks for Computation L.4 (proof.md, Section 4), written separately from line_cores.py.

  verify_line_witness.py witnesses W1.json [W2.json ...]
      rebuilds every host from its operation sequence with kne.py and checks that the stored map is injective,
      lands in the vertex set, and sends every edge of the core to an edge of the host.
  verify_line_witness.py cover T W1.json [W2.json ...] [all]
      recomputes, for every H in K^{2,0110}_t with t <= T (the last level streamed from the children of level
      T-1), the line digraph L(D_H), its components, and their 2-cores (by repeatedly deleting vertices of
      degree <= 1), and checks that every non-bipartite one is isomorphic to a core with a verified witness.
      With 'all', every non-empty 2-core, bipartite or not, must be covered.
  verify_line_witness.py colour W1.json [W2.json ...]
      checks that every core is non-bipartite and finds an explicit proper 3-colouring of it.
  verify_line_witness.py bipartite W1.json [W2.json ...]
      checks that every core has minimum degree >= 2 and finds an explicit proper 2-colouring of it.
"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
from kne import base, edgeless, oneedge, generate, from_canon


def rebuild(ops):
    S = base(2)
    for kind, a in ops:
        if kind == 'O':
            S = oneedge(S, a, '0110')
        elif kind == 'E':
            S = edgeless(S, a)
        else:
            raise ValueError(kind)
    return S


def check_witness(core_edges, w):
    m, tup, edges = rebuild(w['ops'])
    E = {(min(u, v), max(u, v)) for (u, v) in edges}
    emb = {int(k): v for k, v in w['embedding'].items()}
    verts = {v for e in core_edges for v in e}
    if set(emb) != verts or len(set(emb.values())) != len(emb):
        return False
    if any(emb[v] not in tup for v in emb):
        return False
    return all((min(emb[u], emb[v]), max(emb[u], emb[v])) in E for (u, v) in core_edges)


def load(files):
    out = []
    for f in files:
        for it in json.load(open(f)):
            out.append(it)
    return out


def core_of(G):
    G = G.copy()
    while True:
        low = [v for v in G if G.degree(v) <= 1]
        if not low:
            return G
        G.remove_nodes_from(low)


def line_cores(S, every=False):
    m, tup, edges = S
    out_arcs = {}
    arcs = []
    for (u, w) in edges:
        a = (u, w) if tup[u][0] < tup[w][0] else (w, u)
        arcs.append(a)
        out_arcs.setdefault(a[0], []).append(a)
    L = nx.Graph()
    L.add_nodes_from(arcs)
    for a in arcs:
        for b in out_arcs.get(a[1], []):
            L.add_edge(a, b)
    for comp in nx.connected_components(L):
        C = core_of(L.subgraph(comp))
        if C.number_of_nodes() and (every or not nx.is_bipartite(C)):
            yield C


def three_colouring(G):
    order = sorted(G, key=lambda v: -G.degree(v))
    col = {}

    def bt(i):
        if i == len(order):
            return True
        v = order[i]
        used = {col[w] for w in G[v] if w in col}
        for c in (range(1) if i == 0 else range(3)):
            if c not in used:
                col[v] = c
                if bt(i + 1):
                    return True
                del col[v]
        return False
    return dict(col) if bt(0) else None


def main():
    if sys.argv[1] == 'colour':
        items = load(sys.argv[2:]); good = 0
        for it in items:
            G = nx.Graph([tuple(e) for e in it['edges']])
            c = three_colouring(G)
            if c is not None and not nx.is_bipartite(G) and all(c[u] != c[v] for u, v in G.edges()):
                good += 1
        print(good, 'of', len(items), 'cores are non-bipartite and 3-coloured')
    elif sys.argv[1] == 'bipartite':
        items = load(sys.argv[2:]); good = 0
        for it in items:
            G = nx.Graph([tuple(e) for e in it['edges']])
            col = {}
            for v0 in G:                         # BFS 2-colouring, then an explicit check of every edge
                if v0 in col:
                    continue
                col[v0] = 0; queue = [v0]
                while queue:
                    u = queue.pop()
                    for w in G[u]:
                        if w not in col:
                            col[w] = 1 - col[u]; queue.append(w)
            if min(d for _, d in G.degree()) >= 2 and all(col[u] != col[v] for u, v in G.edges()):
                good += 1
        print(good, 'of', len(items), 'cores have minimum degree >= 2 and are 2-coloured')
    elif sys.argv[1] == 'witnesses':
        items = load(sys.argv[2:])
        good = sum(1 for it in items if it.get('witness') and check_witness(it['edges'], it['witness']))
        print(good, 'of', len(items), 'cores have a verified witness')
    elif sys.argv[1] == 'cover':
        T = int(sys.argv[2])
        every = sys.argv[-1] == 'all'
        items = load(sys.argv[3:-1] if every else sys.argv[3:])
        known = {}
        for it in items:
            if it.get('witness') and check_witness(it['edges'], it['witness']):
                G = nx.Graph([tuple(e) for e in it['edges']])
                key = (G.number_of_nodes(), G.number_of_edges(), tuple(sorted(d for _, d in G.degree())))
                known.setdefault(key, []).append(G)
        print('verified witnesses:', sum(len(v) for v in known.values()), flush=True)
        levels = generate(2, '0110', T - 1)
        missing = 0; seen = 0; nstruct = 0

        def test(S):
            nonlocal missing, seen
            for C in line_cores(S, every):
                seen += 1
                key = (C.number_of_nodes(), C.number_of_edges(), tuple(sorted(d for _, d in C.degree())))
                if not any(GraphMatcher(C, G2).is_isomorphic() for G2 in known.get(key, [])):
                    missing += 1
                    print('NOT COVERED:', sorted(C.edges()))
        for L in levels:
            for Cn in L:
                nstruct += 1
                test(from_canon(Cn))
        for Cn in levels[T - 1]:
            S = from_canon(Cn); m, tup, _ = S
            for x in range(m):
                nstruct += 1; test(edgeless(S, x))
            for y in tup:
                nstruct += 1; test(oneedge(S, y, '0110'))
        print(nstruct, 'structures (levels <=', T, 'with repetitions at level', T, ');', seen,
              'non-empty 2-cores met;' if every else 'non-bipartite 2-cores met;', missing, 'not covered')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
