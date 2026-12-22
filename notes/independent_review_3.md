# Independent review 3 (Lemma C.5 only)

Lemma C.5 was added after review 2 had been commissioned, so a third reviewer checked it separately. The
reviewer was a fresh Claude Opus 5.5 subagent. It received the lemma (statement, proof and description of the
computer check), the parts of `proof.md` it depends on (§1.4, the paragraph of §2 on chromatic numbers, and
Lemma C.1, Remark C.3 and Lemma C.4) and the script `code/interval_rep.py`. It did not receive the research
log, the README, the submission text or the other reviews. The report was in Spanish. This file is an English
record of it, with what was done about each point.

## Verdict

**Correct with touch-ups** ("correcto con retoques"). No mathematical error was found.

| Point | Verdict |
|---|---|
| (a) Item 1: nest-representable implies multitree; structures are nest-representable | correct (touch-up 4) |
| (b) The perturbation argument in item 2 | correct; it covers the arcs of $`L(D)`$ and the pairs of out-neighbours; $`l<r`$ was not stated (touch-ups 2, 3) |
| (c) Item 3 and the deduction from Conjecture L | correct (touch-ups 1, 5) |
| (d) `interval_rep.py` decides nest-representability exactly | yes |
| (e) Strength and wording | touch-ups 1, 5, 6 |

What the reviewer ran (at most one core):
- `linedigraph 1`, `2` and `3`: all checks `True`.
- `check8`: 84 of 84.
- `test` on the 5-cycle: `True`; the witness was checked by hand.
- `representation` was compared with two independent brute-force procedures on 6 000 random digraphs, with
  0 mismatches. One tries every choice of alternatives with networkx; the other tries every permutation of
  the endpoints, for $`n\le4`$.
- The unperturbed rule $`J((a,b))=J(b)`$ was tested on 200 structures and 2 000 digraphs, with 0 failures.

Why (d) is exact, in the reviewer's words (summarised):
- adding $`x<y`$ is refused exactly when it closes a cycle, and the transitive closure is maintained;
- skipping an alternative that is already implied is sound;
- the backtracking is complete;
- the numbering by number of predecessors is strictly monotone;
- `verify` certifies every positive answer.

## Points and how they were handled

1. *(3) proves $`\chi\ge4`$, not $`\chi=4`$; better to state it for every $`k`$.* Done: item 3 now gives, for every
   $`k`$, a graph of chromatic number exactly $`k`$, by deleting vertices.
2. *The perturbation in (2) is unnecessary: $`J((a,b)):=J(b)`$ already works.* Done: the proof now uses $`J(b)`$,
   and the perturbation is kept only as a remark (it gives distinct right endpoints). `interval_rep.py
   linedigraph` now checks both versions.
3. *(2) did not check $`l<r`$.* Moot with $`J(b)`$, which inherits $`l_b<r_b`$.
4. *Details in (1).* Done: the proof now says why neither path is an initial segment of the other, and
   identifies the points of $`H`$ with $`0,\dots,|V|-1`$ so that $`J(v)`$ is a real interval.
5. *The paragraph on Conjecture L cited Lemma C.5(3), which is not needed there.* Done: it now cites
   Section 2 and Remark C.3, "as in the proof of Lemma C.5(3)".
6. *Wording.* Done:
   - $`\mathrm{Sh}_2(|U|)`$ instead of $`\mathrm{Sh}_2(|V(H)|)`$;
   - the check of the 84 graphs is presented as a separate observation (now: "among connected, non-bipartite
     graphs on 8 vertices, Lemma C.4 excludes nothing that Lemma C.1 does not already exclude");
   - "the invariants of Lemmas C.1 and C.4" is made precise as "has a nest-representable orientation".

The reviewer also noted that the converse of (1) fails for a fixed orientation. It found a multitree on 13
vertices that is not nest-representable with that orientation. The lemma claims only one direction, so
nothing was changed.
