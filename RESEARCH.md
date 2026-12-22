# Erdős #62 — research log

> This file is part of the earlier report. The [new paper](62.pdf) answers the mixed shift questions for the 0110 class at every finite order. See the [current overview](README.md) for the new results and Lean proofs.

Problem (erdosproblems.com/62): if G1, G2 have chromatic number aleph_1, must they have a
common subgraph (isomorphic copy, not necessarily induced) of chromatic number 4 (or even aleph_0)?

Outcome so far: **partial results** (see `proof.md`). The problem is not settled.

## 2026-12-21 — status check (start)

- erdosproblems.com/62 (accessed 2026-12-21): 0 comments, 0 proof claims, 0 proof expositions,
  nobody "currently working on", page last edited 23 January 2026.
- erdosproblemaday.com/report/62 (site's own attempt, July 2026): PARTIAL — common 4-chromatic graph
  for every pair of finite-order shift graphs (via Sh_R(n) ⊆ Sh_r(C(n,R-r+1))), thresholds 4, 9, 21, 85, 8574.
- Formal Conjectures `62.lean`: `erdos_62` (χ = 4), variants `aleph0`, `finite_collection`,
  `finite_collection_aleph0`, `large_girth` (all `research open`; the `large_girth` variant has since been
  disproved in Lean by others, see below).

## Primary sources read

- [Er87] p. 224, Problem 4 (verbatim): "Is it true that if G1 and G2 are ℵ1-chromatic graphs then they
  have a common 4-chromatic subgraph? Perhaps they have a common ℵ0-chromatic subgraph as well. On the
  other hand we can not at present exclude the possibility that there are ℵ0 graphs Gn, n < ω such that
  Gn has chromatic number ℵ1 and no two of them have a common 4-chromatic subgraph. It seems more likely
  that any finite set of ℵ1-chromatic graphs have a common 4-chromatic (ℵ0-chromatic?) subgraph.
  Probably every ℵ1-chromatic graph contains all 4-chromatic subgraphs all circuits of which are of
  length > n_G. An old result of Hajnal, Shelah and myself shows this for three-chromatic graphs."
- [KS96] Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225 (published text and
  arXiv math/9402213): definition of K^{n,e} p. 218; Theorem 1 p. 218; Lemma 7 p. 223; Theorem 2 p. 223;
  Lemma 8 pp. 223–224; Theorem 3 p. 224 (proof only sketched).
- [HK84] Hajnal–Komjáth, Combinatorica 4 (1984) 47–52: special graphs (p. 49), Theorem 2 (CH: special
  ℵ1-chromatic graph), Theorem 4 (ZFC: special graph of size 2^ℵ0 and chromatic number ℵ1), the Ramsey
  argument against shift graphs (p. 51), and their conjecture on obligatory families (p. 48).
- [Er85] Erdős, *Problems and results on chromatic numbers in finite and infinite graphs* (Wiley 1985):
  Hajnal's product theorem (p. 201), Galvin's observation on ℵ1-chromatic subgraphs (p. 203).
- [K11] Komjáth's survey (2011): #62 stated as open (p. 1449); Erdős–Hajnal: uncountably chromatic graphs
  contain all finite bipartite graphs (p. 1449), and K_{n,ℵ1} in every graph of uncountable colouring number
  (p. 1448).
- [K13] Komjáth, *Erdős's work on infinite graphs* (2013), p. 8: #62 stated as an open conjecture ("Any two
  uncountably chromatic graphs have a common 4-chromatic subgraph"). Komjáth's phrase "a question we do not
  even have a reasonable guess about" refers to *which* 4-chromatic subgraphs must occur, not to #62 itself
  (corrected after review 2). p. 10: Galvin's observation.

## Key literature found

- KS96: countably many classes K^{n,e} of finite ordered structures. Thm 1: if λ^ℵ0 = λ, every graph with
  |G| = χ(G) = λ+ contains all of some K^{n,e}. Thm 2: if λ^{<λ} = λ (includes λ = ω), a λ+-c.c. forcing
  adds a λ+-chromatic graph of size λ+ all of whose finite subgraphs lie in K^{n,e}.
- Komjáth–Shelah 2005 (math/0212064): consistently, ℵ1-chromatic graphs with arbitrarily slow growth of the
  chromatic numbers of finite subgraphs; this is why the structure theorem excludes ω1.
- Lambie-Hanson 2020: ZFC graph, |G| = 2^ℵ1, χ(G) = ℵ1, with prescribed slow growth.
- Hajnal–Komjáth 1984 disproved the Erdős–Hajnal–Shelah conjecture (every uncountably chromatic graph
  contains all finite subgraphs of some shift graph).
- Harner–Entringer 1972, Poljak–Rödl 1981: arc-chromatic number; χ(D) ≤ 2^{χ(L(D))}.

## Work done (2026-12-21)

1. **Theorem A (finite shadow).** If two KS classes share no 4-chromatic member, ¬#62 holds in a ccc
   product extension of any model; if a class shares no 4-chromatic member with Age(Sh_2(ω)), ¬#62 holds in
   a ccc extension of any model of 2^ℵ0 < 2^ℵ1. Conversely Q* gives the analogue of #62 at λ+ with
   λ^ℵ0 = λ (λ+ ≥ ℵ2).
2. **Theorem B.** Explicit iteration Z_k in K^{2,0101} with Sh_2(k+1) as an induced subgraph
   (`verify_shift_0101.py`, k ≤ 12).
3. **Theorem C.** Nested patterns give special graphs (multitree orientation, Lemma C.1); out-neighbour
   intervals are disjoint (Lemma C.4); Sh_2(N) is special iff N ≤ 8 (Lemma C.2′; `sh2_orientation_witness.py`).
   So Sh_2(9) lies in no nested class.
4. **Proposition D.** Products Γ × K_ℵ1 share subgraphs of every chromatic number ≤ ℵ0 (Hajnal's product
   theorem).
5. **Proposition E** (from review 1): sequential classes contain all finite graphs; other classes are
   triangle-free. Hence for n ≤ 2 only the pair (0101, 0110) is non-trivial, and it follows from
   Q*_{k,Sh}(2,0110).
6. **Graph A** (7 vertices, edges 01 03 06 12 14 23 35 45 46): in G^{2,0110} (`data/witness_A_in_0110.json`),
   not in Age(Sh_2(ω)) (`witness_special.py shift … 14`, and the exact criterion `shift_age.py`).
7. **Small special graphs** (`special_small.py`, seed 1): all 18 connected non-bipartite special graphs
   with ≤ 7 vertices occur in K^{2,0110} and in K^{3,011100}; in K^{2,0101} two were not found (A and a
   supergraph); in K^{3,011010} (and 010110) only C_7 was found, no 5-cycle.
8. **Exploration that did not lead anywhere (kept for the record).**
   - Forbidden 4-vertex configurations of K^{2,0110} (`forbidden_*.py`): 19 never occur in 3 × 60 000
     random deep structures; not explained.
   - Line-digraph closure test (`line_closure.py`): too slow, inconclusive.
   - Periodic amalgamation rules for 0110 stay 3-colourable up to ~290 vertices.
   - Random search for Sh_2(6) inside K^{2,0110} (`random_shift_search.py`): stopped by its 1-hour time limit
     before completing 500 trials (the networkx subgraph test became too slow on large structures). No
     conclusion either way; `data/random_sh2_6_in_0110.log` only has the start line.

9. **Special graphs on 8 vertices** (`special8.py`, after switching to the exact matcher `fastmatch.py`,
   which agrees with networkx VF2 on 2 009 random instances). There are 85 connected, non-bipartite,
   triangle-free graphs on 8 vertices; 84 are special (the exception is the Wagner graph). Three runs on
   K^{2,0110} (100 000 random structures with at most 90 vertices; 100 000 with at most 200; 30 000 with at
   most 400; logs `data/special8_0110_seed*_maxv*.log`) found the same 80 graphs, and the same four graphs
   were never found: #58, #65, #75, #80 (#75 contains #58 and #80 contains #65). #65 is C_8 plus two
   crossing antipodal chords, a subgraph of the Wagner graph and of Sh_2(6). **Heuristic evidence that
   Conjecture N2 is false**: the nested class seems to be a proper subclass of the special graphs, and to
   miss a special member of Age(Sh_2(ω)). The first runs, with networkx VF2 and maxv 80, were too slow and
   were stopped (56 of 84 after 100 samples). Two more runs with other proportions of the two operations
   (30 000 structures each, at most 300 vertices, one-edge probability 0.2–0.4 and 0.85–0.95) missed the same
   four, so about 290 000 random structures in all.
   Attempts to prove that #58 or #65 is not in the class: the necessary conditions tried so far are all
   satisfied by the four graphs: nest-representability (item 10); the same plus "two vertices with two
   common out-neighbours have the same pointer" (true in the class by an easy induction; now Rule S,
   proof.md Lemma 4A.7);
   and a graph-level "splitting" condition from a structure of least level (`split_nc.py`). Configuration-
   level invariants (item 8) would be needed.
10. **Lemma C.5 (proved, added after review 2 was commissioned; checked by review 3).** Lemmas C.1 and C.4 give a
   "nest representation" (strictly nested intervals along arcs, disjoint intervals for out-neighbours);
   this class is closed under line digraphs, so these invariants alone cannot refute Q*_{4,Sh}(2,0110).
   All 84 special 8-vertex graphs are nest-representable (`interval_rep.py check8`), so the four graphs of
   item 9 are not explained by C.1 and C.4. Conjecture L (closure of G^{2,0110} under line digraphs) is
   weaker than N2 and still implies Q*_{k,Sh}(2,0110) for all k.
11. **Conjecture C2 refuted (review 2).** The graph B (10 vertices, edges 01 02 04 15 17 23 29 34 36 38 56 58
   67 78 79) lies in G^{2,0101} (reviewer's witness, `data/witness_B_in_0101.json`, a structure of level 5
   with 12 vertices) and is not in Age(Sh_2(ω)) (`witness_special.py shift … 11` and `shift_age.py`; for a
   connected graph with n vertices, Sh_2(n+1) suffices). So G^{2,0101} ⊋ Age(Sh_2(ω)). We found that B also
   lies in G^{2,0110} (`data/witness_B_in_0110.json`, 10 operations, 378 vertices). Consequence: the two
   non-sequential classes with n = 2 share graphs outside Age(Sh_2(ω)), so Q*_4(0101,0110) is the first open
   case of Q* and might hold even if Q*_{4,Sh}(2,0110) fails.

12. **Theorem F (after publication of the first version, same day).** Exploration first: random 0110
   structures are 3-colourable (9000 samples, `chi4_search.py`); Zykov graphs are not subgraphs of small shift
   graphs (`zykov_shift.py`: Z_4, 18 vertices, not in Sh_2(19)). With nest-representability alone, Sh_2(9)
   has 4-chromatic subgraphs (28 vertices, found by SAT in seconds), as Lemma C.5 predicts.
   Then 4-vertex configurations. Sampling (5 seeds x 200 000 structures, up to 70 vertices) gave 970
   distinct 4-vertex configurations and ten "minimal never seen" ones. A SAT search assuming all ten were
   forbidden said that no 4-chromatic subgraph of Sh_2(9) fits. **That was wrong:** hunts in larger
   structures (up to 400 vertices) found five of the ten, so the sample was too shallow. Lesson: sampling
   is not evidence that a configuration is forbidden.
   The rigorous replacement is the closure C_k (proof.md, Definition 4A.0, Lemma 4A.1): an
   over-approximation of all k-vertex configurations, closed under restriction, both amalgamations, and
   one-edge amalgamation at a "phantom" vertex. The phantom rule is needed because the amalgamation vertex
   need not be among the k tracked vertices; it is used only at the maximal size k. C_3 equals the 53
   sampled 3-vertex configurations. C_4 has 977 four-vertex configurations, 970 of them sampled and six more
   witnessed (`config_witness.py`). C_5 has 27 739 five-vertex ones (512 s with 6 processes).
   Minimal forbidden configurations beyond Lemmas C.1 and C.4: 6 with 4 vertices and 42 with 5 vertices
   (`closure_forbidden.py`). With them, #58, #65, #75 and #80 have no admissible representation, and all 80
   other special 8-vertex graphs have one (`rep5.py`, `special8_rep5.py`). This proves Theorem F and refutes
   Conjecture N2. #65 is a subgraph of Sh_2(6), so the nested class omits special subgraphs of the shift
   graph. #58 already fails at 4 vertices; #65 needs 5.
   Rules proved by hand. On 4 vertices the closure is described exactly by (I0), (I2) and two rules with
   inductive proofs (proof.md, Lemmas 4A.6 and 4A.7, Proposition 4A.9): Rule R, a transfer of arcs between
   two vertices with a common out-neighbour, and Rule S, the "easy induction" of item 9. With a small SAT
   check over all possible host edges they exclude #58, #75 and #80 without C_5, but not #65. To see what
   #65 needs, we forbade the 60 five-vertex configurations that these rules allow and C_5 excludes, and
   extracted an irredundant subset (`rules.py need65`): six configurations, all 5-cycles of one shape. They
   are exactly the configurations that violate Rule T (Lemma 4A.8: arcs Z->a, Z->b, Z'->a, Z'->m, m->b force
   p(Z) = p(Z')), which has the same kind of inductive proof; one case uses Rule S. With R, S and T, #65 is
   excluded without C_5 (Corollary 4A.10). The other 54 five-vertex exclusions are not explained by rules.
   Lesson: an irredundant subset of the configurations the closure excludes points to the next rule.
   Rules S and T say that in a 4-cycle and in a 5-cycle the two sources share their pointer. Random
   structures suggested the same for every cycle with exactly two sources (340 590 cycles of length <= 9, no
   exception), and the same induction, plus a fact about multitrees, proves it (Lemma 4A.12). Its cases of
   length 4 and 5 exclude #58 by hand: #58 is the union of three 4-cycles, so it has only four multitree
   orientations, and each forces equal pointers at both ends of an arc (Remark 4A.13(2)). For cycles with
   three to five sources, never all the sources had different pointers (about 30 million cycles in
   `data/rules_cycles.log` and `data/rules_cycles_L11.log`, lengths up to 11); this is
   left as a conjecture (Remark 4A.13(3)).
   Of the 17 four-vertex configurations of C_4 not seen in the 20 000-structure run, 16 were realized
   exactly by explicit structures; for the last one only a version with one extra edge was found (a hunt
   over 18 000 random structures with up to 70 vertices did not find it exactly).
   #65 is not a subgraph of any L(D) with D triangle-free (`line_preimages.py`), so Conjecture L is
   untouched. [heuristic] A probe in that direction (`line_probe.py 2 1500 150 60`, `data/line_probe.log`):
   for 1500 random structures H, the 189 non-bipartite components of L(D_H) with at most 60 vertices all
   have 5-admissible representations, consistent with Conjecture L (a failure would have refuted it).
   Open at that point: whether the 5-vertex test excludes all 4-chromatic subgraphs of Sh_2(9)
   (`rep5.py shift 9 3`, CEGAR over 3-colourings). Answered in item 13.

13. **Theorem G and a third proof for #65 (after review 4, same day).**
   - The search `rep5.py shift 9 3` (5-vertex test, all 48 configurations), started before review 4 in an
     equivalent scratch copy, ended UNSAT after 8 330 colourings (82 minutes): no 4-chromatic subgraph of
     Sh_2(9) passes. We then tried the 4-vertex conditions alone, i.e. only the six 4-vertex configurations
     derived from C_4 (`rep5.py shift 9 3 4`): UNSAT as well, after 3 205 colourings, in 4 minutes. This is
     Theorem G (proof.md, Section 4A).
   - Why this is not the old mistake of item 12. There, ten 4-vertex configurations taken from sampling were
     assumed forbidden, and five of them later turned out to occur. Now the six configurations come from the
     closure, which over-approximates every structure (Lemma 4A.1). Earlier runs with weaker lists found
     4-chromatic subgraphs: with five of the six configurations (all but
     (8,((2,3),(4,5),(0,6),(1,7)),((0,2),(1,2),(1,3)))), a 30-vertex one; with (I0) and (I2) alone, a 25-vertex
     one (`rules.py shift 9 none`, re-checked by independent code: not 3-colourable, valid representation,
     special). So the decisive condition is that sixth configuration. Rules R and S exclude it together.
     Call its vertices v0, …, v3 in the order of their points: then v2→v0, v2→v1, v3→v1 and
     p(v2) < p(v3) < v0 < p(v1), so Rule R would force the arc v3→v0, and then v2 and v3 would have two
     common out-neighbours with different pointers, against Rule S.
   - Second proof of Theorem G, without the closure: `rules.py shift 9 RS` (host edges free; only (I0), (I2)
     and Rules R and S) is UNSAT after 3 542 colourings, in 17 minutes (`data/shift9_rules_RS.log`). This was
     expected: by Proposition 4A.9 a solution of this search would give one of the first search. But it uses
     only Lemmas C.1, C.4, 4A.6 and 4A.7, all proved by hand, and not C_5.
   - #65 by hand, up to an enumeration (proof.md, Remark 4A.13(4); `rules.py hand65`). #65 has 44 multitree
     orientations in 8 classes under its 8 automorphisms. Rule T on the four 5-cycles kills 24 of them (equal
     pointers at the ends of an arc). Each of the other 20 has a vertex Z with out-neighbours a, b and two
     vertices with Z's pointer, one pointing to a and one to b; whichever of J(a), J(b) comes first, Rule R
     forces an arc that creates a second directed path. The full Lemma 4A.12 adds nothing here: with it,
     exactly the same 20 orientations survive.
   - Review 4 (notes/independent_review_4.md): no mathematical error, 13 minor points, all handled; among
     them stored witnesses for the 80 graphs of Theorem F(4) (`special8_witness.py`) and explicit multitree
     orientations for #58 and #65 (Theorem F(2) is now proved by hand).

14. **The short proof of Theorem G, and what it does not show (same day).**
   - The independent verification of the Sh_2(9) search (notes/independent_verification_sh9.md) confirmed
     Theorem G with its own encoding, and noticed that its shortened colouring cuts became single edges.
     These are the 33 edges e with Sh_2(9) − e 3-colourable, which lie in every 4-chromatic subgraph. They
     form a graph K with 19 vertices that contains #65. So Theorem G is a corollary of Theorem F plus 33
     colourings. We reproduced this (`forced_edges.py`, stored colourings), and review 6 found the same fact
     independently with two SAT searches. K also contains an 11-vertex graph L that the 4-vertex conditions
     exclude; review 6 observed that each of the six 4-vertex configurations violates Rule R with (I0) or
     with Rule S (`rules.py six`), so this part needs no C_5 either.
   - N = 9 is special: no edge of Sh_2(10) is forced (`forced_edges.py find 10 OUT.json`), and Sh_2(10) has a
     4-chromatic subgraph (38 vertices) with no copy of #65, #58 or L (`forced_edges.py avoid 10`).
     Review 6's own search found a 4-chromatic subgraph of Sh_2(10) with 34 vertices and a representation
     that passes the 4-vertex conditions; it is stored with its representation in
     data/sh10_4vertex_example.json and checked without a solver (`rep5.py checkrep ... 4`). So for the
     4-vertex conditions the least N is exactly 10. That graph contains #65, has no 5-admissible
     representation and none satisfying Rules R and S with a host graph (data/sh10_4vertex_checks.log).
     Whether the 5-vertex conditions, or Rules R and S, exclude every 4-chromatic subgraph of Sh_2(10) is not
     decided. (Decided later the same day: item 15.)
   - A limit of the method (proof.md, Proposition 4A.15). Giving the vertex (a,b) of a line digraph L(D) the
     pointer of b and a point just right of b's point yields a representation that satisfies (I0), (I2) and
     Rules R, S and T: in a line digraph, two vertices with a common out-neighbour are arcs into the same
     vertex, so they get the same pointer, and the conclusion of Rule R is automatic. By Proposition 4A.9 the
     4-vertex conditions then hold, so, as in Lemma C.5(3), some 4-chromatic subgraph of some Sh_2(N) passes
     them. With the pointers of H (intervals [h_1(v), v]), the line digraphs of 1300 random structures also
     passed the whole 5-vertex test (`rules.py line`, Remark 4A.16); review 7 found that with all endpoints
     distinct they do not. So the negative route of item 12 cannot be completed by the local conditions
     proved here, and Theorem G says nothing about large N. This agrees with Conjecture L, which would close
     that route.
   - Reviews 5 and 6 (notes/independent_review_5.md, notes/independent_review_6.md): no mathematical error.
     Review 5 found one empirical sentence of Remark 4A.13(3) false in general (cycles with five sources and
     four distinct pointers exist); it is corrected.

15. **Theorem G(3): Sh_2(10) (same day).**
   - The 5-vertex conditions exclude every 4-chromatic subgraph of Sh_2(10) (proof.md, Theorem G(3) and
     Computation 4A.17). The code of the independent verification (`code/independent/run_shift.py --N 10
     --mode lazy --maxk 5`) found it first: UNSAT after 1396 iterations, in 28 minutes. Its final formula is
     UNSAT for four more solvers (`code/resolve_cnf.py`). Our `rep5.py lazyshift 10` confirmed it with its own
     encoding: UNSAT after 419 iterations, in 32 minutes (`data/sh10_lazyshift.log`). It adds the 5-vertex
     configurations lazily and, for each 3-colourable candidate, several strong colouring clauses: the SAT
     colouring and 6 random ones, each improved by local search to few monochromatic edges of Sh_2(10), and
     their images under (a,b) -> (9-b, 9-a). A run with another seed and 12 colourings per iteration was
     stopped when the first one finished.
   - `rep5.py learntcheck` re-checks with our code every clause that the independent search learned (1395
     colouring cuts, 60 169 admissibility clauses) and the patterns it adds from the start. The 48 patterns
     with 4 or 5 vertices that it derived from C_5 are exactly our list `data/forbidden45.json`.
   - Review 8 (notes/independent_review_8.md): correct, with minor issues. It reproduced `rep5.py lazyshift
     10` line by line and wrote two checks now in the repository: `code/audit_cnf.py`, which checks all
     368 956 clauses of the final formula of the independent search semantically, and the exhaustive test
     `rep5.py encodingcheck` of our encoding. With them, the independent search rests only on C_5, the audit
     and the solvers (six of them now).
   - Controls: with the 5-vertex conditions left out, both codes find a 4-chromatic subgraph of Sh_2(10) that
     passes the 4-vertex conditions (32 and 35 vertices), and both graphs are re-checked without a solver.
   - Earlier attempts at the same questions were too slow: Rules R and S with one colouring clause per
     iteration (1.4 s per colouring), and the same with 944 clauses added in advance, one for each minimal
     set of 2 or 3 edges whose removal leaves Sh_2(10) 3-colourable (10 s per iteration). What helped was
     adding several strong colouring clauses per iteration.
   - Rules R and S alone, in the host-graph version and without C_5, also exclude every 4-chromatic subgraph
     of Sh_2(10): `rules.py shift 10 RS 6 1` is UNSAT after 378 iterations, in 51 minutes (`data/shift10_rules_RS.log`).
     A first run of the same search, from a scratch script with its own random sequence, had ended UNSAT
     after 378 iterations, in 49 minutes. So for N = 10 the host-graph rules suffice while the 4-vertex
     conditions on the subgraph alone do not; by Proposition 4A.15 they no longer suffice for some larger N.
   - Theorem G now covers N <= 10. It still says nothing about large N (Proposition 4A.15). For N = 11 see
     item 18.

16. **Theorem A′ and Proposition A.2 (second session, 2026-12-21).**
   - Sh_{r+1}(ω) embeds in Sh_r(ω) by (a_1..a_{r+1}) -> (f(a_1,a_2), ..., f(a_r,a_{r+1})) with f(a,b) = b^2 + a.
     So "no 4-chromatic member of G^{n,e} ∩ Age(Sh_r(ω))" gets weaker as r grows.
   - Erdős–Hajnal for r-tuples, proved here through line digraphs: χ(Sh_r(κ)) <= μ iff |κ| <= exp_{r-1}(μ)
     (μ infinite), because Sh_r is the line digraph of Sh_{r-1} and χ(L(D)) <= μ iff χ(D) <= 2^μ. Under GCH,
     χ(Sh_r(ℵ_r)) = ℵ1, and the KS forcing (ccc, size ℵ1) preserves GCH. This gives Theorem A′: the first
     part of Theorem A with Sh_r(ℵ_r) in place of Sh_2((2^ℵ0)^+).
   - Proposition A.2: if the oriented graphs D_H of a class are closed under line digraphs, then
     L^{r-1}(D_H) ⊆ Sh_r(N) for an H of huge chromatic number gives k-chromatic members of every
     G^{n,e} ∩ Age(Sh_r(ω)). So for (2,0110) the digraph form of Conjecture L would rule out Theorem A′ for
     every r, not only r = 2.
   - `code/verify_shift_r.py` checks the embedding, L^{r-1}(D) ⊆ Sh_r(N) and χ(D) <= 2^χ(L(D)) on small
     cases (`data/verify_shift_r.log`).
17. **Conjecture L for structures of level <= 6 (same session).**
   - Two closure lemmas, proved: G^{n,e} is closed under adding a vertex of degree one (one-edge
     amalgamation at its neighbour, Lemma L.1), and G^{2,0110} is closed under disjoint unions (Lemma L.2:
     carry a "free tail" through the construction of the first structure, then replay the construction of
     the second one on it). This reduces membership to the 2-cores of the components with a cycle
     (Corollary L.3(1)), and with the cited bipartite case to those of the non-bipartite components
     (Corollary L.3(2)).
   - `code/line_cores.py`: for every H of level <= 4 the line digraph L(D_H) is bipartite; level 5 gives 8
     distinct non-bipartite 2-cores (9 to 17 vertices); level 6 (4 479 282 children of the level-5
     structures, streamed) gives 304 more, with 11 to 36 vertices, all 3-colourable. The levels <= 5 hold
     88 924 structures counted level by level, 88 303 distinct (the levels overlap; found by the independent
     verification).
   - All 312 were found in random structures of K^{2,0110}. Plain backtracking with a step budget found
     about 270; the budget was the bottleneck (about a third of the tests ran out of steps), so a SAT
     fallback (pysat, CaDiCaL, about 0.1 s per test) was added. Dense hosts (one-edge probability 0.95) and
     small hosts (40 to 400 vertices) found the last ones; the hardest needed about 35 000 hosts. Before
     that, the 9 hardest were checked against the local conditions in scratch runs (not logged, so not
     claimed in proof.md): all have 5-admissible representations and pass Rules R, S, T with a host graph,
     so nothing local excluded them. Targeted hosts (all descendants of depth 2 of the source structure)
     found none of the 9.
   - The search is not reproducible as one run: 280 of the level-6 witnesses come from a scratch
     predecessor of `line_cores.py realize` (same host generator and matcher, no SAT fallback, no seed stored),
     the other 24 from `line_cores.py realize` itself, over about 50 000 random hosts in all. The stored
     witnesses are what is checked.
   - `code/verify_line_witness.py` (written separately, but it shares `kne.py`) rebuilds all 312 hosts from their stored
     constructions (at most 26 operations) and checks the embeddings, checks 3-colourings, and recomputes
     the 2-cores of all structures of level <= 6 to check that each one has a verified witness: 4 568 206
     structures with repetitions, 5 404 non-bipartite 2-cores met, 0 not covered (`data/line_cores.log`).
   - An independent re-implementation (`code/independent_L4/`, `notes/independent_verification_L4.md`) and
     review 9 (`notes/independent_review_9.md`, no mathematical error) reproduced all of this with their own
     code. Review 9 counted 437 classes of non-empty bipartite 2-cores, which L.4 then covered only through
     the cited bipartite fact. Following its suggestion, `line_cores.py ... bip` lists them (20 up to level
     5, 417 more at level 6, the same 437) and `realize` found hosts for all of them in a few minutes (4 runs,
     seeds 101 to 104, at most 718 hosts; the level-5 ones with seed 1). They are in
     `data/line_cores_bip.json`, checked by `verify_line_witness.py witnesses` and `bipartite`, and by
     `code/independent_L4/extra_bip_witnesses.py` with the verifier's operations. `cover 6 ... all` checks
     that every non-empty 2-core of level <= 6 has a verified witness, so L.4 needs only Corollary L.3(1).
   - Scratch exploration that did not lead anywhere: a direct inductive proof of Conjecture L fails at the
     one-edge step, because the new arc of L(D_{H*_yH}) is adjacent to the in-arcs of y in copy 0 and to the
     out-arcs of y in copy 1, while one amalgamation creates only one edge between its copies and a shared
     vertex adjacent to both sets would create a triangle. Pure one-edge iterations at a fixed rule give
     trees. Level-5 cores need hosts of level 4 to 6.
18. **N = 11 (same session): undecided.**
   - Both searches that settled N = 10 were run for Sh_2(11), in parallel: `rep5.py lazyshift 11` (24 692
     variables, 2 748 740 clauses, 6 random colourings per iteration, seed 1) and the independent
     `run_shift.py --N 11 --mode lazy --maxk 5` (3-core: 49 vertices, 157 edges).
   - After about two hours neither had finished: the first had reached 1500 iterations (20 965 colouring
     clauses, 70 791 placement clauses), the second 2050 iterations (127 476 admissibility clauses), and both
     were still producing new candidates. For comparison, N = 10 took 419 and 1396 iterations, in
     about 30 minutes each.
   - Both processes then stopped within the same two minutes without an error message. The system log shows
     no memory kill, and no subagent of this session was running at the time. The cause was not identified;
     other sessions share the machine. They were not restarted: at the rate seen, a run would need many more
     hours with no guarantee of an end. Logs: `data/sh11_lazyshift_stopped.log`,
     `data/sh11_independent_k5_stopped.log`.
   - So Theorem G stays at N <= 10, and whether the 5-vertex conditions exclude every 4-chromatic subgraph of
     Sh_2(11) is open. By Remark 4A.16 (random tests, so heuristic) they probably fail for some larger N.
19. **Lean: not attempted (decision).** The plan reserved a Lean formalisation for a ZFC theorem that settles
    `erdos_62`. Nothing here does. Theorems F and G are ZFC theorems, but about the Komjáth–Shelah classes;
    formalising them would mean formalising the two amalgamations, the closure C_5 and the SAT certificates,
    far beyond the time available, and it would not touch the statement of `erdos_62`.
20. **Neither half of #62 is settled (recorded at the start of proof.md Section 8).** The brief asked, in
    case of a model-based "no", to settle the other half or to justify completeness. There is no
    model-based "no" here: no finite statement of Theorems A and A′ is known to fail, and Proposition 4A.15
    and Computation L.4 weakly suggest that the n = 2 route fails. Nor is there a "yes": a ZFC proof would give ZFC
    proofs of Q* and of every Q*_{4,Sh_r}(n,e); Erdős's large-girth prediction (Er87 p. 224), which would
    give it, has been reported disproved (above, unchecked); and Lambie-Hanson's ZFC Theorem A (Adv. Math.
    369, 2020; `sources/arxiv_1902.08177.pdf` p. 2) rules out a uniform bound on the size of the common
    subgraph. So the brief's fallback applies: the result is partial. Checked by review 10.

## Status checks before submission (2026-12-21, first check)

- erdosproblems.com/62: Comments (0), Proof claims (0), Proof expositions (0), Currently working on:
  None; last edited 23 January 2026.
- erdosproblemaday.com/problem/62: OPEN, one attempt (the site's own PARTIAL report above). /submissions:
  "581 received · 200 published"; none of the published ones is #62.
- mathmining.xyz: no entry for problem 62 in the embedded data.
- GitHub: `vibemathing/problem-um-ep-62-erd-s-problem-62-2bab8763` is an empty scaffold (no results, two
  commits of 2026-09-06). `Presencis-com/erdos-62-large-girth-disproof` (2026-12-17/20) is a Lean disproof of
  the `large_girth` variant only (Erdős's 1987 large-girth prediction), not of #62. The same disproof was
  merged on 2026-12-18 as pull request 2 of
  `lean4human/L4H-20261216-021734-DBF6-FiniteFourChromaticSubgraphsOfLargeGirth` (local snapshot, not
  committed: `sources/txt/lean4human_large_girth_PR2_snapshot_2026-12-21.txt`). We did not check it.

Later checks the same day, after the reviews and just before publishing, gave the same picture:
erdosproblems.com/62 still shows Comments (0), Proof claims (0), Proof expositions (0), Currently working on
None, last edited 23 January 2026; erdosproblemaday.com/problem/62 still shows OPEN · 1 attempt; the
submissions page reported "593 received · 200 published" and then "598 received · 200 published", with no
published submission on #62; mathmining.xyz still has only the title and topic of problem 62.

Fourth check, after Theorem G and Proposition 4A.15 (2026-12-21): erdosproblems.com/62 unchanged (Comments
(0), Proof claims (0), Proof expositions (0), Currently working on None, last edited 23 January 2026);
erdosproblemaday.com/problem/62 still OPEN · 1 attempt; the submissions page reports "656 received · 200
published", none of the published ones on #62; mathmining.xyz has no gem or entry for problem 62 beyond its
title and topic.

Fifth check, after Theorem G(3) (2026-12-21): erdosproblems.com/62 shows Comments (0) and Proof claims (0)
("No proof claims have been submitted yet"), no proof expositions, last edited 23 January 2026 (the static
page no longer shows a "Currently working on" field); erdosproblemaday.com/problem/62 still OPEN · 1 attempt;
the submissions page reports "689 received · 200 published", none of the published ones on #62;
mathmining.xyz still has only the title and topic of problem 62.

Sixth check, just before publishing Theorem G(3) (2026-12-21): unchanged. erdosproblems.com/62 shows
Comments (0) and Proof claims (0); erdosproblemaday.com/problem/62 is OPEN · 1 attempt; the submissions page
reports "709 received · 200 published", and none of the 200 published ones is on #62.

Seventh check, after publishing (2026-12-21): unchanged; the submissions page reported "721 received · 200
published", none of the published ones on #62.

Eighth check, before publishing Theorem A′ and Computation L.4 (2026-12-21): erdosproblems.com/62 shows
Comments (0), Proof claims (0), Expositions (0) ("No proof expositions yet"), last edited 23 January 2026;
erdosproblemaday.com/problem/62 shows "Open · 1 attempt", the attempt being the site's own working report of
27 July 2026 (PARTIAL); the submissions page reports "756 received · 200 published", and no listed
submission is on #62 (the only #62x entry is #628). The submission table embedded in mathmining.xyz has 573
rows and none for problem 62.

Ninth check, before publishing the bipartite witnesses and review 9 (2026-12-21): unchanged.
erdosproblems.com/62 shows Comments (0), Proof claims (0), "No proof expositions yet", last edited 23 January
2026; erdosproblemaday.com/problem/62 shows "Open · 1 attempt"; the submissions page reports "763 received ·
200 published", and no listed submission is on #62.

Tenth check, after publishing the opening of Section 8 and review 10 (2026-12-21): unchanged.
erdosproblems.com/62 shows Comments (0), Proof claims (0), "No proof expositions yet", last edited 23 January
2026; erdosproblemaday.com/problem/62 shows "Open · 1 attempt"; the submissions page reports "767 received ·
200 published", and no listed submission is on #62.

## Reviews

- Review 1 (fresh subagent, proof text only): no fatal error; one serious error (Fact 1.1's last
  sentence is not a ZFC theorem; Theorem A(1) needs 2^ℵ0 < 2^ℵ1 in the ground model) and minor issues.
  All fixed; see `notes/independent_review_1.md`.
- Review 2 (fresh subagent; proof text, sources and code, not our notes): no fatal error; all [proved]
  proofs correct given KS96 Theorems 1–2; all [computer] claims reproduced. One serious finding: Conjecture C2
  is false (item 11). Fifteen minor points (A(4) uniformity, Σ/Π wording, ccc of the product, the upper bound
  for χ(Sh_2(N)), the HK84 equivalence, citations, a script that did not check ties, a missing log, typos).
  All handled; novelty judged "modest but real". See `notes/independent_review_2.md`.
- Review 3 (fresh subagent; Lemma C.5 with the parts it depends on and `interval_rep.py`): correct with
  touch-ups, all applied. See `notes/independent_review_3.md`.
- Re-implementation of C_5 (fresh subagent; definitions only): the same sets with four methods. See
  `notes/independent_reimplementation_C5.md`.
- Review 4 (fresh subagent; Section 4A and its code): no mathematical error; 13 minor points, all handled. See
  `notes/independent_review_4.md`.
- Review 5 (fresh subagent; Rule T, Proposition 4A.9, Corollary 4A.10, Lemma 4A.12, #58 by hand): no serious
  issue; three minor points (one false empirical sentence, two about what a check tests), all handled. See
  `notes/independent_review_5.md`.
- Verification of Theorem G (fresh subagent; own encoding, three solvers): confirmed; found the 33 forced
  edges. See `notes/independent_verification_sh9.md`.
- Review 6 (fresh subagent; Theorem G, Computation 4A.14, Remark 4A.13(4), Sections 0 and 8): no
  mathematical error; found the #65 shortcut independently; suggested deriving the 4-vertex conditions from
  Rules R and S. All points handled. See `notes/independent_review_6.md`.
- Review 7 (fresh subagent; Proposition 4A.15, Remark 4A.16, the N = 10 paragraph, and its own check of the
  stored 34-vertex example): the proposition and the paragraph correct; one error in Remark 4A.16 (the script
  kept the pointers of H, which the proposition's hypothesis then excluded) and twelve minor points, all
  handled. See `notes/independent_review_7.md`.
- Review 8 (fresh subagent; Theorem G(3), Computation 4A.17 and the code of both searches): correct, with
  minor issues; a placeholder left in the text, a gap without effect in `learntcheck`, and wording. It wrote
  the audit `code/audit_cnf.py` and the test `rep5.py encodingcheck`. All points handled. See
  `notes/independent_review_8.md`.
- Review 9 (fresh subagent; Theorem A′, Proposition A.2, Conjecture L and its digraph form, Lemmas L.1–L.2,
  Corollary L.3, Computation L.4, Sections 0 and 8): no mathematical error; reproduced L.4 with its own
  implementation. Points: graph and digraph forms of Conjecture L blurred in the summaries, L.3 and L.4
  depended on a cited fact without saying so (437 bipartite core classes), the provenance of the witnesses,
  the independence of the checking code overstated, an unlogged sentence, a tautological assertion in
  `verify_shift_r.py`, and wording. All handled; the bipartite cores now have witnesses. See
  `notes/independent_review_9.md`.
- Verification of Computation L.4 (fresh subagent; definitions and data files only, own code): confirmed
  every number; one wording point (88 924 counts structures with repetitions). See
  `notes/independent_verification_L4.md`; code in `code/independent_L4/`.
- Review 10 (fresh subagent; the opening of Section 8, which says why neither half of #62 is settled):
  accurate in essence, every cross-reference right; one overstatement (Proposition 4A.15 covers the
  4-vertex conditions and Rules R, S, T, not the 5-vertex ones; the same in a later Section 8 bullet), a
  heuristic with weak support stated too strongly, and precision points. All handled. See
  `notes/independent_review_10.md`.

## Working ideas (not proved)

1. Tuple restriction ("deflation") should give inclusions between classes with different n; not checked.
2. Conjecture N2: G^{2,0110} = all finite special graphs. It would give Q*_{k,Sh}(2,0110) for all k, via
   Remark C.3 (line digraphs of multitrees), and so Q* for all classes with n ≤ 2. **Refuted** by Theorem
   F (item 12). Conjecture L (item 10) is the weaker statement that would still suffice.
3. Conjecture C2: G^{2,0101} = Age(Sh_2(ω)). **Refuted by review 2** (item 11).
4. G^{2,0110} is a proper subclass of the special graphs that misses even special members of
   Age(Sh_2(ω)) (Theorem F, item 12). So the failure of Q*_{4,Sh}(2,0110), which would give the
   consistency of a negative answer to #62 by Theorem A(1), is a live possibility. Theorem G (items 13 and
   15) covers N = 9 and N = 10: no 4-chromatic subgraph of Sh_2(9) or Sh_2(10) lies in the class. The failure of Q*_{4,Sh}(2,0110)
   needs the same for every N. Item 14 shows that the local conditions proved here cannot establish it, and
   the evidence there agrees with Conjecture L, which would refute it.
5. By computer, the graph form of Conjecture L holds for all structures of level <= 6 (item 17), and its
   digraph form would also rule out every higher shift graph (item 16). This is evidence against the n = 2
   route to the consistency of a negative answer, but weak evidence: all the line digraphs checked are
   3-colourable, while the conjecture matters only for 4-chromatic ones. If Conjecture L holds, the route
   needs classes with n >= 3 or a pair of classes other than (0101, 0110).
