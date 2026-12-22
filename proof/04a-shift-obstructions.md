# Obstructions in small shift graphs

[Contents](../proof.md) · [Previous](04a-cycles.md) · [Next](05-positive.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](04a-cycles.md) · [Next](05-positive.md) · [References](references.md)
