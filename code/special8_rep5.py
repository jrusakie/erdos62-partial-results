"""The 5-vertex test (rep5.py) on the 84 connected, non-bipartite, special graphs with 8 vertices.

proof.md, Sections 4A and 7.  Random structures of K^{2,0110} contain 80 of the 84 graphs
(data/special8_0110_seed*.log); those 80 must pass the test, otherwise the closure or the encoding is
wrong.  The other four (#58, #65 and their supergraphs #75, #80) are tested with both methods of rep5.py.
Usage: special8_rep5.py
"""
import sys, io, contextlib
sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.argv = sys.argv[:1]
import networkx as nx
from special8 import triangle_free_8
from special_small import special
import rep5

MISSING = {'#58': [(0,5),(0,7),(1,2),(1,7),(2,3),(2,5),(3,6),(3,7),(4,5),(4,7),(5,6)],
           '#65': [(0,1),(0,4),(0,7),(1,2),(2,3),(2,5),(3,7),(4,5),(5,6),(6,7)],
           '#75': [(0,3),(0,4),(0,7),(1,3),(1,4),(1,7),(2,3),(2,4),(2,5),(2,6),(5,7),(6,7)],
           '#80': [(0,4),(0,7),(1,2),(1,5),(1,7),(2,3),(2,4),(3,6),(3,7),(4,5),(5,6)]}


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a)


def main():
    G8 = [G for G in triangle_free_8() if special(G)]
    print('special graphs:', len(G8))
    MG = {k: nx.Graph(v) for k, v in MISSING.items()}
    passed = failed = 0; missing = {}
    for G in G8:
        arg = ','.join(f'{u}-{v}' for u, v in G.edges())
        eager = quiet(rep5.graph_mode, arg); direct = quiet(rep5.cegar_mode, arg)
        name = next((k for k, H in MG.items() if nx.is_isomorphic(G, H)), None)
        if name: missing[name] = (eager, direct)
        elif eager and direct: passed += 1
        else: failed += 1; print('FOUND GRAPH FAILS (bug):', arg, eager, direct)
    print(f'graphs found in random structures: {passed} pass, {failed} fail')
    for k in sorted(missing): print(f'{k}: representable? eager={missing[k][0]} direct={missing[k][1]}')


if __name__ == '__main__':
    main()
