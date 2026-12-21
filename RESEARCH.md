# Erdős #62 — research log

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
- [K11], [K13] Komjáth's surveys: #62 open ("a question we do not even have a reasonable guess about").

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
   - Random search for Sh_2(6) inside K^{2,0110} (`random_shift_search.py`, 1 h): nothing found.

## Status checks before submission (2026-12-21, about 06:30 CET)

- erdosproblems.com/62: Comments (0), Proof claims (0), Proof expositions (0), Currently working on:
  None; last edited 23 January 2026.
- erdosproblemaday.com/problem/62: OPEN, one attempt (the site's own PARTIAL report above). /submissions:
  "581 received · 200 published"; none of the published ones is #62.
- mathmining.xyz: no entry for problem 62 in the embedded data.
- GitHub: `vibemathing/problem-um-ep-62-erd-s-problem-62-2bab8763` is an empty scaffold (no results, two
  commits of 2026-09-06). `Presencis-com/erdos-62-large-girth-disproof` (2026-12-17/20) is a Lean disproof of
  the `large_girth` variant only (Erdős's 1987 large-girth prediction), not of #62.

## Reviews

- Review 1 (fresh subagent, proof text only): no fatal error; one serious error (Fact 1.1's last
  sentence is not a ZFC theorem; Theorem A(1) needs 2^ℵ0 < 2^ℵ1 in the ground model) and minor issues.
  All fixed; see `notes/independent_review_1.md`.
- Review 2 (fresh subagent, revised text only): see `notes/independent_review_2.md`.

## Working ideas (not proved)

1. Tuple restriction ("deflation") should give inclusions between classes with different n; not checked.
2. Conjecture N2: G^{2,0110} = all finite special graphs. It would give Q*_{k,Sh}(2,0110) for all k, via
   Remark C.3 (line digraphs of multitrees), and so Q* for all classes with n ≤ 2.
3. Conjecture C2: G^{2,0101} = Age(Sh_2(ω)).
4. The earlier guess "nested and crossing classes share no 4-chromatic graph" now looks unlikely for
   n = 2 (it would contradict Conjecture N2).
