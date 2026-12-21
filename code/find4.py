"""Find 4-chromatic graphs in K^{n,e}_T; save them (structure canonical forms) as JSON lines."""
import sys, json, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of, from_canon, canon, edgeless, oneedge
from graphs import adj_of, colorable
n = int(sys.argv[1]); e = sys.argv[2]; T = int(sys.argv[3]); out = sys.argv[4]
t0 = time.time()
levels = generate(n, e, T - 1)
prev = levels[-1]
print('level', T-1, len(prev), 'structures', round(time.time()-t0,1), 's', flush=True)
seen = set(); cnt = 0; found = 0
with open(out, 'w') as f:
    for C in prev:
        S = from_canon(C)
        m, tup, edges = S
        kids = [edgeless(S, x) for x in range(m)] + [oneedge(S, y, e) for y in tup]
        for K in kids:
            Ck = canon(K)
            if Ck in seen: continue
            seen.add(Ck); cnt += 1
            verts, ed = graph_of(Ck)
            A = adj_of(verts, ed)
            if colorable(A, 3) is None:
                found += 1
                f.write(json.dumps(Ck) + '\n')
print('level', T, cnt, 'structures;', found, 'not 3-colourable;', round(time.time()-t0,1), 's', flush=True)
