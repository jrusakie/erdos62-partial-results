# Independent review 6 (Theorem G)

Theorem G and Remark 4A.13(4) were added after review 5 started, so a sixth reviewer checked them. The
reviewer was a fresh Claude Opus 5.5 instance, told to be adversarial. Its brief was Theorem G, Computation
4A.14, Remark 4A.13(4), Theorem F(2), items 8 and 9 of Section 0 and Section 8 of `proof.md`, with the code
behind them (`rep5.py`, `rules.py`), taking the earlier lemmas as given. It did not read `RESEARCH.md`,
`notes/`, `README.md`, the submission text, `forced_edges.py` or the files on the forced edges. It did not
modify the repository and ran one process at a time. Its report was in English; this file records it, with
what was done about each point.

`proof.md` changed while the review ran: Theorem G was rewritten around the 33 forced edges (see
`notes/independent_verification_sh9.md`). The reviewer re-read the new version and checked its claims about
$`K`$ and $`L`$ with its own code.

## Verdict

**Minor issues; no mathematical error**, in the version it was given or in the rewritten one.

What the reviewer reproduced with the repository's code, identical to the stored logs apart from timings:
`rep5.py shift 9 3 4` (UNSAT after 3205 colourings), `rules.py shift 9 none` (the same 25-vertex graph and
representation) and `rules.py hand65`.

What it computed with its own code:
1. *The #65 shortcut, found independently before it saw the rewrite.* Two SAT searches (networkx with
   Glucose, and its own backtracking with CaDiCaL) show that every 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$
   with minimum degree at least 3 contains a copy of `#65`. `#58` has no copy in $`\mathrm{Sh}_2(9)`$. The
   25-vertex example contains `#65`.
2. *$`K`$ and $`L`$, for the rewritten text.* Exactly 33 edges $`e`$ have $`\mathrm{Sh}_2(9)-e`$ 3-colourable; they
   are the edges of $`K`$. The stated map of `#65` into $`K`$ is an embedding, $`L\subseteq K`$, and $`L`$ has a
   representation with (I0) and (I2) but none that avoids the six 4-vertex configurations.
3. *Computation 4A.14 re-implemented from scratch* (`indep_shift.py`): a total preorder with one variable per
   ordered pair of endpoints, naive degree clauses, placements by brute force, Glucose 4 and a different
   colour extension. With (I0) and (I2) only it finds a 4-chromatic subgraph (28 vertices); with the six
   configurations it is UNSAT after 825 colourings. A cross-check against `rep5.Model` agrees on `#58`,
   `#65`, the 25-vertex graph and 30 subgraphs of random structures.
4. *The six 4-vertex configurations, re-derived from `data/closure_C5.jsonl.gz`:* identical to entries 0–5
   of `data/forbidden45.json`. For at most 3 vertices, sub-realizable is equivalent to (I0) and (I2).
5. *Remark 4A.13(4) by hand and by its own code:* 44 multitree orientations in 8 classes; 24 excluded by
   Rule T, 20 by Rule R and (I2), none left. Both orientations of Theorem F(2) are multitrees.
6. *$`N=10`$:* a 4-chromatic subgraph of $`\mathrm{Sh}_2(10)`$ with 38 vertices and minimum degree 3 contains no
   copy of `#65`; so from $`N=10`$ on Theorem F alone does not decide the question.

## Points and what was done

| # | Severity | Point | Done |
|---|---|---|---|
| 1 | minor | Theorem G follows from Theorem F(1), since every 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ contains `#65`. Say so in Section 0, in "What remains open" and in Section 8, and say that $`N=9`$ is degenerate; at $`N=10`$ the shortcut fails. | Section 0 item 9 now gives the short proof first and says what Theorem G does not indicate. Section 8 reports $`N=10`$: no forced edge, and a 4-chromatic subgraph without `#65`, `#58` or $`L`$ (`forced_edges.py avoid 10`). |
| 2 | nit | The six 4-vertex configurations are excluded directly by Rule R with Lemma C.1(1) (entries 0–3) or with Rule S (entries 4–5), so item 2 of Theorem G and Computation 4A.14 need no $`C_5`$. | Adopted, with a check: `rules.py six`, `data/rules_six.log`. The dependency labels of Theorem G and Computation 4A.14 now say so. |
| 3 | nit | Computation 4A.14: "only vertices of $`F'`$ are ever placed" and "only need points of their own" are loose. | "a placement whose edges all lie in $`F'`$ uses only vertices of $`F'`$"; the other vertices need a pointer and a point, and the 72 positions suffice. |
| 4 | nit | "the smallest 4-chromatic shift graph": the justification covers only $`\mathrm{Sh}_2`$. | "the smallest 4-chromatic $`\mathrm{Sh}_2(N)`$". |
| 5 | nit | Truth versus consistency: Theorem A(1) turns a *proof* of the failure of $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ into the consistency of a negative answer to #62; the Section 8 sentence could be misread. | "A proof of that statement for every $`N`$ would give …"; "if that condition provably fails"; the Section 8 sentence rewritten. |
| 6 | nit | "… is the open question" is ambiguous. | Rewritten: it is open, and it is the question that matters for Theorem A(1); a positive answer gives $`Q^*_4(0101,0110)`$ by Theorem B. |
| 7 | nit | Theorem F(2): for `#65` say that neither 02 nor 57 is an edge. | Done. |
| 8 | nit | Code: a dead assignment in `rules.py hand65`; `two_paths` also accepts a directed cycle as a witness although the text says "a second directed path"; `forbidden45.json` holds 48 configurations; the count of "forbidden-configuration clauses" includes the defining clauses of new order literals. | Dead line removed; `hand65` now accepts only two paths, and its output is unchanged. The file name is historical. The count is a log line, not a claim of the text. |
