"""Exploration for target C: maximal totally singular codes of the blade-square form.
Exact integer arithmetic only. q(S) = C(|S|,2) + |S & N| mod 2, b(S,T) = |S||T| + |S&T| mod 2."""
import sys
from itertools import combinations

def pc(x): return bin(x).count("1")

def forms(p, q):
    n = p + q
    neg = sum(1 << i for i in range(p, n))
    qf = lambda s: (pc(s) * (pc(s) - 1) // 2 + pc(s & neg)) % 2
    bf = lambda s, t: (pc(s) * pc(t) + pc(s & t)) % 2
    return n, qf, bf

def span(gens):
    S = {0}
    for g in gens:
        S |= {x ^ g for x in S}
    return frozenset(S)

def all_ts_subspaces(n, qf, bf):
    """levels[k] = set of totally singular k-dim subspaces (frozensets)."""
    sing = [s for s in range(1, 2 ** n) if qf(s) == 0]
    levels = [{frozenset([0])}]
    while True:
        nxt = set()
        for C in levels[-1]:
            for s in sing:
                if s in C: continue
                if all(bf(s, c) == 0 for c in C):
                    nxt.add(frozenset(C | {x ^ s for x in C}))
        if not nxt: break
        levels.append(nxt)
    return levels

def gauss(n, qf): return sum(1 - 2 * qf(s) for s in range(2 ** n))

def predicted(p, q):
    n = p + q; r = (p - q) % 8
    if r in (0, 2): return n // 2, 1, 1
    if r in (4, 6): return n // 2 - 1, 4, 1
    if r == 1: return (n + 1) // 2, 1, 2
    if r == 5: return (n - 1) // 2, 4, 2
    return (n - 1) // 2, 2, 1

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
for n in range(1, NMAX + 1):
    for p in range(n, -1, -1):
        q = n - p
        _, qf, bf = forms(p, q)
        G = gauss(n, qf)
        lv = all_ts_subspaces(n, qf, bf)
        # maximal ones at each level
        maxdims = {}
        for k, L in enumerate(lv):
            for C in L:
                # maximal iff no singular vector outside C orthogonal to C
                ext = any(qf(s) == 0 and s not in C and all(bf(s, c) == 0 for c in C) for s in range(1, 2 ** n))
                if not ext:
                    maxdims[k] = maxdims.get(k, 0) + 1
        m, corner, blocks = predicted(p, q)
        assert list(maxdims) == [m], (p, q, maxdims, m)
        # corner rank and anisotropy, Gauss sum reduction for every maximal code
        for C in lv[m]:
            perp = [t for t in range(2 ** n) if all(bf(t, c) == 0 for c in C)]
            assert len(perp) == corner * len(C), (p, q)
            gbar = sum(1 - 2 * qf(t) for t in perp) // len(C)
            assert G == len(C) * gbar
            assert gbar == {1: 1, 2: 0, 4: -2}[corner]
        # lemma for every t.s. code, maximal or not
        for L in lv:
            for C in L:
                perp = [t for t in range(2 ** n) if all(bf(t, c) == 0 for c in C)]
                assert G == sum(1 - 2 * qf(t) for t in perp)
        print(f"({p},{q}) n={n} p-q mod 8={(p-q)%8} G={G:5d} m={m} corner={corner} blocks={blocks} #max codes={maxdims[m]} #ts by dim={[len(L) for L in lv]}")
