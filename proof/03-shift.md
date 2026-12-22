# 3. Theorem B: $`\mathcal K^{2,0101}`$ contains all finite subgraphs of $`\mathrm{Sh}_2(\omega)`$

[Contents](../proof.md) · [Previous](02-reduction.md) · [Next](04-nested.md) · [References](references.md)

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

---

[Contents](../proof.md) · [Previous](02-reduction.md) · [Next](04-nested.md) · [References](references.md)
