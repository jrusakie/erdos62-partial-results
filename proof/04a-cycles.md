# Cycles with two sources

[Contents](../proof.md) · [Previous](04a-rules.md) · [Next](04a-shift-obstructions.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](04a-rules.md) · [Next](04a-shift-obstructions.md) · [References](references.md)
