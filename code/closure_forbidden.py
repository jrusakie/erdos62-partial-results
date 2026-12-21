"""Minimal forbidden 4- and 5-vertex configurations of K^{2,0110} derived from the closure C_5.

proof.md, Section 4A.  A configuration is *sub-realizable* if some configuration of the closure has the
same order type (points, pointers, vertex points) and a superset of its edges.  By Lemma 4A.1 a
configuration that is not sub-realizable occurs in no structure, and neither does any configuration with
the same order type and more edges.  This script lists, for every order type with 2 to 5 vertices, the
edge-minimal configurations that are not sub-realizable, and keeps those that are not already excluded
  - by (I0) edges only between strictly nested intervals (Lemma C.1(1)),
  - by (I2) disjoint intervals for out-neighbours (Lemma C.4), or by the multitree property or triangles,
    which follow (forbidden_filter.py),
  - (for 5 vertices) by a 4-vertex sub-configuration that is not sub-realizable.
For 2 and 3 vertices the list is empty, so (I0), (I2) and the 4- and 5-vertex lists together say exactly
which representations are 5-admissible (rep5.py).

Usage:  closure_forbidden.py data/closure_C5.jsonl.gz data/forbidden45.json
"""
import sys, itertools, json, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from closure import load
from forbidden_filter import violates


def nested(I, J):
    (a, b), (c, d) = I, J
    if a > c: (a, b), (c, d) = (c, d), (a, b)
    return a < c and d < b


def order_types(k):
    """All order types of k vertices: npts points, k of them vertex points (sorted), the others
    pointers, every pointer used, pointer < point."""
    for npts in range(k + 1, 2 * k + 1):
        for vpos in itertools.combinations(range(npts), k):
            ppos = [p for p in range(npts) if p not in vpos]
            for ptr in itertools.product(ppos, repeat=k):
                if any(ptr[i] >= vpos[i] for i in range(k)) or set(ptr) != set(ppos): continue
                yield npts, tuple(zip(ptr, vpos))


def restrict(npts, V, E, keep):
    pts = sorted(set(p for i in keep for p in V[i])); idx = {p: j for j, p in enumerate(pts)}
    order = sorted(keep, key=lambda i: V[i][1]); vm = {i: j for j, i in enumerate(order)}
    nv = tuple((idx[V[i][0]], idx[V[i][1]]) for i in order)
    ne = tuple(sorted((min(vm[i], vm[j]), max(vm[i], vm[j])) for (i, j) in E if i in vm and j in vm))
    return (len(pts), nv, ne)


def main():
    C = load(sys.argv[1]); out = sys.argv[2]; t0 = time.time()
    BY = {}
    for c in C: BY.setdefault((c[0], c[1]), []).append(frozenset(c[2]))
    def subreal(c):
        return any(set(c[2]) <= M for M in BY.get((c[0], c[1]), ()))
    result = []
    for k in (2, 3, 4, 5):
        types = absent = 0; minimal = []
        for npts, V in order_types(k):
            types += 1
            maxes = BY.get((npts, V), [])
            if not maxes: absent += 1
            pairs = [(i, j) for i in range(k) for j in range(i + 1, k) if nested(V[i], V[j])]
            found = []
            for r in range(0, len(pairs) + 1):
                for Es in itertools.combinations(pairs, r):
                    S = set(Es)
                    if any(f <= S for f in found): continue
                    if any(S <= M for M in maxes): continue
                    found.append(frozenset(S))          # edge-minimal, not sub-realizable
                    conf = (npts, V, tuple(sorted(Es)))
                    if violates(conf) is not None: continue
                    if k == 5 and not all(subreal(restrict(npts, V, conf[2], keep))
                                          for keep in itertools.combinations(range(5), 4)):
                        continue
                    minimal.append(conf)
        print(f'{k} vertices: {types} order types, {absent} absent from the closure, '
              f'{len(minimal)} new minimal forbidden configurations', flush=True)
        result += minimal
    json.dump(result, open(out, 'w'))
    print('written', len(result), 'configurations to', out, round(time.time() - t0), 's')
    for c in result: print(' ', c)


if __name__ == '__main__':
    main()
