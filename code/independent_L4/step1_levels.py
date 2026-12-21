"""Step 1: levels 0..5, children count of level 5, and L(D_H) cores for levels <= 5.
Outputs level5.pkl (list of level-5 structures) and classes_le5.pkl."""
import pickle, time, sys
from collections import Counter, defaultdict
from ks import (BASE, children, edgeless_literal, one_edge_literal, validate,
                line_cores, canonical_form)

t0 = time.time()
levels = [[BASE]]
with_rep = []
for t in range(5):
    seen = {}
    tot = 0
    for H in levels[t]:
        for op, C in children(H):
            tot += 1
            if C not in seen:
                seen[C] = None
    with_rep.append(tot)
    levels.append(list(seen))
sizes = [len(L) for L in levels]
print("level sizes 0..5:", sizes, " total:", sum(sizes))
print("children with repetition of levels 0..4:", with_rep)
n6 = sum(H[0] + sum(1 for v in H[1] if v >= 0) for H in levels[5])
print("children of level 5 with repetitions (sum of m + |U|):", n6)
print("enumeration time %.1fs" % (time.time() - t0))

# cross-check operations with the literal block-label implementation (all children of levels 0..4)
t1 = time.time()
ncheck = 0
for t in range(5):
    for H in levels[t]:
        m, h, E = H
        for op, C in children(H):
            if op[0] == 'E':
                L = edgeless_literal(H, op[1])
            else:
                L = one_edge_literal(H, op[1])
            assert L == C, (H, op)
            ncheck += 1
print("literal implementation agrees on all %d children of levels 0..4 (%.1fs)" % (ncheck, time.time() - t1))

# validation + nesting property (Lemma C.1(1)) on all structures of levels <= 5
nn = 0
for t in range(6):
    for H in levels[t]:
        nn += validate(H)
print("structures with pointers/edges valid: all %d; nested (h1(b)<h1(a) for every edge a<b): %d"
      % (sum(sizes), nn))

# overlaps between levels
allsets = [set(L) for L in levels]
for s in range(6):
    for t in range(s + 1, 6):
        k = len(allsets[s] & allsets[t])
        if k:
            print("  overlap level %d & level %d: %d" % (s, t, k))
print("distinct structures in levels 0..5 together:", len(set().union(*allsets)))
mx = [max(H[0] for H in L) for L in levels]
mxe = [max(len(H[2]) for H in L) for L in levels]
print("max points per level:", mx, " max edges per level:", mxe)

# analysis
t2 = time.time()
cache = {}
cls = {}          # cert -> dict
lvl_stats = []
for t in range(6):
    nonbip_structs = 0
    inst = 0
    certs_here = set()
    for i, H in enumerate(levels[t]):
        cores = line_cores(H)
        if cores:
            nonbip_structs += 1
        for key in cores:
            inst += 1
            c = cache.get(key)
            if c is None:
                c = canonical_form(*key)
                cache[key] = c
            certs_here.add(c)
            d = cls.get(c)
            if d is None:
                cls[c] = d = {'first_level': t, 'n': c[0], 'nedges': len(c[1]),
                              'example': (t, i), 'count': Counter()}
            d['count'][t] += 1
    lvl_stats.append((t, nonbip_structs, inst, len(certs_here)))
    print("level %d: structures with a non-bipartite component of L(D_H): %d, "
          "non-bipartite components: %d, distinct 2-cores (iso classes): %d"
          % (t, nonbip_structs, inst, len(certs_here)))
print("analysis time %.1fs, distinct exact keys %d" % (time.time() - t2, len(cache)))
for c, d in sorted(cls.items(), key=lambda kv: (kv[1]['n'], kv[0])):
    print("  class n=%d e=%d first_level=%d instances=%s"
          % (d['n'], d['nedges'], d['first_level'], dict(d['count'])))

with open('level5.pkl', 'wb') as f:
    pickle.dump(levels[5], f, protocol=pickle.HIGHEST_PROTOCOL)
with open('classes_le5.pkl', 'wb') as f:
    pickle.dump({'classes': cls, 'lvl_stats': lvl_stats, 'sizes': sizes, 'n6': n6,
                 'levels_le4': levels[:5]}, f, protocol=pickle.HIGHEST_PROTOCOL)
print("total time %.1fs" % (time.time() - t0))
