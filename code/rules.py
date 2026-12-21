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
  shift N [RULES [K [SEED]]]  Theorem G without the closure: is there a 4-chromatic subgraph F of Sh_2(N), of
                     minimum degree >= 3, and a host graph on the vertices of Sh_2(N) containing F, with a
                     representation whose arcs satisfy (I0), (I2) and the rules (default RS; 'none' for
                     (I0) and (I2) only)?  CEGAR over 3-colourings of F, as in rep5.py shift; with K, the
                     stronger colouring clauses of rep5.py lazyshift (K random colourings per iteration)
  hand65             Remark 4A.13(4): a certificate, checkable by hand line by line, that #65 is not in the
                     class: every multitree orientation of #65 is excluded either by Rule T on its four
                     5-cycles with pointers increasing along arcs, or by Rule R and (I2) at one vertex
  six                Theorem G(2): each of the six forbidden configurations with 4 vertices violates Rule R
                     together with (I0) or with Rule S
  line SEED N MAXV   Proposition 4A.15: on N random structures H (size parameter MAXV), the line digraph
                     L(D_H), with pointer h_1(b) and point b + eps_a at the vertex (a, b), satisfies (I0), (I2)
                     and Rules R, S, T; also counts its sets of 4 and 5 vertices whose configuration is not in
                     C_5, exactly or as a sub-configuration, and checks Lemma 4A.12 on its short cycles
"""
import sys, itertools, random, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from pysat.solvers import Cadical153
import rep5

HERE = __file__.rsplit('/', 1)[0]


def violations(V, arcs):
    """V: dict vertex -> (pointer, point); arcs: set of (outer, inner).
    Returns (instances of the hypothesis of R, violations of R, instances of S, violations of S,
    instances of T, violations of T, hypothesis tuples of T with a repeated vertex).
    An instance of R is a tuple (Z, Z', a, b) satisfying its hypothesis; an instance of S is an unordered
    pair of distinct vertices with at least two common out-neighbours; an instance of T is a tuple
    (Z, Z', a, b, m) of five distinct vertices satisfying its hypothesis.  Tuples (Z, Z', a, b, m) with
    Z != Z' that satisfy the hypothesis of T but repeat a vertex are counted separately (Lemma 4A.8 shows
    that there are none)."""
    out = {v: set() for v in V}
    for (u, w) in arcs: out[u].add(w)
    inn = {v: set() for v in V}
    for (u, w) in arcs: inn[w].add(u)
    hr = r = hs = s = ht = t = rep = 0
    for Z in V:
        for a, b in itertools.permutations(out[Z], 2):
            if not (V[a][1] < V[b][0]): continue
            for Zp in inn[b]:
                if Zp != Z and V[Z][0] <= V[Zp][0] and V[Zp][0] < V[a][1]:
                    hr += 1; r += a not in out[Zp]
    pairs = set()
    for b in V:
        for u, v in itertools.combinations(sorted(inn[b]), 2):
            if len(out[u] & out[v]) >= 2: pairs.add((u, v))
    for (u, v) in pairs:
        hs += 1; s += V[u][0] != V[v][0]
    for m in V:
        for b in out[m]:
            for Zp in inn[m]:
                for a in out[Zp]:
                    for Z in inn[a] & inn[b]:
                        if Z == Zp: continue
                        if len({Z, Zp, a, b, m}) < 5: rep += 1; continue
                        ht += 1; t += V[Z][0] != V[Zp][0]
    return hr, r, hs, s, ht, t, rep


def check(seed, N):
    from closure import load
    from closure_sound import gen
    rng = random.Random(seed); t0 = time.time(); tot = [0] * 7
    for it in range(N):
        m, tup, edges = gen(rng, 250)
        V = {v: (t[0], v) for v, t in tup.items()}
        arcs = {(u, w) if V[u][0] < V[w][0] else (w, u) for (u, w) in edges}
        tot = [x + y for x, y in zip(tot, violations(V, arcs))]
    print(f'{N} random structures (seed {seed}): rule R: {tot[0]} instances of the hypothesis, {tot[1]} violations;'
          f' rule S: {tot[2]} instances, {tot[3]} violations; rule T: {tot[4]} instances, {tot[5]} violations,'
          f' {tot[6]} hypothesis tuples with a repeated vertex', round(time.time() - t0), 's')
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    bad = ht = rep = 0
    for npts, CV, CE in C:
        V = dict(enumerate(CV))
        arcs = {(i, j) if CV[i][0] < CV[j][0] else (j, i) for (i, j) in CE}
        res = violations(V, arcs)
        bad += res[1] > 0 or res[3] > 0 or res[5] > 0; ht += res[4]; rep += res[6]
    print(f'closure C_5: {len(C)} configurations, {ht} instances of the hypothesis of rule T,'
          f' {rep} hypothesis tuples of rule T with a repeated vertex, {bad} configurations violate rule R, S or T')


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
                hr, rv, hs, sv, ht, tv, _ = violations(dict(enumerate(V)), arcs)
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


def verify_found(F, rep):
    """Independent check of a graph found by `shift`: F is not 3-colourable (backtracking, no SAT), it has
    minimum degree >= 3, the representation satisfies (I0) and (I2) on F, and the outer -> inner orientation
    is a multitree (so F is special)."""
    import networkx as nx
    G = nx.Graph(F); vs = sorted(G, key=lambda v: -G.degree(v))
    col = {}
    def bt(i):
        if i == len(vs): return True
        v = vs[i]
        for c in range(3):
            if all(col.get(w) != c for w in G[v]):
                col[v] = c
                if bt(i + 1): return True
                del col[v]
        return False
    three = bt(0)
    l = {v: rep[v][0] for v in G}; r = {v: rep[v][1] for v in G}
    ok_rep = all(l[v] < r[v] for v in G) and len(set(r.values())) == len(r) and not (set(l.values()) & set(r.values()))
    arcs = []
    for u, w in F:
        if l[u] < l[w] and r[w] < r[u]: arcs.append((u, w))
        elif l[w] < l[u] and r[u] < r[w]: arcs.append((w, u))
        else: ok_rep = False
    D = nx.DiGraph(arcs)
    for u in D:
        for v, w in itertools.combinations(list(D.successors(u)), 2):
            if not (r[v] < l[w] or r[w] < l[v]): ok_rep = False
    multi = nx.is_directed_acyclic_graph(D) and all(len(list(nx.all_simple_paths(D, a, b))) <= 1
                                                    for a in D for b in nx.descendants(D, a))
    print(f'verified independently: 3-colourable {three}, minimum degree {min(d for _, d in G.degree())},'
          f' representation valid with (I0) and (I2) {ok_rep}, orientation a multitree (special) {multi}', flush=True)


def shift(N, rules='RS', mindeg=3, extra=None, seed=1):
    """Theorem G, second proof: host edges free, rules R and S (proved by hand), no closure.
    extra=None: one colouring clause per proposed F (as in data/shift9_rules_RS.log).  extra=K: the colouring
    clauses of rep5.colouring_clauses (the SAT colouring and K random ones, each improved by local search,
    and their images under the automorphism (a, b) -> (N-1-b, N-1-a) of Sh_2(N))."""
    from pysat.card import CardEnc, EncType
    t0 = time.time()
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    Esh = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    allp = list(itertools.combinations(V, 2))
    M = rep5.Model(V, allp, False, 0, require_all=False)       # host edges: one variable per pair
    def arc(u, w):
        e = (min(u, w), max(u, w))
        return [M.x[e], M.d[e] if u == e[0] else -M.d[e]]
    def neg(*arcs_):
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
    y = {e: M.pool.id(('y', e)) for e in Esh}                  # edge e of Sh_2(N) belongs to F
    for e in Esh: M.cl.append([-y[e], M.x[e]])                 # F is contained in the host graph
    used = {v: M.pool.id(('used', v)) for v in V}
    inc = {v: [] for v in V}
    for e in Esh:
        for v in e: inc[v].append(y[e]); M.cl.append([-y[e], used[v]])
    for v in V:                                                # minimum degree of F on its vertices
        if len(inc[v]) < mindeg: M.cl.append([-used[v]]); continue
        enc = CardEnc.atleast(lits=inc[v], bound=mindeg, vpool=M.pool, encoding=EncType.seqcounter)
        for c in enc.clauses: M.cl.append([-used[v]] + c)
    S = Cadical153(bootstrap_with=M.cl)
    print(f'N={N}, rules {rules or "none"}: {M.pool.top} variables, {len(M.cl)} clauses, built in {round(time.time() - t0)} s', flush=True)
    nbr = {v: [] for v in V}
    for (u, w) in Esh: nbr[u].append(w); nbr[w].append(u)
    sigma = {(a, b): (N - 1 - b, N - 1 - a) for (a, b) in V}
    rng = random.Random(seed); added = set()
    if extra is not None: print(f'{extra} random colourings per iteration, seed {seed}', flush=True)
    it = 0
    while True:
        if not S.solve():
            print(f'UNSAT after {it} ' + ('iterations' if extra is not None else 'colourings')
                  + f': no 4-chromatic subgraph of Sh_2({N}) with minimum degree >= {mindeg}'
                  f' lies in a host graph with a representation satisfying (I0), (I2)'
                  + (f' and rules {", ".join(rules)}' if rules else ''),
                  round(time.time() - t0), 's', flush=True)
            return
        model = set(l for l in S.get_model() if l > 0)
        F = [e for e in Esh if y[e] in model]
        c = rep5.three_colour(F)
        if c is None:
            print(f'FOUND after {it} ' + ('iterations' if extra is not None else 'colourings')
                  + f': {len(set(v for e in F for v in e))} vertices, {len(F)} edges',
                  round(time.time() - t0), 's', flush=True)
            print('EDGES', [[list(u), list(w)] for (u, w) in F])
            rep = {v: (M.value(model, (v, 0)), M.value(model, (v, 1))) for v in V}
            print('REP', {str(v): rep[v] for v in V})
            verify_found(F, rep)
            return
        if extra is not None:
            for cl in rep5.colouring_clauses(F, V, Esh, nbr, sigma, extra, rng):
                if cl not in added: added.add(cl); S.add_clause([y[e] for e in cl])
            it += 1
            if it % 100 == 0: print(it, 'iterations,', len(added), 'clauses', round(time.time() - t0), 's', flush=True)
            continue
        cf = dict(c)
        free = [v for v in V if v not in c]
        for v in free: cf[v] = 0
        for _ in range(4):
            changed = False
            for v in free:
                cnt = [0, 0, 0]
                for w in nbr[v]: cnt[cf[w]] += 1
                best = min(range(3), key=lambda k: (cnt[k], k != cf[v]))
                if best != cf[v]: cf[v] = best; changed = True
            if not changed: break
        S.add_clause([y[e] for e in Esh if cf[e[0]] == cf[e[1]]])
        it += 1
        if it % 200 == 0: print(it, 'colourings', round(time.time() - t0), 's', flush=True)


def line(seed, N, maxv):
    """Proposition 4A.15 with the intervals [h_1(v), v] of D_H: for N random structures H (grown until they have
    at least a random number of vertices between 10 and maxv; the last amalgamation can roughly double that),
    the line digraph L(D_H) with pointer h_1(b) and point b + eps_a at the vertex (a, b) satisfies (I0), (I2)
    and Rules R, S, T (direct check).  Exploration
    [heuristic]: every set of 4 or 5 vertices of L(D_H) that induces no isolated vertex is checked against
    C_5 (exactly, and for sub-realizability), and Lemma 4A.12 on the cycles of length <= 8."""
    import collections, networkx as nx
    from fractions import Fraction
    from closure import load
    from closure_sound import gen
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    def connected_sets(G, k):
        res = set()
        def ext(S, cand):
            if len(S) == k: res.add(frozenset(S)); return
            for v in list(cand):
                ext(S | {v}, ((cand | {w for w in G[v] if w not in S and w > min(S)}) - {v}) - S)
        for v in G: ext({v}, {w for w in G[v] if w > v})
        return res
    rng = random.Random(seed); tot = collections.Counter(); t0 = time.time()
    for it in range(N):
        m, tup, edges = gen(rng, maxv)
        p = {v: t[0] for v, t in tup.items()}
        verts = sorted(tup); idx = {v: i for i, v in enumerate(verts)}; n = len(verts)
        arcsD = [(u, w) if p[u] < p[w] else (w, u) for (u, w) in edges]
        eps = {v: Fraction(idx[v] + 1, 2 * (n + 1)) for v in verts}       # distinct, below 1/2
        LV = {(a, b): (p[b], b + eps[a]) for (a, b) in arcsD}            # pointer h_1(b), point b + eps_a
        larcs = {((a, b), (b2, c)) for (a, b) in arcsD for (b2, c) in arcsD if b2 == b}
        out = collections.defaultdict(list)
        for (u, w) in larcs: out[u].append(w)
        tot['structures'] += 1; tot['vertices of L(D_H)'] += len(LV)
        tot['(I0) fails'] += not all(LV[u][0] < LV[w][0] < LV[w][1] < LV[u][1] for (u, w) in larcs)
        tot['(I2) fails'] += not all(LV[a][1] < LV[b][0] or LV[b][1] < LV[a][0]
                                     for u in out for a, b in itertools.combinations(out[u], 2))
        tot['pointer = point'] += len({x for x, _ in LV.values()} & {y for _, y in LV.values()})
        hr, r, hs, s_, ht, t, rep = violations(LV, larcs)
        tot['R violations'] += r; tot['S violations'] += s_; tot['T violations'] += t
        G = nx.Graph(); G.add_nodes_from(LV); G.add_edges_from(larcs)
        und = list(larcs); c2 = connected_sets(G, 2); c3 = connected_sets(G, 3)
        sets = {4: connected_sets(G, 4) | {a | b for a, b in itertools.combinations(c2, 2) if not a & b},
                5: connected_sets(G, 5) | {a | b for a in c2 for b in c3 if not a & b}}
        for k in (4, 5):
            for S_ in sets[k]:
                c = rep5.conf_of(LV, und, S_); tot[f'{k}-sets'] += 1
                ms = BY.get((c[0], c[1]), ())
                tot[f'{k}-sets not exactly in C_5'] += frozenset(c[2]) not in ms
                tot[f'{k}-sets not sub-realizable'] += not any(set(c[2]) <= M for M in ms)
        for cyc in nx.simple_cycles(G, length_bound=8):
            L_ = len(cyc)
            srcs = [cyc[i] for i in range(L_) if cyc[i - 1] in out[cyc[i]] and cyc[(i + 1) % L_] in out[cyc[i]]]
            if len(srcs) == 2:
                tot['cycles with two sources'] += 1
                tot['... with different source pointers'] += LV[srcs[0]][0] != LV[srcs[1]][0]
    keys = ['structures', 'vertices of L(D_H)', '(I0) fails', '(I2) fails', 'pointer = point', 'R violations',
            'S violations', 'T violations', '4-sets', '4-sets not exactly in C_5', '4-sets not sub-realizable',
            '5-sets', '5-sets not exactly in C_5', '5-sets not sub-realizable', 'cycles with two sources',
            '... with different source pointers']
    print(f'line digraphs L(D_H) of random structures (seed {seed}):')
    for k in keys: print(f'  {k}: {tot[k]}')
    print(round(time.time() - t0), 's')


def six():
    """Theorem G(2) without C_5: each of the six forbidden configurations with 4 vertices of
    data/forbidden45.json contains arcs Z -> a, Z -> b, Z' -> b satisfying the hypothesis of Rule R; the arc
    Z' -> a that Rule R forces is either impossible by (I0) or gives Z and Z' two common out-neighbours with
    different pointers, against Rule S."""
    import json
    F = json.load(open(HERE + '/../data/forbidden45.json'))
    n4 = 0
    for idx, (npts, CV, CE) in enumerate(F):
        if len(CV) != 4: continue
        n4 += 1
        p = {i: CV[i][0] for i in range(4)}; q = {i: CV[i][1] for i in range(4)}
        arcs = set()
        for (i, j) in CE:
            u, w = (i, j) if p[i] < p[j] else (j, i)
            assert p[u] < p[w] < q[w] < q[u]
            arcs.add((u, w))
        reasons = []
        for Z, Zp, a, b in itertools.permutations(range(4), 4):
            if {(Z, a), (Z, b), (Zp, b)} <= arcs and p[Z] <= p[Zp] < q[a] < p[b] and (Zp, a) not in arcs:
                if not (p[Zp] < p[a] < q[a] < q[Zp]):
                    reasons.append(f"(Z,Z',a,b)=({Z},{Zp},{a},{b}): the forced arc Z'->a violates (I0), p(Z')={p[Zp]} >= p(a)={p[a]}")
                elif p[Z] != p[Zp]:
                    reasons.append(f"(Z,Z',a,b)=({Z},{Zp},{a},{b}): with the forced arc Z'->a, Z and Z' have the common "
                                   f"out-neighbours a, b and pointers {p[Z]} != {p[Zp]}, against Rule S")
        print(f'configuration {idx} {CV} edges {CE}:', '; '.join(reasons) if reasons else 'NOT EXPLAINED')
    print(f'{n4} configurations with 4 vertices')


def hand65():
    """Remark 4A.13(4).  For every multitree orientation of #65, print why it cannot occur in a structure."""
    import networkx as nx
    from networkx.algorithms.isomorphism import GraphMatcher
    E = [(0, 1), (0, 4), (0, 7), (1, 2), (2, 3), (2, 5), (3, 7), (4, 5), (5, 6), (6, 7)]
    V = list(range(8)); G = nx.Graph(E)
    c5 = [c for c in nx.simple_cycles(G) if len(c) == 5]
    auts = list(GraphMatcher(G, G).isomorphisms_iter())
    fmt_arcs = lambda arcs: ' '.join(f'{u}>{w}' for u, w in sorted(arcs))

    def two_paths(arcs):
        """None if the orientation is a multitree; otherwise a witness (a directed cycle or two paths)."""
        D = nx.DiGraph(arcs); D.add_nodes_from(V)
        try:
            return 'directed cycle ' + '>'.join(str(u) for u, _ in nx.find_cycle(D))
        except nx.NetworkXNoCycle:
            pass
        for s_ in V:
            for t in V:
                if s_ != t:
                    P = list(nx.all_simple_paths(D, s_, t))
                    if len(P) > 1:
                        return 'two paths ' + ' and '.join('>'.join(map(str, q)) for q in sorted(P)[:2])
        return None

    multis = []
    for bits in range(2 ** len(E)):
        arcs = [(u, w) if (bits >> i) & 1 else (w, u) for i, (u, w) in enumerate(E)]
        if two_paths(arcs) is None: multis.append(frozenset(arcs))
    print(f'#65 (edges 01,04,07,12,23,25,37,45,56,67): {len(multis)} of the {2 ** len(E)} orientations are'
          f' multitrees; automorphism group of order {len(auts)}; 5-cycles {c5}')
    cls = {}
    for o in multis:
        cls.setdefault(min(tuple(sorted((g[u], g[w]) for u, w in o)) for g in auts), []).append(o)
    rep_of = {o: k for k, os in cls.items() for o in os}
    order = sorted(cls); tally = {'T': 0, 'R': 0, 'none': 0}
    for n, o in enumerate(sorted(multis, key=lambda o: (order.index(rep_of[o]), sorted(o)))):
        D = nx.DiGraph(list(o))
        par = {v: v for v in V}
        def f(x):
            while par[x] != x: x = par[x]
            return x
        eqs = []
        for c in c5:                                    # Rule T (two sources in a 5-cycle of a multitree)
            src = [c[i] for i in range(5) if D.has_edge(c[i], c[i - 1]) and D.has_edge(c[i], c[(i + 1) % 5])]
            assert len(src) == 2
            eqs.append(f'p({src[0]})=p({src[1]})'); par[f(src[0])] = f(src[1])
        head = f'[{n + 1:2d}] class {order.index(rep_of[o]) + 1}: {fmt_arcs(o)} | T: {", ".join(eqs)} |'
        bad = next(((u, w) for u, w in o if f(u) == f(w)), None)
        if bad:
            print(head, f'contradiction: arc {bad[0]}>{bad[1]} with p({bad[0]})=p({bad[1]})'); tally['T'] += 1; continue
        Q = nx.DiGraph([(f(u), f(w)) for u, w in o])
        if not nx.is_directed_acyclic_graph(Q):
            cyc = nx.find_cycle(Q)
            print(head, 'contradiction: pointers would increase strictly around the cycle of classes',
                  ' > '.join('{' + ','.join(str(v) for v in V if f(v) == x) + '}' for x, _ in cyc)); tally['T'] += 1; continue
        found = None
        for Z in V:                                     # Rule R at Z, both orders of J(a), J(b)
            outs = sorted(D.successors(Z))
            for a, b in itertools.combinations(outs, 2):
                def kill(a, b):                         # J(a) < J(b): Z1 -> b, p(Z1) = p(Z) forces Z1 -> a
                    for Z1 in V:
                        if Z1 != Z and D.has_edge(Z1, b) and f(Z1) == f(Z) and not D.has_edge(Z1, a):
                            w = two_paths(list(o) + [(Z1, a)])
                            if w and w.startswith('two paths'): return Z1, w
                    return None
                k1, k2 = kill(a, b), kill(b, a)
                if k1 and k2: found = (Z, a, b, k1, k2); break
            if found: break
        if found:
            Z, a, b, (Z1, w1), (Z2, w2) = found
            print(head, f'R at {Z} (out-neighbours {a},{b}): if J({a})<J({b}) then {Z1}>{a}, {w1};'
                        f' if J({b})<J({a}) then {Z2}>{b}, {w2}'); tally['R'] += 1
        else:
            print(head, 'NOT EXCLUDED'); tally['none'] += 1
    print(f'excluded by Rule T and increasing pointers: {tally["T"]}; by Rule R and (I2): {tally["R"]};'
          f' not excluded: {tally["none"]}; automorphism classes: {len(cls)}')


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
    elif mode == 'hand65': hand65()
    elif mode == 'six': six()
    elif mode == 'line': line(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == 'shift': shift(int(sys.argv[2]), (sys.argv[3] if len(sys.argv) > 3 else 'RS').replace('none', ''),
                                extra=int(sys.argv[4]) if len(sys.argv) > 4 else None,
                                seed=int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    else: raise SystemExit(__doc__)
