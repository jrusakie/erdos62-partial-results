# 7. Computations [computer; heuristic where stated]

[Contents](../proof.md) · [Previous](05-positive.md) · [Next](08-questions.md) · [References](references.md)

All scripts are in `code/` (Python 3.12, `networkx`; run with `.venv/bin/python`).

- `kne.py`: exact generator of the levels $`\mathcal K^{n,e}_t`$ (structures up to isomorphism). Level sizes
  for $`n=2`$: $`1,3,17,167,2868,85868`$ ($`0110`$) and $`1,3,17,167,2870,86191`$ ($`0101`$).
- `verify_shift_0101.py`: Lemma B.1 for $`k\le12`$; $`Z_7`$ is not $`3`$-colourable.
- `verify_multitree.py`: Lemma C.1 on all structures up to level $`5`$ ($`n=2`$, $`e=0110`$: 88 924
  structures counted level by level, 88 303 distinct, since a structure can have several levels) and level
  $`3`$ ($`n=3`$, all four nested patterns), including the strictness of $`h_1(x)\ne h_1(y)`$ on edges; for
  comparison $`56`$ of the $`3\,058`$ structures of $`\mathcal K^{2,0101}`$ of level $`\le4`$ are not multitrees.
- `sh2_orientation_witness.py`: the multitree orientation of $`\mathrm{Sh}_2(8)`$ (Lemma C.2′).
- **The graph $`A`$** with edges $`01,03,06,12,14,23,35,45,46`$ (7 vertices, 9 edges, chromatic number 3).
  - $`A\in\mathcal G^{2,0110}`$: `witness_special.py check data/witness_A_in_0110.json` rebuilds, from 8
    stored operations, a structure of $`\mathcal K^{2,0110}`$ (95 vertices) and verifies an embedding of $`A`$.
    (So $`A`$ is special, by Lemma C.1.)
  - $`A\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. A connected graph with $`n`$ vertices that embeds in
    $`\mathrm{Sh}_2(\omega)`$ already embeds in $`\mathrm{Sh}_2(n+1)`$: along a spanning tree each vertex shares a
    coordinate with an earlier neighbour, so at most $`n+1`$ coordinates are used, and they can be renumbered in
    increasing order. `witness_special.py shift data/witness_A_in_0110.json 14` reports that $`A`$ is not a
    subgraph of $`\mathrm{Sh}_2(14)\supseteq\mathrm{Sh}_2(8)`$. Independently, `shift_age.py` applies an exact
    criterion (an orientation whose forced identifications of arc ends give an acyclic simple digraph; proof
    in its docstring) to all $`2^9`$ orientations and reports `False`. `cmp_shift_age.py 600 1` compares this
    criterion with subgraph matching in $`\mathrm{Sh}_2(n+1)`$ on 543 random connected triangle-free graphs
    (465 positive, 78 negative); they always agree (`data/cmp_shift_age.log`).
  - Hence $`\mathcal G^{2,0110}\not\subseteq\mathrm{Age}(\mathrm{Sh}_2(\omega))`$.
- **The graph $`B`$** with edges $`01,02,04,15,17,23,29,34,36,38,56,58,67,78,79`$ (10 vertices, 15 edges,
  chromatic number 3), found by review 2.
  - $`B\in\mathcal G^{2,0101}`$: `witness_special.py check data/witness_B_in_0101.json` (5 operations, a structure
    with 12 vertices).
  - $`B\in\mathcal G^{2,0110}`$: `witness_special.py check data/witness_B_in_0110.json` (10 operations, a structure
    with 378 vertices).
  - $`B\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))`$: `witness_special.py shift data/witness_B_in_0101.json 11` reports
    `False` ($`n+1=11`$ suffices), and `shift_age.py` agrees. Its subgraph with edges
    $`01,02,14,16,23,28,35,37,47,56,67,68`$ (9 vertices) is not in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ either.
  - Hence $`\mathcal G^{2,0101}\supsetneq\mathrm{Age}(\mathrm{Sh}_2(\omega))`$: the inclusion of Theorem B is strict. The
    two non-sequential classes with $`n=2`$ share graphs outside $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$, so
    $`Q^*_4(0101,0110)`$ could hold even if $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ fails.
- `special_small.py e 7 N 1 90` (pattern $`e`$, $`N`$ samples, seed 1, at most 90 vertices; reproducible): among the 18 connected, non-bipartite, special
  graphs with at most 7 vertices, all 18 occur in random structures of $`\mathcal K^{2,0110}`$ (within 408
  samples) and of $`\mathcal K^{3,011100}`$. [heuristic] In $`\mathcal K^{2,0101}`$, 4000 samples found 16 of them;
  the two missing ones are $`A`$ and a supergraph of $`A`$. This is not explained: $`A`$ lies in no structure of
  level $`\le5`$ of $`\mathcal K^{2,0101}`$ (all 89 249 checked), but that decides nothing. In
  $`\mathcal K^{3,011010}`$, 3000 samples found only the $`7`$-cycle and nothing containing a $`5`$-cycle, and
  $`\mathcal K^{3,010110}`$ behaves the same way, which suggests that some nested classes with $`n=3`$ have no
  $`5`$-cycles.
- [computer for the 80 graphs found, with stored witnesses, `special8_witness.py`; the four missing ones are
  settled by Theorem F] `special8.py` (exact
  subgraph tests with `fastmatch.py`, which agrees with networkx VF2 on random instances,
  `fastmatch.py selftest`). There are 85 connected, non-bipartite, triangle-free graphs on
  8 vertices; 84 are special, the exception being the Wagner graph (the circulant $`C_8(1,4)`$). Five runs on
  $`\mathcal K^{2,0110}`$ used about $`290\,000`$ random structures in all, with at most 90, 200, 300 and 400
  vertices and different proportions of the two operations (`data/special8_0110_seed*.log`). All five found
  the same 80 graphs and missed the same four. Two of the four contain the other two. The minimal ones are
  `#58`, with edges $`05,07,12,17,23,25,36,37,45,47,56`$, and `#65`, with edges $`01,04,07,12,23,25,37,45,56,67`$.
  The graph `#65` is an $`8`$-cycle with two crossing long diagonals, a subgraph of the Wagner graph, and a
  subgraph of $`\mathrm{Sh}_2(6)`$ (map $`0,\dots,7`$ to $`01,13,34,23,14,45,24,12`$). All 84 graphs are
  nest-representable (Lemma C.5), so Lemmas C.1 and C.4 do not explain the four missing ones. Theorem F
  (Section 4A) proves that the four are indeed not in $`\mathcal G^{2,0110}`$.
- [heuristic] All graphs of levels $`\le5`$ of $`\mathcal K^{2,0101}`$ and $`\mathcal K^{2,0110}`$ are $`3`$-colourable
  (up to 32 vertices); the top iteration of $`0101`$ reaches $`\chi=4`$ at 29 vertices; for $`0110`$ every periodic
  amalgamation rule we tried stayed $`3`$-colourable up to about 290 vertices.
- `forbidden_sample.py`: besides triangles, non-multitree configurations and the configurations excluded
  by Lemma C.4, nineteen $`4`$-vertex configurations (intervals plus edges) never occurred in
  $`3\times 60\,000`$ random deep structures of $`\mathcal K^{2,0110}`$ (`data/forbidden_0110_k4_seed*.log`). The
  earlier version took this as heuristic evidence of further invariants. The closure of Section 4A settles
  it (Remark 4A.11(3)): ten of the nineteen never occur, eight occur in larger structures, and one is open.
- [computer] Section 4A: `closure.py` (the closure $`C_k`$), `closure_forbidden.py` (the 48 minimal
  forbidden configurations), `rep5.py` (5-admissible representations: two encodings, and the search in
  $`\mathrm{Sh}_2(N)`$ of Theorem G), `special8_rep5.py`, `special8_witness.py` (stored witnesses for Theorem
  F(4)), `closure_sound.py`, `config_witness.py`, `rules.py` (Rules R, S, T, Corollary 4A.10, Lemma 4A.12,
  Remarks 4A.13, the search of Theorem G without the closure, and Proposition 4A.15 with Remark 4A.16),
  `forced_edges.py` (the 33 forced edges of Theorem G, stored colourings, and the search for $`N=10`$ of
  Section 8), `line_preimages.py`.
- [heuristic] `line_probe.py 2 1500 150 60` tests Conjecture L against the 5-vertex test: for 1500 random
  structures $`H`$, the 189 non-bipartite components of $`L(D_H)`$ with at most 60 vertices all have
  5-admissible representations (`data/line_probe.log`). A failure would have refuted Conjecture L; passing
  proves nothing.
- [computer] Computation L.4 (Section 4): `line_cores.py` (enumeration of the 2-cores and the search for
  hosts), `verify_line_witness.py` (the checks), and the independent re-implementation in
  `code/independent_L4/`. Theorem A′ (Section 2): `verify_shift_r.py`.
- [computer] `random_shift_search.py` found $`\mathrm{Sh}_2(5)`$ in a structure of $`\mathcal K^{2,0110}`$ with 49
  vertices (`data/random_sh2_5_in_0110.log`); an exhaustive search finds it at level 5
  (`data/shift2_5_in_k2_0110.log`).

---

[Contents](../proof.md) · [Previous](05-positive.md) · [Next](08-questions.md) · [References](references.md)
