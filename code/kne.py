"""Generator for the Komjath-Shelah classes K^{n,e} ("On Taylor's problem", arXiv math/9402213).

A structure is (m, tup, edges): points 0..m-1 (linear order), vertices = keys of tup,
tup[v] = (h_1(v) < ... < h_n(v) = v), edges = frozenset of (u, v) with u < v.
e is a string over {0,1} of length 2n with n zeros; position i (1-based) belongs to copy e[i-1].
"""
import itertools, sys
from functools import lru_cache

def base(n):
    return (n, {n-1: tuple(range(n))}, frozenset())

def canon(S):
    m, tup, edges = S
    return (m, tuple(sorted(tup.items())), tuple(sorted(edges)))

def from_canon(C):
    m, tups, edges = C
    return (m, dict(tups), frozenset(edges))

def remap(S, maps):
    """maps: list of point maps (dicts); returns union of images (vertices, edges)."""
    m, tup, edges = S
    newtup, newedges = {}, set()
    for f in maps:
        for v, t in tup.items():
            newtup[f[v]] = tuple(f[p] for p in t)
        for (u, v) in edges:
            a, b = f[u], f[v]
            newedges.add((min(a, b), max(a, b)))
    return newtup, newedges

def edgeless(S, x):
    """H +_x H: points < x shared, [x, m) duplicated as two consecutive copies."""
    m, tup, edges = S
    k = m - x
    f0 = {p: p for p in range(m)}
    f1 = {p: (p if p < x else p + k) for p in range(m)}
    nt, ne = remap(S, [f0, f1])
    return (m + k, nt, frozenset(ne))

def oneedge(S, y, e):
    """H *_y H for pattern e (string of 0/1 of length 2n)."""
    m, tup, edges = S
    n = len(tup[y])
    p = list(tup[y])  # p_1..p_n
    # intervals I_0=[0,p1), I_i=[p_i,p_{i+1}), I_n=[p_n,m)
    bounds = [0] + p + [m]
    I = [list(range(bounds[i], bounds[i+1])) for i in range(n+1)]
    a = [i+1 for i, c in enumerate(e) if c == '0']
    b = [i+1 for i, c in enumerate(e) if c == '1']
    assert len(a) == n and len(b) == n
    # positions 0..2n ; position 0 = I_0 shared; position pos holds copy c of interval j
    content = {0: (None, 0)}
    for j in range(n):
        content[a[j]] = (0, j+1)
        content[b[j]] = (1, j+1)
    f = [dict(), dict()]
    cur = 0
    for pos in range(2*n+1):
        c, j = content[pos]
        for q in I[j]:
            if c is None:
                f[0][q] = cur; f[1][q] = cur
            else:
                f[c][q] = cur
            cur += 1
    nt, ne = remap(S, f)
    a0, a1 = f[0][y], f[1][y]
    ne.add((min(a0, a1), max(a0, a1)))
    return (cur, nt, frozenset(ne))

def generate(n, e, T, cap=None):
    """All structures of K^{n,e}_t for t<=T (as canonical forms), level by level."""
    levels = [{canon(base(n))}]
    for t in range(T):
        nxt = set()
        for C in levels[-1]:
            S = from_canon(C)
            m, tup, edges = S
            for x in range(m):
                nxt.add(canon(edgeless(S, x)))
            for y in tup:
                nxt.add(canon(oneedge(S, y, e)))
            if cap and len(nxt) > cap:
                break
        levels.append(nxt)
    return levels

def graph_of(C):
    m, tups, edges = C
    verts = [v for v, _ in tups]
    return verts, list(edges)

if __name__ == '__main__':
    n = int(sys.argv[1]); e = sys.argv[2]; T = int(sys.argv[3])
    levels = generate(n, e, T)
    for t, L in enumerate(levels):
        print(t, len(L))
