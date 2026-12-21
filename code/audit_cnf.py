"""Semantic audit of the final formula of the second search for Sh_2(10) (proof.md, Computation 4A.17).

Written by review 8 (notes/independent_review_8.md), a fresh Claude Opus 5.5 instance, and included with
two changes: paths relative to the repository, and an explicit check that every pattern clause involves at
most 5 vertices.

Claim checked: EVERY clause of the stored formula is satisfied by the intended assignment of every pair
(F', rep), where F' is a 4-chromatic subgraph of the 3-core of Sh_2(10) with minimum degree >= 3 and rep is a
5-admissible representation of F' (vertices of the 3-core outside F' get fresh distinct values above all).
Then the unsatisfiability of the formula proves that no such pair exists.

Only the variable numbering is taken from code/independent/model.py (the formula has no symbol table):
x-variables 1..|E| for the edges of the 3-core (in the loop order a < b < c), then, for each pair (x, y),
x < y, of endpoints (2v = pointer, 2v+1 = point of vertex v, vertices of the 3-core only): two variables
"x<y" and "y<x" if both are pointers, otherwise one variable "x<y". A wrong numbering would make many
clauses fail the audit, so the audit also tests the numbering.

Each clause is classified by its literals and checked semantically:
  A. only order literals, at most 3 endpoints: true in every weak order of those endpoints in which points
     are tied with nothing and l_v < r_v (all such orders are enumerated);
  B. only edge literals, all positive (colouring cut): the 3-core minus these edges is 3-colourable (SAT);
  C. only edge literals, one negative a, the rest positive (degree): some end v of a has at most one edge
     outside {a} and the positive edges, so a in F' forces one of them;
  D. negative edge literals and order literals (pattern): the order literals, negated, force a unique order
     type on the endpoints of the vertices involved; there are at most 5 such vertices; every one of them
     meets one of the edges; and that configuration (order type and edges) is NOT sub-realizable in C_5.
     A clause whose negated order literals cannot hold together in any representation is true anyway.

usage: audit_cnf.py [FILE.cnf.gz]            audit (default data/shift10_independent_k5.cnf.gz)
       audit_cnf.py selftest [FILE.cnf.gz]   the same formula with 4 invalid clauses appended: 4 failures
"""
import gzip, json, sys, os, itertools, collections, time
from pysat.solvers import Solver

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
selftest = bool(args) and args[0] == 'selftest'
if selftest: args = args[1:]
CNF = args[0] if args else os.path.join(REPO, 'data', 'shift10_independent_k5.cnf.gz')
N = 10
t0 = time.time()
verts = [(a, b) for a in range(N) for b in range(a + 1, N)]
vid = {v: i for i, v in enumerate(verts)}
hedges = [(vid[(a, b)], vid[(b, c)]) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
allowed = set(range(len(verts)))
while True:
    deg = collections.Counter()
    for a, b in hedges:
        if a in allowed and b in allowed: deg[a] += 1; deg[b] += 1
    drop = {v for v in allowed if deg[v] < 3}
    if not drop: break
    allowed -= drop
core_edges = [tuple(sorted(e)) for e in hedges if e[0] in allowed and e[1] in allowed]
print(f'3-core: {len(allowed)} vertices, {len(core_edges)} edges')
var = {}            # variable -> ('x', edge) or ('lt', x, y)
nv = 0
for e in core_edges:
    nv += 1; var[nv] = ('x', e)
ends = sorted([2 * v for v in allowed] + [2 * v + 1 for v in allowed])
for x, y in itertools.combinations(ends, 2):
    if x % 2 == 0 and y % 2 == 0:
        nv += 1; var[nv] = ('lt', x, y)
        nv += 1; var[nv] = ('lt', y, x)
    else:
        nv += 1; var[nv] = ('lt', x, y)
print('variables reconstructed:', nv)

C = collections.defaultdict(list)      # the closure C_5
with gzip.open(os.path.join(REPO, 'data', 'closure_C5.jsonl.gz'), 'rt') as f:
    for line in f:
        m, V, E = json.loads(line)
        C[(m, tuple(tuple(x) for x in V))].append(frozenset(tuple(sorted(e)) for e in E))


def subreal(m, V, E):
    E = frozenset(E)
    return any(E <= H for H in C.get((m, V), ()))


def holds(lit, rank):
    t, x, y = var[abs(lit)]
    v = rank[x] < rank[y]
    return v if lit > 0 else not v


def weak_orders(items):
    """all maps rank: items -> {0, 1, ...} onto an initial segment"""
    items = list(items)
    for r in range(1, len(items) + 1):
        for f in itertools.product(range(r), repeat=len(items)):
            if set(f) == set(range(r)):
                yield dict(zip(items, f))


def admissible_order(rank):
    for x in rank:
        if x % 2 == 1 and any(rank[y] == rank[x] for y in rank if y != x): return False
        if x % 2 == 0 and x + 1 in rank and not rank[x] < rank[x + 1]: return False
    return True


WO = {}
def orders_for(endset):
    key = tuple(sorted(endset))
    if key not in WO:
        WO[key] = [r for r in weak_orders(key) if admissible_order(r)]
    return WO[key]


def three_colourable_without(cut):
    cut = set(cut)
    rest = [e for e in core_edges if e not in cut]
    vs = sorted(allowed); idx = {v: i for i, v in enumerate(vs)}
    lit = lambda v, c: 3 * idx[v] + c + 1
    with Solver(name='glucose4') as s:
        for v in vs: s.add_clause([lit(v, c) for c in range(3)])
        for a, b in rest:
            for c in range(3): s.add_clause([-lit(a, c), -lit(b, c)])
        return s.solve()


def invalid_clauses():
    """four clauses that a sound formula must not contain (the self-test)"""
    xv = {e: i + 1 for i, e in enumerate(core_edges)}
    lt = {}
    for v, t in var.items():
        if t[0] == 'lt':
            lt[(t[1], t[2])] = v
            if not (t[1] % 2 == 0 and t[2] % 2 == 0): lt[(t[2], t[1])] = -v
    u, w = core_edges[0]
    return [
        [xv[core_edges[0]]],                                                       # a cut with one edge
        [-xv[(u, w)], -lt[(2*u, 2*w)], -lt[(2*w, 2*w+1)], -lt[(2*w+1, 2*u+1)]],   # forbids a nested 2-vertex type
        [-lt[(2*u, 2*u+1)]],                                                       # forbids l_u < r_u
        [-xv[core_edges[0]]] + [xv[e] for e in core_edges if u in e and e != core_edges[0]][:-2],  # a degree clause missing 2 edges
    ]


inc = collections.defaultdict(set)
for e in core_edges: inc[e[0]].add(e); inc[e[1]].add(e)

stats = collections.Counter(); bad = collections.Counter(); examples = {}
D_by_k = collections.Counter()


def check(cl):
    xl = [l for l in cl if var[abs(l)][0] == 'x']
    tl = [l for l in cl if var[abs(l)][0] == 'lt']
    if not xl:
        endset = set()
        for l in tl: endset |= {var[abs(l)][1], var[abs(l)][2]}
        if len(endset) > 3:
            bad['A: more than 3 endpoints'] += 1; return
        ok = all(any(holds(l, r) for l in tl) for r in orders_for(endset))
        kind = {1: 'A unit', 2: 'A two-literal'}.get(len(tl), 'A three-literal')
        stats[kind] += 1
        if not ok: bad[kind] += 1; examples.setdefault(kind, cl)
    elif not tl:
        neg = [var[-l][1] for l in xl if l < 0]; pos = [var[l][1] for l in xl if l > 0]
        if not neg:
            stats['B cut'] += 1
            if not three_colourable_without(pos): bad['B cut'] += 1; examples.setdefault('B', cl)
        elif len(neg) == 1:
            stats['C degree'] += 1
            a = neg[0]
            if not any(len(inc[v] - {a} - set(pos)) <= 1 for v in a):
                bad['C degree'] += 1; examples.setdefault('C', cl)
        else:
            bad['other edge-only'] += 1; examples.setdefault('other', cl)
    else:
        stats['D pattern'] += 1
        if any(l > 0 for l in xl):
            bad['D: positive edge literal'] += 1; return
        edges = [var[-l][1] for l in xl]
        strict = set(); weak = set()       # the conjunction = the negation of the order literals
        for l in tl:
            _, x, y = var[abs(l)]
            if l < 0: strict.add((x, y))                        # literal not(x<y): conjunct x < y
            elif x % 2 == 0 and y % 2 == 0: weak.add((y, x))    # two pointers, literal x<y: conjunct y <= x
            else: strict.add((y, x))                            # a point involved: conjunct y < x
        endset = set(z for p in strict | weak for z in p)
        vs_end = sorted(set(z // 2 for z in endset))
        vs_edge = sorted(set(v for e in edges for v in e))
        if set(vs_edge) - set(vs_end) or any(not ({2 * v, 2 * v + 1} <= endset) for v in vs_end):
            bad['D: vertex without both endpoints in the order literals'] += 1; examples.setdefault('Dend', cl); return
        if set(vs_end) - set(vs_edge):
            bad['D: isolated vertex'] += 1; examples.setdefault('Diso', cl); return
        if len(vs_end) > 5:
            bad['D: more than 5 vertices'] += 1; examples.setdefault('Dbig', cl); return
        parent = {z: z for z in endset}    # ties: pairs with weak constraints both ways
        def find(z):
            while parent[z] != z: parent[z] = parent[parent[z]]; z = parent[z]
            return z
        for (y, x) in weak:
            if (x, y) in weak: parent[find(x)] = find(y)
        cls = collections.defaultdict(set)
        for z in endset: cls[find(z)].add(z)
        succ = collections.defaultdict(set); indeg = collections.Counter()
        contradictory = False
        for (x, y) in strict:
            a, b = find(x), find(y)
            if a == b: contradictory = True
            elif b not in succ[a]: succ[a].add(b); indeg[b] += 1
        if contradictory:
            stats['D trivially true (contradictory conjunction)'] += 1; return
        order = []; ready = [c for c in cls if indeg[c] == 0]; unique = True
        while ready:                       # unique topological order = every consecutive pair strictly ordered
            if len(ready) > 1: unique = False
            c = ready.pop(); order.append(c)
            for d in succ[c]:
                indeg[d] -= 1
                if indeg[d] == 0: ready.append(d)
        if len(order) != len(cls):
            stats['D trivially true (cyclic conjunction)'] += 1; return
        if not unique:
            bad['D: order type not unique'] += 1; examples.setdefault('Duniq', cl); return
        rank = {z: i for i, c in enumerate(order) for z in cls[c]}
        if not all(rank[y] <= rank[x] for (y, x) in weak) or not admissible_order(rank):
            stats['D trivially true (violates the axioms of a representation)'] += 1; return
        k = len(vs_end)
        byp = sorted(vs_end, key=lambda v: rank[2 * v + 1])
        pos = {v: i for i, v in enumerate(byp)}
        vals = sorted(set(rank.values()))
        V = tuple((vals.index(rank[2 * v]), vals.index(rank[2 * v + 1])) for v in byp)
        E = [tuple(sorted((pos[a], pos[b]))) for a, b in edges]
        D_by_k[k] += 1
        if subreal(len(vals), V, E):
            bad['D: sub-realizable'] += 1; examples.setdefault('Dsub', cl)


with gzip.open(CNF, 'rt') if CNF.endswith('.gz') else open(CNF) as f:
    header = f.readline().split()
    assert header[:2] == ['p', 'cnf'] and int(header[2]) == nv, header
    nclauses = int(header[3])
    nread = 0
    for line in f:
        cl = [int(t) for t in line.split()]
        assert cl[-1] == 0
        check(cl[:-1]); nread += 1
if selftest:
    for cl in invalid_clauses(): check(cl); nread += 1
    nclauses += 4
print(f'clauses in the header {nclauses}; read {nread}')
for k in sorted(stats): print(f'  {k}: {stats[k]}')
print('pattern clauses by number of vertices:', dict(sorted(D_by_k.items())))
print('FAILURES:', dict(bad) if bad else 'none')
for k, cl in examples.items(): print('  example', k, cl[:20])
print(f'{time.time() - t0:.1f} s')
