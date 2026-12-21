"""Independent verifier (v10) for Computation L.4: the class K^{2,0110}.

Written from the definitions only (proof.md Sec. 1.4 and Sec. 4, and the task brief).

Structure representation H = (m, h, E):
  m : number of points, the points are 0..m-1 (linear order = numeric order)
  h : tuple of length m; h[v] = h1(v) if v is a vertex (v in U), else -1
  E : tuple of edges (a, b) with a < b, sorted lexicographically
Order-isomorphism is equality of this triple.
"""
from collections import Counter

BASE = (2, (-1, 0), ())          # points {0,1}, U = {1}, h1(1) = 0, no edges


# ---------------------------------------------------------------- operations
def edgeless(H, x):
    """Edgeless amalgamation at point x: [0,x) shared, [x,m) duplicated.
    copy 0 of z keeps z, copy 1 of z >= x becomes z + (m - x)."""
    m, h, E = H
    if not 0 <= x < m:
        raise ValueError("edgeless: x out of range")
    s = m - x
    h2 = list(h) + [-1] * s            # copy 0 (and the shared part) = identity
    for z in range(x, m):              # copy 1
        hz = h[z]
        if hz >= 0:
            h2[z + s] = hz if hz < x else hz + s
    E2 = set(E)
    for (a, b) in E:
        if b >= x:                     # otherwise the edge is shared
            E2.add((a if a < x else a + s, b + s))
    return (m + s, tuple(h2), tuple(sorted(E2)))


def one_edge(H, y):
    """One-edge amalgamation at vertex y, p = h1(y).  Blocks in order:
    [0,p) shared | copy0 of [p,y) | copy1 of [p,y) | copy1 of [y,m) | copy0 of [y,m).
    With d = y-p:  map0(z) = z (z<y), z+(m-p) (z>=y);  map1(z) = z (z<p), z+d (z>=p).
    New edge: map1(y)--map0(y)."""
    m, h, E = H
    p = h[y]
    if p < 0:
        raise ValueError("one_edge: y is not a vertex")
    d = y - p
    s0 = m - p
    h2 = [-1] * (2 * m - p)
    for z in range(m):                 # copy 0
        hz = h[z]
        if hz >= 0:
            if z < y:
                h2[z] = hz
            else:
                h2[z + s0] = hz if hz < y else hz + s0
    for z in range(p, m):              # copy 1 (points < p are shared)
        hz = h[z]
        if hz >= 0:
            h2[z + d] = hz if hz < p else hz + d
    E2 = set()
    for (a, b) in E:
        E2.add((a if a < y else a + s0, b if b < y else b + s0))
        E2.add((a if a < p else a + d, b if b < p else b + d))
    E2.add((y + d, y + s0))
    return (2 * m - p, tuple(h2), tuple(sorted(E2)))


def vertices(H):
    return [v for v, hv in enumerate(H[1]) if hv >= 0]


def children(H):
    """All children, with repetitions: m edgeless ones then |U| one-edge ones."""
    m, h, E = H
    for x in range(m):
        yield ('E', x), edgeless(H, x)
    for y in range(m):
        if h[y] >= 0:
            yield ('O', y), one_edge(H, y)


def apply_op(H, op):
    kind, arg = op
    if kind == 'E':
        return edgeless(H, arg)
    if kind == 'O':
        return one_edge(H, arg)
    raise ValueError(op)


# ------------------------------------------- literal (block-label) version
def _build(H, labels, mp, newedge):
    m, h, E = H
    m2 = len(labels)
    assert len(set(labels)) == m2
    for c in (0, 1):                      # each copy must be an order embedding
        imgs = [mp(c, z) for z in range(m)]
        assert all(imgs[i] < imgs[i + 1] for i in range(m - 1))
    cover = set(mp(0, z) for z in range(m)) | set(mp(1, z) for z in range(m))
    assert cover == set(range(m2))
    h2 = [-1] * m2
    for c in (0, 1):
        for v in range(m):
            if h[v] >= 0:
                a, b = mp(c, v), mp(c, h[v])
                assert h2[a] in (-1, b)
                h2[a] = b
    E2 = set()
    for c in (0, 1):
        for (a, b) in E:
            u, w = mp(c, a), mp(c, b)
            E2.add((min(u, w), max(u, w)))
    if newedge is not None:
        E2.add((min(newedge), max(newedge)))
    return (m2, tuple(h2), tuple(sorted(E2)))


def edgeless_literal(H, x):
    m = H[0]
    labels = ([('W', z) for z in range(x)] + [(0, z) for z in range(x, m)]
              + [(1, z) for z in range(x, m)])
    pos = {lab: i for i, lab in enumerate(labels)}
    mp = lambda c, z: pos[('W', z)] if z < x else pos[(c, z)]
    return _build(H, labels, mp, None)


def one_edge_literal(H, y):
    m, h = H[0], H[1]
    p = h[y]
    labels = ([('S', z) for z in range(p)] + [(0, z) for z in range(p, y)]
              + [(1, z) for z in range(p, y)] + [(1, z) for z in range(y, m)]
              + [(0, z) for z in range(y, m)])
    pos = {lab: i for i, lab in enumerate(labels)}
    mp = lambda c, z: pos[('S', z)] if z < p else pos[(c, z)]
    R = _build(H, labels, mp, (mp(0, y), mp(1, y)))
    # KS96: h1(y^0) = min of copy-0 block of [p,y), h1(y^1) = min of copy-1 block of [p,y)
    assert R[1][mp(0, y)] == pos[(0, p)] and R[1][mp(1, y)] == pos[(1, p)]
    return R


def validate(H):
    """Structural sanity: pointers below their vertex, edges inside U, h1 differs on
    every edge.  Also returns whether Lemma C.1(1) / nesting holds (for a<b: h1(b)<h1(a))."""
    m, h, E = H
    assert len(h) == m
    for v in range(m):
        if h[v] >= 0:
            assert h[v] < v
    nested = True
    for (a, b) in E:
        assert 0 <= a < b < m and h[a] >= 0 and h[b] >= 0 and h[a] != h[b]
        if not (h[b] < h[a]):
            nested = False
    assert len(set(E)) == len(E) and list(E) == sorted(E)
    return nested


# ------------------------------------------------------- L(D_H) and 2-cores
def line_cores(H):
    """2-cores of the non-bipartite components of L(D_H) (as undirected graph).
    Returns a list of (n, edges) with core vertices relabelled 0..n-1 in the order of the
    arcs (arcs ordered like the edges of E).  D_H: edge oriented from smaller h1 to larger."""
    m, h, E = H
    ne = len(E)
    if ne < 3:
        return []
    head = [0] * ne
    outa = {}
    for i, (a, b) in enumerate(E):
        ha, hb = h[a], h[b]
        if ha < hb:
            u, w = a, b
        elif hb < ha:
            u, w = b, a
        else:
            raise AssertionError("equal h1 on an edge")
        head[i] = w
        lst = outa.get(u)
        if lst is None:
            outa[u] = [i]
        else:
            lst.append(i)
    adj = [[] for _ in range(ne)]
    for i in range(ne):
        lst = outa.get(head[i])
        if lst:
            ai = adj[i]
            for j in lst:              # arc i = (u->w) joined to arc j = (w->z)
                ai.append(j)
                adj[j].append(i)
    col = [-1] * ne
    res = []
    for s in range(ne):
        if col[s] >= 0:
            continue
        col[s] = 0
        comp = [s]
        stack = [s]
        bip = True
        while stack:
            v = stack.pop()
            cv = col[v]
            for u in adj[v]:
                cu = col[u]
                if cu < 0:
                    col[u] = cv ^ 1
                    comp.append(u)
                    stack.append(u)
                elif cu == cv:
                    bip = False
        if bip:
            continue
        deg = {v: len(adj[v]) for v in comp}
        q = [v for v in comp if deg[v] <= 1]
        removed = set()
        while q:
            v = q.pop()
            if v in removed:
                continue
            removed.add(v)
            for u in adj[v]:
                if u not in removed:
                    deg[u] -= 1
                    if deg[u] <= 1:
                        q.append(u)
        core = sorted(v for v in comp if v not in removed)
        idx = {v: k for k, v in enumerate(core)}
        edges = []
        for v in core:
            iv = idx[v]
            for u in adj[v]:
                iu = idx.get(u)
                if iu is not None and iv < iu:
                    edges.append((iv, iu))
        edges.sort()
        res.append((len(core), tuple(edges)))
    return res


# --------------------------------------------------------- canonical form
def _adjlist(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj


def _refine(adj, colors, k):
    """Colour refinement of an ordered partition given as ranks 0..k-1 (isomorphism
    invariant: new cells are ordered by (old colour, sorted multiset of neighbour colours))."""
    n = len(adj)
    while True:
        sigs = [(colors[v], tuple(sorted([colors[u] for u in adj[v]]))) for v in range(n)]
        order = sorted(set(sigs))
        if len(order) == k:
            return colors, k
        rank = {sg: i for i, sg in enumerate(order)}
        colors = [rank[sg] for sg in sigs]
        k = len(order)


def _individualize(colors, v):
    c = colors[v]
    new = [2 * x for x in colors]
    for u, x in enumerate(colors):
        if x == c and u != v:
            new[u] = 2 * c + 1
    vals = sorted(set(new))
    r = {x: i for i, x in enumerate(vals)}
    return [r[x] for x in new], len(vals)


def canonical_form(n, edges):
    """Exact canonical certificate (n, sorted edge tuple) = lexicographic minimum over the
    leaves of the individualization-refinement tree; subtrees are pruned only via
    automorphisms (found from equal leaf certificates) that fix the current path."""
    adj = _adjlist(n, edges)
    if n == 0:
        return (0, ())
    best = [None]
    leaves = {}           # certificate -> labelling (tuple)
    autos = []            # automorphisms as tuples g[v]

    def leaf(colors):
        cert = tuple(sorted((colors[a], colors[b]) if colors[a] < colors[b]
                            else (colors[b], colors[a]) for a, b in edges))
        lab = tuple(colors)
        old = leaves.get(cert)
        if old is None:
            leaves[cert] = lab
        else:
            inv = [0] * n
            for v, l in enumerate(old):
                inv[l] = v
            g = tuple(inv[lab[v]] for v in range(n))       # old^-1 o new
            autos.append(g)
        if best[0] is None or cert < best[0]:
            best[0] = cert

    def orbit_hit(v, explored, path):
        gens = [g for g in autos if all(g[p] == p for p in path)]
        if not gens:
            return False
        orb = {v}
        stack = [v]
        while stack:
            x = stack.pop()
            for g in gens:
                y = g[x]
                if y not in orb:
                    orb.add(y)
                    stack.append(y)
        return any(u in orb for u in explored)

    def search(colors, k, path):
        colors, k = _refine(adj, colors, k)
        if k == n:
            leaf(colors)
            return
        cnt = Counter(colors)
        target = min(c for c in range(k) if cnt[c] > 1)
        cell = [v for v in range(n) if colors[v] == target]
        explored = []
        for v in cell:
            if explored and orbit_hit(v, explored, path):
                continue
            explored.append(v)
            c2, k2 = _individualize(colors, v)
            search(c2, k2, path + [v])

    search([0] * n, 1, [])
    return (n, best[0])


def cert_graph(cert):
    """The graph represented by a certificate."""
    return cert[0], list(cert[1])


# ------------------------------------------------------ colouring, odd cycles
def is_connected(n, adj):
    if n == 0:
        return True
    seen = {0}
    st = [0]
    while st:
        v = st.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                st.append(u)
    return len(seen) == n


def odd_cycle(n, adj):
    """Return an odd cycle (list of vertices) of a connected graph, or None if bipartite."""
    level = [-1] * n
    par = [-1] * n
    level[0] = 0
    order = [0]
    for v in order:
        for u in adj[v]:
            if level[u] < 0:
                level[u] = level[v] + 1
                par[u] = v
                order.append(u)
    for a in range(n):
        for b in adj[a]:
            if level[a] == level[b]:
                pa, pb = [a], [b]
                x, y = a, b
                while x != y:
                    x, y = par[x], par[y]
                    pa.append(x)
                    pb.append(y)
                # pa ends at lca, pb ends at lca
                cyc = pa + pb[-2::-1]
                return cyc
    return None


def check_cycle(cyc, adjset):
    k = len(cyc)
    return (k % 2 == 1 and k >= 3 and len(set(cyc)) == k
            and all(cyc[(i + 1) % k] in adjset[cyc[i]] for i in range(k)))


def colour(n, adj, q):
    """DSATUR backtracking: a proper q-colouring as a list, or None."""
    col = [-1] * n
    deg = [len(a) for a in adj]

    def pick():
        best, bkey = -1, None
        for v in range(n):
            if col[v] < 0:
                sat = len({col[u] for u in adj[v] if col[u] >= 0})
                key = (sat, deg[v])
                if bkey is None or key > bkey:
                    best, bkey = v, key
        return best

    def bt(done):
        if done == n:
            return True
        v = pick()
        used = {col[u] for u in adj[v] if col[u] >= 0}
        for c in range(q):
            if c not in used:
                col[v] = c
                if bt(done + 1):
                    return True
                col[v] = -1
        return False

    return list(col) if bt(0) else None
