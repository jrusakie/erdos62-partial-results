# Independent search code

These scripts were written by the independent verification of the search behind Theorem G
(`notes/independent_verification_sh9.md`), a fresh Claude Opus 5.5 instance. It did not read `rep5.py`,
the forbidden list or our logs; from our code it read only the loader of `closure.py`. The scripts are
included unchanged apart from file paths, and they use only the data file `data/closure_C5.jsonl.gz`.

- `common.py`: reads the closure $`C_5`$ and builds its own tables of sub-realizable configurations.
- `model.py`: the SAT model, with its own encoding. Each pair of endpoints has a precedence variable, instead
  of the integer positions of `rep5.py`. The 5-vertex conditions are checked directly against $`C_5`$, instead
  of through the forbidden list `data/forbidden45.json`.
- `patterns.json`: forbidden patterns that the verification derived from $`C_5`$ itself; those with at most 3
  vertices are added eagerly.
- `run_shift.py`: the CEGAR search for a 4-chromatic subgraph of $`\mathrm{Sh}_2(N)`$ with a 5-admissible
  representation. Every clause it adds is written to `<tag>.learnt.jsonl` with its justification: a
  3-colouring for a colouring cut, or a configuration and its placement for an admissibility clause. The
  final formula is written to `<tag>.cnf`.
- `verify_solution.py`: checks a solution file, if a search finds one.

Outputs go to the current directory. Theorem G(3) of `proof.md` (Computation 4A.17) used:

```
cd /tmp && python /path/to/code/independent/run_shift.py --N 10 --mode lazy --maxk 5 --mindeg 1 --tag sh10_k5
```

This takes about 30 minutes and ends with `UNSAT after 1396 iterations`. Its log is
`data/shift10_independent_k5.log`, its clause record `data/shift10_independent_k5.learnt.jsonl.gz`, and its
final formula `data/shift10_independent_k5.cnf.gz`. `code/resolve_cnf.py` re-solves that formula with other
solvers (`data/shift10_independent_resolve.log`). With `--N 9` the same command takes about 20 seconds and is
also unsatisfiable.
