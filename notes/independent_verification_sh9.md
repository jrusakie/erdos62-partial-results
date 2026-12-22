# Independent verification of Theorem G (4-chromatic subgraphs of Sh_2(9))

The first version of Theorem G rested on one SAT search (`rep5.py shift 9 3`, CEGAR over 3-colourings). To
check it, a fresh Claude Opus 5.5 instance re-implemented the search from the definitions. It read
Section 1.4 of `proof.md`, the statements of Lemmas C.1 and C.4, and Section 4A (definitions, Lemma 4A.1,
Corollary 4A.3, Rules R, S, T, Corollary 4A.10). From the code it read only the loader of `closure.py`, and
from the data only `data/closure_C5.jsonl.gz` and the edge lists of the graphs $`A`$ and $`B`$. It did not read
`rep5.py`, `data/forbidden45.json`, `closure_forbidden.py` or our logs. It used at most two processes and
did not modify the repository. While it worked, it was told that the claim had been strengthened to the
conditions on 4 vertices, and that with (I0) and (I2) alone the search should find a graph; its 4-vertex
run had already returned UNSAT before that message. Its report was in Spanish; this file is an English
record of it, with what was done.

## Verdict

**Confirmed**, both the original claim (no 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ has a 5-admissible
representation) and the stronger one (none has a representation whose sets of at most 4 vertices are all
sub-realizable). Three independent lines of evidence:

- **(A) The CEGAR search, re-implemented.** UNSAT in 9 variants of its own encoding: 4 and 5 vertices, eager
  and lazy, three incremental solvers (CaDiCaL 1.9.5, Glucose 4, MapleChrono), with and without the
  minimum-degree reduction, with strong and with plain cuts. The order is encoded by pairwise precedence
  variables (a strict weak order), not integer positions. In lazy mode every proposal is checked directly
  against $`C_5`$ on all sets of at most $`k`$ vertices. Every clause of every final CNF was audited, and each CNF
  was solved again from scratch, as UNSAT, by two or three other solvers (Glucose 4, MapleChrono, Lingeling).
- **(B) A small certificate.** Exactly 33 edges of $`\mathrm{Sh}_2(9)`$ lie in every 4-chromatic subgraph: for
  each, $`\mathrm{Sh}_2(9)-e`$ is 3-colourable, by a stored colouring. They form a graph $`K`$ with 19 vertices.
  $`K`$ has no 4-admissible representation, and it contains `#65`. So the class statement is a corollary of
  Theorem F(1) and the 33 colourings. For 4 vertices the obstruction inside $`K`$ is a graph $`L`$ with 11
  vertices and 16 edges.
- **(C) A route without $`C_5`$.** $`L`$ is excluded by (I0), (I2) and Rules R and S in the host-graph setting
  of Corollary 4A.10; neither rule suffices alone.

Sanity checks: with the conditions on at most 3 vertices only, its search finds a 4-chromatic subgraph
(29 vertices, 64 edges), re-checked by separate code. On fixed graphs its model agrees with the repository:
`#65` is 4-admissible but not 5-admissible, `#58` is not 4-admissible, and $`C_5`$, $`C_7`$, $`C_9`$, $`A`$, $`B`$ are
5-admissible. From $`C_5`$ alone it derived 54 doubly minimal forbidden patterns (3, 3, 6 and 42 with 2, 3, 4
and 5 vertices), none with an isolated vertex; the 6 and the 42 match `proof.md`. Each pattern's clause,
evaluated on every labelled order type of its vertices, blocks exactly its own order type.

Its search needs far fewer iterations than ours (36 to 71 SAT calls instead of about 3 000) because its cuts
are shortened to one to three edges, and the one-edge cuts are exactly the 33 forced edges. With plain cuts
its model needs 2 600 to 3 200 iterations, the same order as ours.

## Limits it stated

1. It took $`C_5`$ as given: it checked closure under restriction, the order types and the counts, not closure
   under the rules (E), (O), (P). Routes (B) and (C) reduce this dependence.
2. It read the proofs of Lemma 4A.1 and Corollary 4A.3 and found no gap, but did not re-verify them in depth.
3. No UNSAT verdict has a checked DRAT proof (no checker was installed). Four solvers, two encodings and the
   small decisive instances (19 and 11 vertices) offset this.

## What was done

- Theorem G was rewritten around route (B): every 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ contains $`K`$,
  and $`K`$ contains `#65` and $`L`$. We reproduced the 33 forced edges and $`K`$ with our own code
  (`code/forced_edges.py`; colourings stored in `data/sh9_forced_colourings.json` and verified without a
  solver), and checked the embedding of `#65` and the inclusion $`L\subseteq K`$.
- We checked $`L`$ with our encodings: `rep5.py graph` with the 4-vertex configurations and `rules.py graph`
  with Rules R and S find no representation, while R alone or S alone does (`data/sh9_L_checks.log`). This
  is item 2 of Theorem G, with its route without $`C_5`$.
- The two CEGAR searches of Computation 4A.14 are kept as further checks that do not use $`K`$.
