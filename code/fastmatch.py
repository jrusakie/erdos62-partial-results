"""Small backtracking test for "P is a (not necessarily induced) subgraph of G", for a small connected
pattern P and a sparse host G.  Used instead of networkx's VF2 when the host is large; `selftest` compares
the two on random instances.

Usage: fastmatch.py selftest [trials]
"""
import sys, random


def plan(P):
    """Vertex order for the pattern: each vertex after the first has an earlier neighbour if P is connected."""
    deg = {v: P.degree(v) for v in P}
    order = [max(P, key=lambda v: deg[v])]
    rest = set(P) - set(order)
    while rest:
        v = max(rest, key=lambda v: (sum(1 for w in P[v] if w in order), deg[v]))
        order.append(v)
        rest.discard(v)
    pos = {v: i for i, v in enumerate(order)}
    back = [[pos[w] for w in P[v] if pos[w] < i] for i, v in enumerate(order)]
    need = [deg[v] for v in order]
    return order, back, need


def has_subgraph(adj, P, plan_=None):
    """adj: dict vertex -> set of neighbours (host graph); P: networkx graph."""
    return find_subgraph(adj, P, plan_) is not None


def find_subgraph(adj, P, plan_=None):
    """Return an injective edge-preserving map {pattern vertex: host vertex}, or None."""
    order, back, need = plan_ or plan(P)
    k = len(order)
    img = [None] * k
    used = set()

    def rec(i):
        if i == k:
            return True
        if back[i]:
            b = back[i]
            cand = adj[img[b[0]]]
            for j in b[1:]:
                cand = cand & adj[img[j]]
        else:
            cand = adj.keys()
        for x in cand:
            if x in used or len(adj[x]) < need[i]:
                continue
            img[i] = x
            used.add(x)
            if rec(i + 1):
                return True
            used.discard(x)
        return False

    return {order[i]: img[i] for i in range(k)} if rec(0) else None


def selftest(trials):
    import networkx as nx
    from networkx.algorithms import isomorphism as iso
    rng = random.Random(0)
    agree = 0
    for t in range(trials):
        G = nx.gnm_random_graph(rng.randint(8, 30), rng.randint(8, 50), seed=rng.randrange(10**9))
        P = nx.gnm_random_graph(rng.randint(3, 7), rng.randint(2, 9), seed=rng.randrange(10**9))
        if not nx.is_connected(P):
            continue
        adj = {v: set(G[v]) for v in G}
        a = has_subgraph(adj, P)
        b = iso.GraphMatcher(G, P).subgraph_is_monomorphic()
        assert a == b, (sorted(G.edges()), sorted(P.edges()))
        agree += 1
    print('fastmatch agrees with networkx VF2 on', agree, 'random instances')


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        selftest(int(sys.argv[2]) if len(sys.argv) > 2 else 2000)
