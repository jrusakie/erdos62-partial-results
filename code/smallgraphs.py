"""Collect connected induced subgraphs (<= KMAX vertices) of all structures of K^{n,e}_t, t <= T,
then close under deletion of edges (keeping connectivity not required), canonicalize, and save."""
import sys, json, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import generate, graph_of
import networkx as nx

def canon_small(k, edges):
    # brute-force canonical form for small graphs: min over permutations of sorted edge tuple
    best = None
    deg = [0]*k
    for u, v in edges: deg[u]+=1; deg[v]+=1
    # restrict permutations to those sorting by degree (descending) to prune
    groups = {}
    for v in range(k): groups.setdefault(-deg[v], []).append(v)
    keys = sorted(groups)
    blocks = [groups[g] for g in keys]
    for perms in itertools.product(*[itertools.permutations(b) for b in blocks]):
        order = [v for p in perms for v in p]
        pos = {v: i for i, v in enumerate(order)}
        E = tuple(sorted(tuple(sorted((pos[u], pos[v]))) for u, v in edges))
        if best is None or E < best: best = E
    return (k, best)

def esu(adj, K):
    """Enumerate connected vertex subsets of size <= K (ESU algorithm)."""
    verts = sorted(adj)
    res = []
    def extend(sub, ext, v):
        res.append(tuple(sub))
        if len(sub) == K: return
        ext = set(ext)
        while ext:
            w = ext.pop()
            nbr_sub = set().union(*[adj[x] for x in sub])
            new_ext = ext | {u for u in adj[w] if u > v and u not in sub and u not in nbr_sub}
            extend(sub + [w], new_ext, v)
    for v in verts:
        extend([v], {u for u in adj[v] if u > v}, v)
    return res

if __name__ == '__main__':
    n = int(sys.argv[1]); e = sys.argv[2]; T = int(sys.argv[3]); K = int(sys.argv[4]); out = sys.argv[5]
    t0 = time.time()
    levels = generate(n, e, T)
    ordered = set()
    for L in levels:
        for C in L:
            verts, edges = graph_of(C)
            adj = {v: set() for v in verts}
            for u, v in edges: adj[u].add(v); adj[v].add(u)
            for sub in esu(adj, K):
                idx = {v: i for i, v in enumerate(sorted(sub))}
                E = tuple(sorted((idx[u], idx[v]) for u, v in edges if u in idx and v in idx))
                ordered.add((len(sub), E))
    print('ordered induced connected subgraphs:', len(ordered), round(time.time()-t0,1), 's', flush=True)
    canon = set()
    for k, E in ordered:
        canon.add(canon_small(k, E))
    print('iso classes (induced):', len(canon), round(time.time()-t0,1), 's', flush=True)
    # close under edge deletion (spanning subgraphs), keep only connected ones
    closed = set(canon)
    frontier = list(canon)
    while frontier:
        k, E = frontier.pop()
        for i in range(len(E)):
            E2 = E[:i] + E[i+1:]
            G = nx.Graph(); G.add_nodes_from(range(k)); G.add_edges_from(E2)
            if not nx.is_connected(G): continue
            c = canon_small(k, E2)
            if c not in closed:
                closed.add(c); frontier.append(c)
    print('iso classes (closed under edge deletion, connected):', len(closed), round(time.time()-t0,1), 's', flush=True)
    json.dump(sorted([[k, list(map(list, E))] for k, E in closed]), open(out, 'w'))
