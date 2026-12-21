"""Independent re-derivation of the 5-vertex constraints from the closure C_5.

Own code; only the file format of data/closure_C5.jsonl.gz is taken from the
repository (one JSON triple [m, V, E] per line).

Conventions used here
- An order type (OT) with k vertices is (m, V): points 0..m-1, V = tuple of
  (pointer, point) pairs sorted by point.  Every position is used.
- An edge set on k vertices is a bitmask over the pairs (i, j), i < j, of
  indices into V, with bit PIDX[k][(i, j)].
"""
import gzip
import itertools
import json
import os

CLOSURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'closure_C5.jsonl.gz')

PAIRS = {}   # k -> list of (i, j)
PIDX = {}    # k -> {(i, j): bit}
for _k in range(0, 9):
    PAIRS[_k] = list(itertools.combinations(range(_k), 2))
    PIDX[_k] = {p: b for b, p in enumerate(PAIRS[_k])}


def load_closure(path=CLOSURE):
    """Return a list of (m, V, mask) with V a tuple of (l, r) pairs."""
    out = []
    with gzip.open(path, 'rt') as f:
        for line in f:
            m, V, E = json.loads(line)
            V = tuple((int(a), int(b)) for a, b in V)
            k = len(V)
            mask = 0
            for e in E:
                i, j = sorted(int(x) for x in e)
                assert i != j
                mask |= 1 << PIDX[k][(i, j)]
            out.append((int(m), V, mask))
    return out


def well_formed(m, V):
    """Check the representation axioms and that every position is used."""
    pts = [r for _, r in V]
    ptrs = [l for l, _ in V]
    if any(not (0 <= l < r < m) for l, r in V):
        return False
    if pts != sorted(pts) or len(set(pts)) != len(pts):
        return False
    if set(ptrs) & set(pts):
        return False
    if set(ptrs) | set(pts) != set(range(m)):
        return False
    return True


def canon(endpoints):
    """endpoints: list of (l, r) numeric values (any comparable numbers) for k
    vertices, with r distinct and no l equal to any r.  Returns (ot, perm):
    ot = (m, V) canonical, perm[i] = index (into the input list) of the vertex
    that is i-th by point."""
    k = len(endpoints)
    perm = sorted(range(k), key=lambda i: endpoints[i][1])
    vals = sorted(set(v for lr in endpoints for v in lr))
    pos = {v: t for t, v in enumerate(vals)}
    V = tuple((pos[endpoints[i][0]], pos[endpoints[i][1]]) for i in perm)
    return (len(vals), V), perm


def restrict(m, V, mask, U):
    """Restrict configuration (m, V, mask) to the sorted vertex list U."""
    k = len(V)
    sub = [V[i] for i in U]
    vals = sorted(set(v for lr in sub for v in lr))
    pos = {v: t for t, v in enumerate(vals)}
    V2 = tuple((pos[l], pos[r]) for l, r in sub)
    k2 = len(U)
    mask2 = 0
    for a in range(k2):
        for b in range(a + 1, k2):
            if mask >> PIDX[k][(U[a], U[b])] & 1:
                mask2 |= 1 << PIDX[k2][(a, b)]
    return len(vals), V2, mask2


def all_order_types(k):
    """Enumerate all order types with k vertices from scratch.

    Points r_0 < ... < r_{k-1}.  Pointer l_i lies in a gap g_i <= i (gap j is
    just below r_j).  Inside a gap the pointers form a weak order (ties allowed
    between pointers only)."""
    res = []

    def weak_orders(items):
        # all ordered set partitions of the list items
        items = list(items)
        if not items:
            yield []
            return
        n = len(items)
        # choose the first block: any nonempty subset
        for size in range(1, n + 1):
            for blk in itertools.combinations(items, size):
                rest = [x for x in items if x not in blk]
                for tail in weak_orders(rest):
                    yield [list(blk)] + tail

    for gaps in itertools.product(*[range(i + 1) for i in range(k)]):
        per_gap = [[i for i in range(k) if gaps[i] == g] for g in range(k)]
        for choice in itertools.product(*[list(weak_orders(pg)) for pg in per_gap]):
            # build the sequence: gap 0 blocks, r_0, gap 1 blocks, r_1, ...
            lpos = [None] * k
            rpos = [None] * k
            t = 0
            for g in range(k):
                for blk in choice[g]:
                    for i in blk:
                        lpos[i] = t
                    t += 1
                rpos[g] = t
                t += 1
            V = tuple((lpos[i], rpos[i]) for i in range(k))
            res.append((t, V))
    assert len(set(res)) == len(res)
    return res


def submasks(x):
    s = x
    while True:
        yield s
        if s == 0:
            return
        s = (s - 1) & x


def build_tables(C):
    """Return S: ot -> set of masks occurring in C, and D: ot -> bytearray
    (length 2^C(k,2)) with D[mask] = 1 iff (ot, mask) is sub-realizable."""
    S = {}
    for m, V, mask in C:
        S.setdefault((m, V), set()).add(mask)
    D = {}
    for ot, masks in S.items():
        k = len(ot[1])
        arr = bytearray(1 << len(PAIRS[k]))
        for E in masks:
            for s in submasks(E):
                arr[s] = 1
        D[ot] = arr
    return S, D
