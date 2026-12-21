"""Step 4: checks on the 312 data cores.
(c) each core: vertices exactly 0..n-1, simple, connected, min degree >= 2 (a 2-core),
    an explicit odd cycle (non-bipartite certificate), not 2-colourable by search,
    and an explicit proper 3-colouring (own DSATUR backtracking), verified edge by edge.
(d) each witness: rebuild the host from 'ops' with my operations (each op checked legal),
    then check the embedding: defined on every core vertex, injective, into U,
    and every core edge goes to an edge of X(H')."""
import json, time
from collections import Counter
from ks import BASE, apply_op, odd_cycle, check_cycle, colour, is_connected, _adjlist, validate

t0 = time.time()
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', '')  # the repository's data/
entries = []
for fn in ('line_cores_L5.json', 'line_cores_L6.json'):
    for k, e in enumerate(json.load(open(DATA + fn))):
        entries.append((fn, k, e))

bad = []
stats = Counter()
maxops = 0
maxm = 0
oplens = []
hostm = []
for fn, k, e in entries:
    es = [tuple(x) for x in e['edges']]
    n = 1 + max(max(a, b) for a, b in es)
    tag = '%s[%d]' % (fn, k)
    # ---- graph sanity
    if any(a == b for a, b in es) or len({tuple(sorted(x)) for x in es}) != len(es):
        bad.append((tag, 'loop or multi-edge'))
    else:
        stats['simple'] += 1
    if {v for x in es for v in x} != set(range(n)):
        bad.append((tag, 'vertex set not 0..n-1'))
    else:
        stats['vertex_set_ok'] += 1
    adj = _adjlist(n, es)
    adjset = [set(a) for a in adj]
    if not is_connected(n, adj):
        bad.append((tag, 'not connected'))
    else:
        stats['connected'] += 1
    if min(len(a) for a in adj) < 2:
        bad.append((tag, 'min degree < 2'))
    else:
        stats['mindeg2'] += 1
    # ---- (c) odd cycle + 3-colouring
    cyc = odd_cycle(n, adj)
    if cyc is None or not check_cycle(cyc, adjset):
        bad.append((tag, 'no verified odd cycle'))
    else:
        stats['odd_cycle_ok'] += 1
        stats['shortest_found_odd_cycle_max'] = max(stats['shortest_found_odd_cycle_max'], len(cyc))
    if colour(n, adj, 2) is not None:
        bad.append((tag, '2-colourable'))
    else:
        stats['not_2col'] += 1
    col = colour(n, adj, 3)
    if col is None:
        bad.append((tag, 'NOT 3-colourable'))
    else:
        if not (all(c in (0, 1, 2) for c in col) and all(col[a] != col[b] for a, b in es)):
            bad.append((tag, 'colouring invalid'))
        else:
            stats['3col_ok'] += 1
    # ---- (d) witness
    w = e['witness']
    H = BASE
    okops = True
    for op in w['ops']:
        kind, arg = op
        m, h, E = H
        if kind == 'E' and not (0 <= arg < m):
            okops = False; break
        if kind == 'O' and not (0 <= arg < m and h[arg] >= 0):
            okops = False; break
        if kind not in ('E', 'O'):
            okops = False; break
        H = apply_op(H, (kind, arg))
    if not okops:
        bad.append((tag, 'illegal op'))
        continue
    validate(H)
    m, h, E = H
    Eset = set(E)
    emb = w['embedding']
    if set(emb.keys()) != {str(v) for v in range(n)}:
        bad.append((tag, 'embedding domain wrong'))
        continue
    f = {int(a): b for a, b in emb.items()}
    if len(set(f.values())) != n:
        bad.append((tag, 'embedding not injective'))
    if not all(isinstance(f[v], int) and 0 <= f[v] < m and h[f[v]] >= 0 for v in range(n)):
        bad.append((tag, 'embedding leaves U'))
    if not all((min(f[a], f[b]), max(f[a], f[b])) in Eset for a, b in es):
        bad.append((tag, 'core edge not mapped to an edge'))
    else:
        stats['witness_ok'] += 1
    maxops = max(maxops, len(w['ops']))
    oplens.append(len(w['ops']))
    hostm.append(m)

print("entries:", len(entries))
print("simple: %d, vertex set 0..n-1: %d, connected: %d, min degree >= 2: %d"
      % (stats['simple'], stats['vertex_set_ok'], stats['connected'], stats['mindeg2']))
print("verified odd cycle (BFS, odd length, simple, consecutive adjacent): %d; 2-colouring search fails: %d"
      % (stats['odd_cycle_ok'], stats['not_2col']))
print("3-colourings found and verified:", stats['3col_ok'])
print("witnesses rebuilt and embeddings verified:", stats['witness_ok'])
print("ops per witness: min %d max %d; host points: min %d max %d"
      % (min(oplens), max(oplens), min(hostm), max(hostm)))
print("problems:", bad if bad else "none")
print("time %.1fs" % (time.time() - t0))
