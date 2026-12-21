"""Independent verification of a solution file (written separately from
model.py / common.py: own parsing of the closure, own canonical form, own
colouring routines).

usage: verify_solution.py SOLUTION.json [maxk]
"""
import gzip
import os
import itertools
import json
import sys

from pysat.solvers import Solver

sol = json.load(open(sys.argv[1]))
maxk = int(sys.argv[2]) if len(sys.argv) > 2 else sol['maxk']
N = sol['N']
F = [tuple(sorted((tuple(a), tuple(b)))) for a, b in sol['F']]
rep = {}
for k, v in sol['rep'].items():
    a, b = k.strip('()').split(',')
    rep[(int(a), int(b))] = (v[0], v[1])
V = sorted(set(x for e in F for x in e))
print(f'F: {len(V)} vertices, {len(F)} edges; checking sets of size <= {maxk}')

# --- F is a subgraph of Sh_2(N)
for u, w in F:
    assert (u[1] == w[0] and u[0] < u[1] < w[1]) or (w[1] == u[0] and w[0] < w[1] < u[1]), (u, w)
    assert max(u + w) < N
assert len(set(F)) == len(F)
print('subgraph of Sh_2(%d): ok' % N)

# --- representation axioms
pts = [rep[v][1] for v in V]
ptrs = [rep[v][0] for v in V]
assert all(rep[v][0] < rep[v][1] for v in V)
assert len(set(pts)) == len(pts)
assert not (set(pts) & set(ptrs))
print('representation axioms: ok')

# --- chromatic number: two methods
adj = {v: set() for v in V}
for u, w in F:
    adj[u].add(w)
    adj[w].add(u)


def colourable_bt(q):
    order = sorted(V, key=lambda v: -len(adj[v]))
    col = {}

    def go(i):
        if i == len(order):
            return True
        v = order[i]
        for c in range(q):
            if all(col.get(u) != c for u in adj[v]):
                col[v] = c
                if go(i + 1):
                    return True
                del col[v]
        return False
    return go(0)


def colourable_sat(q, name):
    idx = {v: i for i, v in enumerate(V)}
    var = lambda v, c: idx[v] * q + c + 1
    with Solver(name=name) as s:
        for v in V:
            s.add_clause([var(v, c) for c in range(q)])
        for u, w in F:
            for c in range(q):
                s.add_clause([-var(u, c), -var(w, c)])
        return s.solve()


r3 = (colourable_bt(3), colourable_sat(3, 'glucose4'), colourable_sat(3, 'minisat22'))
r4 = (colourable_bt(4), colourable_sat(4, 'glucose4'))
print('3-colourable (backtracking, glucose4, minisat22):', r3, ' 4-colourable:', r4)
assert len(set(r3)) == 1 and all(r4)
print('chromatic number', 3 if r3[0] else 4)

# --- admissibility, by brute force over all sets of size <= maxk
sub = {}
with gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'closure_C5.jsonl.gz'), 'rt') as f:
    for line in f:
        m, VV, EE = json.loads(line)
        key = json.dumps([m, VV])
        sub.setdefault(key, []).append(set(tuple(sorted(e)) for e in EE))

Fs = set(F)
bad = 0
checked = 0
for k in range(1, maxk + 1):
    for T in itertools.combinations(V, k):
        T = sorted(T, key=lambda v: rep[v][1])
        values = sorted(set(x for v in T for x in rep[v]))
        rk = {x: i for i, x in enumerate(values)}
        VV = [[rk[rep[v][0]], rk[rep[v][1]]] for v in T]
        EE = set()
        for i in range(k):
            for j in range(i + 1, k):
                if tuple(sorted((T[i], T[j]))) in Fs:
                    EE.add((i, j))
        key = json.dumps([len(values), VV])
        checked += 1
        if not any(EE <= host for host in sub.get(key, [])):
            bad += 1
            if bad <= 5:
                print('NOT sub-realizable:', T, key, sorted(EE))
print(f'sets checked {checked}, not sub-realizable {bad}')

# --- for the <=3 test: the two geometric invariants directly
if maxk == 3:
    ok = True
    for u, w in F:
        (lu, ru), (lw, rw) = rep[u], rep[w]
        if not ((lu < lw < rw < ru) or (lw < lu < ru < rw)):
            ok = False
    for x in V:
        outs = [y for y in adj[x] if rep[x][0] < rep[y][0] and rep[y][1] < rep[x][1]]
        for y, z in itertools.combinations(outs, 2):
            (ly, ry), (lz, rz) = rep[y], rep[z]
            if not (ry < lz or rz < ly):
                ok = False
    print('(I0) strict nesting along edges and (I2) disjoint out-neighbours:', ok)
