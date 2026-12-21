"""Step 3: merge the level-6 workers, classify, and compare with the data files.
 - every class found is isomorphic to one of the 312 data cores and vice versa,
   the 8 at level 5 = line_cores_L5.json, the new ones at level 6 = line_cores_L6.json;
 - pairwise non-isomorphism of all classes re-checked with networkx VF2 (independent of
   ks.canonical_form), and every class<->data match re-checked with VF2 on the raw core
   as found in a structure;
 - extra: the 'structure' / 'parent'+'op' fields of the data are re-derived with my code."""
import json, pickle, glob, itertools, time
from collections import Counter, defaultdict
import numpy as np
import networkx as nx
from ks import canonical_form, line_cores, apply_op

t0 = time.time()
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', '')  # the repository's data/
le5 = pickle.load(open('classes_le5.pkl', 'rb'))
L5 = pickle.load(open('level5.pkl', 'rb'))
parts = [pickle.load(open(f, 'rb')) for f in sorted(glob.glob('level6_part*.pkl'))]
R = parts[0]['R']
assert sorted(p['r'] for p in parts) == list(range(R))

# ---- (a) children count and distinct level-6 structures
nchild = sum(p['nchild'] for p in parts)
print("level-6 children with repetitions:", nchild, "(claim 4,479,282):", nchild == 4479282)
dig = b''.join(open('level6_digests%d.bin' % r, 'rb').read() for r in range(R))
arr = np.frombuffer(dig, dtype='V16')
print("distinct level-6 structures (128-bit blake2b of the encoding):", len(np.unique(arr)))
print("all level-6 children valid; nested property holds in", sum(p['nested_ok'] for p in parts),
      "; max points", max(p['maxm'] for p in parts), "; max edges", max(p['maxe'] for p in parts))
print("level-6 children with a non-bipartite component:", sum(p['nnonbip'] for p in parts),
      "; non-bipartite components:", sum(p['ninst'] for p in parts),
      "; worker times:", [round(p['time'], 1) for p in parts])

# ---- (b) classes
for (t, nb, inst, ncls) in le5['lvl_stats']:
    print("level %d: structures with non-bipartite component %d, classes %d" % (t, nb, ncls))
assert all(ncls == 0 for (t, nb, inst, ncls) in le5['lvl_stats'] if t <= 4)
C5 = {c: d for c, d in le5['classes'].items()}
assert all(d['first_level'] == 5 for d in C5.values())
C6 = {}
for p in parts:
    for c, d in p['classes'].items():
        e = C6.get(c)
        if e is None:
            C6[c] = dict(d)
        else:
            e['instances'] += d['instances']
            e['children'] += d['children']
new6 = {c: d for c, d in C6.items() if c not in C5}
print("classes at level 5: %d; classes at level 6: %d; level-5 classes also at level 6: %d; "
      "new at level 6: %d" % (len(C5), len(C6), len(set(C5) & set(C6)), len(new6)))
ns = sorted(d['n'] for d in new6.values())
print("new level-6 classes: vertices %d..%d, edges %d..%d" % (ns[0], ns[-1],
      min(d['nedges'] for d in new6.values()), max(d['nedges'] for d in new6.values())))
print("level-5 classes: vertices", sorted(d['n'] for d in C5.values()))
print("histogram of vertex counts (new level-6):", sorted(Counter(ns).items()))

# raw example graph for each class (as found in a structure, before canonical relabelling)
raw = {}
for c, d in C5.items():
    t, i = d['example']
    H = L5[i]
    for key in line_cores(H):
        if canonical_form(*key) == c:
            raw[c] = key
            break
for c, d in C6.items():
    raw.setdefault(c, d['example_key'])
assert all(c in raw for c in list(C5) + list(C6))


def G(n, edges):
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(edges)
    return g


def inv(n, edges):
    deg = Counter()
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    return (n, len(edges), tuple(sorted(deg[v] for v in range(n))))


# pairwise non-isomorphism of all classes found (level <= 6) with VF2
allc = list(C5) + [c for c in C6 if c not in C5]
byinv = defaultdict(list)
for c in allc:
    byinv[inv(*raw[c])].append(c)
npairs = 0
for k, lst in byinv.items():
    for a, b in itertools.combinations(lst, 2):
        npairs += 1
        assert not nx.is_isomorphic(G(*raw[a]), G(*raw[b])), "two classes isomorphic!"
print("VF2: all %d found classes pairwise non-isomorphic (%d pairs with equal n, e, degree sequence)"
      % (len(allc), npairs))

# ---- comparison with the data files
def load(fn):
    out = []
    for e in json.load(open(DATA + fn)):
        es = sorted(tuple(sorted(x)) for x in e['edges'])
        n = 1 + max(max(x) for x in es)
        out.append((n, es, e))
    return out

D5, D6 = load('line_cores_L5.json'), load('line_cores_L6.json')
cd5 = [canonical_form(n, es) for n, es, _ in D5]
cd6 = [canonical_form(n, es) for n, es, _ in D6]
print("data: %d + %d cores; distinct certificates: %d" % (len(cd5), len(cd6), len(set(cd5 + cd6))))
print("data L5 == my level-5 classes:", set(cd5) == set(C5), "| data L6 == my new level-6 classes:",
      set(cd6) == set(new6))
print("my classes not in data:", len(set(allc) - set(cd5 + cd6)),
      "| data cores not found by me:", len(set(cd5 + cd6) - set(allc)))
# VF2 confirmation of each match on the raw graphs
ok = 0
for (n, es, _), c in zip(D5 + D6, cd5 + cd6):
    if c in raw:
        ok += nx.is_isomorphic(G(n, es), G(*raw[c]))
print("VF2: data core isomorphic to the raw core of its matched class: %d of %d" % (ok, len(cd5 + cd6)))
# VF2 pairwise non-isomorphism inside the data files
byinv = defaultdict(list)
for idx, (n, es, _) in enumerate(D5 + D6):
    byinv[inv(n, es)].append(idx)
DD = D5 + D6
npairs = 0
for k, lst in byinv.items():
    for a, b in itertools.combinations(lst, 2):
        npairs += 1
        assert not nx.is_isomorphic(G(*DD[a][:2]), G(*DD[b][:2]))
print("VF2: the 312 data cores are pairwise non-isomorphic (%d pairs needed VF2)" % npairs)
# where are the level-5 data cores among the levels? (vertex counts)
print("data L5 vertex counts:", sorted(n for n, _, _ in D5),
      "| data L6 vertex counts: %d..%d" % (min(n for n, _, _ in D6), max(n for n, _, _ in D6)))

# ---- extra: re-derive the producing structures stored in the data files
def parse(s):
    m, verts, edges = s
    h = [-1] * m
    for v, hs in verts:
        assert hs[-1] == v and len(hs) == 2
        h[v] = hs[0]
    return (m, tuple(h), tuple(sorted(tuple(sorted(e)) for e in edges)))

S5 = set(L5)
good5 = good6 = 0
for (n, es, e), c in zip(D5, cd5):
    H = parse(e['structure'])
    good5 += (H in S5) and any(canonical_form(*k) == c for k in line_cores(H))
for (n, es, e), c in zip(D6, cd6):
    P = parse(e['parent'])
    C = apply_op(P, tuple(e['op']))
    good6 += (P in S5) and any(canonical_form(*k) == c for k in line_cores(C))
print("extra: data 'structure' is a level-5 structure of mine whose L(D_H) has that core: %d/8; "
      "'parent' is level-5 and parent+op has that core: %d/304" % (good5, good6))

summary = {'C5': {repr(c): {k: v for k, v in d.items() if k != 'count'} for c, d in C5.items()},
           'new6': {repr(c): {k: v for k, v in d.items() if k != 'example_key'} for c, d in new6.items()}}
json.dump({k: {kk: {kkk: (vvv if not isinstance(vvv, tuple) else list(vvv)) for kkk, vvv in vv.items()}
               for kk, vv in v.items()} for k, v in summary.items()},
          open('classes_summary.json', 'w'), default=str)
print("time %.1fs" % (time.time() - t0))
