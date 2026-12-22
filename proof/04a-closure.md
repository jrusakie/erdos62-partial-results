# 4A. Theorems F and G: special subgraphs of $`\mathrm{Sh}_2(6)`$ and $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(9)`$ and $`\mathrm{Sh}_2(10)`$

[Contents](../proof.md) · [Previous](04-nested.md) · [Next](04a-rules.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](04-nested.md) · [Next](04a-rules.md) · [References](references.md)
