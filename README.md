# Erdős Problem #62: partial results

[Erdős Problem #62](https://www.erdosproblems.com/62) asks: if $G_1, G_2$ are graphs of chromatic number
$\aleph_1$, must they have a common subgraph of chromatic number $4$ (or even $\aleph_0$)?

**This repository does not settle the problem.** It contains partial results, with complete proofs in
[`proof.md`](proof.md), and the code that checks the finite computations.

## What is proved

1. **Theorem A (a finite shadow of #62).** Komjáth and Shelah (1996) attached to every pair $(n,e)$ a class
   of finite graphs. If two of these classes have no $4$-chromatic graph in common, the negative answer to
   #62 is consistent with ZFC. The same holds if one class has no $4$-chromatic graph in common with the
   finite subgraphs of the shift graph $\mathrm{Sh}_2(\omega)$, starting from a model of
   $2^{\aleph_0}<2^{\aleph_1}$. So a ZFC proof of #62 must prove a purely finite statement $Q^*$. Conversely,
   $Q^*$ implies the analogue of #62 for graphs with $|G|=\chi(G)=\lambda^+$, where $\lambda^{\aleph_0}=\lambda$.
   Both versions (4 and $\aleph_0$) are covered.
2. **Theorem B.** The class for the pattern $0101$ contains every finite subgraph of $\mathrm{Sh}_2(\omega)$,
   through an explicit iteration. The inclusion is strict (see item 7).
3. **Theorem C.** The classes for "nested" patterns, such as $0110$, consist of *special* graphs in the
   sense of Hajnal–Komjáth: graphs with an acyclic orientation in which any two vertices are joined by at
   most one directed path. Moreover, $\mathrm{Sh}_2(N)$ is special iff $N\le 8$. So the smallest
   $4$-chromatic shift graph $\mathrm{Sh}_2(9)$ lies in no nested class. So no argument of the form "every
   class contains all finite subgraphs of some shift graph" can prove $Q^*$.
4. **Proposition D (ZFC).** Two graphs of the form $\Gamma_i\times K_{\aleph_1}$ with $\chi(\Gamma_i)=\aleph_1$
   have common subgraphs of every chromatic number $k\le\aleph_0$.
5. **Proposition E.** The "sequential" classes contain all finite graphs; all other classes are
   triangle-free. Hence, for $n\le2$, the only non-trivial pair is $(0101,0110)$; its first open case is
   whether these two classes share a $4$-chromatic graph. It would suffice that the $0110$ class contains a
   $4$-chromatic subgraph of $\mathrm{Sh}_2(\omega)$; if it does not, the negative answer to #62 is
   consistent (Theorem A).
6. **Lemma C.5.** The interval invariants behind Theorem C define a class of digraphs that is closed under
   line digraphs; so they cannot by themselves give a negative answer to the question above.
7. **Computer.** A 7-vertex special graph lies in the $0110$ class but not in
   $\mathrm{Age}(\mathrm{Sh}_2(\omega))$. A 10-vertex graph, found by the second review, lies in both the
   $0101$ and the $0110$ class but not in $\mathrm{Age}(\mathrm{Sh}_2(\omega))$; this refuted a conjecture
   of an earlier version. Heuristically, the $0110$ class misses four of the 84 special graphs on 8
   vertices (never found in about 290 000 random structures), one of them a subgraph of
   $\mathrm{Sh}_2(6)$; so it seems to be a proper subclass of the special graphs.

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

Requirements: Python 3.12 and `networkx` (tested with 3.7).

```bash
python3 -m venv .venv && .venv/bin/pip install networkx
```

| Command | Expected output (last lines) | Checks |
|---|---|---|
| `.venv/bin/python code/verify_shift_0101.py` | `k=12: claim verified (79 vertices, 298 edges)`; `k=7: … 3-colourable: False` | Lemma B.1 for $k\le12$ |
| `.venv/bin/python code/sh2_orientation_witness.py check data/sh2_8_multitree_orientation.json` | `Sh_2(8): 56 arcs, orientation of every edge exactly once; multitree: True` | Lemma C.2′, $N\le8$ |
| `.venv/bin/python code/verify_multitree.py` (a few seconds) | `n=2 e=0110 levels<=5: 88924 structures, edge-shape violations 0, non-multitree 0` and `n=2 e=0101 levels<=4: 3058 structures, non-multitree 56` | Lemma C.1 on small levels |
| `.venv/bin/python code/witness_special.py check data/witness_A_in_0110.json` | `… target graph with 7 vertices and 9 edges embeds: True` | graph $A$ is in the $0110$ class |
| `.venv/bin/python code/witness_special.py shift data/witness_A_in_0110.json 14` (about 10 s) | `target is a subgraph of Sh_2(14): False` | $A\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))$ |
| `.venv/bin/python code/shift_age.py "0-1,0-3,0-6,1-2,1-4,2-3,3-5,4-5,4-6"` | `subgraph of Sh_2(omega): False` | same, with an independent exact criterion |
| `.venv/bin/python code/cmp_shift_age.py 600 1` | `shift_age agrees with VF2 on 543 random connected triangle-free graphs (465 positive, 78 negative)` | the exact criterion of `shift_age.py` |
| `.venv/bin/python code/witness_special.py check data/witness_B_in_0101.json` | `… target graph with 10 vertices and 15 edges embeds: True` | graph $B$ is in the $0101$ class |
| `.venv/bin/python code/witness_special.py check data/witness_B_in_0110.json` | `… 378 vertices, 618 edges rebuilt from 10 operations; target graph with 10 vertices and 15 edges embeds: True` | graph $B$ is in the $0110$ class |
| `.venv/bin/python code/witness_special.py shift data/witness_B_in_0101.json 11` (about 20 s) | `target is a subgraph of Sh_2(11): False` | $B\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))$ |
| `.venv/bin/python code/kne.py 2 0110 5` | lines `0 1`, `1 3`, `2 17`, `3 167`, `4 2868`, `5 85868` (level sizes) | the generator |
| `.venv/bin/python code/interval_rep.py linedigraph 1` | three lines ending in `True` | Lemma C.5 on an example |
| `.venv/bin/python code/interval_rep.py check8` | `nest-representable: 84 of 84` | Lemma C.5, 8-vertex special graphs |
| `.venv/bin/python code/fastmatch.py selftest 3000` | `fastmatch agrees with networkx VF2 on 2009 random instances` | the subgraph matcher used below |
| `.venv/bin/python -W ignore code/special8.py 0110 100000 3 90` (about a minute) | `NOT FOUND (4):` followed by the graphs `#58`, `#65`, `#75`, `#80` | heuristic evidence, Section 7 |

The other scripts in `code/` are exploration tools; their outputs are in `data/` and are described in
`proof.md`, Section 7, and in `RESEARCH.md`.

## Reviews

Three independent reviews were done by fresh AI instances (Claude Opus 5.5), not by human
mathematicians. The first two received only the proof text, the sources and the code, not our conclusions;
the third checked Lemma C.5, which was added later.
- Review 1 found one serious error, now fixed: Theorem A(1) needs $2^{\aleph_0}<2^{\aleph_1}$ in the
  ground model.
- Review 2 found no fatal error, confirmed the proofs and reproduced the computations. It refuted a
  conjecture of the earlier version with an explicit graph, and raised fifteen minor points, all handled.
- Review 3 found Lemma C.5 correct, with touch-ups that were applied.

Each review, and what was done about each point, is in [`notes/`](notes/).

## How this was made

The literature search, the proofs, the code and the computations were done by Claude Opus 5.5
(Anthropic), working in Claude Code, at the request of Juan Rusakiewicz, who is responsible for the
submission. Formalisation in Lean was not attempted.

## References

The main sources: Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225
(arXiv math/9402213); Hajnal–Komjáth, Combinatorica 4 (1984) 47–52; Erdős, Contemp. Math. 65 (1987)
223–228. Full list in `proof.md`.
