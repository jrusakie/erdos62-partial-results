import sys, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import networkx as nx
from pysat.solvers import Solver
from pysat.card import CardEnc

def zykov(k):
    """Zykov graph Z_k with orientation: new vertex -> its transversal. Returns (n, arcs)."""
    if k == 1: return 1, []
    parts = [zykov(i) for i in range(1, k)]
    offs = []; n = 0; arcs = []
    for (m, a) in parts:
        offs.append(n); arcs += [(u + n, v + n) for (u, v) in a]; n += m
    for tr in itertools.product(*[range(offs[i], offs[i] + parts[i][0]) for i in range(len(parts))]):
        x = n; n += 1
        arcs += [(x, t) for t in tr]
    return n, arcs

def in_shift(n, edges, N):
    """SAT: is the graph a subgraph of Sh_2(N)? vertex v -> (a_v < b_v)."""
    s = Solver(name='cadical153'); top = [0]
    def nv(): top[0] += 1; return top[0]
    A = [[nv() for i in range(N)] for v in range(n)]
    B = [[nv() for i in range(N)] for v in range(n)]
    for v in range(n):
        for X in (A[v], B[v]):
            s.add_clause(X)
            for i, j in itertools.combinations(range(N), 2): s.add_clause([-X[i], -X[j]])
        for i in range(N):
            for j in range(i + 1):
                s.add_clause([-A[v][i], -B[v][j]])   # need a < b
    for (u, v) in edges:
        d = nv()
        for i in range(N):
            s.add_clause([-d, -B[u][i], A[v][i]]); s.add_clause([-d, B[u][i], -A[v][i]])
            s.add_clause([d, -B[v][i], A[u][i]]); s.add_clause([d, B[v][i], -A[u][i]])
    for u, v in itertools.combinations(range(n), 2):
        for i in range(N):
            for j in range(i + 1, N):
                s.add_clause([-A[u][i], -B[u][j], -A[v][i], -B[v][j]])
    ok = s.solve()
    model = s.get_model() if ok else None
    s.delete()
    if ok:
        pos = set(x for x in model if x > 0)
        emb = [(next(i for i in range(N) if A[v][i] in pos), next(i for i in range(N) if B[v][i] in pos)) for v in range(n)]
        return emb
    return None

if __name__ == '__main__':
    for k in (3, 4):
        n, arcs = zykov(k)
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(arcs)
        print('Z_%d: %d vertices, %d edges, triangle-free %s' % (k, n, G.number_of_edges(), not any(nx.triangles(G).values())))
        t0 = time.time()
        emb = in_shift(n, list(G.edges()), n + 1)
        print('  in Sh_2(%d):' % (n + 1), emb is not None, round(time.time() - t0, 1), 's', emb)
