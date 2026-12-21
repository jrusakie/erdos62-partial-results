"""Conjecture L (proof.md, Section 4) for the structures of small level.

For H in K^{2,0110}, D_H is its graph oriented from the smaller to the larger pointer, and L(D_H) its line
digraph (vertices: the arcs; (x->y) is joined to (y->z)). By Lemmas L.1 and L.2 and the bipartite case
(Section 2), L(D_H) lies in G^{2,0110} as soon as the 2-core of each non-bipartite component does
(Corollary L.3). This script lists those 2-cores, up to isomorphism, for all H of a given level, and finds
for each one a host structure of K^{2,0110} whose graph contains it. `verify_line_witness.py` re-checks the
witnesses without this file.

Usage:
  line_cores.py levels T OUT.json [bip]
      all H in K_t, t <= T (kne.generate); distinct non-bipartite 2-cores of the components of L(D_H).
      With 'bip': the distinct non-empty bipartite 2-cores instead (Computation L.4 stores witnesses for
      these too, so that it does not need the cited fact that every finite bipartite graph is in the class).
  line_cores.py next T PREV.json OUT.json [bip]
      the same for K_{T+1}, streaming over the children of K_T; writes only cores not isomorphic to one
      in PREV.json.
  line_cores.py realize IN.json OUT.json SEED NHOSTS MINV MAXV BUDGET [RESUME.json] [q=Q]
      random host structures (reproducible from SEED) with at least MINV vertices; a backtracking search
      with BUDGET steps looks for each core in each host, and when it runs out of steps a SAT encoding
      (pysat, CaDiCaL) decides the question; a witness is the host's operation sequence and the map.
      q=Q fixes the probability of a one-edge step in the random hosts (default: drawn from 0.5..0.9).
"""
import sys, json, random, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import networkx as nx
from kne import base, edgeless, oneedge, generate, from_canon


def line_graph(S):
    """Graph of L(D_S): vertices are the arcs (u, w) of D_S (pointer of u smaller), (u,w) ~ (w,z)."""
    m, tup, edges = S
    arcs = [(u, w) if tup[u][0] < tup[w][0] else (w, u) for (u, w) in edges]
    L = nx.Graph()
    L.add_nodes_from(arcs)
    by_tail = {}
    for a in arcs:
        by_tail.setdefault(a[0], []).append(a)
    for (u, w) in arcs:
        for b in by_tail.get(w, []):
            L.add_edge((u, w), b)
    return L


def nonbip_cores(S, bip=False):
    """2-cores of the components of L(D_S): the non-bipartite ones, or with bip=True the bipartite ones."""
    K = nx.k_core(line_graph(S), 2)
    for comp in nx.connected_components(K):
        H = K.subgraph(comp)
        if nx.is_bipartite(H) == bip:
            yield nx.convert_node_labels_to_integers(H)


class Store:
    """Graphs up to isomorphism (WL hash, then an exact isomorphism test)."""
    def __init__(self):
        self.by_hash = {}

    def add(self, G, src):
        h = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
        lst = self.by_hash.setdefault(h, [])
        if any(nx.is_isomorphic(G, G2) for G2, _ in lst):
            return False
        lst.append((G, src))
        return True

    def items(self):
        out = [(G, s) for lst in self.by_hash.values() for (G, s) in lst]
        out.sort(key=lambda x: (x[0].number_of_nodes(), x[0].number_of_edges(), sorted(x[0].edges())))
        return out


def gen(rng, maxv, qfix=None):
    """Random structure of K^{2,0110} with at least `target` vertices; returns it and its operation list."""
    S = base(2); q = rng.choice([0.5, 0.6, 0.7, 0.8, 0.9]) if qfix is None else qfix; target = rng.randint(20, maxv); style = rng.randrange(4)
    ops = []
    while len(S[1]) < target:
        m, tup, _ = S; vs = sorted(tup)
        if rng.random() < q:
            if style == 0: y = rng.choice(vs)
            elif style == 1: y = vs[-1 - min(len(vs) - 1, int(rng.expovariate(0.5)))]
            elif style == 2: y = vs[min(len(vs) - 1, int(rng.expovariate(0.3)))]
            else: y = vs[rng.randrange(len(vs) // 2, len(vs))] if len(vs) > 1 else vs[0]
            S = oneedge(S, y, '0110'); ops.append(('O', y))
        else:
            x = max(0, m - 1 - int(rng.expovariate(0.3))) if style == 1 else rng.randrange(m)
            S = edgeless(S, x); ops.append(('E', x))
    return S, ops


class Budget(Exception):
    pass


def find_sub(adj, P, budget):
    """Injective edge-preserving map P -> host (adj: vertex -> set), None, or raises Budget."""
    deg = {v: P.degree(v) for v in P}
    order = [max(P, key=lambda v: deg[v])]
    rest = set(P) - set(order)
    while rest:
        v = max(rest, key=lambda v: (sum(1 for w in P[v] if w in order), deg[v]))
        order.append(v); rest.discard(v)
    pos = {v: i for i, v in enumerate(order)}
    back = [[pos[w] for w in P[v] if pos[w] < i] for i, v in enumerate(order)]
    need = [deg[v] for v in order]
    first = [v for v in adj if len(adj[v]) >= need[0]]
    k = len(order); img = [None] * k; used = set(); steps = [0]

    def rec(i):
        steps[0] += 1
        if steps[0] > budget:
            raise Budget
        if i == k:
            return True
        if back[i]:
            cands = set(adj[img[back[i][0]]])
            for j in back[i][1:]:
                cands &= adj[img[j]]
        else:
            cands = first
        for c in cands:
            if c in used or len(adj[c]) < need[i]:
                continue
            img[i] = c; used.add(c)
            if rec(i + 1):
                return True
            used.discard(c)
        return False

    return {order[i]: img[i] for i in range(k)} if rec(0) else None


def sat_sub(adj, P):
    """Complete test with a SAT solver: x[v,h] = 'pattern vertex v goes to host vertex h'."""
    from pysat.solvers import Cadical153
    from pysat.card import CardEnc, EncType
    from pysat.formula import IDPool
    pv = list(P)
    dom = {v: [h for h in adj if len(adj[h]) >= P.degree(v)] for v in pv}
    if any(not dom[v] for v in pv):
        return None
    pool = IDPool()
    x = lambda v, h: pool.id((v, h))
    s = Cadical153()
    for v in pv:
        s.add_clause([x(v, h) for h in dom[v]])
        for c in CardEnc.atmost(lits=[x(v, h) for h in dom[v]], bound=1, vpool=pool,
                                encoding=EncType.seqcounter).clauses:
            s.add_clause(c)
    byh = {}
    for v in pv:
        for h in dom[v]:
            byh.setdefault(h, []).append(x(v, h))
    for lits in byh.values():
        if len(lits) > 1:
            for c in CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses:
                s.add_clause(c)
    dset = {v: set(dom[v]) for v in pv}
    for a, b in P.edges():
        for (u, w) in ((a, b), (b, a)):
            for h in dom[u]:
                s.add_clause([-x(u, h)] + [x(w, g) for g in adj[h] if g in dset[w]])
    res = None
    if s.solve():
        model = {l for l in s.get_model() if l > 0}
        res = {v: next(h for h in dom[v] if x(v, h) in model) for v in pv}
    s.delete()
    return res


def dump(items, out, extra):
    json.dump([dict({'edges': sorted(map(list, G.edges()))}, **extra(src)) for G, src in items], open(out, 'w'),
              default=list)


def main():
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'levels':
        T, out = int(sys.argv[2]), sys.argv[3]
        bip = sys.argv[4:] == ['bip']
        levels = generate(2, '0110', T)
        print('level sizes', [len(L) for L in levels], flush=True)
        st = Store(); per = []
        for t, L in enumerate(levels):
            new = 0
            for C in L:
                for H in nonbip_cores(from_canon(C), bip):
                    new += st.add(H, (t, C))
            per.append(new)
        items = st.items()
        print(sum(len(L) for L in levels), 'structures; new distinct', 'bipartite' if bip else 'non-bipartite',
              '2-cores per level', per,
              '; sizes (v, e)', [(G.number_of_nodes(), G.number_of_edges()) for G, _ in items],
              round(time.time() - t0), 's')
        dump(items, out, lambda s: {'level': s[0], 'structure': s[1]})
    elif mode == 'next':
        T, prev, out = int(sys.argv[2]), sys.argv[3], sys.argv[4]
        bip = sys.argv[5:] == ['bip']
        levels = generate(2, '0110', T)
        print('level sizes', [len(L) for L in levels], flush=True)
        st = Store()
        for it in json.load(open(prev)):
            st.add(nx.Graph([tuple(e) for e in it['edges']]), None)
        n = 0
        for C in levels[T]:
            S = from_canon(C); m, tup, _ = S
            kids = [('E', x, edgeless(S, x)) for x in range(m)] + [('O', y, oneedge(S, y, '0110')) for y in tup]
            for kind, a, K in kids:
                n += 1
                for H in nonbip_cores(K, bip):
                    st.add(H, (C, kind, a))
        items = [(G, s) for G, s in st.items() if s is not None]
        print(n, 'children of the level', T, 'structures;', len(items), 'new distinct',
              'bipartite' if bip else 'non-bipartite', '2-cores; sizes',
              [(G.number_of_nodes(), G.number_of_edges()) for G, _ in items], round(time.time() - t0), 's')
        dump(items, out, lambda s: {'level': T + 1, 'parent': s[0], 'op': [s[1], s[2]]})
    elif mode == 'realize':
        qfix = None
        for a in list(sys.argv):
            if a.startswith('q='):
                qfix = float(a[2:]); sys.argv.remove(a)
        inp, out = sys.argv[2], sys.argv[3]
        seed, nhosts, minv, maxv, budget = map(int, sys.argv[4:9])
        items = json.load(open(inp))
        pats = [nx.Graph([tuple(e) for e in it['edges']]) for it in items]
        wit = [None] * len(pats)
        if len(sys.argv) > 9:
            old = json.load(open(sys.argv[9]))
            assert [it['edges'] for it in old] == [it['edges'] for it in items]
            wit = [it.get('witness') for it in old]
            print('resumed with', sum(w is not None for w in wit), 'witnesses', flush=True)
        rng = random.Random(seed)

        def save():
            for it, w in zip(items, wit):
                it['witness'] = w
            json.dump(items, open(out, 'w'), default=list)

        for hi in range(nhosts):
            if all(w is not None for w in wit):
                break
            while True:
                S, ops = gen(rng, maxv, qfix)
                if len(S[1]) >= minv:
                    break
            m, tup, edges = S
            adj = {v: set() for v in tup}
            for (u, w) in edges:
                adj[u].add(w); adj[w].add(u)
            for i, P in enumerate(pats):
                if wit[i] is not None:
                    continue
                try:
                    mp = find_sub(adj, P, budget)
                except Budget:
                    mp = sat_sub(adj, P)
                if mp is not None:
                    assert len(set(mp.values())) == len(mp) and all(mp[b] in adj[mp[a]] for a, b in P.edges())
                    wit[i] = {'seed': seed, 'host_index': hi, 'ops': ops,
                              'embedding': {str(k): v for k, v in mp.items()}}
                    print(f'  core {i} ({P.number_of_nodes()} v, {P.number_of_edges()} e) in host {hi} ({len(tup)} '
                          f'vertices, {len(ops)} operations) {round(time.time() - t0)} s', flush=True)
            if hi % 100 == 0:
                print(f'host {hi}: {sum(w is not None for w in wit)}/{len(pats)}', round(time.time() - t0), 's',
                      flush=True)
                save()
        save()
        print('realized', sum(w is not None for w in wit), 'of', len(pats), round(time.time() - t0), 's')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
