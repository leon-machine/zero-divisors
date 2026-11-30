from common import *

def PiL(T, p):
    """(1/3) tr T (id - p p / Q(p))"""
    return mscal(trace(T) / 3, madd(idmat(), dyad(p), -1 / Q(p)))

def bform(T1, T2):
    return pair(T1, T2) - F(1, 2) * trace(T1) * trace(T2)

def field_of(Ssrc, p):
    """h = 2 (S - 1/2 id tr S) / Q(p)  in units 8 pi G = 1"""
    return mscal(2 / Q(p), madd(Ssrc, idmat(), -F(1, 2) * trace(Ssrc)))

# conserved sources at p: project a symmetric map
def conserved(T, p):
    """T - (p x + x p) + ... : build a conserved source from a generic symmetric map by the projector"""
    q = Q(p)
    Pm = madd(idmat(), dyad(p), -1 / q)          # projector matrix (as map)
    # T' = P T P
    return mat_of(lambda a: apply(Pm, apply(T, apply(Pm, a))))

p = (3, 1, 0, 2)   # timelike
T = conserved([[F(2), 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]], p)
assert mapvec(T, p) == [0, 0, 0, 0] and all(T[m][n] == T[n][m] for m in range(4) for n in range(4))
h = field_of(T, p)
G = einstein(h, p)
print("E_p[h[T]] = +T ?", G == T, " = -T ?", G == mscal(-1, T))
PL = PiL(T, p)
print("PiL conserved:", mapvec(PL, p) == [0, 0, 0, 0], "trace PiL T =", trace(PL), "trace T =", trace(T))
# PiL is (Q id - pp) psi with Q psi = tr T/3
# interaction with admixture beta
for beta in (0, 1, -3, F(1, 2)):
    T1 = conserved([[F(1), 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]], p)
    Sb = madd(T, PL, beta)
    hb = field_of(Sb, p)
    inter = F(1, 2) * pair(T1, hb)
    pred = (bform(T1, T) - F(beta, 6) * trace(T1) * trace(T)) / Q(p)
    print(beta, inter == pred, einstein(hb, p) == mscal(-1, Sb) or einstein(hb, p) == Sb)
# static: two bodies at rest, spatial momentum
ps = (0, 1, 2, 2)
T1 = [[F(0)] * 4 for _ in range(4)]; T1[0][0] = F(7)
T2 = [[F(0)] * 4 for _ in range(4)]; T2[0][0] = F(11)
assert mapvec(T1, ps) == [0, 0, 0, 0]
e0 = F(1, 2) * pair(T1, field_of(T2, ps))
for beta in (0, 1, -3, F(1, 2), 3):
    Sb = madd(T2, PiL(T2, ps), beta)
    eb = F(1, 2) * pair(T1, field_of(Sb, ps))
    print("static ratio beta=", beta, eb / e0, " expected", 1 - F(beta, 3))
# cone: TT pairing of PiL*Q
k, (m1, m2) = ((5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))])
ep, ex = tt_maps(m1, m2)
QPi = madd(mscal(Q(k), idmat()), dyad(k), -1)
print("TT pairing with (Q id - kk) at null k:", pair(ep, QPi), pair(ex, QPi), " with id:", pair(ep, idmat()))

# massive-mode operator: E'_p[h] = E_p[h] + mu (Q id - p p) Rs_p[h]
def Emass(H, p, mu):
    return madd(einstein(H, p), madd(mscal(Q(p), idmat()), dyad(p), -1), mu * scalar_curv(H, p))
def kernel_dim(op, p):
    rows = [flat(op(Hb, p)) for Hb in sym_basis()]
    return 10 - rank(rows)
mu = F(1, 12)
for pp in [(1, 0, 0, 1), (5, 3, 0, 4), (-5, 3, 0, 4), (2, 0, 0, 0), (3, 1, 0, 2), (4, 2, 2, 2), (0, 1, 2, 2), (1, 0, 0, 0)]:
    kd0 = kernel_dim(lambda H, p: einstein(H, p), pp)
    kd1 = kernel_dim(lambda H, p: Emass(H, p, mu), pp)
    # displacement invariance, symmetry of pairing, conservation
    disp_ok = all(flat(Emass(outer(pp, [1 if i == j else 0 for i in range(4)]), pp, mu)) == [0] * 16 for j in range(4))
    sb = sym_basis()
    sym_ok = all(pair(sb[i], Emass(sb[j], pp, mu)) == pair(sb[j], Emass(sb[i], pp, mu)) for i in range(10) for j in range(10))
    cons_ok = all(mapvec(Emass(Hb, pp, mu), pp) == [0, 0, 0, 0] for Hb in sb)
    print(pp, "Q=", Q(pp), "kernel dims E, E':", kd0, kd1, disp_ok, sym_ok, cons_ok)
# the extra kernel direction at Q = 4: is it id (the conformal direction) modulo displacements?
pp = (2, 0, 0, 0)
print("E'[id] at Q=4:", flat(Emass(idmat(), pp, mu)) == [0] * 16, " E[id] zero?", flat(einstein(idmat(), pp)) == [0] * 16, " scalar of id:", scalar_curv(idmat(), pp), "3Q=", 3 * Q(pp))
print("trace E'[h] = (3 mu Q - 1) Rs:", all(trace(Emass(Hb, (3, 1, 0, 2), mu)) == (3 * mu * Q((3, 1, 0, 2)) - 1) * scalar_curv(Hb, (3, 1, 0, 2)) for Hb in sym_basis()))
# static interaction with the massive mode: field of static source at spatial momentum
def solve_field(op, Ssrc, p):
    sb = sym_basis()
    rows = [flat(op(Hb, p)) for Hb in sb]
    # solve sum c_i rows_i = -S
    Mx = [[rows[i][r] for i in range(10)] for r in range(16)]
    sol = GA.field_solve(Mx, [-x for x in flat(Ssrc)]) if hasattr(GA, 'field_solve') else None
    return sol
