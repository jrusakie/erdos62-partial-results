"""Small graph utilities: k-colourability (DSATUR backtracking), odd girth, triangles."""
from collections import deque

def adj_of(verts, edges):
    A = {v: set() for v in verts}
    for u, v in edges:
        A[u].add(v); A[v].add(u)
    return A

def colorable(A, k):
    """Return a proper k-colouring dict or None. Backtracking with DSATUR order."""
    verts = list(A)
    col = {}
    def choose():
        best, bkey = None, None
        for v in verts:
            if v in col: continue
            sat = len({col[u] for u in A[v] if u in col})
            key = (sat, len(A[v]))
            if bkey is None or key > bkey:
                best, bkey = v, key
        return best
    def rec():
        v = choose()
        if v is None: return True
        used = {col[u] for u in A[v] if u in col}
        maxc = max(col.values(), default=-1)
        for c in range(min(k, maxc + 2)):   # symmetry breaking
            if c in used: continue
            col[v] = c
            if rec(): return True
            del col[v]
        return False
    return dict(col) if rec() else None

def chromatic(A, kmax=10):
    if not any(A.values()): return 1 if A else 0
    for k in range(2, kmax+1):
        if colorable(A, k) is not None: return k
    return kmax + 1

def odd_girth(A):
    """Length of shortest odd cycle (closed walk) or None if bipartite."""
    best = None
    for s in A:
        dist = {s: 0}; q = deque([s])
        while q:
            u = q.popleft()
            for w in A[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1; q.append(w)
                elif dist[w] == dist[u]:
                    L = 2 * dist[u] + 1
                    if best is None or L < best: best = L
    return best

def has_triangle(A):
    for u in A:
        for v in A[u]:
            if v > u and A[u] & A[v]: return True
    return False
