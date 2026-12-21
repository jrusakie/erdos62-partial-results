"""Find the minimal 'forbidden configurations' of a class K^{2,e}: enumerate all k-vertex
substructures (vertices + their pointer points, with order type and edges) of the structures at
levels <= T, and compare with all candidate k-vertex configurations in which every edge joins two
intervals [h1(x), x] in the relative position allowed by e (nested for 0110, crossing for 0101)."""
import sys, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate

def sub_conf(tup, edges, S):
    # S: tuple of vertices. points = vertices and their pointers.
    pts = sorted(set(S) | {tup[v][0] for v in S})
    idx = {p: i for i, p in enumerate(pts)}
    order = sorted(S)
    vmap = {v: i for i, v in enumerate(order)}
    conf_v = tuple((idx[tup[v][0]], idx[v]) for v in order)
    conf_e = tuple(sorted((min(vmap[u], vmap[v]), max(vmap[u], vmap[v])) for (u, v) in edges if u in vmap and v in vmap))
    return (len(pts), conf_v, conf_e)

def allowed(e, I, J):
    a, b = I; c, d = J
    if a > c: (a, b), (c, d) = (c, d), (a, b)
    if e == '0110': return a < c and d < b
    if e == '0101': return a < c < b < d
    raise ValueError

def candidates(e, k):
    """All k-vertex configurations up to order isomorphism with all edges allowed."""
    res = set()
    for npts in range(k + 1, 2 * k + 1):
        # choose which points are vertices: positions of k vertices among npts points; the rest
        # are pointers, each pointer used by at least one vertex, pointer < its vertex.
        for vpos in itertools.combinations(range(npts), k):
            ppos = [p for p in range(npts) if p not in vpos]
            for ptr in itertools.product(ppos, repeat=k):
                if any(ptr[i] >= vpos[i] for i in range(k)): continue
                if set(ptr) != set(ppos): continue
                conf_v = tuple(zip(ptr, vpos))
                pairs = [(i, j) for i in range(k) for j in range(i + 1, k)
                         if allowed(e, conf_v[i], conf_v[j])]
                for r in range(len(pairs) + 1):
                    for E in itertools.combinations(pairs, r):
                        res.add((npts, conf_v, tuple(sorted(E))))
    return res

def main():
    e, T, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    levels = generate(2, e, T)
    found = set()
    for L in levels:
        for C in L:
            m, tups, edges = C
            tup = dict(tups)
            for S in itertools.combinations(sorted(tup), k):
                found.add(sub_conf(tup, edges, S))
    cand = candidates(e, k)
    print('e', e, 'T', T, 'k', k, 'found', len(found), 'candidates', len(cand),
          'missing', len(cand - found), 'extra(!)', len(found - cand), round(time.time() - t0, 1), 's')
    for c in sorted(cand - found, key=lambda c: (len(c[2]), c)):
        print(' missing', c)

if __name__ == '__main__':
    main()
