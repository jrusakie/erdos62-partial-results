# Independent verification of Computation L.4 (Conjecture L for the structures of level at most 6)

A fresh Claude Opus 5.5 instance re-implemented Computation L.4 from the definitions. It read `proof.md`,
Sections 1.4 and 4, and the two data files `data/line_cores_L5.json` and `data/line_cores_L6.json`. It was
told not to open `code/`, `notes/`, the logs, `RESEARCH.md`, `README.md`, `COMPROBACIONES.md` or
`SUBMISSION.md`, used at most two processes, and did not modify the repository. The brief stated the claim
(level sizes, the counts 8 and 304, 3-colourability and the witnesses) and the numbering convention of the two
operations, which the witnesses need. Its code is now in `code/independent_L4/` (only the path of the data
folder was changed), and its logs are in `data/line_cores_independent.log`. Its report follows unchanged,
except that the list of files at the end now refers to `code/independent_L4/`.

## What was done

| Point | Action |
|---|---|
| The levels overlap (a structure can be built in different numbers of steps), so "the 88 924 structures of level at most 5" counts some structures more than once; there are 88 303 distinct ones. | Fixed in `proof.md` (Computation L.4), `README.md` and `RESEARCH.md`: 88 924 is the sum of the level sizes, 88 303 distinct structures. The claim "for every $`H\in\mathcal K^{2,0110}_t`$ with $`t\le6`$" is unaffected, since every level is checked. |
| "11 to 36 vertices" refers to the 304 cores of level 6; all 312 have 9 to 36. | `proof.md` already says that the 304 of level 6 have 11 to 36 vertices; the sentence now also gives the range of the 8 of level 5. |
| Limitation: both passes rest on the verifier's reading of the definitions. | Agreed; recorded here. The exact match with the stored structures and witnesses, which were produced by separate code, is the evidence that the readings agree. |

After this verification, and at the suggestion of review 9, the bipartite 2-cores of Computation L.4 got
witnesses too (`data/line_cores_bip.json`); the verifier did not see them. A script written by us,
`code/independent_L4/extra_bip_witnesses.py`, re-checks those witnesses with the verifier's operations: 437
of 437.

## The verifier's report

### Independent verification of Computation L.4 (class K^{2,0110}) — verifier v10

**Verdict:** I confirmed (a), (b), (c) and (d) with my own code, written only from the definitions. None of the numbers disagree with the claim. One wording point: the levels overlap, so 88,924 counts some structures more than once (see §1).

What I read: `proof.md` Sections 1.4 and 4 (lines 180–220 and 431–695) and the two data files. I opened nothing in `code/`, `notes/`, `*.log`, `RESEARCH.md`, `README.md`, `COMPROBACIONES.md` or `SUBMISSION.md`. I did not write to the repository.

#### 1. Claim (a): enumeration
- Level sizes 0..5: **1, 3, 17, 167, 2868, 85868**, which sum to **88,924**. ✔
- Children of level 5, with repetitions (sum of m + |U|): **4,479,282**. ✔ For levels 0..4 the totals are 3, 17, 171, 2922 and 86604.
- Extra: there are 4,461,235 distinct level-6 structures, counted by 128-bit blake2b digests (the claim gives no figure for this).
- **Overlap between levels.** The same structure can be reached in different numbers of steps. For example, the "fan" with points 0..4 and all four vertices pointing to 0 is base→E1→E1 (level 2) and also base→E1→E2→E3 (level 3). The overlaps are |L2∩L3| = 2, |L3∩L4| = 29, |L3∩L5| = 8 and |L4∩L5| = 588. Levels 0..5 together contain **88,303 distinct** structures. So 88,924 is the sum of the level sizes. The sentence in proof.md ("lists the 88,924 structures of level at most 5") counts with multiplicity. This is a wording issue, not a wrong count.
- Maximum number of points per level 0..6 is 2, 4, 8, …, 128, and the maximum number of edges is 0, 1, 3, …, 63.
- Two independent implementations of the operations give identical results on all 89,717 children of levels 0..4 and on all 4,479,282 children of level 5. One uses closed formulas; the other is literal: it labels the blocks and numbers them in block order.
- Sanity checks on every structure of level ≤ 6:
  - h1(v) < v for every vertex;
  - edges lie inside U;
  - h1 differs at the two ends of every edge, so D_H is well defined;
  - the nesting of Lemma C.1(1) holds: for an edge a < b, h1(b) < h1(a).

#### 2. Claim (b): non-bipartite 2-cores of L(D_H)
| level | structures with a non-bipartite component | such components | iso classes of 2-cores |
|---|---|---|---|
| 0–4 | 0 | 0 | 0 ✔ |
| 5 | 23 | 23 | **8** ✔ (n = 9, 10, 11, 11, 13, 14, 15, 17) |
| 6 (with repetitions) | 4,749 | 5,381 | 312 in total: all 8 of level 5 recur, and **304 are new** ✔ |

- The 304 new cores have **11–36 vertices** ✔ and 13–45 edges. The classes at levels ≤ 5 are exactly the 8, so none of the 304 occurs before level 6 ✔.
- Classification uses my own canonical labelling (individualization–refinement with automorphism pruning). The certificate is the relabelled edge list, so equal certificates imply isomorphic graphs.
  - Tested: it is invariant under random relabellings, and it agrees with networkx VF2 on 4,000 random pairs.
  - The distinctness of the 312 classes was re-checked with VF2. 170 pairs share n, e and degree sequence; all of them are non-isomorphic.
- Comparison with the data files:
  - `line_cores_L5.json` equals my 8 level-5 classes, and `line_cores_L6.json` equals my 304 new classes. No core is missing on either side.
  - VF2 confirms each match between the data core and the raw core found in my structure (312/312).
  - The 312 data cores are pairwise non-isomorphic (VF2).
- Second, independent pass: literal operations plus networkx `line_graph` / `is_bipartite` / `k_core`. It covered all 88,924 structures of levels ≤ 5 and all 4,479,282 level-6 children.
  - 0 mismatches.
  - The counts are the same (23/23 and 4,749/5,381), and so are the 8 + 304 classes.
- Extra check, done after the enumeration:
  - For each of the 8 L5 entries, the stored `structure` is in my level 5, and its L(D_H) contains that core (8/8).
  - For each of the 304 L6 entries, the stored `parent` is in my level 5, and parent + `op` yields that core (304/304).

#### 3. Claim (c)
All 312 cores pass every check:
- each is simple, its vertex set is exactly 0..n−1, it is connected, and its minimum degree is ≥ 2 (genuine 2-cores);
- an explicit odd cycle, found by BFS and verified, certifies non-bipartiteness, and an exhaustive 2-colouring search also fails;
- my DSATUR backtracking found a proper **3-colouring**, verified edge by edge.

So χ = 3 for all 312. ✔

#### 4. Claim (d)
- **312/312** hosts were rebuilt from `ops` with my operations. Every op is legal (E: 0 ≤ x < m; O: y ∈ U).
- The witnesses use 9–26 operations, matching "at most 26" ✔. The hosts have 131–6,958 points.
- Every embedding (312/312):
  - is defined on exactly the core's vertices;
  - is injective;
  - maps into U;
  - sends every core edge to an edge of X(H'). ✔

#### 5. Run times (shared machine, at most 2 processes)
| script | time |
|---|---|
| test_canon.py | 1.5 s |
| step1_levels.py | 2.3 s |
| step2_level6.py | 2 workers × 29.4 s |
| step3_merge.py | 1.5 s |
| step4_data.py | 0.6 s |
| step5_crosscheck.py | 2 workers × 550 s, plus 10 s for levels ≤ 5 |
| step5_merge.py | under 1 s |

#### 6. Ambiguities resolved
1. A level is a set: duplicates are removed within the level, and a structure may belong to several levels. All counts are per level.
2. Two structures are identical when their numbered representations are equal: (m, h1 on U, edge set).
3. One-edge block order is used as given. It agrees with KS96 for e = 0110 (a = {1,4}, b = {2,3}). I asserted that h1(y⁰) is the minimum of the copy-0 block [p,y) and h1(y¹) is the minimum of the copy-1 block.
4. The orientation uses h1 of the structure the edge lives in.
   - D_H has no 2-cycles, so L(D_H) is a simple graph.
   - It is treated as undirected, and classes are taken up to undirected graph isomorphism.
5. A 2-core is computed per non-bipartite component. It is non-empty, connected and non-bipartite.
6. In `ops`, the argument is a point number of the current structure. For O it must be a vertex. All 312 witnesses are consistent with this reading.
7. For a data core, n = largest label + 1. I checked that every label 0..n−1 occurs.
8. "11 to 36 vertices" refers to the 304. The 8 have 9–17 vertices, so all 312 have 9–36.

#### 7. Limitations
- Both of my passes rest on my reading of the definitions. They protect against implementation bugs, not against a shared misreading. The exact agreement with the independently produced data files, witnesses and stored structures is good evidence that my reading matches the authors'.
- The distinct-level-6 count is hash-based and given for information only.

#### Files (now in `code/independent_L4/`; logs in `data/line_cores_independent.log`)
- Library: `code/independent_L4/ks.py`
- Tests: `test_canon.py`
- Steps: `step1_levels.py`, `step2_level6.py`, `step3_merge.py`, `step4_data.py`, `step5_crosscheck.py`, `step5_merge.py`
- Logs: `*.log`
- Intermediate data: `*.pkl`, `*.bin`
