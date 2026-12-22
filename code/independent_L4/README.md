# Independent check of Computation L.4

This folder holds the code of the independent verification of Computation L.4 (`proof.md`, Section 4):
Conjecture L for the structures of $`\mathcal K^{2,0110}`$ of level at most $`6`$. A fresh Claude Opus 5.5
instance wrote it from the definitions in `proof.md` (Sections 1.4 and 4) and the two data files only. It did
not read `code/line_cores.py`, `code/verify_line_witness.py`, `code/kne.py` or our logs, and it uses none of
our code. Its report is `notes/independent_verification_L4.md`. The only change made here is that the data
folder is found relative to this folder instead of through an absolute path.

Run the steps from an empty scratch folder (they write `*.pkl` and `*.bin` files to the current directory),
with the repository's Python (networkx and numpy are needed):

```bash
mkdir -p /tmp/l4 && cd /tmp/l4
P=/path/to/Erdos62/.venv/bin/python; D=/path/to/Erdos62/code/independent_L4
$P $D/test_canon.py                    # the canonical form: invariance and agreement with networkx VF2
$P $D/step1_levels.py                  # levels 0..5, their sizes and overlaps, and their 2-cores
$P $D/step2_level6.py 0 2 & $P $D/step2_level6.py 1 2 & wait    # the children of level 5 (about 30 s)
$P $D/step3_merge.py                   # classes up to isomorphism, compared with data/line_cores_L*.json
$P $D/step4_data.py                    # odd cycles, 3-colourings, and the witnesses rebuilt from 'ops'
$P $D/step5_crosscheck.py -1 1; $P $D/step5_crosscheck.py 0 2 & $P $D/step5_crosscheck.py 1 2 & wait
$P $D/step5_merge.py                   # a second pass with networkx (about 10 minutes per worker)
```

Expected results (logs in `data/line_cores_independent.log`):

- `step1_levels.py`: `level sizes 0..5: [1, 3, 17, 167, 2868, 85868]  total: 88924`,
  `distinct structures in levels 0..5 together: 88303`, no non-bipartite component below level 5, and 8
  classes at level 5.
- `step3_merge.py`: `new at level 6: 304`, `data L5 == my level-5 classes: True | data L6 == my new level-6
  classes: True` and `my classes not in data: 0 | data cores not found by me: 0`.
- `step4_data.py`: `3-colourings found and verified: 312`, `witnesses rebuilt and embeddings verified: 312`
  and `problems: none`.
- `step5_merge.py`: `mismatches: 0 | children checked: 4479282`.

## Added afterwards

`extra_bip_witnesses.py` was written by us (the main agent) after the verification, not by the verifier. The
bipartite 2-cores of Computation L.4 got witnesses later (`data/line_cores_bip.json`); this script re-checks
them with the verifier's operations in `ks.py`, which do not use `code/kne.py`:

```bash
$P $D/extra_bip_witnesses.py           # expected: ... embedding verified: 437, and problems: none
```
