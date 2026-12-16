"""R1, E2: independent exact recomputations (Fractions, GA.py). Run: nice -n 10 python3 e2_recompute.py

A. sum_c e^c X e_c by grade in Cl(1,3) and Cl(4,0) on every basis blade.
B. Colour by my own representations: su(2) doublet (left multiplication by X_a = e_j e_k / 2 on the even
   subalgebra of Cl(3,0)) and su(2) adjoint (ad on span{X_a}); sum X_b X_b = -C_F, sum X_b X_a X_b and
   sum f_abc X_c X_b against -(C_F - C/2) X_a and -(C/2) X_a.
C. Averages on a different 5-design (the 24-cell in the orientation {+-e_i} u {(+-1/2)^4}), with my own
   integrands; first-order coefficient of sigma from the polynomial numerator and denominator in eps.
   Then F_2, F_m, FV, FV - F_2 and b with the stored G_2.
D. The contracted-vertex identity for both diagrams at my own rational point with a mass (Cl(1,3)), and the
   vanishing of the last term between on-shell projectors at my own on-shell pair.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "lib"))
import GA  # noqa: E402

res = []


def report(label, ok):
    res.append(ok)
    print(("OK   " if ok else "FAIL ") + label)


def mulall(sq, *xs):
    o = xs[0]
    for x in xs[1:]:
        o = GA.mul(o, x, sq)
    return o


# ---------------------------------------------------------------- A
for name, sq in (("Cl(1,3)", GA.sig(1, 3)), ("Cl(4,0)", GA.sig(4, 0))):
    e = [GA.gen(i) for i in range(4)]
    r = [GA.scal(sq[i], e[i]) for i in range(4)]   # reciprocal frame e^i = e_i / Q(e_i)
    ok = True
    for blade in GA.all_blades(4):
        X = {tuple(blade): F(1)}
        s = GA.add(*[mulall(sq, r[c], X, e[c]) for c in range(4)])
        want = {0: 4, 1: -2, 2: 0, 3: 2, 4: -4}[len(blade)]
        ok = ok and GA.eq(s, GA.scal(want, X))
    report("A  %s: sum e^c X e_c = 4, -2, 0, 2, -4 times X on grades 0..4" % name, ok)

# ---------------------------------------------------------------- B
E3 = GA.sig(3, 0)
g = [GA.gen(i) for i in range(3)]
Xs = [GA.scal(F(1, 2), GA.mul(g[1], g[2], E3)), GA.scal(F(1, 2), GA.mul(g[2], g[0], E3)),
      GA.scal(F(1, 2), GA.mul(g[0], g[1], E3))]


def comm(a, b):
    return GA.sub(GA.mul(a, b, E3), GA.mul(b, a, E3))


def coeffs(x):
    return [GA.mul(GA.reverse(X), x, E3).get((), F(0)) / GA.mul(GA.reverse(X), X, E3).get((), F(0)) for X in Xs]


f = [[coeffs(comm(Xs[a], Xs[b])) for b in range(3)] for a in range(3)]
C = sum(f[0][c][d] ** 2 for c in range(3) for d in range(3))
anti = all(f[a][b][c] == -f[b][a][c] == f[b][c][a] for a in range(3) for b in range(3) for c in range(3))
report("B0 su(2) structure: f totally antisymmetric %s, sum f_acd f_acd = C = %s" % (anti, C), anti and C == 2)
even = [GA.sc(1), GA.mul(g[1], g[2], E3), GA.mul(g[2], g[0], E3), GA.mul(g[0], g[1], E3)]


def mat_of(op, basis, coord):
    return [[coord(op(basis[j]))[i] for j in range(len(basis))] for i in range(len(basis))]


def ev_coord(x):
    return [GA.mul(GA.reverse(b), x, E3).get((), F(0)) for b in even]


rep_d = [mat_of(lambda x, X=X: GA.mul(X, x, E3), even, ev_coord) for X in Xs]
rep_a = [mat_of(lambda x, X=X: comm(X, x), Xs, coeffs) for X in Xs]


def mm(*Ms):
    return GA.mat_mul(Ms[0], Ms[1]) if len(Ms) == 2 else GA.mat_mul(Ms[0], mm(*Ms[1:]))


def lin(terms, n):
    return [[sum((c * M[i][j] for c, M in terms), F(0)) for j in range(n)] for i in range(n)]


for nm, rep in (("doublet", rep_d), ("adjoint", rep_a)):
    n = len(rep[0])
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    cas = lin([(F(1), mm(rep[b], rep[b])) for b in range(3)], n)
    CF = -cas[0][0]
    ok = cas == lin([(-CF, I)], n)
    # check the representation property
    ok = ok and all(lin([(F(1), mm(rep[a], rep[b])), (F(-1), mm(rep[b], rep[a]))], n)
                    == lin([(f[a][b][c], rep[c]) for c in range(3)], n) for a in range(3) for b in range(3))
    for a in range(3):
        xxx = lin([(F(1), mm(rep[b], rep[a], rep[b])) for b in range(3)], n)
        fxx = lin([(f[a][b][c], mm(rep[c], rep[b])) for b in range(3) for c in range(3)], n)
        ok = ok and xxx == lin([(-(CF - C / 2), rep[a])], n) and fxx == lin([(-C / 2, rep[a])], n)
    report("B  %s: C_F = %s; sum XbXaXb = -(C_F - C/2) X_a, sum f_abc X_c X_b = -(C/2) X_a" % (nm, CF),
           ok and CF == {"doublet": F(3, 4), "adjoint": F(2)}[nm])

# ---------------------------------------------------------------- C: averages on the other 24-cell
E4 = GA.sig(4, 0)
e4 = [GA.gen(i) for i in range(4)]


def vec(c):
    return GA.add(*[GA.scal(F(x), e4[i]) for i, x in enumerate(c) if x != 0] + [{}])


def dot(u, w, sq):
    return sum((c * w.get(b, F(0)) * sq[b[0]] for b, c in u.items() if len(b) == 1), F(0))


pts = [vec([s if i == j else 0 for i in range(4)]) for j in range(4) for s in (1, -1)]
for s0 in (1, -1):
    for s1 in (1, -1):
        for s2 in (1, -1):
            for s3 in (1, -1):
                pts.append(vec([F(s0, 2), F(s1, 2), F(s2, 2), F(s3, 2)]))
m4 = sum(p.get((0,), F(0)) ** 4 for p in pts) / len(pts)
m22 = sum(p.get((0,), F(0)) ** 2 * p.get((1,), F(0)) ** 2 for p in pts) / len(pts)
report("C0 24-cell {+-e_i} u {(+-1/2)^4}: 24 unit points, <x^4> = %s, <x^2 y^2> = %s (sphere: 1/8, 1/24)" % (m4, m22),
       len(pts) == 24 and m4 == F(1, 8) and m22 == F(1, 24) and all(dot(p, p, E4) == 1 for p in pts))


def avg(fn):
    tot = {}
    for l in pts:
        tot = GA.add(tot, GA.scal(dot(l, l, E4) ** 2, fn(l)))
    return GA.scal(F(1, len(pts)), tot)


def sandwich(X, sq):
    r = [GA.scal(sq[i], e4[i]) for i in range(4)]
    return GA.add(*[mulall(sq, r[c], X, e4[c]) for c in range(4)])


p, m, h = vec((2, -1, 3, 1)), F(5, 2), vec((1, 1, -2, 3))


def sigma_eps1(l):
    """eps-coefficient of sigma(eps p; l) with mass eps m: S = N(eps)/D(eps), N = -l + eps (p + m),
    D = Q(l) - 2 eps p.l + eps^2 (Q(p) - m^2)."""
    D0, D1 = dot(l, l, E4), -2 * dot(p, l, E4)
    N0, N1 = GA.scal(-1, l), GA.add(p, GA.sc(m))
    S1 = GA.add(GA.scal(1 / D0, N1), GA.scal(-D1 / D0 ** 2, N0))
    return GA.scal(-1 / dot(l, l, E4), sandwich(S1, E4))


def Sline(q, mass, sq):
    return GA.scal(1 / (dot(q, q, sq) - mass * mass), GA.add(q, GA.sc(mass)) if mass else q)


def V(u1, k1, u2, k2, u3, k3, sq):
    return (dot(u1, u2, sq) * dot(GA.sub(k1, k2), u3, sq) + dot(u2, u3, sq) * dot(GA.sub(k2, k3), u1, sq)
            + dot(u3, u1, sq) * dot(GA.sub(k3, k1), u2, sq))


def lam(hh, p1, pp, l, mass, sq):
    return GA.scal(-1 / dot(l, l, sq), sandwich(mulall(sq, Sline(GA.sub(p1, l), mass, sq), hh,
                                                       Sline(GA.sub(pp, l), mass, sq)), sq))


def nu(hh, pp, k, l, mass, sq):
    r = [GA.scal(sq[i], e4[i]) for i in range(4)]
    S = Sline(GA.sub(pp, l), mass, sq)
    lk = GA.sub(l, k)
    tot = {}
    for c in range(4):
        for d in range(4):
            v = V(hh, k, r[c], GA.neg(l), r[d], lk, sq)
            if v:
                tot = GA.add(tot, GA.scal(v, mulall(sq, e4[d], S, e4[c])))
    return GA.scal(1 / (dot(l, l, sq) * dot(lk, lk, sq)), tot)


def sigma(pp, l, mass, sq):
    return GA.scal(-1 / dot(l, l, sq), sandwich(Sline(GA.sub(pp, l), mass, sq), sq))


Z = {}
A_sig = avg(sigma_eps1)
A_lam = avg(lambda l: lam(h, Z, Z, l, F(0), E4))
A_nu = avg(lambda l: nu(h, Z, Z, l, F(0), E4))
report("C1 A(sigma) = p - 4m: %s" % A_sig, GA.eq(A_sig, GA.sub(p, GA.sc(4 * m))))
report("C2 A(lambda) = -h, A(nu) = -3h", GA.eq(A_lam, GA.neg(h)) and GA.eq(A_nu, GA.scal(-3, h)))
# routing / external momenta: the eps^0 term of lambda with external momenta eps p, eps k and mass eps m is the
# homogeneous part; check by evaluating at two different external data the limit of (ratio) is the same:
# lambda(h; eps(p - k), eps p; l) - lambda(h; 0, 0; l) = O(eps): compare at eps = 1/1000 and 1/2000, scaled
k0 = vec((0, 1, 1, -1))
ok = True
for l in pts[:6]:
    d1 = GA.sub(lam(h, GA.scal(F(1, 1000), GA.sub(p, k0)), GA.scal(F(1, 1000), p), l, F(5, 2000), E4), lam(h, Z, Z, l, F(0), E4))
    d2 = GA.sub(lam(h, GA.scal(F(1, 2000), GA.sub(p, k0)), GA.scal(F(1, 2000), p), l, F(5, 4000), E4), lam(h, Z, Z, l, F(0), E4))
    # O(eps): the ratio of the norms-squared is about 4
    n1 = sum(c * c for c in d1.values()); n2 = sum(c * c for c in d2.values())
    ok = ok and n2 != 0 and F(39, 10) < n1 / n2 < F(41, 10)
report("C3 external momenta and mass enter lambda at first order in eps only (degree -5 after scaling)", ok)
# logarithms, sign as in (RD): two-point -sum X_b X_b sigma = C_F sigma; vertex terms with the colour factors
for (Cc, CF, T) in ((F(2), F(3, 4), F(1, 2)), (F(2), F(2), F(1, 2)), (F(3), F(4, 3), F(1, 2)), (F(0), F(1), F(1))):
    two = GA.scal(CF, A_sig)                       # C_F (p - 4m)
    F2 = two.get((0,), F(0)) / p.get((0,), F(0))
    Fm = -two.get((), F(0)) / m                    # relative to the tree term -m
    vert = GA.add(GA.scal(-(CF - Cc / 2), A_lam), GA.scal(-Cc / 2, A_nu))
    FV = vert.get((0,), F(0)) / h.get((0,), F(0))
    G2 = F(-5, 3) * Cc + F(4, 3) * T
    b = -2 * (FV - F2 - G2 / 2)
    okk = F2 == CF and Fm == 4 * CF and FV == CF + Cc and FV - F2 == Cc and b == F(-11, 3) * Cc + F(4, 3) * T
    okk = okk and FV - F2 == (F(1, 2) * Cc - F(-1, 2) * Cc) == (F(-2, 3) * Cc + F(4, 3) * T) - G2
    report("C4 (C, C_F, T) = (%s, %s, %s): F_2 = %s, F_m = %s, FV = %s, FV - F_2 = %s = GhV - Gh_2 = V_3 - G_2, b = %s"
           % (Cc, CF, T, F2, Fm, FV, FV - F2, b), okk)

# ---------------------------------------------------------------- D: the contracted vertex identity
M4 = GA.sig(1, 3)


def vecM(c):
    return vec(c)


def check_identity(pc, kc, lc, mass):
    pp, k, l = vecM(pc), vecM(kc), vecM(lc)
    p1, lk = GA.sub(pp, k), GA.sub(l, k)
    lhs_l = lam(k, p1, pp, l, mass, M4)
    rhs_l = GA.sub(sigma(p1, l, mass, M4), sigma(pp, l, mass, M4))
    S = Sline(GA.sub(pp, l), mass, M4)
    ip, ip1 = GA.sub(pp, GA.sc(mass)), GA.sub(p1, GA.sc(mass))
    extra = GA.sub(GA.sub(mulall(M4, ip, S, ip), mulall(M4, ip1, S, ip1)), GA.scal(2, k))
    rhs_n = GA.add(GA.sub(sigma(p1, lk, mass, M4), sigma(pp, l, mass, M4)),
                   GA.scal(1 / (dot(l, l, M4) * dot(lk, lk, M4)), extra))
    lhs_n = nu(k, pp, k, l, mass, M4)
    return GA.eq(lhs_l, rhs_l), GA.eq(lhs_n, rhs_n), lhs_n


for (pc, kc, lc, mass) in (((3, 1, 0, 2), (1, 2, -1, 0), (2, -1, 3, 1), F(5, 2)),
                           ((F(1, 3), 4, -2, 1), (-3, F(1, 2), 2, 2), (5, 0, -1, F(7, 4)), F(2, 3))):
    a, b_, val = check_identity(pc, kc, lc, mass)
    report("D1 point p=%s k=%s l=%s m=%s: two-Dirac-line identity %s, cubic-vertex identity %s (scalar part of nu %s)"
           % (pc, kc, lc, mass, a, b_, val.get((), F(0))), a and b_)
# on-shell: m = 3, p = (5,4,0,0), p' = (5,0,4,0), k = p - p'
mass = F(3)
pp, p1 = vecM((5, 4, 0, 0)), vecM((5, 0, 4, 0))
k = GA.sub(pp, p1)
l = vecM((2, 1, -3, 1))
S = Sline(GA.sub(pp, l), mass, M4)
ip, ip1 = GA.sub(pp, GA.sc(mass)), GA.sub(p1, GA.sc(mass))
Lp, Rp = GA.add(p1, GA.sc(mass)), GA.add(pp, GA.sc(mass))
last = GA.sub(mulall(M4, ip, S, ip), mulall(M4, ip1, S, ip1))
sh = dot(pp, pp, M4) == 9 and dot(p1, p1, M4) == 9
report("D2 on-shell pair (m = 3): (p'+m)[last term](p+m) = 0 exactly; the term itself is not zero: %s"
       % (not GA.is_zero(last)), sh and GA.is_zero(mulall(M4, Lp, last, Rp)) and not GA.is_zero(last))
# the tree vertex k between the projectors also vanishes (so the third term too vanishes on shell)
report("D3 (p'+m) k (p+m) = 0 on shell", GA.is_zero(mulall(M4, Lp, k, Rp)))
print("ALL OK" if all(res) else "SOME FAILED")
