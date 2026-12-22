# 4. Theorem C: nested classes are special

[Contents](../proof.md) · [Previous](03-shift.md) · [Next](04a-closure.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](03-shift.md) · [Next](04a-closure.md) · [References](references.md)
