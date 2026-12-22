# Earlier report on Erdős Problem #62

> This file is part of the earlier report. The [new paper](62.pdf) answers the mixed shift questions for the 0110 class at every finite order. See the [current overview](README.md) for the new results and Lean proofs.

[Erdős Problem #62](https://www.erdosproblems.com/62) asks: if $`G_1, G_2`$ are graphs of chromatic number
$`\aleph_1`$, must they have a common subgraph of chromatic number $`4`$ (or even $`\aleph_0`$)?

**This repository does not settle the problem.** It contains partial results, with complete proofs in
[the proof and chapter index](proof.md), and the code that checks the finite computations.

[Finite reduction](proof/02-reduction.md) · [Theorem F](proof/04a-closure.md) · [Theorem G](proof/04a-shift-obstructions.md) · [References](proof/references.md)

## What is proved

1. **Theorem A (a finite shadow of #62).** Komjáth and Shelah (1996) attached to every pair $`(n,e)`$ a class
   of finite graphs. If it is proved that two of these classes have no $`4`$-chromatic graph in common, the
   negative answer to #62 is consistent with ZFC. The same holds if one class has no $`4`$-chromatic graph in common with the
   finite subgraphs of the shift graph $`\mathrm{Sh}_2(\omega)`$, starting from a model of
   $`2^{\aleph_0}<2^{\aleph_1}`$. So a ZFC proof of #62 must prove a purely finite statement $`Q^*`$. Conversely,
   $`Q^*`$ implies the analogue of #62 for graphs with $`|G|=\chi(G)=\lambda^+`$, where $`\lambda^{\aleph_0}=\lambda`$.
   Both versions (4 and $`\aleph_0`$) are covered.
2. **Theorem B.** The class for the pattern $`0101`$ contains every finite subgraph of $`\mathrm{Sh}_2(\omega)`$,
   through an explicit iteration. The inclusion is strict (see item 7).
3. **Theorem C.** The classes for "nested" patterns, such as $`0110`$, consist of *special* graphs in the
   sense of Hajnal–Komjáth: graphs with an acyclic orientation in which any two vertices are joined by at
   most one directed path. Moreover, $`\mathrm{Sh}_2(N)`$ is special iff $`N\le 8`$. So the smallest
   $`4`$-chromatic shift graph $`\mathrm{Sh}_2(9)`$ lies in no nested class. So no argument of the form "every
   class contains all finite subgraphs of some shift graph" can prove $`Q^*`$.
4. **Proposition D (ZFC).** Two graphs of the form $`\Gamma_i\times K_{\aleph_1}`$ with $`\chi(\Gamma_i)=\aleph_1`$
   have common subgraphs of every chromatic number $`k\le\aleph_0`$.
5. **Proposition E.** The "sequential" classes contain all finite graphs; all other classes are
   triangle-free. Hence, for $`n\le2`$, the only non-trivial pair is $`(0101,0110)`$; its first open case is
   whether these two classes share a $`4`$-chromatic graph. It would suffice that the $`0110`$ class contains a
   $`4`$-chromatic subgraph of $`\mathrm{Sh}_2(\omega)`$; if it provably does not, the negative answer to #62 is
   consistent (Theorem A).
6. **Lemma C.5.** The interval invariants behind Theorem C define a class of digraphs that is closed under
   line digraphs; so they cannot by themselves give a negative answer to the question above.
7. **Computer.** A 7-vertex special graph lies in the $`0110`$ class but not in
   $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$. A 10-vertex graph, found by the second review, lies in both the
   $`0101`$ and the $`0110`$ class but not in $`\mathrm{Age}(\mathrm{Sh}_2(\omega))`$; this refuted a conjecture
   of an earlier version.
8. **Theorem F (new to our knowledge, computer-assisted).** The $`0110`$ class does not contain the special
   graph `#65`, an 8-cycle with two crossing long diagonals that is a subgraph of $`\mathrm{Sh}_2(6)`$, nor the
   special graph `#58`. So the class is a proper subclass of the special graphs and omits special subgraphs of
   the shift graph; of the 84 connected non-bipartite special graphs on 8 vertices exactly 80 lie in it
   (stored witnesses for the 80). There are three proofs.
   - The first uses a finite set $`C_5`$ that provably contains every 5-vertex "configuration" of every
     structure of the class (Lemma 4A.1), computed by `closure.py`, and a SAT computation with two different
     encodings.
   - The second avoids $`C_5`$: three rules on arcs and pointers, proved by hand (Lemmas 4A.6–4A.8, two on four
     vertices and one on five), and a SAT search over host graphs (Corollary 4A.10). On four vertices the
     first two rules say exactly what $`C_5`$ says.
   - The third is by hand. For `#58` it needs no computer at all (Remark 4A.13(2)); for `#65` the computer
     only lists its 44 multitree orientations, and each is excluded in one line (Remark 4A.13(4)).

   Two of the rules are cases of a general fact, also proved by hand (Lemma 4A.12): in every cycle whose
   orientation has exactly two sources, the two sources have the same pointer. Theorem F refutes the
   conjecture of the earlier version that the class consists of all special graphs.
9. **Theorem G (new to our knowledge; proved, computer-assisted).** The $`0110`$ class contains no 4-chromatic
   subgraph of $`\mathrm{Sh}_2(9)`$, the smallest 4-chromatic $`\mathrm{Sh}_2(N)`$, and none of $`\mathrm{Sh}_2(10)`$.
   Some of these subgraphs are special, so Theorem C does not exclude them. For $`\mathrm{Sh}_2(9)`$ the proof is
   short.
   - 33 edges of $`\mathrm{Sh}_2(9)`$ lie in every 4-chromatic subgraph; each is certified by a stored
     3-colouring of the rest of the graph.
   - These 33 edges contain a copy of `#65`, so Theorem F applies.
   - They also contain an 11-vertex graph that the conditions on sets of four vertices already exclude, and
     those conditions follow from two rules proved by hand. Two SAT searches over all subgraphs confirm this
     without using the 33 edges.

   For $`\mathrm{Sh}_2(10)`$ no edge is forced, and the conditions on four vertices are not enough: a stored
   34-vertex 4-chromatic subgraph passes them. The conditions on five vertices are enough. Two SAT searches,
   with separately written code and different encodings, find no 4-chromatic subgraph of $`\mathrm{Sh}_2(10)`$
   that passes them; an audit written by a reviewer checks every clause of the second search's final formula
   (Computation 4A.17).
   A third search shows that the two rules proved by hand, imposed on a host graph, are enough too, without
   the closure $`C_5`$.

   Theorem G covers the cases $`N\le10`$ of the statement "the $`0110`$ class contains no 4-chromatic subgraph of
   $`\mathrm{Sh}_2(N)`$". A proof of that statement for every $`N`$ would give, through Theorem A, the consistency
   of a negative answer to #62. Theorem G is no evidence that it holds. The conditions on four vertices, and
   the rules, hold in the line digraph of every nest-representable digraph (Proposition 4A.15), so they
   cannot exclude these subgraphs for every $`N`$. Random tests, with a particular choice of pointers, suggest
   that line digraphs also pass the conditions on five vertices (Remark 4A.16). The question remains open.
10. **Theorem A′ and Proposition A.2.** In Theorem A the shift graph $`\mathrm{Sh}_2`$ can be replaced by any
    $`\mathrm{Sh}_r`$, $`r\ge2`$, starting from a model of GCH; the finite hypothesis gets weaker as $`r`$ grows,
    because $`\mathrm{Sh}_{r+1}(\omega)`$ embeds in $`\mathrm{Sh}_r(\omega)`$. But if the oriented graphs of the
    structures of a class (oriented by the first pointer, and their subdigraphs) are closed under line
    digraphs, the hypothesis fails for every $`r`$ (Proposition A.2).
11. **Conjecture L for small structures (computer).** Conjecture L says that for every structure of the $`0110`$
    class, the graph of the line digraph of its oriented graph lies in the class again; it would give
    $`4`$-chromatic subgraphs of $`\mathrm{Sh}_2(\omega)`$ in the class, and so close the question of item 5
    positively. Two closure lemmas, proved (a new vertex of degree one; disjoint unions), reduce it for a given
    structure to the 2-cores of the components of that line digraph. Over all structures of level at most $`6`$
    (up to $`128`$ points) this leaves $`312`$ non-bipartite graphs, all $`3`$-colourable, and $`437`$ bipartite ones.
    Each has a stored host structure that contains it, rebuilt and checked by a separate script, and an
    independent re-implementation reproduced the non-bipartite part (Computation L.4). This is evidence for
    Conjecture L, not a proof: it covers small structures only, and none of these graphs is $`4`$-chromatic.

## Layout

| Path | Contents |
|---|---|
| [`proof.md`](proof.md) | Statements and proofs. Each step is marked [proved], [cited], [computer] or [heuristic]. |
| [`RESEARCH.md`](RESEARCH.md) | Research log, literature, status checks and dead ends. |
| [`notes/`](notes/) | The independent reviews and how each point was handled. |
| [`code/`](code/) | Python scripts: the generator `kne.py` and the verification and exploration scripts. |
| [`data/`](data/) | Outputs, logs and witness files. |
| [`sources/`](sources/) | Links to the papers used. PDFs are not redistributed; the copy of `62.lean` is Apache-2.0. |

## Reproducing the computations

Requirements: Python 3.12, `networkx` (tested with 3.7) and, for Section 4A, `python-sat` (tested with
1.9.dev27).

```bash
python3 -m venv .venv && .venv/bin/pip install networkx python-sat
```

| Command | Expected output (last lines) | Checks |
|---|---|---|
| `.venv/bin/python code/verify_shift_0101.py` | `k=12: claim verified (79 vertices, 298 edges)`; `k=7: … 3-colourable: False` | Lemma B.1 for $`k\le12`$ |
| `.venv/bin/python code/sh2_orientation_witness.py check data/sh2_8_multitree_orientation.json` | `Sh_2(8): 56 arcs, orientation of every edge exactly once; multitree: True` | Lemma C.2′, $`N\le8`$ |
| `.venv/bin/python code/verify_multitree.py` (a few seconds) | `n=2 e=0110 levels<=5: 88924 structures, edge-shape violations 0, non-multitree 0` and `n=2 e=0101 levels<=4: 3058 structures, non-multitree 56` | Lemma C.1 on small levels |
| `.venv/bin/python code/witness_special.py check data/witness_A_in_0110.json` | `… target graph with 7 vertices and 9 edges embeds: True` | graph $`A`$ is in the $`0110`$ class |
| `.venv/bin/python code/witness_special.py shift data/witness_A_in_0110.json 14` (about 10 s) | `target is a subgraph of Sh_2(14): False` | $`A\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ |
| `.venv/bin/python code/shift_age.py "0-1,0-3,0-6,1-2,1-4,2-3,3-5,4-5,4-6"` | `subgraph of Sh_2(omega): False` | same, with an independent exact criterion |
| `.venv/bin/python code/cmp_shift_age.py 600 1` | `shift_age agrees with VF2 on 543 random connected triangle-free graphs (465 positive, 78 negative)` | the exact criterion of `shift_age.py` |
| `.venv/bin/python code/witness_special.py check data/witness_B_in_0101.json` | `… target graph with 10 vertices and 15 edges embeds: True` | graph $`B`$ is in the $`0101`$ class |
| `.venv/bin/python code/witness_special.py check data/witness_B_in_0110.json` | `… 378 vertices, 618 edges rebuilt from 10 operations; target graph with 10 vertices and 15 edges embeds: True` | graph $`B`$ is in the $`0110`$ class |
| `.venv/bin/python code/witness_special.py shift data/witness_B_in_0101.json 11` (about 20 s) | `target is a subgraph of Sh_2(11): False` | $`B\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))`$ |
| `.venv/bin/python code/kne.py 2 0110 5` | lines `0 1`, `1 3`, `2 17`, `3 167`, `4 2868`, `5 85868` (level sizes) | the generator |
| `.venv/bin/python code/interval_rep.py linedigraph 1` | three lines ending in `True` | Lemma C.5 on an example |
| `.venv/bin/python code/interval_rep.py check8` | `nest-representable: 84 of 84` | Lemma C.5, 8-vertex special graphs |
| `.venv/bin/python code/fastmatch.py selftest 3000` | `fastmatch agrees with networkx VF2 on 2009 random instances` | the subgraph matcher used below |
| `.venv/bin/python -W ignore code/special8.py 0110 100000 3 90` (about a minute) | `NOT FOUND (4):` followed by the graphs `#58`, `#65`, `#75`, `#80` | the 80 graphs found, Section 7 |
| `.venv/bin/python code/closure.py 5 /tmp/C5.jsonl.gz 6` (about 9 minutes with 6 processes; log of a run with 2 processes in `data/closure_C5.log`) | `sizes [(1, 1), (2, 5), (3, 53), (4, 977), (5, 27739)]` and `sha256 6d8fd8ec…eacc60` | the closure $`C_5`$, Computation 4A.2 (stored as `data/closure_C5.jsonl.gz`) |
| `.venv/bin/python code/closure_forbidden.py data/closure_C5.jsonl.gz /tmp/f.json` | `0`, `0`, `6`, `42` new minimal forbidden configurations for 2, 3, 4, 5 vertices | the 48 configurations of Computation 4A.4 |
| `.venv/bin/python code/rep5.py graph 0-1,0-4,0-7,1-2,2-3,2-5,3-7,4-5,5-6,6-7` | `NOT representable …` | Theorem F for `#65`, eager encoding |
| `.venv/bin/python code/rep5.py cegar 0-1,0-4,0-7,1-2,2-3,2-5,3-7,4-5,5-6,6-7` | `NOT representable (closure checked directly; …)` | Theorem F for `#65`, direct check against $`C_5`$ |
| `.venv/bin/python -W ignore code/special8_rep5.py` (about 15 s) | `80 pass, 0 fail` and `eager=False direct=False` for `#58`, `#65`, `#75`, `#80` | Theorem F(4) |
| `.venv/bin/python -W ignore code/special8_witness.py check data/special8_witnesses.json` | `80 stored embeddings verified, …; graphs without a witness: 4`, then the four graphs | Theorem F(4): the 80 lie in the class |
| `.venv/bin/python -W ignore code/rep5.py need65` (a few seconds) | `… indices [0, 1, 2, 3, 4, 5, 22, 23, 42, 43, 44, 45, 46, 47] …` twice and `both orders give the same set: True` | Remark 4A.11(1) |
| `.venv/bin/python code/closure_sound.py 0 20000` (about 7 minutes) | `outside the closure: 0` and `not seen in this run: 17` | consistency check of Lemma 4A.1 |
| `.venv/bin/python code/config_witness.py` | 17 lines with `OK` | the 17 configurations of $`C_4`$ not seen above, Computation 4A.2 |
| `.venv/bin/python -W ignore code/rules.py check 5 2000` | `0 violations` (three times), `0 hypothesis tuples with a repeated vertex`, `0 hypothesis tuples of rule T with a repeated vertex` and `0 configurations violate rule R, S or T` | cross-check of Lemmas 4A.6–4A.8 |
| `.venv/bin/python code/rules.py graph 0-1,0-4,0-7,1-2,2-3,2-5,3-7,4-5,5-6,6-7` | `NOT representable ((I0), (I2), rules R, S, T; host edges free)` | Corollary 4A.10: `#65` without the closure |
| `.venv/bin/python code/rules.py graph 0-5,0-7,1-2,1-7,2-3,2-5,3-6,3-7,4-5,4-7,5-6 RS` | `NOT representable ((I0), (I2), rules R, S; host edges free)` | Corollary 4A.10: `#58` needs only R and S |
| `.venv/bin/python -W ignore code/rules.py special8` (a few seconds) | `0 fail under R, S, T`; `#58`, `#75`, `#80` False and False; `#65` True, then False | Corollary 4A.10 |
| `.venv/bin/python code/rules.py compare` (about a second) | for `k=4`: `0` and `0` differences; for `k=5`: `60` with R, S and `54` with R, S, T, and `closure but not rules: 0` | Proposition 4A.9 |
| `.venv/bin/python code/rules.py need65` (about a minute) | `irredundant subset found greedily: 6 configurations; equal to the set removed by Rule T: True` | Remark 4A.11(1) |
| `.venv/bin/python -W ignore code/rules.py cycles 5 1000 9` (about 2 minutes) | `340590 cycles with exactly two sources, 0 with different source pointers` and `0 cycles whose sources all have different pointers` | Lemma 4A.12 and Remark 4A.13(3) |
| `.venv/bin/python -W ignore code/rules.py cycles 11 150 11` (about 1.5 minutes) | `36111 cycles with exactly two sources, 0 with different source pointers` and `0 cycles whose sources all have different pointers` | Remarks 4A.13(1) and (3) |
| `.venv/bin/python -W ignore code/rules.py orient8` (a few seconds) | `0 have no compatible orientation`; `#58: 0`, `#65: 20`, `#75: 0`, `#80: 8` | Remark 4A.13(2) |
| `.venv/bin/python -W ignore code/rules.py hand65` (under a second) | 44 lines, one per multitree orientation of `#65`, then `excluded by Rule T and increasing pointers: 24; by Rule R and (I2): 20; not excluded: 0; automorphism classes: 8` | Remark 4A.13(4): `#65` by hand |
| `.venv/bin/python code/forced_edges.py check data/sh9_forced_colourings.json` (under a second) | `33 stored colourings verified: …; the forced graph K has 19 vertices and 33 edges`, the edges of K, `#65 embeds in K by the stored map: True`, `L (11 vertices, 16 edges) is a subgraph of K: True` and L with integer labels | Theorem G(1): every 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ contains `#65` |
| `.venv/bin/python code/forced_edges.py find 9 /tmp/sh9.json` (under a second) | `Sh_2(9): 36 vertices, 84 edges; forced edges (Sh_2(N) - e is 3-colourable): 33; …` | recomputes the 33 colourings |
| `.venv/bin/python code/rules.py six` | six lines, each giving the arcs $`Z\to a`$, $`Z\to b`$, $`Z'\to b`$ and the reason ((I0) or Rule S), then `6 configurations with 4 vertices` | Theorem G(2): the 4-vertex conditions follow from Rules R and S |
| `.venv/bin/python -W ignore code/rep5.py graph 0-3,0-4,1-3,1-4,1-5,2-6,2-7,3-6,3-7,4-8,4-9,5-10,6-8,6-9,7-10,9-10 4` | `NOT representable (eager encoding of the forbidden configurations with at most 4 vertices)` | Theorem G(2) for the graph $`L`$ |
| `.venv/bin/python code/rules.py graph 0-3,0-4,1-3,1-4,1-5,2-6,2-7,3-6,3-7,4-8,4-9,5-10,6-8,6-9,7-10,9-10 RS` | `… NOT representable ((I0), (I2), rules R, S; host edges free)`; with `R` or `S` alone: `representable` | Theorem G(2), host-graph version |
| `.venv/bin/python -W ignore code/rep5.py shift 9 3 4` (about 4 minutes) | `UNSAT after 3205 colourings: no 4-chromatic subgraph of Sh_2(9) with minimum degree >= 3 has a representation satisfying the 4-vertex conditions` | Theorem G (Computation 4A.14) |
| `.venv/bin/python -W ignore code/rules.py shift 9 none` (under a minute) | `FOUND after 1033 colourings: 25 vertices, 56 edges`, the graph, and `verified independently: 3-colourable False, minimum degree 3, representation valid with (I0) and (I2) True, orientation a multitree (special) True` | without the 4-vertex conditions a special 4-chromatic subgraph of $`\mathrm{Sh}_2(9)`$ passes |
| `.venv/bin/python -W ignore code/rules.py shift 9 RS` (about 17 minutes) | `UNSAT after 3542 colourings: no 4-chromatic subgraph of Sh_2(9) with minimum degree >= 3 lies in a host graph with a representation satisfying (I0), (I2) and rules R, S` | Theorem G, second proof (without $`C_5`$) |
| `.venv/bin/python code/forced_edges.py avoid 10` (about 15 seconds) | `copies of #65 in Sh_2(10): 210`, `copies of #58 …: 0`, `copies of L …: 4280`, `FOUND after 6043 colourings: a 4-chromatic subgraph of Sh_2(10) with 38 vertices and 90 edges, …`, the edges, and `re-checked: subgraph of Sh_2(10) True, 3-colourable False, minimum degree 3, no copy of #65, #58 or L True` | Section 8: the short proof of Theorem G does not carry over to $`N=10`$ |
| `.venv/bin/python code/forced_edges.py verify data/sh10_4vertex_example.json` (under a second) | `re-checked: subgraph of Sh_2(10) True, 3-colourable False, minimum degree 3, …` and `contains a copy of #65: True, of #58: False, of L: False` | Section 8: the stored 34-vertex graph is a 4-chromatic subgraph of $`\mathrm{Sh}_2(10)`$ |
| `.venv/bin/python code/rep5.py checkrep data/sh10_4vertex_example.json 4` (under a second; no solver) | `34 vertices, 77 edges; representation valid True; (I0) True; (I2) True; sets of at most 4 vertices: 52955, not sub-realizable in C_5: 0` | Section 8: the 4-vertex conditions do not exclude every 4-chromatic subgraph of $`\mathrm{Sh}_2(10)`$ |
| `.venv/bin/python code/rep5.py checkrep data/sh10_4vertex_example.json 5` (a few seconds) | `… sets of at most 5 vertices: 331211, not sub-realizable in C_5: 89` | the same representation fails the 5-vertex conditions (`data/sh10_4vertex_checks.log` also shows that no representation passes them) |
| `.venv/bin/python code/rep5.py placecheck data/sh10_4vertex_example.json` (a few seconds) | `sets of 5 vertices with a placement of a 5-vertex forbidden configuration: 89; not sub-realizable in C_5: 89; the same sets: True` | control for `rep5.py lazyshift` |
| `.venv/bin/python -W ignore code/rep5.py lazyshift 9` (about 10 seconds) | `UNSAT after 12 iterations (…): no 4-chromatic subgraph of Sh_2(9) with minimum degree >= 3 has a 5-admissible representation` | control for `rep5.py lazyshift` |
| `.venv/bin/python -W ignore code/rep5.py lazyshift 10 6 1 4` (about 4 minutes) | `FOUND after 163 iterations: 32 vertices, 68 edges` (checks of the graph in `data/sh10_lazyshift_k4.log`) | Section 8: without the 5-vertex configurations a graph is found |
| `.venv/bin/python -W ignore code/rep5.py lazyshift 10` (about 30 minutes) | `UNSAT after 419 iterations (5653 colouring clauses, 14931 placement clauses): no 4-chromatic subgraph of Sh_2(10) with minimum degree >= 3 has a 5-admissible representation` | Theorem G(3), first search (Computation 4A.17) |
| `.venv/bin/python code/audit_cnf.py` (a few seconds) | `clauses in the header 368956; read 368956`, the counts of each kind, `FAILURES: none`; with `selftest`, the 4 appended invalid clauses are flagged | Theorem G(3): every clause of the final formula of the second search is valid |
| `.venv/bin/python code/resolve_cnf.py data/shift10_independent_k5.cnf.gz glucose4 minisat22 cadical195 maplechrono lingeling cadical153` (about 10 minutes) | `formula: 3856 variables, 368956 clauses` and six lines `… UNSAT in … s` | Theorem G(3): the final formula of the second search |
| `.venv/bin/python -W ignore code/rep5.py encodingcheck` (about 40 seconds) | `configurations of C_5 by (number of vertices, accepted): {(1, True): 1, (2, True): 5, (3, True): 53, (4, True): 977, (5, True): 27739}` and `forbidden configurations by (number of vertices, accepted): {(4, False): 6, (5, False): 42}` | Theorem G(3): the clauses of the first search are valid |
| `cd /tmp && /path/to/.venv/bin/python /path/to/code/independent/run_shift.py --N 10 --mode lazy --maxk 5 --mindeg 1 --tag sh10_k5` (about 30 minutes) | `UNSAT after 1396 iterations: 1395 colouring cuts, 60169 admissibility clauses; …` | Theorem G(3), second search (`code/independent/README.md`) |
| `.venv/bin/python code/rules.py shift 10 RS 6 1` (about 51 minutes, 3 GB of memory) | `UNSAT after 378 iterations: no 4-chromatic subgraph of Sh_2(10) with minimum degree >= 3 lies in a host graph with a representation satisfying (I0), (I2) and rules R, S` | Theorem G(3), third search: without $`C_5`$ |
| `.venv/bin/python code/rep5.py learntcheck data/shift10_independent_k5.learnt.jsonl.gz 10` (about a second) | `3-core of Sh_2(10): 39 vertices, 112 edges`, `1395 colouring cuts, invalid: 0; 60169 admissibility clauses (…), invalid: 0`, the patterns line with all counts `0`, and `its 48 patterns with 4 or 5 vertices are the 48 configurations of data/forbidden45.json: True` | Theorem G(3): every clause that the second search learned is valid |
| the same `run_shift.py` command with `--maxk 4 --tag sh10_k4` (about 2 minutes), then `.venv/bin/python code/rep5.py checkrep data/sh10_independent_k4_solution.json 4` | `FOUND after 996 iterations: \|E(F)\|=75, \|V(F)\|=35`; `checkrep`: `… sets of at most 4 vertices: 59535, not sub-realizable in C_5: 0` (with `5`: `384167`, `136`) | control for the second search (`data/sh10_independent_k4.log`) |
| `.venv/bin/python -W ignore code/rules.py line 2 300 45` (a few seconds) | all failure and violation counts `0`, `5-sets not exactly in C_5: 1004`, `5-sets not sub-realizable: 0`, `... with different source pointers: 0` | Proposition 4A.15 and Remark 4A.16 |
| `.venv/bin/python code/line_preimages.py` | `216 of them have a triangle` (#65), `136 of them have a triangle` (#58) | Remark 4A.11(2) |
| `.venv/bin/python code/verify_shift_r.py` (a few seconds) | `ok` after each of the three checks (log in `data/verify_shift_r.log`) | Theorem A′(1) and the facts used in Proposition A.2, on small cases |
| `.venv/bin/python code/line_cores.py levels 5 /tmp/L5.json` (a few seconds) | `88924 structures; new distinct non-bipartite 2-cores per level [0, 0, 0, 0, 0, 8] ; …` | Computation L.4, levels $`\le5`$ |
| `.venv/bin/python code/line_cores.py next 5 /tmp/L5.json /tmp/L6.json` (about 3 minutes) | `4479282 children of the level 5 structures; 304 new distinct non-bipartite 2-cores; …` | Computation L.4, level $`6`$ |
| `.venv/bin/python -W ignore code/verify_line_witness.py witnesses data/line_cores_L5.json data/line_cores_L6.json` (a few seconds) | `312 of 312 cores have a verified witness` | Computation L.4: the stored hosts |
| `.venv/bin/python code/verify_line_witness.py colour data/line_cores_L5.json data/line_cores_L6.json` | `312 of 312 cores are non-bipartite and 3-coloured` | Computation L.4: colourings |
| `.venv/bin/python code/line_cores.py levels 5 /tmp/B5.json bip` (a few seconds), then `.venv/bin/python code/line_cores.py next 5 /tmp/B5.json /tmp/B6.json bip` (about 4 minutes) | `88924 structures; new distinct bipartite 2-cores per level [0, 0, 0, 0, 1, 19] ; …` and `4479282 children of the level 5 structures; 417 new distinct bipartite 2-cores; …` | Computation L.4, the bipartite 2-cores |
| `.venv/bin/python -W ignore code/verify_line_witness.py witnesses data/line_cores_bip.json` and the same with `bipartite` | `437 of 437 cores have a verified witness` and `437 of 437 cores have minimum degree >= 2 and are 2-coloured` | Computation L.4: the stored hosts of the bipartite 2-cores |
| `.venv/bin/python -W ignore code/verify_line_witness.py cover 6 data/line_cores_L5.json data/line_cores_L6.json data/line_cores_bip.json all` (about 10 minutes) | `4568206 structures (levels <= 6 with repetitions at level 6 ); 252690 non-empty 2-cores met; 0 not covered` | Computation L.4: every non-empty 2-core of level $`\le6`$ has a verified witness (`data/line_cores.log`) |

The other scripts in `code/` are exploration tools; their outputs are in `data/` and are described in
`proof.md`, Section 7, and in `RESEARCH.md`.

## Reviews

Ten independent reviews and three independent re-implementations were done by fresh AI instances (Claude
Opus 5.5), not by human mathematicians. Each received the text and code it needed, not our conclusions or notes.
- Review 1 found one serious error, now fixed: Theorem A(1) needs $`2^{\aleph_0}<2^{\aleph_1}`$ in the
  ground model.
- Review 2 found no fatal error, confirmed the proofs and reproduced the computations. It refuted a
  conjecture of the earlier version with an explicit graph, and raised fifteen minor points, all handled.
- Review 3 found Lemma C.5 correct, with touch-ups that were applied.
- Review 4 (Section 4A and Theorem F) found no mathematical error and raised 13 minor points, all handled.
- Review 5 (Rule T, Lemma 4A.12 and the hand proof for `#58`) found no serious issue. One empirical sentence
  was false as a general statement and has been corrected.
- Review 6 (Theorem G) found no mathematical error. On its own it found the short proof of Theorem G through
  `#65`, and it suggested deriving the 4-vertex conditions from Rules R and S; both are now in the text.
- Review 7 (Proposition 4A.15 and the case $`N=10`$) found the proposition and the $`N=10`$ paragraph correct, and
  one error in Remark 4A.16: the script did not use the representation that the proposition then described.
  The hypothesis of the proposition was relaxed so that the script's representation is a case of it, and
  the remark now reports what happens with the other choice.
- Review 8 (Theorem G for $`\mathrm{Sh}_2(10)`$) found no error that affects the result. It reproduced our
  search line by line and audited every clause of the second search's final formula; its audit
  (`code/audit_cnf.py`) and an exhaustive test of our encoding (`rep5.py encodingcheck`) are now in the
  repository. It also found a placeholder left in the text and asked for some wording to be made precise.
- Review 9 (Theorem A′, Proposition A.2, Lemmas L.1–L.3 and Computation L.4) found no mathematical error and
  reproduced Computation L.4 with its own code. It asked for clearer labels, a correct account of how the
  witnesses were found, and witnesses for the bipartite 2-cores too, so that the computation needs no cited
  fact; all done.
- Review 10 (the opening of Section 8, which says why neither half of #62 is settled) found it accurate in
  essence, with every cross-reference right. It flagged one overstatement about which conditions
  Proposition 4A.15 covers, a heuristic stated too strongly, and points of precision; all handled.
- A re-implementation of the closure $`C_5`$ from the definitions gave the same sets with four methods.
- A re-implementation of the search behind Theorem G, with its own encoding and three SAT solvers, confirmed
  it and found the 33 forced edges that give the short proof. Its code, in `code/independent/`, is the second
  search behind Theorem G(3).
- A re-implementation of Computation L.4 from the definitions (`code/independent_L4/`) gave the same
  structures, the same non-bipartite 2-cores and coverage, and confirmed all their witnesses.

Each review, and what was done about each point, is in [`notes/`](notes/).

## How this was made

The literature search, the proofs, the code and the computations were done by Claude Opus 5.5
(Anthropic), working in Claude Code, at the request of Juan Rusakiewicz Serna, who is responsible for the
submission. Formalisation in Lean was not attempted: nothing here settles `erdos_62` of Formal Conjectures,
and formalising Theorems F and G would mean formalising the Komjáth–Shelah classes and checking the SAT
certificates.

## References

The main sources: Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225
(arXiv math/9402213); Hajnal–Komjáth, Combinatorica 4 (1984) 47–52; Erdős, Contemp. Math. 65 (1987)
223–228. Full list in `proof.md`.
