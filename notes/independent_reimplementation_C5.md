# Independent re-implementation of the closure $`C_5`$ (Theorem F, first proof)

The first proof of Theorem F rests on a computation: the closure $`C_5`$ of Definition 4A.0 and the SAT
decision of Computation 4A.4. To check it independently, a fresh Claude Opus 5.5 subagent re-implemented
both from the definitions. It received the definitions of configurations, phantoms, the rules (R), (E), (O),
(P) and of 5-representability, and Section 1.4 of `proof.md`. It read no other file of the repository and
wrote all of its code from scratch. It used at most three processes. Its report was in Spanish; this file is
an English record of it.

## Verdict

**The soundness argument for $`C_k`$ is valid, and the computation is reproduced.** `#65` and `#58` have no
5-admissible representation; graph $`A`$ and 70 positive controls have one.

## What was checked

1. *Soundness of $`C_k`$ (Lemma 4A.1).* The reviewer proved, as its own Lemma 0, the invariants used: $`p(x)<x`$;
   no pointer is the point of a vertex; every edge $`uv`$ with $`u<v`$ has $`p(v)<p(u)<u<v`$. Its Lemma 1 is the
   projection argument: the order of the amalgamated structure is "by block, and inside a block as in $`H`$",
   and the block of a point depends only on its position relative to $`x`$, or to $`p(y)`$ and $`y`$. The four
   cases are covered by the rules (E), (O), (O) on $`A\cup\{y\}`$, and (P) when $`|A|=k`$. No gap was found.
2. *Counts.* $`C_3`$: 1, 5, 53. $`C_4`$: 1, 5, 53, 977. $`C_5`$: 1, 5, 53, 977, 27 739 configurations with 1–5
   vertices. Four implementations agree as sets: a literal one with all subsets, a literal one with maximal
   subsets, a fast one, and one that turns each configuration into a small structure and applies the real
   operations instead of a formula (for $`k\le4`$ all four; for $`k=5`$ the last three, in 1008 s, 102 s and
   1298 s). Every order type occurs (1, 4, 26, 236 and 2752 of them). No configuration contains a triangle.
3. *Two facts that the reviewer proved and confirmed by computation.*
   - The restriction of rule (P) to configurations with exactly $`k`$ vertices loses nothing: without it the
     closure is the same set.
   - $`C_k`$ restricted to at most $`j`$ vertices is $`C_j`$.
4. *Sampling.* 13 500 random structures with 6 to 400 points: 12.42 million random 4-sets and as many 5-sets,
   and all 4- and 5-sets of the structures with at most 24 vertices (8.20 and 24.50 million). No configuration
   outside $`C_5`$. The sample saw 941 of the 977 four-vertex configurations and 17 677 of the 27 739
   five-vertex ones.
5. *5-representability.* Two methods of its own: an exhaustive backtracking search, checked against brute
   force on all 1096 labelled graphs with 3 to 5 vertices, and SAT with lazily added blocking clauses.
   - `#65`: not representable (search with 11 vertex orders, and SAT). Representable if only sets of at most
     4 vertices are checked.
   - `#58`: not representable, already with sets of at most 4 vertices.
   - Graph $`A`$, 40 random connected non-bipartite 8-vertex subgraphs of structures, and 30 dense ones (10 to
     13 edges): all representable, by both methods.
   - Both `#65` and `#58` become representable when any edge or any vertex is removed.
   - The map of Theorem F(3) embeds `#65` in $`\mathrm{Sh}_2(6)`$.

## Points raised, and what was done

| Point | Done |
|---|---|
| Make three fine points of Lemma 4A.1 explicit: no pointer is the point of a vertex; the two copies agree on the shared part, because an order isomorphism of an initial segment is unique; the cut after the last point is harmless | The first is stated in the paragraph "Configurations". A sentence on the other two was added to case (a) of the proof. |
| $`C_5`$ is probably a strict over-approximation, so "representable" does not imply membership | Already stated: Remarks 4A.11 and Section 8 use representability only as a necessary condition. |
| 36 four-vertex configurations of $`C_4`$ were never seen in its sample | Our larger sample sees all but 17, and 16 of those 17 are realized exactly by explicit structures (Computation 4A.2). One remains open; it does not affect any result. |
| A bug in its own structural implementation (rule (R) at first added only the full set), caught by the comparison for $`k\le4`$ before computing $`C_5`$ | Nothing to do in our code. |

The reviewer's scripts are not part of this repository; this record and the matching counts are.
