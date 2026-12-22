# Independent review 4 (Section 4A, Theorem F)

Section 4A was added after review 3, so a fourth reviewer checked it. The reviewer was a fresh Claude Opus
5.5 instance. It received the repository at commit `ea3566f` and was asked to check Section 4A of
`proof.md` (Theorem F, the closure $`C_5`$, Lemmas 4A.1 and 4A.6–4A.8, Lemma 4A.12 and the remarks) and the
code behind it. It did not read `RESEARCH.md` or `notes/`, did not modify the repository, and used at most
two processes. The report was in English; this file records it, with what was done about each point. Its
numbering is that of `ea3566f`, the same as now for everything it cites.

## Verdict

**Minor issues.** No mathematical error was found. The proofs checked by hand: Lemma 4A.1 (cases (a)–(d),
the fact that a point is never both a vertex and a pointer, the block order, rule (P) only at size $`k`$),
Corollary 4A.3 (non-induced embeddings through supersets of edges; coinciding pointers), Lemmas 4A.6–4A.8
in all cases, claim (M) and Lemma 4A.12 in both cases, the hand argument for `#58` in Remark 4A.13(2), the
embedding of `#65` into $`\mathrm{Sh}_2(6)`$, and the encodings of `rep5.py` and `rules.py graph` (order
encoding, placement clauses, equal pointers, CEGAR blocking clauses, clauses for new order literals).

What the reviewer reproduced with the repository's code, all identical to the stored logs: `closure.py 4`;
the sizes and the SHA-256 of `data/closure_C5.jsonl.gz`, and its restriction to $`C_4`$; `closure_sound.py 0
0`; `closure_forbidden.py` (the same 48 configurations); `rep5.py graph` and `cegar` for `#58`, `#65`,
`#75`, `#80`; `special8_rep5.py`; `config_witness.py`; `line_preimages.py`; `rules.py check`, `compare` and
`special8`.

What the reviewer computed with its own code:
1. The full $`C_5`$, from the definitions, on top of `kne.edgeless` and `kne.oneedge`, including the phantoms
   of point 10: identical to the data file.
2. A SAT model with a different order encoding (pairwise strict weak order, Glucose4) and CEGAR over all
   sets of at most 5 vertices: `#58` and `#65` are not 5-admissible; `#65` is 4-admissible and `#58` is
   not.
3. The 85 connected, non-bipartite, triangle-free graphs on 8 vertices: 84 special (not the Wagner graph);
   exactly `#58`, `#65`, `#75`, `#80` fail 5-admissibility; the host-graph check fails for exactly `#58`,
   `#75`, `#80` with R and S, and for the four with R, S and T.
4. A VF2 random search (seed 3, at most 90 vertices) finds exactly the other 80.
5. Rules R, S, T on all 88 924 structures of level $`\le5`$: 25 672, 12 333 and 8 107 instances, no violation.
6. Proposition 4A.9: the same sets for $`k\le4`$; for $`k=5`$ the counts 27 799, 6, 27 793 and 27 739.
7. Remark 4A.11(1): the irredundant set is the six 4-vertex configurations plus eight 5-vertex ones.
8. Multitree orientations that pass Remark 4A.13(2): `#58` 4/0, `#65` 44/20, `#75` 4/0, `#80` 18/8; each of
   the other 80 graphs has at least 2.
9. Lemma 4A.12 and the conjecture of Remark 4A.13(3) on all structures of level $`\le5`$, all cycles: 48 521
   cycles with two sources, all with equal source pointers; 36 262 with 3 to 6 sources, none with pairwise
   distinct source pointers.

## Points and how they were handled

1. *The hand proof for `#58` omits that `#58` is special; Theorem F(2) cites Section 7.* Done. Theorem F(2)
   now gives explicit multitree orientations of `#58` and of `#65`, with their paths of length 2, and is
   labelled [proved]. Remark 4A.13(2) refers to it, and notes that cases (a) and (c) need only Rule S.
2. *The label of Corollary 4A.10 and the summary in Section 0 understate the role of the computer.* Done:
   the label is now "[proved, computer-assisted: Lemmas C.1, C.4 and 4A.6–4A.8, and the SAT search of
   `rules.py graph`]", and Section 0 says that a SAT search over host graphs and orders checks it.
3. *`closure_forbidden.py` checks only one direction of an "iff".* Done: the text now says that the script
   checks one direction and that the other is the case $`k\le3`$ of Proposition 4A.9.
4. *The label of Theorem F does not cover items 2 and 4; the positive half of item 4 has no stored
   witnesses.* Done. Items 2 and 3 are [proved]. For item 4, the new script `special8_witness.py` stores, for
   each of the 80 graphs, a structure (as at most 10 operations) and an embedding
   (`data/special8_witnesses.json`); `special8_witness.py check` rebuilds and verifies all 80
   (`data/special8_witnesses.log`).
5. *Section 8 called the failure of $`Q^*`$ "a real possibility".* Done: the sentence was rewritten. It now
   states what Theorems F and G show and what the failure of $`Q^*_{4,\mathrm{Sh}}(2,0110)`$ would need, and
   says that nothing proved here excludes it.
6. *Remark 4A.11(1): "equivalently by Proposition 4A.9" mixes two readings; name the eight configurations.*
   Done. The remark now states both readings (sub-realizability in $`C_4`$ for each set, and the stronger
   host-graph version), and names the eight five-vertex configurations (indices 22, 23 and 42–47 of
   `data/forbidden45.json`). The new mode `rep5.py need65` reproduces this: greedy deletion in two orders gives
   the same 14 configurations, none of which can be dropped (`data/rep5_need65.log`).
7. *Remark 4A.11(2): label and citation.* Done: [computer], and "Remark E.1" instead of "Proposition E".
8. *Remark 4A.11(3): label, and the count "eight of the other nine".* Done: [computer], and a sentence
   identifying the configuration realized exactly by the last witness of `config_witness.py`.
9. *A sentence in the proof of Lemmas 4A.6–4A.7 states its conclusion as a premise.* Done, as suggested.
10. *`closure.py` skips phantoms whose two points are new and lie in the same gap.* Done: a comment in
    `closure.py` and a sentence after Definition 4A.0 explain why this is harmless (such a phantom gives
    $`c+_gc`$ with the copies swapped, which rule (E) already gives). `notes/` is public, so the citation of
    `notes/independent_reimplementation_C5.md` stays.
11. *Repository hygiene.* Done:
    - `data/rules_cycles_L11.log` is now cited in Remarks 4A.13(1) and (3); `rules.py cycles 11 150 11`
      reproduces it;
    - `code/forbidden_filter.py` now calls triangle-freeness (T) and the multitree property (M), so that
      (I0) and (I2) mean what they mean in `proof.md`; `closure_forbidden.py` was updated accordingly and
      regenerates the same 48 configurations;
    - the docstring of `code/config_witness.py` no longer mentions "the first five".
12. *Optional: Rules R, S and T have a computer proof through $`C_5`$.* Done: one sentence after the
    cross-check of Lemma 4A.8 says that the check of $`C_5`$ in `rules.py check` is, by Lemma 4A.1, a second,
    computer-assisted proof of the three rules. The exhaustive check on all structures of level $`\le5`$ was
    not added.
13. *Novelty: "new" is plausible; "to our knowledge" is safer. The significance is modest.* Done in the
    README. The reviewer's remark on significance (Theorem F concerns 3-chromatic graphs and says nothing
    yet about 4-chromatic ones) was taken up: Theorem G, added after this review, is about the 4-chromatic
    subgraphs of $`\mathrm{Sh}_2(9)`$.

During the review, `code/rules_rs.py` and its logs were removed and Section 7 was updated to list
`rules.py`; the reviewer noted both.
