"""List the missing k-vertex configurations of K^{2,0110} that are NOT explained by the proved
invariants: (T) triangle-free (Remark E.1), (M) the outer->inner orientation is a multitree (Lemma C.1(2)),
(I2) the out-neighbours (inner neighbours) of every vertex have pairwise disjoint intervals (Lemma C.4).
The callers only produce edges between strictly nested intervals, which is (I0) of proof.md (Lemma C.1(1));
`violates` does not test it."""
import sys, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate
from forbidden import sub_conf, candidates

def violates(conf):
    npts, V, E = conf
    k = len(V)
    adj = {i: set() for i in range(k)}
    for (i, j) in E: adj[i].add(j); adj[j].add(i)
    # (T) triangle-free
    for (i, j) in E:
        if adj[i] & adj[j]: return 'triangle'
    out = {i: [] for i in range(k)}
    for (i, j) in E:
        (a, b), (c, d) = V[i], V[j]
        if a < c: out[i].append(j)
        else: out[j].append(i)
    # (I2) disjoint intervals of out-neighbours
    for i in range(k):
        for j, l in itertools.combinations(out[i], 2):
            (a, b), (c, d) = V[j], V[l]
            if not (b < c or d < a): return 'outnbrs-not-disjoint'
    # (M) multitree: count directed paths
    order = sorted(range(k), key=lambda i: -V[i][1])  # arcs go to lower positions
    for s in range(k):
        cnt = {s: 1}
        for u in order:
            if u in cnt:
                for w in out[u]:
                    cnt[w] = cnt.get(w, 0) + cnt[u]
                    if cnt[w] > 1: return 'not-multitree'
    return None

def main():
    T, k = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    levels = generate(2, '0110', T)
    found = set()
    for L in levels:
        for C in L:
            m, tups, edges = C
            tup = dict(tups)
            for S in itertools.combinations(sorted(tup), k):
                found.add(sub_conf(tup, edges, S))
    cand = candidates('0110', k)
    missing = cand - found
    unexplained = [c for c in missing if violates(c) is None]
    bad = [c for c in found if violates(c) is not None]
    print('T', T, 'k', k, 'found', len(found), 'cand', len(cand), 'missing', len(missing),
          'unexplained', len(unexplained), 'found-but-violating(!)', len(bad), round(time.time()-t0, 1), 's')
    for c in sorted(unexplained, key=lambda c: (len(c[2]), c))[:60]:
        print(' unexplained', c)

if __name__ == '__main__':
    main()
