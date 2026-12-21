"""Step 5 (independent second pass, worker r of R): for every child of the level-5 structures
with index = r mod R
  - rebuild the child with the literal block-label implementation and require equality with
    the fast implementation used in step 2;
  - recompute L(D_H) with networkx (DiGraph -> nx.line_graph -> undirected), the components,
    bipartiteness (nx.is_bipartite) and 2-cores (nx.k_core), and require the same multiset of
    cores (compared by canonical certificate) as ks.line_cores.
With r = -1: do the same for all structures of levels 0..5 (no literal rebuild needed: the
children of levels 0..4 were compared in step 1).
Usage: python step5_crosscheck.py r R [limit_parents]"""
import sys, pickle, time
from collections import Counter
import networkx as nx
from ks import children, edgeless_literal, one_edge_literal, line_cores, canonical_form


def nx_cores(H):
    m, h, E = H
    D = nx.DiGraph()
    for a, b in E:
        assert h[a] >= 0 and h[b] >= 0 and h[a] != h[b]
        if h[a] < h[b]:
            D.add_edge(a, b)
        else:
            D.add_edge(b, a)
    if D.number_of_edges() < 3:
        return []
    L = nx.line_graph(D).to_undirected()
    out = []
    for comp in nx.connected_components(L):
        S = nx.Graph(L.subgraph(comp))
        if not nx.is_bipartite(S):
            K = nx.k_core(S, 2)
            lab = {v: i for i, v in enumerate(K.nodes())}
            out.append((K.number_of_nodes(), [(lab[a], lab[b]) for a, b in K.edges()]))
    return out


def certs(lst):
    return sorted(canonical_form(n, es) for n, es in lst)


r, R = int(sys.argv[1]), int(sys.argv[2])
limit = int(sys.argv[3]) if len(sys.argv) > 3 else None
t0 = time.time()
mism = []
nstruct = nflag = ninst = 0
found = Counter()
if r < 0:
    le5 = pickle.load(open('classes_le5.pkl', 'rb'))
    allH = [H for L in le5['levels_le4'] for H in L] + pickle.load(open('level5.pkl', 'rb'))
    for H in allH:
        nstruct += 1
        a = certs(line_cores(H))
        b = certs(nx_cores(H))
        if a != b:
            mism.append(H)
        if b:
            nflag += 1
            ninst += len(b)
            found.update(b)
else:
    L5 = pickle.load(open('level5.pkl', 'rb'))
    idx = list(range(r, len(L5), R))
    if limit:
        idx = idx[:limit]
    for k, i in enumerate(idx):
        H = L5[i]
        for op, C in children(H):
            nstruct += 1
            Cl = edgeless_literal(H, op[1]) if op[0] == 'E' else one_edge_literal(H, op[1])
            if Cl != C:
                mism.append(('literal', i, op))
                continue
            b = nx_cores(Cl)
            a = line_cores(C) if b or len(C[2]) >= 3 else []
            if certs(a) != certs(b):
                mism.append(('cores', i, op))
            if b:
                nflag += 1
                ninst += len(b)
                found.update(certs(b))
        if k % 5000 == 0:
            print("  worker %d: %d parents, %d children, %.0fs" % (r, k, nstruct, time.time() - t0),
                  flush=True)
pickle.dump({'r': r, 'nstruct': nstruct, 'nflag': nflag, 'ninst': ninst, 'found': found,
             'mism': mism}, open('crosscheck_part%d.pkl' % r if r >= 0 else 'crosscheck_le5.pkl', 'wb'))
print("worker %d: structures %d, with non-bipartite component (networkx) %d, components %d, "
      "classes %d, mismatches %d, time %.1fs"
      % (r, nstruct, nflag, ninst, len(found), len(mism), time.time() - t0))
