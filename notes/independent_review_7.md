# Independent review 7: Proposition 4A.15, Remark 4A.16 and the N = 10 paragraph

A fresh Claude Opus 5.5 instance reviewed commit `0efbf4d`, with the repository read-only. It was asked to
check by hand Proposition 4A.15 and its proof, to check Remark 4A.16 and the paragraph on
$`\mathrm{Sh}_2(10)`$ in Section 8 against the code and the logs, and to check the stored 34-vertex example with
code of its own, without importing the repository's modules. Its report was in Spanish; this file is an English
record of it, with what was done.

## Verdict

**One error, localised; Proposition 4A.15 and the N = 10 paragraph are correct.** Every step of the proof of
Proposition 4A.15 was checked by hand: distinct points, no pointer at a point, (I0) and the orientation, (I2),
Rules R, S and T, item 1 via Proposition 4A.9, item 2 via Lemma C.5(3) and Remark C.3, "at least 10", and
"exactly 10" (confirmed with its own code). The error is in Remark 4A.16: `rules.py line` does not compute the
representation that the proposition, as stated then, describes.

What the reviewer re-ran, all identical to the stored logs apart from timings: `rules.py line 2 300 45`;
`forced_edges.py verify`, `find 10` and `avoid 10`; `rep5.py checkrep … 4`; `rep5.py graph E` and
`rep5.py graph E 4` (the same representation as the stored one); `rules.py graph E RS`.

Its own code, on the stored example of $`\mathrm{Sh}_2(10)`$: 34 vertices and 77 edges, all in
$`\mathrm{Sh}_2(10)`$, minimum degree 3; not 3-colourable (its own backtracking and Glucose), 4-colourable; it
contains `#65` (map $`0\to34`$, $`1\to46`$, $`2\to68`$, $`3\to36`$, $`4\to45`$, $`5\to56`$, $`6\to35`$, $`7\to23`$). The
representation is valid and satisfies (I0) and (I2). Of the 52 955 sets of at most 4 vertices, none fails
sub-realizability, checked both through Proposition 4A.9 and against $`C_5`$ directly; 89 sets of 5 vertices fail,
as in the log. It also confirmed that $`\mathrm{Sh}_2(10)`$ has no forced edge (33 for $`\mathrm{Sh}_2(9)`$), the
38-vertex graph of `avoid 10`, that the 48 forbidden configurations have no isolated vertex, and that the set
enumeration of `line` agrees with brute force.

## Points and what was done

| # | Severity | Point | Done |
|---|---|---|---|
| 1 | error | Remark 4A.16 said that `rules.py line` uses "the representation of Proposition 4A.15". The code gives the vertex $`(a,b)`$ the pointer $`h_1(b)`$ of $`H`$, so distinct $`b`$ can share a pointer, while the proposition assumed all $`2\vert V(D)\vert`$ endpoints distinct. With all endpoints distinct, on the same structures, (I0), (I2), R, S, T and the 4-vertex sets still pass, but 176 of the 272 436 five-vertex sets are not sub-realizable (1613 in the larger run), and every non-trivial cycle with two sources violates Lemma 4A.12 (4 of 4, and 470 of 470, all of length 8). Counterexamples were given. | The hypothesis of Proposition 4A.15 is now: right endpoints pairwise distinct, no left endpoint equal to a right endpoint, left endpoints may coincide. The proof is unchanged, with $`\delta`$ the least distance between distinct endpoints. For $`D_H`$ the intervals $`[h_1(v),v]`$ qualify, because no point of $`H`$ is both a vertex and a pointer; so the code is an instance. Remark 4A.16 now says that the pointers of $`H`$ are kept and reports the reviewer's numbers for distinct endpoints. |
| 2 | gap | Of the 355 cycles with two sources in Remark 4A.16, 351 are 4-cycles whose sources are arcs into the same vertex, so they share a pointer by construction; only 4 (470 in the larger run) are non-trivial. The reviewer sketched a proof that Lemma 4A.12 holds for $`L(D_H)`$ with the pointers of $`H`$. | Said in Remark 4A.16. The sketched proof is not added: nothing else depends on it. |
| 3 | unclear, overclaim | Section 8: "Local conditions cannot prove it". Only the conditions on 4 vertices and Rules R, S, T are covered by the proposition; the 5-vertex part is heuristic and holds only with the pointers of $`H`$. | Now "The local conditions proved here cannot prove it", and the 5-vertex sentence says "with the pointers of $`H`$". |
| 4 | unclear | "Preserved by line digraphs" (Section 0, item 9, and Section 8): the proposition says that the conditions hold in $`L(D)`$ for every nest-representable $`D`$, whether or not $`D`$ satisfies them. | Now "hold in the line digraph of every nest-representable digraph", also in the README and the submission text. |
| 5 | nit | Item 1: the searches also require minimum degree 3 and 4-chromaticity, and are written for $`\mathrm{Sh}_2(9)`$; the host graph should be $`L(D)[V(F)]`$. | Item 1 now refers to the clauses on the representation and the host graph (for any $`N`$), with host graph $`L(D)[V(F)]`$; the proof says why the rules hold there. |
| 6 | nit | Item 2: the searches need a $`k`$-critical subgraph; Rule T comes from the main statement, not from item 1. | Done. |
| 7 | nit | The label should say that the last sentences of item 2 rest on computations. Optional: item 1 could be done by hand through the six configurations. | Label updated. The optional route is not adopted. |
| 8 | nit | $`D`$ must be finite; "least gap" should be between distinct endpoints. | Done. |
| 9 | nit | `#58` is not a subgraph of $`\mathrm{Sh}_2(N)`$ for $`N\le12`$, so excluding it in `avoid 10` adds nothing. | Section 8 says so; `shift_age.py` shows that `#58` is not a subgraph of any shift graph. |
| 10 | nit | `checkrep` does not check that the graph is 4-chromatic or a subgraph of $`\mathrm{Sh}_2(10)`$; `forced_edges.py verify` does. | Both are cited. |
| 11 | nit | `forced_edges.py find 10` needs the argument `OUT.json`. | Fixed in `proof.md` and `RESEARCH.md`. |
| 12 | unclear | "Review 6 found the graph with its own encoding" is not recorded in `notes/independent_review_6.md`; the JSON note repeats it. | Corrected: we found it by running, for $`N=10`$, the search code that review 6 wrote for its own checks. Our own `rep5.py lazyshift 10 6 1 4` finds another such graph, with 32 vertices (`data/sh10_lazyshift_k4.log`). The JSON note is corrected. |
| 13 | nit, code | The docstring of `rules.py line` said "at most MAXV vertices", but structures can be larger (up to 87 and 130). | Docstring corrected. |
| — | overclaim | The heuristic evidence of Remark 4A.16 is weak: every sampled $`L(D_H)`$ is at most 3-chromatic. | Said in Remark 4A.16. The reviewer's remark that a 4-chromatic $`L(D_H)`$ needs $`\chi(D_H)\ge9`$ is not used: $`\chi(L(D))\ge\log_2\chi(D)`$ makes $`\chi(D_H)\ge9`$ sufficient, not necessary. |

The reviewer's scripts were kept outside the repository.
