# Erdős #62 — research log

Problem (erdosproblems.com/62): if G1, G2 have chromatic number aleph_1, must they have a
common subgraph (isomorphic copy, not necessarily induced) of chromatic number 4 (or even aleph_0)?

## 2026-12-21 — status check (start)

- erdosproblems.com/62 (accessed 2026-12-21): 0 comments, 0 proof claims, 0 proof expositions,
  nobody "currently working on", page last edited 23 January 2026.
- erdosproblemaday.com/report/62 (site's own attempt, July 2026): PARTIAL — common 4-chromatic graph
  for every pair of finite-order shift graphs (via Sh_R(n) ⊆ Sh_r(C(n,R-r+1))), thresholds 4, 9, 21, 85, 8574.
- Formal Conjectures `62.lean`: `erdos_62` (χ = 4), variants `aleph0`, `finite_collection`,
  `finite_collection_aleph0`, `large_girth` (all `research open`).

## Primary sources read

- [Er87] p. 224, Problem 4 (verbatim): "Is it true that if G1 and G2 are ℵ1-chromatic graphs then they
  have a common 4-chromatic subgraph? Perhaps they have a common ℵ0-chromatic subgraph as well. On the
  other hand we can not at present exclude the possibility that there are ℵ0 graphs Gn, n < ω such that
  Gn has chromatic number ℵ1 and no two of them have a common 4-chromatic subgraph. It seems more likely
  that any finite set of ℵ1-chromatic graphs have a common 4-chromatic (ℵ0-chromatic?) subgraph.
  Probably every ℵ1-chromatic graph contains all 4-chromatic subgraphs all circuits of which are of
  length > n_G. An old result of Hajnal, Shelah and myself shows this for three-chromatic graphs."

## Key literature found (to be checked against primary text)

- Komjáth–Shelah, *On Taylor's problem* (arXiv math/9402213): countably many classes K^{n,e} of finite
  (ordered) graphs. Thm 1: if λ^ℵ0 = λ, every λ+-chromatic graph of size λ+ contains all of some K^{n,e}.
  Thm 2: if λ^{<λ} = λ (includes λ = ω), a λ+-c.c. forcing adds a λ+-chromatic graph of size λ+ all of
  whose finite subgraphs are subgraphs of members of K^{n,e}. Thm 3: under GCH, one class forcing does
  this for all n, e and all regular λ ≥ ω simultaneously.
- Komjáth–Shelah 2005 (math/0212064): the structure theorem excludes ω1 for a reason: consistently,
  ℵ1-chromatic graphs with arbitrarily slow growth of finite-subgraph chromatic numbers.
- Lambie-Hanson 2020: ZFC graph, |G| = 2^ℵ1, χ(G) = ℵ1, f_G ≥ f (every subgraph with < f(k) vertices is
  (k-1)-colourable). Built as a union of forests E_k plus homomorphisms of E_{≥k} into Specker graphs.
- Erdős–Hajnal (via Lambie-Hanson Thm 2.4): Specker graphs G(α, t^n_s) have χ = α for infinite cardinals α;
  no odd cycles of length ≤ 2s+1 when n ≥ 2s²+1.
- Hajnal–Komjáth 1984 (Combinatorica 4): disproved the EHS conjecture that every uncountably chromatic
  graph contains all finite subgraphs of some shift graph.

## Working ideas

1. (Consistency of "no") If two Komjáth–Shelah classes ↓K^{n,e}, ↓K^{n',e'} have no common 4-chromatic
   member, then in the ccc extension of KS Thm 2 (λ = ω, product of two posets) there are two
   ℵ1-chromatic graphs with no common 4-chromatic subgraph.
2. Observation: for non-sequential e every graph in K^{n,e} is triangle-free (the one-edge amalgamation
   at y shares only points below h_1(y), and y has no neighbours there).
3. Tuple restriction ("deflation") gives inclusions K^{N,E} ⊆ ↓K^{n,e}; it preserves whether the same copy
   owns the first and the last point ("inside" patterns like 0110) or not ("crossing" patterns like 0101).
   Conjecture to test: inside and crossing classes share no 4-chromatic graph.
