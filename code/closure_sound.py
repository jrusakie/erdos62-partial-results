"""Empirical soundness test of the closure C_5 (proof.md, Section 4A): every configuration of 4 and of 5
vertices of actual structures of K^{2,0110} must lie in data/closure_C5.jsonl.gz.  (Lemma 4A.1 proves
this; the test guards against a programming error.)

Usage: closure_sound.py SEED N [MAXV]
  SEED 0 first checks all sets of 4 and 5 vertices of all structures of levels <= 4 (exhaustive), then
  every seed samples N random structures (up to MAXV vertices, default 250, four styles of choosing the
  amalgamation vertex) and 400 sets of 5 vertices in each, biased towards vertices on edges.
"""
import sys, random, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge, generate
from forbidden import sub_conf
from closure import load

HERE = __file__.rsplit('/', 1)[0]


def gen(rng, maxv):
    S = base(2); q = rng.choice([0.3, 0.5, 0.6, 0.7, 0.8, 0.9]); target = rng.randint(10, maxv)
    style = rng.randrange(4)
    while len(S[1]) < target:
        m, tup, _ = S; vs = sorted(tup)
        if rng.random() < q:
            if style == 0: y = rng.choice(vs)
            elif style == 1: y = vs[-1 - min(len(vs) - 1, int(rng.expovariate(0.5)))]
            elif style == 2: y = vs[min(len(vs) - 1, int(rng.expovariate(0.3)))]
            else: y = vs[rng.randrange(len(vs) // 2, len(vs))] if len(vs) > 1 else vs[0]
            S = oneedge(S, y, '0110')
        else:
            x = max(0, m - 1 - int(rng.expovariate(0.3))) if style == 1 else rng.randrange(m)
            S = edgeless(S, x)
    return S


def main():
    seed, N = int(sys.argv[1]), int(sys.argv[2]); maxv = int(sys.argv[3]) if len(sys.argv) > 3 else 250
    C = load(HERE + '/../data/closure_C5.jsonl.gz')
    rng = random.Random(seed); t0 = time.time(); seen = set()
    if seed == 0:
        for L in generate(2, '0110', 4):
            for Cn in L:
                m, tups, edges = Cn; tup = dict(tups)
                for r in (4, 5):
                    for sub in itertools.combinations(sorted(tup), r):
                        seen.add(sub_conf(tup, edges, sub))
        print('levels <= 4, all sets of 4 and 5 vertices:', len(seen), 'distinct configurations,',
              sum(1 for c in seen if c not in C), 'outside the closure', flush=True)
    for it in range(N):
        m, tup, edges = gen(rng, maxv); vs = sorted(tup)
        ev = sorted({v for e in edges for v in e})
        for _ in range(400):
            if len(ev) >= 5 and rng.random() < 0.7:
                u = rng.choice(ev); near = [w for w in ev if abs(w - u) < rng.choice([10, 30, 100])]
                if len(near) < 5: continue
                sub = tuple(sorted(rng.sample(near, 5)))
            else:
                if len(vs) < 5: break
                sub = tuple(sorted(rng.sample(vs, 5)))
            seen.add(sub_conf(tup, edges, sub))
            for drop in sub:                                  # its 4-vertex subsets too
                seen.add(sub_conf(tup, edges, tuple(v for v in sub if v != drop)))
    notin = [c for c in seen if c not in C]
    by = {}
    for c in seen: by[len(c[1])] = by.get(len(c[1]), 0) + 1
    print(f'seed {seed}: {N} random structures; distinct configurations by size {sorted(by.items())};'
          f' outside the closure: {len(notin)}', round(time.time() - t0), 's')
    for c in notin[:5]: print('  OUTSIDE (bug!):', c)
    unseen4 = sorted(c for c in C if len(c[1]) == 4 and c not in seen)
    print(f'4-vertex configurations of the closure not seen in this run: {len(unseen4)}')
    for c in unseen4: print('  ', c)


if __name__ == '__main__':
    main()
