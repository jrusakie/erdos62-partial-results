# Independent review 5 (Rule T, Lemma 4A.12 and the hand proof for #58)

Rule T (Lemma 4A.8), Lemma 4A.12 and the hand proof that `#58` is not in the class were added after
review 4 started, so a fifth reviewer checked them. The reviewer was a fresh Claude Opus 5.5 instance, told
to be adversarial. It read Section 1.4 of `proof.md`, Lemmas C.1 and C.4, Section 4A from "Configurations"
to Remarks 4A.13, `code/rules.py` and `code/rep5.py`, and used `data/closure_C5.jsonl.gz` and
`data/forbidden45.json` as data. It did not read `notes/`, `RESEARCH.md`, `README.md` or our logs, did not
modify the repository, and used at most two processes. It did not review Remark 4A.13(4), Theorem G or
Computation 4A.14, which were added after its brief. The report was in English; this file records it, with
what was done about each point.

## Verdict

**No serious issue.** Lemma 4A.8 (Rule T), Lemma 4A.12 with fact (M) and both cases of its induction, and
the hand proof for `#58` in Remark 4A.13(2) are correct line by line. Three minor points and several nits.

What the reviewer computed with its own code, written from the text:
1. A generator of $`\mathcal K^{2,0110}`$ from Section 1.4 alone: 8000 structures (up to 980 vertices and 360
   amalgamations), checked for point roles, (I0), (I2), the multitree property and Rules R, S, T. It found
   24 440 064 instances of R, 10 747 259 pairs for S and 643 160 instances of T, with no violation and no
   instance with a repeated vertex. All instances of T have one of the three configurations of $`C_5`$ that
   contain its hypothesis.
2. An independent SAT encoding of Corollary 4A.10, a strict weak order with five solvers and models re-checked
   by brute force. `#65` is excluded with R, S, T and not with R, S; `#58` is excluded with R, S; graph $`A`$
   and 20 000 controls from its own structures are representable. A differential test against `rules.graph`
   on 3000 graphs gave 6000 agreements. Dropping (I2) makes both graphs representable, so (I2) is
   indispensable.
3. Proposition 4A.9 by its own enumeration: 236 and 2752 order types; 977 configurations with 4 vertices, equal
   to $`C_4`$; 27 799, 27 793 and 27 739 with 5 vertices.
4. Remark 4A.11(1), both halves: the 14 configurations (indices 0–5, 22, 23, 42–47) exclude `#65` and none can
   be dropped; the six five-vertex configurations removed by Rule T exclude it with R and S, and none can be
   dropped.
5. Soundness of the stored $`C_5`$: 36.6 million sets of 4 or 5 vertices sampled from 91 559 structures of its
   generator all have their configuration in $`C_5`$. None of the 48 forbidden configurations is
   sub-realizable.
6. Lemma 4A.12 on cycles of length up to 11: 15.5 million cycles with exactly two sources, 9.7 million of
   them of length 6 to 11, without exception. No exception to the conjecture of Remark 4A.13(3) among 588
   million cycles with 3 to 5 sources.
7. The hand proof for `#58`, with its own code: the three 4-cycles, exactly four multitree orientations,
   the sources of the 5-cycle, the classes of equal pointers and the four final arcs.

## Points and what was done

| # | Severity | Point | Done |
|---|---|---|---|
| B.11 | minor | Remark 4A.13(3) said that a cycle with five sources has at most three distinct source pointers. The reviewer found 990 cycles with five sources and four distinct pointers (still two equal), the smallest an 11-cycle in a structure built by 8 amalgamations. | The clause is now restricted to our run, and the counterexamples are mentioned. The conjecture is unaffected. |
| A.32 | minor | The cross-check paragraph calls the check of $`C_5`$ a second proof of the three rules, but `violations` skipped tuples of Rule T with a repeated vertex. | `violations` now counts such tuples separately and `check` reports them: 0 in the random structures and 0 in $`C_5`$ (`data/rules_check.log`). The paragraph says so, and that this proof rests on Lemma 4A.1 and Computation 4A.2. |
| A.21 | minor | What `violations` counts as instances: for Rule S each pair was counted once per common out-neighbour. | Pairs are now counted once (153 568 instead of 336 665); the paragraph says what an instance is for each rule. |
| A.24 | nit | Proposition 4A.9 is computed against the $`k`$-vertex part of $`C_5`$, not $`C_k`$; the sentence before Theorem F should say "$`C_5`$ with at most 3 vertices". | Both fixed; Proposition 4A.9 cites Computation 4A.2 for the equality. |
| A.26 | nit | Corollary 4A.10 re-proves the exclusion, not the absence of a 5-admissible representation. | Title now "a second proof of the exclusion in Theorem F(1)". |
| A.27 | nit | Corollary 4A.10: "is embedded"; the host graph is the induced graph on the image, which is why Rule R may be imposed. | Done. |
| A.28 | nit | Two different "six"s in Remark 4A.11(1). | "the six five-vertex configurations that Rule T removes". |
| B.10(1) | nit | The multitree orientations of Theorem F(2) must also be acyclic. | "so the orientation is acyclic and has at most one directed path between any two vertices". |
| B.10(2) | nit | The orientation of `#58` in Theorem F(2) is case (d) of Remark 4A.13(2). | Said there. |
| B.10(3) | nit | "at most four multitree orientations": exactly four. | "(exactly four, by the computation below)". |
| B.10(4) | nit | Give one tuple of Rule T in Remark 4A.13(2). | Case (b): $`(Z,Z',a,m,b)=(2,0,5,7,1)`$, with its five arcs. |
| A.3, A.5–A.7, A.20, A.22 | nit | Wording in the proof of Lemma 4A.8; Rule T in `graph` over distinct tuples only (equivalent under (I0), (I2)); a second solver. | No change needed: the reviewer's own encodings, with five solvers and all tuples, give the same verdicts. |
| A.25, A.29, A.30 | — | Already fixed in the text during the review. | — |
