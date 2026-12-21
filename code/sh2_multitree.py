"""Smallest N for which the shift graph Sh_2(N) has no multitree orientation (backtracking)."""
import sys, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from verify_multitree import sh2_multitree_orientable
for N in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    t0 = time.time()
    r = sh2_multitree_orientable(N)
    print('Sh_2(%d) multitree-orientable: %s (%.1f s)' % (N, r, time.time() - t0), flush=True)
    if not r: break
