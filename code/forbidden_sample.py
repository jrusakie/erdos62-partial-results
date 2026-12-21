"""Sample k-vertex substructures of random deep structures of K^{2,e} (random operation sequences)
and report which candidate configurations not explained by (I0)-(I2) are still never seen."""
import sys, random, itertools, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kne import base, edgeless, oneedge, canon, generate
from forbidden import sub_conf, candidates
from forbidden_filter import violates

def random_structure(e, depth, rng, pref_edge=0.6):
    S = base(2)
    for _ in range(depth):
        m, tup, edges = S
        if rng.random() < pref_edge:
            y = rng.choice(sorted(tup))
            S = oneedge(S, y, e)
        else:
            x = rng.randrange(m)
            S = edgeless(S, x)
        if len(S[1]) > 60:
            break
    return S

def main():
    e, k, nstruct, per, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(seed)
    t0 = time.time()
    cand = candidates(e, k)
    target = {c for c in cand if violates(c) is None}
    seen = set()
    # exhaustive part: levels <= 4
    for L in generate(2, e, 4):
        for C in L:
            m, tups, edges = C
            tup = dict(tups)
            for S in itertools.combinations(sorted(tup), k):
                seen.add(sub_conf(tup, edges, S))
    print('after exhaustive level 4: unseen', len(target - seen), flush=True)
    for it in range(nstruct):
        S = random_structure(e, rng.randrange(5, 12), rng)
        m, tup, edges = S
        vs = sorted(tup)
        if len(vs) < k: continue
        for _ in range(per):
            sub = tuple(sorted(rng.sample(vs, k)))
            seen.add(sub_conf(tup, edges, sub))
        if it % 2000 == 0:
            print(it, 'unseen', len(target - seen), round(time.time() - t0), 's', flush=True)
    un = sorted(target - seen, key=lambda c: (len(c[2]), c))
    print('final unseen (not explained by I0-I2):', len(un))
    for c in un: print(' ', c)
    bad = [c for c in seen if violates(c) is not None]
    print('seen but violating (should be 0):', len(bad))

if __name__ == '__main__':
    main()
