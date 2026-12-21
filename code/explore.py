import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of
from graphs import adj_of, chromatic, odd_girth, has_triangle
n = int(sys.argv[1]); e = sys.argv[2]; T = int(sys.argv[3])
levels = generate(n, e, T)
for t, L in enumerate(levels):
    stats = collections.Counter()
    ogs = collections.Counter()
    for C in L:
        verts, edges = graph_of(C)
        A = adj_of(verts, edges)
        chi = chromatic(A, 5)
        og = odd_girth(A)
        stats[chi] += 1
        ogs[og] += 1
    print(f"t={t} structures={len(L)} chi-distribution={dict(sorted(stats.items()))} oddgirth={dict(sorted(ogs.items(), key=lambda x: (x[0] is None, x[0] or 0)))}")
