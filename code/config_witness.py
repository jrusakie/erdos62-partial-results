"""Explicit witnesses for 4-vertex configurations of K^{2,0110} that random sampling misses.

proof.md, Sections 4A and 7.  The closure C_4 has 977 configurations with 4 vertices;
`closure_sound.py 0 20000` sees 960 of them.  For the other 17 this script rebuilds a structure from a
stored sequence of amalgamations ('+', x) = H +_x H and ('*', y) = H *_y H, and checks that the stored
vertices have the configuration (exactly, or for the last one up to an extra edge).  Configurations are
(npts, V, E) as in closure.py.  Some of them are among the nineteen 4-vertex configurations that the
earlier random sampling had never seen (proof.md, Remark 4A.11(3)).
Usage: config_witness.py
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge
from forbidden import sub_conf
from closure import load

HERE = __file__.rsplit('/', 1)[0]

WITNESSES = [
    # (configuration, vertices, operations, exact?)
    ((7, ((1, 3), (2, 4), (0, 5), (0, 6)), ((0, 2), (1, 3))), (8, 12, 20, 135),
     [["+", 1], ["*", 1], ["*", 2], ["*", 3], ["+", 10], ["+", 10], ["+", 14], ["*", 36]], True),
    ((8, ((2, 3), (4, 5), (0, 6), (1, 7)), ((0, 2), (1, 3))), (9, 15, 36, 52),
     [["*", 1], ["+", 1], ["*", 3], ["*", 6], ["+", 21], ["*", 12], ["+", 23], ["+", 20], ["+", 76]], True),
    ((8, ((2, 4), (3, 5), (0, 6), (1, 7)), ((0, 2), (1, 3))), (22, 37, 70, 108),
     [["*", 1], ["*", 2], ["*", 3], ["+", 5], ["*", 4], ["*", 5], ["+", 26], ["+", 44], ["*", 6]], True),
    ((8, ((2, 4), (3, 5), (1, 6), (0, 7)), ((0, 2), (1, 3))), (25, 27, 31, 142),
     [["*", 1], ["*", 3], ["*", 6], ["*", 9], ["*", 14], ["*", 35], ["*", 58], ["+", 28], ["*", 174]], True),
    ((8, ((2, 4), (3, 5), (1, 6), (0, 7)), ((0, 3), (1, 2))), (38, 49, 53, 90),
     [["*", 1], ["+", 2], ["*", 2], ["*", 5], ["+", 15], ["+", 6], ["*", 24], ["+", 42], ["+", 129], ["*", 109]], True),
    ((8, ((2, 3), (4, 5), (0, 6), (1, 7)), ((0, 2), (0, 3), (1, 3))), (3, 19, 57, 87),
     [["*", 1], ["*", 3], ["*", 2], ["+", 11], ["*", 6], ["*", 10], ["*", 23]], True),
    # not seen by closure_sound.py 0 20000 (found by a targeted search)
    ((8, ((1, 3), (4, 5), (0, 6), (2, 7)), ((0, 2), (1, 3))), (12, 14, 35, 61),
     [["*", 1], ["*", 2], ["+", 2], ["*", 6], ["*", 16], ["+", 39], ["+", 15]], True),
    ((8, ((2, 4), (3, 5), (1, 6), (0, 7)), ((0, 2), (0, 3))), (11, 63, 67, 96),
     [["*", 1], ["*", 2], ["*", 3], ["*", 6], ["+", 14], ["*", 12], ["*", 30]], True),
    ((8, ((3, 4), (2, 5), (1, 6), (0, 7)), ((0, 2), (0, 3))), (11, 69, 76, 96),
     [["*", 1], ["*", 2], ["*", 3], ["*", 6], ["+", 14], ["*", 12], ["*", 30]], True),
    ((8, ((2, 3), (0, 5), (4, 6), (1, 7)), ((0, 1), (0, 3), (2, 3))), (20, 33, 38, 43),
     [["*", 1], ["*", 2], ["+", 4], ["*", 5], ["+", 2], ["+", 24], ["+", 16]], True),
    ((8, ((2, 4), (3, 5), (1, 6), (0, 7)), ((1, 2), (1, 3))), (11, 17, 56, 86),
     [["*", 1], ["+", 3], ["*", 2], ["*", 3], ["*", 4], ["*", 19], ["*", 27]], True),
    ((8, ((3, 4), (2, 5), (1, 6), (0, 7)), ((0, 1), (0, 2), (0, 3))), (7, 25, 46, 73),
     [["*", 1], ["*", 3], ["*", 6], ["*", 5], ["*", 6], ["*", 10], ["*", 11]], True),
    ((7, ((2, 3), (1, 4), (0, 5), (0, 6)), ((0, 2), (1, 3))), (41, 51, 74, 107),
     [["*", 1], ["*", 3], ["*", 7], ["+", 2], ["*", 27], ["+", 1], ["+", 50], ["*", 55]], True),
    ((8, ((0, 3), (4, 5), (2, 6), (1, 7)), ((1, 2), (1, 3))), (16, 25, 49, 66),
     [["+", 0], ["*", 3], ["*", 4], ["*", 1], ["*", 14], ["*", 21], ["*", 19], ["*", 36]], True),
    ((8, ((1, 3), (4, 5), (2, 6), (0, 7)), ((1, 2), (1, 3))), (17, 49, 55, 65),
     [["*", 1], ["*", 2], ["*", 4], ["*", 8], ["+", 20], ["+", 15], ["+", 39], ["*", 7]], True),
    ((8, ((2, 3), (0, 5), (4, 6), (1, 7)), ((0, 1), (2, 3))), (6, 29, 60, 63),
     [["+", 0], ["+", 3], ["*", 3], ["*", 5], ["*", 11], ["*", 7], ["+", 28], ["*", 9]], True),
    # only a configuration with one more edge, (0, 1), has been found for the last one
    ((8, ((3, 4), (2, 5), (1, 6), (0, 7)), ((0, 2), (1, 3))), (4, 17, 159, 225),
     [["+", 0], ["*", 1], ["*", 2], ["*", 3], ["*", 9], ["*", 22], ["*", 20], ["*", 73]], False),
]


def build(ops):
    S = base(2)
    for op, a in ops:
        S = edgeless(S, a) if op == '+' else oneedge(S, a, '0110')
    return S


def main():
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    for conf, verts, ops, exact in WITNESSES:
        m, tup, edges = build(ops)
        got = sub_conf(tup, edges, tuple(sorted(verts)))
        same_type = got[:2] == conf[:2]
        ok = same_type and (got[2] == conf[2] if exact else set(conf[2]) <= set(got[2]))
        print(('exact ' if exact else 'up to extra edges ') + ('OK  ' if ok else 'FAIL'), conf,
              f'in a structure with {len(tup)} vertices; found {got[2]}; in the closure: {conf in C}')


if __name__ == '__main__':
    main()
