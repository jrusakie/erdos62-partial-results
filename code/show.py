import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of
from graphs import adj_of, chromatic, odd_girth
n = int(sys.argv[1]); e = sys.argv[2]; T = int(sys.argv[3]); want = sys.argv[4]
levels = generate(n, e, T)
for C in levels[T]:
    verts, edges = graph_of(C)
    A = adj_of(verts, edges)
    og = odd_girth(A)
    if want == 'odd' and og is not None:
        m, tups, ed = C
        print('points', m, 'oddgirth', og, 'chi', chromatic(A))
        print('  tuples', tups)
        print('  edges', ed)
