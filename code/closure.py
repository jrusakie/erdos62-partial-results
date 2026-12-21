"""The closure C_k: a rigorous over-approximation of the k-vertex configurations of K^{2,0110}.

proof.md, Section 4A.  A *configuration* is (npts, V, E): points 0..npts-1, V = tuple of
(pointer, point) per vertex, sorted by point, E = sorted edges (i, j), i < j, as indices into V.
Pointers of different vertices may coincide; a pointer is never a vertex point.

C_k is the least set that contains the configuration of the base vertex, (2, ((0, 1),), ()), and is
closed under
  (R) restriction to at most k vertices;
  (E) edgeless doubling at any cut of the point order (then (R));
  (O) one-edge doubling at a vertex of the configuration, which adds the new edge (then (R));
  (P) for configurations with exactly k vertices only: one-edge doubling at a "phantom" vertex whose
      pointer is an existing pointer or a new point, and whose point is a new point after it; only the
      copies of the configuration's own vertices are kept (then (R)).
Lemma 4A.1 of proof.md: every configuration of at most k vertices of every structure lies in C_k.

Usage:  closure.py K OUT.json.gz [PROCESSES]
Output: one JSON list [npts, V, E] per line, sorted; the log prints the counts per number of vertices
and the SHA-256 of the sorted list.  K=5 with 6 processes takes about 9 minutes.
"""
import sys, itertools, time, json, gzip, hashlib
from multiprocessing import Pool


def canon(V, E, keep):
    pts = sorted(set(x for i in keep for x in V[i]))
    idx = {x: j for j, x in enumerate(pts)}
    order = sorted(keep, key=lambda i: V[i][1])
    vm = {i: j for j, i in enumerate(order)}
    nv = tuple((idx[V[i][0]], idx[V[i][1]]) for i in order)
    ne = tuple(sorted((min(vm[i], vm[j]), max(vm[i], vm[j])) for (i, j) in E if i in vm and j in vm))
    return (len(pts), nv, ne)


def restrictions(V, E, k):
    out = set()
    for r in range(1, min(k, len(V)) + 1):
        for keep in itertools.combinations(range(len(V)), r):
            out.add(canon(V, E, keep))
    return out


def edgeless(conf, c):
    """H +_x H where the cut x lies just after the first c points of the configuration:
    points < c are shared (W), the others are duplicated, W < V_0 < V_1."""
    npts, CV, CE = conf
    def key(x, eps):
        return (0, x, 0) if x < c else (1, eps, x)
    V = []; E = set(); copies = {}
    for i, (p, q) in enumerate(CV):
        if q < c:
            copies[i] = (len(V), len(V)); V.append((key(p, 0), key(q, 0)))
        else:
            a = len(V); V.append((key(p, 0), key(q, 0)))
            b = len(V); V.append((key(p, 1), key(q, 1)))
            copies[i] = (a, b)
    for (i, j) in CE:
        E.add((copies[i][0], copies[j][0])); E.add((copies[i][1], copies[j][1]))
    return V, E


def oneedge(conf, py, qy, y_index):
    """H *_y H for e = 0110, with p(y) = py and y = qy (numbers comparable with the points; a phantom
    uses half-integers for new points).  Blocks W < M^0 < M^1 < T^1 < T^0 with W = [min, p(y)),
    M = [p(y), y), T = [y, max].  If y_index is not None, y is that vertex and the edge y^0 y^1 is added."""
    npts, CV, CE = conf
    def key(x, eps):
        if x < py: return (0, x)
        if x < qy: return (1 + eps, x)          # M^0 -> 1, M^1 -> 2
        return (4 - eps, x)                     # T^1 -> 3, T^0 -> 4
    V = []; E = set(); copies = {}
    for i, (p, q) in enumerate(CV):
        if q < py:
            copies[i] = (len(V), len(V)); V.append((key(p, 0), key(q, 0)))
        else:
            a = len(V); V.append((key(p, 0), key(q, 0)))
            b = len(V); V.append((key(p, 1), key(q, 1)))
            copies[i] = (a, b)
    for (i, j) in CE:
        E.add((copies[i][0], copies[j][0])); E.add((copies[i][1], copies[j][1]))
    if y_index is not None:
        a, b = copies[y_index]; E.add((a, b))
    return V, E


def successors(conf, k):
    npts, CV, CE = conf
    out = set()
    for c in range(npts + 1):                                   # (E)
        V, E = edgeless(conf, c); out |= restrictions(V, E, k)
    for yi, (p, q) in enumerate(CV):                            # (O)
        V, E = oneedge(conf, p, q, yi); out |= restrictions(V, E, k)
    if len(CV) < k:
        return out
    ptrs = sorted(set(p for (p, q) in CV))                      # (P), only at maximal size
    pchoices = list(ptrs) + [g - 0.5 for g in range(npts + 1)]
    for py in pchoices:
        for g in range(npts + 1):
            qy = g - 0.5
            # qy == py would be a phantom whose two new points lie in the same gap g.  Definition 4A.0
            # allows it, but then M = [pi, eta) contains no point, the blocks are W < T^1 < T^0, and the
            # result is c +_g c with the copies swapped, which rule (E) already produces.
            if qy <= py: continue
            V, E = oneedge(conf, py, qy, None)
            out |= restrictions(V, E, k)
    return out


K = None
def _init(k):
    global K
    K = k


def _work(chunk):
    out = set()
    for c in chunk: out |= successors(c, K)
    return out


def closure(k, nproc=1, log=print):
    global K
    K = k
    base = (2, ((0, 1),), ())
    C = {base}; frontier = [base]; t0 = time.time(); rnd = 0
    pool = Pool(nproc, initializer=_init, initargs=(k,)) if nproc > 1 else None
    try:
        while frontier:
            if pool:
                chunks = [frontier[i::nproc * 8] for i in range(nproc * 8)]
                new = set()
                for s in pool.imap_unordered(_work, chunks): new |= s
            else:
                new = _work(frontier)
            new -= C
            C |= new; frontier = sorted(new); rnd += 1
            log(f'round {rnd} total {len(C)} new {len(new)} sizes {sizes(C)} {round(time.time() - t0)} s')
    finally:
        if pool: pool.close()
    return C


def sizes(C):
    by = {}
    for c in C: by[len(c[1])] = by.get(len(c[1]), 0) + 1
    return sorted(by.items())


def digest(C):
    h = hashlib.sha256()
    for c in sorted(C): h.update((json.dumps(c) + '\n').encode())
    return h.hexdigest()


def save(C, path):
    with gzip.open(path, 'wt') as f:
        for c in sorted(C): f.write(json.dumps(c) + '\n')


def load(path):
    C = set()
    with gzip.open(path, 'rt') as f:
        for line in f:
            npts, V, E = json.loads(line)
            C.add((npts, tuple(tuple(v) for v in V), tuple(tuple(e) for e in E)))
    return C


if __name__ == '__main__':
    k, out = int(sys.argv[1]), sys.argv[2]
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    C = closure(k, nproc, log=lambda s: print(s, flush=True))
    save(C, out)
    print('sizes', sizes(C))
    print('sha256', digest(C))
