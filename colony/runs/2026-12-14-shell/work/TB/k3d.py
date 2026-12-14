import sys
sys.path.insert(0, "lib")
from fractions import Fraction as Fr
import GA
from GA import mul, add, sub, scal, sc, gen, is_zero, eq

def grade(x, r):
    return {b: c for b, c in x.items() if len(b) == r}

def test(n, r, two_sided, ps):
    """Cl(1,n-1). Field G(x) = x A x / Q^p (two-sided) or x A / Q^p (one-sided), A a constant r-vector.
    grad(G) = Q^{-p-1} [ Q grad(N) - 2p x N ],  N the numerator. Returns the p in ps for which it vanishes
    at the sample points for every basis r-blade A."""
    S = GA.sig(1, n - 1)
    BL = GA.all_blades(n)
    rec = [scal(S[i], gen(i)) for i in range(n)]    # reciprocal frame
    pts = [[Fr(c) for c in p] for p in ([2, 1, -1, 3, 1, -2][:n], [1, 3, 2, -1, 2, 1][:n])]
    good = []
    for p in ps:
        ok = True
        for xs in pts:
            x = {(i,): xs[i] for i in range(n) if xs[i] != 0}
            Q = mul(x, x, S).get((), Fr(0))
            assert Q != 0
            for b in [b for b in BL if len(b) == r]:
                A = {b: Fr(1)}
                if two_sided:
                    N = mul(mul(x, A, S), x, S)
                    dN = {}
                    for a in range(n):
                        t = add(mul(mul(gen(a), A, S), x, S), mul(mul(x, A, S), gen(a), S))
                        dN = add(dN, mul(rec[a], t, S))
                else:
                    N = mul(x, A, S)
                    dN = {}
                    for a in range(n):
                        dN = add(dN, mul(rec[a], mul(gen(a), A, S), S))
                T = sub(scal(Q, dN), scal(2 * p, mul(x, N, S)))
                if not is_zero(T):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            good.append(p)
    return good

ps = [Fr(j, 2) for j in range(0, 17)]
print("two-sided x A x / Q^p, exponents p (halves, 0..8) with zero gradient")
for n in (3, 4, 5, 6):
    for r in range(0, n + 1):
        print("  n =", n, " grade", r, ":", [str(p) for p in test(n, r, True, ps)])
print("one-sided x A / Q^p")
for n in (3, 4, 5, 6):
    print("  n =", n, " grade 2:", [str(p) for p in test(n, 2, False, ps)], " grade 1:", [str(p) for p in test(n, 1, False, ps)])
