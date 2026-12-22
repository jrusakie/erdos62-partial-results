"""Checks for Section 6 of 62.pdf. Uses the Python standard library.

The diagnostic labels follow the earlier computation.
Lemma 1 checks the colouring gadget, Lemma 2 checks the ordered embedding,
and Lemmas 3 to 6 check the pattern arguments on small instances.

  python3 -I supplements/check_J.py          (a few seconds)

Structures: (s, h, E) with points 0..s-1, h[x] = (h_1(x),...,h_n(x)=x) for every vertex x, E = set of edges (frozensets).
"""
from itertools import combinations, product
import sys

# ---------------------------------------------------------------- the two operations, for an arbitrary pattern
def base(n): return n, {n - 1: tuple(range(n))}, set()

def glue(H, blocks, new=None):
    """blocks: list of (copies, list of points of H) in their final order; copies = (0, 1) for the shared part"""
    s, h, E = H; f = ({}, {}); t = 0
    for copies, pts in blocks:
        for z in pts:
            for c in copies: f[c][z] = t
            t += 1
    assert all(len(g) == s for g in f)
    h2 = {g[x]: tuple(g[z] for z in hx) for g in f for x, hx in h.items()}
    E2 = {frozenset(g[v] for v in e) for g in f for e in E}
    if new is not None: E2.add(frozenset((f[0][new], f[1][new])))
    return (t, h2, E2), f

def edgeless(H, x):
    s = H[0]
    return glue(H, [((0, 1), range(x)), ((0,), range(x, s)), ((1,), range(x, s))])[0]

def one_edge(H, y, e, maps=False):
    s, h, _ = H; cut = list(h[y]) + [s]; count = [0, 0]; blocks = [((0, 1), range(cut[0]))]
    for c in map(int, e):
        i = count[c]; count[c] += 1                       # block I_(i+1) = [h_(i+1)(y), h_(i+2)(y))
        blocks.append(((c,), range(cut[i], cut[i + 1])))
    G, f = glue(H, blocks, y)
    return (G, f) if maps else G

# ---------------------------------------------------------------- the graph J
w, y = (9, 11), (9, 10)
z = {i: (i, 9) for i in (1, 2, 3, 6, 7, 8)}
M = ([(w, z[i]) for i in z] + [(y, z[i]) for i in z]
     + [(z[1], (0, 1)), (z[2], (1, 2)), (z[3], (1, 3)), (z[6], (5, 6)), (z[7], (6, 7)), (z[8], (7, 8))]
     + [((0, 1), (1, 2)), ((0, 1), (1, 3)), ((1, 2), (2, 3)), ((5, 6), (6, 7)), ((6, 7), (7, 8)), ((5, 7), (7, 8))]
     + [(a, b) for a in ((1, 3), (2, 3)) for b in ((3, 4), (3, 5))]
     + [(a, b) for a in ((5, 6), (5, 7)) for b in ((3, 5), (4, 5))] + [((3, 4), (4, 5))])
rho = lambda v: (20 - v[1], 20 - v[0])
M = {frozenset(e) for e in M}
J = M | {frozenset(map(rho, e)) for e in M} | {frozenset((y, rho(y)))}
OPS = (1, 3, 7, 14, 21, 13, 6)
MAP = """(0,1)>38 (1,2)>34 (1,3)>40 (1,9)>39 (2,3)>36 (2,9)>35 (3,4)>19 (3,5)>12
(3,9)>41 (4,5)>42 (5,6)>63 (5,7)>59 (6,7)>61 (6,9)>64 (7,8)>57 (7,9)>62
(8,9)>58 (9,10)>9 (9,11)>2 (10,11)>65 (11,12)>114 (11,13)>118 (11,14)>120
(11,17)>97 (11,18)>91 (11,19)>95 (12,13)>113 (13,14)>117 (13,15)>115
(14,15)>119 (15,16)>98 (15,17)>68 (16,17)>75 (17,18)>92 (17,19)>96
(18,19)>90 (19,20)>94"""
MAP = {tuple(map(int, a.strip('()').split(','))): int(b) for a, b in (t.split('>') for t in MAP.split())}

def vertices(E): return sorted({v for e in E for v in e})

def colourings(E, k, stop=1):
    """number of proper k-colourings, by backtracking; stops at `stop`"""
    V = vertices(E); nb = {v: set() for v in V}
    for a, b in map(tuple, E): nb[a].add(b); nb[b].add(a)
    order = []
    while len(order) < len(V):
        order.append(max((v for v in V if v not in order), key=lambda v: (len(nb[v] & set(order)), len(nb[v]))))
    c = {}; found = []
    def go(i):
        if i == len(order): found.append(dict(c)); return stop is not None and len(found) >= stop
        v = order[i]
        for q in range(k):
            if all(c.get(u) != q for u in nb[v]):
                c[v] = q
                if go(i + 1): return True
                del c[v]
        return False
    go(0); return found

def embeds(E, f, G):
    """f is injective, maps vertices to vertices of G and edges to edges of G"""
    return len(set(f.values())) == len(f) and all(x in G[1] for x in f.values()) and all(frozenset(f[v] for v in e) in G[2] for e in E)

def build(ops, e):
    H = base(len(e) // 2)
    for x in ops: H = one_edge(H, x, e)
    return H

def is_shift(E): return all(a[1] == b[0] or b[1] == a[0] for a, b in map(tuple, E))

def odd_cycle_lengths(H, lengths):
    """which of the odd lengths occur as lengths of closed walks (for the least one: of cycles)"""
    V = list(H[1]); idx = {v: i for i, v in enumerate(V)}; A = [0] * len(V)
    for a, b in map(tuple, H[2]): A[idx[a]] |= 1 << idx[b]; A[idx[b]] |= 1 << idx[a]
    out = []
    for L in lengths:
        ok = False
        for s in range(len(V)):
            R = 1 << s
            for _ in range(L):
                N = 0; r = R
                while r: l = r & -r; N |= A[l.bit_length() - 1]; r ^= l
                R = N
            if R >> s & 1: ok = True; break
        if ok: out.append(L)
    return out

def patterns(n):
    for ones in combinations(range(2, 2 * n + 1), n): yield ''.join('1' if i in ones else '0' for i in range(1, 2 * n + 1))

def kind(e):
    n = len(e) // 2; m = e.index('1'); p = e[:e.rindex('0')].count('1')
    if e == '0' * n + '1' * n: return 'S'
    if e == '0' * m + '1' * n + '0' * (n - m): return 'N'
    return 'C' if e[-1] == '1' and p <= m else '-'

def Phi(H, m, n):
    """the structure Phi(H) of Lemma 5, for H in K^0110, and the map that sends a vertex v to the vertex v_(n-m)"""
    s, h, E = H; block = {}; t = 0
    for q in range(s):
        k = n - m if q in h else m                           # vertices have role 2, the other points role 1
        block[q] = list(range(t, t + k)); t += k
    last = {v: block[v][-1] for v in h}
    return (t, {last[v]: tuple(block[h[v][0]] + block[v]) for v in h}, {frozenset(last[v] for v in e) for e in E}), last

def levels(n, e, T):
    """all structures built with at most T operations"""
    key = lambda H: (H[0], tuple(sorted(H[1].items())), tuple(sorted(tuple(sorted(x)) for x in H[2])))
    L = {key(base(n)): base(n)}; yield from L.values()
    for _ in range(T):
        L2 = {}
        for H in L.values():
            for G in [edgeless(H, x) for x in range(H[0])] + [one_edge(H, x, e) for x in H[1]]: L2[key(G)] = G
        L = L2; yield from L.values()

def check(text, ok):
    print(('ok    ' if ok else 'FAIL  ') + text, flush=True)
    global bad; bad += not ok

if __name__ == '__main__':
    bad = 0
    V = vertices(J)
    check('J: 37 vertices, 67 edges, all of them edges of Sh_2(21); M: 19 vertices, 33 edges',
          len(V) == 37 and len(J) == 67 and is_shift(J) and all(0 <= a < b <= 20 for a, b in V) and len(vertices(M)) == 19 and len(M) == 33)
    check('J contains the 5-cycle w, z_1, (0,1), (1,2), z_2', all(frozenset(e) in J for e in [(w, z[1]), (z[1], (0, 1)), ((0, 1), (1, 2)), ((1, 2), z[2]), (z[2], w)]))
    C = colourings(M, 3, None)
    check(f'Lemma 1: w and y have the same colour in all {len(C)} proper 3-colourings of M', len(C) > 0 and all(c[w] == c[y] for c in C))
    check('Lemma 1: J has no proper 3-colouring and has a proper 4-colouring', not colourings(J, 3) and len(colourings(J, 4)) == 1)
    check('control: J without any one of its edges has a proper 3-colouring', all(colourings(J - {e}, 3) for e in J))
    G = build(OPS, '0110')
    check(f'Lemma 2: J is a subgraph of the structure of K^0110 built by the 7 operations ({G[0]} points, {len(G[1])} vertices)',
          sorted(MAP) == V and G[0] == 121 and len(G[1]) == 71 and embeds(J, MAP, G))
    H = base(2)                                              # the same with the formulas of Lemma 2
    for x in OPS:
        s, h, E = H; r = h[x][0]
        f0 = lambda q: q if q < x else q + s - r
        f1 = lambda q: q if q < r else q + x - r
        H = (2 * s - r, {f(v): tuple(map(f, h[v])) for v in h for f in (f0, f1)}, {frozenset(map(f, e)) for e in E for f in (f0, f1)} | {frozenset((f0(x), f1(x)))})
    check('Lemma 2: the formulas of the note give the same structure', H == G)
    swapped = dict(MAP); swapped[(0, 1)], swapped[(1, 2)] = MAP[(1, 2)], MAP[(0, 1)]
    check('control: the map with two values exchanged is rejected', not embeds(J, swapped, G))
    K6 = build(OPS[:-1], '0110'); H7, f = one_edge(K6, OPS[-1], '0110', True)
    check('control: without the edge added by the seventh operation the map is rejected',
          H7 == G and not embeds(J, MAP, (G[0], G[1], G[2] - {frozenset((f[0][OPS[-1]], f[1][OPS[-1]]))})))
    kinds = {n: [e for e in patterns(n) if kind(e) != '-'] for n in range(1, 8)}
    check('number of patterns of type S, N or C with n = 1..7: ' + ' '.join(str(len(kinds[n])) for n in kinds), all(len(kinds[n]) == 2 ** (n - 1) + n - 1 for n in kinds))
    K = [e for n in (2, 3, 4) for e in patterns(n) if kind(e) == 'C']
    ok = True
    for e in K:                                              # Lemma 4, with the labels of its proof
        n = len(e) // 2; m = e.index('1'); Z, f = one_edge(base(n), n - 1, e, True)
        lab = {f[0][n - 1]: (0, 1), f[1][n - 1]: (1, 2)}
        for k in range(1, 8):
            top = Z[0] - 1; Lk = {(i, j) for j in range(1, k + 1) for i in range(j)} | {(k, k + 1)}
            ok &= top in Z[1] and lab[top] == (k, k + 1) and set(lab) == set(Z[1]) and set(lab.values()) == Lk
            ok &= {frozenset(lab[v] for v in x) for x in Z[2]} == {frozenset(((a, b), (b2, c))) for a, b in Lk for b2, c in Lk if b == b2}
            Z2, f = one_edge(Z, top, e, True)
            new = {f[0][v]: l for v, l in lab.items()}
            new.update({f[1][v]: ((l[0], k + 1) if l[1] == k else (k + 1, k + 2)) for v, l in lab.items() if l[1] >= k})
            Z, lab = Z2, new
    check(f'Lemma 4: the labels and edges of Z_k for k <= 7 and the {len(K)} patterns of type C with n = 2, 3, 4', ok)
    ok = True; Nn = [(m, n) for n in range(2, 7) for m in range(1, n)]
    for m, n in Nn:                                          # Lemma 5: amalgamate Phi(H) at the image of the vertex used for H
        e = '0' * m + '1' * n + '0' * (n - m); H, F = base(2), base(n)
        for x in OPS:
            F = one_edge(F, Phi(H, m, n)[1][x], e); H = one_edge(H, x, '0110')
        P, last = Phi(H, m, n)
        ok &= P == F and embeds(J, {v: last[MAP[v]] for v in MAP}, F)
    check(f'Lemma 5: Phi(G) is in K^e and contains J, for the {len(Nn)} patterns of type N with n <= 6', ok)
    ok = True; txt = []
    for n in (1, 2, 3):
        for e in patterns(n):
            has3 = has5 = False
            for H in levels(n, e, 3):
                o = odd_cycle_lengths(H, (3, 5)); has3 |= 3 in o; has5 |= 5 in o
            ok &= has3 == (kind(e) == 'S') and (has5 or kind(e) == '-') and not (has5 and kind(e) == '-')
            txt.append(e + (':yes' if has5 else ':no'))
    check('Lemmas 3 and 6: 5-cycles in structures with at most 3 operations, n <= 3: ' + ' '.join(txt), ok)
    print('all checks passed' if not bad else f'{bad} checks FAILED'); sys.exit(bad > 0)
