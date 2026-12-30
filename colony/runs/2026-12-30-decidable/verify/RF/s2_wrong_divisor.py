"""The spinor harmonics of the two-sphere as restricted monogenic polynomials: exact checks.

Cl(3,0) with the polynomial multivectors of the premise's check (EXPORTS of
synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness): x is the position vector, grad
the vector derivative, E = x.grad, and x^grad = x grad - E the bivector operator. A multivector-valued
polynomial P is monogenic when grad P = 0; M_k is the space of monogenics homogeneous of degree k.

(i)   every multivector-valued harmonic h of degree k is P + x Q with Q = grad h/(2k+1) and P = h - x Q both
      monogenic; dim M_k = 8(k+1), and x M_{k-1} has dimension 8k;
(ii)  x^grad = -k on M_k and k + 2 on x M_k; it sees only the values on the sphere, and it is symmetric for the
      sphere mean of <A^dagger B>_0; the spaces M_k and x M_k' are orthogonal on the sphere;
(iii) the stored sphere operator T~ Phi = gamma^0 gamma^1 (K Phi) gamma_0 of the polar-frame gauge, tested in
      Cl(1,3) with coefficients in the trigonometric polynomials of theta/2 and phi/2 (normal form
      sin^2 -> 1 - cos^2): for Phi = R~ Psi, with R the rotor of the polar frame, sin(theta) T~ Phi equals
      sin(theta) R~ (1 - x^grad) Psi^ with Psi^ = gamma_0 Psi gamma_0 the grade involution of Cl(3,0);
(iv)  hence T~ = +(k+1) on the even-valued and -(k+1) on the odd-valued members of M_k and x M_k, each
      eigenvalue with multiplicity 8(k+1); to degree m these exhaust the 8(m+1)^2 restricted polynomials.
(v)   left multiplication by x anticommutes with 1 - x^grad on the sphere, so it commutes with the sphere
      operator and splits each eigenspace into the halves (1 + x) M_k and (1 - x) M_k of dimension 4(k+1);
Completeness itself (density in L2) is the premise's clause (v), used in the proof; the checks test the algebra.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SH_ID = "synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness"
L = {}
BLADES3 = GA.all_blades(3)
DEGREES = (0, 1, 2, 3)
ONE = F(1)
HALF = F(1, 2)


def _load(exports):
    L.update(exports)
    return L


def msc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0:
            out[b] = w
    return out


def mmul(A, B):
    return GA.mul(A, B, L["S3"])


def euler_mv(A):
    XC, mvd = L["XC"], L["mvd"]
    return GA.add(*[msc(XC[i], mvd(A, i)) for i in range(3)])


def xwg(A):
    """(x ^ grad) A = x (grad A) - E A, x not differentiated."""
    return GA.sub(mmul(L["X_MV"], L["vgrad"](A)), euler_mv(A))


def hat(A):
    return {b: (c if len(b) % 2 == 0 else c * (-ONE)) for b, c in A.items()}


def dagger(A):
    return {b: (c if (len(b) * (len(b) - 1) // 2) % 2 == 0 else c * (-ONE)) for b, c in A.items()}


def pairing(A, B):
    """Sphere mean of <A^dagger B>_0."""
    return L["sphere_mean"](mmul(dagger(A), B).get((), L["Poly"]()))


def split(h, k):
    """h = P + x Q for a multivector-valued harmonic h of degree k."""
    Q = msc(F(1, 2 * k + 2), L["vgrad"](h))
    return GA.sub(h, mmul(L["X_MV"], Q)), Q


def coeff_row(A, k):
    row = []
    for b in BLADES3:
        c = A.get(b, L["Poly"]())
        for e in L["monos"](k):
            row.append(c.t.get(e, F(0)))
    return row


def monogenic_family(k):
    """The pairs (P, Q) of the split of every blade multiple of the stored basis of H_k."""
    out = []
    for h in L["harmonic_basis"](k):
        for b in BLADES3:
            out.append(({b: h},) + split({b: h}, k))
    return out


def parity_part(A, par):
    return {b: c for b, c in A.items() if len(b) % 2 == par}


def eigenvalue(op, A):
    """The number lam with op(A) = lam A, or None."""
    B = op(A)
    for b, c in A.items():
        for e, v in c.t.items():
            lam = B.get(b, L["Poly"]()).t.get(e, F(0)) / v
            return lam if GA.sub(B, msc(lam, A)) == {} else None
    return None


def sphere_operator(A):
    """(1 - x^grad) applied to the grade involution: the stored operator in the constant frame."""
    return GA.sub(hat(A), xwg(hat(A)))


# ---- trigonometric polynomials in c1 = cos(theta/2), s1 = sin(theta/2), c2 = cos(phi/2), s2 = sin(phi/2) ----

class Trig(object):
    __slots__ = ("t",)

    def __init__(self, t=None):
        cur = {}
        for e, c in (t or {}).items():
            if c != 0:
                cur[e] = cur.get(e, F(0)) + F(c)
        while True:
            hi = [e for e in cur if e[1] >= 2 or e[3] >= 2]
            if not hi:
                break
            e = hi[0]
            c = cur.pop(e)
            if e[1] >= 2:
                pair = (((e[0], e[1] - 2, e[2], e[3]), c), ((e[0] + 2, e[1] - 2, e[2], e[3]), -c))
            else:
                pair = (((e[0], e[1], e[2], e[3] - 2), c), ((e[0], e[1], e[2] + 2, e[3] - 2), -c))
            for ee, cc in pair:
                cur[ee] = cur.get(ee, F(0)) + cc
        self.t = {e: c for e, c in cur.items() if c != 0}

    def __add__(self, o):
        o = _T(o)
        out = dict(self.t)
        for e, c in o.t.items():
            out[e] = out.get(e, F(0)) + c
        return Trig(out)

    __radd__ = __add__

    def __neg__(self):
        return Trig({e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        return self + (-_T(o))

    def __rsub__(self, o):
        return _T(o) - self

    def __mul__(self, o):
        o = _T(o)
        out = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
                out[e] = out.get(e, F(0)) + c1 * c2
        return Trig(out)

    __rmul__ = __mul__

    def __eq__(self, o):
        return (self - _T(o)).t == {}

    def __ne__(self, o):
        return not self.__eq__(o)

    def __hash__(self):
        return hash(tuple(sorted(self.t.items())))


def _T(o):
    return o if isinstance(o, Trig) else Trig({(0, 0, 0, 0): F(o)})


C1, S1 = Trig({(1, 0, 0, 0): 1}), Trig({(0, 1, 0, 0): 1})
C2, S2 = Trig({(0, 0, 1, 0): 1}), Trig({(0, 0, 0, 1): 1})
SIN_TH, COS_TH = 2 * S1 * C1, C1 * C1 - S1 * S1
SIN_PH, COS_PH = 2 * S2 * C2, C2 * C2 - S2 * S2


def d_theta(p):
    out = Trig()
    for (a, b, c, d), co in p.t.items():
        if a:
            out = out + Trig({(a - 1, b + 1, c, d): -co * a * HALF})
        if b:
            out = out + Trig({(a + 1, b - 1, c, d): co * b * HALF})
    return out


def d_phi(p):
    out = Trig()
    for (a, b, c, d), co in p.t.items():
        if c:
            out = out + Trig({(a, b, c - 1, d + 1): -co * c * HALF})
        if d:
            out = out + Trig({(a, b, c + 1, d - 1): co * d * HALF})
    return out


S13 = GA.sig(1, 3)
GAMMA = [GA.gen(i) for i in range(4)]


def m13(*xs):
    out = xs[0]
    for y in xs[1:]:
        out = GA.mul(out, y, S13)
    return out


SIGMA = [None] + [m13(GAMMA[k], GAMMA[0]) for k in (1, 2, 3)]      # sigma_k = gamma_k gamma_0
AXES = [SIGMA[2], SIGMA[3], SIGMA[1]]                              # e_1, e_2, e_3 of Cl(3,0); polar axis sigma_1
GAMMA_UP = [GAMMA[0], GA.neg(GAMMA[1]), GA.neg(GAMMA[2]), GA.neg(GAMMA[3])]
XS = [SIN_TH * COS_PH, SIN_TH * SIN_PH, COS_TH]                    # x on the sphere in the polar chart
ROTOR = m13(GA.add(msc(C2, {(): ONE}), msc(-S2, m13(SIGMA[2], SIGMA[3]))),
            GA.add(msc(C1, {(): ONE}), msc(-S1, m13(SIGMA[1], SIGMA[2]))))
ROTOR_REV = GA.reverse(ROTOR)


def compose(p):
    out = Trig()
    for e, co in p.t.items():
        term = _T(co)
        for i in range(3):
            for _ in range(e[i]):
                term = term * XS[i]
        out = out + term
    return out


def embed(A):
    """A polynomial multivector of Cl(3,0), read on the sphere in the even subalgebra of Cl(1,3)."""
    out = {}
    for b, p in A.items():
        blade = {(): ONE}
        for i in b:
            blade = m13(blade, AXES[i])
        out = GA.add(out, msc(compose(p), blade))
    return {k: v for k, v in out.items() if v != 0}


def tdiff(A, f):
    out = {}
    for b, v in A.items():
        w = f(v)
        if w != 0:
            out[b] = w
    return out


def sin_times_stored_operator(Phi):
    """sin(theta) T~ Phi = gamma^0 gamma^1 [gamma^2 (sin d_theta + cos/2) + gamma^3 d_phi] Phi gamma_0."""
    KP = GA.add(m13(GAMMA_UP[2], GA.add(msc(SIN_TH, tdiff(Phi, d_theta)), msc(COS_TH * HALF, Phi))),
                m13(GAMMA_UP[3], tdiff(Phi, d_phi)))
    return m13(GAMMA_UP[0], GAMMA_UP[1], KP, GAMMA[0])


def polar_gauge(Psi):
    return m13(ROTOR_REV, embed(Psi))


def sample_mixed_field():
    """An odd-valued plus an even-valued monomial field, a generic sample."""
    return {(0,): L["mono"]((1, 0, 0)), (1, 2): L["mono"]((0, 1, 1))}


def x_times_even_constant():
    return mmul(L["X_MV"], {(0, 1): L["Poly"]({(0, 0, 0): ONE})})


def symmetry_sample(fields, fam):
    return fields[::5] + [P for h, P, Q in fam[::7]]


def monomial_fields(maxdeg):
    return [{b: L["mono"](e)} for k in range(maxdeg + 1) for e in L["monos"](k) for b in BLADES3]


# --------------------------------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------------------------------

def check_multivector_valued_harmonics_split_into_monogenics():
    _load(premise(SH_ID))
    ok = True
    dims, dimsx = [], []
    for k in DEGREES:
        fam = monogenic_family(k)
        for h, P, Q in fam:
            ok &= L["vgrad"](P) == {} and L["vgrad"](Q) == {}
            ok &= GA.sub(h, GA.add(P, mmul(L["X_MV"], Q))) == {}
        dims.append(GA.mat_rank([coeff_row(P, k) for h, P, Q in fam]))
        dimsx.append(GA.mat_rank([coeff_row(mmul(L["X_MV"], Q), k) for h, P, Q in fam]) if k else 0)
    ok &= dims == [8, 16, 24, 32]
    ok &= dimsx == [0, 8, 16, 24]
    # grad(x P) = (2k + 3) P on M_k: at k = 2 the factor is 7; the split fails with another divisor
    h, P, Q = monogenic_family(2)[9]
    ok &= GA.sub(L["vgrad"](mmul(L["X_MV"], P)), msc(F(7), P)) == {}
    ok &= L["vgrad"](GA.sub(h, msc(F(1, 5), mmul(L["X_MV"], L["vgrad"](h))))) == {}
    ok &= L["vgrad"](GA.sub(h, msc(F(1, 4), mmul(L["X_MV"], L["vgrad"](h))))) != {}
    GA.check("h = P + x Q with P, Q monogenic; dim M_k = 8(k+1), dim x M_{k-1} = 8k, k <= 3", ok)
    return ok


def check_bivector_operator_on_monogenics_is_symmetric_with_integer_eigenvalues():
    _load(premise(SH_ID))
    ok = True
    spectrum = []
    fams = {k: monogenic_family(k) for k in DEGREES}
    for k in DEGREES:
        lam_m = set(eigenvalue(xwg, P) for h, P, Q in fams[k] if P != {})
        lam_x = set(eigenvalue(xwg, mmul(L["X_MV"], P)) for h, P, Q in fams[k] if P != {})
        ok &= len(lam_m) == 1 and len(lam_x) == 1
        spectrum.append((k, lam_m.pop(), lam_x.pop()))
    ok &= spectrum == [(0, 0, 2), (1, -1, 3), (2, -2, 4), (3, -3, 5)]
    # tangential: x^grad of (Q(x) - 1) C vanishes on the sphere
    fields = monomial_fields(1)
    qm1 = L["QX"] - 1
    for A in fields[::3]:
        ok &= all(L["vanishes_on_sphere"](c) for c in xwg(msc(qm1, A)).values())
    # symmetric for the sphere mean of <A^dagger B>_0
    sample = symmetry_sample(fields, fams[2])
    for A in sample:
        for B in sample:
            ok &= pairing(xwg(A), B) == pairing(A, xwg(B))
    # orthogonality of M_0, M_1, x M_0 on the sphere, and their joint dimension 8 (1 + 1)^2 = 32
    blocks = [[P for h, P, Q in fams[0]], [P for h, P, Q in fams[1] if P != {}],
              [mmul(L["X_MV"], P) for h, P, Q in fams[0]]]
    cross, examined = 0, 0
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            cross += sum(1 for A in blocks[i] for B in blocks[j] if pairing(A, B) != 0)
            examined += len(blocks[i]) * len(blocks[j])
    ok &= cross == 0 and examined == 448                             # 8*24 + 8*8 + 24*8 pairs (24 spanning M_1)
    allf = blocks[0] + blocks[1] + blocks[2]
    ok &= GA.mat_rank([[pairing(A, B) for B in allf] for A in allf]) == 32
    ok &= pairing(blocks[0][1], blocks[0][1]) == 1 and pairing(blocks[2][0], blocks[2][0]) == 1
    GA.check("x^grad = -k on M_k, k+2 on x M_k; tangential; symmetric; M_0, M_1, x M_0 orthogonal, rank 32", ok)
    return ok


def check_stored_sphere_operator_in_the_constant_frame_is_one_minus_the_bivector_operator():
    _load(premise(SH_ID))
    ok = True
    # the rotor of the polar frame: R R~ = 1, R sigma_1 R~ = x, and R(phi + 2 pi) = -R (odd in c2, s2)
    ok &= m13(ROTOR, ROTOR_REV) == {(): _T(1)}
    ok &= GA.sub(m13(ROTOR, SIGMA[1], ROTOR_REV), embed(L["X_MV"])) == {}
    ok &= all((e[2] + e[3]) % 2 == 1 for v in ROTOR.values() for e in v.t)
    tests = 0
    for Psi in monomial_fields(1):
        lhs = sin_times_stored_operator(polar_gauge(Psi))
        rhs = msc(SIN_TH, polar_gauge(sphere_operator(Psi)))
        ok &= GA.sub(lhs, rhs) == {}
        tests += 1
    ok &= tests == 32
    Psi = sample_mixed_field()
    lhs = sin_times_stored_operator(polar_gauge(Psi))
    ok &= GA.sub(lhs, msc(SIN_TH, polar_gauge(GA.sub(Psi, xwg(Psi))))) != {}          # without the involution
    ok &= GA.sub(lhs, msc(SIN_TH, polar_gauge(GA.neg(xwg(hat(Psi)))))) != {}         # without the 1
    # eigenfields of the stored operator itself: an even monogenic of degree 1 (eigenvalue 2), an odd one of
    # degree 2 (eigenvalue -3), and x times an even constant (eigenvalue 1)
    h, P, Q = monogenic_family(1)[0]
    Pe = parity_part(P, 0)
    ok &= Pe != {} and GA.sub(sin_times_stored_operator(polar_gauge(Pe)), msc(SIN_TH * 2, polar_gauge(Pe))) == {}
    h, P, Q = monogenic_family(2)[1]
    Po = parity_part(P, 1)
    ok &= Po != {} and GA.sub(sin_times_stored_operator(polar_gauge(Po)), msc(SIN_TH * (-3), polar_gauge(Po))) == {}
    xc = x_times_even_constant()
    ok &= GA.sub(sin_times_stored_operator(polar_gauge(xc)), msc(SIN_TH * 1, polar_gauge(xc))) == {}
    GA.check("in the constant frame the stored sphere operator is (1 - x^grad) after the grade involution", ok)
    return ok


def check_sphere_operator_eigenvalues_and_multiplicities():
    _load(premise(SH_ID))
    ok = True
    found = {}
    total = 0
    for k in (0, 1, 2):
        fam = monogenic_family(k)
        for par, sign in ((0, 1), (1, -1)):
            Ms = [parity_part(P, par) for h, P, Q in fam]
            Ms = [A for A in Ms if A != {}]
            Xs = [mmul(L["X_MV"], A) for A in Ms]
            lams = set(eigenvalue(sphere_operator, A) for A in Ms) | set(eigenvalue(sphere_operator, A) for A in Xs)
            ok &= lams == {F(sign * (k + 1))}
            mult = GA.mat_rank([coeff_row(A, k) for A in Ms]) + GA.mat_rank([coeff_row(A, k + 1) for A in Xs])
            found[sign * (k + 1)] = mult
            total += mult
    ok &= found == {1: 8, -1: 8, 2: 16, -2: 16, 3: 24, -3: 24}
    # M_0..M_2 and x M_0..x M_2 hold 96 dimensions: the 8 * 3^2 = 72 restricted polynomials to degree 2 and x M_2
    ok &= total == 96 and total - 24 == 72
    GA.check("T~ = +(k+1) on even-valued, -(k+1) on odd-valued monogenics and x-multiples; multiplicity 8(k+1)", ok)
    return ok


def on_sphere_zero(A):
    return all(L["vanishes_on_sphere"](c) for c in A.values())


def sphere_rank(fields):
    """Rank of the restrictions to the sphere, from the exact Gram matrix of the pairing."""
    return GA.mat_rank([[pairing(A, B) for B in fields] for A in fields])


def check_left_multiplication_by_the_position_vector_splits_each_eigenspace_in_halves():
    _load(premise(SH_ID))
    ok = True
    X = L["X_MV"]
    one_minus = lambda A: GA.sub(A, xwg(A))
    tests = 0
    for A in monomial_fields(1):
        ok &= on_sphere_zero(GA.add(one_minus(mmul(X, A)), mmul(X, one_minus(A))))       # anticommute
        ok &= on_sphere_zero(GA.sub(sphere_operator(mmul(X, A)), mmul(X, sphere_operator(A))))  # commute
        tests += 1
    ok &= tests == 32
    fam = monogenic_family(1)
    plus = [GA.add(A, mmul(X, A)) for A in (parity_part(P, 0) for h, P, Q in fam) if A != {}]
    minus = [GA.sub(A, mmul(X, A)) for A in (parity_part(P, 1) for h, P, Q in fam) if A != {}]
    for A in plus:
        ok &= on_sphere_zero(GA.sub(mmul(X, A), A))                                     # x A = A on the sphere
        ok &= on_sphere_zero(GA.sub(sphere_operator(A), msc(F(2), A)))
    for A in minus:
        ok &= on_sphere_zero(GA.add(mmul(X, A), A))                                     # x A = -A on the sphere
        ok &= on_sphere_zero(GA.add(sphere_operator(A), msc(F(2), A)))
    ok &= sphere_rank(plus) == 8 and sphere_rank(minus) == 8
    GA.check("x anticommutes with 1 - x^grad on the sphere; (1 + x)M_1^+ and (1 - x)M_1^- have rank 8", ok)
    return ok
