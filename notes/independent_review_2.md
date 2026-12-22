# Independent review no. 2 of `proof.md` (2026-12-21)

**Reviewer.** A fresh Claude Opus 5.5 subagent, asked to act as a referee. It received `proof.md`,
`sources/` (primary sources) and `code/`. It was told not to read `notes/`, `RESEARCH.md`, `README.md` or any
submission or checks file, so it saw neither our conclusions nor review 1. It reviewed commit `d31ed9a`
(`proof.md`, 41 838 bytes), used at most 3 cores, wrote its own implementation of the Komjáth–Shelah classes
and modified nothing in the repository. The report was in Spanish. This file is an English record of it,
with what was done about each point.

## Verdict, as given

No fatal error. Every proof marked [proved] is correct, given Theorems 1 and 2 of Komjáth–Shelah, which the
reviewer checked against the source. Every [computer] claim was reproduced, partly with independent code.
One serious finding: **Conjecture C2 ($`\mathcal G^{2,0101}=\mathrm{Age}(\mathrm{Sh}_2(\omega))`$) is false.** This
invalidates no theorem, but C2 had to be withdrawn and one sentence of §0 corrected. The labels were judged
honest except in three minor places (points 6, 7 and 10 below).

| Result | Verdict |
|---|---|
| Theorem A | Correct, given KS96 Theorems 1–2 (minor points 3, 4, 5) |
| Theorem B | Correct (typo, point 15) |
| Theorem C | Correct (upper bound for $`\chi(\mathrm{Sh}_2(N))`$ missing, point 6; one direction of the equivalence with HK84 missing, point 8) |
| Proposition D | Correct (context missing, point 13) |
| Proposition E and Remark E.1 | Correct |
| Remark 1.3 | Correct |
| Computations of §7 | All reproduced; C2 refuted (1); no log for the "300 graphs" comparison (10); ties of $`h_1`$ not checked (9) |

**Novelty**, in the reviewer's words: "modest but real".
- Theorem A looks like a corollary of KS96 that had not been stated: in one direction it reduces #62 to a
  finite question.
- Facts 1.1 and 5.1, Lemma C.2 and Remark C.3 are classical and correctly attributed.
- Remark 1.3 and Proposition D are at the level of folklore.
- Theorems B and C and Lemmas C.2′ and C.4 look new, though elementary.

## Points raised and how they were handled

1. **Serious. Conjecture C2 is false.** In $`\mathcal K^{2,0101}`$, the operations
   `[["*",1],["*",3],["*",6],["+",9],["+",10]]` (a structure of level 5 with 16 points, 12 vertices, 20 edges)
   give a structure containing the graph $`B`$ with edges $`01,02,04,15,17,23,29,34,36,38,56,58,67,78,79`$
   (10 vertices) and its subgraph $`C`$ with edges $`01,02,14,16,23,28,35,37,47,56,67,68`$ (9 vertices, edge-minimal,
   $`\chi=3`$). Neither is in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$: `shift_age.py` says False, VF2 finds no
   embedding in $`\mathrm{Sh}_2(10)`$, $`\mathrm{Sh}_2(11)`$ or $`\mathrm{Sh}_2(12)`$, and a direct search in
   $`\mathrm{Sh}_2(11)`$ agrees. A partial search found at least 7 such graphs of level $`\le5`$.
   **Fix.** We first checked the witness with our own scripts: `witness_special.py check
   data/witness_B_in_0101.json` rebuilds 16 points, 12 vertices and 20 edges and finds $`B`$ (True), and
   `witness_special.py shift data/witness_B_in_0101.json 11` reports False. We then found that $`B`$ also lies in
   $`\mathcal G^{2,0110}`$ (`data/witness_B_in_0110.json`, 10 operations, 378 vertices). C2 was withdrawn; §0,
   §7 and §8 now state that the inclusion of Theorem B is strict and that the two non-sequential classes with
   $`n=2`$ share graphs outside $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. The absence of $`A`$ from the samples of
   $`0101`$ is now reported as unexplained ($`A`$ lies in no structure of level $`\le5`$ of $`0101`$; all 89 249 were
   checked, which decides nothing).
2. *"Decides the whole case $`n\le2`$" and "first open case".* A positive answer to
   $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ gives $`Q^*`$ for $`n\le2`$, and a negative one gives Con($`\neg`$#62), but a negative
   one does not decide $`Q^*_4(0101,0110)`$. (This sentence had been added on the suggestion of review 1.)
   **Fix.** §0, Theorem B and §8 now state only the implication, and the first open case of $`Q^*`$ is now
   $`Q^*_4(0101,0110)`$.
3. *Theorem A(4) treated only standard parameters.* **Fix.** The proof now says that (1) and (2) are proved in
   ZFC uniformly in the parameters, uses the forcing theorem, and covers non-standard parameters; for the
   shift-graph version it relativises to $`L`$.
4. *$`Q^*`$ and $`Q^*_\omega`$ are $`\Pi^0_2`$, not $`\Sigma^0_1`$.* **Fix.** Corrected in §2; absoluteness holds for every
   arithmetic sentence.
5. *The ccc of the product was not argued.* **Fix.** A(2) now argues it: $`Q_{n,e,\omega}`$ is the same poset in
   $`V^{Q_{n',e',\omega}}`$ and is ccc there by Theorem 1.6, so the product is a two-step iteration of ccc
   posets.
6. *$`\mathrm{Sh}_2(9)`$ as the smallest 4-chromatic $`\mathrm{Sh}_2(N)`$ needs the upper bound
   $`\chi(\mathrm{Sh}_2(N))\le\lceil\log_2N\rceil`$, and "special iff $`N\le8`$" lacked the [computer] label in §0.*
   **Fix.** Fact 1.1 now proves the upper bound (colour by the most significant binary digit in which the two
   coordinates differ) and gives $`\chi(\mathrm{Sh}_2(N))=\lceil\log_2N\rceil`$; §0 says "the case $`N\le8`$ by computer".
7. *The claims on bipartite graphs and on disjoint unions were not proved.* **Fix.** The bipartite claim is now
   proved in §2 from Erdős–Hajnal (cited: KS96 p. 217; K11 p. 1449, with the $`K_{n,\aleph_1}`$ form on
   p. 1448) and absoluteness. The disjoint-union claim was dropped: Conjecture N2 is now only said to hold for connected
   graphs with at most 7 vertices.
8. *Only one direction of the equivalence with "special" in the sense of HK84 was proved.* **Fix.** §4 now
   gives the HK84 definition with levels $`T_\alpha`$ (p. 49) and proves both directions.
9. *`verify_multitree.py` did not detect ties $`h_1(u)=h_1(v)`$.* **Fix.** Ties now count as violations; the
   re-run reports none (`data/verify_multitree.log`). The reviewer's independent check also found the inequality
   strict on all levels $`\le5`$.
10. *"Agrees with subgraph matching on 300 random small graphs" had no script or log.* **Fix.** New script
    `cmp_shift_age.py`; `cmp_shift_age.py 600 1` compares the criterion with subgraph matching in
    $`\mathrm{Sh}_2(n+1)`$ on 543 random connected triangle-free graphs (465 positive, 78 negative), always in
    agreement (`data/cmp_shift_age.log`).
11. *$`h_1(x)\ne h_1(y)`$ on edges was only shown for nested $`e`$, but the orientation is also used for $`0101`$.*
    **Fix.** §4 now shows it for every $`e`$: $`h_1(x^0)=\min V_{a_1}\ne\min V_{b_1}=h_1(x^1)`$.
12. *The K13 quotation was misattributed: "a reasonable guess" refers to which 4-chromatic subgraphs must
    occur, not to #62 itself.* **Fix.** The reference now quotes the sentence in full.
13. *Context for Proposition D was missing.* **Fix.** New Remark 5.2: Hajnal's $`\aleph_1`$ graphs with no common
    $`\aleph_1`$-chromatic subgraph (Er85 p. 203) and Soukup's handout (Problem 4.1) explain why the product trick
    stops at $`\aleph_0`$.
14. *The bound of 14 coordinates is loose: a connected graph with $`n`$ vertices needs at most $`n+1`$.* **Fix.**
    §7 now gives this argument; the search for $`B`$ uses $`n+1=11`$.
15. *Typo in Theorem B: "for every $`N\ge2`$".* **Fix.** Done.
16. *Typo in §0: "Section 7" should be "Section 8".* **Fix.** Done.

## What the reviewer checked as correct

- Proofs, line by line: Fact 1.1 (including the finite case), Remark 1.3, Theorem A(1)–(3) and Remark A.1
  (counting of nice names, preservation of $`2^{\aleph_0}<2^{\aleph_1}`$, passage to $`L^M`$, product lemma,
  absoluteness of $`Q`$ in $`V[g_2]`$, $`\lambda^{\aleph_0}=\lambda\Rightarrow\lambda^+\ge\aleph_2`$), Lemma B.1 and
  Theorem B, Lemma C.1 (all cases of paths), Lemmas C.2 and C.2′, Theorem C(1)–(3), Remark C.3, Lemma C.4,
  Fact 5.1, Proposition D, Proposition E and Remark E.1.
- Citations against the sources: KS96 (published and arXiv versions; definition p. 218, Theorem 1 p. 218,
  Lemma 7 p. 223, Theorem 2 p. 223, Lemma 8 pp. 223–224, Theorem 3 p. 224); HK84 pp. 49 and 51; Er85 pp. 201 and
  203; Er87 p. 224, Problem 4; K11 p. 1449; K13 pp. 8 and 10; the statement on erdosproblems.com and in
  Formal Conjectures (`62.lean`).
- The six commands named in the request give what the text says (`witness_special.py check` and `shift … 14`,
  `shift_age.py`, `verify_shift_0101.py`, `verify_multitree.py`, `sh2_orientation_witness.py check`).
- Other data reproduced: the level sizes of `kne.py`, the 19 configurations that never occur, the witness of
  $`\mathrm{Sh}_2(5)`$ in $`0110`$, and the logs of `special_small.py` ($`011010`$ with 3000 samples gives only $`C_7`$).
- With its own implementation: the same level sizes; on levels $`\le5`$ of $`0110`$, strict Lemma C.1, multitrees,
  Lemma C.4, the invariant of Remark E.1, no triangles, all 3-colourable; on $`0101`$, the invariant of E.1, no
  triangles, all 3-colourable; $`A`$ has $`\chi=3`$, is special and is not in $`\mathrm{Sh}_2(14)`$; exactly 18
  connected non-bipartite special graphs with at most 7 vertices, all 18 in $`0110`$ and 16 in $`0101`$ (missing
  $`A`$ and a supergraph of $`A`$); levels $`\le4`$ of $`0110`$ do not contain $`\mathrm{Sh}_2(5)`$; clique numbers $`2..8`$
  for Proposition E; $`\chi(Z_k)=2,2,3,3,3,3,4,4`$; for $`n=3`$, $`011010`$ and $`010110`$ have no 5-cycles up to
  level 4.

The reviewer's scripts were kept in the session scratchpad; its witness is stored as
`data/witness_B_in_0101.json`.
