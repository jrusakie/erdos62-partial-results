# Erdős Problem #62: a finite combinatorial shadow of the problem, and structural results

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

## 1. Notation and cited facts

Graphs are simple. $`\chi(G)`$ is the chromatic number. For graphs $`F, G`$, "$`F \subseteq G`$" means there is
an injective map $`V(F)\to V(G)`$ sending edges to edges (not necessarily induced). $`\mathrm{Age}(G)`$ is the
class of finite graphs $`F`$ with $`F\subseteq G`$.

**Shift graphs.** For an ordinal (or linear order) $`\kappa`$ and $`r\ge 2`$, $`\mathrm{Sh}_r(\kappa)`$ has vertex
set the increasing $`r`$-tuples $`(a_1<\dots<a_r)`$ from $`\kappa`$, and $`(a_1,\dots,a_r)`$ is joined to
$`(a_2,\dots,a_r,a_{r+1})`$ whenever $`a_1<\dots<a_{r+1}`$. Every finite subgraph of $`\mathrm{Sh}_r(\kappa)`$ for an
infinite $`\kappa`$ lies in $`\mathrm{Sh}_r(\omega)`$, so $`\mathrm{Age}(\mathrm{Sh}_r(\kappa))=\mathrm{Age}(\mathrm{Sh}_r(\omega))`$.
$`\mathrm{Sh}_2(N)`$ is the line digraph of the transitive tournament on $`N`$ vertices (classical; see
Harner–Entringer 1972).

**Fact 1.1 [proved; classical, Erdős–Hajnal].** Let $`\mu`$ be an infinite cardinal and $`\kappa`$ a linear order.
Then $`\chi(\mathrm{Sh}_2(\kappa)) \le \mu`$ iff $`|\kappa| \le 2^\mu`$. The same argument shows that for finite
$`N`$ and $`m`$, $`\chi(\mathrm{Sh}_2(N))\le m`$ implies $`N\le 2^m`$; conversely $`\chi(\mathrm{Sh}_2(N))\le\lceil\log_2N\rceil`$,
so $`\chi(\mathrm{Sh}_2(N))=\lceil\log_2N\rceil`$ for $`N\ge2`$. Consequently $`\chi(\mathrm{Sh}_2(\kappa))=\aleph_1`$
iff $`2^{\aleph_0}<|\kappa|\le 2^{\aleph_1}`$. In particular, **if $`2^{\aleph_0}<2^{\aleph_1}`$** then
$`\chi(\mathrm{Sh}_2((2^{\aleph_0})^+)) = \aleph_1`$; if $`2^{\aleph_0}=2^{\aleph_1}`$, no $`\mathrm{Sh}_2(\kappa)`$ has chromatic
number $`\aleph_1`$.

*Proof.* If $`|\kappa|\le 2^\mu`$ choose distinct $`f_\alpha\in 2^\mu`$ ($`\alpha\in\kappa`$) and colour $`(\alpha,\beta)`$ by
$`(\xi, f_\alpha(\xi))`$ where $`\xi`$ is least with $`f_\alpha(\xi)\ne f_\beta(\xi)`$; if $`(\alpha,\beta)`$ and $`(\beta,\gamma)`$ got
the same colour $`(\xi,i)`$ then $`f_\beta(\xi)\ne i = f_\beta(\xi)`$. Conversely, if $`c`$ is a proper colouring with
$`\mu`$ (or $`m`$) colours, put $`S(\alpha)=\{c(\alpha,\beta):\beta>\alpha\}`$; for $`\alpha<\beta`$ the colour $`c(\alpha,\beta)`$ lies
in $`S(\alpha)`$ but not in $`S(\beta)`$ (it would equal some $`c(\beta,\gamma)`$), so $`\alpha\mapsto S(\alpha)`$ is injective and
$`|\kappa|\le 2^\mu`$ (resp. $`N\le 2^m`$). For the finite upper bound, write $`0,\dots,N-1`$ in binary with
$`\lceil\log_2N\rceil`$ digits and colour $`(a,b)`$ by the position of the most significant digit in which $`a`$ and
$`b`$ differ; since $`a<b`$, $`b`$ has a $`1`$ there. If $`(a,b)`$ and $`(b,c)`$ had the same colour $`i`$, then $`b`$ would
have a $`1`$ in position $`i`$ (from $`a<b`$) and a $`0`$ there (from $`b<c`$). The rest follows by applying the first
statement with $`\mu=\aleph_0`$ and $`\mu=\aleph_1`$. $`\square`$

(Without the hypothesis $`2^{\aleph_0}<2^{\aleph_1}`$ even induced subgraphs of shift graphs cannot help:
Galvin observed that it is consistent that a graph of chromatic number $`\aleph_2`$ has no induced subgraph of
chromatic number $`\aleph_1`$ [cited: Er85 p. 203; K13 p. 10, under $`2^{\aleph_0}=2^{\aleph_1}<2^{\aleph_2}`$].)

**Fact 1.2 [cited: de Bruijn–Erdős, Indag. Math. 13 (1951) 371–373; statement as in K11 p. 1449].** If
every finite subgraph of $`G`$ is $`k`$-colourable then $`G`$ is $`k`$-colourable (ZFC).

**Remark 1.3 [proved].** Let $`G_1,G_2`$ be graphs that have, for every $`k<\omega`$, a common finite subgraph of
chromatic number $`k`$. Then they have a common subgraph of chromatic number $`\aleph_0`$.

*Proof.* Choose finite common subgraphs $`F_1,F_2,\dots`$ with $`\chi(F_j)=j`$ and embeddings into $`G_1`$ and
$`G_2`$ whose images are disjoint from those of $`F_1,\dots,F_{j-1}`$: if $`A\subseteq V(G_1)`$, $`B\subseteq V(G_2)`$
are the finite sets used so far, take a common finite subgraph $`F`$ with $`\chi(F)=j+|A|+|B|`$, delete the at
most $`|A|+|B|`$ vertices sent into $`A`$ or $`B`$ (each deletion lowers the chromatic number by at most one), and
then delete further vertices one at a time until the chromatic number is exactly $`j`$. The disjoint union
$`\bigsqcup_j F_j`$ has chromatic number $`\aleph_0`$ and is a subgraph of both graphs. $`\square`$

### 1.4 The Komjáth–Shelah classes [cited: Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225, p. 218; arXiv math/9402213]

Fix $`1\le n<\omega`$ and $`e:\{1,\dots,2n\}\to\{0,1\}`$ with $`|e^{-1}(0)|=n`$ (we write $`e`$ as a word,
e.g. $`0110`$). Structures are $`H=(V,<,U,X,h_1,\dots,h_n)`$ with $`(V,<)`$ a finite linear order,
$`U\subseteq V`$, $`X`$ a graph on $`U`$, $`h_i:U\to V`$ with $`h_1(x)<\dots<h_n(x)=x`$.

- $`\mathcal K^{n,e}_0`$: the structures isomorphic to $`V=\{1,\dots,n\}`$, $`U=\{n\}`$, $`X=\emptyset`$, $`h_i(n)=i`$.
- *Edgeless amalgamation* $`H+_xH`$ ($`x\in V`$): $`V'=W\cup V_0\cup V_1`$ with $`W<V_0<V_1`$, both $`W\cup V_i`$
  isomorphic to $`H`$ with $`\min V_i`$ corresponding to $`x`$; no new edges. (So the points $`<x`$ are shared and
  $`[x,\max V]`$ is duplicated. KS96 omit $`X`$ from the tuple here; that both copies carry $`X`$ and no edge is
  added is how the operation is used in KS96, Lemma 7, p. 223.)
- *One-edge amalgamation* $`H*_xH`$ ($`x\in U`$): with $`e^{-1}(0)=\{a_1<\dots<a_n\}`$,
  $`e^{-1}(1)=\{b_1<\dots<b_n\}`$, $`V'=V_0\cup V_1\cup\dots\cup V_{2n}`$ (in this order), the restrictions of
  $`H'`$ to $`V_0\cup\bigcup\{V_i:e(i)=\varepsilon\}`$ are isomorphic to $`H`$ ($`\varepsilon=0,1`$); if $`x^0,x^1`$
  are the two copies of $`x`$ then $`h_i(x^0)=\min V_{a_i}`$, $`h_i(x^1)=\min V_{b_i}`$, and the only new edge
  is $`\{x^0,x^1\}`$. (So $`V_0`$ corresponds to $`[\min V,h_1(x))`$, the block $`V_{a_i}`$ of copy $`0`$ and the
  block $`V_{b_i}`$ of copy $`1`$ correspond to $`[h_i(x),h_{i+1}(x))`$, with $`h_{n+1}(x):=\max V+1`$.)
- $`\mathcal K^{n,e}_{t+1}`$ = all $`H+_xH`$ and $`H*_yH`$ with $`H\in\mathcal K^{n,e}_t`$;
  $`\mathcal K^{n,e}=\bigcup_t\mathcal K^{n,e}_t`$.

We write $`\mathcal G^{n,e}`$ for the class of finite graphs that are subgraphs (not necessarily induced) of
the graph $`X`$ of some member of $`\mathcal K^{n,e}`$. Swapping the two copies shows
$`\mathcal G^{n,e}=\mathcal G^{n,\bar e}`$ ($`\bar e`$ = complement), so we may assume $`e(1)=0`$. We call $`e`$
**nested** if $`e(1)=e(2n)`$ and **crossing** otherwise; among the crossing patterns, $`0^n1^n`$ is called
**sequential**. (For $`n=1`$ the only pattern is $`01`$, sequential. For $`n=2`$, up to complement: $`0110`$ is
nested, $`0101`$ is crossing, $`0011`$ is sequential.)

**Theorem 1.5 [cited, KS96 Theorem 1, p. 218].** If $`|G|=\chi(G)=\lambda^+`$ and $`\lambda^{\aleph_0}=\lambda`$,
then for some $`n,e`$, $`G`$ contains every graph of $`\mathcal K^{n,e}`$ as a subgraph.

**Theorem 1.6 [cited, KS96 Theorem 2, p. 223].** If $`n,e`$ are as above, $`\lambda`$ is an infinite cardinal and
$`\lambda^{<\lambda}=\lambda`$, then there is a $`\lambda^+`$-c.c., $`<\lambda`$-closed poset $`Q=Q_{n,e,\lambda}`$ which
adds a $`\lambda^+`$-chromatic graph of cardinality $`\lambda^+`$ all of whose finite subgraphs are subgraphs of
some element of $`\mathcal K^{n,e}`$.

For $`\lambda=\omega`$ the hypothesis $`\omega^{<\omega}=\omega`$ always holds; $`Q_{n,e,\omega}`$ is ccc, its
conditions are finite structures on finite subsets of $`\omega_1`$ (ordered by the ordinal order), so
$`|Q_{n,e,\omega}|=\aleph_1`$, and the generic graph $`Y_{n,e}`$ lives on a subset of $`\omega_1`$, so
$`|Y_{n,e}|=\chi(Y_{n,e})=\aleph_1`$ in the extension. KS96 prove $`\chi(Y)=\lambda^+`$ in ZFC from
$`\lambda^{<\lambda}=\lambda`$, hence over an arbitrary ground model (Lemma 8, pp. 223–224).

## 2. Theorem A: a finite shadow of #62

Define the following finite statements. All their quantifiers range over finite objects:
$`Q^*_k(n,e;n',e')`$ and $`Q^*_{k,\mathrm{Sh}}(n,e)`$ are $`\Sigma^0_1`$ sentences of arithmetic, and $`Q^*`$, $`Q^*_\omega`$
are $`\Pi^0_2`$. Like every arithmetic sentence, each has the same truth value in a model of ZFC, in its
constructible universe and in its forcing extensions (they have the same natural numbers).

- $`Q^*_k(n,e;n',e')`$: some graph of chromatic number $`k`$ lies in $`\mathcal G^{n,e}\cap\mathcal G^{n',e'}`$.
- $`Q^*_{k,\mathrm{Sh}}(n,e)`$: some graph of chromatic number $`k`$ lies in $`\mathcal G^{n,e}\cap\mathrm{Age}(\mathrm{Sh}_2(\omega))`$.
- $`Q^*`$: $`Q^*_4(n,e;n',e')`$ for all pairs; $`Q^*_\omega`$: $`Q^*_k(n,e;n',e')`$ for all pairs and all $`k`$.

(Every $`\mathcal G^{n,e}`$ contains graphs of every finite chromatic number: by Theorem 1.6 and Fact 1.2,
in $`V^{Q_{n,e,\omega}}`$ the graph $`Y_{n,e}`$ has finite subgraphs of every finite chromatic number, all in
$`\mathcal G^{n,e}`$, and "$`\mathcal G^{n,e}`$ has a $`k`$-chromatic member" is $`\Sigma^0_1`$, hence true in the
ground model. [proved from cited])

(Likewise every finite bipartite graph lies in every $`\mathcal G^{n,e}`$. By Erdős–Hajnal, every graph of
uncountable chromatic number contains every finite bipartite graph [cited: KS96 p. 217, "every finite
bipartite graph must be contained"; K11 p. 1449, "uncountably chromatic graphs must contain all finite
bipartite graphs", and p. 1448, $`K_{n,\aleph_1}`$ for every $`n<\omega`$ when the colouring number is uncountable].
Apply this to $`Y_{n,e}`$ and use absoluteness as above. [proved from cited])

**Theorem A [proved, using Theorems 1.5 and 1.6].**

1. Let $`V\models\mathrm{ZFC}+2^{\aleph_0}<2^{\aleph_1}`$. If $`Q^*_{4,\mathrm{Sh}}(n,e)`$ fails for some $`(n,e)`$,
   then in $`V^{Q_{n,e,\omega}}`$ the graphs $`Y_{n,e}`$ and $`\mathrm{Sh}_2((2^{\aleph_0})^+)`$ both have chromatic
   number $`\aleph_1`$ and have no common $`4`$-chromatic subgraph, so the $`\aleph_0`$ version fails there too. If
   only $`Q^*_{k,\mathrm{Sh}}(n,e)`$ fails for some $`k`$, the $`\aleph_0`$ version fails in that model. Hence
   $`\mathrm{Con}(\mathrm{ZFC}+\neg Q^*_{4,\mathrm{Sh}}(n,e))\Rightarrow\mathrm{Con}(\mathrm{ZFC}+\neg P_{62})`$.
2. If $`Q^*_4(n,e;n',e')`$ fails for some pair, then for every $`V\models\mathrm{ZFC}`$, in
   $`V^{Q_{n,e,\omega}\times Q_{n',e',\omega}}`$ the graphs $`Y_{n,e}`$ and $`Y_{n',e'}`$ both have chromatic number
   $`\aleph_1`$ and no common $`4`$-chromatic subgraph. (Same remark for $`Q^*_k`$ and the $`\aleph_0`$ version.)
   Hence $`\mathrm{Con}(\mathrm{ZFC}+\neg Q^*_4(n,e;n',e'))\Rightarrow\mathrm{Con}(\mathrm{ZFC}+\neg P_{62})`$.
3. (ZFC) If $`\lambda^{\aleph_0}=\lambda`$ and $`Q^*`$ holds, then any two graphs $`G_1,G_2`$ with
   $`|G_i|=\chi(G_i)=\lambda^+`$ have a common $`4`$-chromatic subgraph; if $`Q^*_\omega`$ holds they have a
   common $`\aleph_0`$-chromatic subgraph. This applies to $`\lambda=2^{\aleph_0}`$. (Note $`\lambda\ge2^{\aleph_0}`$,
   so $`\lambda^+\ge\aleph_2`$: this is an analogue of #62, not a case of it.)
4. If $`\mathrm{ZFC}\vdash P_{62}`$, then ZFC proves $`Q^*`$ and $`\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)`$ (resp., for the
   $`\aleph_0`$ version, $`Q^*_\omega`$ and $`\forall k,n,e\;Q^*_{k,\mathrm{Sh}}(n,e)`$). In particular, a proof in ZFC that
   some pair of classes, or some class and $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$, has no common $`4`$-chromatic
   member would show that #62 is not provable in ZFC (if ZFC is consistent).

*Proof.* (1) Let $`G`$ be $`Q`$-generic over $`V`$, $`Q=Q_{n,e,\omega}`$. Since $`Q`$ is ccc and $`|Q|=\aleph_1`$,
$`V`$ and $`V[G]`$ have the same cardinals, and counting nice names gives
$`(2^{\aleph_0})^{V[G]}\le((\aleph_1^{\aleph_0})^{\aleph_0})^V=(2^{\aleph_0})^V`$ and
$`(2^{\aleph_1})^{V[G]}\le((\aleph_1^{\aleph_0})^{\aleph_1})^V=(2^{\aleph_1})^V`$; as these values cannot decrease,
$`V[G]\models 2^{\aleph_0}<2^{\aleph_1}`$. Work in $`V[G]`$. By Theorem 1.6, $`\chi(Y_{n,e})=\aleph_1`$ (its vertex
set has size $`\aleph_1`$, so $`\chi\le\aleph_1`$). By Fact 1.1, $`\chi(\mathrm{Sh}_2((2^{\aleph_0})^+))=\aleph_1`$. Suppose
$`F`$ were a common $`4`$-chromatic subgraph; by Fact 1.2 we may take $`F`$ finite. Then $`F\subseteq Y_{n,e}`$ gives
$`F\in\mathcal G^{n,e}`$ (the finite subgraph of $`Y_{n,e}`$ spanned by the image of $`F`$ is a subgraph of a member
of $`\mathcal K^{n,e}`$, Theorem 1.6), and $`F\subseteq \mathrm{Sh}_2((2^{\aleph_0})^+)`$ gives
$`F\in\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. So $`Q^*_{4,\mathrm{Sh}}(n,e)`$ holds in $`V[G]`$, hence in $`V`$ by
absoluteness, a contradiction. A common $`\aleph_0`$-chromatic subgraph contains a finite $`4`$-chromatic one
(Fact 1.2), so the $`\aleph_0`$ version fails as well; and if only $`Q^*_{k,\mathrm{Sh}}(n,e)`$ fails, a common
$`\aleph_0`$-chromatic subgraph would contain a finite $`k`$-chromatic common subgraph, again impossible.
For the consistency statement: if $`M\models\mathrm{ZFC}+\neg Q^*_{4,\mathrm{Sh}}(n,e)`$ then $`L^M`$ satisfies
ZFC $`+`$ GCH and, having the same natural numbers, also $`\neg Q^*_{4,\mathrm{Sh}}(n,e)`$; force over it.

(2) The product is ccc: $`Q_{n,e,\omega}`$ is the same poset in $`V^{Q_{n',e',\omega}}`$ (see below) and is ccc there
by Theorem 1.6 applied in that model, so $`Q_{n',e',\omega}\times Q_{n,e,\omega}\cong Q_{n',e',\omega}*\check Q_{n,e,\omega}`$ is ccc. Let $`g_1\times g_2`$ be generic for $`Q_{n,e,\omega}\times Q_{n',e',\omega}`$. By the product lemma $`g_1`$ is
$`Q_{n,e,\omega}`$-generic over $`V[g_2]`$, and $`Q_{n,e,\omega}`$ is defined in the same way in $`V[g_2]`$ (its
conditions are finite structures on finite subsets of $`\omega_1`$, and $`\omega_1`$ is preserved because
$`Q_{n',e',\omega}`$ is ccc). Applying Theorem 1.6 in $`V[g_2]`$ gives $`\chi(Y_{n,e})=\aleph_1`$ in
$`V[g_2][g_1]=V[g_1][g_2]`$; symmetrically $`\chi(Y_{n',e'})=\aleph_1`$. A common finite $`4`$-chromatic subgraph
would lie in $`\mathcal G^{n,e}\cap\mathcal G^{n',e'}`$, contradicting the failure of $`Q^*_4(n,e;n',e')`$
(absolute). No hypothesis on $`V`$ is needed.

(3) By Theorem 1.5, $`G_1`$ contains every member of $`\mathcal K^{n,e}`$ and $`G_2`$ every member of
$`\mathcal K^{n',e'}`$ for suitable $`n,e,n',e'`$, hence also every member of $`\mathcal G^{n,e}`$, resp.
$`\mathcal G^{n',e'}`$. A $`4`$-chromatic $`F\in\mathcal G^{n,e}\cap\mathcal G^{n',e'}`$ given by $`Q^*`$ is a common
subgraph. Under $`Q^*_\omega`$ the two graphs have common finite subgraphs of every finite chromatic number,
hence a common $`\aleph_0`$-chromatic subgraph by Remark 1.3. $`(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0}`$, so
$`\lambda=2^{\aleph_0}`$ is allowed.

(4) The proofs of (1) and (2) are carried out in ZFC uniformly in the parameters. So ZFC proves: for all
$`n,e,n',e'`$, if $`Q^*_4(n,e;n',e')`$ fails then $`1\Vdash\neg P_{62}`$ in $`Q_{n,e,\omega}\times Q_{n',e',\omega}`$. And
ZFC $`+\ 2^{\aleph_0}<2^{\aleph_1}`$ proves: for all $`n,e`$, if $`Q^*_{4,\mathrm{Sh}}(n,e)`$ fails then $`1\Vdash\neg P_{62}`$ in
$`Q_{n,e,\omega}`$. If ZFC proves #62, it proves $`1\Vdash_P P_{62}`$ for every poset $`P`$ (forcing theorem). Hence ZFC
proves $`\forall n,e,n',e'\;Q^*_4(n,e;n',e')`$, which is $`Q^*`$; this also covers non-standard parameters in a
model of ZFC. Likewise ZFC $`+\ 2^{\aleph_0}<2^{\aleph_1}`$ proves $`\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)`$. Relativising
this proof to $`L`$, where GCH holds, ZFC proves that the arithmetic sentence $`\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)`$
holds in $`L`$, hence that it holds. The $`\aleph_0`$ version is the same with all $`k`$. For standard parameters
this gives the simpler statement: if ZFC does not prove $`Q^*_4(n,e;n',e')`$, then ZFC $`+\neg P_{62}`$ is
consistent. $`\square`$

**Remark A.1.** Komjáth–Shelah also state Theorem 3 (p. 224): a GCH-preserving class forcing doing
Theorem 1.6 for all $`n,e`$ and all regular $`\lambda`$ at once; its proof in KS96 is a sketch. In such a model, for
every regular uncountable $`\kappa`$, "#62 holds for graphs with $`|G|=\chi(G)=\kappa^+`$" would be *equivalent*
to $`Q^*`$ (forward direction: part (3); converse: the argument of part (2) at $`\kappa^+`$). We do not use
Theorem 3 anywhere.

**Theorem A′ (higher shift graphs) [proved, using Theorem 1.6; the computation of $`\chi(\mathrm{Sh}_r(\kappa))`$
in (2) is classical: the iterated line-graph construction is due to Erdős and Hajnal, and the equivalence
"$`\chi(X)>2^\kappa`$ iff $`\chi(X')>\kappa`$" for the graph $`X'`$ of successive edges to Galvin (K13 pp. 5–6);
added after review 8].** For $`r\ge2`$ let
$`Q^*_{k,\mathrm{Sh}_r}(n,e)`$ be the $`\Sigma^0_1`$ sentence "some graph of chromatic number $`k`$ lies in
$`\mathcal G^{n,e}\cap\mathrm{Age}(\mathrm{Sh}_r(\omega))`$"; so $`Q^*_{k,\mathrm{Sh}_2}(n,e)`$ is $`Q^*_{k,\mathrm{Sh}}(n,e)`$.

1. $`\mathrm{Sh}_{r+1}(\omega)\subseteq\mathrm{Sh}_r(\omega)`$. Hence $`Q^*_{k,\mathrm{Sh}_{r+1}}(n,e)`$ implies
   $`Q^*_{k,\mathrm{Sh}_r}(n,e)`$, and the hypothesis "$`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ fails" of part 2 gets weaker as $`r`$
   grows.
2. Let $`V\models\mathrm{ZFC}+\mathrm{GCH}`$. If $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ fails for some $`r\ge2`$ and some $`(n,e)`$, then in
   $`V^{Q_{n,e,\omega}}`$ the graphs $`Y_{n,e}`$ and $`\mathrm{Sh}_r(\aleph_r)`$ both have chromatic number $`\aleph_1`$ and
   have no common $`4`$-chromatic subgraph, so both versions of #62 fail there. If only
   $`Q^*_{k,\mathrm{Sh}_r}(n,e)`$ fails for some $`k`$, the $`\aleph_0`$ version fails there. Hence
   $`\mathrm{Con}(\mathrm{ZFC}+\neg Q^*_{4,\mathrm{Sh}_r}(n,e))\Rightarrow\mathrm{Con}(\mathrm{ZFC}+\neg P_{62})`$.
3. If ZFC proves #62, then ZFC proves $`\forall r,n,e\;Q^*_{4,\mathrm{Sh}_r}(n,e)`$ (for the $`\aleph_0`$ version:
   $`\forall k,r,n,e\;Q^*_{k,\mathrm{Sh}_r}(n,e)`$).

For $`r=2`$ this is Theorem A(1) with GCH in place of $`2^{\aleph_0}<2^{\aleph_1}`$.

*Proof.* (1) Put $`f(a,b)=b^2+a`$ for $`a<b<\omega`$. It is injective ($`b^2\le f(a,b)<(b+1)^2`$ recovers $`b`$, then $`a`$),
and $`f(a,b)<b^2+b<c^2\le f(b,c)`$ for $`a<b<c`$. So $`(a_1,\dots,a_{r+1})\mapsto(f(a_1,a_2),\dots,f(a_r,a_{r+1}))`$ maps
increasing $`(r+1)`$-tuples injectively to increasing $`r`$-tuples, and it sends the edge
$`(a_1,\dots,a_{r+1})(a_2,\dots,a_{r+2})`$ of $`\mathrm{Sh}_{r+1}(\omega)`$ to the pair
$`(f(a_1,a_2),\dots,f(a_r,a_{r+1}))\,(f(a_2,a_3),\dots,f(a_{r+1},a_{r+2}))`$, an edge of $`\mathrm{Sh}_r(\omega)`$.

(2) *The chromatic number of $`\mathrm{Sh}_r(\kappa)`$.* The chromatic number $`\chi(D)`$ of a digraph $`D`$ is that of
its underlying graph. Orient $`\mathrm{Sh}_r(\kappa)`$ from $`(a_1,\dots,a_r)`$ to
$`(a_2,\dots,a_{r+1})`$, and let $`\mathrm{Sh}_1(\kappa)`$ be the transitive tournament on $`\kappa`$. Then
$`\mathrm{Sh}_{r}(\kappa)`$ is the line digraph of $`\mathrm{Sh}_{r-1}(\kappa)`$: the arc
$`(a_1,\dots,a_{r-1})\to(a_2,\dots,a_r)`$ corresponds to $`(a_1,\dots,a_r)`$, and two such arcs are consecutive
exactly when the $`r`$-tuples are joined by an arc of $`\mathrm{Sh}_r(\kappa)`$. For a digraph $`D`$ without loops and
an infinite cardinal $`\mu`$, the proof of Fact 1.1 gives: $`\chi(L(D))\le\mu`$ iff $`\chi(D)\le2^\mu`$. (If $`g`$ is a
proper colouring of $`D`$ with values in $`{}^\mu2`$, colour the arc $`u\to v`$ by $`(\xi,g(u)(\xi))`$ with $`\xi`$ least
such that $`g(u)(\xi)\ne g(v)(\xi)`$; consecutive arcs $`u\to v\to w`$ with the same colour $`(\xi,i)`$ would give
$`g(v)(\xi)\ne i=g(v)(\xi)`$. Conversely, if $`c`$ properly colours $`L(D)`$ with $`\mu`$ colours, then
$`S(v)=\{c(v\to w):v\to w\}`$ properly colours $`D`$, because $`c(u\to v)\in S(u)\setminus S(v)`$.) By induction on
$`r`$, for all infinite $`\mu`$ simultaneously, $`\chi(\mathrm{Sh}_r(\kappa))\le\mu`$ iff
$`|\kappa|=\chi(\mathrm{Sh}_1(\kappa))\le\exp_{r-1}(\mu)`$, where $`\exp_0(\mu)=\mu`$ and $`\exp_{j+1}(\mu)=2^{\exp_j(\mu)}`$: the
step from $`r-1`$ to $`r`$ applies the case $`r-1`$ to $`2^\mu`$, and $`\exp_{j}(2^\mu)=\exp_{j+1}(\mu)`$. Under GCH, $`\exp_{r-1}(\aleph_0)=\aleph_{r-1}<\aleph_r=\exp_{r-1}(\aleph_1)`$, so
$`\chi(\mathrm{Sh}_r(\aleph_r))=\aleph_1`$.

*GCH survives the forcing.* $`Q=Q_{n,e,\omega}`$ is ccc and $`|Q|=\aleph_1`$, so cardinals are preserved, and
counting nice names gives, for every infinite cardinal $`\lambda`$,
$`(2^\lambda)^{V[G]}\le((\aleph_1^{\aleph_0})^\lambda)^V=(2^\lambda)^V=\lambda^+`$, using $`(\aleph_1^{\aleph_0})^\lambda=2^\lambda`$ for infinite
$`\lambda`$ and GCH in $`V`$.

Now argue as in Theorem A(1), in $`V[G]`$: $`\chi(Y_{n,e})=\aleph_1`$ by Theorem 1.6, $`\chi(\mathrm{Sh}_r(\aleph_r))=\aleph_1`$
by the above, a common $`4`$-chromatic subgraph would have a finite $`4`$-chromatic subgraph (Fact 1.2), which
would lie in $`\mathcal G^{n,e}\cap\mathrm{Age}(\mathrm{Sh}_r(\omega))`$, and $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ is absolute. The
$`\aleph_0`$ and $`k`$ statements follow as in Theorem A(1). For the consistency statement, force over $`L^M`$ as
there.

(3) As in Theorem A(4): ZFC $`+`$ GCH proves, uniformly in $`r,n,e`$, that if $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ fails then
$`1\Vdash\neg P_{62}`$ in $`Q_{n,e,\omega}`$. If ZFC proves #62, it proves $`1\Vdash P_{62}`$ for every poset, so ZFC $`+`$ GCH
proves $`\forall r,n,e\;Q^*_{4,\mathrm{Sh}_r}(n,e)`$; relativising to $`L`$, ZFC proves that this arithmetic sentence holds in
$`L`$, hence that it holds. The $`\aleph_0`$ version is the same with all $`k`$. $`\square`$

[computer] `code/verify_shift_r.py` checks (1) for $`r\le4`$ and $`N<12`$ (the map is injective and sends every edge
of $`\mathrm{Sh}_{r+1}(N)`$ to an edge of $`\mathrm{Sh}_r(N^2+N)`$), the embedding $`L^{r-1}(D)\subseteq\mathrm{Sh}_r(N)`$ used
below on 300 random acyclic digraphs, and $`\chi(D)\le2^{\chi(L(D))}`$ on 200 random digraphs
(`data/verify_shift_r.log`).

**Proposition A.2 (what closure under line digraphs does) [proved, using Theorem 1.6].** Call a digraph a
*$`\mathcal K^{n,e}`$-digraph* if it is isomorphic to a subdigraph of $`D_H`$ for some $`H\in\mathcal K^{n,e}`$, where $`D_H`$ is the graph of
$`H`$ oriented from the smaller to the larger $`h_1`$-value (Section 4). If the $`\mathcal K^{n,e}`$-digraphs are closed
under line digraphs, then $`Q^*_{k,\mathrm{Sh}_r}(n,e)`$ holds for all $`k`$ and all $`r\ge2`$, so Theorem A′ cannot be
applied to $`(n,e)`$ for any $`r`$.

*Proof.* Fix $`k`$ and $`r`$. By the paragraph before Theorem A, $`\mathcal G^{n,e}`$ has members of every finite
chromatic number; take $`H\in\mathcal K^{n,e}`$ whose graph has chromatic number greater than $`t_{r-1}`$, where
$`t_0=k-1`$ and $`t_{j+1}=2^{t_j}`$. $`D_H`$ is acyclic, because $`h_1`$ increases along arcs. The finite case of the
argument in (2) gives $`\chi(D)\le2^{\chi(L(D))}`$, so $`\chi(L^{r-1}(D_H))>t_0=k-1`$. By the closure hypothesis,
applied $`r-1`$ times, $`L^{r-1}(D_H)`$ is a $`\mathcal K^{n,e}`$-digraph, so its graph lies in $`\mathcal G^{n,e}`$. If $`D`$ is
acyclic on $`N`$ vertices, numbered $`0,\dots,N-1`$ so that arcs increase, then $`u\to v\mapsto(u,v)`$ embeds $`L(D)`$ in
the oriented $`\mathrm{Sh}_2(N)`$, preserving arcs; since $`L`$ is monotone under subdigraphs and
$`L(\mathrm{Sh}_j(N))=\mathrm{Sh}_{j+1}(N)`$, induction gives $`L^{r-1}(D)\subseteq\mathrm{Sh}_r(N)`$. Deleting vertices one
at a time gives a member of $`\mathcal G^{n,e}\cap\mathrm{Age}(\mathrm{Sh}_r(\omega))`$ of chromatic number exactly $`k`$.
$`\square`$

For $`(2,0110)`$ the hypothesis of Proposition A.2 is equivalent to the digraph form of Conjecture L (Section 4):
one direction is the case $`D=D_H`$, and conversely, if $`D\subseteq D_H`$ and $`L(D_H)\subseteq D_{H'}`$, then
$`L(D)\subseteq L(D_H)\subseteq D_{H'}`$, because $`L`$ is monotone under subdigraphs. It is not proved; Computation L.4
checks the graph form for the structures of level at most $`6`$.

## 3. Theorem B: $`\mathcal K^{2,0101}`$ contains all finite subgraphs of $`\mathrm{Sh}_2(\omega)`$

For $`n=2`$ write $`p(x)=h_1(x)`$ and $`J(x)=[p(x),x]`$. Let $`e=0101`$, so $`a=(1,3)`$, $`b=(2,4)`$: the one-edge
amalgamation at $`y`$ has the blocks, in order, $`V_0=[\min,p(y))`$ (shared), then copy $`0`$ of $`[p(y),y)`$, copy
$`1`$ of $`[p(y),y)`$, copy $`0`$ of $`[y,\max]`$, copy $`1`$ of $`[y,\max]`$.

Define $`Z_1=K*_vK`$ where $`K=(\{p<v\},\{v\},\emptyset,h_1(v)=p)`$ is the base structure, and
$`Z_{k+1}=Z_k*_{y_k}Z_k`$ where $`y_k`$ is the largest point of $`Z_k`$.

**Lemma B.1 [proved; computer-checked for $`k\le 12`$ by `code/verify_shift_0101.py`].** For every $`k\ge1`$:
the points of $`Z_k`$ are, in increasing order,
```math
s_0,\ s_1,\ E_1,\ s_2,\ E_2,\ \dots,\ s_k,\ E_k,\ y_k,
```
where the $`s_i`$ are exactly the points outside $`U`$, $`E_j=\{(i,j):i<j\}`$ is a set of $`j`$ vertices with
$`h_1((i,j))=s_i`$, and $`y_k=(k,k+1)`$ is a vertex with $`h_1(y_k)=s_k`$ (we name vertices by these labels).
The edge set of $`Z_k`$ is exactly
```math
\{(a,b)(b,c): a<b<c\le k\}\ \cup\ \{(i,k)\,y_k : i<k\}.
```

*Proof.* $`k=1`$: the one-edge amalgamation of $`K`$ at $`v`$ has $`V_0=\emptyset`$ and points
$`p^0<p^1<v^0<v^1`$ with $`h_1(v^\varepsilon)=p^\varepsilon`$ and the edge $`v^0v^1`$. Put $`s_0=p^0`$, $`s_1=p^1`$,
$`(0,1)=v^0`$, $`y_1=(1,2)=v^1`$.

$`k\to k+1`$: amalgamate at $`y=y_k`$, the largest point. Then $`V_0=[\min,s_k)`$ is shared, the block
$`[p(y),y)=\{s_k\}\cup E_k`$ is duplicated into copy $`0`$ followed by copy $`1`$, and $`[y,\max]=\{y\}`$ into
$`y^0<y^1`$. The new order is
```math
s_0,s_1,E_1,\dots,s_{k-1},E_{k-1},\ s_k^0,E_k^0,\ s_k^1,E_k^1,\ y^0,\ y^1.
```
Rename $`s_k:=s_k^0`$, $`E_k:=E_k^0`$, $`s_{k+1}:=s_k^1`$, $`y_{k+1}:=y^1`$ and
$`E_{k+1}:=E_k^1\cup\{y^0\}`$. Labels: copy $`0`$ keeps all labels, and $`y^0`$ has $`h_1(y^0)=s_k^0=s_k`$, so it is
$`(k,k+1)`$; a vertex $`(i,k)^1\in E_k^1`$ ($`i<k`$) has $`h_1=s_i`$ (shared, $`s_i<s_k`$), so it is $`(i,k+1)`$; and
$`h_1(y^1)=s_k^1=s_{k+1}`$, so $`y^1=(k+1,k+2)`$. Thus $`E_{k+1}=\{(i,k+1):i\le k\}`$.
Edges: copy $`0`$ contributes the old edge set; copy $`1`$ contributes, for every old edge, its image under the
map fixing $`V_0`$ and sending $`(i,k)\mapsto(i,k+1)`$, $`y\mapsto y^1`$: the edges $`(a,b)(b,k)`$ ($`a<b<k`$) become
$`(a,b)(b,k+1)`$, the edges $`(i,k)y`$ become $`(i,k+1)y^1`$, and edges inside $`V_0`$ are unchanged; finally the
new edge is $`y^0y^1=(k,k+1)(k+1,k+2)`$. Collecting: all $`(a,b)(b,c)`$ with $`c\le k`$ (copy $`0`$), with $`c=k+1`$
and $`b<k`$ (copy $`1`$), with $`c=k+1`$, $`b=k`$ (the old edges $`(a,k)y`$ of copy $`0`$, since $`y^0=(k,k+1)`$), plus
$`(i,k+1)y_{k+1}`$ for $`i<k`$ (copy $`1`$) and $`i=k`$ (new edge). No other edges arise. $`\square`$

**Theorem B [proved].** For every $`N\ge2`$, $`\mathrm{Sh}_2(N)`$ is an induced subgraph of the graph of
$`Z_{N-1}\in\mathcal K^{2,0101}`$; hence $`\mathrm{Age}(\mathrm{Sh}_2(\omega))\subseteq\mathcal G^{2,0101}`$ and
$`Q^*_{k,\mathrm{Sh}}(2,0101)`$ holds for every $`k`$. Moreover, for every $`k`$, $`Q^*_{k,\mathrm{Sh}}(2,0110)`$
implies $`Q^*_k(0101,0110)`$.

*Proof.* By Lemma B.1 the vertices of $`Z_{N-1}`$ other than $`y_{N-1}`$ are the pairs from $`\{0,\dots,N-1\}`$
and they span exactly the edges of $`\mathrm{Sh}_2(N)`$. By Fact 1.1 (finite case), $`\chi(\mathrm{Sh}_2(N))>m`$ as
soon as $`N>2^m`$, so all $`Q^*_{k,\mathrm{Sh}}(2,0101)`$ hold. The last sentence is immediate from
$`\mathrm{Age}(\mathrm{Sh}_2(\omega))\subseteq\mathcal G^{2,0101}`$. $`\square`$

[computer] `code/verify_shift_0101.py` confirms Lemma B.1 for $`k\le12`$ and that $`Z_7`$ (29 vertices) is the
first $`Z_k`$ that is not $`3`$-colourable.

## 4. Theorem C: nested classes are special

For $`n\ge1`$ and a structure $`H`$ orient each edge $`\{x,y\}`$ from the endpoint with the smaller $`h_1`$-value
to the other. This is well defined for every pattern $`e`$: the new edge of $`H*_xH`$ joins $`x^0`$ and $`x^1`$, with
$`h_1(x^0)=\min V_{a_1}\ne\min V_{b_1}=h_1(x^1)`$, and all other edges are copies of edges under order
isomorphisms. A digraph is a **multitree** if it is acyclic and has at most one directed path between any
two vertices. A finite graph is **special** if it has a multitree orientation.

Hajnal–Komjáth (1984, Combinatorica 4, p. 49) define the notion for a graph whose vertex set is split into
independent levels $`T_\alpha`$. Such a graph is special if no circuit $`x_0,\dots,x_{t-1}`$ with $`x_i\in T_{\alpha_i}`$
has $`\alpha_0<\alpha_1<\dots<\alpha_l>\alpha_{l+1}>\dots>\alpha_{t-1}>\alpha_0`$, i.e. no circuit is the union of
two paths increasing in level. For finite graphs the two notions agree.
- Given such levels, orient every edge upwards. Two distinct directed paths with the same ends would
  contain two internally disjoint increasing paths with common ends: run from the vertex where the paths
  part to the first later vertex of the first path that lies on the second. These two paths form a
  forbidden circuit.
- Conversely, given a multitree orientation, put each vertex in its own level, following a linear extension
  of the orientation. A forbidden circuit would then consist of two distinct directed paths with the same
  ends.

**Lemma C.1 [proved; computer-checked on all structures of levels $`\le5`$ for $`0110`$, and levels
$`\le3`$ for the four nested patterns with $`n=3`$, by `code/verify_multitree.py`].** Let $`e`$ be nested. In every
$`H\in\mathcal K^{n,e}`$:

1. every edge $`\{x,y\}`$ satisfies, after renaming, $`h_1(x)<h_1(y)`$ and $`y<x`$;
2. the orientation $`x\to y`$ (smaller $`h_1`$ to larger $`h_1`$) is a multitree.

*Proof.* We may assume $`e(1)=e(2n)=0`$, so $`a_1=1`$ and $`a_n=2n`$. In $`H*_zH`$ the new edge joins
$`z^0=\min V_{a_n}=\min V_{2n}`$ and $`z^1=\min V_{b_n}`$ with $`b_n<2n`$, so $`z^1<z^0`$, and
$`h_1(z^0)=\min V_1<\min V_{b_1}=h_1(z^1)`$. All other edges are copies of edges of $`H`$ under order
isomorphisms, so (1) holds by induction (the base structure has no edges).

By (1), positions strictly decrease along every arc. In particular directed paths have strictly decreasing
positions, and $`h_1`$ strictly increases along them.

(2) by induction. The base structure has no edges and substructures of multitrees are multitrees.

*Edgeless amalgamation* $`H'=H+_xH`$, $`V'=W\cup V_0\cup V_1`$. Every arc lies inside one copy $`W\cup V_i`$.
Since $`W`$ is an initial segment and positions decrease along paths, a directed path that enters $`W`$ stays
in $`W`$; so a directed path starting in $`V_i`$ lies inside $`W\cup V_i`$, and one starting in $`W`$ lies in $`W`$.
Two distinct directed paths with the same ends would therefore lie in one copy of $`H`$, which is a
multitree.

*One-edge amalgamation* $`H'=H*_zH`$. Let $`C_\varepsilon=V_0\cup\bigcup\{V_i:e(i)=\varepsilon\}`$ (the copies,
both isomorphic to $`H`$, with $`C_0\cap C_1=V_0`$). Every arc lies inside $`C_0`$ or inside $`C_1`$, except the
new arc $`z^0\to z^1`$. As before, a directed path entering $`V_0`$ stays in $`V_0`$. Hence a directed path from a
vertex $`u`$ has one of the forms: (i) it lies in one copy; (ii) it is $`P_0\,(z^0\to z^1)\,P_1`$ with $`P_0`$ a
path in $`C_0`$ ending at $`z^0`$ and $`P_1`$ a path in $`C_1`$ starting at $`z^1`$. Moreover $`z`$ has no descendant in
$`[\min,h_1(z))`$: a descendant $`w`$ of $`z`$ has $`w>h_1(w)>h_1(z)`$. So in case (ii) the path $`P_1`$ avoids $`V_0`$
entirely and ends in $`C_1\setminus V_0`$.

Suppose $`P\ne P'`$ are directed paths from $`u`$ to $`w`$. If neither uses the new arc, both lie in one copy
(the copy containing $`u`$ if $`u\notin V_0`$; $`V_0`$ if $`u\in V_0`$), contradiction. If $`P`$ uses it and $`P'`$
does not, then $`u\in C_0\setminus V_0`$, $`P'`$ lies in $`C_0`$, so $`w\in C_0`$; but $`P`$ ends in
$`C_1\setminus V_0`$, so $`w\notin C_0`$, contradiction. If both use it, write $`P=P_0(z^0\to z^1)P_1`$ and
$`P'=P_0'(z^0\to z^1)P_1'`$; then $`P_0\ne P_0'`$ (two paths $`u\to z^0`$ in $`C_0`$) or $`P_1\ne P_1'`$ (two paths
$`z^1\to w`$ in $`C_1`$), contradiction. $`\square`$

(The pattern $`1001`$ generates the same class as $`0110`$, so the computer check is not run separately for it.)

**Lemma C.2 [proved; this is the computation of Hajnal–Komjáth 1984, p. 51].** For every $`r\ge2`$ there is
$`N_r`$ such that $`\mathrm{Sh}_r(N_r)`$ has no multitree orientation. In fact any $`N_r`$ with
$`N_r\to(2r+1)^{r+1}_2`$ works.

*Proof.* Given an orientation, colour each $`(r+1)`$-set $`a_0<\dots<a_r`$ by the direction of the edge between
$`(a_0,\dots,a_{r-1})`$ and $`(a_1,\dots,a_r)`$. By Ramsey's theorem there is a homogeneous set
$`A=\{c_0<\dots<c_{2r}\}`$; say every such edge inside $`A`$ points "forward" (otherwise reverse everything).
Then there are two distinct directed paths from $`(c_0,\dots,c_{r-1})`$ to $`(c_{r+1},\dots,c_{2r})`$: append
$`c_r,c_{r+1},\dots,c_{2r}`$ one at a time (dropping the first entry each time), or append
$`c_{r+1},\dots,c_{2r}`$ (skipping $`c_r`$). Both end at $`(c_{r+1},\dots,c_{2r})`$. $`\square`$

**Lemma C.2′ (sharp form for $`r=2`$).** $`\mathrm{Sh}_2(N)`$ has a multitree orientation iff $`N\le 8`$.
[proved for $`N\ge9`$; computer for $`N\le8`$]

*Proof for $`N\ge 9`$.* For a point $`b`$ let $`\mathrm{In}(b)=\{(x,b):x<b\}`$ and
$`\mathrm{Out}(b)=\{(b,y):y>b\}`$; every vertex of $`\mathrm{In}(b)`$ is adjacent to every vertex of
$`\mathrm{Out}(b)`$. In a multitree orientation every $`4`$-cycle $`u_1v_1u_2v_2`$ is oriented alternately
(both $`u`$'s sources or both $`v`$'s sources): an acyclic orientation of a $`4`$-cycle has a source, say $`u_1`$
($`u_1\to v_1`$, $`u_1\to v_2`$); of the four orientations of the edges at $`u_2`$, the three other than
$`u_2\to v_1,u_2\to v_2`$ give the pairs of paths $`u_1v_1u_2/u_1v_2u_2`$, $`u_1v_2/u_1v_1u_2v_2`$ and
$`u_1v_1/u_1v_2u_2v_1`$ respectively; so $`u_2`$ is a source too. Hence for $`2\le b\le N-3`$ (where both sides have at least
two vertices) all edges between $`\mathrm{In}(b)`$ and $`\mathrm{Out}(b)`$ point the same way; write
$`\sigma(b)=F`$ if they point from $`\mathrm{In}(b)`$ to $`\mathrm{Out}(b)`$ and $`\sigma(b)=B`$ otherwise. If
$`N\ge9`$ there are at least five such $`b`$, so three of them, $`p<x<q`$, have the same value, say $`F`$ (for
$`B`$ reverse all arcs). Then $`(0,p)\to(p,q)\to(q,N-1)`$ and $`(0,p)\to(p,x)\to(x,q)\to(q,N-1)`$ are two
distinct directed paths. $`\square`$

For $`N\le8`$ an explicit multitree orientation of $`\mathrm{Sh}_2(8)`$ (found by exhaustive backtracking,
`code/sh2_orientation_witness.py`) is stored in `data/sh2_8_multitree_orientation.json`; the command
`python code/sh2_orientation_witness.py check data/sh2_8_multitree_orientation.json` verifies it, and
restricting it gives orientations for $`N<8`$. In particular $`\mathrm{Sh}_2(9)`$, the smallest
$`4`$-chromatic $`\mathrm{Sh}_2(N)`$, lies in no nested class, while (Theorem B) it lies in $`\mathcal G^{2,0101}`$.

**Theorem C [proved, from Lemmas C.1, C.2, C.2′ and Theorem 1.6].** Let $`e`$ be nested.

1. Every graph in $`\mathcal G^{n,e}`$ is special, and $`\mathcal G^{n,e}`$ contains no $`\mathrm{Sh}_r(N_r)`$, for any
   $`r\ge2`$, and no $`\mathrm{Sh}_2(9)`$. (A subgraph of a special graph is special.)
2. In particular, no argument of the form "every Komjáth–Shelah class contains all finite subgraphs of some
   shift graph $`\mathrm{Sh}_r(\omega)`$" can prove $`Q^*`$, and for $`r=2`$ not even a single $`4`$-chromatic
   $`\mathrm{Sh}_2(N)`$ is common to all classes. (For $`r\ge3`$ Lemma C.2 does not exclude a single
   $`4`$-chromatic $`\mathrm{Sh}_r(N)`$ with $`N<N_r`$.)
3. Let $`\kappa\ge\omega`$ be regular and $`V\models`$ GCH. In $`V^{Q_{n,e,\kappa}}`$ (Theorem 1.6; GCH gives
   $`\kappa^{<\kappa}=\kappa`$) there is a graph with $`|G|=\chi(G)=\kappa^+`$ all of whose finite subgraphs are
   special; it contains no $`\mathrm{Sh}_r(N_r)`$ for any $`r`$. For $`\kappa=\omega`$ this is already in HK84
   (Theorem 2 under CH; Theorem 4 in ZFC with $`|G|=2^{\aleph_0}`$). For uncountable $`\kappa`$ it shows that the
   Erdős–Hajnal–Shelah conjecture (every uncountably chromatic graph contains all finite subgraphs of
   $`\mathrm{Sh}_r(\omega)`$ for some $`r`$), refuted by Hajnal–Komjáth, also fails consistently for graphs whose
   size equals their chromatic number $`\kappa^+`$, including cases with $`\kappa^{\aleph_0}=\kappa`$ (e.g.
   $`\kappa=\omega_1`$: the poset is countably closed, so $`\aleph_1^{\aleph_0}=\aleph_1`$ still holds), where
   Theorem 1.5 applies.

**Remark C.3 (what Theorem C does *not* give) [proved; the two classical facts are due to
Harner–Entringer 1972].** Special graphs can still contain $`4`$-chromatic finite subgraphs of
$`\mathrm{Sh}_2(\omega)`$. If $`D`$ is a finite multitree, its line digraph $`L(D)`$ (vertices = arcs,
$`(u,v)\to(v,w)`$) is a multitree (two directed paths in $`L(D)`$ with the same ends would give two directed paths
in $`D`$ with the same ends), it is a subgraph of $`\mathrm{Sh}_2(|V(D)|)`$ (order $`V(D)`$ topologically), and
$`\chi(D)\le 2^{\chi(L(D))}`$ (colour $`v`$ by the set of colours of its out-arcs; for an arc $`u\to v`$ the colour of
$`uv`$ is in the set of $`u`$ and not in the set of $`v`$; see also Poljak–Rödl 1981 for the exact value). Finite
multitrees of every chromatic number exist (e.g. by Lemma C.1, Theorem 1.6 and absoluteness, or directly:
Zykov's construction, with every new vertex oriented towards its transversal, gives multitrees), so some
$`L(D)`$ is a special, $`4`$-chromatic member of $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. Hence Theorem C alone does not
decide $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ (see also Lemma C.5).

**Lemma C.4 [proved; computer-consistent].** For $`e=0110`$, in every $`H\in\mathcal K^{2,0110}`$ the
out-neighbours of any vertex (in the orientation of Lemma C.1) have pairwise disjoint intervals $`J(\cdot)`$.

*Proof.* Induction. In $`H*_zH`$ only $`z^0`$ gains an out-neighbour, $`z^1`$, with
$`J(z^1)=[\min V_2,\min V_3]\subseteq V_2\cup V_3`$, while the other out-neighbours $`w`$ of $`z^0`$ satisfy
$`h_1(z)<h_1(w)<w<z`$, so their intervals lie in the copy-$`0`$ block $`V_1`$; all points of $`V_1`$ precede
$`V_2`$. Out-neighbourhoods of vertices in $`V_0`$ lie in $`V_0`$ and do not change; other out-neighbourhoods are
order-isomorphic copies. The edgeless amalgamation only copies. $`\square`$

(For in-neighbours the analogue fails trivially: by Lemma C.1(1) the intervals of all in-neighbours of $`v`$
contain $`J(v)`$.)

**Lemma C.5 [proved; added after review 2 and checked by review 3, `notes/independent_review_3.md`].** Call a
digraph $`D`$ *nest-representable* if there are real intervals $`J(v)=[l_v,r_v]`$, $`l_v<r_v`$, such that
(a) $`l_u<l_v`$ and $`r_v<r_u`$ for every arc $`u\to v`$, and (b) $`J(w_1)\cap J(w_2)=\emptyset`$ for any two
distinct out-neighbours $`w_1,w_2`$ of a common vertex.

1. A nest-representable digraph is a multitree, and every subdigraph of a nest-representable digraph is
   nest-representable. For every $`H\in\mathcal K^{2,0110}`$, the graph of $`H`$ with the orientation of Lemma C.1
   is nest-representable: identify the points of $`H`$ with $`0,1,\dots,|V|-1`$ and put $`J(v)=[h_1(v),v]`$.
   Hence every graph in $`\mathcal G^{2,0110}`$ has a nest-representable orientation. (This property is exactly
   what Lemma C.1(1) and Lemma C.4 give; Lemma C.1(2) follows from it.)
2. If $`D`$ is nest-representable, so is its line digraph $`L(D)`$ (vertices: the arcs of $`D`$; arcs
   $`(a,b)\to(b,c)`$).
3. For every $`k`$ there is a graph of chromatic number exactly $`k`$ that lies in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$
   and has a nest-representable orientation. So the property in (1) cannot by itself refute
   $`Q^*_{k,\mathrm{Sh}}(2,0110)`$ for any $`k`$.

*Proof.* (1) By (a), $`J`$ strictly shrinks along arcs, so there is no directed cycle. Suppose there were two
distinct directed paths from $`u`$ to $`w`$. Neither is an initial segment of the other, because both end at $`w`$
and $`D`$ is acyclic. So they leave the last vertex $`x`$ of their common initial segment through distinct
out-neighbours $`w_1\ne w_2`$. By (a), $`J(w)\subseteq J(w_1)\cap J(w_2)`$, contradicting (b). Conditions (a)
and (b) survive passing to a subdigraph. For a structure: Lemma C.1(1) says that an edge joins $`x,y`$ with
$`h_1(x)<h_1(y)`$ and $`y<x`$, oriented $`x\to y`$; with $`h_1(y)<y`$ this is (a). Lemma C.4 is (b): disjointness of
the point intervals $`[h_1(w),w]`$ of $`H`$ is the same as disjointness of the real intervals.

(2) Give the vertex $`(a,b)`$ of $`L(D)`$ the interval $`J(b)`$. For an arc $`(a,b)\to(b,c)`$ we have $`b\to c`$ in $`D`$,
so (a) for $`L(D)`$ is (a) for the arc $`b\to c`$. The out-neighbours of $`(a,b)`$ are the vertices $`(b,c)`$ with
$`c`$ an out-neighbour of $`b`$; for two of them, $`(b,c)`$ and $`(b,c')`$ with $`c\ne c'`$, (b) for $`L(D)`$ is (b) for
$`c,c'`$ in $`D`$. (If one wants distinct right endpoints, as in a structure, replace $`J(b)`$ by
$`[l_b-\varepsilon_a,\,r_b+\varepsilon_a]`$ with distinct $`\varepsilon_a`$ smaller than half the least gap between
the numbers $`l_v,r_v`$; this is not needed.)

(3) By Theorem 1.6, Fact 1.2 and absoluteness (as in the proof of Theorem A(1)) there is
$`H\in\mathcal K^{2,0110}`$ whose graph has chromatic number greater than $`2^{k-1}`$.
Let $`D_H`$ be that graph with the orientation of Lemma C.1. By (1) and (2), $`L(D_H)`$ is nest-representable.
By Remark C.3, it is a subgraph of $`\mathrm{Sh}_2(|U|)`$ ($`U`$ the vertex set of $`H`$), and
$`2^{k-1}<\chi(D_H)\le 2^{\chi(L(D_H))}`$, so $`\chi(L(D_H))\ge k`$. Deleting vertices one at a time gives a subgraph
of chromatic number exactly $`k`$, still in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ and still nest-representable by
(1). $`\square`$

[computer] `interval_rep.py linedigraph SEED` builds a random structure $`H`$ of $`\mathcal K^{2,0110}`$. It checks
(a) and (b) for $`J(v)=[h_1(v),v]`$, then for the intervals of $`L(D_H)`$ given in (2), and checks the embedding of
$`L(D_H)`$ into $`\mathrm{Sh}_2`$. Separately, `interval_rep.py check8` decides nest-representability exactly: it
tries all orientations, and for each one it runs a backtracking search over the disjointness alternatives;
each branch is a system of strict inequalities, which is solvable iff it is acyclic. All $`84`$ connected,
non-bipartite, special graphs on $`8`$ vertices turn out to be nest-representable. So among connected,
non-bipartite graphs on $`8`$ vertices, Lemma C.4 excludes nothing that Lemma C.1 does not already exclude.

**Conjecture L.** For every $`H\in\mathcal K^{2,0110}`$, the graph of $`L(D_H)`$ lies in
$`\mathcal G^{2,0110}`$. It implies $`Q^*_{k,\mathrm{Sh}}(2,0110)`$ for every $`k`$, by Section 2 and Remark C.3, as
in the proof of Lemma C.5(3). (The previous version derived it from the stronger Conjecture N2, which
Theorem F refutes; Conjecture L is still open, see Remark 4A.11(2).) The *digraph form* of Conjecture L
says more: $`L(D_H)`$ is isomorphic to a subdigraph of $`D_{H'}`$ for some $`H'\in\mathcal K^{2,0110}`$. By
Proposition A.2 it would give $`Q^*_{k,\mathrm{Sh}_r}(2,0110)`$ for all $`k`$ and $`r`$.

**Conjecture L for structures of small level.** Two closure lemmas reduce the question for a single $`H`$ to
the 2-cores of the components of $`L(D_H)`$, and the bipartite fact of Section 2 reduces it further to the
non-bipartite ones (Computation L.4 does not use this last step: it checks the bipartite 2-cores too). Lemma
L.2 is stated for $`(2,0110)`$, the case used here.

**Lemma L.1 [proved].** If $`F\in\mathcal G^{n,e}`$ and $`u`$ is a vertex of $`F`$, then $`F`$ with a new vertex joined
only to $`u`$ lies in $`\mathcal G^{n,e}`$.

*Proof.* Let $`F\subseteq X(H)`$ with $`u\mapsto x\in U`$. In $`H*_xH`$ the copy $`0`$ (the restriction to
$`V_0\cup\bigcup\{V_i:e(i)=0\}`$) is isomorphic to $`H`$, so it contains a copy of $`F`$ with $`u\mapsto x^0`$. The new
edge joins $`x^0`$ to $`x^1`$, which is not in copy $`0`$: $`x\ge h_1(x)`$, so $`x\notin V_0=[\min V,h_1(x))`$, and $`x^1`$
lies in a block of copy $`1`$. $`\square`$

**Lemma L.2 [proved].** $`\mathcal G^{2,0110}`$ is closed under disjoint unions.

*Proof.* Say that $`H\in\mathcal K^{2,0110}`$ has a *free tail* $`\{q<v\}`$ if $`q<v`$ are its two largest points,
$`v\in U`$, $`h_1(v)=q`$, $`q\notin U`$, and $`v`$ is isolated in $`X`$. Then every other vertex, and its pointer, lies
below $`q`$.

(a) For every $`H_1\in\mathcal K^{2,0110}`$ there are $`H\in\mathcal K^{2,0110}`$ with a free tail $`\{q<v\}`$ and an
order-preserving injection $`\iota:V(H_1)\to V(H)\setminus\{q,v\}`$ that maps $`U(H_1)`$ into $`U(H)`$, commutes with
$`h_1`$, and maps edges to edges. Induction on the construction of $`H_1`$.
- Base structure $`K=\{p<x\}`$: take $`H=K+_pK`$, with points $`p^0<x^0<p^1<x^1`$, free tail $`\{p^1,x^1\}`$, and
  $`\iota`$ = copy $`0`$.
- $`H_1'=H_1+_cH_1`$: put $`H'=H+_{\iota(c)}H`$. The free tail of $`H`$ lies above $`\iota(c)`$, so it is duplicated,
  and its copy $`1`$ is the final segment of $`H'`$ and a free tail of $`H'`$. Extend $`\iota`$ blockwise: the shared
  part $`W`$ of $`H_1'`$ goes to the shared part of $`H'`$ by $`\iota`$, and copy $`i`$ of a point $`z\ge c`$ goes to copy
  $`i`$ of $`\iota(z)`$. This preserves the order $`W<V_0<V_1`$ of the blocks, the pointers and the edges, and
  avoids the new free tail.
- $`H_1'=H_1*_yH_1`$: put $`H'=H*_{\iota(y)}H`$, where $`h_1(\iota(y))=\iota(h_1(y))`$. The free tail lies in
  $`[\iota(y),\max V]`$, and for the pattern $`0110`$ copy $`0`$ of this interval is the last block of $`H'`$; so copy $`0`$
  of the free tail is a free tail of $`H'`$ (the new edge $`\iota(y)^0\iota(y)^1`$ does not meet it, as $`\iota(y)`$ is
  not in the tail). Extend $`\iota`$ blockwise as before; the blocks of $`H_1'`$ and of $`H'`$ come in the same
  order, and the new edge $`y^0y^1`$ goes to $`\iota(y)^0\iota(y)^1`$.

(b) Let $`H`$ have a free tail $`\{q<v\}`$ and let $`H_2\in\mathcal K^{2,0110}`$. Replay a construction of $`H_2`$ on the
tail: start with the final segment $`\{q,v\}`$, a copy of $`K`$, and apply each step $`+_c`$ or $`*_y`$ of the
construction of $`H_2`$ to the whole current structure, at the corresponding point of the final segment. All
other points lie below the point $`c`$, resp. $`h_1(y)`$, used, so they are shared, keep their vertices, pointers
and edges, and get no new edge. The final segment changes exactly as the construction of $`H_2`$ prescribes,
because its vertices have their pointers inside it. At the end the structure contains $`X(H)-v`$ and $`X(H_2)`$ on
disjoint vertex sets.

Given $`F_i\subseteq X(H_i)`$ ($`i=1,2`$), (a) and (b) give a member of $`\mathcal K^{2,0110}`$ whose graph contains
$`F_1\sqcup F_2`$. $`\square`$

**Corollary L.3.** Let $`F`$ be a finite graph. The 2-core of a component is its largest subgraph of minimum
degree at least $`2`$; it is non-empty iff the component has a cycle.

1. [proved] If the 2-core of each component of $`F`$ that has a cycle lies in $`\mathcal G^{2,0110}`$, then
   $`F\in\mathcal G^{2,0110}`$.
2. [proved, using the cited fact of Section 2 that every finite bipartite graph lies in every
   $`\mathcal G^{n,e}`$] $`F\in\mathcal G^{2,0110}`$ iff the 2-core of each non-bipartite component of $`F`$ lies in
   $`\mathcal G^{2,0110}`$.

*Proof.* (1) A component with a cycle is obtained from its 2-core by repeatedly adding a vertex of degree one
(the 2-core of a connected graph is connected), so it lies in the class by Lemma L.1. A tree is obtained in the
same way from a single vertex, which lies in the class (the base structure has one vertex). Lemma L.2 joins
the components. (2) "Only if": the class is closed under subgraphs. "If": as in (1); a component whose 2-core
is bipartite, or that is a tree, is bipartite and lies in the class by Section 2. $`\square`$

**Computation L.4 [computer, using Corollary L.3(1)].** The graph form of Conjecture L holds for every
$`H\in\mathcal K^{2,0110}_t`$ with $`t\le6`$.

*Enumeration.* `code/line_cores.py levels 5 L5.json` lists the structures of level at most $`5`$ ($`88\,924`$
counted level by level, $`88\,303`$ distinct, as the levels overlap), and `line_cores.py next 5 L5.json L6.json`
streams the $`4\,479\,282`$ children of the level-5 structures, which are all the structures of level $`6`$, with
repetitions. For each $`H`$ it computes $`L(D_H)`$ and the 2-cores of its components, up to isomorphism. The
non-bipartite ones: none for $`t\le4`$, $`8`$ at level $`5`$ (with $`9`$ to $`17`$ vertices) and $`304`$ new ones at level
$`6`$ (with $`11`$ to $`36`$ vertices). With the extra argument `bip` the same commands list the non-empty bipartite
2-cores: $`20`$ up to level $`5`$ ($`1`$ at level $`4`$, $`19`$ at level $`5`$, with $`4`$ to $`16`$ vertices) and $`417`$ new ones
at level $`6`$ (with $`6`$ to $`36`$ vertices), $`437`$ in all.

*Witnesses.* For each of these $`312+437`$ graphs a random search found a member of $`\mathcal K^{2,0110}`$ whose
graph contains it (a budgeted backtracking search over random hosts, with a SAT encoding as fallback). The
host's construction (at most $`26`$ operations) and the embedding are stored as a witness. Only the check is
meant to be reproducible, not the search: $`280`$ of the $`304`$ level-6 non-bipartite witnesses come from runs of a
scratch predecessor of `line_cores.py realize` (same host generator and matcher, no SAT fallback), the others,
and all the bipartite ones, from `line_cores.py realize` itself; the non-bipartite cores took about $`50\,000`$
random hosts in all (details in `data/line_cores.log`).

*Check.* `code/verify_line_witness.py` rebuilds each host from its construction and checks the embedding
(`witnesses`: $`312`$ of $`312`$, and $`437`$ of $`437`$ for the bipartite file). It checks that each stored
non-bipartite core is non-bipartite and finds a $`3`$-colouring of it (`colour`), and that each stored bipartite
core is bipartite with minimum degree at least $`2`$ (`bipartite`). With its own line-digraph, 2-core and
isomorphism code, `cover 6 ... all` recomputes the 2-cores of all $`4\,568\,206`$ structures of level at most $`6`$
(with repetitions) and checks that each non-empty one is isomorphic to a stored core with a verified witness:
$`252\,690`$ non-empty 2-cores met (counted with repetition), none uncovered. Both scripts use `kne.py` for the
two operations and the enumeration. An independent re-implementation of the operations, the enumeration, the line digraphs and
the coverage check (`code/independent_L4`, report in `notes/independent_verification_L4.md`) and, separately,
review 9 (`notes/independent_review_9.md`) reproduce the counts, the $`312`$ non-bipartite cores, their witnesses
and their coverage. The verifier did not see the bipartite cores; their witnesses were also checked with its
operations (`code/independent_L4/extra_bip_witnesses.py`, a script we added afterwards: $`437`$ of $`437`$), their
coverage only by our code. They serve only to avoid citing the fact of Section 2 that every finite bipartite
graph lies in the class, which covers those cores anyway. The data are in `data/line_cores_L5.json`,
`data/line_cores_L6.json` and `data/line_cores_bip.json` (with witnesses), the logs in `data/line_cores.log`
and `data/line_cores_independent.log`. By Corollary L.3(1), the graph of $`L(D_H)`$ lies in
$`\mathcal G^{2,0110}`$ for all these $`H`$.

This is evidence for Conjecture L, not a proof, and limited evidence. It concerns structures with at most
$`128`$ points and checks the graph form only, not the digraph form that Proposition A.2 needs. Moreover,
Conjecture L matters for $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ only through those $`H`$ for which $`L(D_H)`$ is
$`4`$-chromatic, and the bound $`\chi(D)\le2^{\chi(L(D))}`$ of Remark C.3 forces this only when $`\chi(X(H))\ge9`$.
All the line digraphs checked here are $`3`$-colourable: no explicit $`4`$-chromatic member of
$`\mathcal G^{2,0110}`$ is known (Section 7).

## 4A. Theorems F and G: special subgraphs of $`\mathrm{Sh}_2(6)`$ and $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(9)`$ and $`\mathrm{Sh}_2(10)`$

Added after the third review. Throughout, $`n=2`$, $`e=0110`$, and $`p(x)=h_1(x)`$ is the *pointer* of the
vertex $`x`$. Arcs are oriented as in Lemma C.1, from the outer interval $`J(x)=[p(x),x]`$ to the inner one.

**Configurations.** In every $`H\in\mathcal K^{2,0110}`$ each point is either a vertex or the pointer of some
vertex, never both: this holds in $`\mathcal K_0`$, and both amalgamations copy points together with their
roles (in $`H*_yH`$ the new pointers $`h_1(y^0)=\min V_1`$ and $`h_1(y^1)=\min V_2`$ are copies of $`p(y)`$). The
*configuration* of a set $`S`$ of vertices of $`H`$ consists of the order type of the points
$`\{p(s),s:s\in S\}`$, recording which point is the pointer of which vertex (pointers of distinct vertices may
coincide), and of the set of edges of $`H`$ inside $`S`$. In the code a configuration is a triple $`(m,V,E)`$:
points $`0,\dots,m-1`$, the list $`V`$ of pairs (pointer, point) sorted by point, and the edges $`E`$ as pairs of
indices into $`V`$.

The two amalgamations act on configurations. For a configuration $`c`$ with $`m`$ points and a cut
$`g\in\{0,\dots,m\}`$, $`c+_gc`$ is defined as in Section 1.4: the first $`g`$ points are shared, the others are
duplicated, the block order is $`W<V_0<V_1`$, and every edge is copied in both copies. For a vertex $`y`$ of $`c`$,
$`c*_yc`$ uses the block order $`W<M^0<M^1<T^1<T^0`$, where $`W`$ is the set of points below $`p(y)`$,
$`M=[p(y),y)`$ and $`T`$ is the set of points $`\ge y`$; every edge is copied in both copies and the edge $`y^0y^1`$
is added. A *phantom* for $`c`$ is a pair $`(\pi,\eta)`$ with $`\pi<\eta`$, where $`\eta`$ is a new point (not a
point of $`c`$) and $`\pi`$ is either a new point or a pointer of $`c`$; $`c*_{(\pi,\eta)}c`$ is defined by the same
block formula with $`p(y)=\pi`$ and $`y=\eta`$, but no edge is added and the phantom is not a vertex.

**Definition 4A.0 (the closure $`C_k`$).** $`C_k`$ is the least set of configurations with at most $`k`$
vertices that contains the configuration of the vertex of $`\mathcal K_0`$ and is closed under
- (R) restriction to a subset of the vertices;
- (E) $`c\mapsto`$ the restrictions of $`c+_gc`$ to at most $`k`$ vertices, for every cut $`g`$;
- (O) $`c\mapsto`$ the restrictions of $`c*_yc`$ to at most $`k`$ vertices, for every vertex $`y`$ of $`c`$;
- (P) for $`c`$ with exactly $`k`$ vertices: $`c\mapsto`$ the restrictions of $`c*_{(\pi,\eta)}c`$ to at most $`k`$
  vertices, for every phantom $`(\pi,\eta)`$.

There are finitely many configurations with at most $`k`$ vertices, so $`C_k`$ is computed by applying the
rules until nothing new appears. (`closure.py` skips the phantoms whose two points are new and lie in the
same gap $`g`$ between points of $`c`$. For them $`M`$ contains no point of $`c`$, so $`c*_{(\pi,\eta)}c`$ is $`c+_gc`$
with the two copies swapped, which rule (E) already gives.)

**Lemma 4A.1 [proved].** For every $`H\in\mathcal K^{2,0110}`$ and every set $`S`$ of at most $`k`$ vertices of
$`H`$, the configuration of $`S`$ lies in $`C_k`$.

*Proof.* Induction on $`t`$ with $`H\in\mathcal K_t`$. A structure in $`\mathcal K_0`$ has one vertex. Let $`H'`$ be
$`H+_xH`$ or $`H*_yH`$ with $`H\in\mathcal K_t`$. Let $`\rho`$ map each vertex of $`H'`$ to the vertex of $`H`$ it copies,
let $`|S|\le k`$ and $`A=\rho(S)`$. Then $`|A|\le k`$ and $`S\subseteq\rho^{-1}(A)`$. Write $`c_A`$ for the configuration of
$`A`$ in $`H`$; by induction $`c_A\in C_k`$.

(a) $`H'=H+_xH`$. Let $`g`$ be the number of points of $`c_A`$ below $`x`$. By Section 1.4, a point of $`H`$ below $`x`$
has one copy in $`H'`$ and a point $`\ge x`$ has two, one in $`V_0`$ and one in $`V_1`$. The order of $`H'`$ is
$`W<V_0<V_1`$, order-isomorphic to $`H`$ inside each block. A vertex and its pointer are copied together. The
edges of $`H'`$ are the copies of the edges of $`H`$ in $`W\cup V_0`$ and in $`W\cup V_1`$. (The two copies agree on
$`W`$, since an order isomorphism of an initial segment onto an initial segment is unique; and if $`x`$ lies
above every point of $`c_A`$, then $`g`$ is the number of points of $`c_A`$ and nothing of $`A`$ is duplicated.)
Restricted to $`\rho^{-1}(A)`$ this is exactly $`c_A+_gc_A`$. So the configuration of $`S`$ is a restriction of
$`c_A+_gc_A`$ and lies in $`C_k`$ by (E).

(b) $`H'=H*_yH`$ and $`y\in A`$. The same argument shows that the configuration of $`\rho^{-1}(A)`$ is
$`c_A*_yc_A`$, including the new edge $`y^0y^1`$. It uses the blocks $`V_0<V_1<V_2<V_3<V_4`$ of Section 1.4: $`V_0`$
corresponds to $`[\min V,p(y))`$; $`V_1`$ (copy $`0`$) and $`V_2`$ (copy $`1`$) to $`[p(y),y)`$; $`V_4`$ (copy $`0`$) and
$`V_3`$ (copy $`1`$) to $`[y,\max V]`$. Use (O).

(c) $`H'=H*_yH`$, $`y\notin A`$ and $`|A|<k`$. The set $`A\cup\{y\}`$ has at most $`k`$ vertices, so by induction its
configuration is in $`C_k`$. By (b), applied to $`A\cup\{y\}`$, the configuration of $`S`$ is a restriction of the
configuration of $`\rho^{-1}(A\cup\{y\})`$; use (O).

(d) $`H'=H*_yH`$, $`y\notin A`$ and $`|A|=k`$. The block of each point of $`\rho^{-1}(A)`$, and hence the
configuration of $`\rho^{-1}(A)`$, depends only on $`c_A`$ and on the positions of $`p(y)`$ and $`y`$ among the
points of $`c_A`$. The new edge $`y^0y^1`$ has no end in $`\rho^{-1}(A)`$. The point $`y`$ is a vertex outside $`A`$, so
it is not a point of $`c_A`$. The point $`p(y)`$ is a pointer, so it is either the pointer of a vertex of $`A`$ or
not a point of $`c_A`$. Hence $`(p(y),y)`$ is a phantom for $`c_A`$ and the configuration of $`\rho^{-1}(A)`$ is
$`c_A*_{(p(y),y)}c_A`$. Rule (P) applies because $`c_A`$ has exactly $`k`$ vertices. $`\square`$

**Computation 4A.2 [computer].** `closure.py 5` computes $`C_5`$ (about 9 minutes with 6 processes, 25 with 2). It has
28 775 configurations, of which 1, 5, 53, 977 and 27 739 have 1, 2, 3, 4 and 5 vertices
(`data/closure_C5.jsonl.gz`; SHA-256 of the sorted list `6d8fd8ec…eacc60`, printed by the script). Its
configurations with at most 4 vertices are exactly $`C_4`$ (`closure.py 4`, 14 s). Lemma 4A.1 makes the
following checks unnecessary, but they guard against programming errors:
- [computer] every configuration of 4 and of 5 vertices of every structure of level $`\le4`$ lies in $`C_5`$
  (11 630 distinct configurations), and so do all those sampled from 20 000 random structures with up to
  250 vertices (960 distinct 4-vertex and 16 277 distinct 5-vertex configurations):
  `closure_sound.py 0 20000` (`data/closure_sound.log`);
- [computer] conversely, almost all of $`C_4`$ occurs in actual structures. That run sees 960 of its 977
  configurations with 4 vertices, and `config_witness.py` rebuilds explicit structures that realize 16 of
  the other 17 exactly (`data/config_witness.log`). For the last one,
  $`(8,((3,4),(2,5),(1,6),(0,7)),((0,2),(1,3)))`$, only the configuration with the extra edge $`(0,1)`$ has
  been found. No such claim is made for 5 vertices.
- [computer, independent] A separate re-implementation of $`C_k`$ from the definitions, with four different
  methods, gives the same sets for $`k\le5`$; it also finds that dropping the restriction of rule (P) to
  configurations with exactly $`k`$ vertices does not change $`C_k`$, and that $`C_k`$ restricted to at most $`j`$
  vertices is $`C_j`$ (`notes/independent_reimplementation_C5.md`).

**Definition.** A configuration is *sub-realizable* if some configuration of $`C_5`$ has the same order type
and contains all its edges. A *representation* of a finite graph $`F`$ assigns to every vertex $`v`$ a pointer
$`l_v`$ and a point $`r_v`$ in a linear order, with $`l_v<r_v`$, all $`r_v`$ distinct, and no $`l_u`$ equal to any $`r_v`$
(pointers may coincide). It is *5-admissible* if, for every set $`T`$ of at most $`5`$ vertices of $`F`$, the
configuration of $`T`$ is sub-realizable: here the configuration of $`T`$ is the order type of the $`l_v,r_v`$
($`v\in T`$) together with the edges of $`F`$ inside $`T`$.

**Corollary 4A.3 [proved].** Every graph in $`\mathcal G^{2,0110}`$ has a 5-admissible representation.

*Proof.* Let $`\varphi`$ embed $`F`$ into the graph of some $`H\in\mathcal K^{2,0110}`$, and put
$`l_v=p(\varphi(v))`$, $`r_v=\varphi(v)`$ (points of $`H`$). For $`|T|\le5`$, the configuration of $`\varphi(T)`$ in $`H`$
lies in $`C_5`$ by Lemma 4A.1. It has the order type of $`T`$ and contains the images of the edges of $`F`$ inside
$`T`$. $`\square`$

The invariants (I0) of Lemma C.1(1) and (I2) of Lemma C.4 are the cases $`|T|=2`$ and $`|T|=3`$: a
configuration with at most 3 vertices is sub-realizable iff it satisfies them. `closure_forbidden.py`
checks one direction (every such configuration that satisfies them is sub-realizable); the other is the
case $`k\le3`$ of Proposition 4A.9 below (no configuration of $`C_5`$ with at most 3 vertices violates them).

**Theorem F.** Item 1 [proved, computer-assisted: Lemma 4A.1, Computations 4A.2 and 4A.4; a second proof
without $`C_5`$ is Corollary 4A.10; for `#58` there is also a proof by hand, Remark 4A.13(2)]. Items 2 and 3
[proved]. Item 4 [computer: item 1, the enumeration of Section 7 and stored witnesses].
1. The graphs `#58`, with edges $`05,07,12,17,23,25,36,37,45,47,56`$, and `#65`, with edges
   $`01,04,07,12,23,25,37,45,56,67`$, have no 5-admissible representation. Hence they are not in
   $`\mathcal G^{2,0110}`$.
2. Both graphs are special, so $`\mathcal G^{2,0110}`$ is a proper subclass of the class of finite special
   graphs: Conjecture N2 of the previous version is false. Indeed, orient `#58` by $`0\to5`$, $`0\to7`$,
   $`4\to5`$, $`4\to7`$, $`5\to2`$, $`5\to6`$, $`3\to2`$, $`3\to6`$, $`3\to7`$, $`1\to2`$, $`1\to7`$. Its only directed paths
   of length 2 are $`0\to5\to2`$, $`0\to5\to6`$, $`4\to5\to2`$ and $`4\to5\to6`$, there are none longer, and no arc
   joins the ends of one of them; so the orientation is acyclic and has at most one directed path between any
   two vertices (it is case (d) of Remark 4A.13(2)). Likewise
   `#65` oriented by $`0\to1`$, $`0\to4`$, $`0\to7`$, $`1\to2`$, $`3\to2`$, $`3\to7`$, $`5\to2`$, $`5\to4`$, $`5\to6`$,
   $`6\to7`$ has only the paths $`0\to1\to2`$ and $`5\to6\to7`$ of length 2, none longer, and neither $`02`$ nor $`57`$
   is an edge.
3. `#65` is a subgraph of $`\mathrm{Sh}_2(6)`$: map $`0,\dots,7`$ to $`01,13,34,23,14,45,24,12`$. So
   $`\mathcal G^{2,0110}`$ omits a special graph of $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$.
4. Of the 84 connected, non-bipartite, special graphs with 8 vertices, exactly 80 lie in
   $`\mathcal G^{2,0110}`$. The other four are `#58`, `#65` and two supergraphs of them, `#75` and `#80`.
   For each of the 80, `special8_witness.py check data/special8_witnesses.json` rebuilds a structure of
   $`\mathcal K^{2,0110}`$ from stored operations (at most 10) and verifies an embedding
   (`data/special8_witnesses.log`).

**Computation 4A.4 [computer].** Two methods, both in `rep5.py`.
- `rep5.py graph EDGES` encodes the problem in SAT. Each of the $`2|V(F)|`$ endpoints gets an order
  encoding of its position; the clauses express the conditions on a representation, (I0), (I2), and, for
  each of 48 *minimal forbidden configurations*, one clause per placement of it in $`F`$. The 48
  configurations come from `closure_forbidden.py` (`data/forbidden45.json`). For every order type with 4 or
  5 vertices, that script lists the edge-minimal configurations that are not sub-realizable and not already
  excluded by (I0), (I2) or by a forbidden 4-vertex sub-configuration. It finds 6 with 4 vertices and 42 with
  5 vertices, and it checks that all 236 order types with 4 vertices and all 2752 with 5 vertices occur in
  $`C_5`$. Sub-realizability is inherited by subsets and survives removing edges. So a representation is
  5-admissible iff it satisfies (I0) and (I2) and contains no placement of the 48 configurations.
- `rep5.py cegar EDGES` decides 5-admissibility directly from $`C_5`$, without the list. A SAT solver proposes
  representations satisfying (I0) and (I2). Each proposal is checked against $`C_5`$ on all sets of 5 vertices,
  and the order type of a failing set is excluded by one clause. This repeats until a 5-admissible
  representation appears or the clauses become unsatisfiable.

Both methods report that `#58`, `#65`, `#75` and `#80` have no 5-admissible representation (each in
under a second). Both find one for each of the 80 graphs that occur in random structures
(`special8_rep5.py`, `data/special8_rep5.log`); a failure there would have revealed an error.

**Three rules, proved by hand.** The 4-vertex part of $`C_5`$ has a short description (Rules R and S), and
one more rule, on five vertices (Rule T), is what `#65` needs.

**Lemma 4A.6 (Rule R) [proved].** Let $`H\in\mathcal K^{2,0110}`$, and let $`Z\ne Z'`$, $`a`$, $`b`$ be vertices
with arcs $`Z\to a`$, $`Z\to b`$, $`Z'\to b`$, such that $`p(Z)\le p(Z')`$ and $`p(Z')<a<p(b)`$. Then $`Z'\to a`$ is an
arc.

**Lemma 4A.7 (Rule S) [proved].** If two distinct vertices of $`H\in\mathcal K^{2,0110}`$ have two common
out-neighbours, they have the same pointer.

*Proof of both.* (The four vertices in Rule R are automatically distinct.) Induction on the construction;
the base structure has no edges. Two facts are used throughout.
- (F1) If $`u\to w`$ then $`p(u)<p(w)<w<u`$ (Lemma C.1(1)). So if $`u`$ lies in an initial segment $`I`$ of the
  order, then so do its out-neighbours and their pointers.
- (F2) Let $`H'`$ be $`H+_xH`$ or $`H*_yH`$. Let $`C_0,C_1`$ be the two copies of $`H`$ in $`H'`$, with shared part
  $`I=C_0\cap C_1`$: $`W`$, resp. $`V_0`$, an initial segment of $`H'`$. Let $`\rho_\varepsilon:C_\varepsilon\to H`$ be the
  isomorphisms, which fix $`I`$ pointwise. Every edge of $`H'`$ except the new edge $`y^0y^1`$ lies inside $`C_0`$ or
  inside $`C_1`$; call these edges *old*.

*All arcs in the hypothesis old.* Take Rule R first. The arcs $`Z\to a`$ and $`Z\to b`$ lie in one copy together
with $`Z`$: if $`Z\in I`$, then $`a,b\in I`$ by (F1); otherwise $`Z`$ lies in exactly one copy. Likewise $`Z'`$ and $`b`$
lie in one copy.

If all four vertices lie in one copy $`C_\varepsilon`$, apply $`\rho_\varepsilon`$ and the induction hypothesis,
and copy the resulting arc back into $`C_\varepsilon`$.

Otherwise $`Z\in C_\varepsilon\setminus I`$ and $`Z'\in C_\delta\setminus I`$ with $`\varepsilon\ne\delta`$, and
$`b\in C_\varepsilon\cap C_\delta=I`$. (If $`Z\in I`$, then $`a,b\in I`$ and all four lie in the copy of $`Z'`$; if
$`Z'\in I`$, then $`b\in I`$ and all four lie in the copy of $`Z`$.) Since $`I`$ is an initial segment, $`a<p(b)<b`$
gives $`a\in I`$; then $`p(Z')<a`$ gives $`p(Z')\in I`$, and $`p(Z)\le p(Z')`$ gives $`p(Z)\in I`$. Put
$`\hat Z=\rho_\varepsilon(Z)`$ and $`\hat Z'=\rho_\delta(Z')`$. In $`H`$ we have $`\hat Z\to a`$, $`\hat Z\to b`$ and
$`\hat Z'\to b`$, with $`p(\hat Z)=p(Z)`$ and $`p(\hat Z')=p(Z')`$. If $`\hat Z=\hat Z'`$ then $`\hat Z'\to a`$;
otherwise $`\hat Z'\to a`$ by induction. Its copy in $`C_\delta`$ is the arc $`Z'\to a`$.

Rule S is the same: $`u,a,b`$ lie in one copy and so do $`v,a,b`$. If not all four lie in one copy, then
$`u\in C_\varepsilon\setminus I`$, $`v\in C_\delta\setminus I`$ with $`\varepsilon\ne\delta`$, and $`a,b\in I`$. Then
$`p(u)<p(a)<a`$ gives $`p(u)\in I`$, and likewise $`p(v)\in I`$. The vertices $`\rho_\varepsilon(u)`$ and $`\rho_\delta(v)`$ of $`H`$ have the pointers
$`p(u)`$, $`p(v)`$ and the common out-neighbours $`a,b`$, so $`p(u)=p(v)`$ by induction (or trivially, if they
coincide).

*The new arc in a hypothesis.* In $`H*_yH`$ the new arc is $`y^0\to y^1`$, where $`y^0=\min V_4`$,
$`y^1=\min V_3`$, $`p(y^0)=\min V_1`$ and $`p(y^1)=\min V_2`$. By (F1):
- (N1) The other out-neighbours of $`y^0`$ are the copies in $`C_0`$ of out-neighbours of $`y`$. They and their
  pointers lie in the copy of $`(p(y),y)`$, that is, in $`V_1`$.
- (N2) The other in-neighbours of $`y^1`$ are the copies in $`C_1`$ of in-neighbours $`u`$ of $`y`$. They lie in
  $`V_3`$, because $`u>y`$, and their pointers lie in $`V_0`$, because $`p(u)<p(y)`$.

We show that none of the three arcs in the hypothesis of Rule R is the new arc. At most one of them can be,
since $`a\ne b`$ and $`Z\ne Z'`$.
- If $`Z\to a`$ is the new arc, then $`a=y^1\in V_3`$, while $`p(b)\in V_1`$ by (N1). This contradicts
  $`a<p(b)`$.
- If $`Z\to b`$ is the new arc, then $`Z=y^0`$ and $`p(Z')\in V_0`$ by (N2). So $`p(Z')<\min V_1=p(Z)`$, a
  contradiction.
- If $`Z'\to b`$ is the new arc, then $`Z\in V_3`$ by (N2), so $`Z`$ lies only in $`C_1`$, and so does its
  out-neighbour $`a`$ (the arc $`Z\to a`$ is old, as the new arc starts at $`y^0\ne Z`$). But
  $`\min V_1=p(Z')<a<p(b)=\min V_2`$ puts $`a`$ in $`V_1`$, which is disjoint from $`C_1`$.

For Rule S, by symmetry say $`u\to a`$ is the new arc. Then $`v\in V_3`$ by (N2), so its out-neighbour $`b`$ lies
in $`C_1`$. But $`b\in V_1`$ by (N1), and $`V_1`$ is disjoint from $`C_1`$. $`\square`$

**Lemma 4A.8 (Rule T) [proved].** Let $`H\in\mathcal K^{2,0110}`$, and let $`Z\ne Z'`$, $`a`$, $`b`$, $`m`$ be vertices
with arcs $`Z\to a`$, $`Z\to b`$, $`Z'\to a`$, $`Z'\to m`$ and $`m\to b`$. Then $`p(Z)=p(Z')`$.

*Proof.* The five vertices are distinct. If $`a=b`$, then $`a`$ and $`m`$ are out-neighbours of $`Z'`$ with
$`J(a)\subset J(m)`$, against (I2). In the same way $`a=m`$ is excluded (out-neighbours $`a,b`$ of $`Z`$) and so is
$`Z=m`$ (out-neighbours $`Z,a`$ of $`Z'`$). Finally $`Z'=b`$ would give arcs $`Z'\to m\to Z'`$, against (F1). So the
five arcs are distinct. We use induction on the construction, with (F1) and (F2) as above, and one more
fact.
- (F3) An old arc lies inside $`C_0`$ or inside $`C_1`$. So if one end of an old arc lies in only one copy,
  the other end lies in that copy too. With (F1): if the tail of an old arc lies in a copy $`C_\varepsilon`$,
  so does its head.

*All five arcs old.* If all five vertices lie in one copy $`C_\varepsilon`$, apply $`\rho_\varepsilon`$ and the
induction hypothesis. If $`Z\in I`$, then $`a,b\in I`$ by (F1), and $`a,m`$ (with $`Z'`$) and then $`b`$ (with $`m`$)
lie in the copy of $`Z'`$ by (F3); so all five lie in one copy. If $`Z'\in I`$, then $`a,m,b\in I`$, and all five
lie in the copy of $`Z`$. So we may assume $`Z\in C_\varepsilon\setminus I`$ and $`Z'\in C_\delta\setminus I`$. If
$`\varepsilon=\delta`$, all five lie in $`C_\varepsilon`$ by (F3). Otherwise $`a\in C_\varepsilon\cap C_\delta=I`$.
Also $`m\in C_\delta`$, so $`b\in C_\delta`$ (with $`m`$) and $`b\in C_\varepsilon`$ (with $`Z`$), and $`b\in I`$. By
(F1), $`p(Z)<p(a)<a`$ and $`p(Z')<p(a)`$, so $`p(Z),p(Z')\in I`$. In $`H`$, the vertices $`\hat Z=\rho_\varepsilon(Z)`$,
$`\hat Z'=\rho_\delta(Z')`$ and $`\hat m=\rho_\delta(m)`$ satisfy the hypothesis together with $`a`$ and $`b`$, and
$`p(\hat Z)=p(Z)`$, $`p(\hat Z')=p(Z')`$. So $`p(Z)=p(Z')`$ by induction, or trivially if $`\hat Z=\hat Z'`$.

*The new arc among the five.* Exactly one of the five arcs is $`y^0\to y^1`$. Besides (N1) and (N2):
- (N3) The out-neighbours of $`y^1`$ are the copies in $`C_1`$ of out-neighbours of $`y`$. They lie in the copy
  of $`(p(y),y)`$ in $`C_1`$, that is, in $`V_2`$.
- (N4) The in-neighbours of $`y^0`$ are the copies in $`C_0`$ of in-neighbours $`u`$ of $`y`$. They lie in $`V_4`$,
  and their pointers lie in $`V_0`$.

Recall that $`V_1`$ and $`V_4`$ lie only in $`C_0`$, and $`V_2`$ and $`V_3`$ only in $`C_1`$.
- $`Z\to a`$ new: $`Z'\in V_3`$ by (N2) and $`b\in V_1`$ by (N1). By (F3) the old arc $`Z'\to m`$ puts $`m`$ in $`C_1`$,
  and then the old arc $`m\to b`$ puts $`b`$ in $`C_1`$. But $`b\in V_1`$.
- $`Z\to b`$ new: $`m\in V_3`$ by (N2) and $`a\in V_1`$ by (N1). By (F3) the old arcs $`Z'\to a`$ and $`Z'\to m`$ put
  $`Z'`$ in $`C_0`$ and in $`C_1`$, so $`Z'\in I`$, and $`m\in I`$ by (F1). But $`m\in V_3`$.
- $`Z'\to a`$ new: $`Z\in V_3`$ by (N2). Also $`m,p(m)\in V_1`$ by (N1), so $`b\in V_1`$ by (F1), since $`V_1`$ is an
  interval. By (F3) the old arc $`Z\to b`$ puts $`b`$ in $`C_1`$, a contradiction.
- $`Z'\to m`$ new: $`a\in V_1`$ by (N1) and $`b\in V_2`$ by (N3). By (F3) the old arcs $`Z\to a`$ and $`Z\to b`$ put
  $`Z`$ in $`C_0`$ and in $`C_1`$, so $`Z\in I`$, and $`b\in I`$ by (F1). But $`b\in V_2`$.
- $`m\to b`$ new, i.e. $`m=y^0`$ and $`b=y^1`$: then $`Z\in V_3`$ and $`p(Z)\in V_0`$ by (N2), and $`Z'\in V_4`$ and
  $`p(Z')\in V_0`$ by (N4). By (F3) the old arcs $`Z\to a`$ and $`Z'\to a`$ put $`a`$ in $`C_1`$ and in $`C_0`$, so
  $`a\in I`$. In $`H`$, the vertices $`\rho_1(Z)`$ and $`\rho_0(Z')`$ have the two common out-neighbours $`a`$ and $`y`$,
  and their pointers are $`p(Z)`$ and $`p(Z')`$, which lie in $`I`$. By Rule S (Lemma 4A.7), or trivially if the
  two vertices coincide, $`p(Z)=p(Z')`$. $`\square`$

[computer] As a cross-check, `rules.py check 5 2000` finds no violation of the three rules in 2000 random
structures, with 174 vertices on average, nor in any configuration of $`C_5`$ (`data/rules_check.log`). The
structures contain 430 986 tuples $`(Z,Z',a,b)`$ satisfying the hypothesis of Rule R, 153 568 pairs of vertices
with two common out-neighbours (Rule S) and 41 418 tuples of five distinct vertices satisfying the hypothesis
of Rule T. No tuple with a repeated vertex satisfies the hypothesis of Rule T, in the structures or in $`C_5`$.
Three configurations of $`C_5`$ contain the hypothesis of Rule T, all with $`p(Z)=p(Z')`$. Each rule is a
statement about the configuration of at most five vertices, so by Lemma 4A.1 this check of $`C_5`$ is by itself
a second, computer-assisted proof of the three rules, independent of the proofs by hand (it rests on
Lemma 4A.1 and Computation 4A.2 instead).

**Proposition 4A.9 [computer].** For $`k\le4`$, a configuration with $`k`$ vertices lies in $`C_k`$ iff it
satisfies (I0), (I2), Rule R and Rule S. (The computation compares with the $`k`$-vertex part of $`C_5`$, which is
$`C_k`$ by Computation 4A.2.) For $`k=5`$, the configurations that satisfy (I0), (I2), R and S
number 27 799, and Rule T removes 6 of them; $`C_5`$ consists of 27 739 of the remaining 27 793
(`rules.py compare`, `data/rules_vs_closure.log`).

So $`C_4`$ adds nothing to the four rules (I0), (I2), R and S, which are proved by hand (Lemmas C.1, C.4,
4A.6, 4A.7). On five vertices the closure excludes 60 configurations that these four rules allow. Rule T
accounts for 6 of them; rules that would explain the other 54 are not known.

**Corollary 4A.10 (a second proof of the exclusion in Theorem F(1), without $`C_5`$) [proved,
computer-assisted: Lemmas C.1, C.4 and 4A.6–4A.8, and the SAT search of `rules.py graph`].**
$`G_{58}\notin\mathcal G^{2,0110}`$ and $`G_{65}\notin\mathcal G^{2,0110}`$. Suppose a graph $`F`$ on eight vertices
is embedded in the graph of a structure. The edges of the structure among the eight image vertices would form
a host graph on $`V(F)`$ that contains $`F`$: the induced graph on the image, which is why Rule R, whose
conclusion is an arc between two image vertices, may be imposed. The pointers and points of the image
vertices form a representation in the sense of the Definition before Corollary 4A.3, and with it the host
graph would satisfy (I0), (I2) and Rules R, S and T. `rules.py graph` encodes this in SAT, with one variable
for each possible host edge, and finds it unsatisfiable for `#58`, `#65`, `#75` and `#80`. For
`#58`, `#75` and `#80` Rules R and S suffice; `#65` needs Rule T as well. As they must be, all 80 graphs
that occur are satisfiable (`rules.py special8`, `data/rules_special8.log`).

**Remarks 4A.11.**
1. *Four vertices do not suffice for `#65`* [computer]. With the 4-vertex conditions alone, `#65` has a
   representation: both with sub-realizability in $`C_4`$ for every set of at most 4 vertices, and with the
   stronger host-graph version of (I0), (I2), R and S used in Corollary 4A.10, where one host graph serves
   all sets at once (`rules.py graph` with rules RS). In the encoding of Computation 4A.4, one set that excludes it
   consists of the six 4-vertex configurations and 8 of the 42 five-vertex ones (indices 22, 23 and 42–47 of
   `data/forbidden45.json`); none of these 14 can be dropped (`rep5.py need65`, `data/rep5_need65.log`). In the
   setting of Corollary 4A.10, the six five-vertex configurations that Rule T removes are exactly what is missing:
   together with (I0), (I2), R and S they exclude `#65`, and none of the six can be dropped (a check with
   the six forbidden as exact host configurations, `rules.py need65`, `data/rules_need65.log`; not needed
   for the corollary).
2. *Theorem F does not decide Conjecture L* [computer]. Consider any orientation of `#65` (or of `#58`) under which
   it embeds in a line digraph $`L(D)`$. The forced identifications give a smallest $`D_0`$, and in every case
   $`D_0`$ contains a triangle (`line_preimages.py`). Any such $`D`$ contains a quotient of $`D_0`$ without loops,
   and such a quotient keeps the triangle. So neither graph is a subgraph of any $`L(D_H)`$, because $`D_H`$ is
   triangle-free (Remark E.1).
3. *What the earlier sampling got wrong* [computer]. Section 7 reported nineteen 4-vertex configurations that had
   never been seen in random structures. Ten of them indeed never occur: they are not in $`C_4`$. By
   Proposition 4A.9 each violates Rule R or Rule S, and eight of the ten contain one of the six minimal
   forbidden configurations. Eight of the other nine occur in larger structures (`config_witness.py`). One
   of these eight, $`(8,((3,4),(2,5),(1,6),(0,7)),((0,1),(0,2),(1,3)))`$, is realized exactly by the last
   witness of `config_witness.py`, the structure that realizes the configuration left open in Computation
   4A.2 only with the extra edge $`(0,1)`$. The ninth is that open configuration.

**Cycles with two sources.** Rules S and T are the first two cases of a statement about cycles of every
length.

**Lemma 4A.12 (two-source cycles) [proved].** Let $`H\in\mathcal K^{2,0110}`$, and let $`\Gamma`$ be a cycle in
the graph of $`H`$ whose orientation has exactly two sources $`Z\ne Z'`$. Then $`p(Z)=p(Z')`$.

In a multitree (Lemma C.1(2)) every cycle has at least two sources, since a cycle with one source is the
union of two directed paths with the same ends. A cycle with $`s`$ sources has $`s`$ sinks, so cycles of length 4
and 5 have exactly two sources, and Rules S and T are the cases of length 4 and 5. The proof below does not
use Lemmas 4A.7 and 4A.8.

Going around $`\Gamma`$, sources and sinks alternate. So $`\Gamma`$ has exactly two sinks $`a\ne b`$, and it is the
union of four directed paths $`Z\rightsquigarrow a`$, $`Z\rightsquigarrow b`$, $`Z'\rightsquigarrow a`$,
$`Z'\rightsquigarrow b`$, any two of which meet only in a common end. By (F1) the pointer increases strictly
along directed paths, so $`p(Z)<p(a)<a`$, and likewise for $`Z'`$ and for $`b`$.

- (M) Let $`\hat Z\ne\hat Z'`$ and $`a\ne b`$ be vertices of $`H`$ with directed paths $`P:\hat Z\rightsquigarrow a`$,
  $`Q:\hat Z\rightsquigarrow b`$, $`P':\hat Z'\rightsquigarrow a`$ and $`Q':\hat Z'\rightsquigarrow b`$, such that
  $`P\cap Q=\{\hat Z\}`$ and $`P'\cap Q'=\{\hat Z'\}`$. Then $`H`$ has a cycle whose only sources are $`\hat Z`$ and
  $`\hat Z'`$.

*Proof of (M).* By Lemma C.1(2) there is at most one directed path between two vertices, and since the
orientation is acyclic, a directed walk is a path. Suppose that $`P`$ and $`Q'`$ have a common vertex $`w`$. Then
$`\hat Z\rightsquigarrow w`$ along $`P`$, followed by $`w\rightsquigarrow b`$ along $`Q'`$, is a directed path from
$`\hat Z`$ to $`b`$, so it is $`Q`$, and $`w\in P\cap Q=\{\hat Z\}`$. Thus $`\hat Z`$ lies on $`Q'`$. Then
$`\hat Z'\rightsquigarrow\hat Z\rightsquigarrow a`$ is $`P'`$, so $`\hat Z\in P'\cap Q'=\{\hat Z'\}`$, a contradiction.
Hence $`P\cap Q'=\emptyset`$, and in the same way $`P'\cap Q=\emptyset`$. Neither $`\hat Z`$ nor $`\hat Z'`$ lies on the
other's paths: for instance, $`\hat Z\in P'`$ would make $`\hat Z'\rightsquigarrow\hat Z\rightsquigarrow b`$ equal to
$`Q'`$, against $`P\cap Q'=\emptyset`$. Let $`m_a`$ be the first vertex of $`P`$ that lies on $`P'`$ (it exists, since
$`a\in P'`$), and $`m_b`$ the first vertex of $`Q`$ that lies on $`Q'`$. Then $`m_a,m_b\notin\{\hat Z,\hat Z'\}`$, and
$`m_a\ne m_b`$ because $`P\cap Q=\{\hat Z\}`$. The four segments $`P[\hat Z,m_a]`$, $`P'[\hat Z',m_a]`$,
$`Q'[\hat Z',m_b]`$ and $`Q[\hat Z,m_b]`$ pairwise meet only in common ends: for the two segments ending at $`m_a`$
this is the choice of $`m_a`$, likewise for $`m_b`$, and the other pairs lie in $`P\cap Q`$, $`P'\cap Q'`$,
$`P\cap Q'`$ or $`P'\cap Q`$. So they form a cycle. Its sources are $`\hat Z`$ and $`\hat Z'`$, its sinks are $`m_a`$ and
$`m_b`$, and every other vertex is interior to one of the four segments. $`\square`$

*Proof of Lemma 4A.12.* Induction on the construction, with (F1), (F2) and (F3); by (F3), an old directed
path lies in every copy that contains its first vertex. The base structure has no edges.

(i) *All arcs of $`\Gamma`$ old.* The paths from $`Z`$ lie in a copy containing $`Z`$, and those from $`Z'`$ in a copy
containing $`Z'`$. If some copy $`C_\varepsilon`$ contains both $`Z`$ and $`Z'`$, it contains $`\Gamma`$; apply
$`\rho_\varepsilon`$ and the induction hypothesis. Otherwise $`Z\in C_\varepsilon\setminus I`$ and
$`Z'\in C_\delta\setminus I`$ with $`\varepsilon\ne\delta`$. Then $`a,b\in C_\varepsilon\cap C_\delta=I`$, and
$`p(Z),p(Z')\in I`$ because they lie below $`a`$. Put $`\hat Z=\rho_\varepsilon(Z)`$ and $`\hat Z'=\rho_\delta(Z')`$, so
that $`p(\hat Z)=p(Z)`$ and $`p(\hat Z')=p(Z')`$. If $`\hat Z=\hat Z'`$ we are done. Otherwise the images of
$`Z\rightsquigarrow a`$ and $`Z\rightsquigarrow b`$ under $`\rho_\varepsilon`$, and of $`Z'\rightsquigarrow a`$ and
$`Z'\rightsquigarrow b`$ under $`\rho_\delta`$, satisfy the hypotheses of (M), because $`\rho_\varepsilon`$ and
$`\rho_\delta`$ are injective and fix $`a`$ and $`b`$. So $`H`$ has a cycle whose only sources are $`\hat Z`$ and
$`\hat Z'`$, and $`p(\hat Z)=p(\hat Z')`$ by induction.

(ii) *The new arc $`y^0\to y^1`$ of $`H*_yH`$ lies on $`\Gamma`$.* Name the sources and sinks so that it lies on
$`Z\rightsquigarrow a`$.
- The part $`Z\rightsquigarrow y^0`$ lies in $`V_4`$: each of its arcs ends at a vertex of $`V_4`$ and starts at a
  larger point, and $`V_4`$ is the last block.
- The vertices of $`y^1\rightsquigarrow a`$ other than $`y^1`$ are descendants of $`y^1`$. By (F1) they lie strictly
  between $`p(y^1)=\min V_2`$ and $`y^1=\min V_3`$, that is, in $`V_2`$. So $`a\in V_2\cup\{y^1\}`$, and $`a\notin C_0`$.
- The arcs of $`Z'\rightsquigarrow a`$ are old. Going backwards from $`a`$, the head of each arc lies only in
  $`C_1`$, so its tail lies in $`C_1`$ by (F3), and not in $`I`$, as otherwise the head would be in $`I`$ by (F1). So
  $`Z'\in C_1\setminus I`$, and $`Z'\rightsquigarrow b`$ lies in $`C_1`$. As $`Z\rightsquigarrow b`$ lies in $`C_0`$, we
  get $`b\in C_0\cap C_1=I`$.
- $`Z\ne y^0`$. Otherwise $`Z\rightsquigarrow b`$ starts with an arc from $`y^0`$ to a vertex $`v\ne y^1`$, and
  $`v,p(v)\in V_1`$ by (N1). By (F1) the descendants of $`v`$ lie between $`p(v)`$ and $`v`$, so $`b\in V_1`$, against
  $`b\in I`$.
- So $`Z\in V_4\setminus\{y^0\}`$, and $`u=\rho_0(Z)`$ is a proper ancestor of $`y`$ in $`H`$. By (F1), $`p(u)<p(y)`$,
  so $`p(Z)\in V_0=I`$ and $`p(u)=p(Z)`$. Also $`p(Z')\in I`$, since $`p(Z')<b`$.

In $`H`$, let $`\hat a=\rho_1(a)`$; it is $`y`$ or a descendant of $`y`$, so $`\hat a>p(y)`$ and $`\hat a\ne b`$. Let $`P`$ be
the image under $`\rho_0`$ of $`Z\rightsquigarrow y^0`$ followed by the image under $`\rho_1`$ of
$`y^1\rightsquigarrow a`$: a directed path $`u\rightsquigarrow y\rightsquigarrow\hat a`$. Let
$`Q=\rho_0(Z\rightsquigarrow b)`$, $`P'=\rho_1(Z'\rightsquigarrow a)`$ and $`Q'=\rho_1(Z'\rightsquigarrow b)`$. Since
$`\rho_1`$ is injective, $`P'\cap Q'=\{\rho_1(Z')\}`$. Since $`\rho_0`$ is injective, the first part of $`P`$ meets $`Q`$
only in $`u`$. Suppose $`Q`$ contained a vertex $`w`$ of the second part, that is, $`y`$ or a descendant of $`y`$. Then
the initial segment $`u\rightsquigarrow w`$ of $`Q`$ would be the unique directed path from $`u`$ to $`w`$, which
passes through $`y`$. So $`Z\rightsquigarrow b`$ would pass through $`\rho_0^{-1}(y)=y^0`$, which lies on
$`Z\rightsquigarrow a`$; this is impossible since $`Z\ne y^0`$. So $`P\cap Q=\{u\}`$. If $`u=\rho_1(Z')`$, then
$`p(Z)=p(u)=p(Z')`$. Otherwise (M) and the induction hypothesis give $`p(u)=p(\rho_1(Z'))`$, that is,
$`p(Z)=p(Z')`$. $`\square`$

**Remarks 4A.13.**
1. [computer] `rules.py cycles 5 1000 9` checks Lemma 4A.12 on 1000 random structures (169 vertices on
   average): 340 590 cycles of length at most 9 have exactly two sources, and in all of them the two sources
   have the same pointer (`data/rules_cycles.log`). With cycles of length at most 11, `rules.py cycles 11
   150 11` finds 36 111 more in 150 structures, again without exception (`data/rules_cycles_L11.log`).
2. *`#58` by hand* [proved]. The graph `#58` is the union of its three 4-cycles $`0\,5\,4\,7`$, $`5\,2\,3\,6`$
   and $`7\,1\,2\,3`$ (together they have the 11 edges), and the last two share the edge $`23`$. In a multitree
   orientation a 4-cycle has two sources and two sinks, which alternate around it, so its orientation is
   fixed by the choice of its two sources. In $`5\,2\,3\,6`$ the arc on $`23`$ is $`2\to3`$ iff the sources are
   $`2,6`$, and in $`7\,1\,2\,3`$ iff they are $`7,2`$; so these two choices go together. Hence `#58` has at most
   four multitree orientations (exactly four, by the computation below), with sources (a) $`\{5,7\},\{2,6\},\{7,2\}`$; (b) $`\{0,4\},\{2,6\},\{7,2\}`$;
   (c) $`\{5,7\},\{5,3\},\{1,3\}`$; (d) $`\{0,4\},\{5,3\},\{1,3\}`$ in the three cycles. By Rule S the two sources
   of each 4-cycle have the same pointer. The 5-cycle $`0\,5\,2\,1\,7`$ has exactly two sources, $`2,7`$ in (a),
   $`0,2`$ in (b), $`5,1`$ in (c) and $`0,1`$ in (d), and by Rule T they have the same pointer (in (b), for
   example, take $`(Z,Z',a,m,b)=(2,0,5,7,1)`$: $`2\to5`$, $`2\to1`$, $`0\to5`$, $`0\to7`$, $`7\to1`$). So
   $`p(2)=p(5)=p(7)`$ in (a), $`p(0)=p(2)=p(7)`$ in (b), $`p(1)=p(3)=p(5)=p(7)`$ in (c) and $`p(0)=p(1)=p(3)=p(5)`$
   in (d). But $`2\to5`$, $`0\to7`$, $`1\to7`$ and $`0\to5`$ are arcs of (a), (b), (c) and (d) respectively, and the
   pointer increases strictly along arcs (Lemma C.1(1)). (In (a) and (c) Rule S alone already gives
   $`p(2)=p(5)`$, resp. $`p(1)=p(7)`$; Rule T is needed only in (b) and (d).) So $`G_{58}\notin\mathcal G^{2,0110}`$,
   without any computation; with Theorem F(2), also proved by hand, this already refutes Conjecture N2.
   [computer] The same conditions, applied by `rules.py orient` to all orientations: none of the 2048
   orientations of `#58` is a multitree with strictly increasing pointers along arcs that satisfies Lemma
   4A.12 on every cycle (exactly four are multitrees, as above). These conditions concern only the edges of
   the graph, so extra edges of the structure do not matter. For `#65`, 20 of its 1024 orientations pass,
   so more is needed there; Corollary 4A.10 also uses the points, (I2) and Rule R. As they must, all 80 graphs
   that occur pass (`rules.py orient8`, `data/rules_orient8.log`).
3. *A conjecture* [heuristic]. In the first run of item 1, about 16.6 million cycles have three or four
   sources, and in none of them do all the sources have different pointers. In the second run, about 14.2
   million cycles have three to five sources, again with none. (In that run no cycle with five sources had
   more than three distinct source pointers; review 5 found 11-cycles with five sources and four distinct
   source pointers, two of them still equal, so this is not general.) We conjecture that in every cycle of a
   structure of $`\mathcal K^{2,0110}`$ two of the sources have the same pointer. Lemma 4A.12 is the case of two
   sources.
4. *`#65` by hand, up to an enumeration* [proved; the list of orientations by computer]. Of the 1024
   orientations of `#65`, exactly 44 are multitrees, in 8 classes under the 8 automorphisms of `#65`. In
   each of them, each of the four 5-cycles has exactly two sources, and Rule T gives them the same pointer.
   In 24 orientations (four classes) these equalities give the two ends of an arc the same pointer, against
   Lemma C.1(1). In each of the other 20 there is a vertex $`Z`$ with two out-neighbours $`a,b`$, and arcs
   $`Z_1\to b`$ and $`Z_2\to a`$ with $`p(Z_1)=p(Z_2)=p(Z)`$ by these equalities. By (I2), $`J(a)`$ and $`J(b)`$ are
   disjoint. If $`J(a)<J(b)`$, then $`p(Z_1)=p(Z)<p(a)<a<p(b)`$, and Rule R gives an arc $`Z_1\to a`$; if
   $`J(b)<J(a)`$, it gives $`Z_2\to b`$. In every case this arc makes a second directed path between two vertices,
   against Lemma C.1(2). For example, take the orientation of `#65` in Theorem F(2). Rule T on the 5-cycles
   $`0\,1\,2\,3\,7`$, $`0\,1\,2\,5\,4`$ and $`7\,3\,2\,5\,6`$ gives $`p(0)=p(3)=p(5)`$. At $`Z=3`$, with $`a=2`$, $`b=7`$,
   $`Z_1=0`$ and $`Z_2=5`$, Rule R gives $`0\to2`$, a second path besides $`0\to1\to2`$, or $`5\to7`$, besides
   $`5\to6\to7`$. `rules.py hand65` prints the reason for each of the 44 orientations, one line each
   (`data/rules_hand65.log`). Extra edges of the structure do not matter: Rules R and T need only the arcs
   named, and a sub-digraph of a multitree is a multitree. This is a third proof that
   $`G_{65}\notin\mathcal G^{2,0110}`$. It uses Lemmas C.1, C.4, 4A.6 and 4A.8 and a list of 44 lines, each
   checkable by hand, but no SAT solver and not $`C_5`$.

**Four-chromatic subgraphs of $`\mathrm{Sh}_2(9)`$.** Since $`\chi(\mathrm{Sh}_2(N))=\lceil\log_2N\rceil`$,
$`\mathrm{Sh}_2(9)`$ is the smallest $`4`$-chromatic $`\mathrm{Sh}_2(N)`$. It is not special (Theorem C), so it is not in
$`\mathcal G^{2,0110}`$. What matters for Theorem A(1) is whether its $`4`$-chromatic *subgraphs* are, and some of
them are special. With (I0) and (I2) alone, `rules.py shift 9 none` finds a $`4`$-chromatic subgraph with 25
vertices and 56 edges that has a representation (`data/shift9_rules_none.log`; the script re-checks the graph
and the representation with independent code). Such a graph is special: two directed paths with the same
ends would split at some vertex into two out-neighbours whose intervals are disjoint by (I2), but both
contain the interval of the common end by (I0).

**Theorem G [proved, computer-assisted: Theorem F(1) and 33 stored 3-colourings; for item 2, Lemmas C.1,
C.4, 4A.6 and 4A.7 with a SAT check on 11 vertices; Computation 4A.14 checks item 2 again; item 3 is
Computation 4A.17: two searches with $`C_5`$, and one with Lemmas C.1, C.4, 4A.6 and 4A.7 only].** No $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$, or of
$`\mathrm{Sh}_2(10)`$, lies in $`\mathcal G^{2,0110}`$. More precisely:
1. every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ contains the graph $`K`$ below, with 19 vertices and 33
   edges, and $`K`$ contains a copy of `#65`;
2. $`K`$ also contains a graph $`L`$ with 11 vertices and 16 edges that has no representation satisfying the
   conditions on sets of at most 4 vertices. So these conditions already exclude every $`4`$-chromatic subgraph
   of $`\mathrm{Sh}_2(9)`$, although they do not exclude `#65` (Remark 4A.11(1));
3. no $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$ has a $`5`$-admissible representation, or a representation
   that satisfies (I0), (I2) and Rules R and S with a host graph as in Corollary 4A.10. So none lies in
   $`\mathcal G^{2,0110}`$ (Corollary 4A.3, or the argument of Corollary 4A.10). Here no edge is forced, and the
   conditions on 4 vertices of the subgraph are not enough (Section 8).

Write $`ab`$ for the vertex $`(a,b)`$ of $`\mathrm{Sh}_2(9)`$, so that the edges are the pairs $`ab`$-$`bc`$ with
$`a<b<c`$. Then
- $`K`$: 01-12 01-13 01-14 01-15 13-34 13-35 13-36 13-37 14-45 14-46 14-47 15-56 15-57 23-34 23-35 23-36 23-37
  24-45 24-46 24-47 25-56 25-57 34-45 34-46 34-47 35-56 35-57 37-78 45-56 45-57 47-78 57-78 67-78;
- $`L`$: 13-34 13-35 23-34 23-35 23-37 24-45 24-47 34-45 34-47 35-56 35-57 37-78 45-56 45-57 47-78 57-78.

The independent verification (`notes/independent_verification_sh9.md`) found $`K`$ and $`L`$; we reproduced
both with our own code.

*Proof.* (1) An edge $`e`$ of $`\mathrm{Sh}_2(9)`$ lies in every $`4`$-chromatic subgraph iff
$`\mathrm{Sh}_2(9)-e`$ is 3-colourable. Indeed, a subgraph without $`e`$ is a subgraph of $`\mathrm{Sh}_2(9)-e`$, and
$`\mathrm{Sh}_2(9)-e`$ is itself such a subgraph. For each of the 33 edges of $`K`$,
`data/sh9_forced_colourings.json` stores a 3-colouring of the 36 vertices under which that edge is the only
monochromatic edge of $`\mathrm{Sh}_2(9)`$. `forced_edges.py check` verifies all 33 without a solver
(`data/sh9_forced_check.log`). For each of the other 51 edges, $`\mathrm{Sh}_2(9)-e`$ is not 3-colourable (SAT,
`forced_edges.py find 9 OUT.json`); this is not used. The map $`0\mapsto01`$, $`1\mapsto14`$, $`2\mapsto45`$, $`3\mapsto34`$,
$`4\mapsto15`$, $`5\mapsto56`$, $`6\mapsto35`$, $`7\mapsto13`$ sends the ten edges $`01,04,07,12,23,25,37,45,56,67`$ of
`#65` to the edges 01-14, 01-15, 01-13, 14-45, 34-45, 45-56, 13-34, 15-56, 35-56, 13-35 of $`K`$. So every
$`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ contains a copy of `#65`. Since $`\mathcal G^{2,0110}`$ is closed
under subgraphs, Theorem F(1) gives the theorem.

(2) The conditions on 4 vertices need no computation. Each of the six forbidden configurations with 4
vertices is a path $`a`$–$`Z`$–$`b`$–$`Z'`$ with arcs $`Z\to a`$, $`Z\to b`$, $`Z'\to b`$ that satisfy the hypothesis of
Rule R, while $`Z'\to a`$ is not an arc. In four of them $`p(Z')\ge p(a)`$, so the arc $`Z'\to a`$ that Rule R
forces is impossible by Lemma C.1(1). In the other two it would give $`Z`$ and $`Z'`$ the two common
out-neighbours $`a,b`$, although $`p(Z)\ne p(Z')`$, against Rule S (`rules.py six`, `data/rules_six.log`). The
hypotheses of Rule R concern only these three arcs and the order, so extra edges of a structure do not help.
So the conditions on at most 4 vertices, namely (I0), (I2) and no placement of the six configurations, hold
for every graph in $`\mathcal G^{2,0110}`$ by Lemmas C.1, C.4, 4A.6 and 4A.7 alone, all proved by hand. (By
Computation 4A.4 they are also exactly the sub-realizability of every set of at most 4 vertices.)

$`L\subseteq K`$ by inspection. Number the vertices of $`L`$ as 13, 23, 24, 34, 35, 37, 45, 47, 56, 57, 78 $`\mapsto`$
$`0,\dots,10`$, as `forced_edges.py check` prints. With the option 4, `rep5.py graph` finds no representation of
$`L`$ that satisfies (I0) and (I2) and contains no placement of the six configurations. So
$`L\notin\mathcal G^{2,0110}`$. In the host-graph setting of Corollary 4A.10, `rules.py graph` with Rules R and
S also finds no host graph on $`V(L)`$ that contains $`L`$ and has a representation satisfying (I0), (I2), R and
S. Neither rule suffices alone (`data/sh9_L_checks.log`). Every $`4`$-chromatic subgraph $`F`$ of
$`\mathrm{Sh}_2(9)`$ contains $`L`$ by (1), and a representation of $`F`$ satisfying these conditions would restrict
to one of $`L`$.

(3) This is Computation 4A.17 below. $`\square`$

Through `#65`, the statement for $`\mathrm{Sh}_2(9)`$ inherits each of the three proofs of Theorem F(1),
including the one by hand up to a list of 44 orientations (Remark 4A.13(4)); the only further input is the 33
colourings, each of which can be checked by hand. Computation 4A.14 checks item 2 in two more ways, which do
not use $`K`$. Item 3 has no such short proof: it rests on SAT searches.

**Computation 4A.14 [computer]** (item 2 of Theorem G, without $`K`$; by item 2 of its proof, this too uses no
$`C_5`$). Let $`F'`$ be a $`4`$-critical subgraph of a $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(9)`$. It has minimum degree at least $`3`$, since a vertex of degree
at most $`2`$ could be coloured after the others, and every representation of the larger graph restricts to
$`F'`$. Two searches show that no such $`F'`$ satisfies the conditions on 4 vertices.

*First search.* `rep5.py shift 9 3 4` uses the encoding of Computation 4A.4. It has one variable for each of
the 84 edges of $`\mathrm{Sh}_2(9)`$, saying whether the edge is in $`F'`$, and a representation of all 36
vertices. Its clauses say:
- every vertex that meets an edge of $`F'`$ meets at least 3;
- the representation satisfies (I0) and (I2) on the edges of $`F'`$;
- no placement of the six forbidden configurations with 4 vertices has all its edges in $`F'`$.

Each forbidden configuration has an edge at every vertex, so a placement whose edges all lie in $`F'`$ uses only
vertices of $`F'`$. The other vertices of $`\mathrm{Sh}_2(9)`$ need a pointer and a point each, for example two new
points above all others; the $`72`$ positions of the order encoding always suffice. $`4`$-chromaticity is imposed
lazily. Whenever the solver proposes an $`F'`$, the script computes a proper 3-colouring of $`F'`$ if there is
one, extends it greedily to all 36 vertices, and adds the clause "$`F'`$ contains an edge whose ends have the
same colour". Every $`4`$-chromatic $`F'`$ satisfies all these clauses. After 3 205 colourings the clauses are
unsatisfiable (about 4 minutes, `data/shift9_rep5_4vertex.log`). With (I0) and (I2) alone a $`4`$-chromatic
subgraph does have a representation (above), so the six configurations do the work.

*Second search.* `rules.py shift 9 RS` uses neither $`C_5`$ nor the forbidden configurations. As in
Corollary 4A.10, it has one variable for each of the 630 pairs of vertices of $`\mathrm{Sh}_2(9)`$, saying
whether the pair is an edge of the host graph, one for its orientation, and a representation of all 36
vertices. Its clauses say that the host edges satisfy (I0) and (I2) and that every four vertices satisfy
Rules R and S. The edge variables of $`F'`$, the degree clauses and the loop over 3-colourings are as in the
first search, with $`F'`$ contained in the host graph. Vertices of $`\mathrm{Sh}_2(9)`$ outside $`F'`$ can be
isolated in the host graph, where no clause constrains them. After 3 542 colourings the clauses are
unsatisfiable (about 17 minutes, `data/shift9_rules_RS.log`). The same search without Rules R and S,
`rules.py shift 9 none`, finds the 25-vertex graph above.

The independent verification reproduced both kinds of search with its own encoding (precedence variables
instead of integer positions, the closure checked directly instead of the forbidden list) and three SAT
solvers, for 4 and for 5 vertices: all runs are unsatisfiable.

**Proposition 4A.15 [proved; item 1 uses Proposition 4A.9, which is computer-checked; the last two
sentences of item 2 use Theorem G, Computation 4A.17 and the computations of Section 8].** Let $`D`$ be a finite
nest-representable digraph (Lemma C.5), with intervals $`J(v)=[l_v,r_v]`$ satisfying (a) and (b) of Lemma C.5,
whose right endpoints are pairwise distinct and such that no left endpoint equals a right endpoint (left
endpoints may coincide). Such intervals always exist, since (a) and (b) are strict inequalities and the
endpoints can be moved apart; for $`D_H`$ the intervals $`J(v)=[h_1(v),v]`$ of Lemma C.5(1) qualify, because no
point of $`H`$ is both a vertex and a pointer. Let $`\delta>0`$ be the least distance between two distinct
endpoints, and choose distinct numbers $`0<\varepsilon_a<\delta/2`$, one for each vertex $`a`$ of $`D`$. Give the
vertex $`(a,b)`$ of the line digraph $`L(D)`$ the pointer $`l_b`$ and the point $`r_b+\varepsilon_a`$. This is a
representation of $`L(D)`$, the orientation of its edges by nesting is that of the line digraph, and with
$`L(D)`$ as host graph it satisfies (I0), (I2) and Rules R, S and T. Consequently:
1. for every set of at most 4 vertices of $`L(D)`$, the configuration lies in $`C_4`$. So every subgraph $`F`$ of
   $`L(D)`$ satisfies the conditions of Theorem G(2), and the clauses on the representation and the host graph
   in both searches of Computation 4A.14 (written for any $`N`$), with host graph $`L(D)[V(F)]`$;
2. for every $`k`$, some $`k`$-critical subgraph of some $`\mathrm{Sh}_2(N)`$ satisfies these conditions, and Rule T.
   So they cannot extend Theorem G to every $`N`$. By Theorem G, and the third search of Computation 4A.17,
   which excludes $`N=10`$ with Rules R and S alone, the least such $`N`$ for $`k=4`$ is at least $`11`$. For the
   conditions of Theorem G(2) alone it is exactly $`10`$ (Section 8).

*Proof.* The points $`r_b+\varepsilon_a`$ are distinct: for $`b\ne b'`$ they differ by more than
$`\delta-\delta/2>0`$, and for $`b=b'`$, $`a\ne a'`$ they differ by $`\varepsilon_a-\varepsilon_{a'}\ne0`$. No pointer
$`l_b`$ equals a point, since $`l_b\ne r_c`$ gives $`|l_b-r_c|\ge\delta>\varepsilon_a`$. The edges of $`L(D)`$ are the pairs
$`(a,b)`$, $`(b,c)`$ with $`b\to c`$ in $`D`$, so $`l_b<l_c`$ and $`r_b-r_c\ge\delta`$. Hence
$`l_b<l_c<r_c+\varepsilon_b<r_b+\varepsilon_a`$: the interval of $`(b,c)`$ is strictly inside that of $`(a,b)`$.
This is (I0), with the arc $`(a,b)\to(b,c)`$ of the line digraph. (I2): the out-neighbours of $`(a,b)`$ are the
vertices $`(b,c)`$ with $`c`$ an out-neighbour of $`b`$. For two of them, $`J(c)`$ and $`J(c')`$ are disjoint by (b),
say $`r_c<l_{c'}`$, and then $`r_c+\varepsilon_b<l_{c'}`$ because $`l_{c'}-r_c\ge\delta`$. Rule R: suppose $`Z\to A`$, $`Z\to B`$ and $`Z'\to B`$ are
arcs of $`L(D)`$, and write $`Z=(z,y)`$. Then $`A=(y,c)`$ and $`B=(y,c')`$, and $`Z'`$, an in-neighbour of $`B`$, is an
arc $`(z',y)`$ into $`y`$. So $`Z'\to A`$ is an arc, whatever the positions. Rules S and T: two vertices with a
common out-neighbour $`(y,c)`$ are arcs into $`y`$, so both have the pointer $`l_y`$.

(1) By Proposition 4A.9, the configuration of every set of at most 4 vertices, with the edges of $`L(D)`$, lies in
$`C_4`$. For a subgraph, the configuration has fewer edges, so it is sub-realizable; and (I0), (I2) hold on its
edges. For the second search, the host graph is $`L(D)[V(F)]`$, the subgraph induced on the vertices of $`F`$:
(I0), (I2), R and S hold in it, because each of them involves at most four vertices and the arcs among them,
which are the same as in $`L(D)`$.

(2) As in the proof of Lemma C.5(3), take $`H\in\mathcal K^{2,0110}`$ with $`\chi(D_H)>2^{k-1}`$. Then $`D_H`$ is
nest-representable (Lemma C.5(1)), and $`L(D_H)`$ is a subgraph of $`\mathrm{Sh}_2(|U|)`$ (Remark C.3) of
chromatic number at least $`k`$. It contains a $`k`$-critical subgraph, which has minimum degree at least $`k-1`$
and satisfies the conditions by (1); Rule T holds by the main statement. $`\square`$

**Remark 4A.16** [computer; the last paragraph is heuristic]. `rules.py line 2 300 45` builds 300 random
structures $`H`$ and, for $`L(D_H)`$, the representation of Proposition 4A.15 with the intervals
$`J(v)=[h_1(v),v]`$ of $`D_H`$: the vertex $`(a,b)`$ gets the pointer $`h_1(b)`$ of $`H`$ and the point
$`b+\varepsilon_a`$ ($`L(D_H)`$ has 33 vertices on average). It finds no failure of (I0), (I2), R, S or T
(`data/rules_line.log`). It also checks every set of 4 or 5 vertices that induces no isolated vertex, which is
enough because no minimal forbidden configuration has an isolated vertex. All of them are sub-realizable in
$`C_5`$: 1004 of the 272 436 five-vertex sets are not exactly in $`C_5`$, but each is contained in a configuration
of $`C_5`$ with the same order type. A larger run, `rules.py line 7 1000 70` (1000 structures, $`L(D_H)`$ with 47
vertices on average, about 3 million sets of 5 vertices), gives the same picture (`data/rules_line_large.log`).
So, with the pointers of $`H`$, these line digraphs pass the whole 5-vertex test of Section 4A.

The choice of intervals matters. Review 7 made all endpoints distinct, which Proposition 4A.15 also allows
(`notes/independent_review_7.md`). Then (I0), (I2), R, S, T and the 4-vertex sets still pass, as the
proposition says, but 176 of the 272 436 five-vertex sets are not sub-realizable (1613 in the larger run). Of
the 355 cycles with two sources that the script finds (length at most 8), 351 are 4-cycles whose two sources
are arcs into the same vertex, so they have the same pointer by construction. The other 4 (470 in the larger
run, all of length 8) satisfy Lemma 4A.12 with the pointers of $`H`$ and violate it when all endpoints are
distinct.

These tests agree with Conjecture L: if $`L(D_H)`$ lies in the class, it has a 5-admissible representation.
They are weak evidence, though: every sampled $`L(D_H)`$ is at most 3-chromatic, so they say nothing directly
about 4-chromatic subgraphs of shift graphs.

**Computation 4A.17 [computer]** (item 3 of Theorem G). Let $`F'`$ be a $`4`$-critical subgraph of a
$`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$. As in Computation 4A.14, it has minimum degree at least $`3`$, and a
$`5`$-admissible representation of the larger graph restricts to one of $`F'`$. The vertex $`(a,b)`$ of
$`\mathrm{Sh}_2(10)`$ has degree $`a+9-b`$, so the six vertices with $`b-a\ge7`$ have degree at most 2. Deleting
them leaves a graph with 39 vertices, 112 edges and minimum degree 3, the 3-core of $`\mathrm{Sh}_2(10)`$, and
$`F'`$ lies in it. Two searches, with different code, show that no
such $`F'`$ has a $`5`$-admissible representation. Both rest on Lemma 4A.1 and Computation 4A.2, through
Corollary 4A.3. A third search shows, without $`C_5`$, that no such $`F'`$ satisfies (I0), (I2) and Rules R and S
with a host graph; it rests on Lemmas C.1, C.4, 4A.6 and 4A.7, as in Corollary 4A.10.

*First search.* `rep5.py lazyshift 10` uses the encoding of the first search of Computation 4A.14, for the
120 edges and 45 vertices of $`\mathrm{Sh}_2(10)`$, with the six forbidden configurations with 4 vertices encoded
eagerly. The 42 with 5 vertices are added lazily. Whenever the solver proposes a graph and a representation, the script finds
every placement of a 5-vertex forbidden configuration into the graph with the same order type, and adds the
clause that the eager encoding has for that placement. Such a clause is valid: no $`5`$-admissible
representation of $`F'`$ has a placement of a forbidden configuration with all its edges in $`F'`$ and the same
order type, since the forbidden configurations are not sub-realizable and a configuration stays so when edges
are added. (The completeness of the forbidden list, Computation 4A.4, matters only for a solution, not for an
UNSAT answer.) `rep5.py encodingcheck`, suggested by review 8, tests this directly: with its order type
fixed, each of the 28 775 configurations of $`C_5`$ is accepted by the eager encoding, and each of the 48
forbidden configurations is rejected (`data/rep5_encodingcheck.log`). The clauses for the order, for (I0),
for (I2) and for the forbidden configurations each involve at most 5 vertices, and all their edge literals
are negative, so a clause that accepts a configuration also accepts it with edges removed. Hence none of them
rejects a sub-realizable situation; the degree clauses hold because $`F'`$ has minimum degree 3. As
in Computation 4A.14, the vertices outside $`F'`$ can get two new points above all others, and the 90 positions
of the order encoding suffice. The colouring clauses are stronger than in Computation 4A.14. For each 3-colourable candidate, the script
takes its SAT colouring and some random proper colourings. It extends each to all 45 vertices, and lowers by
local search the number of monochromatic edges of $`\mathrm{Sh}_2(10)`$, keeping the colouring proper on the
candidate. It then adds the clause "$`F'`$ contains one of these monochromatic edges", for the colouring and for
its image under the automorphism $`(a,b)\mapsto(9-b,9-a)`$ of $`\mathrm{Sh}_2(10)`$. Every 3-colouring of the 45
vertices gives a valid clause, since $`F'`$ is not 3-colourable. After 419 iterations the clauses are
unsatisfiable (about 32 minutes, `data/sh10_lazyshift.log`; review 8 re-ran it and got the same log, line by
line). Besides `encodingcheck`, which tests the validity of the clauses, there are three checks of other
kinds. The same script proves the statement for $`\mathrm{Sh}_2(9)`$ in about 10 seconds, a consistency check.
With the 5-vertex configurations left out (`rep5.py lazyshift 10 6 1 4`), it finds a $`4`$-chromatic subgraph
of $`\mathrm{Sh}_2(10)`$ that passes the 4-vertex conditions (Section 8): the base encoding, the 4-vertex
conditions and the colouring clauses do not by themselves force the answer. And on the stored 34-vertex
graph of Section 8, the sets of 5 vertices that carry a placement are exactly the 89 that are not
sub-realizable in $`C_5`$ (`rep5.py placecheck`, `data/sh10_4vertex_checks.log`): the placement search is
complete there, which matters for a solution rather than for an UNSAT answer.

*Second search.* The code of the independent verification (`code/independent/`) has its own encoding:
precedence variables instead of integer positions, the graph restricted to the 3-core, and the conditions on
4 and 5 vertices checked against $`C_5`$ directly instead of through the forbidden list. It found the result
first: UNSAT after 1396 iterations, in 28 minutes (`data/shift10_independent_k5.log`). Its final formula has
3856 variables and 368 956 clauses (`data/shift10_independent_k5.cnf.gz`). `code/audit_cnf.py`, written by
review 8, checks every one of these clauses from the formula alone: each must hold for every $`4`$-chromatic
subgraph of the 3-core with minimum degree 3 and every $`5`$-admissible representation of it. The 302 120 order
axioms are checked on all weak orders of their at most 3 endpoints; for each of the 1395 colouring cuts, the
3-core minus the cut is 3-colourable; each of the 1150 degree clauses follows from minimum degree 3; and each
of the 64 291 pattern clauses fixes a unique order type on at most 5 vertices, has no isolated vertex, and is
not sub-realizable in $`C_5`$. There is no failure, and 4 invalid clauses appended as a test are all flagged
(`data/shift10_independent_cnf_audit.log`). The formula is unsatisfiable for five further solvers (Glucose 4,
MiniSat 2.2, MapleChrono, Lingeling and CaDiCaL 1.5.3), and for CaDiCaL 1.9.5, the search's own solver, run
again from scratch (`code/resolve_cnf.py`, `data/shift10_independent_resolve.log`). So the second search
rests only on $`C_5`$, the audit and the solvers. The search also records every clause that its loop adds, with
its justification (`data/shift10_independent_k5.learnt.jsonl.gz`; the 307 392 initial clauses are only in the
formula). `rep5.py learntcheck` checks these records with our code, and finds that the 48 patterns with 4 or 5
vertices that the verification derived from $`C_5`$ are exactly the forbidden list of Computation 4A.4
(`data/shift10_independent_learntcheck.log`). As a control,
with the 5-vertex conditions left out (`--maxk 4`), the same code finds a $`4`$-chromatic subgraph of
$`\mathrm{Sh}_2(10)`$ with 35 vertices and 75 edges that passes the 4-vertex conditions. Its own checker confirms
this. `forced_edges.py verify` confirms that the graph is a $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$, and
`rep5.py checkrep` that its representation passes the 4-vertex conditions but not the 5-vertex ones: 136 sets
of 5 vertices are not sub-realizable (`data/sh10_independent_k4.log`).

*Third search, without $`C_5`$.* `rules.py shift 10 RS 6 1` is the second search of Computation 4A.14 for $`\mathrm{Sh}_2(10)`$:
host edges free, (I0) and (I2) on the host edges and Rules R and S on every four vertices, with the stronger
colouring clauses of the first search above. It uses neither $`C_5`$ nor the forbidden list. After 378
iterations the clauses are unsatisfiable (about 51 minutes, `data/shift10_rules_RS.log`). So Rules R and S,
imposed on a host graph, already exclude every $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(10)`$ from
$`\mathcal G^{2,0110}`$, although the conditions on sets of 4 vertices of the subgraph alone do not (Section 8).
This search says nothing about $`5`$-admissible representations, and it does not use Rule T. Proposition 4A.15
shows that Rules R and S no longer suffice for some larger $`N`$.

For the first search, the parts not checked independently are the global part of the encoding (the order
encoding and the degree clauses) and the solver; the second search, audited clause by clause, reaches the
same conclusion with a different encoding. As for the other UNSAT results here, no DRAT certificate was
produced or checked.

## 5. Proposition D: a ZFC positive case

**Fact 5.1 [proved; Hajnal's product theorem, cf. Er85 p. 201].** If $`\chi(G),\chi(H)\ge\aleph_0`$ then
$`\chi(G\times H)\ge\aleph_0`$ (tensor product: $`(g,h)\sim(g',h')`$ iff $`g\sim g'`$ and $`h\sim h'`$).

*Proof.* Suppose $`c:G\times H\to k`$ is proper. Take a finite $`H_0\subseteq H`$ with $`\chi(H_0)>k`$. The map
$`g\mapsto c(g,\cdot)|_{V(H_0)}`$ sends $`G`$ into the finite set $`k^{V(H_0)}`$; if $`g\sim g'`$ had the same image
$`\varphi`$, then for every edge $`hh'`$ of $`H_0`$ we would have $`\varphi(h)=c(g,h)\ne c(g',h')=\varphi(h')`$, i.e.
$`\varphi`$ would properly $`k`$-colour $`H_0`$. So this map is a proper colouring of $`G`$ with finitely many
colours, a contradiction. $`\square`$

**Proposition D [proved].** Let $`\Gamma_1,\Gamma_2`$ have chromatic number $`\aleph_1`$ and
$`G_i=\Gamma_i\times K_{\aleph_1}`$. Then $`\chi(G_i)=\aleph_1`$, and $`G_1,G_2`$ have a common subgraph of
chromatic number $`k`$ for every $`k\le\aleph_0`$ (finite ones for finite $`k`$).

*Proof.* $`\chi(G_i)\le\chi(\Gamma_i)`$ via the projection. If $`c:G_i\to\omega`$ were proper, for each vertex $`v`$
of $`\Gamma_i`$ let $`d(v)`$ be the least colour taken at least twice by $`\alpha\mapsto c(v,\alpha)`$ (it exists, as
$`\omega_1`$ is uncountable). If $`v\sim w`$ and $`d(v)=d(w)=m`$, pick $`\alpha\ne\alpha'`$ with $`c(v,\alpha)=c(v,\alpha')=m`$
and $`\beta`$ with $`c(w,\beta)=m`$; one of $`\alpha,\alpha'`$ differs from $`\beta`$ and gives a monochromatic edge.
So $`d`$ properly colours $`\Gamma_i`$ with countably many colours, impossible; hence $`\chi(G_i)=\aleph_1`$.
By Fact 5.1, $`\chi(G_1\times G_2)\ge\aleph_0`$, so for each $`k`$ there is a finite $`S_k\subseteq G_1\times G_2`$
with $`\chi(S_k)=k`$ (Fact 1.2, then delete vertices one by one). Let $`S=\bigsqcup_k S_k`$ (countable). The
projections give homomorphisms $`f_i:S\to G_i`$, hence $`g_i=\pi_{\Gamma_i}\circ f_i:S\to\Gamma_i`$. Choosing an
injection $`\iota:V(S)\to\omega_1`$, the map $`v\mapsto(g_i(v),\iota(v))`$ is an injective homomorphism
$`S\to\Gamma_i\times K_{\aleph_1}`$. So $`S`$ (chromatic number $`\aleph_0`$) and each $`S_k`$ are common subgraphs.
$`\square`$

The same proof works whenever both graphs are closed under countable homomorphic preimages (e.g. the
blow-ups $`\Gamma[\overline{K}_{\aleph_1}]`$). Also, by Fact 5.1, any two graphs of chromatic number $`\aleph_1`$
admit a common *homomorphic preimage* of chromatic number $`k`$ for every $`k\le\aleph_0`$ (a subgraph of
$`G_1\times G_2`$, with the two projections); this is the relaxation of #62 in which "common subgraph" is
replaced by "graph with homomorphisms into both". [proved]

**Remark 5.2 [cited].** The conclusion of Proposition D stops at $`\aleph_0`$, and it cannot be pushed to
$`\aleph_1`$ in general. Hajnal constructed $`\aleph_1`$ graphs of size $`2^{\aleph_0}`$ and chromatic number $`\aleph_1`$, no two
of which contain a common subgraph of chromatic number $`\aleph_1`$ [Er85 p. 203]. More directly, if
$`\chi(G_0\times G_1)\le\aleph_0`$ then $`G_0`$ and $`G_1`$ have no common $`\aleph_1`$-chromatic subgraph, because a common
subgraph maps homomorphically into $`G_0\times G_1`$ [So15, Problem 4.1].

## 6. Proposition E: the sequential classes, and triangles

**Proposition E [proved; argument supplied by the independent review; clique numbers $`2,\dots,8`$
computer-checked there].** Let $`e=0^n1^n`$ (in particular $`e=01`$ or $`e=0011`$). Then $`\mathcal G^{n,e}`$ contains
every finite graph.

*Proof.* For this pattern the blocks of $`H*_xH`$ are $`V_0`$, then $`V_1,\dots,V_n`$ (copy $`0`$), then
$`V_{n+1},\dots,V_{2n}`$ (copy $`1`$): every point of copy $`0`$ outside $`V_0`$ precedes every point of copy $`1`$
outside $`V_0`$, and in particular $`x^0<h_1(x^1)=\min V_{n+1}`$. Let $`H_1=K*_xK`$ for the base structure $`K`$ with
vertex $`x`$, let $`y_1=x^1`$, and in general let $`H_{m+1}=H_m*_{y_m}H_m`$ and $`y_{m+1}=y_m^1`$. We show by
induction that $`H_m`$ contains a clique $`c_1,\dots,c_m,y_m`$ with $`c_i<h_1(y_m)`$ for all $`i\le m`$. For $`m=1`$
take $`c_1=x^0`$. Given the clique in $`H_m`$, amalgamate at $`y=y_m`$: the points $`c_i`$ lie in
$`V_0=[\min,h_1(y))`$, so they are shared and both copies $`y^0,y^1`$ are adjacent to all of them; with the new
edge $`y^0y^1`$ we get the clique $`c_1,\dots,c_m,c_{m+1}:=y^0,y_{m+1}=y^1`$, and $`c_i<h_1(y^1)`$ holds for
$`i\le m`$ (as $`V_0`$ precedes everything) and for $`i=m+1`$ (as $`y^0<h_1(y^1)`$). Every finite graph is a
subgraph of a clique. $`\square`$

**Remark E.1 [proved].** If $`e`$ is not sequential, every graph in $`\mathcal G^{n,e}`$ is triangle-free.

*Proof.* We show by induction that every edge $`\{u,v\}`$ of every $`H\in\mathcal K^{n,e}`$ satisfies
$`u>h_1(v)`$ and $`v>h_1(u)`$. For the new edge of $`H*_xH`$: $`h_1(x^0)=\min V_{a_1}=\min V_1`$ precedes
$`x^1=\min V_{b_n}`$; and $`h_1(x^1)=\min V_{b_1}`$ precedes $`x^0=\min V_{a_n}`$ because $`b_1<a_n`$, which is
exactly the statement that $`e`$ (with $`e(1)=0`$) is not $`0^n1^n`$. Other edges are copies under order
isomorphisms. Hence a vertex $`y`$ has no neighbour in $`V_0=[\min,h_1(y))`$, the only shared part of $`H*_yH`$, so
$`y^0,y^1`$ have no common neighbour and the new edge lies in no triangle; edgeless amalgamations add no
edges. $`\square`$

So, for $`n\le2`$, up to complement: $`\mathcal G^{1,01}`$ and $`\mathcal G^{2,0011}`$ contain all finite graphs,
$`\mathcal G^{2,0101}\supseteq\mathrm{Age}(\mathrm{Sh}_2(\omega))`$, and $`\mathcal G^{2,0110}`$ consists of special
graphs. A pair involving a sequential class trivially shares $`k`$-chromatic members (every class has
them), and so does a class with itself. Hence among the classes with $`n\le2`$ the only pair for which
$`Q^*_k`$ is not immediate is $`(0101,0110)`$, and by Theorem B it follows from $`Q^*_{k,\mathrm{Sh}}(2,0110)`$.

## 7. Computations [computer; heuristic where stated]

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

## 8. What is open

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

## References

- [dBE51] N. G. de Bruijn, P. Erdős, *A colour problem for infinite graphs and a problem in the theory of
  relations*, Indag. Math. 13 (1951) 371–373.
- [Er85] P. Erdős, *Problems and results on chromatic numbers in finite and infinite graphs*, in: Graph
  Theory with Applications to Algorithms and Computer Science, Wiley 1985, pp. 201–213 (Hajnal's product
  theorem p. 201; #62, Hajnal's $`\aleph_1`$ graphs without a common $`\aleph_1`$-chromatic subgraph, and Galvin's
  observation, p. 203).
- [Er87] P. Erdős, *Some problems on finite and infinite graphs*, Contemp. Math. 65 (1987) 223–228, p. 224,
  Problem 4.
- [HE72] C. C. Harner, R. C. Entringer, *Arc colorings of digraphs*, J. Combin. Theory Ser. B 13 (1972)
  219–225.
- [HK84] A. Hajnal, P. Komjáth, *What must and what need not be contained in a graph of uncountable
  chromatic number?*, Combinatorica 4 (1984) 47–52 (special graphs, Theorems 2 and 4, pp. 49–51).
- [KS96] P. Komjáth, S. Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225
  (arXiv math/9402213): definition p. 218, Theorem 1 p. 218, Lemma 7 p. 223, Theorem 2 p. 223, Lemma 8
  pp. 223–224, Theorem 3 p. 224.
- [K11] P. Komjáth, *The chromatic number of infinite graphs — a survey*, Discrete Math. 311 (2011),
  pp. 1448–1450 (Erdős–Hajnal, $`K_{n,\aleph_1}`$, p. 1448; finite bipartite graphs and #62 open, p. 1449).
- [K13] P. Komjáth, *Erdős's work on infinite graphs* (2013), p. 8 (#62 stated as an open conjecture; Komjáth
  adds that it "states a hard claim without telling what 4-chromatic subgraphs must be contained in
  uncountably chromatic graphs, a question we do not even have a reasonable guess about"), pp. 5–6 (Erdős and
  Hajnal's graph of successive edges, Galvin's equivalence for its chromatic number, and the shift graphs;
  used for Theorem A′) and p. 10 (Galvin's observation).
- [LH20] C. Lambie-Hanson, *On the growth rate of chromatic numbers of finite subgraphs*, Adv. Math. 369
  (2020); arXiv:1902.08177, Theorem A (p. 2 of the arXiv version).
- [PR81] S. Poljak, V. Rödl, *On the arc-chromatic number of a digraph*, J. Combin. Theory Ser. B 31 (1981)
  190–198.
- [So15] D. T. Soukup, *Open problems around uncountable graphs*, handout, University of East Anglia
  workshop, November 2015, Problem 4.1.
