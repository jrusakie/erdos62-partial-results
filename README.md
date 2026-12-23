# Common subgraphs of graphs of uncountable chromatic number

**Juan Rusakiewicz Serna** · 23 December 2026 · [Erdős Problem #62](https://www.erdosproblems.com/62)

[Shift paper (9 pages)](62.pdf) · [LaTeX source](62.tex) · [Lean proofs](lean/Erdos62) · [37-vertex example](supplements/check_J.py) · [Verification runs](https://github.com/jrusakie/erdos62-partial-results/actions/workflows/lean.yml)

**Partial results.** The problem for two arbitrary graphs of chromatic number $\aleph_1$ remains open here.

## Prescribed paths and the cost of making a graph bipartite

[Research note (4 pages)](linkage.pdf) · [LaTeX source](linkage.tex) · [Lean lemmas](lean/Erdos62/Linkage.lean)

Fix a finite family of graphs of uncountable chromatic number. They contain a common subdivision of any finite graph with each path length prescribed independently above a threshold. A bipartite part of the graph can stay unsubdivided.

For a finite graph $H$, let $g(H)$ be its girth, $e(H)$ its edge count and $\tau(H)$ the minimum number of edges whose deletion makes it bipartite. Among common finite graphs of chromatic number three, both $g(H)\tau(H)/e(H)$ and $g(H)(\chi_f(H)-2)$ are unbounded, where $\chi_f$ denotes fractional chromatic number. Lean checks the parity increment, the lower bound on lost edges and the scaling calculation. The construction and the fractional estimate are written proofs.

## Common subgraphs with no bounded-defect two-colouring

[Research note (4 pages)](defect.pdf) · [LaTeX source](defect.tex) · [Counting lemmas](lean/Erdos62/CrossLabels.lean) · [Cut and parity lemmas](lean/Erdos62/Defect.lean)

Given finitely many graphs of uncountable chromatic number and any fixed bounds $d$ and $g$, the hosts share a finite graph of girth at least $g$ in which every two-colouring has a vertex with more than $d$ neighbours of its own colour. This graph has chromatic number exactly three. In every proper three-colouring each pair of colours occurs on a star of $d+1$ leaves.

For every sufficiently large odd length, Theorem 2 finds a cycle of that length with a separate copy of a prescribed finite bipartite graph on each edge. The copies meet only at consecutive attachment points. The resulting graphs still map to the underlying odd cycle.

## Matching odd cycles with forbidden edge pairs

[Research note (8 pages)](diagonal.pdf) · [LaTeX source](diagonal.tex) · [Lean checks of two lemmas](lean/Erdos62/RankTransfer.lean)

Orient both graphs arbitrarily. Each edge of the first graph may forbid a different countably colourable graph of edges in the second. Theorem 1 gives arbitrarily long simple odd cycles of equal length whose corresponding edges agree in direction and avoid all their respective prohibitions.

Theorem 8 gives a sufficient condition for finite colourings of edge pairs. Corollary 9 covers all finite colourings with only countably many distinct rows. Corollary 11 applies the result to stable extensions. Either the tests on both ends of each matched edge all succeed along one diagonal, or a failure label realizes all binary patterns on arbitrarily large finite sets of edges. The tests concern separate extensions. A simultaneous colouring of the whole matching with all prescribed choices does not follow.

Theorem 12 fixes all four endpoints for tests of bounded size. Each edge of the first graph can have its own finite bound, specified before selecting the cycles. The function may be unbounded. The cycles can depend on it.

## Monochromatic boxes of odd cycles

[Research note (8 pages)](cycle-boxes.pdf) · [LaTeX source](cycle-boxes.tex) · [Lean checks](lean/Erdos62/CycleBoxes.lean)

Fix finitely many graphs of uncountable chromatic number and a finite palette. For any sufficiently large odd lengths, one per graph, every colouring of the vertex tuples is constant on the full product of the vertex sets of suitable cycles of those lengths. The threshold is independent of the colouring.

For Problem 62, a matching pairs distinct vertices of the hosts. Two pairs are adjacent when both projections are edges. No assignment of lists of at most two of the three colours to the pairs can colour every matching from those lists. Theorem 2 gives a necessary extension property for a counterexample. It concerns one new pair at a time.

Theorem 3 synchronizes orientations on odd cycles even when an edge colour in the first graph depends on a vertex in the second. Theorem 4 applies this to two new pairs. In a hypothetical counterexample one can fix three of the four endpoints and still obtain stable extensions using any prescribed unordered pair of distinct colours. There are uncountably many choices for the fourth endpoint for each test. The choices can depend on the colours.

## The 0110 class and shifts of arbitrary order

For every $r\ge 2$ and $k\ge 1$, a single finite graph $W$ has all four properties below.

- It has chromatic number $k+1$ and is $k$-degenerate.
- It occurs in a Komjáth–Shelah structure for the pattern `0110`.
- It embeds injectively in the shift graph of order $r$ on the natural numbers.
- Every odd cycle in it has length at least $2r+1$.

The proof reserves a different first coordinate for every choice of a name and a list within a round. This keeps the shift vertices distinct across branches. A proposed colouring of $W$ would induce a colouring of a smaller shift by sets of colours, contradicting a finite bound.

This settles the pair `0101`, `0110` from the earlier report for **every finite chromatic number**. It also covers mixed pairs such as `010101`, `0110`. More generally, a finite family of hosts containing the classes in Corollary 2 shares a countably chromatic subgraph. The first patterns outside those families are `010110`, `011001` and `011010`.

| Where to start | What to check |
| --- | --- |
| [Section 1](62.pdf#page=1) | The precise finite question and the separate uses of Theorems 1 and 2 of [Komjáth and Shelah](https://arxiv.org/abs/math/9402213) |
| [Section 2](62.pdf#page=2) | The tree embedding via the two amalgamations |
| [Sections 3 and 4](62.pdf#page=4) | The finite construction, the injective shift map and the colouring argument |
| [Section 5](62.pdf#page=6) | Extension to all ballot patterns and the indicated nested patterns |
| [Section 6](62.pdf#page=7) | A graph with 37 vertices and 67 edges common to precisely the classes containing a five-cycle |
| [Section 7](62.pdf#page=9) | Formalization boundaries, provenance and references |

## Reproducing the checks

Use Python 3, Lean and Mathlib v4.34.1. The certificate checker uses only the Python standard library. The [toolchain](lean/lean-toolchain) and [dependency manifest](lean/lake-manifest.json) specify the Lean environment.

```bash
(cd lean && lake exe cache get)
bash verify.sh
```

For the small example alone, run `python3 -I supplements/check_J.py`. For an additional replay of dependencies use `bash verify.sh --fresh`.

[The verification script](verify.sh) runs the example, builds the library, prints [37 declarations and their axioms](lean/Check.lean), checks the permitted axioms and replays the local modules. The [GitHub workflow](.github/workflows/lean.yml) can also be started manually.

| Lean file | Content |
| --- | --- |
| [CrossLabels](lean/Erdos62/CrossLabels.lean) | Counting conflicts between two families of finite sets |
| [Defect](lean/Erdos62/Defect.lean) | Forced agreement with a bipartition under the cut hypothesis and the obstruction on an odd cycle |
| [RankTransfer](lean/Erdos62/RankTransfer.lean) | Transfer of a rank inequality from paths to walks under an explicit thinning hypothesis |
| [FiniteTests](lean/Erdos62/FiniteTests.lean) | Finite representatives for testing sets of bounded size against a family of finite sets |
| [CycleBoxes](lean/Erdos62/CycleBoxes.lean) | Compatible columns, synchronization under the layer hypothesis and finite exclusion tests. The graph arguments and compactness reduction are proved in the note. |
| [Signed](lean/Erdos62/Signed.lean) | The transfer of endpoint equality from simple paths to walks in a pruned graph and the cyclic comparison argument |
| [Amalgam](lean/Erdos62/Amalgam.lean) | The ordered base, the two copy maps and the generated class for `0110` |
| [Layout](lean/Erdos62/Layout.lean) and [Realize](lean/Erdos62/Realize.lean) | Realization of any legal finite layout in a structure of the class |
| [Box](lean/Erdos62/Box.lean) | An explicit finite product pigeonhole bound |
| [Shift](lean/Erdos62/Shift.lean) and [Palette](lean/Erdos62/Palette.lean) | Shift bounds and the obstruction to a proper colouring from responses to a proposed colouring |
| [Joint](lean/Erdos62/Joint.lean) | Simultaneous embeddings and the chromatic lower bound under the stated finite hypotheses |

The paper constructs the inputs to `Erdos62.joint` for every order and number of colours. This construction, the extensions to other patterns and the set-theoretic applications are written proofs. The Lean proof of `joint` is conditional on its displayed hypotheses.

## Earlier report and attribution

The [earlier report](proof.md) and its [computations and review record](EARLIER.md) retain the original numbering. Their open questions describe the state of that work before the present paper. In particular, its small exclusions for shift graphs on nine and ten labels are compatible with the 21-label example in Section 6.

The project was directed by Juan Rusakiewicz Serna. Claude Opus 5.5 and 5.6 contributed the earlier proofs, the order-two construction and the small example. OpenAI Codex (GPT-6) developed the arbitrary-order construction, wrote the paper and Lean proofs, and checked the example. Codex also developed and wrote the three notes on odd cycles and their Lean checks. Independent mathematical review is welcome. See [CITATION.cff](CITATION.cff) and identify the revision when citing the results.
