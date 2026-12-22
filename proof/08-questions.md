# 8. What is open

> This file is part of the earlier report. The [new paper](../62.pdf) answers the mixed shift questions for the 0110 class at every finite order. See the [current overview](../README.md) for the new results and Lean proofs.

[Contents](../proof.md) · [Previous](07-computations.md) · [Next](references.md)

**#62 itself is open here, in both versions.** For the $`4`$-chromatic version and for the $`\aleph_0`$ version,
this document proves neither the positive nor the negative answer, in ZFC or under extra axioms, and it does not
show that either one is consistent. So no "half" of the problem is settled, and this is a partial result. What
the results say about each answer:
- *The negative answer.* Theorems A and A′ give a model of it (a ccc forcing extension) as soon as an
  arithmetical statement fails: some class $`\mathcal G^{n,e}`$ shares no $`4`$-chromatic member with some
  $`\mathrm{Age}(\mathrm{Sh}_r(\omega))`$, or two classes share none (for the $`\aleph_0`$ version it is enough that
  the same fails for $`k`$-chromatic members, for some $`k`$). For $`n,n'\le2`$ the only candidates are the class
  $`\mathcal G^{2,0110}`$ and the pair of classes $`(0101,0110)`$ (Section 6; for $`r\ge3`$ also Theorem A′(1)).
  Theorem G (computer-assisted; its part for $`\mathrm{Sh}_2(9)`$ uses Theorem F) shows that no $`4`$-chromatic
  subgraph of $`\mathrm{Sh}_2(9)`$ or of $`\mathrm{Sh}_2(10)`$ lies in $`\mathcal G^{2,0110}`$. But the conditions on
  at most 4 vertices, and Rules R, S and T, cannot do the same for every $`\mathrm{Sh}_2(N)`$ (Proposition 4A.15);
  for the conditions on 5 vertices, which Theorem G also uses, only random tests suggest this (Remark 4A.16)
  [heuristic]. Conjecture L would put $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(\omega)`$ into
  $`\mathcal G^{2,0110}`$, and so, by Theorem B, a $`4`$-chromatic graph into both $`\mathcal G^{2,0101}`$ and
  $`\mathcal G^{2,0110}`$. Its graph form holds for every structure of level at most $`6`$ (Computation L.4), but
  every line digraph checked there is $`3`$-colourable; its digraph form, which would do the same for every
  $`\mathrm{Sh}_r`$ (Proposition A.2), is not tested. So, on weak evidence, we expect the route through $`n=2`$ to
  fail [heuristic]. For $`n\ge3`$, none of the statements $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ and $`Q^*_4(n,e;n',e')`$ is
  decided here, except those that involve a sequential class (Proposition E) and those that pair a class with
  itself.
- *The positive answer.* A ZFC proof of it would give ZFC proofs of the arithmetical statements $`Q^*`$ and
  $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ for all $`r,n,e`$ (Theorem A(4) and Theorem A′(3)). We know of no model of it.
  Theorem C shows that $`Q^*`$ cannot be proved by showing that every class contains all finite subgraphs of some
  shift graph. Erdős's prediction that every graph of chromatic number $`\aleph_1`$ contains all $`4`$-chromatic
  graphs of large enough girth ([Er87, p. 224]) would give it for the $`4`$-chromatic version, since there are
  finite $`4`$-chromatic graphs of arbitrarily large girth. Others report a Lean disproof of its Formal
  Conjectures form (`erdos_62.variants.large_girth`, which the prediction implies); we did not check it (links
  in `sources/README.md`). By [LH20, Theorem A], in ZFC, for every $`f:\mathbb N\to\mathbb N`$ there is a graph of
  chromatic number $`\aleph_1`$ whose subgraphs with fewer than $`f(k)`$ vertices have chromatic number less than
  $`k`$, for every $`k\ge3`$. So no bound on the number of vertices of a common $`4`$-chromatic subgraph can be
  independent of the two graphs, or depend on only one of them. Proposition D proves the positive answer only
  for particular pairs (products with $`K_{\aleph_1}`$).

The finite questions:

- $`Q^*`$ and $`Q^*_\omega`$ in general. For $`n\le2`$ the only open pair is $`(0101,0110)`$ (Section 6). Consider
  the question $`Q^*_{k,\mathrm{Sh}}(2,0110)`$: *does the nested class $`\mathcal K^{2,0110}`$ contain a $`k`$-chromatic
  subgraph of $`\mathrm{Sh}_2(\omega)`$?* A positive answer gives $`Q^*_k`$ for all classes with $`n\le2`$. A negative
  answer for $`k=4`$ gives, by Theorem A(1), the consistency of a negative answer to #62. Since
  $`\mathcal G^{2,0101}`$ is strictly larger than $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ (Section 7), $`Q^*_4(0101,0110)`$
  itself might be easier.
- **Conjecture L** (Section 4): for every $`H\in\mathcal K^{2,0110}`$, the graph of $`L(D_H)`$ lies in
  $`\mathcal G^{2,0110}`$. It implies $`Q^*_{k,\mathrm{Sh}}(2,0110)`$ for every $`k`$, and its digraph form gives
  $`Q^*_{k,\mathrm{Sh}_r}(2,0110)`$ for all $`k`$ and $`r`$ (Proposition A.2), so that Theorem A′ could not be applied to
  $`(2,0110)`$ at all. Theorem F does not decide it (Remark 4A.11(2)). By computer, its graph form holds for every
  structure of level at most $`6`$ (Computation L.4).
- **Conjecture N2** of the previous version ($`\mathcal G^{2,0110}`$ is the class of all finite special graphs) is
  false: Theorem F. It holds for connected graphs with at most $`7`$ vertices (Section 7) and fails for exactly
  four of the $`84`$ connected non-bipartite special graphs with $`8`$ vertices.
- The previous version also conjectured $`\mathcal G^{2,0101}=\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ (Conjecture C2).
  Review 2 refuted it with the graph $`B`$ of Section 7.
- By Theorem F, $`\mathcal G^{2,0110}`$ misses special members of $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$, and by Theorem G
  it misses every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ and of $`\mathrm{Sh}_2(10)`$. The failure of $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ is the
  same statement for every $`N`$: no $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(N)`$ lies in $`\mathcal G^{2,0110}`$.
  A proof of it would give, by Theorem A(1), the consistency of a negative answer to #62. Nothing proved here excludes this, and nothing proves it
  beyond $`N=10`$. It would refute Conjecture L, which by the proof of Lemma C.5(3) puts a $`4`$-chromatic subgraph
  of some $`\mathrm{Sh}_2(N)`$ into the class. The hand-proved local conditions cannot prove it: the conditions
  on at most 4 vertices, and Rules R, S and T, hold in the line digraph of every nest-representable digraph
  (Proposition 4A.15). Random tests suggest that the line digraphs $`L(D_H)`$, with the pointers of $`H`$, also
  pass the conditions on 5 vertices (Remark 4A.16). The short proof of Theorem G does not carry over to $`N=10`$.
  No edge of $`\mathrm{Sh}_2(10)`$ lies in every $`4`$-chromatic subgraph (`forced_edges.py find 10 OUT.json`,
  `data/sh10_forced.log`). There is also a $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$, with 38 vertices
  and minimum degree $`3`$, that contains no copy of `#65` or $`L`$ (`forced_edges.py avoid 10`,
  `data/sh10_avoid.log`; the script re-checks it with independent code). The script also excludes `#58`,
  but that adds nothing: `#58` is not a subgraph of any shift graph (`shift_age.py`). The conditions on 4
  vertices do not exclude every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$. `data/sh10_4vertex_example.json`
  stores one with 34 vertices and 77 edges, together with a representation that satisfies (I0) and (I2) and in
  which every set of at most 4 vertices is sub-realizable. `forced_edges.py verify` checks that the graph is a
  $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$, and `rep5.py checkrep data/sh10_4vertex_example.json 4`
  checks the representation directly; neither uses a SAT solver (`data/sh10_4vertex_checks.log`). We found
  the graph by running, for $`N=10`$, the search code that review 6 had written for its own checks. Our
  `rep5.py lazyshift 10 6 1 4`, which leaves out the 5-vertex configurations, finds another one, with 32
  vertices (`data/sh10_lazyshift_k4.log`). So, for the conditions of Theorem G(2), the least $`N`$ in
  Proposition 4A.15(2) is exactly $`10`$. The stored graph contains a copy of `#65`, so it is not in the class
  (Theorem F(1)). It has no $`5`$-admissible representation (`rep5.py graph`), and no representation that
  satisfies Rules R and S with any host graph (`rules.py graph ... RS`). The conditions on 5 vertices
  exclude every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$: this is Theorem G(3) (Computation 4A.17).
  Rules R and S, imposed on a host graph, also exclude them (third search of Computation 4A.17), although
  the conditions on 4 vertices of the subgraph alone do not. $`N=11`$ is not decided here: the first two
  searches of Computation 4A.17, run for $`\mathrm{Sh}_2(11)`$, were still producing new candidates after
  about two hours (1500 and 2050 iterations, against 419 and 1396 for $`N=10`$), when both
  processes stopped without an error message, for a reason we could not identify. They were not restarted
  (`data/sh11_lazyshift_stopped.log`, `data/sh11_independent_k5_stopped.log`).
- Remark 4A.13(3): in every cycle of a structure of $`\mathcal K^{2,0110}`$, do two of the sources have the same
  pointer? Lemma 4A.12 proves it for cycles with two sources.
- The classes with $`n\ge3`$: Section 7 suggests that some nested classes with $`n=3`$ have no $`5`$-cycles, so
  Conjecture N2 does not extend verbatim.
- #62 itself (both the $`4`$ and the $`\aleph_0`$ version) remains open in ZFC; nothing here decides it.

---

[Contents](../proof.md) · [Previous](07-computations.md) · [Next](references.md)
