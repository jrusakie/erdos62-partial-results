# Independent review 8: Theorem G(3) and Computation 4A.17 (Sh_2(10))

A fresh Claude Opus 5.5 instance reviewed commit `e195eef`, with the repository read-only and without our
notes, `RESEARCH.md`, `README.md` or the submission text. It was asked to check whether every clause of the
two searches of Computation 4A.17 is valid (so that UNSAT is sound), what `rep5.py learntcheck` checks and
leaves out, whether the controls test what the text says, to re-run the cheap checks and `rep5.py lazyshift
10`, to check that the clauses of the third search (`rules.py shift` with the colouring option) are valid, and
to check the wording. Its report was in Spanish; this file is an English record of it, with what was done.

## Verdict

**Correct, with minor issues.** Nothing it found invalidates Theorem G(3). The clauses of both searches are
valid, and its re-runs reproduce the logs: `rep5.py lazyshift 10` gave the stored log line by line (UNSAT
after 419 iterations, 1892 s, about 0.85 GB of memory).

What it re-ran: `rep5.py learntcheck` (as in the log), `rep5.py lazyshift 9` (UNSAT after 12 iterations),
`rep5.py checkrep` with 4 and 5 on the control graph of the second search (0 and 136 failing sets), and
`rep5.py lazyshift 10` (identical log).

Its own checks:
- a semantic audit of the final formula of the second search: all 368 956 clauses are valid for every
  4-chromatic subgraph of the 3-core with minimum degree 3 and every 5-admissible representation of it, and
  4 invalid clauses injected on purpose are all detected. This is now `code/audit_cnf.py`;
- an exhaustive test of the encoding of `rep5.py`: it accepts each of the 28 775 configurations of $`C_5`$,
  with its order type fixed, and rejects each of the 48 forbidden configurations (40 s). Since every clause
  other than the degree clauses involves at most 5 vertices and only negative edge literals, no such clause
  rejects a sub-realizable situation; the degree clauses hold by minimum degree 3. This is now
  `rep5.py encodingcheck`;
- a random differential test of the encoding against a direct check in $`C_5`$: 12 975 cases with 3 to 9
  vertices, no discrepancy;
- the final formula re-solved with Lingeling (UNSAT in 275.5 s) and CaDiCaL 1.5.3 (UNSAT in 48.9 s);
- no edge of $`C_5`$ violates strict nesting, no 3-vertex configuration of $`C_5`$ violates (I2), and neither the
  forbidden list nor `code/independent/patterns.json` has a configuration with an isolated vertex;
- the auxiliary variables of the cardinality encoding do not collide with the named variables of
  `rep5.py` (16 490 variables, as in the log).

On the questions asked: in the first search, the base encoding excludes no admissible pair (90 positions for
90 endpoints; vertices outside $`F'`$ fit with two new values above all others), the lazy clauses are the
same construction as the eager ones, including equal pointers, and every colouring clause and its image
under $`\sigma`$ is valid. A bug in `placements` could only make the search incomplete (a false solution or more
iterations), never a false UNSAT. The criteria of `learntcheck` are right apart from point 2. The clauses of
the third search are valid; an UNSAT there gives a proof without $`C_5`$ that no 4-chromatic subgraph of
$`\mathrm{Sh}_2(10)`$ lies in $`\mathcal G^{2,0110}`$, but says nothing about 5-admissible representations, and the
search does not impose Rule T.

## Points and what was done

| # | Severity | Point | Done |
|---|---|---|---|
| 1 | must fix | The placeholder `RS_SECTION8` was in `proof.md` (Section 8), and committed. | Replaced by the sentence on the third search. |
| 2 | gap, no effect | `learntcheck` did not require that every vertex of an admissibility clause meets one of its edges. The second search places all 39 vertices of the 3-core, also those outside $`F'`$, so a clause with an isolated vertex would not be justified by its argument. None of the 60 169 records, of the 64 291 pattern clauses of the formula or of the 48 forbidden configurations has one. | The condition is now part of the check, for the records and for `patterns.json`, and the docstring explains it. Re-run: 0 invalid. |
| 3 | unclear | The text justified the lazy method by the completeness of the forbidden list ("describes exactly … loses nothing"), which matters for a solution. For UNSAT what matters is that every added clause is a clause of the eager encoding and that every 5-admissible representation satisfies that encoding. | Rewritten in that order, with `rep5.py encodingcheck` as the direct test. |
| 4 | inaccurate | "Four further solvers" included CaDiCaL 1.9.5, the search's own solver. | Now: five further solvers (Glucose 4, MiniSat 2.2, MapleChrono, Lingeling, CaDiCaL 1.5.3), and CaDiCaL 1.9.5 again from scratch. We re-ran Lingeling and CaDiCaL 1.5.3 ourselves (`data/shift10_independent_resolve.log`). |
| 5 | unclear | The "three controls" did not say what each tests, and none tested the direction that UNSAT depends on: `lazyshift 9` is a consistency check, `lazyshift 10 6 1 4` a real negative control, and `placecheck` tests completeness, which matters for a solution. | The text says what each tests, and `encodingcheck` is added as the control for validity. |
| 6 | incomplete | `learntcheck` checks the records, not the clauses the solver received: the translation from record to clause, the 1150 degree clauses, the 4122 eager placements and the 302 120 order axioms were not checked. | `code/audit_cnf.py` (the reviewer's audit, with an explicit check of at most 5 vertices per pattern clause) checks all 368 956 clauses of the formula; log in `data/shift10_independent_cnf_audit.log`. The second search now rests only on $`C_5`$, the audit and the solvers. |
| 7 | ambiguous | "the conditions on sets of 4 vertices of the subgraph already fail" could be read as "the subgraph fails them". | Now "no longer suffice". |
| 8 | nit | "It records every clause it adds": only those of the loop; the 307 392 initial clauses are only in the formula. | Corrected. |
| 9 | nit | `data/sh10_independent_k4.log` ran `verify_solution.py` on a file that was not stored, and the stored file has another format. | The original solution file is now stored as `data/sh10_independent_k4_runshift.json`, and the log names it. |
| 10a | suggestion | Store the final formula of the first search as well. | Not done: the search is deterministic, and review 8 reproduced its log line by line. |
| 10b | suggestion | Produce and check a DRAT or LRAT certificate for the formula of the second search. | Not done; the text says that no certificate was produced. |
| 10c | suggestion | Section 0 item 9 should say that the 5-vertex conditions come from the computed closure $`C_5`$, not from rules proved by hand. | Done. |

The reviewer's scripts were kept outside the repository, except the two now included as `code/audit_cnf.py`
and `rep5.py encodingcheck`.
