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
   through an explicit iteration.
3. **Theorem C.** The classes for "nested" patterns, such as $0110$, consist of *special* graphs in the
   sense of Hajnal–Komjáth: graphs with an acyclic orientation in which any two vertices are joined by at
   most one directed path. Moreover, $\mathrm{Sh}_2(N)$ is special iff $N\le 8$. So the smallest
   $4$-chromatic shift graph $\mathrm{Sh}_2(9)$ lies in no nested class, and no common shift graph can
   prove $Q^*$.
4. **Proposition D (ZFC).** Two graphs of the form $\Gamma_i\times K_{\aleph_1}$ with $\chi(\Gamma_i)=\aleph_1$
   have common subgraphs of every chromatic number $k\le\aleph_0$.
5. **Proposition E.** The "sequential" classes contain all finite graphs; all other classes are
   triangle-free. Hence, for $n\le2$, everything reduces to one finite question: does the $0110$ class
   contain a $4$-chromatic subgraph of $\mathrm{Sh}_2(\omega)$?
6. **Computer.** A 7-vertex special graph lies in the $0110$ class but not in
   $\mathrm{Age}(\mathrm{Sh}_2(\omega))$.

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
| `.venv/bin/python code/verify_multitree.py` (about a minute) | `n=2 e=0110 levels<=5: 88924 structures, edge-shape violations 0, non-multitree 0` and `n=2 e=0101 levels<=4: 3058 structures, non-multitree 56` | Lemma C.1 on small levels |
| `.venv/bin/python code/witness_special.py check data/witness_A_in_0110.json` | `… target graph with 7 vertices and 9 edges embeds: True` | graph $A$ is in the $0110$ class |
| `.venv/bin/python code/witness_special.py shift data/witness_A_in_0110.json 14` (about 10 s) | `target is a subgraph of Sh_2(14): False` | $A\notin\mathrm{Age}(\mathrm{Sh}_2(\omega))$ |
| `.venv/bin/python code/shift_age.py "0-1,0-3,0-6,1-2,1-4,2-3,3-5,4-5,4-6"` | `subgraph of Sh_2(omega): False` | same, with an independent exact criterion |
| `.venv/bin/python code/kne.py 2 0110 5` | lines `0 1`, `1 3`, `2 17`, `3 167`, `4 2868`, `5 85868` (level sizes) | the generator |

The other scripts in `code/` are exploration tools; their outputs are in `data/` and are described in
`proof.md`, Section 7, and in `RESEARCH.md`.

## Reviews

Two independent reviews were done by fresh AI instances (Claude Opus 5.5) that received only the proof
text, the sources and the code, not our conclusions. The first found one serious error, which is now fixed:
Theorem A(1) needs $2^{\aleph_0}<2^{\aleph_1}$ in the ground model. See [`notes/`](notes/).

## How this was made

The literature search, the proofs, the code and the computations were done by Claude Opus 5.5
(Anthropic), working in Claude Code, at the request of Juan Rusakiewicz, who is responsible for the
submission. Formalisation in Lean was not attempted.

## References

The main sources: Komjáth–Shelah, *On Taylor's problem*, Acta Math. Hungar. 70 (1996) 217–225
(arXiv math/9402213); Hajnal–Komjáth, Combinatorica 4 (1984) 47–52; Erdős, Contemp. Math. 65 (1987)
223–228. Full list in `proof.md`.
