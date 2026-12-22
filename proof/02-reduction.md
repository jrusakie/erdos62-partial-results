# 2. Theorem A: a finite shadow of #62

[Contents](../proof.md) · [Previous](01-notation.md) · [Next](03-shift.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](01-notation.md) · [Next](03-shift.md) · [References](references.md)
