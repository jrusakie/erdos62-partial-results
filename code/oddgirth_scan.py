import sys, itertools, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of
from graphs import adj_of, odd_girth
n = int(sys.argv[1]); T = int(sys.argv[2])
pats = []
for pos in itertools.combinations(range(2*n), n):
    e = ''.join('0' if i in pos else '1' for i in range(2*n))
    if e[0] != '0': continue
    if e == '0'*n + '1'*n: continue
    pats.append(e)
for e in pats:
    levels = generate(n, e, T)
    ogs = collections.Counter()
    for C in levels[T]:
        verts, edges = graph_of(C)
        og = odd_girth(adj_of(verts, edges))
        if og: ogs[og] += 1
    kind = 'inside' if e[-1] == '0' else 'crossing'
    print(e, kind, 'level', T, 'structures', len(levels[T]), 'odd girths found:', dict(sorted(ogs.items())), flush=True)
