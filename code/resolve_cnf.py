"""Re-solve a stored DIMACS formula (plain or .gz) with several SAT solvers of python-sat.

usage: resolve_cnf.py FILE.cnf[.gz] SOLVER...   e.g. glucose4 minisat22 cadical195 maplechrono
Used for the final formula of the independent search for Sh_2(10) (proof.md, Computation 4A.17)."""
import sys, time
from pysat.formula import CNF
from pysat.solvers import Solver

f = CNF(from_file=sys.argv[1])
print('formula:', f.nv, 'variables,', len(f.clauses), 'clauses', flush=True)
for name in sys.argv[2:]:
    t = time.time()
    with Solver(name=name, bootstrap_with=f.clauses) as s:
        r = s.solve()
    print(f'{name}: {"SAT" if r else "UNSAT"} in {time.time() - t:.1f} s', flush=True)
