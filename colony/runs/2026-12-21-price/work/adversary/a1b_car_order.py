"""A1b: test of the dyadic attacker's corollary: primitive idempotents of the integer CAR order of k rungs have
blade valuation exactly -k. Conjugate the vacuum projector by integral unipotents 1 + n X, X a nilpotent
monomial in v_a, w_a (X^2 = 0), for k = 2, 3 and several n; also by a product of two such."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
import GA
from a1_dyadic import setup, prod, minval  # reuses helpers (prints of a1 run on import)

for k in (2, 3):
    sq, e, f, L, D = setup(k)
    v, w = L, D  # v creation-like, w annihilation-like; D_i L_j + L_j D_i = delta
    vac = prod([GA.mul(w[i], v[i], sq) for i in range(k)], sq)
    Xs = [GA.mul(v[0], w[1], sq), GA.mul(v[0], v[1], sq), GA.mul(w[0], w[k - 1], sq) if k > 2 else GA.mul(w[1], w[0], sq)]
    for X in Xs:
        GA.check(f"k={k}: X^2 = 0", GA.is_zero(GA.mul(X, X, sq)))
    vals = []
    for n in (1, 2, 3, 7, F(1, 2), F(1, 4)):
        U = prod([GA.add(GA.sc(1), GA.scal(n, X)) for X in Xs], sq)
        Ui = prod([GA.sub(GA.sc(1), GA.scal(n, X)) for X in reversed(Xs)], sq)
        GA.check(f"k={k} n={n}: U U^-1 = 1", GA.eq(GA.mul(U, Ui, sq), GA.sc(1)))
        E = prod([U, vac, Ui], sq)
        GA.check(f"k={k} n={n}: idempotent with scalar part 2^-k", GA.eq(GA.mul(E, E, sq), E) and E.get((), 0) == F(1, 2 ** k))
        vals.append((n, minval(E)))
    print(f"k={k}: (n, v2(E)) = {vals}")
    GA.check(f"k={k}: integral n give v2 = -k", all(vv == -k for n, vv in vals if F(n).denominator == 1))
print("FAILURES", GA.FAILURES)
