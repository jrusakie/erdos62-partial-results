"""SAT model for 5-admissible representations of subgraphs of a host graph.

Encoding (own design):
- endpoints: for host vertex v, pointer l_v = endpoint 2v, point r_v = 2v+1;
- pairwise precedence literals lt(x, y) = "x strictly before y":
  * a pair with at least one point gets ONE variable (lt(y,x) = -lt(x,y)),
    so points are pairwise distinct and no pointer equals a point;
  * a pair of pointers gets TWO variables with "not both" (both false = tie);
  * strict weak order axioms on every ordered triple:
      lt(x,y) & lt(y,z) -> lt(x,z)      and      lt(x,z) -> lt(x,y) | lt(y,z);
  * units lt(l_v, r_v);
- edge variables x_e for the host edges (the subgraph F);
- admissibility: either all placements of the derived forbidden patterns
  (eager) or clauses learnt from direct checks against C_5 (lazy);
- 4-chromaticity: lazy 3-colouring cuts.
"""
import itertools
import json
import random
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PAIRS, PIDX, load_closure, build_tables, restrict, canon

from pysat.solvers import Solver

WD = os.path.dirname(os.path.abspath(__file__))   # where patterns.json is


# ----------------------------------------------------------------- hosts
def shift_host(N):
    verts = [(a, b) for a in range(N) for b in range(a + 1, N)]
    vid = {v: i for i, v in enumerate(verts)}
    edges = []
    for a in range(N):
        for b in range(a + 1, N):
            for c in range(b + 1, N):
                edges.append((vid[(a, b)], vid[(b, c)]))
    return verts, edges


def graph_host(edge_list):
    vs = sorted(set(v for e in edge_list for v in e))
    vid = {v: i for i, v in enumerate(vs)}
    return vs, [(vid[a], vid[b]) for a, b in edge_list]


# ----------------------------------------------------------------- model
class RepModel:
    def __init__(self, n, edges, solver='cadical195', allowed=None, log=print, dump=None):
        """n host vertices, host edges (pairs), allowed = vertices that may
        carry edges (others get no edges and are left out of the order)."""
        self.log = log
        self.n = n
        self.allowed = sorted(range(n) if allowed is None else allowed)
        aset = set(self.allowed)
        self.edges = [tuple(sorted(e)) for e in edges if e[0] in aset and e[1] in aset]
        self.eid = {e: i for i, e in enumerate(self.edges)}
        self.adj = {v: set() for v in self.allowed}
        for a, b in self.edges:
            self.adj[a].add(b)
            self.adj[b].add(a)
        self.nv = 0
        self.clauses_added = 0
        self.dump = open(dump, 'w') if dump else None
        self.S = Solver(name=solver)
        # edge variables
        self.xvar = {}
        for e in self.edges:
            self.xvar[e] = self.new()
        # precedence variables over endpoints of allowed vertices
        self.ends = [2 * v for v in self.allowed] + [2 * v + 1 for v in self.allowed]
        self.ends.sort()
        self.lt_var = {}
        nptrpairs = 0
        for x, y in itertools.combinations(self.ends, 2):
            if x % 2 == 0 and y % 2 == 0:
                a, b = self.new(), self.new()
                self.lt_var[(x, y)] = a
                self.lt_var[(y, x)] = b
                self.add([-a, -b])
                nptrpairs += 1
            else:
                p = self.new()
                self.lt_var[(x, y)] = p
                self.lt_var[(y, x)] = -p
        t0 = time.time()
        seen = set()
        ntr = 0
        for x, y, z in itertools.permutations(self.ends, 3):
            for cl in ((-self.lt(x, y), -self.lt(y, z), self.lt(x, z)),
                       (-self.lt(x, z), self.lt(x, y), self.lt(y, z))):
                key = tuple(sorted(cl))
                if key in seen:
                    continue
                if any(-l in key for l in key):
                    continue
                seen.add(key)
                self.add(list(key))
                ntr += 1
        del seen
        for v in self.allowed:
            self.add([self.lt(2 * v, 2 * v + 1)])
        self.log(f'model: {len(self.allowed)} vertices, {len(self.edges)} edges, '
                 f'{len(self.ends)} endpoints, {nptrpairs} pointer pairs, '
                 f'{ntr} weak-order clauses, vars {self.nv} ({time.time() - t0:.1f}s)')

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, cl):
        self.S.add_clause(cl)
        self.clauses_added += 1
        if self.dump:
            self.dump.write(' '.join(map(str, cl)) + ' 0\n')

    def finish_dump(self, path):
        self.dump.close()
        body = self.dump.name
        with open(path, 'w') as out:
            out.write(f'p cnf {self.nv} {self.clauses_added}\n')
            with open(body) as f:
                for line in f:
                    out.write(line)
        import os
        os.remove(body)

    def lt(self, x, y):
        return self.lt_var[(x, y)]

    def x(self, a, b):
        return self.xvar[(a, b) if a < b else (b, a)]

    # ------------------------------------------------ pattern instantiation
    def ot_literals(self, m, V, phi):
        """Literals whose conjunction says: the endpoints of host vertices
        phi[0..k-1] are in order type (m, V), phi[i] being the i-th by point.
        Returns the list of literals of the NEGATION (to put in a clause)."""
        items = []
        for i, (l, r) in enumerate(V):
            items.append((l, 2 * phi[i]))
            items.append((r, 2 * phi[i] + 1))
        items.sort()
        groups = []
        for pos, e in items:
            if groups and groups[-1][0] == pos:
                groups[-1][1].append(e)
            else:
                groups.append((pos, [e]))
        neg = []
        for t in range(len(groups) - 1):
            a, b = groups[t][1][0], groups[t + 1][1][0]
            neg.append(-self.lt(a, b))
        for _, g in groups:
            if len(g) > 1:
                assert all(e % 2 == 0 for e in g), 'tie involving a point'
                for a, b in zip(g, g[1:]):
                    neg.append(self.lt(a, b))
                    neg.append(self.lt(b, a))
        return neg

    def pattern_clause(self, m, V, E, phi):
        cl = self.ot_literals(m, V, phi)
        for i, j in E:
            cl.append(-self.x(phi[i], phi[j]))
        return cl

    def placements(self, k, E):
        nb = [[] for _ in range(k)]
        for i, j in E:
            nb[i].append(j)
            nb[j].append(i)
        order = []
        rem = set(range(k))
        while rem:
            cand = [v for v in rem if any(u in order for u in nb[v])]
            v = min(cand) if cand else min(rem)
            order.append(v)
            rem.remove(v)
        phi = [None] * k
        used = set()

        def rec(t):
            if t == k:
                yield tuple(phi)
                return
            v = order[t]
            placed = [phi[u] for u in nb[v] if phi[u] is not None]
            if placed:
                cands = set(self.adj[placed[0]])
                for w in placed[1:]:
                    cands &= self.adj[w]
                cands = sorted(cands)
            else:
                cands = self.allowed
            for w in cands:
                if w in used:
                    continue
                phi[v] = w
                used.add(w)
                yield from rec(t + 1)
                used.discard(w)
                phi[v] = None
        yield from rec(0)

    def add_patterns(self, patterns, maxk=5):
        t0 = time.time()
        cnt = 0
        for k, m, V, E in patterns:
            if k > maxk:
                continue
            V = [tuple(v) for v in V]
            E = [tuple(e) for e in E]
            for phi in self.placements(k, E):
                self.add(self.pattern_clause(m, V, E, phi))
                cnt += 1
        self.log(f'eager patterns (k<={maxk}): {cnt} clauses ({time.time() - t0:.1f}s)')
        return cnt

    # ------------------------------------------------ degree restriction
    def add_mindeg3(self):
        cnt = 0
        for v in self.allowed:
            L = [self.x(v, u) for u in sorted(self.adj[v])]
            if len(L) <= 2:
                for a in L:
                    self.add([-a])
                    cnt += 1
                continue
            for a in L:
                for b in L:
                    if a == b:
                        continue
                    self.add([-a] + [c for c in L if c != a and c != b])
                    cnt += 1
        self.log(f'min-degree>=3 clauses: {cnt}')

    # ------------------------------------------------ reading a model
    def read(self, model):
        val = set(l for l in model if l > 0)
        F = [e for e in self.edges if self.xvar[e] in val]

        def true(l):
            return (l in val) if l > 0 else (-l not in val)
        rank = {}
        for x in self.ends:
            rank[x] = sum(1 for y in self.ends if y != x and true(self.lt(y, x)))
        # consistency of the weak order with the ranks
        for x in self.ends:
            for y in self.ends:
                if x != y:
                    assert true(self.lt(x, y)) == (rank[x] < rank[y]), 'weak order broken'
        rep = {v: (rank[2 * v], rank[2 * v + 1]) for v in self.allowed}
        return F, rep


# ----------------------------------------------------------------- checker
class Checker:
    """Direct check of 5-admissibility against C_5 (no use of pattern lists)."""

    def __init__(self, maxk=5):
        C = load_closure()
        self.S, self.D = build_tables(C)
        self.maxk = maxk

    def subreal(self, m, V, mask):
        arr = self.D.get((m, V))
        return arr is not None and bool(arr[mask])

    def config(self, T, rep, Fset):
        """T: tuple of host vertices. Returns (m, V, mask, order) where
        order[i] is the host vertex that is i-th by point."""
        (m, V), perm = canon([rep[v] for v in T])
        order = [T[p] for p in perm]
        k = len(T)
        mask = 0
        for b, (i, j) in enumerate(PAIRS[k]):
            a, c = order[i], order[j]
            if ((a, c) if a < c else (c, a)) in Fset:
                mask |= 1 << b
        return m, V, mask, order

    def check(self, rep, F, maxk=None, limit=None):
        """Return the list of minimal violations (order, m, V, Emin) found in
        the representation rep of the graph F; [] iff 5-admissible (for the
        sets of at most maxk vertices of F)."""
        maxk = self.maxk if maxk is None else maxk
        Fset = set(tuple(sorted(e)) for e in F)
        act = sorted(set(v for e in Fset for v in e))
        viols = []
        failing = set()          # failing sets of size < maxk (sorted tuples)
        for k in range(1, maxk + 1):
            newfail = set()
            for T in itertools.combinations(act, k):
                if k > 1 and failing:
                    if any(T[:i] + T[i + 1:] in failing for i in range(k)):
                        if k < maxk:
                            newfail.add(T)
                        continue
                m, V, mask, order = self.config(T, rep, Fset)
                if self.subreal(m, V, mask):
                    continue
                # vertex-minimal (all (k-1)-subsets pass); make it edge-minimal
                emask = mask
                for b in range(len(PAIRS[k])):
                    if emask >> b & 1 and not self.subreal(m, V, emask & ~(1 << b)):
                        emask &= ~(1 << b)
                E = [PAIRS[k][b] for b in range(len(PAIRS[k])) if emask >> b & 1]
                viols.append((tuple(order), m, V, tuple(E)))
                if k < maxk:
                    newfail.add(T)
                if limit and len(viols) >= limit:
                    return viols
            failing |= newfail
        return viols


# ----------------------------------------------------------------- colouring
def three_colouring(vertices, adj, rnd=None):
    """Exact 3-colouring by backtracking (DSATUR order). adj: dict v->set.
    Returns dict or None."""
    vertices = list(vertices)
    colour = {}
    order_cols = [0, 1, 2]

    def select():
        best, bestkey = None, None
        for v in vertices:
            if v in colour:
                continue
            sat = len({colour[u] for u in adj[v] if u in colour})
            deg = sum(1 for u in adj[v] if u not in colour)
            key = (sat, deg, rnd.random() if rnd else -v)
            if bestkey is None or key > bestkey:
                best, bestkey = v, key
        return best

    def rec():
        v = select()
        if v is None:
            return True
        used = {colour[u] for u in adj[v] if u in colour}
        cols = order_cols[:]
        if rnd:
            rnd.shuffle(cols)
        for c in cols:
            if c not in used:
                colour[v] = c
                if rec():
                    return True
                del colour[v]
        return False
    return dict(colour) if rec() else None


def best_cut(model, F, tries=8, seed=0, plain=False):
    """F 3-colourable: return a small set of host edges, one of which every
    4-chromatic subgraph must contain... more precisely the set of host edges
    monochromatic under a 3-colouring that is proper on F (extended to all
    allowed vertices, then improved by local search). Returns None if F is
    not 3-colourable."""
    rnd = random.Random(seed)
    Fset = set(tuple(sorted(e)) for e in F)
    Fadj = {v: set() for v in model.allowed}
    for a, b in F:
        Fadj[a].add(b)
        Fadj[b].add(a)
    act = [v for v in model.allowed if Fadj[v]]
    base = three_colouring(act, Fadj)
    if base is None:
        return None
    if plain:
        # unoptimised cut: proper colouring of F, every other vertex colour 0
        col = dict(base)
        for v in model.allowed:
            col.setdefault(v, 0)
        mono = [e for e in model.edges if col[e[0]] == col[e[1]]]
        assert not any(e in Fset for e in mono)
        return (mono, col)
    best = None
    for t in range(tries):
        col = dict(base) if t == 0 else three_colouring(act, Fadj, rnd)
        for v in model.allowed:
            if v not in col:
                cnt = [0, 0, 0]
                for u in model.adj[v]:
                    if u in col:
                        cnt[col[u]] += 1
                col[v] = min(range(3), key=lambda c: (cnt[c], rnd.random()))
        improved = True
        while improved:
            improved = False
            vs = model.allowed[:]
            rnd.shuffle(vs)
            for v in vs:
                cur = sum(1 for u in model.adj[v] if col[u] == col[v])
                for c in range(3):
                    if c == col[v] or any(col[u] == c for u in Fadj[v]):
                        continue
                    new = sum(1 for u in model.adj[v] if col[u] == c)
                    if new < cur:
                        col[v] = c
                        cur = new
                        improved = True
        mono = [e for e in model.edges if col[e[0]] == col[e[1]]]
        assert not any(e in Fset for e in mono)
        if best is None or len(mono) < len(best[0]):
            best = (mono, dict(col))
    return best
