"""5-representability (proof.md, Section 4A): necessary conditions for membership in G^{2,0110}.

A *representation* of a graph F assigns to every vertex v a pointer l_v and a point r_v (integers) with
l_v < r_v, all r_v distinct and l_u != r_v (pointers may coincide).  It is *5-admissible* if
  (I0) every edge joins strictly nested intervals (l_u < l_w and r_w < r_u; oriented u -> w),
  (I2) the out-neighbours of every vertex have pairwise disjoint intervals, and
  (C5) for every set T of at most 5 vertices, the configuration of T (order type of its pointers and
       points, plus the edges of F inside T) is sub-realizable in the closure C_5.
If F is a subgraph of the graph of a structure of K^{2,0110}, the positions of the images give a
5-admissible representation (Lemma 4A.1, Lemma C.1, Lemma C.4).  So if F has none, F is not in G^{2,0110}.

Modes:
  graph EDGES [4]    SAT with (C5) encoded eagerly through data/forbidden45.json (the minimal forbidden
                     configurations computed by closure_forbidden.py), e.g. graph 0-1,0-4,0-7,...
                     With the optional argument 4, only the six configurations with 4 vertices are used.
  cegar EDGES        independent method: SAT with (I0), (I2) only; every proposed representation is checked
                     against the closure itself on all sets of 5 vertices, and the order type of a failing
                     set is blocked; repeat.  Uses data/closure_C5.jsonl.gz, not the forbidden list.
  shift N MINDEG [4] is there a 4-chromatic subgraph of Sh_2(N), with minimum degree >= MINDEG, that has a
                     5-admissible representation (eager encoding)?  CEGAR over 3-colourings: every
                     3-colourable candidate is excluded together with all graphs that a greedy extension of
                     its colouring colours properly.  Every 4-chromatic graph contains a 4-critical
                     subgraph, of minimum degree >= 3, so MINDEG = 3 loses nothing.  With the optional
                     argument 4, only the six forbidden configurations with 4 vertices are used (the
                     4-vertex conditions alone).
  lazyshift N [K [SEED [MAXK]]]  the question of shift N 3, with the six 4-vertex configurations encoded eagerly and
                     the 42 with 5 vertices lazily (only the placements that a proposed graph and representation
                     violate); for each 3-colourable candidate, colouring clauses from the SAT colouring and K
                     random colourings (default 6), each improved by local search, and their images under the
                     automorphism (a,b) -> (N-1-b, N-1-a) of Sh_2(N).  Used for Sh_2(10).  MAXK = 4 leaves the
                     5-vertex configurations out (control: then a graph is found for N = 10).
  checkrep FILE K    direct check, without a SAT solver, of a stored graph and representation (JSON with
                     'edges' and 'rep', vertices written 'a,b'): l < r, distinct points, no pointer at a point,
                     (I0), (I2), and sub-realizability in C_5 of every set of at most K vertices
  placecheck FILE    control for lazyshift on a stored graph and representation (as for checkrep): the sets of 5
                     vertices with a placement of a 5-vertex forbidden configuration against those that are not
                     sub-realizable in C_5 (meaningful when no set of at most 4 vertices fails)
  encodingcheck      control for the eager encoding (and so for the clauses of lazyshift): every configuration
                     of C_5 is accepted and each of the 48 forbidden configurations is rejected
  learntcheck FILE N checks every clause in the record FILE (.jsonl or .jsonl.gz) of a search on Sh_2(N) by
                     code/independent/run_shift.py: each colouring cut against its 3-colouring, each
                     admissibility clause against C_5 (not sub-realizable), with this script's code
  need65             Remark 4A.11(1): #65 with the six 4-vertex configurations only, and an irredundant
                     subset of the 48 configurations that still excludes #65 (greedy deletion, in two orders).
"""
import sys, itertools, time, json
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

HERE = __file__.rsplit('/', 1)[0]
FORB = HERE + '/../data/forbidden45.json'
CLOSURE = HERE + '/../data/closure_C5.jsonl.gz'


class Model:
    def __init__(self, V, E, use_forb, mindeg=0, require_all=False, forb_idx=None):
        self.V, self.E = V, E
        self.K = K = 2 * len(V)
        self.pool = pool = IDPool(); self.cl = cl = []
        self.x = {e: pool.id(('x', e)) for e in E}          # edge e is present
        self.d = {e: pool.id(('d', e)) for e in E}          # orientation of e
        self.ep = [(v, 0) for v in V] + [(v, 1) for v in V]  # (v,0) = l_v, (v,1) = r_v
        self.G = {(a, i): pool.id(('G', a, i)) for a in self.ep for i in range(1, K)}  # value(a) >= i
        for a in self.ep:
            for i in range(1, K - 1): cl.append([-self.G[(a, i + 1)], self.G[(a, i)]])
        self.LTc = {}
        for v in V: self.less([], (v, 0), (v, 1))
        for u, v in itertools.combinations(V, 2):
            cl.append([self.LT((u, 1), (v, 1)), self.LT((v, 1), (u, 1))])
        for u in V:
            for v in V:
                cl.append([self.LT((u, 0), (v, 1)), self.LT((v, 1), (u, 0))])
        out_of = {v: [] for v in V}
        for e in E:
            u, w = e; xe, de = self.x[e], self.d[e]
            if require_all: cl.append([xe])
            self.less([xe, de], (u, 0), (w, 0)); self.less([xe, de], (w, 1), (u, 1))
            self.less([xe, -de], (w, 0), (u, 0)); self.less([xe, -de], (u, 1), (w, 1))
            out_of[u].append((xe, de, w)); out_of[w].append((xe, -de, u))
        for u in V:
            for (x1, o1, w1), (x2, o2, w2) in itertools.combinations(out_of[u], 2):
                cl.append([-x1, -o1, -x2, -o2, self.LT((w1, 1), (w2, 0)), self.LT((w2, 1), (w1, 0))])
        if mindeg:
            self.s = {v: pool.id(('s', v)) for v in V}
            inc = {v: [] for v in V}
            for e in E:
                inc[e[0]].append(self.x[e]); inc[e[1]].append(self.x[e])
                cl.append([-self.x[e], self.s[e[0]]]); cl.append([-self.x[e], self.s[e[1]]])
            for v in V:
                if len(inc[v]) < mindeg: cl.append([-self.s[v]]); continue
                enc = CardEnc.atleast(lits=inc[v], bound=mindeg, vpool=pool, encoding=EncType.seqcounter)
                for c in enc.clauses: cl.append([-self.s[v]] + c)
        if use_forb: self.add_forbidden(forb_idx)

    def ge(self, a, i):
        if i <= 0: return True
        if i >= self.K: return False
        return self.G[(a, i)]

    def less(self, cond, a, b):
        """clauses for: cond -> value(a) < value(b)"""
        neg = [-c for c in cond]
        for i in range(self.K):
            p = self.ge(a, i); q = self.ge(b, i + 1)
            if p is False or q is True: continue
            c = list(neg)
            if p is not True: c.append(-p)
            if q is not False: c.append(q)
            self.cl.append(c)

    def LT(self, a, b):
        """literal equivalent to value(a) < value(b)"""
        if (a, b) not in self.LTc:
            t = self.pool.id(('LT', a, b)); self.LTc[(a, b)] = t
            self.less([t], a, b)
            for i in range(1, self.K):                # -t -> value(b) <= value(a)
                self.cl.append([t, -self.G[(b, i)], self.G[(a, i)]])
        return self.LTc[(a, b)]

    def value(self, model, a):
        return sum(1 for i in range(1, self.K) if self.G[(a, i)] in model)

    def add_forbidden(self, forb_idx=None):
        forb = json.load(open(FORB))
        if forb_idx is not None: forb = [forb[i] for i in forb_idx]   # a subset of the 48, by index
        adj = {v: set() for v in self.V}
        eid = {}
        for e in self.E:
            adj[e[0]].add(e[1]); adj[e[1]].add(e[0]); eid[frozenset(e)] = e
        n0 = len(self.cl)
        for (npts, CV, CE) in forb:
            k = len(CV)
            slots = [(i, 0, CV[i][0]) for i in range(k)] + [(i, 1, CV[i][1]) for i in range(k)]
            slots.sort(key=lambda t: t[2])
            rels = [(slots[j], slots[j + 1]) for j in range(2 * k - 1)]
            nb = {i: [] for i in range(k)}
            for (i, j) in CE: nb[i].append(j); nb[j].append(i)
            order = sorted(range(k), key=lambda i: -len(nb[i]))
            seq = [order[0]]
            while len(seq) < k:
                rest = [i for i in range(k) if i not in seq]
                nxt = next((i for i in rest if any(j in seq for j in nb[i])), max(rest, key=lambda i: len(nb[i])))
                seq.append(nxt)
            def rec(t, sig):
                if t == k:
                    yield dict(sig); return
                i = seq[t]
                placed = [j for j in nb[i] if j in sig]
                cands = set.intersection(*(adj[sig[j]] for j in placed)) if placed else set(self.V)
                used = set(sig.values())
                for v in cands:
                    if v in used: continue
                    sig[i] = v
                    yield from rec(t + 1, sig)
                    del sig[i]
            for sig in rec(0, {}):
                # forbid: all edges of the configuration present and the same order type
                c = [-self.x[eid[frozenset((sig[i], sig[j]))]] for (i, j) in CE]
                for (s1, s2) in rels:
                    a = (sig[s1[0]], s1[1]); b = (sig[s2[0]], s2[1])
                    if s1[2] == s2[2]: c += [self.LT(a, b), self.LT(b, a)]
                    else: c.append(-self.LT(a, b))
                self.cl.append(c)
        print('forbidden-configuration clauses:', len(self.cl) - n0, flush=True)


def three_colour(F):
    vs = sorted({v for e in F for v in e}); idx = {v: i for i, v in enumerate(vs)}
    col = lambda v, c: 3 * idx[v] + c + 1
    s = Cadical153()
    for v in vs: s.add_clause([col(v, c) for c in range(3)])
    for (u, w) in F:
        for c in range(3): s.add_clause([-col(u, c), -col(w, c)])
    if F: s.add_clause([col(F[0][0], 0)]); s.add_clause([col(F[0][1], 1)])
    if not s.solve(): return None
    m = set(l for l in s.get_model() if l > 0)
    return {v: next(c for c in range(3) if col(v, c) in m) for v in vs}



def random_colouring(F, rng):
    """a random proper 3-colouring of the graph F (randomized backtracking), or None"""
    adj = {}
    for (u, w) in F: adj.setdefault(u, set()).add(w); adj.setdefault(w, set()).add(u)
    order = list(adj); rng.shuffle(order); order.sort(key=lambda v: -len(adj[v]))
    col = {}
    def bt(i):
        if i == len(order): return True
        v = order[i]; cs = [0, 1, 2]; rng.shuffle(cs)
        for k in cs:
            if all(col.get(w) != k for w in adj[v]):
                col[v] = k
                if bt(i + 1): return True
                del col[v]
        return False
    return dict(col) if bt(0) else None


def improve(c, Fadj, V, nbr, rng):
    """extend the colouring c to all of V, then lower the number of monochromatic edges of the host graph (nbr)
    by local search, keeping c proper on the graph F (Fadj)"""
    cf = dict(c)
    for v in V:
        if v not in cf: cf[v] = rng.randrange(3)
    for _ in range(6):
        changed = False
        vs = list(V); rng.shuffle(vs)
        for v in vs:
            cnt = [0, 0, 0]
            for w in nbr[v]: cnt[cf[w]] += 1
            ok = [k for k in range(3) if all(cf[w] != k for w in Fadj.get(v, ()))]
            best = min(ok, key=lambda k: (cnt[k], k != cf[v]))
            if best != cf[v]: cf[v] = best; changed = True
        if not changed: break
    return cf


def colouring_clauses(F, V, E, nbr, sigma, extra, rng):
    """edge sets of colouring clauses for a 3-colourable F: for the SAT colouring of F and `extra` random ones,
    the edges of the host graph E that are monochromatic under the improved colouring and under its image by
    the automorphism sigma.  Each set is a valid clause for every graph that is not 3-colourable."""
    Fadj = {}
    for (u, w) in F: Fadj.setdefault(u, set()).add(w); Fadj.setdefault(w, set()).add(u)
    out = []
    for c0 in [three_colour(F)] + [random_colouring(F, rng) for _ in range(extra)]:
        if c0 is None: continue
        cf = improve(c0, Fadj, V, nbr, rng)
        for cc in (cf, {v: cf[sigma[v]] for v in V}):
            out.append(tuple(sorted(e for e in E if cc[e[0]] == cc[e[1]])))
    return out

def conf_of(rep, edges, S):
    pts = sorted(set(x for v in S for x in rep[v]))
    idx = {x: j for j, x in enumerate(pts)}
    order = sorted(S, key=lambda v: rep[v][1])
    vm = {v: j for j, v in enumerate(order)}
    nv = tuple((idx[rep[v][0]], idx[rep[v][1]]) for v in order)
    ne = tuple(sorted((min(vm[u], vm[w]), max(vm[u], vm[w])) for (u, w) in edges if u in vm and w in vm))
    return (len(pts), nv, ne)


def parse_edges(arg):
    pairs = [tuple(map(int, p.split('-'))) for p in arg.split(',')]
    V = sorted(set(v for p in pairs for v in p)); E = [tuple(sorted(p)) for p in pairs]
    return V, E


def graph_mode(arg, maxk=5):
    V, E = parse_edges(arg)
    idx = None if maxk == 5 else [i for i, c in enumerate(json.load(open(FORB))) if len(c[1]) <= maxk]
    M = Model(V, E, True, 0, require_all=True, forb_idx=idx)
    S = Cadical153(bootstrap_with=M.cl)
    ok = S.solve()
    what = 'the forbidden configurations' if maxk == 5 else f'the forbidden configurations with at most {maxk} vertices'
    print('representable' if ok else 'NOT representable', f'(eager encoding of {what})')
    if ok:
        model = set(l for l in S.get_model() if l > 0)
        print('REP', {v: (M.value(model, (v, 0)), M.value(model, (v, 1))) for v in V})
    return ok


def cegar_mode(arg):
    sys.path.insert(0, HERE)
    from closure import load
    C = load(CLOSURE)
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    subreal = lambda c: any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ()))
    V, E = parse_edges(arg)
    M = Model(V, E, False, 0, require_all=True)
    S = Cadical153(bootstrap_with=M.cl)
    it = 0; t0 = time.time(); size = min(5, len(V))
    while True:
        if not S.solve():
            print(f'NOT representable (closure checked directly; {it} order types blocked)', round(time.time() - t0), 's')
            return False
        model = set(l for l in S.get_model() if l > 0)
        rep = {v: (M.value(model, (v, 0)), M.value(model, (v, 1))) for v in V}
        bad = next((sub for sub in itertools.combinations(V, size) if not subreal(conf_of(rep, E, sub))), None)
        if bad is None:
            print('representable (closure checked directly):', rep, f'({it} order types blocked)', round(time.time() - t0), 's')
            return True
        slots = sorted([(v, k) for v in bad for k in (0, 1)], key=lambda a: rep[a[0]][a[1]])
        cl = []; n0 = len(M.cl)
        for a, b in zip(slots, slots[1:]):
            if rep[a[0]][a[1]] == rep[b[0]][b[1]]: cl += [M.LT(a, b), M.LT(b, a)]
            else: cl.append(-M.LT(a, b))
        for c2 in M.cl[n0:]: S.add_clause(c2)       # clauses of newly created LT literals
        S.add_clause(cl); it += 1
        if it % 200 == 0: print(it, 'order types blocked', round(time.time() - t0), 's', flush=True)


def shift_mode(N, mindeg, maxk=5):
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    t0 = time.time()
    idx = None if maxk == 5 else [i for i, c in enumerate(json.load(open(FORB))) if len(c[1]) <= maxk]
    M = Model(V, E, True, mindeg, forb_idx=idx)
    S = Cadical153(bootstrap_with=M.cl)
    print(f'N={N}: {M.pool.top} vars, {len(M.cl)} clauses, built in {round(time.time()-t0)} s', flush=True)
    nbr = {v: [] for v in V}
    for (u, w) in E: nbr[u].append(w); nbr[w].append(u)
    it = 0
    while True:
        if not S.solve():
            what = '5-admissible representation' if maxk == 5 else f'representation satisfying the {maxk}-vertex conditions'
            print(f'UNSAT after {it} colourings: no 4-chromatic subgraph of Sh_2({N}) with minimum degree >= {mindeg}'
                  f' has a {what}', round(time.time() - t0), 's', flush=True)
            return
        model = set(l for l in S.get_model() if l > 0)
        F = [e for e in E if M.x[e] in model]
        c = three_colour(F)
        if c is None:
            print(f'FOUND after {it} colourings: {len(set(v for e in F for v in e))} vertices, {len(F)} edges',
                  round(time.time() - t0), 's', flush=True)
            vs = sorted(set(v for e in F for v in e))
            print('EDGES', [[list(u), list(w)] for (u, w) in F])
            print('REP', {str(v): (M.value(model, (v, 0)), M.value(model, (v, 1))) for v in vs})
            return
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
        S.add_clause([M.x[e] for e in E if cf[e[0]] == cf[e[1]]])
        it += 1
        if it % 200 == 0: print(it, 'colourings', round(time.time() - t0), 's', flush=True)



def placements(conf, Fadj, rep):
    """placements of the configuration conf = (npts, CV, CE) into the graph F (adjacency Fadj) whose vertices
    have, under rep, exactly the order type of conf: all edges of conf are edges of F"""
    npts, CV, CE = conf
    k = len(CV)
    nb = {i: [] for i in range(k)}
    for (i, j) in CE: nb[i].append(j); nb[j].append(i)
    slots = sorted([(i, 0, CV[i][0]) for i in range(k)] + [(i, 1, CV[i][1]) for i in range(k)], key=lambda t: t[2])
    seq = [max(range(k), key=lambda i: len(nb[i]))]
    while len(seq) < k:
        rest = [i for i in range(k) if i not in seq]
        seq.append(next((i for i in rest if any(j in seq for j in nb[i])), rest[0]))
    def rec(t, sig):
        if t == k:
            vals = [rep[sig[i]][h] for (i, h, _) in slots]
            if all((vals[j] == vals[j + 1]) if slots[j][2] == slots[j + 1][2] else (vals[j] < vals[j + 1])
                   for j in range(2 * k - 1)):
                yield dict(sig)
            return
        i = seq[t]
        placed = [j for j in nb[i] if j in sig]
        cands = set.intersection(*(Fadj.get(sig[j], set()) for j in placed)) if placed else set(Fadj)
        used = set(sig.values())
        for v in cands:
            if v not in used:
                sig[i] = v
                yield from rec(t + 1, sig)
                del sig[i]
    yield from rec(0, {})


def lazyshift_mode(N, extra=6, seed=1, maxk=5):
    """Is there a 4-chromatic subgraph of Sh_2(N), of minimum degree >= 3, with a 5-admissible representation?
    The six forbidden configurations with 4 vertices are encoded eagerly, as in shift; the 42 with 5 vertices
    lazily: whenever the solver proposes a graph F and a representation, every placement of a 5-vertex
    forbidden configuration into F with the same order type is found, and the clause that the eager encoding
    has for that placement is added.  Colouring clauses: those of colouring_clauses.  With maxk = 4 the
    5-vertex configurations are left out (a control: the 4-vertex conditions alone)."""
    import random
    rng = random.Random(seed)
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    forb = json.load(open(FORB))
    F5 = [c for c in forb if len(c[1]) == 5] if maxk == 5 else []
    t0 = time.time()
    M = Model(V, E, True, 3, forb_idx=[i for i, c in enumerate(forb) if len(c[1]) <= 4])
    S = Cadical153(bootstrap_with=M.cl)
    print(f'N={N}: {M.pool.top} vars, {len(M.cl)} clauses, built in {round(time.time()-t0)} s; {len(F5)} '
          f'configurations with 5 vertices added lazily; {extra} random colourings per iteration, seed {seed}', flush=True)
    nbr = {v: [] for v in V}
    for (u, w) in E: nbr[u].append(w); nbr[w].append(u)
    sigma = {(a, b): (N - 1 - b, N - 1 - a) for (a, b) in V}
    eid = {frozenset(e): e for e in E}
    added = set(); nplace = 0; it = 0
    while True:
        if not S.solve():
            what = '5-admissible representation' if maxk == 5 else 'representation satisfying the 4-vertex conditions'
            print(f'UNSAT after {it} iterations ({len(added)} colouring clauses, {nplace} placement clauses): no '
                  f'4-chromatic subgraph of Sh_2({N}) with minimum degree >= 3 has a {what}',
                  round(time.time() - t0), 's', flush=True)
            return
        model = set(l for l in S.get_model() if l > 0)
        F = [e for e in E if M.x[e] in model]
        rep = {v: (M.value(model, (v, 0)), M.value(model, (v, 1))) for v in V}
        Fadj = {}
        for (u, w) in F: Fadj.setdefault(u, set()).add(w); Fadj.setdefault(w, set()).add(u)
        n0 = len(M.cl); new = []
        for (npts, CV, CE) in F5:
            for sig in placements((npts, CV, CE), Fadj, rep):
                c = [-M.x[eid[frozenset((sig[i], sig[j]))]] for (i, j) in CE]
                slots = sorted([(i, 0, CV[i][0]) for i in range(5)] + [(i, 1, CV[i][1]) for i in range(5)],
                               key=lambda t: t[2])
                for s1, s2 in zip(slots, slots[1:]):
                    a = (sig[s1[0]], s1[1]); b = (sig[s2[0]], s2[1])
                    if s1[2] == s2[2]: c += [M.LT(a, b), M.LT(b, a)]
                    else: c.append(-M.LT(a, b))
                new.append(c)
        for c in M.cl[n0:]: S.add_clause(c)        # clauses of newly created LT literals
        for c in new: S.add_clause(c)
        nplace += len(new)
        if three_colour(F) is not None:
            for cl in colouring_clauses(F, V, E, nbr, sigma, extra, rng):
                if cl not in added: added.add(cl); S.add_clause([M.x[e] for e in cl])
        elif not new:
            vs = sorted(set(v for e in F for v in e))
            print(f'FOUND after {it} iterations: {len(vs)} vertices, {len(F)} edges', round(time.time() - t0), 's')
            print('EDGES', [[list(u), list(w)] for (u, w) in F])
            print('REP', {str(v): rep[v] for v in vs})
            return
        it += 1
        if it % 50 == 0:
            print(it, 'iterations,', len(added), 'colouring clauses,', nplace, 'placement clauses',
                  round(time.time() - t0), 's', flush=True)

def checkrep_mode(path, k):
    sys.path.insert(0, HERE)
    from closure import load
    C = load(CLOSURE)
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    D = json.load(open(path))
    rep = {v: tuple(x) for v, x in D['rep'].items()}
    E = [tuple(e) for e in D['edges']]
    V = sorted(rep)
    ok_rep = all(rep[v][0] < rep[v][1] for v in V) and len({rep[v][1] for v in V}) == len(V) and \
        not ({rep[v][0] for v in V} & {rep[v][1] for v in V})
    arcs = [(u, w) if rep[u][0] < rep[w][0] else (w, u) for (u, w) in E]
    i0 = all(rep[u][0] < rep[w][0] < rep[w][1] < rep[u][1] for (u, w) in arcs)
    out = {v: [] for v in V}
    for (u, w) in arcs: out[u].append(w)
    i2 = all(rep[a][1] < rep[b][0] or rep[b][1] < rep[a][0] for v in V for a, b in itertools.combinations(out[v], 2))
    bad = 0; tot = 0
    for r in range(1, k + 1):
        for S_ in itertools.combinations(V, r):
            c = conf_of(rep, E, S_); tot += 1
            if not any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ())): bad += 1
    print(f'{len(V)} vertices, {len(E)} edges; representation valid {ok_rep}; (I0) {i0}; (I2) {i2};'
          f' sets of at most {k} vertices: {tot}, not sub-realizable in C_5: {bad}')



def placecheck_mode(path):
    """Control for lazyshift: on a stored graph and representation (as for checkrep), the sets of 5 vertices
    that carry a placement of a 5-vertex forbidden configuration (the search of lazyshift) against the sets of
    5 vertices whose configuration is not sub-realizable in C_5 (checked directly, as in checkrep)."""
    sys.path.insert(0, HERE)
    from closure import load
    C = load(CLOSURE)
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    D = json.load(open(path))
    rep = {v: tuple(x) for v, x in D['rep'].items()}
    E = [tuple(e) for e in D['edges']]
    Fadj = {}
    for (u, w) in E: Fadj.setdefault(u, set()).add(w); Fadj.setdefault(w, set()).add(u)
    by_place = set()
    for conf in json.load(open(FORB)):
        if len(conf[1]) == 5:
            for sig in placements(conf, Fadj, rep): by_place.add(frozenset(sig.values()))
    by_closure = set()
    for S_ in itertools.combinations(sorted(rep), 5):
        c = conf_of(rep, E, S_)
        if not any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ())): by_closure.add(frozenset(S_))
    print(f'sets of 5 vertices with a placement of a 5-vertex forbidden configuration: {len(by_place)}; '
          f'not sub-realizable in C_5: {len(by_closure)}; the same sets: {by_place == by_closure}')

def learntcheck_mode(path, N):
    """Check with this script's code every clause recorded by code/independent/run_shift.py (its file
    <tag>.learnt.jsonl, vertices numbered as (a, b) in lexicographic order).  A 4-critical subgraph of
    Sh_2(N) lies in the 3-core of Sh_2(N) (iterated deletion of vertices of degree < 3).  A 'cut' is valid
    if its colouring 3-colours the whole 3-core and every monochromatic edge of the 3-core is in the cut.
    An 'adm' clause is valid if its configuration (order type V of the vertices in 'order', edges E) is a
    configuration of a representation, every vertex meets an edge of E, and it is not sub-realizable in C_5.
    Then, if F' contains these edges, these vertices are vertices of F', and no 5-admissible representation
    of F' has this order type on them, since adding edges keeps a configuration not sub-realizable.  (The
    search also places vertices of the 3-core outside F', so a clause with a vertex outside E would not be
    justified by this argument.)  The patterns of code/independent/patterns.json are checked the same way."""
    import gzip
    sys.path.insert(0, HERE)
    from closure import load
    C = load(CLOSURE)
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = {frozenset(((a, b), (b, c))) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)}
    core = set(V)
    while True:
        deg = {v: sum(1 for e in E if v in e and e <= core) for v in core}
        drop = {v for v in core if deg[v] < 3}
        if not drop: break
        core -= drop
    host = [tuple(e) for e in E if e <= core]
    ncut = nadm = badcut = badadm = 0
    with (gzip.open if path.endswith('.gz') else open)(path, 'rt') as f:
        for line in f:
            d = json.loads(line)
            if d['kind'] == 'cut':
                ncut += 1
                col = {V[int(k)]: c for k, c in d['col'].items()}
                cut = {frozenset((V[a], V[b])) for a, b in d['edges']}
                mono = {frozenset(e) for e in host if col.get(e[0]) == col.get(e[1])}
                ok = set(col) >= core and set(col.values()) <= {0, 1, 2} and cut <= E and mono <= cut
                badcut += not ok
            elif d['kind'] == 'adm':
                nadm += 1
                vs = [V[i] for i in d['order']]
                rep = {vs[i]: tuple(d['V'][i]) for i in range(len(vs))}
                edges = [(vs[i], vs[j]) for i, j in d['E']]
                L = {r[0] for r in rep.values()}; R = [r[1] for r in rep.values()]
                c = conf_of(rep, edges, vs)
                ok = (len(set(vs)) == len(vs) <= 5 and set(vs) <= core and all(frozenset(e) in E for e in edges)
                      and set(vs) == {v for e in edges for v in e}
                      and all(l < r for l, r in rep.values()) and len(set(R)) == len(R) and not (L & set(R))
                      and not any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ())))
                badadm += not ok
            else: raise SystemExit('unknown record ' + line[:80])
    print(f'3-core of Sh_2({N}): {len(core)} vertices, {len(host)} edges')
    print(f'{ncut} colouring cuts, invalid: {badcut}; {nadm} admissibility clauses (configurations without '
          f'isolated vertices, not sub-realizable in C_5), invalid: {badadm}')
    # the patterns that run_shift.py adds eagerly (those with at most 3 vertices) must not be sub-realizable
    pats = json.load(open(HERE + '/independent/patterns.json'))
    bad = {}; tot = {}; big = set()
    for k, m, PV, PE in pats:
        rep = {i: tuple(PV[i]) for i in range(k)}
        L = {r[0] for r in rep.values()}; R = [r[1] for r in rep.values()]
        c = conf_of(rep, [tuple(e) for e in PE], list(range(k)))
        ok = (all(l < r for l, r in rep.values()) and len(set(R)) == k and not (L & set(R)) and c[0] == m
              and set(range(k)) == {v for e in PE for v in e}
              and not any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ())))
        tot[k] = tot.get(k, 0) + 1; bad[k] = bad.get(k, 0) + (not ok)
        if k >= 4: big.add(c)
    print('code/independent/patterns.json, patterns by number of vertices:', dict(sorted(tot.items())),
          '; sub-realizable in C_5, with an isolated vertex, or malformed:', dict(sorted(bad.items())))
    ours = set()
    for npts, CV, CE in json.load(open(FORB)):
        ours.add(conf_of({i: tuple(CV[i]) for i in range(len(CV))}, [tuple(e) for e in CE], list(range(len(CV)))))
    print(f'its {len(big)} patterns with 4 or 5 vertices are the {len(ours)} configurations of data/forbidden45.json:',
          big == ours)

def encodingcheck_mode():
    """Control for the eager encoding (Computation 4A.4), whose clauses lazyshift reuses; suggested and first
    written by review 8.  Every configuration of C_5, taken as a graph with exactly its edges and with its
    order type fixed by assumptions, must be accepted by Model with all 48 forbidden configurations; each of
    the 48 must be rejected.  Every clause of the encoding involves at most 5 vertices and only negative edge
    literals, so the first part shows that no clause rejects a sub-realizable situation: the clauses are
    valid for every 5-admissible representation."""
    import gzip, io, contextlib
    def accepted(k, m, CV, CE):
        vs = list(range(k)); E = [tuple(sorted(e)) for e in CE]
        with contextlib.redirect_stdout(io.StringIO()):
            M = Model(vs, E, True, 0, require_all=True)
        assert m <= M.K
        assum = [M.G[((v, h), i)] if i <= CV[v][h] else -M.G[((v, h), i)]
                 for v in vs for h in (0, 1) for i in range(1, M.K)]
        S = Cadical153(bootstrap_with=M.cl); r = S.solve(assumptions=assum); S.delete()
        return r
    t0 = time.time(); res = {}
    with gzip.open(CLOSURE, 'rt') as f:
        for line in f:
            m, CV, CE = json.loads(line)
            key = (len(CV), accepted(len(CV), m, CV, CE)); res[key] = res.get(key, 0) + 1
    print('configurations of C_5 by (number of vertices, accepted):', dict(sorted(res.items())))
    fr = {}
    for m, CV, CE in json.load(open(FORB)):
        key = (len(CV), accepted(len(CV), m, CV, CE)); fr[key] = fr.get(key, 0) + 1
    print('forbidden configurations by (number of vertices, accepted):', dict(sorted(fr.items())),
          round(time.time() - t0), 's')

def need65_mode():
    """Remark 4A.11(1)."""
    V, E = parse_edges('0-1,0-4,0-7,1-2,2-3,2-5,3-7,4-5,5-6,6-7')
    forb = json.load(open(FORB))
    four = [i for i, c in enumerate(forb) if len(c[1]) == 4]

    import io, contextlib
    def unsat(idx):
        with contextlib.redirect_stdout(io.StringIO()):          # silence the clause counts
            M = Model(V, E, True, 0, require_all=True, forb_idx=idx)
        return not Cadical153(bootstrap_with=M.cl).solve()
    print('#65 with the', len(four), '4-vertex configurations only:', 'NOT representable' if unsat(four) else 'representable')
    print('#65 with all', len(forb), 'configurations:', 'NOT representable' if unsat(list(range(len(forb)))) else 'representable')
    results = []
    for name, order in (('forward', list(range(len(forb)))), ('backward', list(range(len(forb)))[::-1])):
        keep = list(range(len(forb)))
        for i in order:
            trial = [j for j in keep if j != i]
            if unsat(trial): keep = trial
        irredundant = all(not unsat([j for j in keep if j != i]) for i in keep)
        results.append(keep)
        print(f'greedy deletion ({name}): {len(keep)} configurations still exclude #65, indices {keep};',
              f'{sum(1 for i in keep if len(forb[i][1]) == 4)} with 4 vertices; none can be dropped: {irredundant}')
    print('both orders give the same set:', results[0] == results[1])


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'graph': graph_mode(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5)
    elif mode == 'cegar': cegar_mode(sys.argv[2])
    elif mode == 'shift': shift_mode(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 5)
    elif mode == 'need65': need65_mode()
    elif mode == 'checkrep': checkrep_mode(sys.argv[2], int(sys.argv[3]))
    elif mode == 'placecheck': placecheck_mode(sys.argv[2])
    elif mode == 'learntcheck': learntcheck_mode(sys.argv[2], int(sys.argv[3]))
    elif mode == 'encodingcheck': encodingcheck_mode()
    elif mode == 'lazyshift': lazyshift_mode(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 6,
                                             int(sys.argv[4]) if len(sys.argv) > 4 else 1,
                                             int(sys.argv[5]) if len(sys.argv) > 5 else 5)
    else: raise SystemExit(__doc__)
