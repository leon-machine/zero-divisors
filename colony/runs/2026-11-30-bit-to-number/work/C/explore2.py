"""Doubly-even codes in Cl(n,0): maximal dimension, Gauss sum of the even part, self-dual count.
And the general-signature version: codes inside the even subalgebra."""
import sys
def pc(x): return bin(x).count("1")
def run(p, q, verbose=True):
    n = p + q
    neg = sum(1 << i for i in range(p, n))
    qf = lambda s: (pc(s) * (pc(s) - 1) // 2 + pc(s & neg)) % 2
    bf = lambda s, t: (pc(s) * pc(t) + pc(s & t)) % 2
    E = [s for s in range(2 ** n) if pc(s) % 2 == 0]
    GE = sum(1 - 2 * qf(s) for s in E)
    G = sum(1 - 2 * qf(s) for s in range(2 ** n))
    # Gauss sum of the opposite signature
    qf2 = lambda s: (pc(s) * (pc(s) - 1) // 2 + pc(s & ~neg & (2 ** n - 1))) % 2
    G2 = sum(1 - 2 * qf2(s) for s in range(2 ** n))
    assert 2 * GE == G + G2
    sing = [s for s in E if s and qf(s) == 0]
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
    mE = len(levels) - 1
    # all maximal ones have the same dim?
    dims = set()
    for k, L in enumerate(levels):
        for C in L:
            if not any(s not in C and all(bf(s, c) == 0 for c in C) for s in sing):
                dims.add(k)
    full = 2 ** n - 1
    selfdual = sum(1 for C in levels[mE] if 2 * mE == n)
    print(f"({p},{q}) n={n} G={G} G_opp={G2} G_even={GE} max dim in even part={mE} maximal dims={sorted(dims)} "
          f"q(full)={qf(full)} self-dual-size codes in even part={selfdual} levels={[len(L) for L in levels]}")
    return mE, GE
N = int(sys.argv[1])
for n in range(1, N + 1):
    run(n, 0)
print()
for n in (4, 6, 8):
    for p in range(n, -1, -1):
        run(p, n - p)
