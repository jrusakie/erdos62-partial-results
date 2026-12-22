# Independent review 9: Theorem A′, Proposition A.2, Lemmas L.1–L.3 and Computation L.4

A fresh Claude Opus 5.5 instance reviewed the new material of `proof.md` (Theorem A′, Proposition A.2,
Conjecture L and its digraph form, Lemmas L.1 and L.2, Corollary L.3, Computation L.4, and the new sentences
of Sections 0 and 8). It worked on the uncommitted working tree on top of commit `6841f53`, with the
repository read-only and without our notes, `RESEARCH.md`, `README.md` or the submission text. It was asked
to check every step, the labels ([proved], [cited], [computer]) and the wording, and to re-run what it could.
Its report was in English and follows unchanged after the table below.

## Verdict

**No mathematical error.** Theorem A′, Proposition A.2, Lemmas L.1 and L.2 and Corollary L.3 are correct,
and the conclusion of Computation L.4 holds. The reviewer reproduced Computation L.4 with its own
implementation of the two operations (without `kne.py`): the same level sets, the same 4 479 282 children,
all 312 witnesses valid, and the coverage of all 4 568 206 structures of level at most 6 with 0 uncovered
non-bipartite cores. Its points concern wording, labels and the description of how the witnesses were found.

## What was done

| Point of the report | Action |
|---|---|
| §1, lines 338–339: $`\chi(D)`$ of a digraph is not defined. | Defined: the chromatic number of its underlying graph. |
| §1, lines 343–344: the induction step uses $`\mu'=2^\mu`$. | The induction now runs "for all infinite $`\mu`$ simultaneously", with $`\exp_j(2^\mu)=\exp_{j+1}(\mu)`$. |
| §1, line 350: the parenthetical on GCH is unnecessary. | Replaced by the ZFC fact $`(\aleph_1^{\aleph_0})^\lambda=2^\lambda`$ for infinite $`\lambda`$, plus GCH in $`V`$. |
| §1, line 313: the computation of $`\chi(\mathrm{Sh}_r(\kappa))`$ is classical. | The label of Theorem A′ now says so: the iterated line-graph construction is due to Erdős and Hajnal, and "$`\chi(X)>2^\kappa`$ iff $`\chi(X')>\kappa`$" to Galvin (K13 pp. 5–6). |
| §1: `verify_shift_r.py` line 27 asserts something true by construction. | Fixed: the edge checks now verify that the merged sequence is increasing and in range. Re-run with unchanged output, now in `data/verify_shift_r.log`. |
| §1, lines 36–37 (pre-existing): "all its shift-graph variants" reads as covering $`\mathrm{Sh}_r`$, which was not stated. | Stated and proved as Theorem A′(3): if ZFC proves #62, then ZFC proves $`Q^*_{4,\mathrm{Sh}_r}(n,e)`$ for all $`r,n,e`$. Section 0 cites Theorem A(4) and Theorem A′(3). |
| §2, line 363: "a subdigraph of $`D_H`$". | Now "isomorphic to a subdigraph of $`D_H`$". |
| §2, lines 379 and 617–618: one direction of the equivalence with the digraph form uses monotonicity of $`L`$. | The clause $`L(D)\subseteq L(D_H)\subseteq D_{H'}`$ is added in both places. |
| §3, lines 665 and 670: "[proved]" hides the use of the cited bipartite fact. | Corollary L.3 is split. Part (1) [proved] needs no cited fact. Part (2) [proved, using the cited fact of Section 2] is the equivalence. |
| §3, lines 620–621: "three closure properties". | Now "two closure lemmas", with the bipartite fact named separately. The redundant sentence about Lemma L.1 is gone. |
| §4: 437 classes of bipartite 2-cores occur, so L.4 rests on the cited fact. | We followed the second suggestion. `line_cores.py` lists the bipartite 2-cores (argument `bip`): 20 up to level 5 and 417 more at level 6, 437 in all, matching the reviewer's count. All have witnesses, in `data/line_cores_bip.json`. `verify_line_witness.py` checks them (`witnesses`, `bipartite`, and `cover 6 ... all` for every non-empty 2-core). L.4 is now labelled "[computer, using Corollary L.3(1)]" and needs no cited fact. |
| §4, lines 680–682: the text attributes all witnesses to `realize`, contradicting the log. | Rewritten. 280 of the 304 level-6 witnesses come from a scratch predecessor of `realize`, the rest from `realize`. Only the check is reproducible, not the search. |
| §4, lines 683–686: "separately written" overstates the independence; both scripts use `kne.py`. | The text now says so. It cites the independent re-implementation (`code/independent_L4`, `notes/independent_verification_L4.md`) and this review. |
| §4, line 679: "11 to 36 vertices" fits only the level-6 cores. | The text gives 9 to 17 vertices at level 5 and 11 to 36 at level 6. |
| §4, lines 684–685: no colourings are stored. | Now "checks that each stored non-bipartite core is non-bipartite and finds a 3-colouring of it". |
| §4, lines 675–676: the commands lack arguments. | Full commands given. |
| §4, lines 692–694: the "hardest 9 cores" sentence is unlogged. | Deleted. |
| §4: caveats. | Added: the check covers the graph form only, not the digraph form needed by Proposition A.2. $`L(D_H)`$ matters for $`Q^*_{4,\mathrm{Sh}}`$ only when it is 4-chromatic, which the bound of Remark C.3 forces only when $`\chi(X(H))\ge9`$, and every line digraph checked is 3-colourable. |
| §4: the cited code, data and log files are untracked. | Committed together with `proof.md` and this note. |
| §5, lines 76–79: the summary conflates the graph and digraph forms and has no label. | Now "[computer; graph form only] … the graph of the line digraph $`L(D_H)`$ lies in …". "The proof reduces" is now "The computation reduces". |
| §5, lines 120–121 and 1547: "Conjecture L holds …". | Now "By computer, this holds …" and "By computer, its graph form holds …". |
| §5, line 44: "the oriented graphs of a class". | Now "the $`\mathcal K^{n,e}`$-digraphs (subdigraphs of the graphs of the structures, oriented by the first pointer)". |
| §5, lines 120 and 1544 (pre-existing): "closed under line digraphs" is ill-defined for a class of graphs. | Replaced by the precise form: for every $`H`$, the graph of $`L(D_H)`$ lies in $`\mathcal G^{2,0110}`$. |
| §5, lines 42–45 and 1545–1546: accurate. | No change. |

The line numbers are those of the reviewed version.

## The reviewer's report

### Referee report (review 9): Theorem A′, Proposition A.2, Lemmas L.1–L.3, Computation L.4

**Verdict:** I found no mathematical error in the new material. Theorem A′, Proposition A.2, Lemmas L.1 and L.2 and Corollary L.3 are correct. Computation L.4's conclusion holds: I reproduced it with independently written code, and the authors' own `cover 6` gives the same result.

The real problems are wording and labelling:
- one summary sentence blurs the graph form and the digraph form of Conjecture L;
- the labels hide that L.3 and L.4 depend on a cited fact;
- the description of how the witnesses were found contradicts the new log.

#### What I ran
I did not modify the repository.

- **My own implementation** (`own_ks.py`): I wrote the two operations of Section 1.4 from the definition, without `kne.py`, plus my own line digraph, 2-core peeling, bipartiteness and coverage code.
  - Levels 0–5 are the same *sets* as `kne.generate`: 1, 3, 17, 167, 2868, 85 868.
  - Level 5 has exactly 4 479 282 children.
  - All 312 witnesses check out with my operations.
  - Coverage of all 4 568 206 structures of level ≤ 6: 5 404 non-bipartite cores met, **0 uncovered** (64 s).
  - All 312 stored cores occur, 8 first at level 5 and 304 first at level 6, as stated. They are pairwise non-isomorphic. Level 6 has at most 128 points, and witnesses use at most 26 operations.
- **The authors' commands:**
  - `line_cores.py levels 5` reproduces `data/line_cores_L5.json` exactly.
  - `witnesses`: 312/312. `colour`: 312/312. `cover 6`: same counts as mine, 0 uncovered, 9 min.
  - `verify_shift_r.py` reproduces its log byte for byte.
  - The SHA-256 hashes quoted in `data/line_cores.log` match the data files.
- **Note:** `data/line_cores.log` did not exist when I started; it appeared at 17:51, during the review. `proof.md` itself did not change while I worked.

#### 1. Theorem A′: correct, minor issues
I checked the following steps:
- **Part (1):** f is injective, f(a,b) < b²+b < c² ≤ f(b,c), and the image of an edge is an edge.
- **Identification:** Sh_r is the line digraph of Sh_{r−1}, with Sh_1 the transitive tournament.
- **The equivalence χ(L(D)) ≤ μ iff χ(D) ≤ 2^μ:** both directions hold for loopless D and infinite μ, including 2-cycles.
- **The induction:** it gives χ(Sh_r(κ)) ≤ μ iff |κ| ≤ exp_{r−1}(μ), so χ(Sh_r(ℵ_r)) = ℵ_1 under GCH.
- **GCH preservation:** the nice-name count is right and cardinals are preserved.
- **The consistency statement:** forcing over L^M works as in Theorem A(1).

Issues:
- **338–339:** χ(D) for a digraph is never defined. Fix: "χ of the underlying graph".
- **343–344:** the induction step uses μ′ = 2^μ, so it must run for all infinite μ at once. Fix: add "for all infinite μ simultaneously", and note exp_j(2^μ) = exp_{j+1}(μ).
- **350:** the parenthetical "(by GCH in V, ℵ₁^ℵ₀ = ℵ₁)" is unnecessary. (ℵ₁^ℵ₀)^λ = 2^λ already holds in ZFC for infinite λ. Harmless.
- **313:** the computation of χ(Sh_r(κ)) and the line-digraph bound are classical. Fix: label "[proved; classical]", as for Fact 1.1, and credit Erdős–Hajnal and Harner–Entringer as Remark C.3 does.
- **[computer] note, 358–360:** the description is accurate and the log reproduces. However, `verify_shift_r.py` line 27, `assert u[1:] == w[:-1]`, is true by construction. The real content is injectivity plus monotonicity, which implies edge preservation for r ≥ 2. Fix: check that `u + w[-1:]` is increasing, or don't present it as an edge test.
- **36–37 (pre-existing):** "all its shift-graph variants" now reads as covering Sh_r too. The Sh_r analogue of Theorem A(4) follows by the same argument (relativise to L) but is not stated. Fix: state it in one line, or narrow the summary.

#### 2. Proposition A.2: correct, minor issues
I checked each step: D_H is acyclic because h₁ is strictly different across every edge (433–436); the tower bound t_j; closure applied r−1 times; L^{r−1}(D) ⊆ Sh_r(N) by monotonicity of L; deleting vertices to reach exactly k. The labels are fine.

- **363:** "a subdigraph of D_H" should read "isomorphic to a subdigraph of D_H". Otherwise "closed under line digraphs" is not meaningful.
- **379 and 617–618:** "the hypothesis of A.2 *is* the digraph form" is true, but one direction needs the monotonicity of L: D ⊆ D_H implies L(D) ⊆ L(D_H) ⊆ D_{H′}. Fix: add that clause.

#### 3. Digraph form, L.1, L.2, L.3: correct
- **Digraph form (616–618):** well defined. It implies the graph form and is equivalent to the hypothesis of A.2 (see item 2).
- **Lemma L.1:** correct for every (n,e), including n = 1.
- **Lemma L.2:** correct. I checked every case:
  - (a) base case;
  - (a) +-step: the tail lies above ι(c) because ι(c) ∉ {q,v}; copy 1 of the tail is final, with its pointer and isolation preserved; the blockwise ι preserves order, U, h₁ and edges;
  - (a) ∗-step: the 0110 blocks are V₀, c₀[p,y), c₁[p,y), c₁[y,max], c₀[y,max]; h₁(v⁰) = q⁰; the new edge misses the tail; commuting with h₁ aligns the blocks;
  - (b): by induction, the final segment T is a copy of the current stage of H₂, the other points P lie below T and keep their pointers, and there are no P–T edges. Both operations act at a point or pointer inside T, so P stays in the shared part.
- **Corollary L.3:** correct. The 2-core of a connected graph with a cycle is connected, so adding pendant vertices rebuilds the component.

Issues:
- **670 and the label at 665:** "[proved]" hides the use of the bipartite fact of Section 2 (237–241), which is [proved from cited]: Erdős–Hajnal, Theorem 1.6 and absoluteness. Fix: "[proved, using the cited fact of Section 2]".
- **620–621:** "three closure properties" are really two lemmas plus the bipartite fact, which is not a closure property. "Lemma L.1 holds for every (n,e)" is redundant, since L.1 is already stated that way.

#### 4. Computation L.4: the conclusion follows; the description needs fixes
The conclusion follows from the computation plus Corollary L.3, and I confirmed it independently (above). Issues:

- **670, 673, 688 (dependency on a cited fact):** among the components of L(D_H) at level ≤ 6 there are **437 isomorphism classes of non-empty bipartite 2-cores**, not only cycles. So L.4 is not a purely finite check; it rests on the cited bipartite fact. Fix: label it "[computer, using Corollary L.3 and the cited fact of Section 2]", or store witnesses for the bipartite cores too with the same machinery, which makes L.4 self-contained.
- **680–682 (contradicted by the new log):** "`line_cores.py realize` found…" is wrong for most of level 6. Per `data/line_cores.log` lines 18–22, 280 of the 304 level-6 witnesses came from an unreleased "scratch predecessor". The L6 witnesses also lack the `seed` and `host_index` fields that `realize` writes. Fix: say the witnesses come from random searches, mostly with a predecessor script; the search is not reproducible, the check is.
- **683–686 (independence overstated):** "Separately written code" is true only for the line-digraph, 2-core and isomorphism code. Both scripts rely on `kne.py` for enumeration and for rebuilding hosts. Fix: state this, and cite an independent re-implementation (mine agrees on everything).
- **679:** "with 11 to 36 vertices" fits the 304 level-6 cores only. The 312 cores span 9–36 vertices (the level-5 ones have 9–17).
- **684–685:** "checks the colourings" — no colourings are stored; `colour` finds and verifies a 3-colouring. Fix: "checks that each core is non-bipartite and 3-colourable".
- **675–676:** the commands lack required arguments (`OUT.json`, `PREV.json OUT.json`). The log has the full forms; copy them.
- **692–694:** the "hardest 9 cores" sentence is unlabelled, unlogged, elides arguments ("…") and doesn't identify the nine cores. Now that all 312 have witnesses, it only re-tests the soundness of Section 4A. Fix: label it [computer] with a log, or delete it.
- **Caveats (690–692):** adequate in substance. Add the bipartite dependency and the regime point: Conjecture L matters for Q*_{4,Sh} only when L(D_H) is 4-chromatic, which the bound guarantees only when χ(X(H)) ≥ 9. Every L(D_H) checked here is 3-colourable.
- **Repository:** the cited files (`code/line_cores.py`, `code/verify_line_witness.py`, `code/verify_shift_r.py`, the three `data/line_cores*` files, `data/verify_shift_r.*`) are untracked. They must be committed together with `proof.md`.

#### 5. New sentences in Sections 0 and 8: mostly accurate, one overreaching phrase
- **76–79:** "the line digraph L(D_H) *itself* lies in 𝒢^{2,0110}" conflates the graph form, which was computed, with the digraph form, which Proposition A.2 needs. It sits next to the A.2 material, so it reads as more than was checked. It also lacks a [computer] label, and "The proof reduces" should be "The computation reduces (Corollary L.3 and the bipartite fact)". Fix: "the graph of L(D_H) lies in 𝒢^{2,0110} [computer; graph form only]".
- **120–121 and 1547:** "Conjecture L holds for all structures of level at most 6" needs "by computer" and "graph form".
- **44:** "the oriented graphs of a class" should be "the 𝒦^{n,e}-digraphs".
- **120 and 1544 (pre-existing):** "𝒢^{2,0110} is closed under line digraphs" is ill-defined for a class of graphs. Now that graph and digraph forms are distinguished, state the precise form: for every H, the graph of L(D_H) lies in 𝒢.
- **42–45 and 1545–1546:** accurate.

#### Issues by severity
1. **76–79** (also 120–121, 1547): graph and digraph forms conflated in the summary; no [computer] label.
2. **670, 673, 688:** L.3 and L.4 depend on the cited bipartite fact, and 437 bipartite core classes occur; not reflected in the labels.
3. **680–682:** the text attributes all witnesses to `realize`; the log says 280 of 304 came from an unreleased script.
4. **683–686:** both scripts share `kne.py`; "separately written" overstates it. (I confirmed independently.)
5. The cited code, data and log files are untracked in git.
6. **692–694:** the unlogged "hardest 9 cores" sentence.
7. Nits:
   - wording and accuracy: 679, 684–685, 675–676, 620–621, 44, 120/1544, 36–37;
   - definitions: 338–339 (χ of a digraph), 343–344 (induction over all μ), 350 (unneeded parenthetical);
   - precision: 363 (isomorphic copy), 379/617 (monotonicity clause);
   - `verify_shift_r.py` line 27 (tautological assertion);
   - classical attribution at 313.
