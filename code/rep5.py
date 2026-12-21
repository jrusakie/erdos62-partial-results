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
  graph EDGES        SAT with (C5) encoded eagerly through data/forbidden45.json (the minimal forbidden
                     configurations computed by closure_forbidden.py), e.g. graph 0-1,0-4,0-7,...
  cegar EDGES        independent method: SAT with (I0), (I2) only; every proposed representation is checked
                     against the closure itself on all sets of 5 vertices, and the order type of a failing
                     set is blocked; repeat.  Uses data/closure_C5.jsonl.gz, not the forbidden list.
  shift N MINDEG     is there a 4-chromatic subgraph of Sh_2(N), with minimum degree >= MINDEG, that has a
                     5-admissible representation (eager encoding)?  CEGAR over 3-colourings: every
                     3-colourable candidate is excluded together with all graphs that a greedy extension of
                     its colouring colours properly.  Every 4-chromatic graph contains a 4-critical
                     subgraph, of minimum degree >= 3, so MINDEG = 3 loses nothing.
"""
import sys, itertools, time, json
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

HERE = __file__.rsplit('/', 1)[0]
FORB = HERE + '/../data/forbidden45.json'
CLOSURE = HERE + '/../data/closure_C5.jsonl.gz'


class Model:
    def __init__(self, V, E, use_forb, mindeg=0, require_all=False):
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
        if use_forb: self.add_forbidden()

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

    def add_forbidden(self):
        forb = json.load(open(FORB))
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


def graph_mode(arg):
    V, E = parse_edges(arg)
    M = Model(V, E, True, 0, require_all=True)
    S = Cadical153(bootstrap_with=M.cl)
    ok = S.solve()
    print('representable' if ok else 'NOT representable', '(eager encoding of the forbidden configurations)')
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


def shift_mode(N, mindeg):
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    t0 = time.time()
    M = Model(V, E, True, mindeg)
    S = Cadical153(bootstrap_with=M.cl)
    print(f'N={N}: {M.pool.top} vars, {len(M.cl)} clauses, built in {round(time.time()-t0)} s', flush=True)
    nbr = {v: [] for v in V}
    for (u, w) in E: nbr[u].append(w); nbr[w].append(u)
    it = 0
    while True:
        if not S.solve():
            print(f'UNSAT after {it} colourings: no 4-chromatic subgraph of Sh_2({N}) with minimum degree >= {mindeg}'
                  ' has a 5-admissible representation', round(time.time() - t0), 's', flush=True)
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


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'graph': graph_mode(sys.argv[2])
    elif mode == 'cegar': cegar_mode(sys.argv[2])
    elif mode == 'shift': shift_mode(int(sys.argv[2]), int(sys.argv[3]))
    else: raise SystemExit(__doc__)
