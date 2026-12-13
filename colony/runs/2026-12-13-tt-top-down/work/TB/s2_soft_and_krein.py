"""K5c: the soft-momentum condition at rank r (helicity r). K4b: the sign of the exchange through a pair of
either norm sign. Exact, Fractions."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "lib")
import GA
ETA = [1, -1, -1, -1]
def mdot(x, y): return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))
# ---- soft condition.  Helicity 1: sum s_n kappa_n = 0.  Helicity 2: sum s_n kappa_n p_n = 0.
# Helicity 3: sum s_n kappa_n P_{p_n} = c id  (P_p(a) = (a.p) p), from M(k,k) = 0 at every null k.
# reaction A + B -> A + B, massive bodies, p1 + p2 = p3 + p4, p1 != p3
mA2, mB2 = 1, 4
p1 = (F(5, 3), F(4, 3), 0, 0)            # Q = 1
p2 = (F(5, 2), F(-3, 2), 0, 0)           # Q = 4
# rotate the pair about the centre of momentum: a boost-free elastic scattering is easiest in the CM frame
# CM frame: p1 = (E1, q), p2 = (E2, -q), p3 = (E1, q'), p4 = (E2, -q'), |q| = |q'|
q, qp = (F(3), F(0), F(4)), (F(0), F(5), F(0))               # |q| = |q'| = 5
E1, E2 = F(13), F(13)                                        # masses^2 = 169 - 25 = 144 both; take another
q, qp = (F(3), F(4), F(0)), (F(0), F(-4), F(3))
def Efor(m2, qq): 
    s = m2 + sum(x * x for x in qq)
    r = F(int(s**0.5 + 0.5)) if False else None
    return s
# choose masses so that the energies are rational: E1 = 13 (m1^2 = 144), E2 = 5*sqrt(2)... use |q| = 5: E = 13
# (m = 12) and E = 5*F(13,12)... simpler: m1 = 12 (E1 = 13), m2 = 0 would be null; take m2^2 = 11 (E2 = 6)
E1, E2 = F(13), F(6)
P = [(E1,) + q, (E2,) + tuple(-x for x in q), (E1,) + qp, (E2,) + tuple(-x for x in qp)]
print("masses^2:", [mdot(p, p) for p in P], " momentum conserved:",
      all(P[0][i] + P[1][i] == P[2][i] + P[3][i] for i in range(4)))
sgn = [1, 1, -1, -1]
kinds = [0, 1, 0, 1]      # A, B, A, B
def rows_rank(rows): return GA.mat_rank([list(r) for r in rows])
# helicity 1: unknown charges (eA, eB): sum s_n e_n = eA + eB - eA - eB = 0 identically: no condition
print("helicity 1: charge conservation in A + B -> A + B holds identically; charges free (2 parameters)")
# helicity 2: columns kappa_A, kappa_B: vectors sum_n in kind s_n p_n
cols = [[sum(sgn[n] * P[n][i] for n in range(4) if kinds[n] == kd) for i in range(4)] for kd in (0, 1)]
print("helicity 2: rank of {sum_A s p, sum_B s p} =", rows_rank(cols), " (1: one relation, kappa_A = kappa_B, 1 free)",
      " sum of the two:", [cols[0][i] + cols[1][i] for i in range(4)])
# helicity 3: maps sum_n in kind s_n P_{p_n}, and id
def Pmat(p): return [F(p[i]) * F(p[j]) for i in range(4) for j in range(4)]
cols3 = [[sum(sgn[n] * Pmat(P[n])[x] for n in range(4) if kinds[n] == kd) for x in range(16)] for kd in (0, 1)]
ident = [F(ETA[i]) if i == j else F(0) for i in range(4) for j in range(4)]
print("helicity 3: rank of {sum_A s P_p, sum_B s P_p, id} =", rows_rank(cols3 + [ident]),
      " (3: only kappa_A = kappa_B = 0, c = 0)")
# the same with a third kind and a second reaction does not help: each elastic reaction alone forces zero
# the null-flux statement used: M(k,k) = 0 on all null k implies M = c id.  10 null vectors, exact rank
nulls = [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0), (1, 0, 0, 1), (1, 0, 0, -1), (5, 3, 4, 0),
         (5, 3, 0, 4), (5, 0, 3, 4), (3, 2, 2, 1), (9, 4, 4, 7), (3, 1, 2, 2)]
sym = [(i, j) for i in range(4) for j in range(i, 4)]
rows = [[(1 if i == j else 2) * F(k[i]) * F(k[j]) for (i, j) in sym] for k in nulls]
print("null-flux map on symmetric forms: rank", rows_rank(rows), "of 10 (kernel of dimension 1: the form of id)")

# ---- the exchange through one mode with [a, a*] = sigma, form <z^n, z^n> = sigma^n n!
def run(sigma, N=7):
    om, g = F(3), F(2)
    t1, t2 = F(5, 7), F(-2, 3)
    tau = t1 + t2
    # operators on polynomials of degree <= N as dict degree -> coeff; a = sigma d/dz, a* = z
    def a(p): return {n - 1: sigma * n * c for n, c in p.items() if n >= 1}
    def ad(p): return {n + 1: c for n, c in p.items()}
    def lin(*terms):
        out = {}
        for c, p in terms:
            for n, v in p.items():
                out[n] = out.get(n, 0) + c * v
        return {n: v for n, v in out.items() if v != 0}
    form = lambda n: sigma**n * F(GA_fact(n))
    ok_ccr = ok_adj = ok_shift = True
    lam = g * tau / (sigma * om)
    for n in range(N):
        e = {n: F(1)}
        ok_ccr &= lin((1, a(ad(e))), (-1, ad(a(e)))) == {n: F(sigma)}
        # adjoint: <z^(n+1), a* z^n> = <a z^(n+1), z^n>
        ok_adj &= form(n + 1) == sigma * (n + 1) * form(n)
        # H = sigma om a* a + g tau (a + a*);  b = a + lam, b* = a* + lam
        H = lin((sigma * om, ad(a(e))), (g * tau, a(e)), (g * tau, ad(e)))
        b = lambda p: lin((1, a(p)), (lam, p))
        bd = lambda p: lin((1, ad(p)), (lam, p))
        H2 = lin((sigma * om, bd(b(e))), (-sigma * g * g * tau * tau / om, e))
        ok_shift &= H == H2
    mutual = -sigma * 2 * g * g * t1 * t2 / om
    return ok_ccr, ok_adj, ok_shift, mutual, [form(n) for n in range(4)]
def GA_fact(n):
    r = 1
    for i in range(2, n + 1): r *= i
    return r
for sigma in (1, -1):
    print("sigma =", sigma, " (ccr, adjoint, completed square, mutual energy, norms):", run(sigma))
