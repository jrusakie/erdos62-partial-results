"""Step 2 (worker r of R): stream all children of the level-5 structures with index = r mod R,
compute the 2-cores of the non-bipartite components of L(D_H) and classify them with
ks.canonical_form.  Usage: python step2_level6.py r R"""
import sys, pickle, time, hashlib
from collections import Counter
from ks import children, line_cores, canonical_form, validate

r, R = int(sys.argv[1]), int(sys.argv[2])
L5 = pickle.load(open('level5.pkl', 'rb'))
t0 = time.time()
cache = {}
cls = {}
nchild = 0
nnonbip = 0
ninst = 0
maxm = maxe = 0
nested_ok = 0
digests = bytearray()
for i in range(r, len(L5), R):
    H = L5[i]
    for op, C in children(H):
        nchild += 1
        m, h, E = C
        nested_ok += validate(C)
        if m > maxm: maxm = m
        if len(E) > maxe: maxe = len(E)
        enc = bytes([m]) + bytes([x + 1 for x in h]) + bytes([z for e in E for z in e])
        digests += hashlib.blake2b(enc, digest_size=16).digest()
        cores = line_cores(C)
        if not cores:
            continue
        nnonbip += 1
        seen_here = set()
        for key in cores:
            ninst += 1
            c = cache.get(key)
            if c is None:
                c = canonical_form(*key)
                cache[key] = c
            d = cls.get(c)
            if d is None:
                cls[c] = d = {'n': c[0], 'nedges': len(c[1]), 'instances': 0,
                              'children': 0, 'example': (i, op), 'example_key': key}
            d['instances'] += 1
            if c not in seen_here:
                d['children'] += 1
                seen_here.add(c)
    if (i // R) % 5000 == 0:
        print("  worker %d: parent %d, children so far %d, classes %d, %.0fs"
              % (r, i, nchild, len(cls), time.time() - t0), flush=True)
out = {'r': r, 'R': R, 'nchild': nchild, 'nnonbip': nnonbip, 'ninst': ninst,
       'maxm': maxm, 'maxe': maxe, 'nested_ok': nested_ok, 'classes': cls,
       'ncache': len(cache), 'time': time.time() - t0}
pickle.dump(out, open('level6_part%d.pkl' % r, 'wb'), protocol=pickle.HIGHEST_PROTOCOL)
open('level6_digests%d.bin' % r, 'wb').write(bytes(digests))
print("worker %d done: children %d, with non-bipartite component %d, non-bipartite components %d, "
      "classes %d, exact keys %d, max points %d, max edges %d, nested %d, time %.1fs"
      % (r, nchild, nnonbip, ninst, len(cls), len(cache), maxm, maxe, nested_ok, time.time() - t0))
