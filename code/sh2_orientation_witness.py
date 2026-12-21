"""Find (by backtracking) and save a multitree orientation of Sh_2(N); check a saved one.
Usage: sh2_orientation_witness.py find N OUT.json | check IN.json"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from verify_multitree import multitree

def find(N):
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = [((a, b), (b, c)) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)]
    arcs = []
    def rec(i):
        if not multitree(V, arcs): return False
        if i == len(E): return True
        u, v = E[i]
        for a in ((u, v), (v, u)):
            arcs.append(a)
            if rec(i + 1): return True
            arcs.pop()
        return False
    return arcs if rec(0) else None

def check(path):
    d = json.load(open(path)); N = d['N']
    arcs = [(tuple(u), tuple(v)) for u, v in d['arcs']]
    V = [(a, b) for a in range(N) for b in range(a + 1, N)]
    E = {frozenset(((a, b), (b, c))) for a in range(N) for b in range(a + 1, N) for c in range(b + 1, N)}
    assert {frozenset(a) for a in arcs} == E and len(arcs) == len(E), 'not an orientation of Sh_2(N)'
    print('Sh_2(%d): %d arcs, orientation of every edge exactly once; multitree: %s' % (N, len(arcs), multitree(V, arcs)))

if __name__ == '__main__':
    if sys.argv[1] == 'find':
        N = int(sys.argv[2]); arcs = find(N)
        json.dump({'N': N, 'arcs': arcs}, open(sys.argv[3], 'w'))
        print('found' if arcs else 'none')
    else:
        check(sys.argv[2])
