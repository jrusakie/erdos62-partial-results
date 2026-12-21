"""Iterate one-edge amalgamations following a periodic rule: at step k amalgamate at y^{eps_k}
where y is the vertex used at the previous step and eps_k = rule[k % len(rule)].
Usage: python rule_iter.py e rule K"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base
from inner_iter import oneedge_maps
from graphs import adj_of, chromatic, odd_girth

e, rule, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
n = len(e) // 2
S = base(n); y = n - 1
for k in range(K):
    S, f = oneedge_maps(S, y, e)
    y = f[int(rule[k % len(rule)])][y]
    m, tup, edges = S
    if k >= K - 3:
        A = adj_of(list(tup), list(edges))
        chi = chromatic(A, 6) if len(tup) <= 700 else None
        print(f'e={e} rule={rule} k={k+1} points={m} vertices={len(tup)} edges={len(edges)} chi={chi} oddgirth={odd_girth(A)}', flush=True)
