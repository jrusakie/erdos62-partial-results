"""Rules R, S and T (proof.md, Lemmas 4A.6, 4A.7 and 4A.8) and the exclusions that follow from them.

Arcs are oriented as in Lemma C.1 (outer interval -> inner interval); p(x) is the pointer of x.
  Rule R: if Z -> a, Z -> b, Z' -> b are arcs, Z != Z', p(Z) <= p(Z') and p(Z') < a < p(b), then Z' -> a.
  Rule S: if two distinct vertices have two common out-neighbours, they have the same pointer.
  Rule T: if Z -> a, Z -> b, Z' -> a, Z' -> m, m -> b are arcs and Z != Z', then p(Z) = p(Z').

Modes:
  check SEED N       verify the three rules on N random structures of K^{2,0110} (direct check, independent
                     of the closure), and on all configurations of the closure C_5
  graph EDGES [RULES]  SAT: is there a host graph on the vertices of F, containing F (not necessarily induced),
                     with a representation whose arcs satisfy (I0), (I2) and the given rules?
                     RULES is a subset of RST (default RST)
  special8           run `graph` with RS and with RST on the 84 connected, non-bipartite, special graphs
                     with 8 vertices
  compare            Proposition 4A.9: for k = 2..5, compare the configurations with k vertices that satisfy
                     (I0), (I2) and the rules (R, S; then R, S, T) with the configurations of the closure C_5
  cycles SEED N L    Lemma 4A.12: on N random structures, every cycle of length <= L whose orientation has
                     exactly two sources must have sources with the same pointer; also counts, for cycles with
                     more sources, how many distinct pointers the sources have (Remark 4A.13, a conjecture)
  orient EDGES       Remark 4A.13: number of orientations of F that are multitrees, satisfy Lemma 4A.12 on every
                     cycle of F, and admit pointers strictly increasing along arcs (0 means F is not in the class)
  orient8            run `orient` on the 84 connected, non-bipartite, special graphs with 8 vertices
  need65             Remark 4A.11(1): the 60 five-vertex configurations allowed by (I0), (I2), R, S but not in
                     C_5; forbidding them (as exact host configurations) next to R and S excludes #65; a greedy
                     pass finds an irredundant subset, and it is the set of 6 configurations removed by Rule T
"""
import sys, itertools, random, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from pysat.solvers import Cadical153
import rep5

HERE = __file__.rsplit('/', 1)[0]


def violations(V, arcs):
    """V: dict vertex -> (pointer, point); arcs: set of (outer, inner).
    Returns (instances of the hypothesis of R, violations of R, instances of S, violations of S,
    instances of T, violations of T)."""
    out = {v: set() for v in V}
    for (u, w) in arcs: out[u].add(w)
    inn = {v: set() for v in V}
    for (u, w) in arcs: inn[w].add(u)
    hr = r = hs = s = ht = t = 0
    for Z in V:
        for a, b in itertools.permutations(out[Z], 2):
            if not (V[a][1] < V[b][0]): continue
            for Zp in inn[b]:
                if Zp != Z and V[Z][0] <= V[Zp][0] and V[Zp][0] < V[a][1]:
                    hr += 1; r += a not in out[Zp]
    for b in V:
        for u, v in itertools.combinations(sorted(inn[b]), 2):
            if len(out[u] & out[v]) >= 2:
                hs += 1; s += V[u][0] != V[v][0]
    for m in V:
        for b in out[m]:
            for Zp in inn[m]:
                for a in out[Zp]:
                    if a == m: continue
                    for Z in inn[a] & inn[b]:
                        if Z == Zp or len({Z, Zp, a, b, m}) < 5: continue
                        ht += 1; t += V[Z][0] != V[Zp][0]
    return hr, r, hs, s, ht, t


def check(seed, N):
    from closure import load
    from closure_sound import gen
    rng = random.Random(seed); t0 = time.time(); tot = [0] * 6
    for it in range(N):
        m, tup, edges = gen(rng, 250)
        V = {v: (t[0], v) for v, t in tup.items()}
        arcs = {(u, w) if V[u][0] < V[w][0] else (w, u) for (u, w) in edges}
        tot = [x + y for x, y in zip(tot, violations(V, arcs))]
    print(f'{N} random structures (seed {seed}): rule R: {tot[0]} instances of the hypothesis, {tot[1]} violations;'
          f' rule S: {tot[2]} instances, {tot[3]} violations; rule T: {tot[4]} instances, {tot[5]} violations',
          round(time.time() - t0), 's')
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    bad = ht = 0
    for npts, CV, CE in C:
        V = dict(enumerate(CV))
        arcs = {(i, j) if CV[i][0] < CV[j][0] else (j, i) for (i, j) in CE}
        res = violations(V, arcs)
        bad += res[1] > 0 or res[3] > 0 or res[5] > 0; ht += res[4]
    print(f'closure C_5: {len(C)} configurations, {ht} instances of the hypothesis of rule T,'
          f' {bad} configurations violate rule R, S or T')


def graph(arg, rules='RST', exact=(), quiet=False):
    """exact: configurations (npts, V, E) with 5 vertices, each forbidden as an exact host configuration."""
    V, E = rep5.parse_edges(arg)
    allp = list(itertools.combinations(V, 2))
    M = rep5.Model(V, allp, False, 0, require_all=False)      # host edges: one variable per pair
    for e in E: M.cl.append([M.x[e]])                          # F's edges are host edges
    def arc(u, w):                                             # conjunction: arc u -> w in the host
        e = (min(u, w), max(u, w))
        return [M.x[e], M.d[e] if u == e[0] else -M.d[e]]
    def neg(*arcs_):                                           # the negation of a conjunction of arcs
        return [-l for a_ in arcs_ for l in a_]
    if 'R' in rules:
        for Z, Zp, a, b in itertools.permutations(V, 4):
            hyp = neg(arc(Z, a), arc(Z, b), arc(Zp, b))
            hyp += [M.LT((Zp, 0), (Z, 0)), -M.LT((Zp, 0), (a, 1)), -M.LT((a, 1), (b, 0))]
            for l in arc(Zp, a): M.cl.append(hyp + [l])
    if 'S' in rules:
        for u, v in itertools.combinations(V, 2):
            for a, b in itertools.combinations([w for w in V if w not in (u, v)], 2):
                hyp = neg(arc(u, a), arc(u, b), arc(v, a), arc(v, b))
                M.cl.append(hyp + [-M.LT((u, 0), (v, 0))]); M.cl.append(hyp + [-M.LT((v, 0), (u, 0))])
    if 'T' in rules:
        for Z, Zp, a, b, m in itertools.permutations(V, 5):
            hyp = neg(arc(Z, a), arc(Z, b), arc(Zp, a), arc(Zp, m), arc(m, b))
            M.cl.append(hyp + [-M.LT((Z, 0), (Zp, 0))]); M.cl.append(hyp + [-M.LT((Zp, 0), (Z, 0))])
    for (npts, CV, CE) in exact:                               # same order type and exactly these host edges
        k = len(CV)
        slots = sorted([(i, 0, CV[i][0]) for i in range(k)] + [(i, 1, CV[i][1]) for i in range(k)],
                       key=lambda t: t[2])
        CEs = set(CE)
        for sig in itertools.permutations(V, k):
            c = []
            for s1, s2 in zip(slots, slots[1:]):
                a_, b_ = (sig[s1[0]], s1[1]), (sig[s2[0]], s2[1])
                if s1[2] == s2[2]: c += [M.LT(a_, b_), M.LT(b_, a_)]
                else: c.append(-M.LT(a_, b_))
            for i, j in itertools.combinations(range(k), 2):
                e = (min(sig[i], sig[j]), max(sig[i], sig[j]))
                c.append(-M.x[e] if (i, j) in CEs else M.x[e])
            M.cl.append(c)
    S = Cadical153(bootstrap_with=M.cl)
    ok = S.solve()
    if not quiet:
        print(arg, 'representable' if ok else 'NOT representable',
              f'((I0), (I2), rules {", ".join(rules)}; host edges free)')
    return ok


def special8():
    import io, contextlib, networkx as nx
    from special8 import triangle_free_8
    from special_small import special
    from special8_rep5 import MISSING
    MG = {k: nx.Graph(v) for k, v in MISSING.items()}
    res = {}; fails = 0; n = 0
    for G in triangle_free_8():
        if not special(G): continue
        n += 1
        arg = ','.join(f'{u}-{v}' for u, v in G.edges())
        with contextlib.redirect_stdout(io.StringIO()):
            ok = (graph(arg, 'RS'), graph(arg, 'RST'))
        name = next((k for k, H in MG.items() if nx.is_isomorphic(G, H)), None)
        if name: res[name] = ok
        elif not ok[1]: fails += 1; print('FOUND GRAPH FAILS (bug):', arg)
    print(f'{n} special graphs; of the {n - len(res)} found in random structures, {fails} fail under R, S, T')
    for k in sorted(res):
        print(f'{k}: representable under (I0), (I2), R, S? {res[k][0]};  under (I0), (I2), R, S, T? {res[k][1]}')


def rule_sets(k):
    """The configurations with k vertices allowed by (I0), (I2), R, S, and by (I0), (I2), R, S, T."""
    from closure_forbidden import order_types, nested
    from forbidden_filter import violates
    ok_rs = set(); ok_rst = set(); total = 0
    for npts, V in order_types(k):
        pairs = [(i, j) for i in range(k) for j in range(i + 1, k) if nested(V[i], V[j])]
        for r in range(len(pairs) + 1):
            for Es in itertools.combinations(pairs, r):
                conf = (npts, V, tuple(sorted(Es))); total += 1
                if violates(conf) is not None: continue              # (I0), (I2) and their consequences
                arcs = {(i, j) if V[i][0] < V[j][0] else (j, i) for (i, j) in Es}
                hr, rv, hs, sv, ht, tv = violations(dict(enumerate(V)), arcs)
                if rv == 0 and sv == 0:
                    ok_rs.add(conf)
                    if tv == 0: ok_rst.add(conf)
    return ok_rs, ok_rst, total


def compare():
    from closure import load
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    for k in (2, 3, 4, 5):
        Ck = {c for c in C if len(c[1]) == k}
        ok_rs, ok_rst, total = rule_sets(k)
        print(f'k={k}: {total} configurations (edges only between nested intervals); in the closure: {len(Ck)}')
        for name, ok in (('R, S', ok_rs), ('R, S, T', ok_rst)):
            print(f'   satisfy (I0), (I2), {name}: {len(ok)}; rules but not closure: {len(ok - Ck)};'
                  f' closure but not rules: {len(Ck - ok)}')


def need65():
    from closure import load
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    C5 = {c for c in C if len(c[1]) == 5}
    ok_rs, ok_rst, total = rule_sets(5)
    gap = sorted(ok_rs - C5); removed_by_T = ok_rs - ok_rst
    g65 = '0-1,0-4,0-7,1-2,2-3,2-5,3-7,4-5,5-6,6-7'
    print(f'{len(gap)} configurations allowed by (I0), (I2), R, S but not in C_5; Rule T removes {len(removed_by_T)}')
    print('#65 under (I0), (I2), R, S:', 'representable' if graph(g65, 'RS', quiet=True) else 'NOT representable')
    print(f'#65 under (I0), (I2), R, S and the {len(gap)} forbidden:',
          'representable' if graph(g65, 'RS', gap, quiet=True) else 'NOT representable')
    cur = list(gap)
    for c in gap:
        trial = [d for d in cur if d != c]
        if not graph(g65, 'RS', trial, quiet=True): cur = trial
    print(f'irredundant subset found greedily: {len(cur)} configurations;'
          f' equal to the set removed by Rule T: {set(cur) == removed_by_T}')


def cycles(seed, N, L):
    import collections, networkx as nx
    from closure_sound import gen
    rng = random.Random(seed); t0 = time.time(); stats = collections.Counter(); nv = 0
    for it in range(N):
        m, tup, edges = gen(rng, 250)
        p = {v: t[0] for v, t in tup.items()}; nv += len(tup)
        G = nx.Graph(edges); out = collections.defaultdict(set)
        for (u, w) in edges:
            a, b = (u, w) if p[u] < p[w] else (w, u)
            out[a].add(b)
        for cyc in nx.simple_cycles(G, length_bound=L):
            k = len(cyc)
            srcs = [cyc[i] for i in range(k) if cyc[i - 1] in out[cyc[i]] and cyc[(i + 1) % k] in out[cyc[i]]]
            stats[(len(srcs), len({p[z] for z in srcs}))] += 1
    two = sum(c for (s_, d), c in stats.items() if s_ == 2)
    bad2 = sum(c for (s_, d), c in stats.items() if s_ == 2 and d == 2)
    badall = sum(c for (s_, d), c in stats.items() if s_ >= 2 and d == s_)
    print(f'{N} random structures (seed {seed}, {nv / N:.0f} vertices on average), cycles of length <= {L}')
    print('  (number of sources, number of distinct pointers among them): count', dict(sorted(stats.items())))
    print(f'  Lemma 4A.12: {two} cycles with exactly two sources, {bad2} with different source pointers')
    print(f'  Remark 4A.13: {badall} cycles whose sources all have different pointers', round(time.time() - t0), 's')


def orient(arg):
    import networkx as nx
    V, E = rep5.parse_edges(arg)
    G = nx.Graph(E); cyc = list(nx.simple_cycles(G)); good = 0
    for bits in range(2 ** len(E)):
        arcs = [(u, w) if (bits >> i) & 1 else (w, u) for i, (u, w) in enumerate(E)]
        D = nx.DiGraph(arcs)
        if not nx.is_directed_acyclic_graph(D): continue
        order = list(nx.topological_sort(D)); multi = True
        for s_ in V:                                   # multitree: at most one directed path between two vertices
            npaths = dict.fromkeys(V, 0); npaths[s_] = 1
            for v in order:
                for w in D.successors(v): npaths[w] += npaths[v]
            if max(npaths.values()) > 1: multi = False; break
        if not multi: continue
        par = {v: v for v in V}
        def find(x):
            while par[x] != x: x = par[x]
            return x
        for c in cyc:                                  # Lemma 4A.12: two sources => same pointer
            k = len(c)
            srcs = [c[i] for i in range(k) if D.has_edge(c[i], c[i - 1]) and D.has_edge(c[i], c[(i + 1) % k])]
            if len(srcs) == 2: par[find(srcs[0])] = find(srcs[1])
        Q = nx.DiGraph(); Q.add_nodes_from(find(v) for v in V); loop = False
        for (u, w) in arcs:                            # pointers strictly increase along arcs
            if find(u) == find(w): loop = True; break
            Q.add_edge(find(u), find(w))
        if not loop and nx.is_directed_acyclic_graph(Q): good += 1
    print(f'{arg}: {good} of the {2 ** len(E)} orientations are multitrees compatible with Lemma 4A.12'
          ' and with pointers increasing along arcs')
    return good


def orient8():
    import io, contextlib, networkx as nx
    from special8 import triangle_free_8
    from special_small import special
    from special8_rep5 import MISSING
    MG = {k: nx.Graph(v) for k, v in MISSING.items()}
    res = {}; zero = 0; n = 0
    for G in triangle_free_8():
        if not special(G): continue
        n += 1
        arg = ','.join(f'{u}-{v}' for u, v in G.edges())
        with contextlib.redirect_stdout(io.StringIO()):
            k = orient(arg)
        name = next((nm for nm, H in MG.items() if nx.is_isomorphic(G, H)), None)
        if name: res[name] = k
        elif k == 0: zero += 1; print('FOUND GRAPH WITH NO COMPATIBLE ORIENTATION (bug):', arg)
    print(f'{n} special graphs; of the {n - len(res)} found in random structures, {zero} have no compatible orientation')
    for k in sorted(res): print(f'{k}: {res[k]} compatible orientations')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'check': check(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == 'graph': graph(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'RST')
    elif mode == 'special8': special8()
    elif mode == 'compare': compare()
    elif mode == 'need65': need65()
    elif mode == 'cycles': cycles(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == 'orient': orient(sys.argv[2])
    elif mode == 'orient8': orient8()
    else: raise SystemExit(__doc__)
