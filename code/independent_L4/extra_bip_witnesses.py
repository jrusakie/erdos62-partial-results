"""Added by the main agent after the independent verification (not part of it).

Re-checks the witnesses of the bipartite 2-cores (data/line_cores_bip.json) with the verifier's own
operations (ks.py), which do not use code/kne.py. For each core: simple, vertices 0..n-1, connected, minimum
degree >= 2 and an explicit proper 2-colouring (ks.colour); the host is rebuilt from 'ops' (each operation
checked legal, the result validated) and the embedding is checked as in step4_data.py: defined on every core
vertex, injective, into U, and every core edge goes to an edge of the host's graph.
"""
import json, os, sys, time
from ks import BASE, apply_op, colour, is_connected, _adjlist, validate

t0 = time.time()
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', '')
fn = sys.argv[1] if len(sys.argv) > 1 else DATA + 'line_cores_bip.json'
items = json.load(open(fn))
bad = []
good = 0
for k, e in enumerate(items):
    es = [tuple(x) for x in e['edges']]
    n = 1 + max(max(a, b) for a, b in es)
    if any(a == b for a, b in es) or len({tuple(sorted(x)) for x in es}) != len(es):
        bad.append((k, 'loop or multi-edge')); continue
    if {v for x in es for v in x} != set(range(n)):
        bad.append((k, 'vertex set not 0..n-1')); continue
    adj = _adjlist(n, es)
    if not is_connected(n, adj) or min(len(a) for a in adj) < 2:
        bad.append((k, 'not a connected graph of minimum degree >= 2')); continue
    col = colour(n, adj, 2)
    if col is None or not all(col[a] != col[b] for a, b in es):
        bad.append((k, 'no proper 2-colouring')); continue
    w = e['witness']
    H = BASE
    ok = True
    for kind, arg in w['ops']:
        m, h, E = H
        if kind not in ('E', 'O') or not (0 <= arg < m) or (kind == 'O' and h[arg] < 0):
            ok = False; break
        H = apply_op(H, (kind, arg))
    if not ok:
        bad.append((k, 'illegal op')); continue
    validate(H)
    m, h, E = H
    Eset = set(E)
    emb = w['embedding']
    if set(emb.keys()) != {str(v) for v in range(n)}:
        bad.append((k, 'embedding domain wrong')); continue
    f = {int(a): b for a, b in emb.items()}
    if len(set(f.values())) != n or not all(isinstance(f[v], int) and 0 <= f[v] < m and h[f[v]] >= 0
                                            for v in range(n)):
        bad.append((k, 'embedding not injective or leaves U')); continue
    if not all((min(f[a], f[b]), max(f[a], f[b])) in Eset for a, b in es):
        bad.append((k, 'core edge not mapped to an edge')); continue
    good += 1
print('bipartite cores:', len(items), '| connected, minimum degree >= 2, 2-coloured, witness rebuilt with ks.py '
      'and embedding verified:', good)
print('problems:', bad if bad else 'none')
print('time %.1fs' % (time.time() - t0))
