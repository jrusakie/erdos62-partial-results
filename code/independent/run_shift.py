"""Search for a 4-chromatic subgraph F of Sh_2(N) with a 5-admissible
(or, with --maxk 4, 4-admissible) representation.

Every clause added in the CEGAR loops is written to <tag>.learnt.jsonl with
its justification, so that the final formula can be audited and re-solved.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import RepModel, Checker, shift_host, best_cut, WD

ap = argparse.ArgumentParser()
ap.add_argument('--N', type=int, default=9)
ap.add_argument('--mode', choices=['eager', 'lazy'], default='lazy')
ap.add_argument('--maxk', type=int, default=5)
ap.add_argument('--solver', default='cadical195')
ap.add_argument('--mindeg', type=int, default=1)
ap.add_argument('--eagerk', type=int, default=3,
                help='lazy mode: patterns with at most this many vertices are added eagerly')
ap.add_argument('--checkall', type=int, default=1,
                help='lazy mode: also check admissibility when F is 3-colourable')
ap.add_argument('--tag', default=None)
ap.add_argument('--plaincuts', type=int, default=0)
args = ap.parse_args()
tag = args.tag or f'shift{args.N}_{args.mode}_k{args.maxk}_{args.solver}_md{args.mindeg}'
OUT = os.getcwd()                      # outputs go to the current directory
LOG = open(f'{OUT}/{tag}.log', 'a')
LEARNT = open(f'{OUT}/{tag}.learnt.jsonl', 'w')


def log(s):
    line = time.strftime('%H:%M:%S ') + s
    print(line, flush=True)
    LOG.write(line + '\n')
    LOG.flush()


log(f'args {vars(args)}')
T0 = time.time()
verts, edges = shift_host(args.N)
n = len(verts)
allowed = list(range(n))
if args.mindeg:
    # vertices that can have degree >= 3 inside the allowed set (iterated)
    while True:
        aset = set(allowed)
        deg = {v: 0 for v in allowed}
        for a, b in edges:
            if a in aset and b in aset:
                deg[a] += 1
                deg[b] += 1
        drop = [v for v in allowed if deg[v] < 3]
        if not drop:
            break
        log(f'dropping vertices of degree < 3: {[verts[v] for v in drop]}')
        allowed = [v for v in allowed if deg[v] >= 3]
M = RepModel(n, edges, solver=args.solver, allowed=allowed, log=log, dump=f'{OUT}/{tag}.cnf.body')
if args.mindeg:
    M.add_mindeg3()
PAT = json.load(open(WD + '/patterns.json'))
if args.mode == 'eager':
    M.add_patterns(PAT, maxk=args.maxk)
else:
    M.add_patterns(PAT, maxk=min(args.eagerk, args.maxk))
CH = Checker(maxk=args.maxk)
log(f'setup done in {time.time() - T0:.1f}s; clauses so far {M.clauses_added}')

it = ncuts = nadm = 0
tsolve = tcheck = 0.0
while True:
    it += 1
    t1 = time.time()
    res = M.S.solve()
    tsolve += time.time() - t1
    if not res:
        log(f'UNSAT after {it} iterations: {ncuts} colouring cuts, {nadm} admissibility '
            f'clauses; solve {tsolve:.1f}s, check {tcheck:.1f}s, total {time.time() - T0:.1f}s')
        break
    F, rep = M.read(M.S.get_model())
    bc = best_cut(M, F, seed=it, plain=bool(args.plaincuts))
    cut = None if bc is None else bc[0]
    viol = []
    if cut is not None:
        M.add([M.xvar[e] for e in cut])
        LEARNT.write(json.dumps({'kind': 'cut', 'edges': cut,
                                 'col': {str(v): c for v, c in bc[1].items()}}) + '\n')
        ncuts += 1
    if args.mode == 'lazy' and (cut is None or args.checkall):
        t1 = time.time()
        viol = CH.check(rep, F)
        tcheck += time.time() - t1
        seen = set()
        for order, m, V, Emin in viol:
            key = (order, Emin)
            if key in seen:
                continue
            seen.add(key)
            M.add(M.pattern_clause(m, V, Emin, order))
            LEARNT.write(json.dumps({'kind': 'adm', 'order': order, 'm': m, 'V': V,
                                     'E': Emin}) + '\n')
            nadm += 1
    if cut is None and not viol:
        # candidate: 4-chromatic and (if lazy) 5-admissible by the checker
        if args.mode == 'eager':
            t1 = time.time()
            viol = CH.check(rep, F)
            tcheck += time.time() - t1
            if viol:
                log(f'EAGER MODEL MISSES A CONSTRAINT: {viol[:5]}')
                break
        out = f'{OUT}/{tag}.solution.json'
        json.dump({'N': args.N, 'maxk': args.maxk,
                   'F': [[list(verts[a]), list(verts[b])] for a, b in F],
                   'rep': {str(verts[v]): rep[v] for v in sorted(set(x for e in F for x in e))}},
                  open(out, 'w'))
        log(f'FOUND after {it} iterations: |E(F)|={len(F)}, '
            f'|V(F)|={len(set(x for e in F for x in e))}; saved {out}; total {time.time() - T0:.1f}s')
        break
    if it % 25 == 0 or it < 10:
        LEARNT.flush()
        log(f'it {it}: |E(F)|={len(F)} cut={len(cut) if cut is not None else None} '
            f'viol={len(viol)} cuts={ncuts} adm={nadm} solve {tsolve:.1f}s check {tcheck:.1f}s')
LEARNT.close()
M.finish_dump(f'{OUT}/{tag}.cnf')
json.dump({'allowed': M.allowed, 'edges': M.edges, 'xvar': {f'{a},{b}': v for (a, b), v in M.xvar.items()},
           'verts': verts}, open(f'{OUT}/{tag}.meta.json', 'w'))
log(f'CNF written: {M.nv} variables, {M.clauses_added} clauses')
