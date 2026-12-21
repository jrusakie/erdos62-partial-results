"""Verification of Lemma C.1 (proof.md) on all structures up to a given level, and of Lemma C.2'.

Lemma C.1: if e begins and ends with the same symbol ("nested" pattern), then in every structure of
K^{n,e} (i) every edge joins x, y with h_1(x) < h_1(y) and y < x, and (ii) orienting each edge from
the endpoint with smaller h_1 to the one with larger h_1 gives a multitree (no two distinct directed
paths with the same ends).  For contrast the script also reports crossing patterns.

Lemma C.2' (small cases): Sh_2(N) has a multitree orientation, found by exhaustive backtracking, for
the N tested here (N = 3..7); N = 8 is done by sh2_multitree.py / sh2_orientation_witness.py, and
N >= 9 is excluded by the proof in proof.md."""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate

def multitree(verts, arcs):
    out = {v: [] for v in verts}
    indeg = {v: 0 for v in verts}
    for u, v in arcs:
        out[u].append(v); indeg[v] += 1
    order, stack = [], [v for v in verts if indeg[v] == 0]
    while stack:
        u = stack.pop(); order.append(u)
        for w in out[u]:
            indeg[w] -= 1
            if indeg[w] == 0: stack.append(w)
    if len(order) != len(verts): return False          # directed cycle
    pos = {v: i for i, v in enumerate(order)}
    for s in verts:
        cnt = {s: 1}
        for u in order[pos[s]:]:
            if u in cnt:
                for w in out[u]:
                    cnt[w] = cnt.get(w, 0) + cnt[u]
                    if cnt[w] > 1: return False
    return True

def check_class(n, e, T):
    levels = generate(n, e, T)
    bad_shape = bad_mt = total = 0
    for L in levels:
        for C in L:
            total += 1
            m, tups, edges = C
            tup = dict(tups)
            arcs = []
            for (u, v) in edges:
                x, y = (u, v) if tup[u][0] < tup[v][0] else (v, u)
                # Lemma C.1(1): distinct h_1 values (strict), and the inner end is the smaller point
                if tup[u][0] == tup[v][0] or not (y < x): bad_shape += 1
                arcs.append((x, y))
            if not multitree(list(tup), arcs): bad_mt += 1
    return total, bad_shape, bad_mt

def sh2_multitree_orientable(N):
    """Backtracking over orientations of Sh_2(N) (vertices = pairs, edges (a,b)(b,c))."""
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    arcs = []
    def rec(i):
        if not multitree(V, arcs): return False
        if i == len(E): return True
        u, v = E[i]
        for a in ((u, v), (v, u)):
            arcs.append(a)
            if rec(i + 1): return True
            arcs.pop()
        return False
    return rec(0)

def main():
    T2 = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    T3 = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    print('nested patterns (Lemma C.1 predicts 0 violations):')
    for n, e, T in [(2, '0110', T2), (2, '1001', T2), (3, '001110', T3), (3, '010110', T3),
                    (3, '011010', T3), (3, '011100', T3)]:
        tot, bs, bm = check_class(n, e, T)
        print('  n=%d e=%s levels<=%d: %d structures, edge-shape violations %d, non-multitree %d' % (n, e, T, tot, bs, bm), flush=True)
    print('crossing patterns (no such property expected):')
    for n, e, T in [(2, '0101', min(T2, 4)), (3, '010101', T3), (3, '011001', T3)]:
        tot, bs, bm = check_class(n, e, T)
        print('  n=%d e=%s levels<=%d: %d structures, non-multitree %d' % (n, e, T, tot, bm), flush=True)
    for N in range(3, 8):
        r = sh2_multitree_orientable(N)
        print('Sh_2(%d) has a multitree orientation: %s' % (N, r), flush=True)
        if not r: break

if __name__ == '__main__':
    main()
