"""Exact test for membership in Age(Sh_2(omega)), independent of networkx subgraph matching.

A finite graph F is a subgraph of Sh_2(omega) iff some orientation of its edges passes the following
test. Give every vertex v two "ends" t(v), h(v); for every arc u -> v identify h(u) with t(v)
(union-find). The orientation passes iff (i) t(v) and h(v) never fall in the same class, (ii) no two
vertices get the same pair of classes (t(v), h(v)), and (iii) the digraph on classes with an arc
t(v) -> h(v) for every vertex v is acyclic.

Proof sketch. If F embeds, v -> (a_v, b_v) with a_v < b_v, orient u -> v when b_u = a_v. The forced
identifications only identify ends carrying the same integer, so (i)-(iii) hold. Conversely, number
the classes along a topological order of the digraph in (iii); v -> (class of t(v), class of h(v)) is
then an injective map into Sh_2 sending edges to edges.

Usage: shift_age.py "0-1,0-3,..."   (edge list)
"""
import sys, itertools


def find(p, x):
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    return x


def passes(n, arcs):
    p = list(range(2 * n))          # 2v = t(v), 2v+1 = h(v)
    for u, v in arcs:
        a, b = find(p, 2 * u + 1), find(p, 2 * v)
        if a != b:
            p[a] = b
    pairs = set()
    out = {}
    for v in range(n):
        a, b = find(p, 2 * v), find(p, 2 * v + 1)
        if a == b or (a, b) in pairs:
            return False
        pairs.add((a, b))
        out.setdefault(a, set()).add(b)
    # acyclicity of the class digraph
    colour = {}

    def dfs(x):
        colour[x] = 1
        for y in out.get(x, ()):
            c = colour.get(y, 0)
            if c == 1 or (c == 0 and not dfs(y)):
                return False
        colour[x] = 2
        return True

    return all(colour.get(x, 0) == 2 or dfs(x) for x in list(out))


def in_shift_age(n, edges):
    for bits in range(1 << len(edges)):
        arcs = [(u, v) if (bits >> i) & 1 else (v, u) for i, (u, v) in enumerate(edges)]
        if passes(n, arcs):
            return True, arcs
    return False, None


if __name__ == '__main__':
    edges = [tuple(map(int, s.split('-'))) for s in sys.argv[1].split(',')]
    n = 1 + max(max(e) for e in edges)
    ok, arcs = in_shift_age(n, edges)
    print('subgraph of Sh_2(omega):', ok, ('orientation ' + str(arcs)) if ok else '')
