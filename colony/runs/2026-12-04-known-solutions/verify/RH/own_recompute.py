"""Referee RH: own exact recomputations (not a store check).
(1) Which unit preserves the massive Hestenes Dirac equation D psi I sigma_3 = m psi e_0, read on plane-wave
    amplitudes: p psi0 = m psi0 e0 (p^2 = m^2).  Left I_4, right I_4 (equal on even psi0) and right I sigma_3.
(2) On the fibre E_k: right I sigma_3 preserves ker_k, commutes with P(t,k), keeps the flux density; left I_4
    and right I sigma_3 agree on half of the range of Lambda_k and are opposite on the other half.
(3) Vaidya: backward outgoing null ray from (v1, 2M) stays above 2M - (v1 - v)/2 (dr/dv = (1 - 2m/r)/2 <= 1/2),
    so positive at v0 iff v1 - v0 < 4M; exact instance.
(4) Kerr-Schild to Painleve-Gullstrand displacement h' = 1/(1+x), x = sqrt(r/2M), from t_PG - t_KS computed via
    the two Schwarzschild time shifts, differentiated exactly (rational x)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/phys-graph/lib")
import GA
SQ = GA.sig(1, 3)
G = [GA.gen(i) for i in range(4)]
def m(*xs):
    o = GA.sc(1)
    for x in xs:
        o = GA.mul(o, x, SQ)
    return o
def vec(c): return GA.add(*[GA.scal(F(ci), G[i]) for i, ci in enumerate(c)])
def sc(x): return x.get((), F(0))
def vdot(a, b): return sc(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))
I4 = m(G[0], G[1], G[2], G[3]); Is3 = m(G[2], G[1])   # I sigma_3 = gamma_2 gamma_1 (store's stated form)
e0 = G[0]
ok = True
# (1)
for (pc, mass) in (((5, 4, 0, 0), 3), ((13, 0, 5, 12), 0), ((7, 2, 3, 6), 0), ((3, 1, 2, 0), 2)):
    p = vec(pc); assert vdot(p, p) == mass * mass
    psi0 = GA.add(m(p, e0), GA.sc(mass)) if mass else m(p, e0, vec((1, 0, 0, 1)), e0)  # massless: any p X
    if mass == 0:
        psi0 = m(p, vec((2, 1, 0, 1)))       # even, p psi0 = p^2 X = 0
    def sol(x, mm=mass): return GA.eq(m(p, x), GA.scal(F(mm), m(x, e0)))
    assert sol(psi0) and not GA.eq(psi0, GA.sc(0))
    L = sol(m(I4, psi0)); R = sol(m(psi0, I4)); H = sol(m(psi0, Is3))
    Lneg = sol(m(I4, psi0), -mass)
    print(f"m={mass}: left I4 keeps solution: {L}; right I4: {R}; right I sigma3: {H}; left I4 gives mass -m: {Lneg}")
    if mass:
        ok = ok and (not L) and (not R) and H and Lneg
    else:
        ok = ok and L and R and H
    # the 'phase' psi -> psi e^{I4 theta} at cos = 3/5, sin = 4/5
    ph = GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), I4))
    print("   psi0 e^{I4 theta} still a solution:", sol(m(psi0, ph)), "; psi0 e^{I sigma3 theta}:", sol(m(psi0, GA.add(GA.sc(F(3,5)), GA.scal(F(4,5), Is3)))))
# (2)
def even(seed):
    bl = [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]
    return {b: F((seed * (j + 2) * 7 + j * j + 3) % 11 - 5, 1 + (seed + j) % 3) for j, b in enumerate(bl)}
basis = [{b: F(1)} for b in [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]]
for kc in ((1, 1, 0, 0), (5, 3, 4, 0), (3, 2, 2, 1)):
    k = vec(kc); Lk = GA.scal(F(1) / (2 * vdot(e0, k)), m(e0, k))
    for s in (1, 2, 3):
        X = even(s)
        # ker preserved, commutation, flux kept
        Y = m(X, Is3)
        ok = ok and GA.eq(m(Lk, Y), m(m(Lk, X), Is3))
        J = lambda Z: m(Z, e0, GA.reverse(Z))
        ok = ok and vdot(J(Y), k) == vdot(J(X), k)
    # range of Lambda_k: span of Lk * basis; compare left I4 and right Is3 there
    rng = [m(Lk, b) for b in basis]
    agree = [x for x in rng if GA.eq(m(I4, x), m(x, Is3))]
    # build the involution S = L_{I4} R_{Is3} on the range and find dims of +-1 eigenspaces by sampling combos
    def S(x): return m(I4, x, Is3)
    plus = [GA.add(x, GA.scal(F(-1), S(x))) for x in rng]   # (1 - S)x lies in the -1 eigenspace
    minus = [GA.add(x, S(x)) for x in rng]                  # (1 + S)x lies in the +1 eigenspace
    def rank(vs):
        keys = sorted({b for v in vs for b in v})
        rows = [[v.get(b, F(0)) for b in keys] for v in vs]
        r = 0; cols = len(keys)
        for c in range(cols):
            piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
            if piv is None: continue
            rows[r], rows[piv] = rows[piv], rows[r]
            for i in range(len(rows)):
                if i != r and rows[i][c] != 0:
                    f = rows[i][c] / rows[r][c]
                    rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
            r += 1
        return r
    rr, rp, rm = rank(rng), rank(minus), rank(plus)
    # on the +1 space of S: I4 x Is3 = x  =>  I4 x = -x Is3 (since Is3^2 = -1 => x = I4 x Is3 => x Is3 = -I4 x)
    print(f"k={kc}: dim range {rr}; dim(S=+1, left I4 = -right Is3) {rp}; dim(S=-1, left I4 = +right Is3) {rm}")
    ok = ok and rr == 4 and rp == 2 and rm == 2
# (3) Vaidya comparison bound, instance M = 1, v1 - v0 = 3 (< 4M): r(v0) >= 2 - 3/2 = 1/2 > 0; at 4M the bound hits 0
M = F(1)
for d in (F(3), F(4), F(5)):
    print(f"v1 - v0 = {d}: lower bound on r(v0) of the backward ray from (v1, 2M) = {2*M - d/2}")
ok = ok and 2 * M - F(3) / 2 > 0 and 2 * M - F(4) / 2 == 0
# (4) t_PG - t_KS: t_KS = t_s + 2M ln(x^2 - 1), t_PG = t_s + 2M (2x + ln((x-1)/(x+1))); derivative in r:
# d/dx [4M x + 2M ln(x-1) - 2M ln(x+1) - 2M ln(x-1) - 2M ln(x+1)] = 4M - 4M/(x+1) = 4M x/(x+1); times dx/dr = 1/(4M x)
for x in (F(3, 2), F(2), F(7)):
    hp = (4 * M - 4 * M / (x + 1)) / (4 * M * x)
    beta = 1 / x
    ok = ok and hp == 1 / (1 + x) == beta / (1 + beta)
# orientation: (t_s, r_*) -> (T, X) on the exterior, Jacobian kappa^2 e^{2 kappa r_*} > 0 at a rational instance
# with A = e^{kappa r_*}, c = cosh, s = sinh of kappa t_s (c^2 - s^2 = 1): T = A s, X = A c
for (A, c, s_) in ((F(2), F(5, 4), F(3, 4)), (F(1, 3), F(13, 5), F(12, 5))):
    kap = F(1, 4)
    dT_dt, dT_dr = A * c * kap, A * s_ * kap
    dX_dt, dX_dr = A * s_ * kap, A * c * kap
    jac = dT_dt * dX_dr - dT_dr * dX_dt
    ok = ok and jac == kap * kap * A * A and jac > 0
print("ALL OK" if ok else "SOMETHING FAILED")
