"""[computer] Checks for Theorem A' (1) and Proposition A.2 of proof.md (Section 2), on small cases.

1. f(a,b) = b^2 + a maps the increasing (r+1)-tuples below N injectively to increasing r-tuples, and sends
   every edge of Sh_{r+1}(N) to an edge of Sh_r(N^2 + N).
2. For random acyclic digraphs D on N vertices (numbered so that arcs increase), the iterated line digraph
   L^{r-1}(D) maps into Sh_r(N) arc-preservingly, by sending an iterated arc to its sequence of vertices.
3. chi(L(D)) >= log2 chi(D) on random digraphs (finite case of the colouring argument), using exact colouring.
Usage: verify_shift_r.py [SEED]
"""
import sys, itertools, random, math

def shift_edges(N, r):
    for t in itertools.combinations(range(N), r + 1):
        yield t[:-1], t[1:]

def check_f(N, r):
    f = lambda a, b: b * b + a
    img = {}
    for t in itertools.combinations(range(N), r + 1):
        s = tuple(f(t[i], t[i + 1]) for i in range(r))
        assert all(s[i] < s[i + 1] for i in range(r - 1)), (t, s)
        assert s not in img, (t, img.get(s))
        img[s] = t
    for t in itertools.combinations(range(N), r + 2):
        u = tuple(f(t[i], t[i + 1]) for i in range(r))
        w = tuple(f(t[i], t[i + 1]) for i in range(1, r + 1))
        b = u + w[-1:]                   # u = (b_1..b_r), w = (b_2..b_{r+1}): an edge of Sh_r(N^2+N) iff
        assert u[1:] == w[:-1] and all(b[i] < b[i + 1] for i in range(r)) and b[-1] < N * N + N, (t, u, w)
    return len(img)

def line_digraph(V, A):
    out = {}
    for a in A: out.setdefault(a[0], []).append(a)
    LA = [(a, b) for a in A for b in out.get(a[1], [])]
    return A, LA

def flatten(v):
    # an iterated arc ((x,y),(y,z)) -> vertex sequence (x,y,z)
    if not isinstance(v, tuple) or not isinstance(v[0], tuple):
        return v if isinstance(v, tuple) else (v,)
    a, b = flatten(v[0]), flatten(v[1])
    assert a[1:] == b[:-1], (a, b)
    return a + b[-1:]

def check_iterated(rng, N, r, p):
    V = list(range(N))
    A = [(u, v) for u in V for v in V if u < v and rng.random() < p]
    cur_V, cur_A = V, A
    for j in range(r - 1):
        cur_V, cur_A = line_digraph(cur_V, cur_A)
    imgs = {}
    for v in cur_V:
        s = flatten(v)
        assert len(s) == r and all(s[i] < s[i + 1] for i in range(r - 1))
        assert s not in imgs
        imgs[s] = v
    for (a, b) in cur_A:
        sa, sb = flatten(a), flatten(b)
        s = sa + sb[-1:]                  # an arc of the oriented Sh_r(N): (s_1..s_r) -> (s_2..s_{r+1}), s increasing
        assert sa[1:] == sb[:-1] and all(s[i] < s[i + 1] for i in range(r)) and s[-1] < N
    return len(cur_V), len(cur_A)

def chi(V, E):
    adj = {v: set() for v in V}
    for (u, w) in E:
        if u != w: adj[u].add(w); adj[w].add(u)
    order = sorted(V, key=lambda v: -len(adj[v]))
    for k in range(1, len(V) + 1):
        col = {}
        def bt(i):
            if i == len(order): return True
            v = order[i]
            used = {col[w] for w in adj[v] if w in col}
            for c in range(k):
                if c not in used:
                    col[v] = c
                    if bt(i + 1): return True
                    del col[v]
            return False
        if bt(0): return k
    return len(V)

def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    for r in (2, 3, 4):
        for N in range(r + 2, 12):
            check_f(N, r)
    print('1. f embeds Sh_{r+1}(N) in Sh_r(N^2+N) for r=2,3,4 and N<12: ok')
    tot = 0
    for _ in range(300):
        N = rng.randint(3, 14); r = rng.randint(2, 4); p = rng.random()
        tot += check_iterated(rng, N, r, p)[0]
    print('2. L^{r-1}(D) into Sh_r(N), 300 random acyclic digraphs, r=2..4:', tot, 'iterated arcs checked: ok')
    worst = None
    for _ in range(200):
        N = rng.randint(3, 9); p = rng.random()
        V = list(range(N)); A = [(u, v) for u in V for v in V if u != v and rng.random() < p * 0.5]
        if not A: continue
        LV, LA = line_digraph(V, A)
        c, cl = chi(V, A), chi(LV, LA)
        assert c <= 2 ** cl, (V, A, c, cl)
    print('3. chi(D) <= 2^chi(L(D)) on 200 random digraphs: ok')

if __name__ == '__main__':
    main()
