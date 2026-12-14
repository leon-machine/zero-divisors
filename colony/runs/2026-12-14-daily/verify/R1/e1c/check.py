"""The number-valued bracket on the conformal spinors: exact checks.

Cl(2,4) with e0, nu of square +1 and e1, e2, e3, e_minus of square -1; I6 = e0 e1 e2 e3 nu e_minus; Z = e0 nu.
CS = Cl^+(2,4) P, P = (1 + e0 nu e1 e2)(1 + e0 nu e3 e_minus)/4, an even idempotent fixed by reversion.
reverse(psi) phi = (S(psi, phi) + T(psi, phi) I6) P; A(psi, phi) = S(psi, phi I6) = -T(psi, phi).
The basis F_ = (P, e0 nu P, e0 e1 P, e0 e2 P, e0 e3 P, e0 e_minus P, e1 e3 P, e1 e_minus P) is orthonormal for S with
squares (+, +, -, -, -, -, +, +).

(i)    invariant real bilinear forms under the fifteen bivectors: span{S, A}; commutant: span{1, right I6};
(ii)   anticommutator lift Cl(4,4): the lifted boost has the eigenvalue 2 on an explicit element, the lifted half
       turn of Z has minimal polynomial t(t^2 + 1/4)(t^2 + 1) with ranks 6, 8, 2;
(iii)  commutator lift on polynomials in four variables over span{1, I7}: the energy is a sum of squares over 4c;
(iv)   the sixteen mode polarisations: the form is positive for exactly one, whose energy has the sign of c;
(v)    symmetric and antisymmetric powers of a positive form are positive;
(vi)   the same criterion on the vectors of R^{2,4}: the full algebra leaves no involution, the compact one does.
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from GA import add, gen, mul, reverse, scal, sub
from tp_premise import premise

S6 = GA.sig(2, 4)
S8 = GA.sig(4, 4)
ONE = GA.sc(1)
HALF = F(1, 2)
QUARTER = F(1, 4)
N8 = 8
SD = [1, 1, -1, -1, -1, -1, 1, 1]
BASIS_BLADES = [(), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (2, 4), (2, 5)]
BIV_BLADES = list(combinations(range(6), 2))


def m6(*xs):
    out = ONE
    for x in xs:
        out = mul(out, x, S6)
    return out


def m8(*xs):
    out = ONE
    for x in xs:
        out = mul(out, x, S8)
    return out


E0, NU, E1, E2, E3, EM = [gen(i) for i in range(6)]
I6 = m6(E0, E1, E2, E3, NU, EM)
ZROT = m6(E0, NU)
PA = m6(E0, NU, E1, E2)
PB = m6(E0, NU, E3, EM)
P = scal(QUARTER, m6(add(ONE, PA), add(ONE, PB)))
F_ = [m6({bl: F(1)}, P) for bl in BASIS_BLADES]
BIV = [{bl: F(1)} for bl in BIV_BLADES]


def h_parts(psi, phi):
    """reverse(psi) phi = (s + t I6) P; returns (s, t, whether the product has that form)."""
    z = m6(reverse(psi), phi)
    s = 4 * z.get((), F(0))
    t = -4 * m6(z, I6).get((), F(0))
    return s, t, GA.eq(z, m6(add(GA.sc(s), scal(t, I6)), P))


def coords(x):
    return [SD[i] * h_parts(F_[i], x)[0] for i in range(N8)]


def from_coords(c):
    out = {}
    for ci, f in zip(c, F_):
        out = add(out, scal(ci, f))
    return out


def lmat(X):
    cols = [coords(m6(X, f)) for f in F_]
    return [[cols[j][i] for j in range(N8)] for i in range(N8)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def is_zero_mat(A):
    return all(x == 0 for row in A for x in row)


def ident(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def dim_invariant_forms(gens, n):
    """dimension of {B : X^T B + B X = 0 for all X}."""
    rows = []
    for X in gens:
        for i in range(n):
            for j in range(n):
                row = [F(0)] * (n * n)
                for k in range(n):
                    row[k * n + j] += X[k][i]
                    row[i * n + k] += X[k][j]
                rows.append(row)
    return n * n - GA.rank_of_vectors(rows)


def dim_commutant(gens, n):
    rows = []
    for X in gens:
        for i in range(n):
            for j in range(n):
                row = [F(0)] * (n * n)
                for k in range(n):
                    row[k * n + j] += X[i][k]
                    row[i * n + k] -= X[k][j]
                rows.append(row)
    return n * n - GA.rank_of_vectors(rows)


L_BIV = [lmat(B) for B in BIV]
L_I6 = lmat(I6)
L_Z = lmat(ZROT)
S_GRAM = [[h_parts(x, y)[0] for y in F_] for x in F_]
T_GRAM = [[h_parts(x, y)[1] for y in F_] for x in F_]
A_GRAM = [[h_parts(x, m6(y, I6))[0] for y in F_] for x in F_]


# ---------------------------------------------------------------------------------------------------------
# (i) the module, the two parts of the reversion form, the commutant
# ---------------------------------------------------------------------------------------------------------
def check_reversion_form_parts_span_the_invariant_real_bilinear_forms():
    premise("synthesis.attachment-conformal-energy-is-generated-by-z")
    ok = True
    ok &= GA.eq(m6(I6, I6), GA.sc(-1)) and GA.eq(m6(ZROT, ZROT), GA.sc(-1))
    ok &= GA.eq(m6(PA, PA), ONE) and GA.eq(m6(PB, PB), ONE) and GA.commutes(PA, PB, S6)
    ok &= GA.eq(m6(P, P), P) and GA.eq(reverse(P), P)
    blades = GA.all_blades(6)
    even = [m6({bl: F(1)}, P) for bl in blades if len(bl) % 2 == 0]
    ok &= GA.rank_of_vectors([GA.basis_vector_of(x, blades) for x in even]) == 8
    ok &= GA.rank_of_vectors([GA.basis_vector_of(x, blades) for x in F_]) == 8
    ok &= all(h_parts(x, y)[2] for x in F_ for y in F_)
    ok &= all(GA.eq(m6(P, x, P), m6(add(GA.sc(4 * m6(P, x, P).get((), F(0))),
                                        scal(-4 * m6(P, x, P, I6).get((), F(0)), I6)), P)) for x in even)
    ok &= S_GRAM == [[F(SD[i] * int(i == j)) for j in range(N8)] for i in range(N8)]
    ok &= GA.congruence_signature(S_GRAM) == (4, 4, 0)
    ok &= all(T_GRAM[i][j] == -T_GRAM[j][i] for i in range(N8) for j in range(N8)) and GA.mat_rank(T_GRAM) == 8
    ok &= A_GRAM == [[-x for x in row] for row in T_GRAM]
    ok &= all(GA.eq(m6(f, I6), m6(I6, f)) for f in F_)
    for X in L_BIV + [L_I6]:
        ok &= is_zero_mat(madd(mm(tr(X), S_GRAM), mm(S_GRAM, X)))
        ok &= is_zero_mat(madd(mm(tr(X), A_GRAM), mm(A_GRAM, X)))
    ok &= len(L_BIV) == 15
    ok &= dim_invariant_forms(L_BIV, N8) == 2 and dim_commutant(L_BIV, N8) == 2
    ok &= is_zero_mat(madd(mm(L_I6, L_I6), ident(N8)))
    # the compact subalgebra (bivectors commuting with Z): seven generators, a larger commutant, and an
    # involution theta = -Z I6 in it that makes S definite
    compact = [lmat(B) for B in BIV if GA.commutes(B, ZROT, S6)]
    ok &= len(compact) == 7 and dim_invariant_forms(compact, N8) == 4 and dim_commutant(compact, N8) == 4
    theta = [[-x for x in row] for row in mm(L_Z, L_I6)]
    ok &= mm(theta, theta) == ident(N8) and mm(S_GRAM, theta) == ident(N8)
    ok &= all(mm(theta, X) == mm(X, theta) for X in compact)
    ok &= sum(1 for X in L_BIV if mm(theta, X) != mm(X, theta)) == 8
    # Z = +I6 where S is positive, -I6 where it is negative (the stored form is positive where Z = -I6)
    ok &= all(theta[i][i] == SD[i] for i in range(N8))
    GA.check("(i) CS = Cl+(2,4)P of real dimension 8; reverse(psi)phi = (S + T I6)P; S of signature (4,4), "
             "A = S(., . I6) antisymmetric of rank 8; invariant forms under the 15 bivectors: dimension 2; "
             "commutant: dimension 2; under the 7 compact ones 4 and 4, with the involution -Z I6", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (ii) the anticommutator lift, Cl(4,4)
# ---------------------------------------------------------------------------------------------------------
def clifford_lift(a):
    """generators zhat(f_i) with zhat(f_i)^2 = a SD_i, a = +1 or -1, in Cl(4,4)."""
    plus = [i for i in range(N8) if a * SD[i] > 0]
    minus = [i for i in range(N8) if a * SD[i] < 0]
    zh = [None] * N8
    for pos, fi in enumerate(plus + minus):
        zh[fi] = gen(pos)
    return zh


def zsum(c, zh):
    out = {}
    for ci, z in zip(c, zh):
        if ci != 0:
            out = add(out, scal(ci, z))
    return out


def q_clifford(L, zh, a):
    """Q0(X) = (1/(4a)) sum_i zhat(X f_i) zhat(f^i), f^i = SD_i f_i."""
    out = {}
    for i in range(N8):
        col = [L[k][i] for k in range(N8)]
        out = add(out, scal(F(SD[i], 4 * a), m8(zsum(col, zh), zh[i])))
    return out


def check_anticommutator_lift_has_a_boost_with_real_eigenvalue_and_energy_of_both_signs():
    premise("std-algebra.fock-representation")
    ok = True
    boost = m6(E0, E1)
    ok &= GA.eq(m6(boost, boost), ONE)
    LX = lmat(boost)
    ok &= mm(LX, LX) == ident(N8)
    half_z = [[x * HALF for x in row] for row in L_Z]
    for a in (1, -1):
        zh = clifford_lift(a)
        ok &= all(GA.eq(add(m8(zh[i], zh[j]), m8(zh[j], zh[i])), GA.sc(2 * a * S_GRAM[i][j]))
                  for i in range(N8) for j in range(N8))
        for L in L_BIV + [L_I6]:
            q = q_clifford(L, zh, a)
            ok &= all(GA.eq(sub(m8(q, zh[j]), m8(zh[j], q)), zsum([L[k][j] for k in range(N8)], zh))
                      for j in range(N8))
        # eigenvectors of the boost on CS: w_k with X w_k = w_k, partners v_k with X v_k = -v_k
        wp = [[HALF * (int(i == k) + LX[i][k]) for i in range(N8)] for k in (0, 1, 4, 5)]
        wm = [[HALF * (int(i == k) - LX[i][k]) for i in range(N8)] for k in (0, 1, 4, 5)]
        ok &= GA.rank_of_vectors(wp) == 4 and GA.rank_of_vectors(wm) == 4
        sval = lambda x, y: sum(x[i] * SD[i] * y[i] for i in range(N8))
        ok &= all(sval(x, y) == 0 for x in wp for y in wp) and all(sval(x, y) == 0 for x in wm for y in wm)
        pair = [[sval(x, y) for y in wm] for x in wp]
        ok &= GA.mat_rank(pair) == 4
        qx = q_clifford(LX, zh, a)
        om = m8(*[zsum(w, zh) for w in wp])
        omp = m8(*[zsum(w, zh) for w in wm])
        ok &= om != {} and GA.eq(m8(qx, om), scal(2, om)) and GA.eq(m8(om, qx), scal(-2, om))
        ok &= omp != {} and GA.eq(m8(qx, omp), scal(-2, omp))
        # the two-sided ideal of om is everything: om omp om is a nonzero multiple of om, and the sixteen
        # products of the commuting idempotents n_k, 1 - n_k sum to 1 with n_1 n_2 n_3 n_4 a multiple of om omp
        lam = pair[0][0] * pair[1][1] * pair[2][2] * pair[3][3]
        ok &= all(pair[i][j] == 0 for i in range(4) for j in range(4) if i != j) and lam != 0
        ns = [scal(F(1) / (2 * a * pair[k][k]), m8(zsum(wp[k], zh), zsum(wm[k], zh))) for k in range(4)]
        ok &= all(GA.eq(m8(n, n), n) for n in ns)
        ok &= all(GA.commutes(ns[i], ns[j], S8) for i in range(4) for j in range(4))
        prod_n = m8(*ns)
        ok &= prod_n != {} and GA.eq(m8(prod_n, prod_n), prod_n) and 16 * prod_n.get((), F(0)) == 1
        ok &= GA.eq(scal(16 * lam, prod_n), m8(om, omp)) or GA.eq(scal(-16 * lam, prod_n), m8(om, omp))
        ok &= all(GA.eq(sub(ONE, ns[k]),
                        scal(F(1) / (2 * a * pair[k][k]), m8(zsum(wm[k], zh), ns[k], zsum(wp[k], zh))))
                  for k in range(4))
        # the lifted boost: t (t^2 - 1)(t^2 - 4) = 0
        x2 = m8(qx, qx)
        x3 = m8(x2, qx)
        ok &= GA.is_zero(add(m8(x3, x2), scal(-5, x3), scal(4, qx)))
        # the lifted half turn of Z: t (t^2 + 1/4)(t^2 + 1) = 0, no proper factor vanishes, ranks 6, 8, 2
        t = q_clifford(half_z, zh, a)
        t2 = m8(t, t)
        t3 = m8(t2, t)
        t4 = m8(t2, t2)
        ok &= GA.is_zero(add(m8(t4, t), scal(F(5, 4), t3), scal(QUARTER, t)))
        ok &= add(t3, scal(QUARTER, t)) != {} and add(t3, t) != {}
        p0 = scal(4, add(t4, scal(F(5, 4), t2), GA.sc(QUARTER)))
        p1 = scal(F(4, 3), add(t4, scal(QUARTER, t2)))
        ph = scal(F(-16, 3), add(t4, t2))
        ok &= GA.eq(m8(p0, p0), p0) and GA.eq(m8(p1, p1), p1) and GA.eq(m8(ph, ph), ph)
        ok &= [16 * p.get((), F(0)) for p in (p0, ph, p1)] == [6, 8, 2]
        ok &= GA.eq(add(p0, p1, ph), ONE)
        ok &= t.get((), F(0)) == 0 and qx.get((), F(0)) == 0
    # the square of a generator has both signs
    ok &= S_GRAM[0][0] == 1 and S_GRAM[2][2] == -1
    GA.check("(ii) Cl(4,4) lift for a = 1 and -1: the quadratic Q0(X) implements the 16 generators; the lifted "
             "boost e0 e1 has Q0 om = 2 om, om Q0 = -2 om on the product om of a null eigenbasis, whose ideal "
             "holds 1; minimal polynomials t(t^2-1)(t^2-4) and, for Z/2, t(t^2+1/4)(t^2+1) with ranks 6, 8, 2 "
             "of 16", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (iii), (iv) the commutator lift on polynomials in four variables, numbers in span{1, I7}
# ---------------------------------------------------------------------------------------------------------
J = GA.qi(0, -1)
QZERO = GA.qi(0, 0)
# mode k: (index of q, index of p) among f_0..f_7; modes 0, 1 in the half where S > 0, modes 2, 3 where S < 0
MODES = [(1, 0), (7, 6), (2, 3), (4, 5)]
NMODE = 4


def st_add(x, y, cy=1):
    out = dict(x)
    for k, v in y.items():
        w = out.get(k, QZERO) + v * cy
        if w == QZERO:
            out.pop(k, None)
        else:
            out[k] = w
    return out


def st_scal(c, x):
    return {k: v * c for k, v in x.items() if not (v * c == QZERO)}


def op_z(k, x):
    out = {}
    for n, v in x.items():
        nn = list(n)
        nn[k] += 1
        out[tuple(nn)] = v
    return out


def op_d(k, x):
    out = {}
    for n, v in x.items():
        if n[k] > 0:
            nn = list(n)
            nn[k] -= 1
            out[tuple(nn)] = v * n[k]
    return out


class Weyl(object):
    """zhat(f_i) on polynomials. For mode k: alpha_k = q + I7 p, [alpha_k, alpha_k^*] = 2c.
    pol_k = +1: alpha^* multiplies by z_k and alpha = 2c d/dz_k; pol_k = -1: alpha multiplies and
    alpha^* = -2c d/dz_k."""

    def __init__(self, c, pol):
        self.c = F(c)
        self.pol = pol

    def alpha(self, k, x):
        return st_scal(2 * self.c, op_d(k, x)) if self.pol[k] > 0 else op_z(k, x)

    def alpha_star(self, k, x):
        return op_z(k, x) if self.pol[k] > 0 else st_scal(-2 * self.c, op_d(k, x))

    def zf(self, i, x):
        for k, (iq, ip) in enumerate(MODES):
            if i == iq:
                return st_scal(HALF, st_add(self.alpha(k, x), self.alpha_star(k, x)))
            if i == ip:
                return st_scal(J * (-HALF), st_add(self.alpha(k, x), self.alpha_star(k, x), -1))
        raise ValueError(i)

    def z(self, coeffs, x):
        out = {}
        for i, ci in enumerate(coeffs):
            if ci != 0:
                out = st_add(out, self.zf(i, x), ci)
        return out

    def q_weyl(self, L, x):
        """Q(X) = -(I7/(2c)) sum_i zhat(X f_i) zhat(f^i), A(f^i, f_j) = delta_ij."""
        out = {}
        for i in range(N8):
            col = [L[k][i] for k in range(N8)]
            out = st_add(out, self.z(col, self.z(A_DUAL[i], x)))
        return st_scal(J * (F(-1) / (2 * self.c)), out)

    def weight(self, n):
        w = F(1)
        for k in range(NMODE):
            for r in range(1, n[k] + 1):
                w *= self.pol[k] * 2 * self.c * r
        return w

    def form(self, x, y):
        out = QZERO
        for n, v in x.items():
            if n in y:
                out = out + v.conj() * y[n] * self.weight(n)
        return out


def a_dual():
    """rows: coordinates of f^i with A(f^i, f_j) = delta_ij, by exact inversion of A."""
    aug = [[A_GRAM[j][i] for j in range(N8)] + [F(int(i == j)) for j in range(N8)] for i in range(N8)]
    for col in range(N8):
        piv = next(r for r in range(col, N8) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [v / pv for v in aug[col]]
        for r in range(N8):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [u - f * v for u, v in zip(aug[r], aug[col])]
    inv_t = [row[N8:] for row in aug]          # inverse of A^T
    return [[inv_t[k][i] for k in range(N8)] for i in range(N8)]


A_DUAL = a_dual()
MONO2 = [n for n in product(range(3), repeat=NMODE) if sum(n) <= 1] + [(1, 1, 0, 0), (0, 0, 2, 0), (1, 0, 0, 1)]
TEST_STATES = [{n: GA.qi(1, 0)} for n in MONO2] + [
    {(1, 0, 2, 0): GA.qi(2, -1), (0, 1, 0, 1): GA.qi(F(1, 3), 5), (0, 0, 0, 0): GA.qi(-1, 1)},
    {(2, 1, 0, 3): GA.qi(1, 1), (1, 1, 1, 1): GA.qi(0, -2)}]
ALL_PLUS = (1, 1, 1, 1)
ALL_MINUS = (-1, -1, -1, -1)


def check_commutator_lift_energy_is_a_sum_of_squares_over_four_times_the_constant():
    premise("synthesis.attachment-conformal-energy-is-generated-by-z")
    premise("field-theory.twistor-attachment")
    ok = True
    ok &= all(sum(A_DUAL[i][k] * A_GRAM[k][j] for k in range(N8)) == int(i == j)
              for i in range(N8) for j in range(N8))
    half_z = [[x * HALF for x in row] for row in L_Z]
    half_i = [[x * HALF for x in row] for row in L_I6]
    for c, pol in ((1, ALL_PLUS), (F(-3, 2), ALL_PLUS), (-1, ALL_MINUS), (1, (1, -1, 1, -1))):
        w = Weyl(c, pol)
        cc = F(c)
        for x in TEST_STATES:
            # the bracket: [zhat(f_i), zhat(f_j)] = I7 c A(f_i, f_j)
            for i in range(N8):
                for j in range(i + 1, N8):
                    lhs = st_add(w.zf(i, w.zf(j, x)), w.zf(j, w.zf(i, x)), -1)
                    ok &= lhs == st_scal(J * (cc * A_GRAM[i][j]), x)
            # the energy: I7 Q(Z/2) = (1/(4c)) sum_i zhat(f_i)^2 = sum_k pol_k (N_k + 1/2)/2
            en = st_scal(J, w.q_weyl(half_z, x))
            hz = {}
            for i in range(N8):
                hz = st_add(hz, w.zf(i, w.zf(i, x)))
            ok &= en == st_scal(F(1) / (4 * cc), hz)
            expect = {}
            for n, v in x.items():
                e = sum(F(pol[k] * (2 * n[k] + 1), 4) for k in range(NMODE))
                if e != 0:
                    expect[n] = v * e
            ok &= en == expect
            # sum of squares: sum_k (alpha_k^* alpha_k + c)
            alt = st_scal(4 * cc, x)
            for k in range(NMODE):
                alt = st_add(alt, w.alpha_star(k, w.alpha(k, x)))
            ok &= alt == hz
            # the central charge: I7 Q(I6/2) = ((N_0 + N_1) - (N_2 + N_3))/2 in the all-plus polarisation
            if pol == ALL_PLUS:
                ch = st_scal(J, w.q_weyl(half_i, x))
                ok &= ch == {n: v * F(n[0] + n[1] - n[2] - n[3], 2) for n, v in x.items()
                             if n[0] + n[1] != n[2] + n[3]}
    # spectrum in the all-plus polarisation: E = |s| + 1 + n with multiplicity (n + 1)(n + 2|s| + 1)
    table = {}
    for n in product(range(7), repeat=NMODE):
        na, nb = n[2] + n[3], n[0] + n[1]
        if na + nb <= 6:
            key = (F(na - nb, 2), F(na + nb, 2) + 1)
            table[key] = table.get(key, 0) + 1
    for (s, e), mult in table.items():
        k = e - abs(s) - 1
        ok &= k >= 0 and k.denominator == 1 and mult == (k + 1) * (k + 2 * abs(s) + 1)
    ok &= table[(F(2), F(3))] == 5 and table[(F(-2), F(4))] == 12 and table[(F(0), F(1))] == 1
    ok &= min(e for (_, e) in table) == 1
    GA.check("(iv), (vi) commutator lift on polynomials for c = 1, -3/2, -1 and three polarisations: the bracket "
             "is I7 c A on 10 states; I7 Q(Z/2) = (1/(4c)) sum zhat(f_i)^2 = (1/(4c)) sum (alpha^* alpha + c) = "
             "sum pol_k (N_k + 1/2)/2; the central charge; energies |s| + 1 + n with multiplicity "
             "(n + 1)(n + 2|s| + 1)", ok)
    return ok


VAC = {(0, 0, 0, 0): GA.qi(1, 0)}
COV_CASES = ((F(1), TEST_STATES[-2]), (F(-1), TEST_STATES[1]))
ZETA_C = F(-3, 2)
ZETA_STATES = (TEST_STATES[-1],)
L_BOOST = lmat(m6(E0, E1))


def check_commutator_lift_is_covariant_and_is_the_palatial_relation_in_real_form():
    ok = True
    for c, x in COV_CASES:
        w = Weyl(c, ALL_PLUS)
        for L in L_BIV + [L_I6]:
            for j in range(N8):
                lhs = st_add(w.q_weyl(L, w.zf(j, x)), w.zf(j, w.q_weyl(L, x)), -1)
                ok &= lhs == w.z([L[k][j] for k in range(N8)], x)
        # the lifted boost e0 e1 on the vacuum: -(I7/(2c)) (x_1 x_3 - x_2 x_4)
        ok &= w.q_weyl(L_BOOST, VAC) == {(1, 0, 1, 0): J * (F(-1, 2) / c), (0, 1, 0, 1): J * (F(1, 2) / c)}
    w = Weyl(ZETA_C, ALL_PLUS)

    def zeta(i, x, star=False):
        col = [L_I6[k][i] for k in range(N8)]
        return st_add(w.z(col, x), w.zf(i, x), -J if star else J)

    for x in ZETA_STATES:
        for i in range(N8):
            for j in range(N8):
                c1 = st_add(zeta(i, zeta(j, x)), zeta(j, zeta(i, x)), -1)
                c2 = st_add(zeta(i, zeta(j, x, True)), zeta(j, zeta(i, x), True), -1)
                ok &= c1 == {}
                ok &= c2 == st_scal((J * A_GRAM[i][j] + S_GRAM[i][j]) * (2 * ZETA_C), x)
    # pinned instances at c = -3/2: [zeta(f_0), zeta(f_0)^*] = 2c = -3, [zeta(f_0), zeta(f_1)^*] = 3 I7,
    # [zeta(f_2), zeta(f_2)^*] = -2c = 3
    c00 = st_add(zeta(0, zeta(0, VAC, True)), zeta(0, zeta(0, VAC), True), -1)
    c01 = st_add(zeta(0, zeta(1, VAC, True)), zeta(1, zeta(0, VAC), True), -1)
    c22 = st_add(zeta(2, zeta(2, VAC, True)), zeta(2, zeta(2, VAC), True), -1)
    ok &= c00 == st_scal(GA.qi(-3, 0), VAC) and c01 == st_scal(GA.qi(0, 3), VAC) and c22 == st_scal(GA.qi(3, 0), VAC)
    GA.check("(ii), (iv) commutator lift on polynomials: [Q(X), zhat(f_j)] = zhat(X f_j) for the 15 bivectors and "
             "I6, for c = 1 and for c = -1, on one state each; Q(e0 e1) on the vacuum; zeta(psi) = zhat(psi I6) "
             "+ I7 zhat(psi) has [zeta, zeta] = 0 and [zeta(f_i), zeta(f_j)^*] = 2c (S + I7 A)(f_i, f_j) for "
             "c = -3/2 on one state, with values -3, 3 I7, 3 pinned on the vacuum", ok)
    return ok


def check_form_is_positive_for_one_polarisation_and_its_energy_has_the_sign_of_the_constant():
    premise("std-algebra.complexification-is-the-odd-extension")
    ok = True
    mono3 = [n for n in product(range(4), repeat=NMODE) if sum(n) <= 3]
    count_positive = 0
    for c in (1, -1):
        for pol in product((1, -1), repeat=NMODE):
            w = Weyl(c, pol)
            # zhat(f_i) is Hermitian for the form
            herm = True
            for x, y in ((TEST_STATES[-1], TEST_STATES[-2]), (TEST_STATES[3], TEST_STATES[-2])):
                for i in range(N8):
                    herm &= w.form(w.zf(i, x), y) == w.form(x, w.zf(i, y))
            ok &= herm
            positive = all(w.weight(n) > 0 for n in mono3)
            ok &= positive == all(pol[k] * c > 0 for k in range(NMODE))
            energies = [sum(F(pol[k] * (2 * n[k] + 1), 4) for k in range(NMODE)) for n in mono3]
            if positive:
                count_positive += 1
                ok &= all(e * c >= 1 for e in energies)
            if pol == ALL_PLUS:
                ok &= min(energies) == 1
            if pol == ALL_PLUS and c < 0:
                ok &= w.weight((1, 0, 0, 0)) == -2 and w.weight((1, 1, 0, 0)) == 4
            if pol == (1, 1, -1, -1):
                ok &= min(energies) == F(-3, 2) and max(energies) == F(3, 2)
    ok &= count_positive == 2
    GA.check("(iv) over the 16 polarisations and c = 1, -1 the generators are Hermitian for the form with "
             "weights prod (pol_k 2c)^n n!; it is positive exactly when every pol_k has the sign of c (2 of 32 "
             "cases); there c E >= |c|; for c < 0 the polarisation with E >= 1 has norms -2, 4, ...", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (v) powers of a form
# ---------------------------------------------------------------------------------------------------------
def gram_power(G, n, sign):
    """Gram matrix of the symmetric (sign = 1) or antisymmetric (sign = -1) n-th power on increasing index
    tuples, from the product form: sum over permutations of sign^perm prod G."""
    from itertools import combinations_with_replacement, permutations
    d = len(G)
    idx = list(combinations_with_replacement(range(d), n)) if sign > 0 else list(combinations(range(d), n))

    def parity(p):
        inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
        return -1 if inv % 2 else 1

    out = []
    for I in idx:
        row = []
        for K in idx:
            tot = F(0)
            for p in permutations(range(n)):
                term = F(parity(p)) if sign < 0 else F(1)
                for r in range(n):
                    term *= G[I[r]][K[p[r]]]
                tot += term
            row.append(tot)
        out.append(row)
    return out


def check_symmetric_and_antisymmetric_powers_of_a_positive_form_are_positive():
    premise("synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature")
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    ok = True
    pos = [[F(2), F(1), F(0)], [F(1), F(2), F(1)], [F(0), F(1), F(2)]]
    ind = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(-1)]]
    ok &= GA.congruence_signature(pos) == (3, 0, 0)
    ok &= GA.congruence_signature(gram_power(pos, 2, 1)) == (6, 0, 0)
    ok &= GA.congruence_signature(gram_power(pos, 3, 1)) == (10, 0, 0)
    ok &= GA.congruence_signature(gram_power(pos, 2, -1)) == (3, 0, 0)
    ok &= GA.congruence_signature(gram_power(pos, 3, -1)) == (1, 0, 0)
    ok &= GA.congruence_signature(gram_power(ind, 2, 1)) == (4, 2, 0)
    ok &= GA.congruence_signature(gram_power(ind, 2, -1)) == (1, 2, 0)
    ok &= gram_power(pos, 3, -1) == [[F(4)]]
    GA.check("(v) for a positive Gram matrix of size 3 the symmetric powers of degree 2, 3 have signatures "
             "(6,0), (10,0) and the antisymmetric ones (3,0), (1,0); for the form (2,1) they are (4,2) and "
             "(1,2)", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (vi) the same criterion on the vectors of the completion
# ---------------------------------------------------------------------------------------------------------
def check_criterion_on_the_vectors_of_the_completion_excludes_no_stored_form():
    premise("one-relation.two-presentations")
    ok = True
    sq = list(S6)

    def vmat(B):
        cols = []
        for j in range(6):
            x = sub(m6(B, gen(j)), m6(gen(j), B))
            cols.append([x.get((i,), F(0)) for i in range(6)])
        return [[cols[j][i] for j in range(6)] for i in range(6)]

    full = [vmat(B) for B in BIV]
    compact = [vmat(B) for B in BIV if GA.commutes(B, ZROT, S6)]
    ok &= dim_commutant(full, 6) == 1 and dim_invariant_forms(full, 6) == 1
    theta = [[F(sq[i] * int(i == j)) for j in range(6)] for i in range(6)]
    ok &= all(mm(theta, X) == mm(X, theta) for X in compact) and len(compact) == 7
    ok &= sum(1 for X in full if mm(theta, X) != mm(X, theta)) == 8
    ok &= dim_commutant(compact, 6) == 3
    ok &= sq == [1, 1, -1, -1, -1, -1]
    GA.check("(vi) on the six vectors of Cl(2,4): commutant of the 15 bivectors of dimension 1, so no "
             "involution makes Q definite; the reflection of the four directions of square -1 commutes with "
             "the 7 compact bivectors and with none of the other 8", ok)
    return ok


if __name__ == "__main__":
    fns = [check_reversion_form_parts_span_the_invariant_real_bilinear_forms,
           check_anticommutator_lift_has_a_boost_with_real_eigenvalue_and_energy_of_both_signs,
           check_commutator_lift_energy_is_a_sum_of_squares_over_four_times_the_constant,
           check_commutator_lift_is_covariant_and_is_the_palatial_relation_in_real_form,
           check_form_is_positive_for_one_polarisation_and_its_energy_has_the_sign_of_the_constant,
           check_symmetric_and_antisymmetric_powers_of_a_positive_form_are_positive,
           check_criterion_on_the_vectors_of_the_completion_excludes_no_stored_form]
    res = [f() for f in fns]
    print("ALL PASS" if all(res) and not GA.FAILURES else "FAILURES: %s" % GA.FAILURES)
