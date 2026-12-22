# 1. Notation and cited facts

[Contents](../proof.md) · [Next](02-reduction.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Next](02-reduction.md) · [References](references.md)
