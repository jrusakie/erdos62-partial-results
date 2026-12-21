"""Search for 4-chromatic graphs in G^{2,e} (exploration; nothing here is used in a proof).

Random structures of K^{2,e} are built with the operations of kne.py, up to a target number of vertices.
Each graph is tested for 3-colourability with a SAT solver (python-sat, CaDiCaL). A graph that is not
3-colourable is shrunk to a vertex-critical 4-chromatic subgraph, which is printed and saved.

Usage: chi4_search.py e samples seed minv maxv [bias] [out.json]
  bias = probability that a one-edge amalgamation is done at a vertex whose pointer is among the highest
         (default 0: the vertex is chosen uniformly).
"""
import sys, random, time, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge
from pysat.solvers import Solver


def colourable(vertices, edges, k=3, assumptions_fixed=True):
    """Exact k-colourability test by SAT."""
    idx = {v: i for i, v in enumerate(vertices)}
    var = lambda i, c: i * k + c + 1
    s = Solver(name='cadical153')
    for i in range(len(vertices)):
        s.add_clause([var(i, c) for c in range(k)])
    for (u, v) in edges:
        a, b = idx[u], idx[v]
        for c in range(k):
            s.add_clause([-var(a, c), -var(b, c)])
    if assumptions_fixed and edges:   # symmetry breaking: first edge gets colours 0 and 1
        u, v = edges[0]
        s.add_clause([var(idx[u], 0)]); s.add_clause([var(idx[v], 1)])
    ok = s.solve()
    s.delete()
    return ok


def critical_subgraph(vertices, edges, k=3):
    """Delete vertices while the graph stays non-k-colourable."""
    V = list(vertices)
    E = [tuple(e) for e in edges]
    i = 0
    while i < len(V):
        v = V[i]
        V2 = V[:i] + V[i + 1:]
        E2 = [e for e in E if v not in e]
        if not colourable(V2, E2, k):
            V, E = V2, E2
        else:
            i += 1
    return V, E


def random_structure(e, rng, target, q, bias):
    S = base(len(e) // 2)
    while len(S[1]) < target:
        m, tup, edges = S
        if rng.random() < q:
            if bias and rng.random() < bias:
                vs = sorted(tup, key=lambda v: tup[v][0])
                y = rng.choice(vs[-max(1, len(vs) // 10):])
            else:
                y = rng.choice(sorted(tup))
            S = oneedge(S, y, e)
        else:
            S = edgeless(S, rng.randrange(m))
    return S


def main():
    e, samples, seed, minv, maxv = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    bias = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
    out = sys.argv[7] if len(sys.argv) > 7 else None
    rng = random.Random(seed)
    t0 = time.time()
    for it in range(samples):
        q = rng.choice([0.5, 0.6, 0.7, 0.8, 0.9])
        S = random_structure(e, rng, rng.randint(minv, maxv), q, bias)
        m, tup, edges = S
        V = sorted({u for ed in edges for u in ed})
        E = sorted(edges)
        ok = colourable(V, E)
        if it % 10 == 0:
            print(it, 'samples; last: %d vertices, %d edges, 3-colourable %s (%.0f s)'
                  % (len(V), len(E), ok, time.time() - t0), flush=True)
        if not ok:
            Vc, Ec = critical_subgraph(V, E)
            print('NOT 3-COLOURABLE: sample %d, structure with %d points, %d vertices, %d edges; '
                  'critical subgraph with %d vertices and %d edges' % (it, m, len(V), len(E), len(Vc), len(Ec)),
                  flush=True)
            print('edges', Ec, flush=True)
            if out:
                with open(out, 'w') as f:
                    json.dump({'pattern': e, 'seed': seed, 'sample': it, 'vertices': Vc,
                               'edges': [list(x) for x in Ec]}, f)
            return
    print('all %d samples 3-colourable (%.0f s)' % (samples, time.time() - t0))


if __name__ == '__main__':
    main()
