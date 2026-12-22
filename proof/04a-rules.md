# The three rules on arcs and pointers

[Contents](../proof.md) · [Previous](04a-closure.md) · [Next](04a-cycles.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](04a-closure.md) · [Next](04a-cycles.md) · [References](references.md)
