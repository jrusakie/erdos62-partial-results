# Erdős Problem #62: a finite combinatorial shadow of the problem, and structural results

Status of this document: **partial results only. Problem #62 is not settled here.**
Revised after three independent reviews (`notes/`). Review 1 found one serious error (the last sentence of
Fact 1.1, used in Theorem A(1), is not a theorem of ZFC). Review 2 found that a conjecture of the previous
version (C2) is false. Both are corrected below. Review 3 checked Lemma C.5, which was added afterwards.
Every statement is marked:

- **[proved]**: proved in this document;
- **[cited]**: taken from the literature, with the exact place;
- **[computer]**: checked by a script in `code/`, with its output in `data/` or reproducible by command;
- **[heuristic]**: evidence only, not used in any proof.

## 0. The problem and what is proved

**Problem (Erdős; erdosproblems.com/62).** Let $G_1, G_2$ be graphs of chromatic number $\aleph_1$.
Must there be a graph $G$ of chromatic number $4$ (or even $\aleph_0$) that is a subgraph of both?
Here "subgraph" means an isomorphic copy, not necessarily induced (Formal Conjectures: `G ⊑ G₁`).

By the de Bruijn–Erdős theorem a common $4$-chromatic subgraph exists iff a common *finite*
$4$-chromatic subgraph exists (a $4$-chromatic graph has a finite non-$3$-colourable subgraph, whose
chromatic number is then exactly $4$). Similarly, two graphs have a common $\aleph_0$-chromatic subgraph iff
they have common finite subgraphs of every finite chromatic number (Remark 1.3).

Results of this document:

1. **Theorem A (a finite shadow of #62).** Komjáth and Shelah (1996) attached to every pair $(n,e)$ an
   explicit class $\mathcal K^{n,e}$ of finite structures; $\mathcal G^{n,e}$ denotes the class of finite
   subgraphs of their graphs.
   - If some $\mathcal G^{n,e}$ has no $4$-chromatic member in common with the finite subgraphs of the shift
     graph $\mathrm{Sh}_2(\omega)$, then the negative answer to #62 holds in a ccc forcing extension of any
     model of ZFC $+\ 2^{\aleph_0}<2^{\aleph_1}$ (for example of $L$).
   - If two classes $\mathcal G^{n,e},\mathcal G^{n',e'}$ have no $4$-chromatic member in common, the
     negative answer holds in a ccc forcing extension of any model of ZFC.
   - Consequently, if ZFC proves #62 then ZFC proves the arithmetical statement $Q^*$ below and all its
     shift-graph variants.
   - Conversely, $Q^*$ implies, in ZFC, the *analogue* of #62 for graphs with $|G|=\chi(G)=\lambda^+$ where
     $\lambda^{\aleph_0}=\lambda$. Such $\lambda^+$ are at least $\aleph_2$, so this is an analogue of #62, not a
     case of it.
   - The same holds for the $\aleph_0$ version, with "$k$-chromatic for every $k$".
2. **Theorem B.** The class $\mathcal G^{2,0101}$ contains every finite subgraph of
   $\mathrm{Sh}_2(\omega)$ (indeed $\mathrm{Sh}_2(\{0,\dots,k\})$ is an induced subgraph of an explicit
   member). So this class cannot witness the negative answer through the first item of Theorem A. Together
   with Proposition E: a positive answer to the single question "$Q^*_{4,\mathrm{Sh}}(2,0110)$" gives $Q^*_4$
   for all pairs of classes with $n,n'\le 2$, and a negative answer gives the consistency of the negative
   answer to #62. The only pair with $n,n'\le2$ that is not trivial is $(0101,0110)$. The inclusion of
   Theorem B is strict (Section 7), so a negative answer to $Q^*_{4,\mathrm{Sh}}(2,0110)$ would not decide
   $Q^*_4(0101,0110)$.
3. **Theorem C.** For every "nested" pattern $e$ (first symbol equal to last symbol, e.g. $0110$), every
   graph in $\mathcal G^{n,e}$ is *special* in the sense of Hajnal–Komjáth: it has an acyclic orientation
   with at most one directed path between any two vertices. Consequently such a class omits all
   sufficiently large finite shift graphs $\mathrm{Sh}_r(N)$; for $r=2$ exactly: $\mathrm{Sh}_2(N)$ is special
   iff $N\le 8$ (the case $N\le8$ by computer), so the smallest $4$-chromatic $\mathrm{Sh}_2(N)$, namely
   $\mathrm{Sh}_2(9)$, lies in no nested class. So no argument of the form "every Komjáth–Shelah class
   contains all finite subgraphs of some shift graph $\mathrm{Sh}_r(\omega)$" can prove $Q^*$.
4. **Proposition D (ZFC, positive).** If $G_i = \Gamma_i \times K_{\aleph_1}$ with
   $\chi(\Gamma_i)=\aleph_1$ (more generally, if both graphs are closed under countable homomorphic
   preimages), then $G_1,G_2$ have common subgraphs of every chromatic number $k\le\aleph_0$.
5. **Proposition E** (supplied by review 1). For the "sequential" patterns $0^n1^n$ the class
   $\mathcal G^{n,e}$ contains every finite graph; for all other patterns every graph in $\mathcal G^{n,e}$
   is triangle-free.
6. **[computer]** A $7$-vertex special graph $A$ lies in $\mathcal G^{2,0110}$ but not in
   $\mathrm{Age}(\mathrm{Sh}_2(\omega))$. A $10$-vertex graph $B$, found by review 2, lies in both
   $\mathcal G^{2,0101}$ and $\mathcal G^{2,0110}$ but not in $\mathrm{Age}(\mathrm{Sh}_2(\omega))$; so the inclusion of
   Theorem B is strict. All $18$ connected non-bipartite special graphs with at most $7$ vertices occur in
   $\mathcal G^{2,0110}$ (finite bipartite graphs occur in every class, Section 2). [heuristic] Of the $84$ on
   $8$ vertices, $80$ occur, and four never occurred in about $290\,000$ random structures; one of the four is a
   subgraph of $\mathrm{Sh}_2(6)$. So $\mathcal G^{2,0110}$ seems to be a proper subclass of the special graphs.
7. **Lemma C.5.** For $e=0110$, the interval properties behind Theorem C and Lemma C.4 (intervals strictly
   nested along arcs, disjoint intervals for out-neighbours) hold for every member of $\mathcal G^{2,0110}$,
   suitably oriented, and define a class of digraphs that is closed under line digraphs. So by themselves
   they cannot refute $Q^*_{k,\mathrm{Sh}}(2,0110)$ for any $k$.

What remains open (Section 8): the finite statement $Q^*$. Its first open case is $Q^*_4(0101,0110)$: do the
classes $\mathcal K^{2,0101}$ and $\mathcal K^{2,0110}$ share a $4$-chromatic finite subgraph? A sufficient
condition is that $\mathcal K^{2,0110}$ contains a $4$-chromatic finite subgraph of $\mathrm{Sh}_2(\omega)$; if that
condition fails, the negative answer to #62 is consistent. The condition would follow from Conjecture L
(Section 4): $\mathcal G^{2,0110}$ is closed under line digraphs. The stronger conjecture that
$\mathcal G^{2,0110}$ consists of *all* finite special graphs is probably false (Section 7).

## 1. Notation and cited facts

Graphs are simple. $\chi(G)$ is the chromatic number. For graphs $F, G$, "$F \subseteq G$" means there is
an injective map $V(F)\to V(G)$ sending edges to edges (not necessarily induced). $\mathrm{Age}(G)$ is the
class of finite graphs $F$ with $F\subseteq G$.

**Shift graphs.** For an ordinal (or linear order) $\kappa$ and $r\ge 2$, $\mathrm{Sh}_r(\kappa)$ has vertex
set the increasing $r$-tuples $(a_1<\dots<a_r)$ from $\kappa$, and $(a_1,\dots,a_r)$ is joined to
$(a_2,\dots,a_r,a_{r+1})$ whenever $a_1<\dots<a_{r+1}$. Every finite subgraph of $\mathrm{Sh}_r(\kappa)$ for an
infinite $\kappa$ lies in $\mathrm{Sh}_r(\omega)$, so $\mathrm{Age}(\mathrm{Sh}_r(\kappa))=\mathrm{Age}(\mathrm{Sh}_r(\omega))$.
$\mathrm{Sh}_2(N)$ is the line digraph of the transitive tournament on $N$ vertices (classical; see
Harner–Entringer 1972).

**Fact 1.1 [proved; classical, Erdős–Hajnal].** Let $\mu$ be an infinite cardinal and $\kappa$ a linear order.
Then $\chi(\mathrm{Sh}_2(\kappa)) \le \mu$ iff $|\kappa| \le 2^\mu$. The same argument shows that for finite
$N$ and $m$, $\chi(\mathrm{Sh}_2(N))\le m$ implies $N\le 2^m$; conversely $\chi(\mathrm{Sh}_2(N))\le\lceil\log_2N\rceil$,
so $\chi(\mathrm{Sh}_2(N))=\lceil\log_2N\rceil$ for $N\ge2$. Consequently $\chi(\mathrm{Sh}_2(\kappa))=\aleph_1$
iff $2^{\aleph_0}<|\kappa|\le 2^{\aleph_1}$. In particular, **if $2^{\aleph_0}<2^{\aleph_1}$** then
$\chi(\mathrm{Sh}_2((2^{\aleph_0})^+)) = \aleph_1$; if $2^{\aleph_0}=2^{\aleph_1}$, no $\mathrm{Sh}_2(\kappa)$ has chromatic
number $\aleph_1$.

*Proof.* If $|\kappa|\le 2^\mu$ choose distinct $f_\alpha\in 2^\mu$ ($\alpha\in\kappa$) and colour $(\alpha,\beta)$ by
$(\xi, f_\alpha(\xi))$ where $\xi$ is least with $f_\alpha(\xi)\ne f_\beta(\xi)$; if $(\alpha,\beta)$ and $(\beta,\gamma)$ got
the same colour $(\xi,i)$ then $f_\beta(\xi)\ne i = f_\beta(\xi)$. Conversely, if $c$ is a proper colouring with
$\mu$ (or $m$) colours, put $S(\alpha)=\{c(\alpha,\beta):\beta>\alpha\}$; for $\alpha<\beta$ the colour $c(\alpha,\beta)$ lies
in $S(\alpha)$ but not in $S(\beta)$ (it would equal some $c(\beta,\gamma)$), so $\alpha\mapsto S(\alpha)$ is injective and
$|\kappa|\le 2^\mu$ (resp. $N\le 2^m$). For the finite upper bound, write $0,\dots,N-1$ in binary with
$\lceil\log_2N\rceil$ digits and colour $(a,b)$ by the position of the most significant digit in which $a$ and
$b$ differ; since $a<b$, $b$ has a $1$ there. If $(a,b)$ and $(b,c)$ had the same colour $i$, then $b$ would
have a $1$ in position $i$ (from $a<b$) and a $0$ there (from $b<c$). The rest follows by applying the first
statement with $\mu=\aleph_0$ and $\mu=\aleph_1$. $\square$

(Without the hypothesis $2^{\aleph_0}<2^{\aleph_1}$ even induced subgraphs of shift graphs cannot help:
Galvin observed that it is consistent that a graph of chromatic number $\aleph_2$ has no induced subgraph of
chromatic number $\aleph_1$ [cited: Er85 p. 203; K13 p. 10, under $2^{\aleph_0}=2^{\aleph_1}<2^{\aleph_2}$].)

**Fact 1.2 [cited: de Bruijn–Erdős, Indag. Math. 13 (1951) 371–373; statement as in K11 p. 1449].** If
every finite subgraph of $G$ is $k$-colourable then $G$ is $k$-colourable (ZFC).

**Remark 1.3 [proved].** Let $G_1,G_2$ be graphs that have, for every $k<\omega$, a common finite subgraph of
chromatic number $k$. Then they have a common subgraph of chromatic number $\aleph_0$.

*Proof.* Choose finite common subgraphs $F_1,F_2,\dots$ with $\chi(F_j)=j$ and embeddings into $G_1$ and
$G_2$ whose images are disjoint from those of $F_1,\dots,F_{j-1}$: if $A\subseteq V(G_1)$, $B\subseteq V(G_2)$
are the finite sets used so far, take a common finite subgraph $F$ with $\chi(F)=j+|A|+|B|$, delete the at
most $|A|+|B|$ vertices sent into $A$ or $B$ (each deletion lowers the chromatic number by at most one), and
then delete further vertices one at a time until the chromatic number is exactly $j$. The disjoint union
$\bigsqcup_j F_j$ has chromatic number $\aleph_0$ and is a subgraph of both graphs. $\square$

### 1.4 The Komjáth–Shelah classes [cited: Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225, p. 218; arXiv math/9402213]

Fix $1\le n<\omega$ and $e:\{1,\dots,2n\}\to\{0,1\}$ with $|e^{-1}(0)|=n$ (we write $e$ as a word,
e.g. $0110$). Structures are $H=(V,<,U,X,h_1,\dots,h_n)$ with $(V,<)$ a finite linear order,
$U\subseteq V$, $X$ a graph on $U$, $h_i:U\to V$ with $h_1(x)<\dots<h_n(x)=x$.

- $\mathcal K^{n,e}_0$: the structures isomorphic to $V=\{1,\dots,n\}$, $U=\{n\}$, $X=\emptyset$, $h_i(n)=i$.
- *Edgeless amalgamation* $H+_xH$ ($x\in V$): $V'=W\cup V_0\cup V_1$ with $W<V_0<V_1$, both $W\cup V_i$
  isomorphic to $H$ with $\min V_i$ corresponding to $x$; no new edges. (So the points $<x$ are shared and
  $[x,\max V]$ is duplicated. KS96 omit $X$ from the tuple here; that both copies carry $X$ and no edge is
  added is how the operation is used in KS96, Lemma 7, p. 223.)
- *One-edge amalgamation* $H*_xH$ ($x\in U$): with $e^{-1}(0)=\{a_1<\dots<a_n\}$,
  $e^{-1}(1)=\{b_1<\dots<b_n\}$, $V'=V_0\cup V_1\cup\dots\cup V_{2n}$ (in this order), the restrictions of
  $H'$ to $V_0\cup\bigcup\{V_i:e(i)=\varepsilon\}$ are isomorphic to $H$ ($\varepsilon=0,1$); if $x^0,x^1$
  are the two copies of $x$ then $h_i(x^0)=\min V_{a_i}$, $h_i(x^1)=\min V_{b_i}$, and the only new edge
  is $\{x^0,x^1\}$. (So $V_0$ corresponds to $[\min V,h_1(x))$, the block $V_{a_i}$ of copy $0$ and the
  block $V_{b_i}$ of copy $1$ correspond to $[h_i(x),h_{i+1}(x))$, with $h_{n+1}(x):=\max V+1$.)
- $\mathcal K^{n,e}_{t+1}$ = all $H+_xH$ and $H*_yH$ with $H\in\mathcal K^{n,e}_t$;
  $\mathcal K^{n,e}=\bigcup_t\mathcal K^{n,e}_t$.

We write $\mathcal G^{n,e}$ for the class of finite graphs that are subgraphs (not necessarily induced) of
the graph $X$ of some member of $\mathcal K^{n,e}$. Swapping the two copies shows
$\mathcal G^{n,e}=\mathcal G^{n,\bar e}$ ($\bar e$ = complement), so we may assume $e(1)=0$. We call $e$
**nested** if $e(1)=e(2n)$ and **crossing** otherwise; among the crossing patterns, $0^n1^n$ is called
**sequential**. (For $n=1$ the only pattern is $01$, sequential. For $n=2$, up to complement: $0110$ is
nested, $0101$ is crossing, $0011$ is sequential.)

**Theorem 1.5 [cited, KS96 Theorem 1, p. 218].** If $|G|=\chi(G)=\lambda^+$ and $\lambda^{\aleph_0}=\lambda$,
then for some $n,e$, $G$ contains every graph of $\mathcal K^{n,e}$ as a subgraph.

**Theorem 1.6 [cited, KS96 Theorem 2, p. 223].** If $n,e$ are as above, $\lambda$ is an infinite cardinal and
$\lambda^{<\lambda}=\lambda$, then there is a $\lambda^+$-c.c., $<\lambda$-closed poset $Q=Q_{n,e,\lambda}$ which
adds a $\lambda^+$-chromatic graph of cardinality $\lambda^+$ all of whose finite subgraphs are subgraphs of
some element of $\mathcal K^{n,e}$.

For $\lambda=\omega$ the hypothesis $\omega^{<\omega}=\omega$ always holds; $Q_{n,e,\omega}$ is ccc, its
conditions are finite structures on finite subsets of $\omega_1$ (ordered by the ordinal order), so
$|Q_{n,e,\omega}|=\aleph_1$, and the generic graph $Y_{n,e}$ lives on a subset of $\omega_1$, so
$|Y_{n,e}|=\chi(Y_{n,e})=\aleph_1$ in the extension. KS96 prove $\chi(Y)=\lambda^+$ in ZFC from
$\lambda^{<\lambda}=\lambda$, hence over an arbitrary ground model (Lemma 8, pp. 223–224).

## 2. Theorem A: a finite shadow of #62

Define the following finite statements. All their quantifiers range over finite objects:
$Q^*_k(n,e;n',e')$ and $Q^*_{k,\mathrm{Sh}}(n,e)$ are $\Sigma^0_1$ sentences of arithmetic, and $Q^*$, $Q^*_\omega$
are $\Pi^0_2$. Like every arithmetic sentence, each has the same truth value in a model of ZFC, in its
constructible universe and in its forcing extensions (they have the same natural numbers).

- $Q^*_k(n,e;n',e')$: some graph of chromatic number $k$ lies in $\mathcal G^{n,e}\cap\mathcal G^{n',e'}$.
- $Q^*_{k,\mathrm{Sh}}(n,e)$: some graph of chromatic number $k$ lies in $\mathcal G^{n,e}\cap\mathrm{Age}(\mathrm{Sh}_2(\omega))$.
- $Q^*$: $Q^*_4(n,e;n',e')$ for all pairs; $Q^*_\omega$: $Q^*_k(n,e;n',e')$ for all pairs and all $k$.

(Every $\mathcal G^{n,e}$ contains graphs of every finite chromatic number: by Theorem 1.6 and Fact 1.2,
in $V^{Q_{n,e,\omega}}$ the graph $Y_{n,e}$ has finite subgraphs of every finite chromatic number, all in
$\mathcal G^{n,e}$, and "$\mathcal G^{n,e}$ has a $k$-chromatic member" is $\Sigma^0_1$, hence true in the
ground model. [proved from cited])

(Likewise every finite bipartite graph lies in every $\mathcal G^{n,e}$. By Erdős–Hajnal, every graph of
uncountable chromatic number contains every finite bipartite graph [cited: KS96 p. 217, "every finite
bipartite graph must be contained"; K11 p. 1449, "uncountably chromatic graphs must contain all finite
bipartite graphs", and p. 1448, $K_{n,\aleph_1}$ for every $n<\omega$ when the colouring number is uncountable].
Apply this to $Y_{n,e}$ and use absoluteness as above. [proved from cited])

**Theorem A [proved, using Theorems 1.5 and 1.6].**

1. Let $V\models\mathrm{ZFC}+2^{\aleph_0}<2^{\aleph_1}$. If $Q^*_{4,\mathrm{Sh}}(n,e)$ fails for some $(n,e)$,
   then in $V^{Q_{n,e,\omega}}$ the graphs $Y_{n,e}$ and $\mathrm{Sh}_2((2^{\aleph_0})^+)$ both have chromatic
   number $\aleph_1$ and have no common $4$-chromatic subgraph, so the $\aleph_0$ version fails there too. If
   only $Q^*_{k,\mathrm{Sh}}(n,e)$ fails for some $k$, the $\aleph_0$ version fails in that model. Hence
   $\mathrm{Con}(\mathrm{ZFC}+\neg Q^*_{4,\mathrm{Sh}}(n,e))\Rightarrow\mathrm{Con}(\mathrm{ZFC}+\neg\#62)$.
2. If $Q^*_4(n,e;n',e')$ fails for some pair, then for every $V\models\mathrm{ZFC}$, in
   $V^{Q_{n,e,\omega}\times Q_{n',e',\omega}}$ the graphs $Y_{n,e}$ and $Y_{n',e'}$ both have chromatic number
   $\aleph_1$ and no common $4$-chromatic subgraph. (Same remark for $Q^*_k$ and the $\aleph_0$ version.)
   Hence $\mathrm{Con}(\mathrm{ZFC}+\neg Q^*_4(n,e;n',e'))\Rightarrow\mathrm{Con}(\mathrm{ZFC}+\neg\#62)$.
3. (ZFC) If $\lambda^{\aleph_0}=\lambda$ and $Q^*$ holds, then any two graphs $G_1,G_2$ with
   $|G_i|=\chi(G_i)=\lambda^+$ have a common $4$-chromatic subgraph; if $Q^*_\omega$ holds they have a
   common $\aleph_0$-chromatic subgraph. This applies to $\lambda=2^{\aleph_0}$. (Note $\lambda\ge2^{\aleph_0}$,
   so $\lambda^+\ge\aleph_2$: this is an analogue of #62, not a case of it.)
4. If $\mathrm{ZFC}\vdash\#62$, then ZFC proves $Q^*$ and $\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)$ (resp., for the
   $\aleph_0$ version, $Q^*_\omega$ and $\forall k,n,e\;Q^*_{k,\mathrm{Sh}}(n,e)$). In particular, a proof in ZFC that
   some pair of classes, or some class and $\mathrm{Age}(\mathrm{Sh}_2(\omega))$, has no common $4$-chromatic
   member would show that #62 is not provable in ZFC (if ZFC is consistent).

*Proof.* (1) Let $G$ be $Q$-generic over $V$, $Q=Q_{n,e,\omega}$. Since $Q$ is ccc and $|Q|=\aleph_1$,
$V$ and $V[G]$ have the same cardinals, and counting nice names gives
$(2^{\aleph_0})^{V[G]}\le((\aleph_1^{\aleph_0})^{\aleph_0})^V=(2^{\aleph_0})^V$ and
$(2^{\aleph_1})^{V[G]}\le((\aleph_1^{\aleph_0})^{\aleph_1})^V=(2^{\aleph_1})^V$; as these values cannot decrease,
$V[G]\models 2^{\aleph_0}<2^{\aleph_1}$. Work in $V[G]$. By Theorem 1.6, $\chi(Y_{n,e})=\aleph_1$ (its vertex
set has size $\aleph_1$, so $\chi\le\aleph_1$). By Fact 1.1, $\chi(\mathrm{Sh}_2((2^{\aleph_0})^+))=\aleph_1$. Suppose
$F$ were a common $4$-chromatic subgraph; by Fact 1.2 we may take $F$ finite. Then $F\subseteq Y_{n,e}$ gives
$F\in\mathcal G^{n,e}$ (the finite subgraph of $Y_{n,e}$ spanned by the image of $F$ is a subgraph of a member
of $\mathcal K^{n,e}$, Theorem 1.6), and $F\subseteq \mathrm{Sh}_2((2^{\aleph_0})^+)$ gives
$F\in\mathrm{Age}(\mathrm{Sh}_2(\omega))$. So $Q^*_{4,\mathrm{Sh}}(n,e)$ holds in $V[G]$, hence in $V$ by
absoluteness, a contradiction. A common $\aleph_0$-chromatic subgraph contains a finite $4$-chromatic one
(Fact 1.2), so the $\aleph_0$ version fails as well; and if only $Q^*_{k,\mathrm{Sh}}(n,e)$ fails, a common
$\aleph_0$-chromatic subgraph would contain a finite $k$-chromatic common subgraph, again impossible.
For the consistency statement: if $M\models\mathrm{ZFC}+\neg Q^*_{4,\mathrm{Sh}}(n,e)$ then $L^M$ satisfies
ZFC $+$ GCH and, having the same natural numbers, also $\neg Q^*_{4,\mathrm{Sh}}(n,e)$; force over it.

(2) The product is ccc: $Q_{n,e,\omega}$ is the same poset in $V^{Q_{n',e',\omega}}$ (see below) and is ccc there
by Theorem 1.6 applied in that model, so $Q_{n',e',\omega}\times Q_{n,e,\omega}\cong
Q_{n',e',\omega}*\check Q_{n,e,\omega}$ is ccc. Let $g_1\times g_2$ be generic for $Q_{n,e,\omega}\times Q_{n',e',\omega}$. By the product lemma $g_1$ is
$Q_{n,e,\omega}$-generic over $V[g_2]$, and $Q_{n,e,\omega}$ is defined in the same way in $V[g_2]$ (its
conditions are finite structures on finite subsets of $\omega_1$, and $\omega_1$ is preserved because
$Q_{n',e',\omega}$ is ccc). Applying Theorem 1.6 in $V[g_2]$ gives $\chi(Y_{n,e})=\aleph_1$ in
$V[g_2][g_1]=V[g_1][g_2]$; symmetrically $\chi(Y_{n',e'})=\aleph_1$. A common finite $4$-chromatic subgraph
would lie in $\mathcal G^{n,e}\cap\mathcal G^{n',e'}$, contradicting the failure of $Q^*_4(n,e;n',e')$
(absolute). No hypothesis on $V$ is needed.

(3) By Theorem 1.5, $G_1$ contains every member of $\mathcal K^{n,e}$ and $G_2$ every member of
$\mathcal K^{n',e'}$ for suitable $n,e,n',e'$, hence also every member of $\mathcal G^{n,e}$, resp.
$\mathcal G^{n',e'}$. A $4$-chromatic $F\in\mathcal G^{n,e}\cap\mathcal G^{n',e'}$ given by $Q^*$ is a common
subgraph. Under $Q^*_\omega$ the two graphs have common finite subgraphs of every finite chromatic number,
hence a common $\aleph_0$-chromatic subgraph by Remark 1.3. $(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0}$, so
$\lambda=2^{\aleph_0}$ is allowed.

(4) The proofs of (1) and (2) are carried out in ZFC uniformly in the parameters. So ZFC proves: for all
$n,e,n',e'$, if $Q^*_4(n,e;n',e')$ fails then $1\Vdash\neg\#62$ in $Q_{n,e,\omega}\times Q_{n',e',\omega}$. And
ZFC $+\ 2^{\aleph_0}<2^{\aleph_1}$ proves: for all $n,e$, if $Q^*_{4,\mathrm{Sh}}(n,e)$ fails then $1\Vdash\neg\#62$ in
$Q_{n,e,\omega}$. If ZFC proves #62, it proves $1\Vdash_P\#62$ for every poset $P$ (forcing theorem). Hence ZFC
proves $\forall n,e,n',e'\;Q^*_4(n,e;n',e')$, which is $Q^*$; this also covers non-standard parameters in a
model of ZFC. Likewise ZFC $+\ 2^{\aleph_0}<2^{\aleph_1}$ proves $\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)$. Relativising
this proof to $L$, where GCH holds, ZFC proves that the arithmetic sentence $\forall n,e\;Q^*_{4,\mathrm{Sh}}(n,e)$
holds in $L$, hence that it holds. The $\aleph_0$ version is the same with all $k$. For standard parameters
this gives the simpler statement: if ZFC does not prove $Q^*_4(n,e;n',e')$, then ZFC $+\neg\#62$ is
consistent. $\square$

**Remark A.1.** Komjáth–Shelah also state Theorem 3 (p. 224): a GCH-preserving class forcing doing
Theorem 1.6 for all $n,e$ and all regular $\lambda$ at once; its proof in KS96 is a sketch. In such a model, for
every regular uncountable $\kappa$, "#62 holds for graphs with $|G|=\chi(G)=\kappa^+$" would be *equivalent*
to $Q^*$ (forward direction: part (3); converse: the argument of part (2) at $\kappa^+$). We do not use
Theorem 3 anywhere.

## 3. Theorem B: $\mathcal K^{2,0101}$ contains all finite subgraphs of $\mathrm{Sh}_2(\omega)$

For $n=2$ write $p(x)=h_1(x)$ and $J(x)=[p(x),x]$. Let $e=0101$, so $a=(1,3)$, $b=(2,4)$: the one-edge
amalgamation at $y$ has the blocks, in order, $V_0=[\min,p(y))$ (shared), then copy $0$ of $[p(y),y)$, copy
$1$ of $[p(y),y)$, copy $0$ of $[y,\max]$, copy $1$ of $[y,\max]$.

Define $Z_1=K*_vK$ where $K=(\{p<v\},\{v\},\emptyset,h_1(v)=p)$ is the base structure, and
$Z_{k+1}=Z_k*_{y_k}Z_k$ where $y_k$ is the largest point of $Z_k$.

**Lemma B.1 [proved; computer-checked for $k\le 12$ by `code/verify_shift_0101.py`].** For every $k\ge1$:
the points of $Z_k$ are, in increasing order,
$$s_0,\ s_1,\ E_1,\ s_2,\ E_2,\ \dots,\ s_k,\ E_k,\ y_k,$$
where the $s_i$ are exactly the points outside $U$, $E_j=\{(i,j):i<j\}$ is a set of $j$ vertices with
$h_1((i,j))=s_i$, and $y_k=(k,k+1)$ is a vertex with $h_1(y_k)=s_k$ (we name vertices by these labels).
The edge set of $Z_k$ is exactly
$$\{(a,b)(b,c): a<b<c\le k\}\ \cup\ \{(i,k)\,y_k : i<k\}.$$

*Proof.* $k=1$: the one-edge amalgamation of $K$ at $v$ has $V_0=\emptyset$ and points
$p^0<p^1<v^0<v^1$ with $h_1(v^\varepsilon)=p^\varepsilon$ and the edge $v^0v^1$. Put $s_0=p^0$, $s_1=p^1$,
$(0,1)=v^0$, $y_1=(1,2)=v^1$.

$k\to k+1$: amalgamate at $y=y_k$, the largest point. Then $V_0=[\min,s_k)$ is shared, the block
$[p(y),y)=\{s_k\}\cup E_k$ is duplicated into copy $0$ followed by copy $1$, and $[y,\max]=\{y\}$ into
$y^0<y^1$. The new order is
$$s_0,s_1,E_1,\dots,s_{k-1},E_{k-1},\ s_k^0,E_k^0,\ s_k^1,E_k^1,\ y^0,\ y^1.$$
Rename $s_k:=s_k^0$, $E_k:=E_k^0$, $s_{k+1}:=s_k^1$, $y_{k+1}:=y^1$ and
$E_{k+1}:=E_k^1\cup\{y^0\}$. Labels: copy $0$ keeps all labels, and $y^0$ has $h_1(y^0)=s_k^0=s_k$, so it is
$(k,k+1)$; a vertex $(i,k)^1\in E_k^1$ ($i<k$) has $h_1=s_i$ (shared, $s_i<s_k$), so it is $(i,k+1)$; and
$h_1(y^1)=s_k^1=s_{k+1}$, so $y^1=(k+1,k+2)$. Thus $E_{k+1}=\{(i,k+1):i\le k\}$.
Edges: copy $0$ contributes the old edge set; copy $1$ contributes, for every old edge, its image under the
map fixing $V_0$ and sending $(i,k)\mapsto(i,k+1)$, $y\mapsto y^1$: the edges $(a,b)(b,k)$ ($a<b<k$) become
$(a,b)(b,k+1)$, the edges $(i,k)y$ become $(i,k+1)y^1$, and edges inside $V_0$ are unchanged; finally the
new edge is $y^0y^1=(k,k+1)(k+1,k+2)$. Collecting: all $(a,b)(b,c)$ with $c\le k$ (copy $0$), with $c=k+1$
and $b<k$ (copy $1$), with $c=k+1$, $b=k$ (the old edges $(a,k)y$ of copy $0$, since $y^0=(k,k+1)$), plus
$(i,k+1)y_{k+1}$ for $i<k$ (copy $1$) and $i=k$ (new edge). No other edges arise. $\square$

**Theorem B [proved].** For every $N\ge2$, $\mathrm{Sh}_2(N)$ is an induced subgraph of the graph of
$Z_{N-1}\in\mathcal K^{2,0101}$; hence $\mathrm{Age}(\mathrm{Sh}_2(\omega))\subseteq\mathcal G^{2,0101}$ and
$Q^*_{k,\mathrm{Sh}}(2,0101)$ holds for every $k$. Moreover, for every $k$, $Q^*_{k,\mathrm{Sh}}(2,0110)$
implies $Q^*_k(0101,0110)$.

*Proof.* By Lemma B.1 the vertices of $Z_{N-1}$ other than $y_{N-1}$ are the pairs from $\{0,\dots,N-1\}$
and they span exactly the edges of $\mathrm{Sh}_2(N)$. By Fact 1.1 (finite case), $\chi(\mathrm{Sh}_2(N))>m$ as
soon as $N>2^m$, so all $Q^*_{k,\mathrm{Sh}}(2,0101)$ hold. The last sentence is immediate from
$\mathrm{Age}(\mathrm{Sh}_2(\omega))\subseteq\mathcal G^{2,0101}$. $\square$

[computer] `code/verify_shift_0101.py` confirms Lemma B.1 for $k\le12$ and that $Z_7$ (29 vertices) is the
first $Z_k$ that is not $3$-colourable.

## 4. Theorem C: nested classes are special

For $n\ge1$ and a structure $H$ orient each edge $\{x,y\}$ from the endpoint with the smaller $h_1$-value
to the other. This is well defined for every pattern $e$: the new edge of $H*_xH$ joins $x^0$ and $x^1$, with
$h_1(x^0)=\min V_{a_1}\ne\min V_{b_1}=h_1(x^1)$, and all other edges are copies of edges under order
isomorphisms. A digraph is a **multitree** if it is acyclic and has at most one directed path between any
two vertices. A finite graph is **special** if it has a multitree orientation.

Hajnal–Komjáth (1984, Combinatorica 4, p. 49) define the notion for a graph whose vertex set is split into
independent levels $T_\alpha$. Such a graph is special if no circuit $x_0,\dots,x_{t-1}$ with $x_i\in T_{\alpha_i}$
has $\alpha_0<\alpha_1<\dots<\alpha_l>\alpha_{l+1}>\dots>\alpha_{t-1}>\alpha_0$, i.e. no circuit is the union of
two paths increasing in level. For finite graphs the two notions agree.
- Given such levels, orient every edge upwards. Two distinct directed paths with the same ends would
  contain two internally disjoint increasing paths with common ends: run from the vertex where the paths
  part to the first later vertex of the first path that lies on the second. These two paths form a
  forbidden circuit.
- Conversely, given a multitree orientation, put each vertex in its own level, following a linear extension
  of the orientation. A forbidden circuit would then consist of two distinct directed paths with the same
  ends.

**Lemma C.1 [proved; computer-checked on all structures of levels $\le5$ for $0110$, and levels
$\le3$ for the four nested patterns with $n=3$, by `code/verify_multitree.py`].** Let $e$ be nested. In every
$H\in\mathcal K^{n,e}$:

1. every edge $\{x,y\}$ satisfies, after renaming, $h_1(x)<h_1(y)$ and $y<x$;
2. the orientation $x\to y$ (smaller $h_1$ to larger $h_1$) is a multitree.

*Proof.* We may assume $e(1)=e(2n)=0$, so $a_1=1$ and $a_n=2n$. In $H*_zH$ the new edge joins
$z^0=\min V_{a_n}=\min V_{2n}$ and $z^1=\min V_{b_n}$ with $b_n<2n$, so $z^1<z^0$, and
$h_1(z^0)=\min V_1<\min V_{b_1}=h_1(z^1)$. All other edges are copies of edges of $H$ under order
isomorphisms, so (1) holds by induction (the base structure has no edges).

By (1), positions strictly decrease along every arc. In particular directed paths have strictly decreasing
positions, and $h_1$ strictly increases along them.

(2) by induction. The base structure has no edges and substructures of multitrees are multitrees.

*Edgeless amalgamation* $H'=H+_xH$, $V'=W\cup V_0\cup V_1$. Every arc lies inside one copy $W\cup V_i$.
Since $W$ is an initial segment and positions decrease along paths, a directed path that enters $W$ stays
in $W$; so a directed path starting in $V_i$ lies inside $W\cup V_i$, and one starting in $W$ lies in $W$.
Two distinct directed paths with the same ends would therefore lie in one copy of $H$, which is a
multitree.

*One-edge amalgamation* $H'=H*_zH$. Let $C_\varepsilon=V_0\cup\bigcup\{V_i:e(i)=\varepsilon\}$ (the copies,
both isomorphic to $H$, with $C_0\cap C_1=V_0$). Every arc lies inside $C_0$ or inside $C_1$, except the
new arc $z^0\to z^1$. As before, a directed path entering $V_0$ stays in $V_0$. Hence a directed path from a
vertex $u$ has one of the forms: (i) it lies in one copy; (ii) it is $P_0\,(z^0\to z^1)\,P_1$ with $P_0$ a
path in $C_0$ ending at $z^0$ and $P_1$ a path in $C_1$ starting at $z^1$. Moreover $z$ has no descendant in
$[\min,h_1(z))$: a descendant $w$ of $z$ has $w>h_1(w)>h_1(z)$. So in case (ii) the path $P_1$ avoids $V_0$
entirely and ends in $C_1\setminus V_0$.

Suppose $P\ne P'$ are directed paths from $u$ to $w$. If neither uses the new arc, both lie in one copy
(the copy containing $u$ if $u\notin V_0$; $V_0$ if $u\in V_0$), contradiction. If $P$ uses it and $P'$
does not, then $u\in C_0\setminus V_0$, $P'$ lies in $C_0$, so $w\in C_0$; but $P$ ends in
$C_1\setminus V_0$, so $w\notin C_0$, contradiction. If both use it, write $P=P_0(z^0\to z^1)P_1$ and
$P'=P_0'(z^0\to z^1)P_1'$; then $P_0\ne P_0'$ (two paths $u\to z^0$ in $C_0$) or $P_1\ne P_1'$ (two paths
$z^1\to w$ in $C_1$), contradiction. $\square$

(The pattern $1001$ generates the same class as $0110$, so the computer check is not run separately for it.)

**Lemma C.2 [proved; this is the computation of Hajnal–Komjáth 1984, p. 51].** For every $r\ge2$ there is
$N_r$ such that $\mathrm{Sh}_r(N_r)$ has no multitree orientation. In fact any $N_r$ with
$N_r\to(2r+1)^{r+1}_2$ works.

*Proof.* Given an orientation, colour each $(r+1)$-set $a_0<\dots<a_r$ by the direction of the edge between
$(a_0,\dots,a_{r-1})$ and $(a_1,\dots,a_r)$. By Ramsey's theorem there is a homogeneous set
$A=\{c_0<\dots<c_{2r}\}$; say every such edge inside $A$ points "forward" (otherwise reverse everything).
Then there are two distinct directed paths from $(c_0,\dots,c_{r-1})$ to $(c_{r+1},\dots,c_{2r})$: append
$c_r,c_{r+1},\dots,c_{2r}$ one at a time (dropping the first entry each time), or append
$c_{r+1},\dots,c_{2r}$ (skipping $c_r$). Both end at $(c_{r+1},\dots,c_{2r})$. $\square$

**Lemma C.2′ (sharp form for $r=2$).** $\mathrm{Sh}_2(N)$ has a multitree orientation iff $N\le 8$.
[proved for $N\ge9$; computer for $N\le8$]

*Proof for $N\ge 9$.* For a point $b$ let $\mathrm{In}(b)=\{(x,b):x<b\}$ and
$\mathrm{Out}(b)=\{(b,y):y>b\}$; every vertex of $\mathrm{In}(b)$ is adjacent to every vertex of
$\mathrm{Out}(b)$. In a multitree orientation every $4$-cycle $u_1v_1u_2v_2$ is oriented alternately
(both $u$'s sources or both $v$'s sources): an acyclic orientation of a $4$-cycle has a source, say $u_1$
($u_1\to v_1$, $u_1\to v_2$); of the four orientations of the edges at $u_2$, the three other than
$u_2\to v_1,u_2\to v_2$ give the pairs of paths $u_1v_1u_2/u_1v_2u_2$, $u_1v_2/u_1v_1u_2v_2$ and
$u_1v_1/u_1v_2u_2v_1$ respectively; so $u_2$ is a source too. Hence for $2\le b\le N-3$ (where both sides have at least
two vertices) all edges between $\mathrm{In}(b)$ and $\mathrm{Out}(b)$ point the same way; write
$\sigma(b)=F$ if they point from $\mathrm{In}(b)$ to $\mathrm{Out}(b)$ and $\sigma(b)=B$ otherwise. If
$N\ge9$ there are at least five such $b$, so three of them, $p<x<q$, have the same value, say $F$ (for
$B$ reverse all arcs). Then $(0,p)\to(p,q)\to(q,N-1)$ and $(0,p)\to(p,x)\to(x,q)\to(q,N-1)$ are two
distinct directed paths. $\square$

For $N\le8$ an explicit multitree orientation of $\mathrm{Sh}_2(8)$ (found by exhaustive backtracking,
`code/sh2_orientation_witness.py`) is stored in `data/sh2_8_multitree_orientation.json`; the command
`python code/sh2_orientation_witness.py check data/sh2_8_multitree_orientation.json` verifies it, and
restricting it gives orientations for $N<8$. In particular $\mathrm{Sh}_2(9)$, the smallest
$4$-chromatic $\mathrm{Sh}_2(N)$, lies in no nested class, while (Theorem B) it lies in $\mathcal G^{2,0101}$.

**Theorem C [proved, from Lemmas C.1, C.2, C.2′ and Theorem 1.6].** Let $e$ be nested.

1. Every graph in $\mathcal G^{n,e}$ is special, and $\mathcal G^{n,e}$ contains no $\mathrm{Sh}_r(N_r)$, for any
   $r\ge2$, and no $\mathrm{Sh}_2(9)$. (A subgraph of a special graph is special.)
2. In particular, no argument of the form "every Komjáth–Shelah class contains all finite subgraphs of some
   shift graph $\mathrm{Sh}_r(\omega)$" can prove $Q^*$, and for $r=2$ not even a single $4$-chromatic
   $\mathrm{Sh}_2(N)$ is common to all classes. (For $r\ge3$ Lemma C.2 does not exclude a single
   $4$-chromatic $\mathrm{Sh}_r(N)$ with $N<N_r$.)
3. Let $\kappa\ge\omega$ be regular and $V\models$ GCH. In $V^{Q_{n,e,\kappa}}$ (Theorem 1.6; GCH gives
   $\kappa^{<\kappa}=\kappa$) there is a graph with $|G|=\chi(G)=\kappa^+$ all of whose finite subgraphs are
   special; it contains no $\mathrm{Sh}_r(N_r)$ for any $r$. For $\kappa=\omega$ this is already in HK84
   (Theorem 2 under CH; Theorem 4 in ZFC with $|G|=2^{\aleph_0}$). For uncountable $\kappa$ it shows that the
   Erdős–Hajnal–Shelah conjecture (every uncountably chromatic graph contains all finite subgraphs of
   $\mathrm{Sh}_r(\omega)$ for some $r$), refuted by Hajnal–Komjáth, also fails consistently for graphs whose
   size equals their chromatic number $\kappa^+$, including cases with $\kappa^{\aleph_0}=\kappa$ (e.g.
   $\kappa=\omega_1$: the poset is countably closed, so $\aleph_1^{\aleph_0}=\aleph_1$ still holds), where
   Theorem 1.5 applies.

**Remark C.3 (what Theorem C does *not* give) [proved; the two classical facts are due to
Harner–Entringer 1972].** Special graphs can still contain $4$-chromatic finite subgraphs of
$\mathrm{Sh}_2(\omega)$. If $D$ is a finite multitree, its line digraph $L(D)$ (vertices = arcs,
$(u,v)\to(v,w)$) is a multitree (two directed paths in $L(D)$ with the same ends would give two directed paths
in $D$ with the same ends), it is a subgraph of $\mathrm{Sh}_2(|V(D)|)$ (order $V(D)$ topologically), and
$\chi(D)\le 2^{\chi(L(D))}$ (colour $v$ by the set of colours of its out-arcs; for an arc $u\to v$ the colour of
$uv$ is in the set of $u$ and not in the set of $v$; see also Poljak–Rödl 1981 for the exact value). Finite
multitrees of every chromatic number exist (e.g. by Lemma C.1, Theorem 1.6 and absoluteness, or directly:
Zykov's construction, with every new vertex oriented towards its transversal, gives multitrees), so some
$L(D)$ is a special, $4$-chromatic member of $\mathrm{Age}(\mathrm{Sh}_2(\omega))$. Hence Theorem C alone does not
decide $Q^*_{4,\mathrm{Sh}}(2,0110)$ (see also Lemma C.5).

**Lemma C.4 [proved; computer-consistent].** For $e=0110$, in every $H\in\mathcal K^{2,0110}$ the
out-neighbours of any vertex (in the orientation of Lemma C.1) have pairwise disjoint intervals $J(\cdot)$.

*Proof.* Induction. In $H*_zH$ only $z^0$ gains an out-neighbour, $z^1$, with
$J(z^1)=[\min V_2,\min V_3]\subseteq V_2\cup V_3$, while the other out-neighbours $w$ of $z^0$ satisfy
$h_1(z)<h_1(w)<w<z$, so their intervals lie in the copy-$0$ block $V_1$; all points of $V_1$ precede
$V_2$. Out-neighbourhoods of vertices in $V_0$ lie in $V_0$ and do not change; other out-neighbourhoods are
order-isomorphic copies. The edgeless amalgamation only copies. $\square$

(For in-neighbours the analogue fails trivially: by Lemma C.1(1) the intervals of all in-neighbours of $v$
contain $J(v)$.)

**Lemma C.5 [proved; added after review 2 and checked by review 3, `notes/independent_review_3.md`].** Call a
digraph $D$ *nest-representable* if there are real intervals $J(v)=[l_v,r_v]$, $l_v<r_v$, such that
(a) $l_u<l_v$ and $r_v<r_u$ for every arc $u\to v$, and (b) $J(w_1)\cap J(w_2)=\emptyset$ for any two
distinct out-neighbours $w_1,w_2$ of a common vertex.

1. A nest-representable digraph is a multitree, and every subdigraph of a nest-representable digraph is
   nest-representable. For every $H\in\mathcal K^{2,0110}$, the graph of $H$ with the orientation of Lemma C.1
   is nest-representable: identify the points of $H$ with $0,1,\dots,|V|-1$ and put $J(v)=[h_1(v),v]$.
   Hence every graph in $\mathcal G^{2,0110}$ has a nest-representable orientation. (This property is exactly
   what Lemma C.1(1) and Lemma C.4 give; Lemma C.1(2) follows from it.)
2. If $D$ is nest-representable, so is its line digraph $L(D)$ (vertices: the arcs of $D$; arcs
   $(a,b)\to(b,c)$).
3. For every $k$ there is a graph of chromatic number exactly $k$ that lies in $\mathrm{Age}(\mathrm{Sh}_2(\omega))$
   and has a nest-representable orientation. So the property in (1) cannot by itself refute
   $Q^*_{k,\mathrm{Sh}}(2,0110)$ for any $k$.

*Proof.* (1) By (a), $J$ strictly shrinks along arcs, so there is no directed cycle. Suppose there were two
distinct directed paths from $u$ to $w$. Neither is an initial segment of the other, because both end at $w$
and $D$ is acyclic. So they leave the last vertex $x$ of their common initial segment through distinct
out-neighbours $w_1\ne w_2$. By (a), $J(w)\subseteq J(w_1)\cap J(w_2)$, contradicting (b). Conditions (a)
and (b) survive passing to a subdigraph. For a structure: Lemma C.1(1) says that an edge joins $x,y$ with
$h_1(x)<h_1(y)$ and $y<x$, oriented $x\to y$; with $h_1(y)<y$ this is (a). Lemma C.4 is (b): disjointness of
the point intervals $[h_1(w),w]$ of $H$ is the same as disjointness of the real intervals.

(2) Give the vertex $(a,b)$ of $L(D)$ the interval $J(b)$. For an arc $(a,b)\to(b,c)$ we have $b\to c$ in $D$,
so (a) for $L(D)$ is (a) for the arc $b\to c$. The out-neighbours of $(a,b)$ are the vertices $(b,c)$ with
$c$ an out-neighbour of $b$; for two of them, $(b,c)$ and $(b,c')$ with $c\ne c'$, (b) for $L(D)$ is (b) for
$c,c'$ in $D$. (If one wants distinct right endpoints, as in a structure, replace $J(b)$ by
$[l_b-\varepsilon_a,\,r_b+\varepsilon_a]$ with distinct $\varepsilon_a$ smaller than half the least gap between
the numbers $l_v,r_v$; this is not needed.)

(3) By Theorem 1.6, Fact 1.2 and absoluteness (as in the proof of Theorem A(1)) there is
$H\in\mathcal K^{2,0110}$ whose graph has chromatic number greater than $2^{k-1}$.
Let $D_H$ be that graph with the orientation of Lemma C.1. By (1) and (2), $L(D_H)$ is nest-representable.
By Remark C.3, it is a subgraph of $\mathrm{Sh}_2(|U|)$ ($U$ the vertex set of $H$), and
$2^{k-1}<\chi(D_H)\le 2^{\chi(L(D_H))}$, so $\chi(L(D_H))\ge k$. Deleting vertices one at a time gives a subgraph
of chromatic number exactly $k$, still in $\mathrm{Age}(\mathrm{Sh}_2(\omega))$ and still nest-representable by
(1). $\square$

[computer] `interval_rep.py linedigraph SEED` builds a random structure $H$ of $\mathcal K^{2,0110}$. It checks
(a) and (b) for $J(v)=[h_1(v),v]$, then for the intervals of $L(D_H)$ given in (2), and checks the embedding of
$L(D_H)$ into $\mathrm{Sh}_2$. Separately, `interval_rep.py check8` decides nest-representability exactly: it
tries all orientations, and for each one it runs a backtracking search over the disjointness alternatives;
each branch is a system of strict inequalities, which is solvable iff it is acyclic. All $84$ connected,
non-bipartite, special graphs on $8$ vertices turn out to be nest-representable. So among connected,
non-bipartite graphs on $8$ vertices, Lemma C.4 excludes nothing that Lemma C.1 does not already exclude.

**Conjecture L (weaker than N2).** For every $H\in\mathcal K^{2,0110}$, the graph of $L(D_H)$ lies in
$\mathcal G^{2,0110}$. This follows from N2, because $L(D_H)$ is special (Remark C.3). It implies
$Q^*_{k,\mathrm{Sh}}(2,0110)$ for every $k$, by Section 2 and Remark C.3, as in the proof of Lemma C.5(3).

## 5. Proposition D: a ZFC positive case

**Fact 5.1 [proved; Hajnal's product theorem, cf. Er85 p. 201].** If $\chi(G),\chi(H)\ge\aleph_0$ then
$\chi(G\times H)\ge\aleph_0$ (tensor product: $(g,h)\sim(g',h')$ iff $g\sim g'$ and $h\sim h'$).

*Proof.* Suppose $c:G\times H\to k$ is proper. Take a finite $H_0\subseteq H$ with $\chi(H_0)>k$. The map
$g\mapsto c(g,\cdot)|_{V(H_0)}$ sends $G$ into the finite set $k^{V(H_0)}$; if $g\sim g'$ had the same image
$\varphi$, then for every edge $hh'$ of $H_0$ we would have $\varphi(h)=c(g,h)\ne c(g',h')=\varphi(h')$, i.e.
$\varphi$ would properly $k$-colour $H_0$. So this map is a proper colouring of $G$ with finitely many
colours, a contradiction. $\square$

**Proposition D [proved].** Let $\Gamma_1,\Gamma_2$ have chromatic number $\aleph_1$ and
$G_i=\Gamma_i\times K_{\aleph_1}$. Then $\chi(G_i)=\aleph_1$, and $G_1,G_2$ have a common subgraph of
chromatic number $k$ for every $k\le\aleph_0$ (finite ones for finite $k$).

*Proof.* $\chi(G_i)\le\chi(\Gamma_i)$ via the projection. If $c:G_i\to\omega$ were proper, for each vertex $v$
of $\Gamma_i$ let $d(v)$ be the least colour taken at least twice by $\alpha\mapsto c(v,\alpha)$ (it exists, as
$\omega_1$ is uncountable). If $v\sim w$ and $d(v)=d(w)=m$, pick $\alpha\ne\alpha'$ with $c(v,\alpha)=c(v,\alpha')=m$
and $\beta$ with $c(w,\beta)=m$; one of $\alpha,\alpha'$ differs from $\beta$ and gives a monochromatic edge.
So $d$ properly colours $\Gamma_i$ with countably many colours, impossible; hence $\chi(G_i)=\aleph_1$.
By Fact 5.1, $\chi(G_1\times G_2)\ge\aleph_0$, so for each $k$ there is a finite $S_k\subseteq G_1\times G_2$
with $\chi(S_k)=k$ (Fact 1.2, then delete vertices one by one). Let $S=\bigsqcup_k S_k$ (countable). The
projections give homomorphisms $f_i:S\to G_i$, hence $g_i=\pi_{\Gamma_i}\circ f_i:S\to\Gamma_i$. Choosing an
injection $\iota:V(S)\to\omega_1$, the map $v\mapsto(g_i(v),\iota(v))$ is an injective homomorphism
$S\to\Gamma_i\times K_{\aleph_1}$. So $S$ (chromatic number $\aleph_0$) and each $S_k$ are common subgraphs.
$\square$

The same proof works whenever both graphs are closed under countable homomorphic preimages (e.g. the
blow-ups $\Gamma[\overline{K}_{\aleph_1}]$). Also, by Fact 5.1, any two graphs of chromatic number $\aleph_1$
admit a common *homomorphic preimage* of chromatic number $k$ for every $k\le\aleph_0$ (a subgraph of
$G_1\times G_2$, with the two projections); this is the relaxation of #62 in which "common subgraph" is
replaced by "graph with homomorphisms into both". [proved]

**Remark 5.2 [cited].** The conclusion of Proposition D stops at $\aleph_0$, and it cannot be pushed to
$\aleph_1$ in general. Hajnal constructed $\aleph_1$ graphs of size $2^{\aleph_0}$ and chromatic number $\aleph_1$, no two
of which contain a common subgraph of chromatic number $\aleph_1$ [Er85 p. 203]. More directly, if
$\chi(G_0\times G_1)\le\aleph_0$ then $G_0$ and $G_1$ have no common $\aleph_1$-chromatic subgraph, because a common
subgraph maps homomorphically into $G_0\times G_1$ [So15, Problem 4.1].

## 6. Proposition E: the sequential classes, and triangles

**Proposition E [proved; argument supplied by the independent review; clique numbers $2,\dots,8$
computer-checked there].** Let $e=0^n1^n$ (in particular $e=01$ or $e=0011$). Then $\mathcal G^{n,e}$ contains
every finite graph.

*Proof.* For this pattern the blocks of $H*_xH$ are $V_0$, then $V_1,\dots,V_n$ (copy $0$), then
$V_{n+1},\dots,V_{2n}$ (copy $1$): every point of copy $0$ outside $V_0$ precedes every point of copy $1$
outside $V_0$, and in particular $x^0<h_1(x^1)=\min V_{n+1}$. Let $H_1=K*_xK$ for the base structure $K$ with
vertex $x$, let $y_1=x^1$, and in general let $H_{m+1}=H_m*_{y_m}H_m$ and $y_{m+1}=y_m^1$. We show by
induction that $H_m$ contains a clique $c_1,\dots,c_m,y_m$ with $c_i<h_1(y_m)$ for all $i\le m$. For $m=1$
take $c_1=x^0$. Given the clique in $H_m$, amalgamate at $y=y_m$: the points $c_i$ lie in
$V_0=[\min,h_1(y))$, so they are shared and both copies $y^0,y^1$ are adjacent to all of them; with the new
edge $y^0y^1$ we get the clique $c_1,\dots,c_m,c_{m+1}:=y^0,y_{m+1}=y^1$, and $c_i<h_1(y^1)$ holds for
$i\le m$ (as $V_0$ precedes everything) and for $i=m+1$ (as $y^0<h_1(y^1)$). Every finite graph is a
subgraph of a clique. $\square$

**Remark E.1 [proved].** If $e$ is not sequential, every graph in $\mathcal G^{n,e}$ is triangle-free.

*Proof.* We show by induction that every edge $\{u,v\}$ of every $H\in\mathcal K^{n,e}$ satisfies
$u>h_1(v)$ and $v>h_1(u)$. For the new edge of $H*_xH$: $h_1(x^0)=\min V_{a_1}=\min V_1$ precedes
$x^1=\min V_{b_n}$; and $h_1(x^1)=\min V_{b_1}$ precedes $x^0=\min V_{a_n}$ because $b_1<a_n$, which is
exactly the statement that $e$ (with $e(1)=0$) is not $0^n1^n$. Other edges are copies under order
isomorphisms. Hence a vertex $y$ has no neighbour in $V_0=[\min,h_1(y))$, the only shared part of $H*_yH$, so
$y^0,y^1$ have no common neighbour and the new edge lies in no triangle; edgeless amalgamations add no
edges. $\square$

So, for $n\le2$, up to complement: $\mathcal G^{1,01}$ and $\mathcal G^{2,0011}$ contain all finite graphs,
$\mathcal G^{2,0101}\supseteq\mathrm{Age}(\mathrm{Sh}_2(\omega))$, and $\mathcal G^{2,0110}$ consists of special
graphs. A pair involving a sequential class trivially shares $k$-chromatic members (every class has
them), and so does a class with itself. Hence among the classes with $n\le2$ the only pair for which
$Q^*_k$ is not immediate is $(0101,0110)$, and by Theorem B it follows from $Q^*_{k,\mathrm{Sh}}(2,0110)$.

## 7. Computations [computer; heuristic where stated]

All scripts are in `code/` (Python 3.12, `networkx`; run with `.venv/bin/python`).

- `kne.py`: exact generator of the levels $\mathcal K^{n,e}_t$ (structures up to isomorphism). Level sizes
  for $n=2$: $1,3,17,167,2868,85868$ ($0110$) and $1,3,17,167,2870,86191$ ($0101$).
- `verify_shift_0101.py`: Lemma B.1 for $k\le12$; $Z_7$ is not $3$-colourable.
- `verify_multitree.py`: Lemma C.1 on all structures up to level $5$ ($n=2$, $e=0110$: 88 924
  structures) and level $3$ ($n=3$, all four nested patterns), including the strictness of
  $h_1(x)\ne h_1(y)$ on edges; for comparison $56$ of the $3\,058$
  structures of $\mathcal K^{2,0101}$ of level $\le4$ are not multitrees.
- `sh2_orientation_witness.py`: the multitree orientation of $\mathrm{Sh}_2(8)$ (Lemma C.2′).
- **The graph $A$** with edges $01,03,06,12,14,23,35,45,46$ (7 vertices, 9 edges, chromatic number 3).
  - $A\in\mathcal G^{2,0110}$: `witness_special.py check data/witness_A_in_0110.json` rebuilds, from 8
    stored operations, a structure of $\mathcal K^{2,0110}$ (95 vertices) and verifies an embedding of $A$.
    (So $A$ is special, by Lemma C.1.)
  - $A\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))$. A connected graph with $n$ vertices that embeds in
    $\mathrm{Sh}_2(\omega)$ already embeds in $\mathrm{Sh}_2(n+1)$: along a spanning tree each vertex shares a
    coordinate with an earlier neighbour, so at most $n+1$ coordinates are used, and they can be renumbered in
    increasing order. `witness_special.py shift data/witness_A_in_0110.json 14` reports that $A$ is not a
    subgraph of $\mathrm{Sh}_2(14)\supseteq\mathrm{Sh}_2(8)$. Independently, `shift_age.py` applies an exact
    criterion (an orientation whose forced identifications of arc ends give an acyclic simple digraph; proof
    in its docstring) to all $2^9$ orientations and reports `False`. `cmp_shift_age.py 600 1` compares this
    criterion with subgraph matching in $\mathrm{Sh}_2(n+1)$ on 543 random connected triangle-free graphs
    (465 positive, 78 negative); they always agree (`data/cmp_shift_age.log`).
  - Hence $\mathcal G^{2,0110}\not\subseteq\mathrm{Age}(\mathrm{Sh}_2(\omega))$.
- **The graph $B$** with edges $01,02,04,15,17,23,29,34,36,38,56,58,67,78,79$ (10 vertices, 15 edges,
  chromatic number 3), found by review 2.
  - $B\in\mathcal G^{2,0101}$: `witness_special.py check data/witness_B_in_0101.json` (5 operations, a structure
    with 12 vertices).
  - $B\in\mathcal G^{2,0110}$: `witness_special.py check data/witness_B_in_0110.json` (10 operations, a structure
    with 378 vertices).
  - $B\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))$: `witness_special.py shift data/witness_B_in_0101.json 11` reports
    `False` ($n+1=11$ suffices), and `shift_age.py` agrees. Its subgraph with edges
    $01,02,14,16,23,28,35,37,47,56,67,68$ (9 vertices) is not in $\mathrm{Age}(\mathrm{Sh}_2(\omega))$ either.
  - Hence $\mathcal G^{2,0101}\supsetneq\mathrm{Age}(\mathrm{Sh}_2(\omega))$: the inclusion of Theorem B is strict. The
    two non-sequential classes with $n=2$ share graphs outside $\mathrm{Age}(\mathrm{Sh}_2(\omega))$, so
    $Q^*_4(0101,0110)$ could hold even if $Q^*_{4,\mathrm{Sh}}(2,0110)$ fails.
- `special_small.py e 7 N 1 90` (pattern $e$, $N$ samples, seed 1, at most 90 vertices; reproducible): among the 18 connected, non-bipartite, special
  graphs with at most 7 vertices, all 18 occur in random structures of $\mathcal K^{2,0110}$ (within 408
  samples) and of $\mathcal K^{3,011100}$. [heuristic] In $\mathcal K^{2,0101}$, 4000 samples found 16 of them;
  the two missing ones are $A$ and a supergraph of $A$. This is not explained: $A$ lies in no structure of
  level $\le5$ of $\mathcal K^{2,0101}$ (all 89 249 checked), but that decides nothing. In
  $\mathcal K^{3,011010}$, 3000 samples found only the $7$-cycle and nothing containing a $5$-cycle, and
  $\mathcal K^{3,010110}$ behaves the same way, which suggests that some nested classes with $n=3$ have no
  $5$-cycles.
- [heuristic] `special8.py` (exact subgraph tests with `fastmatch.py`, which agrees with networkx VF2 on
  random instances, `fastmatch.py selftest`). There are 85 connected, non-bipartite, triangle-free graphs on
  8 vertices; 84 are special, the exception being the Wagner graph (the circulant $C_8(1,4)$). Five runs on
  $\mathcal K^{2,0110}$ used about $290\,000$ random structures in all, with at most 90, 200, 300 and 400
  vertices and different proportions of the two operations (`data/special8_0110_seed*.log`). All five found
  the same 80 graphs and missed the same four. Two of the four contain the other two. The minimal ones are
  $\#58$, with edges $05,07,12,17,23,25,36,37,45,47,56$, and $\#65$, with edges $01,04,07,12,23,25,37,45,56,67$.
  The graph $\#65$ is an $8$-cycle with two crossing long diagonals, a subgraph of the Wagner graph, and a
  subgraph of $\mathrm{Sh}_2(6)$ (map $0,\dots,7$ to $01,13,34,23,14,45,24,12$). This suggests that
  $\mathcal G^{2,0110}$ is a proper subclass of the special graphs which misses some special members of
  $\mathrm{Age}(\mathrm{Sh}_2(\omega))$. All 84 graphs are nest-representable (Lemma C.5), so Lemmas C.1 and C.4 do
  not explain the four missing ones.
- [heuristic] All graphs of levels $\le5$ of $\mathcal K^{2,0101}$ and $\mathcal K^{2,0110}$ are $3$-colourable
  (up to 32 vertices); the top iteration of $0101$ reaches $\chi=4$ at 29 vertices; for $0110$ every periodic
  amalgamation rule we tried stayed $3$-colourable up to about 290 vertices.
- [heuristic] `forbidden_sample.py`: besides triangles, non-multitree configurations and the configurations
  excluded by Lemma C.4, nineteen $4$-vertex configurations (intervals plus edges) never occurred in
  $3\times 60\,000$ random deep structures of $\mathcal K^{2,0110}$ (`data/forbidden_0110_k4_seed*.log`).
  This suggests further invariants of the nested class, which are not proved.
- [computer] `random_shift_search.py` found $\mathrm{Sh}_2(5)$ in a structure of $\mathcal K^{2,0110}$ with 49
  vertices (`data/random_sh2_5_in_0110.log`); an exhaustive search finds it at level 5
  (`data/shift2_5_in_k2_0110.log`).

## 8. What is open

- $Q^*$ and $Q^*_\omega$ in general. For $n\le2$ the only open pair is $(0101,0110)$ (Section 6). Consider
  the question $Q^*_{k,\mathrm{Sh}}(2,0110)$: *does the nested class $\mathcal K^{2,0110}$ contain a $k$-chromatic
  subgraph of $\mathrm{Sh}_2(\omega)$?* A positive answer gives $Q^*_k$ for all classes with $n\le2$. A negative
  answer for $k=4$ gives, by Theorem A(1), the consistency of a negative answer to #62. Since
  $\mathcal G^{2,0101}$ is strictly larger than $\mathrm{Age}(\mathrm{Sh}_2(\omega))$ (Section 7), $Q^*_4(0101,0110)$
  itself might be easier.
- **Conjecture L** (Section 4): $\mathcal G^{2,0110}$ is closed under line digraphs. It implies
  $Q^*_{k,\mathrm{Sh}}(2,0110)$ for every $k$.
- **Conjecture N2** (stronger than L): $\mathcal G^{2,0110}$ is the class of all finite special graphs. It holds for
  connected graphs with at most $7$ vertices (Section 7). But on $8$ vertices four special graphs were never
  found, so it is probably false.
- The previous version also conjectured $\mathcal G^{2,0101}=\mathrm{Age}(\mathrm{Sh}_2(\omega))$ (Conjecture C2).
  Review 2 refuted it with the graph $B$ of Section 7.
- Suppose $\mathcal G^{2,0110}$ really misses special members of $\mathrm{Age}(\mathrm{Sh}_2(\omega))$. Then the failure
  of $Q^*_{4,\mathrm{Sh}}(2,0110)$, and with it the consistency of a negative answer to #62, is a real
  possibility. A proof that $\#58$ or $\#65$ is not in $\mathcal G^{2,0110}$ would need invariants beyond
  Lemmas C.1 and C.4. The configurations of four vertices that never occur (Section 7) are natural candidates.
- The classes with $n\ge3$: Section 7 suggests that some nested classes with $n=3$ have no $5$-cycles, so
  Conjecture N2 does not extend verbatim.
- #62 itself (both the $4$ and the $\aleph_0$ version) remains open in ZFC; nothing here decides it.

## References

- [dBE51] N. G. de Bruijn, P. Erdős, *A colour problem for infinite graphs and a problem in the theory of
  relations*, Indag. Math. 13 (1951) 371–373.
- [Er85] P. Erdős, *Problems and results on chromatic numbers in finite and infinite graphs*, in: Graph
  Theory with Applications to Algorithms and Computer Science, Wiley 1985, pp. 201–213 (Hajnal's product
  theorem p. 201; #62, Hajnal's $\aleph_1$ graphs without a common $\aleph_1$-chromatic subgraph, and Galvin's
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
  pp. 1448–1450 (Erdős–Hajnal, $K_{n,\aleph_1}$, p. 1448; finite bipartite graphs and #62 open, p. 1449).
- [K13] P. Komjáth, *Erdős's work on infinite graphs* (2013), p. 8 (#62 stated as an open conjecture; Komjáth
  adds that it "states a hard claim without telling what 4-chromatic subgraphs must be contained in
  uncountably chromatic graphs, a question we do not even have a reasonable guess about") and p. 10
  (Galvin's observation).
- [PR81] S. Poljak, V. Rödl, *On the arc-chromatic number of a digraph*, J. Combin. Theory Ser. B 31 (1981)
  190–198.
- [So15] D. T. Soukup, *Open problems around uncountable graphs*, handout, University of East Anglia
  workshop, November 2015, Problem 4.1.
