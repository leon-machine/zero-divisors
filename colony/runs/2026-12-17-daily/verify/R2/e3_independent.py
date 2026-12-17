"""Referee R2, E3: independent exact recomputation at helicity two (weight 3).

Own representation: a field with values in the free curvatures is a symmetric trace-free 3x3 matrix M(x) of
numbers of span{1, I4} (held as Gaussian rationals QI, QI_I standing for the number I4 acting on values), with
W(x)(sigma_j) = sum_i M_ij(x) sigma_i, sigma_j = e_j e_0.  The kernel x W(xCx) x is computed with GA.py on basis
vectors and read back into this matrix form; T_c is substitution x0 -> x0 - c in the coefficient polynomials.
Checks:
  (a) one line of the conjugation table: Pi K_a = K_abar Pi on a generic degree-one field (not a solution);
  (b) Theta C_t p = (-1)^n C_{-t} p for a level-one solution p = K_a W0, t = +I4 (and the wrong sign fails);
  (c) Pi C_t p = C_{-t} Pi p on the same p;
  (d) K_2 C_t p = -C_t Pi p on a constant and on the level-one p.
"""
import sys
from fractions import Fraction as F
from itertools import product
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
from GA import QI, mul, add, scal

S = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
ETA = (1, -1, -1, -1)
I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
SIG = [mul(E[j], E[0], S) for j in (1, 2, 3)]
Z, ONE, J = QI(0), QI(1), QI(0, 1)


def blade(x, b):
    return x.get(b, F(0))


# ---------- polynomials in x0..x3 with QI coefficients ----------
def pclean(p):
    return {m: c for m, c in p.items() if not (c.re == 0 and c.im == 0)}


def padd(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, Z) + c
    return pclean(out)


def pscal(z, p):
    return pclean({m: z * c for m, c in p.items()})


def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            out[m] = out.get(m, Z) + c1 * c2
    return pclean(out)


def var(mu):
    return {tuple(1 if i == mu else 0 for i in range(4)): ONE}


def const(z):
    return pclean({(0, 0, 0, 0): z})


def pconj(p):
    return {m: c.conj() for m, c in p.items()}


def pder(p, mu):
    out = {}
    for m, c in p.items():
        if m[mu]:
            mm = list(m); mm[mu] -= 1
            out[tuple(mm)] = out.get(tuple(mm), Z) + QI(m[mu]) * c
    return pclean(out)


def psubst(p, images):
    """substitute x_mu -> images[mu] (polynomials); monomial images only need sign flips when images are +-x."""
    simple = all(len(im) == 1 and list(im.keys())[0] == tuple(1 if i == mu else 0 for i in range(4))
                 for mu, im in enumerate(images))
    if simple:
        sg = [list(im.values())[0] for im in images]
        out = {}
        for m, c in p.items():
            z = c
            for mu, e in enumerate(m):
                for _ in range(e):
                    z = z * sg[mu]
            out[m] = z
        return pclean(out)
    pw = [[const(ONE)] for _ in range(4)]
    acc = {}
    for m, c in p.items():
        term = {(0, 0, 0, 0): c}
        for mu, e in enumerate(m):
            while len(pw[mu]) <= e:
                pw[mu].append(pmul(pw[mu][-1], images[mu]))
            if e:
                term = pmul(term, pw[mu][e])
        for mm, cc in term.items():
            acc[mm] = acc.get(mm, Z) + cc
    return pclean(acc)


def ppow(p, n):
    out = const(ONE)
    for _ in range(n):
        out = pmul(out, p)
    return out


Qx = padd(*[pscal(QI(ETA[m]), pmul(var(m), var(m))) for m in range(4)])


def deg_part(p, d):
    return {m: c for m, c in p.items() if sum(m) == d}


# ---------- fields: 3x3 matrices of polynomials ----------
def fzero():
    return [[{} for _ in range(3)] for _ in range(3)]


def fadd(*Ws):
    return [[padd(*[W[i][j] for W in Ws]) for j in range(3)] for i in range(3)]


def fmap(f, W):
    return [[f(W[i][j]) for j in range(3)] for i in range(3)]


def fis0(W):
    return all(not W[i][j] for i in range(3) for j in range(3))


# value of a constant matrix-map on a bivector C, as a GA multivector
def apply_const(Mc, C):
    out = {}
    for j in range(3):
        c = blade(mul(C, SIG[j], S), ())           # sigma part
        d = blade(mul(C, SIG[j], S), (0, 1, 2, 3))  # I4 sigma part coefficient
        z = QI(c, d)
        for i in range(3):
            w = z * Mc[i][j]
            out = add(out, scal(w.re, SIG[i]), scal(w.im, mul(I4, SIG[i], S)))
    return out


def read_matrix(fn):
    """matrix of a map of bivectors given on sigma_j: M_ij = <sigma_i Y>_0 + I4 <sigma_i Y>_4."""
    M = [[None] * 3 for _ in range(3)]
    for j in range(3):
        Y = fn(SIG[j])
        for i in range(3):
            pr = mul(SIG[i], Y, S)
            M[i][j] = QI(blade(pr, ()), -blade(pr, (0, 1, 2, 3)) * 0 + blade(pr, (0, 1, 2, 3)))
    return M


# check the reading on sigma: sigma_i (I4 sigma_i) = I4, so <.>_4 coefficient is the I4 part: consistent.

def unit_mat(i, j):
    return [[ONE if (r, c) in ((i, j), (j, i)) else Z for c in range(3)] for r in range(3)]


BASIS = [[[ONE if (r == c == 0) else (QI(-1) if r == c == 2 else Z) for c in range(3)] for r in range(3)],
         [[ONE if (r == c == 1) else (QI(-1) if r == c == 2 else Z) for c in range(3)] for r in range(3)],
         unit_mat(0, 1), unit_mat(0, 2), unit_mat(1, 2)]


# rho(B) on a constant matrix: (rho(B)W)(C) = B x W(C) - W(B x C)
def comm(A, B):
    return scal(F(1, 2), add(mul(A, B, S), scal(-1, mul(B, A, S))))


def rho_const(B, Mc):
    return read_matrix(lambda C: add(comm(B, apply_const(Mc, C)), scal(-1, apply_const(Mc, comm(B, C)))))


def rho_field(B, W):
    """rho(B) is complex-linear: act on the coefficient of each basis-free entry via linearity in Mc."""
    out = fzero()
    for i in range(3):
        for j in range(3):
            if not W[i][j]:
                continue
            Mc = [[ONE if (r, c) == (i, j) else Z for c in range(3)] for r in range(3)]
            R = rho_const(B, Mc)
            for r in range(3):
                for c in range(3):
                    if R[r][c].re or R[r][c].im:
                        out[r][c] = padd(out[r][c], pscal(R[r][c], W[i][j]))
    return out


def vecv(a):
    return add(*[scal(F(a[m]), E[m]) for m in range(4)])


def dotv(a, b):
    return sum(ETA[m] * a[m] * b[m] for m in range(4))


def adot_grad(a, W):  # a . nabla  = sum a^mu d_mu  with a^mu = a components (frame e_mu, derivative wrt x^mu)
    return fmap(lambda p: padd(*[pscal(QI(a[m]), pder(p, m)) for m in range(4) if a[m]]), W)


def xdot_grad(W):
    return fmap(lambda p: padd(*[pmul(var(m), pder(p, m)) for m in range(4)]), W)


def adot_x(a):
    return padd(*[pscal(QI(ETA[m] * a[m]), var(m)) for m in range(4) if a[m]])


def Kop(a, W):
    t1 = fmap(lambda p: pscal(QI(-1), pmul(Qx, p)), adot_grad(a, W))
    t2 = fmap(lambda p: pscal(QI(2), pmul(adot_x(a), p)), fadd(xdot_grad(W), fmap(lambda p: pscal(QI(3), p), W)))
    # -2 rho(x ^ a) = -2 sum_mu x^mu rho(e_mu ^ a)
    t3 = fzero()
    for m in range(4):
        B = scal(F(1, 2), add(mul(E[m], vecv(a), S), scal(-1, mul(vecv(a), E[m], S))))
        if not B:
            continue
        t3 = fadd(t3, fmap(lambda p: pscal(QI(-2), pmul(var(m), p)), rho_field(B, W)))
    return fadd(t1, t2, t3)


def bar(a):
    return (a[0], -a[1], -a[2], -a[3])


XBAR = [var(0), pscal(QI(-1), var(1)), pscal(QI(-1), var(2)), pscal(QI(-1), var(3))]
XNEG = [pscal(QI(-1), var(m)) for m in range(4)]


def Pi(W):
    return fmap(lambda p: pconj(psubst(p, XBAR)), W)


def Theta(W):
    return fmap(lambda p: psubst(p, XNEG), W)


# ---------- the kernel N(W)(x)(C) = x W(xCx) x as matrix polynomials of degree 4 ----------
def N_const(Mc):
    out = fzero()
    for mu, nu, r, s in product(range(4), repeat=4):
        Mm = read_matrix(lambda C: mul(mul(E[mu], apply_const(Mc, mul(mul(E[nu], C, S), E[r], S)), S), E[s], S))
        mono = [0] * 4
        for k in (mu, nu, r, s):
            mono[k] += 1
        for i in range(3):
            for j in range(3):
                if Mm[i][j].re or Mm[i][j].im:
                    out[i][j] = padd(out[i][j], {tuple(mono): Mm[i][j]})
    return out


_NCACHE = {}


def N_entry(i, j):
    if (i, j) not in _NCACHE:
        _NCACHE[(i, j)] = N_const([[ONE if (r, c) == (i, j) else Z for c in range(3)] for r in range(3)])
    return _NCACHE[(i, j)]


def N_field_coeffs(W):
    """x W(xCx) x for W = sum f_ij E_ij (f numbers at the point): N is antilinear in the numbers."""
    out = fzero()
    for i in range(3):
        for j in range(3):
            if not W[i][j]:
                continue
            Nij = N_entry(i, j)
            for r in range(3):
                for c in range(3):
                    if Nij[r][c]:
                        out[r][c] = padd(out[r][c], pmul(pconj(W[i][j]), Nij[r][c]))
    return out


def shift(p, c):
    return psubst(p, [padd(var(0), const(QI(-1) * c)), var(1), var(2), var(3)])


def cayley(W, n, t):
    """C_t W = T_t K_2 T_{-t/2} W for W homogeneous of degree n: returns (numerator, q, exponent)."""
    Wp = fmap(lambda p: shift(p, QI(F(-1, 2)) * t), W)
    # Q^n W'(x/Q): sum_d Q^{n-d} W'_d(x)
    Wq = fzero()
    for d in range(n + 1):
        Wq = fadd(Wq, fmap(lambda p: pmul(ppow(Qx, n - d), deg_part(p, d)), Wp))
    num = N_field_coeffs(Wq)       # over Q^{5+n}
    num = fmap(lambda p: shift(p, t), num)
    return num, shift(Qx, t), 5 + n


def solves_F(W):
    """nabla W(C) = 0 for C = sigma_j and I4 sigma_j on a polynomial field (exact, symbolic in x)."""
    ok = True
    for j in range(3):
        for z in (ONE, J):
            # value at C = z sigma_j: column j times z; nabla = sum_mu e^mu d_mu, e^mu = eta_mu e_mu
            terms = {}
            for mu in range(4):
                for i in range(3):
                    dp = pder(W[i][j], mu)
                    for m, c in dp.items():
                        w = c * z
                        mv = add(scal(w.re, SIG[i]), scal(w.im, mul(I4, SIG[i], S)))
                        mv = mul(scal(F(ETA[mu]), E[mu]), mv, S)
                        terms[m] = add(terms.get(m, {}), mv)
            ok = ok and all(GA.is_zero(v) for v in terms.values())
    return ok


def feq(A, B):
    return fis0(fadd(A, fmap(lambda p: pscal(QI(-1), p), B)))


def main():
    import time; T0 = time.time()
    ok_all = True
    # sanity: read_matrix inverts apply_const
    for Bm in BASIS:
        assert read_matrix(lambda C: apply_const(Bm, C)) == Bm
    # (a) Pi K_a = K_abar Pi on a generic degree-one field (not a solution)
    W = fzero()
    coeffs = [QI(1, 2), QI(-3, 1), QI(2, -5), QI(0, 1), QI(7, 3)]
    for k, Bm in enumerate(BASIS):
        poly = padd(const(coeffs[k]), pscal(QI(k + 1, -k), var(k % 4)), pscal(QI(2, 1), var((k + 2) % 4)))
        W = fadd(W, [[pscal(Bm[i][j], poly) if (Bm[i][j].re or Bm[i][j].im) else {} for j in range(3)]
                     for i in range(3)])
    a = (2, -1, 3, 1)
    lhs, rhs = Pi(Kop(a, W)), Kop(bar(a), Pi(W))
    ok_a = feq(lhs, rhs) and not feq(lhs, Kop(a, Pi(W)))
    print("t", time.time() - T0)
    print("(a) Pi K_a = K_abar Pi on a generic degree-one field:", ok_a)
    ok_all &= ok_a
    # (b) level-one solution p = K_e1 W0
    W0 = [[BASIS[2][i][j] + BASIS[0][i][j] * QI(0, 1) for j in range(3)] for i in range(3)]   # constant
    W0f = [[const(W0[i][j]) for j in range(3)] for i in range(3)]
    p = Kop((0, 1, 0, 0), W0f)
    print("p solves (F):", solves_F(p), " W0 solves:", solves_F(W0f), " p nonzero:", not fis0(p))
    t = J
    num_t, q_t, k_t = cayley(p, 1, t)
    num_m, q_m, k_m = cayley(p, 1, QI(-1) * t)
    th = fmap(lambda pp: psubst(pp, XNEG), num_t)
    q_th = psubst(q_t, XNEG)
    ok_b = (q_th == q_m and feq(th, fmap(lambda pp: pscal(QI(-1), pp), num_m)) and not feq(th, num_m))
    print("t", time.time() - T0)
    print("(b) Theta C_t p = -C_{-t} p at level one (and +C_{-t} p fails):", ok_b)
    ok_all &= ok_b
    # (c) Pi C_t p = C_{-t} Pi p
    num_pi, q_pi, _ = cayley(Pi(p), 1, QI(-1) * t)
    lhs_c = Pi(num_t)
    ok_c = pconj(psubst(q_t, XBAR)) == q_pi and feq(lhs_c, num_pi)
    print("t", time.time() - T0)
    print("(c) Pi C_t p = C_{-t} Pi p at level one:", ok_c)
    ok_all &= ok_c
    # (d) K_2 C_t p = -C_t Pi p, compared pointwise at exact rational points x (real):
    #     (K_2 G)(x) = x G(x/Q(x))(xCx) x / Q(x)^5, with G = num/q^k evaluated at the real point x/Q(x)
    def peval(pp, pt):
        tot = Z
        for mm, cc in pp.items():
            z = cc
            for mu, e in enumerate(mm):
                z = z * (pt[mu] ** e)
            tot = tot + z
        return tot

    def Nat(Mc, pt):
        """x M(xCx) x at the point, as a matrix of numbers (antilinear in M)."""
        out = [[Z] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                Nij = N_entry(i, j)
                for r in range(3):
                    for c in range(3):
                        out[r][c] = out[r][c] + Mc[i][j].conj() * peval(Nij[r][c], pt)
        return out

    def qpow(z, k):
        out = ONE
        for _ in range(k):
            out = out * z
        return out

    POINTS = [(F(1), F(2), F(-1), F(3)), (F(2, 3), F(0), F(1), F(-1, 2)), (F(5), F(1), F(1), F(1))]
    for (fld, n) in ((W0f, 0), (p, 1)):
        num, q, k = cayley(fld, n, t)
        num_r, q_r, k_r = cayley(Pi(fld), n, t)
        ok_d = True
        for pt in POINTS:
            Qv = sum(ETA[m] * pt[m] * pt[m] for m in range(4))
            y = tuple(c / Qv for c in pt)
            qy = peval(q, y)
            G = [[peval(num[i][j], y) / qpow(qy, k) for j in range(3)] for i in range(3)]
            L = Nat(G, pt)
            L = [[L[i][j] / qpow(QI(Qv), 5) for j in range(3)] for i in range(3)]
            qr = peval(q_r, pt)
            R = [[-peval(num_r[i][j], pt) / qpow(qr, k_r) for j in range(3)] for i in range(3)]
            ok_d = ok_d and L == R and any(L[i][j] for i in range(3) for j in range(3))
        print("(d) K_2 C_t p = -C_t Pi p at level", n, "at three points:", ok_d)
        ok_all &= ok_d
    print("ALL:", ok_all)


if __name__ == "__main__":
    main()
