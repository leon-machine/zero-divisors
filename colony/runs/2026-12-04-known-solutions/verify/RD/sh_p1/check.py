"""The spherical harmonics of the two-sphere, derived with their completeness: exact checks.

Cl(3,0). A polynomial in the components of the position vector x = x_1 e_1 + x_2 e_2 + x_3 e_3 is held exactly as a
class Poly (a dict from exponent triples to Fractions) that the multivector engine of GA.py accepts as a coefficient,
so x, the vector derivative grad = e_i d_i and their products are computed as multivectors with polynomial
coefficients. The sphere mean of a polynomial is computed from the closed form of clause (iii); a polynomial
vanishes on the sphere exactly when its normal form modulo Q(x) - 1 (x_3^2 replaced by 1 - x_1^2 - x_2^2) is zero.

(i)   the Fischer pairing p(grad) q is diagonal and positive on monomials, multiplication by Q(x) is adjoint to the
      Laplacian, and P_m is the orthogonal sum H_m + Q(x) P_{m-2};
(ii)  the Laplacian maps P_m onto P_{m-2}; dim H_m = 2m + 1 for m <= 7, computed as a kernel;
(iii) the sphere mean of a homogeneous p of degree 2j is (grad^2)^j p / (2j+1)!, equal to the monomial moments
      prod (a_i - 1)!! / (|a| + 1)!!; Q(x)^j has mean 1;
(iv)  p(grad) Q(x)^j is divisible by Q(x) when deg p < j; a polynomial of degree k is orthogonal on the sphere to the
      harmonics of every degree m > k;
(v)   the restrictions of the polynomials of degree <= m span a space of dimension (m + 1)^2, the sum of the 2l + 1;
      a rotation by a rotor carries each H_l into itself.
"""
from fractions import Fraction as F

import GA

S3 = GA.sig(3, 0)


class Poly(object):
    """A polynomial in x_1, x_2, x_3 with Fraction coefficients: {(a, b, c): coefficient}."""
    __slots__ = ("t",)

    def __init__(self, t=None):
        self.t = {e: F(c) for e, c in (t or {}).items() if c != 0}

    def __add__(self, o):
        o = _P(o)
        out = dict(self.t)
        for e, c in o.t.items():
            out[e] = out.get(e, F(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        return self + (-_P(o))

    def __rsub__(self, o):
        return _P(o) - self

    def __mul__(self, o):
        o = _P(o)
        out = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2])
                out[e] = out.get(e, F(0)) + c1 * c2
        return Poly(out)

    __rmul__ = __mul__

    def __eq__(self, o):
        return (self - _P(o)).t == {}

    def __ne__(self, o):
        return not self.__eq__(o)

    def __hash__(self):
        return hash(tuple(sorted(self.t.items())))

    def deg(self):
        return max([sum(e) for e in self.t] + [-1])


def _P(o):
    if isinstance(o, Poly):
        return o
    return Poly({(0, 0, 0): F(o)}) if o != 0 else Poly()


def mono(e):
    return Poly({tuple(e): F(1)})


XC = [mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))]
QX = XC[0] * XC[0] + XC[1] * XC[1] + 2 * XC[2] * XC[2]


def d(p, i):
    out = {}
    for e, c in p.t.items():
        if e[i]:
            ee = list(e)
            ee[i] -= 1
            out[tuple(ee)] = out.get(tuple(ee), F(0)) + c * e[i]
    return Poly(out)


def monos(m):
    return [(a, b, m - a - b) for a in range(m + 1) for b in range(m + 1 - a)]


def homog(p, m):
    return Poly({e: c for e, c in p.t.items() if sum(e) == m})


def fact(n):
    r = 1
    for t in range(2, n + 1):
        r *= t
    return r


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


# multivectors with polynomial coefficients --------------------------------------------------------

def mv_vec(comps):
    return {(i,): c for i, c in enumerate(comps) if c != 0}


X_MV = mv_vec(XC)


def grade(A, k):
    return {b: c for b, c in A.items() if len(b) == k}


def mvd(A, i):
    out = {}
    for b, c in A.items():
        dc = d(c, i)
        if dc != 0:
            out[b] = dc
    return out


def vgrad(A):
    """grad A = sum_i e_i d_i A, the vector derivative of a multivector field."""
    return GA.add(*[GA.mul(GA.gen(i), mvd(A, i), S3) for i in range(3)])


def laplacian(p):
    """grad^2 p = grad(grad p) for a scalar polynomial p (grade 0 of the double vector derivative)."""
    g = vgrad(vgrad({(): p}))
    return g.get((), Poly())


def euler(p):
    """(x . grad) p."""
    return sum((XC[i] * d(p, i) for i in range(3)), Poly())


def fischer(p, q):
    """<p, q>_F = p(grad) q for homogeneous p, q of one degree: sum over monomials of a! p_a q_a."""
    s = F(0)
    for e, c in p.t.items():
        if e in q.t:
            s += c * q.t[e] * fact(e[0]) * fact(e[1]) * fact(e[2])
    return s


def apply_poly_of_grad(p, q):
    """p(grad) q."""
    out = Poly()
    for e, c in p.t.items():
        r = q
        for i in range(3):
            for _ in range(e[i]):
                r = d(r, i)
        out = out + c * r
    return out


def sphere_mean(p):
    """Mean over the unit sphere: the closed form of clause (iii) on each monomial."""
    s = F(0)
    for e, c in p.t.items():
        if all(k % 2 == 0 for k in e):
            s += c * F(dfact(e[0] - 1) * dfact(e[1] - 1) * dfact(e[2] - 1), dfact(sum(e) + 1))
    return s


def pizzetti_mean(p):
    s = F(0)
    for m in set(sum(e) for e in p.t):
        if m % 2:
            continue
        q = homog(p, m)
        for _ in range(m // 2):
            q = laplacian(q)
        s += q.t.get((0, 0, 0), F(0)) / fact(m + 1)
    return s


def normal_form(p, c0=1):
    """Normal form modulo Q(x) - c0: x_3^2 -> c0 - x_1^2 - x_2^2 until every x_3 degree is 0 or 1."""
    cur = dict(p.t)
    while True:
        high = [e for e in cur if e[2] >= 2]
        if not high:
            return Poly(cur)
        e = high[0]
        c = cur.pop(e)
        for ee, cc in ((( e[0], e[1], e[2] - 2), c * c0), ((e[0] + 2, e[1], e[2] - 2), -c),
                       ((e[0], e[1] + 2, e[2] - 2), -c)):
            cur[ee] = cur.get(ee, F(0)) + cc
            if cur[ee] == 0:
                del cur[ee]


def vanishes_on_sphere(p):
    return normal_form(p, 1) == 0


def divisible_by_q(p):
    return normal_form(p, 0) == 0


def harmonic_basis(m):
    """A basis of H_m: the kernel of the Laplacian on the monomials of degree m."""
    cols = monos(m)
    if m < 2:
        return [mono(e) for e in cols]
    rows = monos(m - 2)
    M = [[laplacian(mono(c)).t.get(r, F(0)) for c in cols] for r in rows]
    return [Poly({cols[i]: v[i] for i in range(len(cols))}) for v in GA.field_kernel(M)]


def laplacian_matrix(m):
    cols, rows = monos(m), monos(m - 2)
    return [[laplacian(mono(c)).t.get(r, F(0)) for c in cols] for r in rows]


HARM = {m: harmonic_basis(m) for m in range(6)}

EXPORTS = {
    "Poly": Poly, "mono": mono, "XC": XC, "QX": QX, "d": d, "monos": monos, "X_MV": X_MV, "mv_vec": mv_vec,
    "grade": grade, "mvd": mvd, "vgrad": vgrad, "laplacian": laplacian, "euler": euler,
    "sphere_mean": sphere_mean, "normal_form": normal_form, "vanishes_on_sphere": vanishes_on_sphere,
    "harmonic_basis": harmonic_basis, "HARM": HARM, "S3": S3,
}


# --------------------------------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------------------------------

def check_fischer_pairing_makes_multiplication_by_q_adjoint_to_the_laplacian():
    ok = True
    # the pairing is p(grad) q, diagonal on monomials with <x^a, x^a>_F = a!
    for m in range(0, 5):
        for a in monos(m):
            for b in monos(m):
                v = apply_poly_of_grad(mono(a), mono(b))
                ok &= v == fischer(mono(a), mono(b))
                ok &= (v == 0) if a != b else (v == fact(a[0]) * fact(a[1]) * fact(a[2]))
    ok &= fischer(mono((2, 1, 0)), mono((2, 1, 0))) == 2
    # <Q p, q>_F = <p, grad^2 q>_F on all monomials, degrees 2 to 5
    for m in range(2, 6):
        for a in monos(m - 2):
            for b in monos(m):
                ok &= fischer(QX * mono(a), mono(b)) == fischer(mono(a), laplacian(mono(b)))
    # the split: H_m is Fischer-orthogonal to Q P_{m-2}, and together they span P_m
    for m in range(2, 6):
        H = HARM[m]
        QP = [QX * mono(a) for a in monos(m - 2)]
        ok &= all(fischer(h, g) == 0 for h in H for g in QP)
        cols = monos(m)
        ok &= GA.mat_rank([[p.t.get(c, F(0)) for c in cols] for p in H + QP]) == len(cols)
        ok &= len(H) + len(QP) == (m + 1) * (m + 2) // 2
    GA.check("Fischer pairing: Q(x) adjoint to grad^2, P_m = H_m + Q P_{m-2} orthogonally (m <= 5)", ok)
    return ok


def check_harmonic_space_of_degree_m_has_dimension_2m_plus_1():
    ok = True
    dims = []
    for m in range(0, 8):
        n_m = (m + 1) * (m + 2) // 2
        if m >= 2:
            M = laplacian_matrix(m)
            r = GA.mat_rank(M)
            ok &= r == m * (m - 1) // 2          # onto P_{m-2}
            dims.append(n_m - r)
            ok &= len(GA.field_kernel(M)) == n_m - r
        else:
            dims.append(n_m)
    ok &= dims == [2 * m + 1 for m in range(0, 8)]
    ok &= dims == [1, 3, 5, 7, 9, 11, 13, 15]
    # every basis element is harmonic: grad(grad Y) = 0 as a multivector, both grades
    for m in range(0, 6):
        for Y in HARM[m]:
            gg = vgrad(vgrad({(): Y}))
            ok &= all(c == 0 for c in gg.values())
    # x^2 is not harmonic: grad^2 Q(x) = 6
    ok &= laplacian(QX) == 6
    GA.check("dim H_m = 2m + 1 for m <= 7; grad^2 maps P_m onto P_{m-2}", ok)
    return ok


def check_sphere_mean_is_the_iterated_laplacian_over_odd_factorial():
    ok = True
    for m in range(0, 9):
        for a in monos(m):
            ok &= pizzetti_mean(mono(a)) == sphere_mean(mono(a))
    # Q(x)^j has mean 1: (grad^2)^j Q^j = (2j + 1)!
    q = _P(1)
    for j in range(1, 5):
        q = q * QX
        r = q
        for _ in range(j):
            r = laplacian(r)
        ok &= r == fact(2 * j + 1)
        ok &= sphere_mean(q) == 1
    ok &= sphere_mean(mono((2, 0, 0))) == F(1, 3)
    ok &= sphere_mean(mono((4, 0, 0))) == F(1, 5)
    ok &= sphere_mean(mono((2, 2, 0))) == F(1, 15)
    ok &= sphere_mean(mono((2, 2, 2))) == F(1, 105)
    ok &= sphere_mean(mono((1, 2, 0))) == 0
    GA.check("sphere mean of p of degree 2j is (grad^2)^j p / (2j+1)!, equal to the monomial moments", ok)
    return ok


def check_harmonics_of_different_degree_are_orthogonal_on_the_sphere():
    ok = True
    # the divisibility lemma: p(grad) Q^j lies in Q^{j-k} P_k for deg p = k < j
    for j in range(2, 5):
        Qj = _P(1)
        for _ in range(j):
            Qj = Qj * QX
        for k in range(0, j):
            for a in monos(k):
                r = apply_poly_of_grad(mono(a), Qj)
                ok &= divisible_by_q(r)
        # without deg p < j the lemma fails: x_1^{2j}(grad) Q^{j+1} is not divisible by Q
        ok &= not divisible_by_q(apply_poly_of_grad(mono((j, 0, 0)) * mono((j, 0, 0)), Qj * QX))
    # a polynomial of degree k is orthogonal to the harmonics of every degree m > k
    for m in range(1, 6):
        for k in range(0, m):
            for a in monos(k):
                for Y in HARM[m]:
                    ok &= sphere_mean(mono(a) * Y) == 0
    # and the harmonics of one degree are not orthogonal to all of their own degree
    ok &= sphere_mean(HARM[1][0] * HARM[1][0]) == F(1, 3)
    for m in range(0, 6):
        G = [[sphere_mean(p * q) for q in HARM[m]] for p in HARM[m]]
        ok &= GA.mat_rank(G) == 2 * m + 1
    GA.check("harmonics of degree m are orthogonal on the sphere to every polynomial of lower degree (m <= 5)", ok)
    return ok


def check_restricted_polynomials_to_degree_m_are_the_harmonics_to_degree_m():
    ok = True
    for m in range(0, 5):
        allm = [mono(a) for k in range(m + 1) for a in monos(k)]
        G = [[sphere_mean(p * q) for q in allm] for p in allm]
        ok &= GA.mat_rank(G) == (m + 1) * (m + 1)
        ok &= sum(2 * l + 1 for l in range(m + 1)) == (m + 1) ** 2
        hs = [Y for l in range(m + 1) for Y in HARM[l]]
        Gh = [[sphere_mean(p * q) for q in hs] for p in hs]
        ok &= GA.mat_rank(Gh) == (m + 1) * (m + 1)
    # an explicit restriction: x_1^2 = (x_1^2 - Q/3) + Q/3, harmonic of degree 2 plus a constant on the sphere
    h = mono((2, 0, 0)) - F(1, 3) * QX
    ok &= laplacian(h) == 0 and vanishes_on_sphere(mono((2, 0, 0)) - h - F(1, 3))
    # a rotor R = (4 + 3 e1e2)/5 rotates x to R x ~R, and carries H_l into itself
    R = {(): F(4, 5), (0, 1): F(3, 5)}
    Rr = GA.reverse(R)
    for l in range(1, 5):
        for Y in HARM[l]:
            rx = GA.mul(GA.mul(Rr, X_MV, S3), R, S3)     # ~R x R: the components of the rotated point
            comps = [rx.get((i,), Poly()) for i in range(3)]
            ok &= GA.mul(R, Rr, S3) == {(): F(1)}
            # substitute x -> ~R x R into Y
            Yr = Poly()
            for e, c in Y.t.items():
                term = _P(c)
                for i in range(3):
                    for _ in range(e[i]):
                        term = term * comps[i]
                Yr = Yr + term
            ok &= laplacian(Yr) == 0 and homog(Yr, l) == Yr
    GA.check("restricted polynomials of degree <= m span (m+1)^2 = sum of 2l+1; rotors preserve each H_l", ok)
    return ok


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("check_") and callable(fn):
            fn()
    print("failures:", GA.FAILURES)
