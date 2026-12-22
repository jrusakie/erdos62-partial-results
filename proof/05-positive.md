# 5. Proposition D: a ZFC positive case

[Contents](../proof.md) · [Previous](04a-shift-obstructions.md) · [Next](07-computations.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](04a-shift-obstructions.md) · [Next](07-computations.md) · [References](references.md)
