"""Verification of Lemma B.1 (proof.md): the top iteration in K^{2,0101} realises the shift graph.

Z_1 = base *_v base, Z_{k+1} = Z_k *_y Z_k with y the largest point of Z_k (always a vertex).
Claim: the points of Z_k are s_0 < s_1 < E_1 < s_2 < E_2 < ... < s_k < E_k < y, where the s_i are
the non-vertex points, a vertex v in E_j (s_j < v < s_{j+1}) with h_1(v) = s_i gets the label
(i, j), the top vertex y gets (k, k+1); the labels of E_1..E_k are exactly the pairs i < j <= k,
and the edge set is exactly {(a,b)(b,c) : a < b < c <= k} plus {(i,k)(k,k+1) : i < k}.
This script checks the claim directly for k = 1..KMAX and reports the chromatic number of Z_k for
small k (Z_7 is the first one that is not 3-colourable)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, oneedge
from graphs import adj_of, colorable

def check(k, Z):
    m, tup, edges = Z
    verts = set(tup)
    s = [p for p in range(m) if p not in verts]          # pointer points
    assert len(s) == k + 1, ('number of pointer points', len(s))
    top = m - 1
    assert top in verts and tup[top][0] == s[k], 'top vertex'
    label = {}
    for v in verts:
        if v == top:
            label[v] = (k, k + 1); continue
        j = max(t for t in range(k + 1) if s[t] < v)
        i = s.index(tup[v][0])
        label[v] = (i, j)
    want = {(i, j) for j in range(1, k + 1) for i in range(j)} | {(k, k + 1)}
    assert sorted(label.values()) == sorted(want), 'labels'
    got = {frozenset((label[u], label[v])) for (u, v) in edges}
    want_e = {frozenset(((a, b), (b, c))) for c in range(k + 1) for b in range(c) for a in range(b)}
    want_e |= {frozenset(((i, k), (k, k + 1))) for i in range(k)}
    assert got == want_e, 'edges'
    assert len(edges) == len(want_e)
    return len(verts), len(edges)

def main():
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    Z = oneedge(base(2), 1, '0101')
    for k in range(1, KMAX + 1):
        nv, ne = check(k, Z)
        msg = 'k=%d: claim verified (%d vertices, %d edges)' % (k, nv, ne)
        if k <= 8:
            A = adj_of(sorted(Z[1]), list(Z[2]))
            msg += '; 3-colourable: %s' % (colorable(A, 3) is not None)
        print(msg, flush=True)
        top = Z[0] - 1
        Z = oneedge(Z, top, '0101')

if __name__ == '__main__':
    main()
