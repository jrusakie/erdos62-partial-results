# Independent review no. 1 of `proof.md` (2026-12-21)

**Reviewer.** A fresh Claude Opus 5.5 subagent. It received only `proof.md`, `sources/` and `code/`, not our
conclusions, and was asked to act as a referee. It reviewed the version of 06:23 (31 544 bytes), including
Lemma C.2′, which was added while it worked. It wrote its own scripts from scratch to re-check the
computations.

**Verdict, as given.**

| Result | Verdict |
|---|---|
| Theorem A | Incorrect as stated: A(1) fails for ground models with $`2^{\aleph_0}=2^{\aleph_1}`$. Correct after assuming $`2^{\aleph_0}<2^{\aleph_1}`$ in $`V`$ and rephrasing A(4). A(2) and A(3) are correct. |
| Theorem B | Correct. |
| Theorem C | Correct, with minor fixes: the sentence in C(2), and the dependence of C(3) on KS96 Theorem 3. |
| Proposition D | Correct. |

No fatal error. One serious error and several minor ones, listed below with what we changed.

## Issues raised and how they were fixed

1. **Serious.** The last sentence of Fact 1.1, $`\chi(\mathrm{Sh}_2((2^{\aleph_0})^+))=\aleph_1`$ "in ZFC", is false:
   it needs $`(2^{\aleph_0})^+\le 2^{\aleph_1}`$, i.e. $`2^{\aleph_0}<2^{\aleph_1}`$, which fails for example after
   adding $`\aleph_2`$ Cohen reals to a model of GCH. Since $`Q_{n,e,\omega}`$ is ccc of size $`\aleph_1`$, it
   preserves $`2^{\aleph_0}`$ and $`2^{\aleph_1}`$, so over a model with $`2^{\aleph_0}=2^{\aleph_1}`$ the pair in
   A(1) is not a counterexample. Changing the shift graph does not help (Galvin; Er85 p. 203, K13 p. 10; the reviewer wrote p. 8, but the passage is on p. 10).
   **Fix:** Fact 1.1 now states $`\chi(\mathrm{Sh}_2(\kappa))=\aleph_1`$ iff $`2^{\aleph_0}<|\kappa|\le2^{\aleph_1}`$;
   Theorem A(1) assumes $`V\models 2^{\aleph_0}<2^{\aleph_1}`$, proves that $`Q_{n,e,\omega}`$ preserves it, and
   obtains the consistency statement by passing to $`L`$ of a model of ZFC $`+\neg Q^*`$. Section 0 was
   corrected ("ccc extension of any model" now only for the pair version, A(2)).
2. **Metamathematics.** "Con(ZFC) ⇒ Con(ZFC + ¬#62)" from the mere truth of ¬Q* needs the
   $`\Sigma^0_1`$-soundness of ZFC. **Fix:** A(1), A(2) now state Con(ZFC + ¬Q*) ⇒ Con(ZFC + ¬#62), and A(4)
   states "ZFC ⊢ #62 ⇒ ZFC ⊢ Q*".
3. **Remark 1.3** was stated for classes, with the claim that it can fail for a single pair. The reviewer
   showed that it holds pair by pair (delete the vertices sent into the finite sets already used; each
   deletion lowers the chromatic number by at most one). **Fix:** Remark 1.3 is now the pairwise statement
   with this proof; A(3) no longer re-applies Theorem 1.5.
4. **"Case" vs "analogue".** $`\lambda^{\aleph_0}=\lambda`$ forces $`\lambda\ge2^{\aleph_0}`$, so $`\lambda^+\ge\aleph_2`$.
   **Fix:** we now speak of "the analogue of #62 at $`\lambda^+`$" (Section 0, A(3)), and the title says
   "a finite combinatorial shadow" instead of "a reduction".
5. "Cannot witness the negative answer through Theorem A" is only true for A(1). **Fix:** done. The
   reviewer's suggestion that $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ decides the whole case $`n\le2`$ is now stated
   (Theorem B, last sentence; Section 0; Section 6). (Review 2 later showed that this holds in one direction
   only; see `independent_review_2.md`, point 2.)
6. The claim that $`(0101,0110)`$ is the only non-trivial pair with $`n\le2`$ was true but unproved. The
   reviewer supplied the argument for the sequential patterns and checked clique numbers $`2,\dots,8`$ by
   computer. **Fix:** new Proposition E, plus Remark E.1 (non-sequential classes are triangle-free), with
   proofs.
7. C(2) overstated what is excluded for $`r\ge3`$. **Fix:** reformulated.
8. C(3) and Remark A.1 relied on KS96 Theorem 3, whose proof is a sketch. **Fix:** C(3) now uses Theorem 2
   over a GCH model for a fixed regular $`\kappa`$ and notes that $`\kappa=\omega`$ is already in HK84; Remark A.1
   is flagged and not used.
9. §5, last sentence, read backwards ("homomorphic image"). **Fix:** now "common homomorphic preimage".
10. Attribution: $`\mathrm{Sh}_2`$ as a line digraph and $`\chi(D)\le2^{\chi(L(D))}`$ are classical. **Fix:**
    Harner–Entringer 1972 and Poljak–Rödl 1981 are cited (bibliographic data checked).
11. Title of [Er85]. **Fix:** corrected.
12. Small errata: $`|\kappa|\le2^\mu`$; Theorem B used Fact 1.1 for finite $`N`$ (the finite case is now stated);
    Fact 1.2 now has its exact source; notation clash in A(2) (generic filters renamed $`g_1,g_2`$); $`0110`$ and
    $`1001`$ give the same class (the duplicate check is no longer presented as evidence); outdated lemma
    numbers in the docstrings of `verify_shift_0101.py` and `verify_multitree.py` (updated); the remark on
    in-neighbours after C.4 is immediate from C.1(1) (now said so); KS96 omit $`X`$ in the edgeless
    amalgamation (our reading is the one used in KS96 Lemma 7, p. 223; now noted).

## What the reviewer checked as correct

- §1.4 is faithful to KS96; Theorems 1.5 and 1.6 are correctly cited (hypotheses, conclusions, pages 218
  and 223; Lemma 8 on pp. 223–224).
- KS96 Lemma 8 over an arbitrary ground model is justified: it is a ZFC theorem from $`\lambda^{<\lambda}=\lambda`$,
  so applying it in $`V[g_2]`$ is legitimate, and $`Q^{V[g_2]}=Q^V`$.
- A(2) (product lemma, ccc of the product, preservation of $`\omega_1`$, $`\Sigma^0_1`$ absoluteness) and A(3).
- Lemma B.1, by hand ($`k=1,2`$ and the induction step) and with an independent generator up to $`k=12`$;
  $`Z_7`$ (29 vertices) is the first non-3-colourable $`Z_k`$.
- Lemma C.1 (including the claim that a path entering $`V_0`$ stays there, and the three cases).
- C.2, C.2′, C.3, C.4; the stored orientation of $`\mathrm{Sh}_2(8)`$ is a multitree.
- Fact 1.1 (the "iff"), Fact 5.1, Proposition D.
- Computations reproduced with its own code: level sizes; C.1 and C.4 without violations up to level 5
  for $`n=2`$ and up to level 4 for $`n=3`$ (beyond what the document claimed); 56 of the 3058 structures of
  $`0101`$ are not multitrees; all graphs of level $`\le5`$ are 3-colourable; the intersection of the unseen
  configurations of the three logs has 19 elements.

The reviewer modified nothing in the repository. Its scripts were kept in the session scratchpad.
