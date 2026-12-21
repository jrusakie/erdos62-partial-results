"""Show the structures obtained by iterating the one-edge amalgamation at the top vertex."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, oneedge
from graphs import adj_of, chromatic, odd_girth

e = sys.argv[1]; K = int(sys.argv[2]); show = len(sys.argv) > 3
n = len(e) // 2
S = base(n)
for k in range(1, K + 1):
    y = max(S[1])
    S = oneedge(S, y, e)
    m, tup, edges = S
    A = adj_of(list(tup), list(edges))
    chi = chromatic(A, 6) if len(tup) <= 400 else None
    print(f'k={k} points={m} vertices={len(tup)} edges={len(edges)} chi={chi} oddgirth={odd_girth(A)}', flush=True)
    if show:
        print('  h:', sorted(tup.items()))
        print('  E:', sorted(edges))
