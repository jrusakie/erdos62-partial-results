"""Cross-check of the exact criterion in shift_age.py against networkx subgraph matching.

For a connected graph F with n vertices, F is a subgraph of Sh_2(omega) iff it is a subgraph of Sh_2(n+1):
along a spanning tree, each vertex shares a coordinate with an earlier neighbour, so an embedding uses at most
n+1 coordinates, which can be renumbered 0..n in increasing order.  The script draws random connected graphs
and compares shift_age.in_shift_age with VF2 against Sh_2(n+1).
The random graphs are triangle-free (random edges that close no triangle), with 4 to 9 vertices.

Usage: cmp_shift_age.py trials seed
"""
import sys, random
import networkx as nx
from networkx.algorithms import isomorphism as iso
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from shift_age import in_shift_age
from shift_in_kne import shift_graph


def main():
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    agree = pos = 0
    for t in range(trials):
        # random triangle-free graph (Sh_2 is triangle-free, so triangles would make the test trivial):
        # add random edges that close no triangle, up to m edges
        n = rng.randint(4, 9)
        m = rng.randint(n - 1, 2 * n - 2)
        F = nx.empty_graph(n)
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        rng.shuffle(pairs)
        for u, v in pairs:
            if F.number_of_edges() >= m:
                break
            if not (set(F[u]) & set(F[v])):
                F.add_edge(u, v)
        if not nx.is_connected(F):
            continue
        a = in_shift_age(n, list(F.edges()))[0]
        b = iso.GraphMatcher(shift_graph(2, n + 1), F).subgraph_is_monomorphic()
        assert a == b, ('DISAGREE', sorted(F.edges()), a, b)
        agree += 1
        pos += a
    print('shift_age agrees with VF2 on %d random connected triangle-free graphs (%d positive, %d negative)'
          % (agree, pos, agree - pos))


if __name__ == '__main__':
    main()
