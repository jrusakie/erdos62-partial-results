"""Iterate the one-edge amalgamation always at y^eps, eps = 1 - e[0] (copy whose first block
comes second), starting from the base vertex.  Report sizes, chromatic number and odd girth."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, remap
from graphs import adj_of, chromatic, odd_girth

def oneedge_maps(S, y, e):
    m, tup, edges = S
    n = len(tup[y]); p = list(tup[y])
    bounds = [0] + p + [m]
    I = [list(range(bounds[i], bounds[i+1])) for i in range(n+1)]
    a = [i+1 for i, c in enumerate(e) if c == '0']; b = [i+1 for i, c in enumerate(e) if c == '1']
    content = {0: (None, 0)}
    for j in range(n):
        content[a[j]] = (0, j+1); content[b[j]] = (1, j+1)
    f = [dict(), dict()]; cur = 0
    for pos in range(2*n+1):
        c, j = content[pos]
        for q in I[j]:
            if c is None: f[0][q] = cur; f[1][q] = cur
            else: f[c][q] = cur
            cur += 1
    nt, ne = remap(S, f)
    ne.add((min(f[0][y], f[1][y]), max(f[0][y], f[1][y])))
    return (cur, nt, frozenset(ne)), f

if __name__ == '__main__':
    e = sys.argv[1]; K = int(sys.argv[2])
    eps = 1 - int(e[0])
    n = len(e) // 2
    S = base(n); y = n - 1
    for k in range(1, K + 1):
        S, f = oneedge_maps(S, y, e)
        y = f[eps][y]
        m, tup, edges = S
        A = adj_of(list(tup), list(edges))
        chi = chromatic(A, 6) if len(tup) <= 400 else None
        print(f'e={e} k={k} points={m} vertices={len(tup)} edges={len(edges)} chi={chi} oddgirth={odd_girth(A)}', flush=True)
