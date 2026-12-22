# Erdős Problem #62: a finite combinatorial shadow of the problem, and structural results

> This file is part of the earlier report. The [new paper](62.pdf) answers the mixed shift questions for the 0110 class at every finite order. See the [current overview](README.md) for the new results and Lean proofs.

Status of this document: **partial results only. Problem #62 is not settled here.**
Revised after three independent reviews (`notes/`). Review 1 found one serious error (the last sentence of
Fact 1.1, used in Theorem A(1), is not a theorem of ZFC). Review 2 found that a conjecture of the previous
version (C2) is false. Both are corrected below. Review 3 checked Lemma C.5, which was added afterwards.
Section 4A (Theorems F and G) was added after the third review; see `notes/` for its separate checks.
Every statement is marked:

- **[proved]**: proved in this document;
- **[cited]**: taken from the literature, with the exact place;
- **[computer]**: checked by a script in `code/`, with its output in `data/` or reproducible by command;
- **[heuristic]**: evidence only, not used in any proof.

## Reading guide

**Juan Rusakiewicz Serna** · [Repository overview](README.md) · [Verification notes](notes/)

The opening section gives the problem, results and scope. The chapters below follow the numbering in the text. Parts I–IV in this guide are reading divisions of Section 4A. The original theorem and lemma numbers are unchanged. Paths to code and data start at the repository root.

| Section | Chapter | Contents |
| --- | --- | --- |
| 1 | [Notation, shift graphs and the Komjáth–Shelah classes](proof/01-notation.md) | Definitions and the two results from *On Taylor's problem* |
| 2 | [The finite reduction](proof/02-reduction.md) | Theorem A and its higher-shift variants |
| 3 | [The crossing pattern 0101](proof/03-shift.md) | Theorem B and finite subgraphs of the shift graph |
| 4 | [Nested classes and special graphs](proof/04-nested.md) | Theorem C, interval invariants and line digraphs |
| 4A · I | [Configurations and the first exclusion proof](proof/04a-closure.md) | Theorem F and the finite closure calculation |
| 4A · II | [The three rules on arcs and pointers](proof/04a-rules.md) | A second proof using Rules R, S and T |
| 4A · III | [Cycles with two sources](proof/04a-cycles.md) | The third proof and orientations of the excluded graphs |
| 4A · IV | [Obstructions in small shift graphs](proof/04a-shift-obstructions.md) | Theorem G and the cases of nine and ten labels |
| 5–6 | [Two positive cases and the triangle criterion](proof/05-positive.md) | Propositions D and E |
| 7 | [Computations](proof/07-computations.md) | Finite tests and exploratory observations |
| 8 | [Open questions in this version](proof/08-questions.md) | Remaining cases and limitations |
| — | [References](proof/references.md) | Bibliography and primary sources |

## 0. The problem and what is proved

**Problem (Erdős; erdosproblems.com/62).** Let $`G_1, G_2`$ be graphs of chromatic number $`\aleph_1`$.
Must there be a graph $`G`$ of chromatic number $`4`$ (or even $`\aleph_0`$) that is a subgraph of both?
In formulas, $`P_{62}`$ denotes the assertion of Problem 62 in the version under discussion.
The label `#65` stands for $`G_{65}`$, and likewise for the other numbered graphs.
Here "subgraph" means an isomorphic copy, not necessarily induced (Formal Conjectures: `G ⊑ G₁`).

By the de Bruijn–Erdős theorem a common $`4`$-chromatic subgraph exists iff a common *finite*
$`4`$-chromatic subgraph exists (a $`4`$-chromatic graph has a finite non-$`3`$-colourable subgraph, whose
chromatic number is then exactly $`4`$). Similarly, two graphs have a common $`\aleph_0`$-chromatic subgraph iff
they have common finite subgraphs of every finite chromatic number (Remark 1.3).

Results of this document:

1. **Theorem A (a finite shadow of #62).** Komjáth and Shelah (1996) attached to every pair $`(n,e)`$ an
   explicit class $`\mathcal K^{n,e}`$ of finite structures; $`\mathcal G^{n,e}`$ denotes the class of finite
   subgraphs of their graphs.
   - If some $`\mathcal G^{n,e}`$ has no $`4`$-chromatic member in common with the finite subgraphs of the shift
     graph $`\mathrm{Sh}_2(\omega)`$, then the negative answer to #62 holds in a ccc forcing extension of any
     model of ZFC $`+\ 2^{\aleph_0}<2^{\aleph_1}`$ (for example of $`L`$).
   - If two classes $`\mathcal G^{n,e},\mathcal G^{n',e'}`$ have no $`4`$-chromatic member in common, the
     negative answer holds in a ccc forcing extension of any model of ZFC.
   - Consequently, if ZFC proves #62 then ZFC proves the arithmetical statement $`Q^*`$ below and all its
     shift-graph variants (Theorem A(4) and Theorem A′(3)).
   - Conversely, $`Q^*`$ implies, in ZFC, the *analogue* of #62 for graphs with $`|G|=\chi(G)=\lambda^+`$ where
     $`\lambda^{\aleph_0}=\lambda`$. Such $`\lambda^+`$ are at least $`\aleph_2`$, so this is an analogue of #62, not a
     case of it.
   - The same holds for the $`\aleph_0`$ version, with "$`k`$-chromatic for every $`k`$".
   - **Theorem A′** replaces $`\mathrm{Sh}_2(\omega)`$ in the first item by any $`\mathrm{Sh}_r(\omega)`$, $`r\ge2`$,
     over a model of GCH. Since $`\mathrm{Sh}_{r+1}(\omega)\subseteq\mathrm{Sh}_r(\omega)`$, the hypothesis gets
     weaker as $`r`$ grows. Proposition A.2: if the $`\mathcal K^{n,e}`$-digraphs (subdigraphs of the graphs of
     the structures, oriented by the first pointer) are closed under line digraphs, this hypothesis fails for
     every $`r`$.
2. **Theorem B.** The class $`\mathcal G^{2,0101}`$ contains every finite subgraph of
   $`\mathrm{Sh}_2(\omega)`$ (indeed $`\mathrm{Sh}_2(\{0,\dots,k\})`$ is an induced subgraph of an explicit
   member). So this class cannot witness the negative answer through the first item of Theorem A. Together
   with Proposition E: a positive answer to the single question "$`Q^*_{4,\mathrm{Sh}}(2,0110)`$" gives $`Q^*_4`$
   for all pairs of classes with $`n,n'\le 2`$, and a negative answer gives the consistency of the negative
   answer to #62. The only pair with $`n,n'\le2`$ that is not trivial is $`(0101,0110)`$. The inclusion of
   Theorem B is strict (Section 7), so a negative answer to $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ would not decide
   $`Q^*_4(0101,0110)`$.
3. **Theorem C.** For every "nested" pattern $`e`$ (first symbol equal to last symbol, e.g. $`0110`$), every
   graph in $`\mathcal G^{n,e}`$ is *special* in the sense of Hajnal–Komjáth: it has an acyclic orientation
   with at most one directed path between any two vertices. Consequently such a class omits all
   sufficiently large finite shift graphs $`\mathrm{Sh}_r(N)`$; for $`r=2`$ exactly: $`\mathrm{Sh}_2(N)`$ is special
   iff $`N\le 8`$ (the case $`N\le8`$ by computer), so the smallest $`4`$-chromatic $`\mathrm{Sh}_2(N)`$, namely
   $`\mathrm{Sh}_2(9)`$, lies in no nested class. So no argument of the form "every Komjáth–Shelah class
   contains all finite subgraphs of some shift graph $`\mathrm{Sh}_r(\omega)`$" can prove $`Q^*`$.
4. **Proposition D (ZFC, positive).** If $`G_i = \Gamma_i \times K_{\aleph_1}`$ with
   $`\chi(\Gamma_i)=\aleph_1`$ (more generally, if both graphs are closed under countable homomorphic
   preimages), then $`G_1,G_2`$ have common subgraphs of every chromatic number $`k\le\aleph_0`$.
5. **Proposition E** (supplied by review 1). For the "sequential" patterns $`0^n1^n`$ the class
   $`\mathcal G^{n,e}`$ contains every finite graph; for all other patterns every graph in $`\mathcal G^{n,e}`$
   is triangle-free.
6. **[computer]** A $`7`$-vertex special graph $`A`$ lies in $`\mathcal G^{2,0110}`$ but not in
   $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. A $`10`$-vertex graph $`B`$, found by review 2, lies in both
   $`\mathcal G^{2,0101}`$ and $`\mathcal G^{2,0110}`$ but not in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$; so the inclusion of
   Theorem B is strict. All $`18`$ connected non-bipartite special graphs with at most $`7`$ vertices occur in
   $`\mathcal G^{2,0110}`$ (finite bipartite graphs occur in every class, Section 2).
7. **Lemma C.5.** For $`e=0110`$, the interval properties behind Theorem C and Lemma C.4 (intervals strictly
   nested along arcs, disjoint intervals for out-neighbours) hold for every member of $`\mathcal G^{2,0110}`$,
   suitably oriented, and define a class of digraphs that is closed under line digraphs. So by themselves
   they cannot refute $`Q^*_{k,\mathrm{Sh}}(2,0110)`$ for any $`k`$.
   **Computation L.4** [computer; graph form only]: for every structure $`H`$ of level at most $`6`$ of
   $`\mathcal K^{2,0110}`$ (at most $`128`$ points), the graph of the line digraph $`L(D_H)`$ lies in
   $`\mathcal G^{2,0110}`$, as Conjecture L predicts. The computation reduces these graphs to their 2-cores (Lemmas
   L.1–L.2: the class is closed under adding vertices of degree one and under disjoint unions), $`312`$
   non-bipartite and $`437`$ bipartite ones up to isomorphism, and stores an explicit host structure for each.
8. **Theorem F (computer-assisted).** The $`8`$-vertex special graph `#65`, an $`8`$-cycle with two crossing
   long diagonals and a subgraph of $`\mathrm{Sh}_2(6)`$, is not in $`\mathcal G^{2,0110}`$; neither is the special
   graph `#58`. So $`\mathcal G^{2,0110}`$ is a proper subclass of the special graphs and omits special members
   of $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$; of the $`84`$ connected non-bipartite special graphs on $`8`$ vertices
   exactly $`80`$ lie in it. There are three proofs.
   - The first combines a rigorous finite over-approximation $`C_5`$ of all $`5`$-vertex "configurations" of
     the structures (Lemma 4A.1) with a SAT computation, done with two different encodings.
   - The second does not use $`C_5`$. The invariants (I0) and (I2) and three rules on arcs and pointers,
     proved by hand (Lemmas 4A.6–4A.8), exclude both graphs; a SAT search over host graphs and orders checks
     this (Corollary 4A.10).
   - The third is by hand. For `#58` it uses no computer at all (Remark 4A.13(2)); for `#65` the computer
     only lists its 44 multitree orientations, and each is excluded in one line (Remark 4A.13(4)).

   Conditions on $`4`$ vertices at a time do not suffice for `#65`; the third rule involves $`5`$ vertices. Two
   of the rules are the cases of length $`4`$ and $`5`$ of a general fact (Lemma 4A.12): in every cycle whose
   orientation has exactly two sources, the two sources have the same pointer.
9. **Theorem G (proved, computer-assisted).** No $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$, the smallest
   $`4`$-chromatic $`\mathrm{Sh}_2(N)`$, or of $`\mathrm{Sh}_2(10)`$, lies in $`\mathcal G^{2,0110}`$. The graph
   $`\mathrm{Sh}_2(9)`$ itself is not special (item 3), but it has special $`4`$-chromatic subgraphs. For
   $`\mathrm{Sh}_2(9)`$ the proof is short: 33 edges of $`\mathrm{Sh}_2(9)`$ lie in every $`4`$-chromatic subgraph,
   each certified by an explicit 3-colouring of the rest, and these 33 edges contain a copy of `#65`, so
   Theorem F applies. They also contain an 11-vertex graph that the conditions on sets of 4 vertices already
   exclude; these conditions follow from Rules R and S, proved by hand. Two SAT searches over all subgraphs
   confirm this without using the 33 edges. For $`\mathrm{Sh}_2(10)`$ no edge is forced, and the conditions on
   sets of 4 vertices no longer suffice (Section 8). Two SAT searches with independent code show that the
   conditions on sets of 5 vertices do; these come from the computed closure $`C_5`$, not from rules proved by
   hand. A third search shows that Rules R and S, imposed on a host graph as in Corollary 4A.10, do too,
   without $`C_5`$ (Computation 4A.17).
   Theorem G covers the cases $`N\le10`$ of the statement "no $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(N)`$ lies
   in $`\mathcal G^{2,0110}`$". A proof of that statement for every $`N`$ would give, by Theorem A(1), the
   consistency of a negative answer to #62 relative to ZFC. But the conditions on 4 vertices, and Rules R,
   S and T, hold in the line digraph of every nest-representable digraph (Proposition 4A.15), so for large
   $`N`$ they no longer exclude all $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(N)`$. Random tests suggest that
   line digraphs, with a suitable choice of pointers, also pass the conditions on 5 vertices (Remark 4A.16).
   So Theorem G is a statement about $`N\le10`$; it does not indicate what happens for large $`N`$.

What remains open (Section 8): the finite statement $`Q^*`$. Its first open case is $`Q^*_4(0101,0110)`$: do the
classes $`\mathcal K^{2,0101}`$ and $`\mathcal K^{2,0110}`$ share a $`4`$-chromatic finite subgraph? A sufficient
condition is that $`\mathcal K^{2,0110}`$ contains a $`4`$-chromatic finite subgraph of $`\mathrm{Sh}_2(\omega)`$; if that
condition provably fails, the negative answer to #62 is consistent (Theorem A(1)). The condition would follow from Conjecture L
(Section 4): for every $`H\in\mathcal K^{2,0110}`$, the graph of the line digraph $`L(D_H)`$ lies in
$`\mathcal G^{2,0110}`$. By computer, this holds for all structures of level at most $`6`$ (Computation L.4). The stronger conjecture that
$`\mathcal G^{2,0110}`$ consists of *all* finite special graphs is false (Theorem F), and the class even omits
special subgraphs of $`\mathrm{Sh}_2(6)`$ and every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ and of
$`\mathrm{Sh}_2(10)`$ (Theorem G); whether it omits all $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(\omega)`$ is
open. This is the question that matters for Theorem A(1): a proof that it does would give the consistency of a negative answer to #62, and a
positive answer gives $`Q^*_4(0101,0110)`$ by Theorem B. Conditions on at most 4 vertices cannot show that it
omits them all (Proposition 4A.15). For $`\mathrm{Sh}_2(10)`$ the conditions on sets of 4 vertices of the
subgraph no longer suffice (Section 8), while those on 5 vertices, and Rules R and S with a host graph,
still do (Theorem G(3)).

[Continue to Section 1 →](proof/01-notation.md)
