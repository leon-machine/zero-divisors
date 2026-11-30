"""Closure of the first-order gravitational constraints with matter at second order: exact checks.

Space is the plane e_0 . x = const of Cl(1,3), signature (+,-,-,-). The first-order field in the gauge
h(e_0) = 0 is a symmetric map h of the three space directions with components h_ij, and pi is its momentum,
with {h_ij(x), pi_kl(y)} = gamma (1/2)(d_ik d_jl + d_il d_jk) delta(x - y). The matter enters through its
energy density E = e_0 . T(e_0), momentum density P_a = e_a . T(e_0) and stress S_ab = e_a . T(e_b).

Part A (polynomial symbols).  A test function N is a formal exponential of momentum p (d_i N = p_i N), M one
of momentum q, and the one remaining field has momentum k = -p - q, so a local functional linear in the fields
and bilinear in two test functions is, for each field component, a polynomial in (p, q), and equality modulo
total derivatives is equality of polynomials.  The brackets of the constraints at the first order at which they
are not numbers are computed this way, for an ansatz of 44 unknown coefficients, and the closure conditions
become a homogeneous linear system over the rationals.
Part B (flows).  For free fields every Hamiltonian flow is a linear map A_F(z) = {z, F} of the field data and
A_{F,G} = A_F A_G - A_G A_F; the equal-time relations of the densities are checked as identities between such
maps on polynomial data.
Part C (the stored Einstein map).  The engine of the stored second-order stress result (eps carried as a
truncated polynomial in the coefficients of the gtg jets, Omega solved from the torsion equation) gives the
Einstein map of hb = id + eps H_1 through second order; its components along e_0 are compared with the terms
that closure forces.
Part D (null plane).  Trigonometric polynomials on a closed generator, with the stored bracket of the modes.

Units: g = 16 pi G is set to 1 and gamma to 1 in Part A, so an unknown coefficient there is gamma times the
coefficient of the entity's statement, in units of g.
"""
from fractions import Fraction as F
from itertools import product

import GA
from GA import gen, mul, scal, sub
from tp_premise import premise
import gtg

FIRST_ORDER_ID = ("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-"
                  "and-four-constraints")
LATTICE_ID = "synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction"
R1_ID = "synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators"
STRESS_ID = "synthesis.second-order-stress-of-the-first-order-gravitational-field"
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
MAXWELL_ID = "synthesis.imported-maxwell-stress-spacetime-algebra"

SP = (0, 1, 2)
NVAR = 6          # p_0 p_1 p_2 q_0 q_1 q_2  (Part A);  x_0 x_1 x_2 use the first three (Part B)


# ==================================================================================================
# polynomials over the rationals
# ==================================================================================================

class Poly(object):
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {} if d is None else {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c):
        return Poly({(0,) * NVAR: F(c)})

    @staticmethod
    def var(i):
        e = [0] * NVAR
        e[i] = 1
        return Poly({tuple(e): F(1)})

    def __add__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Poly):
            o = F(o)
            return Poly({k: v * o for k, v in self.d.items()})
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                d[k] = d.get(k, 0) + v1 * v2
        return Poly(d)

    __rmul__ = __mul__

    def is_zero(self):
        return not self.d

    def diff(self, i):
        out = {}
        for e, c in self.d.items():
            if e[i]:
                ee = list(e)
                ee[i] -= 1
                out[tuple(ee)] = out.get(tuple(ee), 0) + c * e[i]
        return Poly(out)


ZERO = Poly()
ONE = Poly.const(1)
P = [Poly.var(i) for i in SP]
Q = [Poly.var(len(SP) + i) for i in SP]
K = [-(P[i] + Q[i]) for i in SP]


def pdot(a, b):
    r = ZERO
    for i in SP:
        r = r + a[i] * b[i]
    return r


def eps3(i, j, k):
    return ((i - j) * (j - k) * (k - i)) // 2


def key(t, i, j):
    return (t, min(i, j), max(i, j))


def mono(vec, idx):
    r = ONE
    for a in idx:
        r = r * vec[a]
    return r


# ==================================================================================================
# Part A: linear functionals (dict component -> Poly), quadratic densities, brackets
# ==================================================================================================

def lf_add(*xs):
    r = {}
    for x in xs:
        for k, v in x.items():
            r[k] = r.get(k, ZERO) + v
    return {k: v for k, v in r.items() if not v.is_zero()}


def lf_scal(c, x):
    return {k: v * c for k, v in x.items()}


def lf_neg(x):
    return lf_scal(-1, x)


def d_quad(terms, var_h, var_pi, mom):
    """Derivative of the smeared quadratic functional (terms (coef, A, alpha, B, beta): the density
    coef d^alpha A d^beta B) along the variation (dh, dpi) = (var_h, var_pi) e^{mom.x}; the remaining field
    has momentum K."""
    out = {}
    var = {"h": var_h, "pi": var_pi}
    for (c, A, al, B, be) in terms:
        tA, i, j = A
        tB, k, l = B
        if var[tA] is not None:
            kk = key(tB, k, l)
            out[kk] = out.get(kk, ZERO) + var[tA][i][j] * mono(mom, al) * mono(K, be) * c
        if var[tB] is not None:
            kk = key(tA, i, j)
            out[kk] = out.get(kk, ZERO) + var[tB][k][l] * mono(mom, be) * mono(K, al) * c
    return {k: v for k, v in out.items() if not v.is_zero()}


def grad_R(m):
    """R[N] = int N (d_i d_j h_ij - Lap tr h): dR/dh_ij = m_i m_j - delta_ij m.m; no pi-gradient."""
    mm = pdot(m, m)
    return [[m[i] * m[j] - (mm if i == j else ZERO) for j in SP] for i in SP], None


def grad_D(m, a):
    """(2 d_j pi_aj)[xi], xi = e_a e^{m.x}: d/dpi_ij = -(m_j delta_ia + m_i delta_ja); no h-gradient."""
    g = [[(-m[j] if i == a else ZERO) + (-m[i] if j == a else ZERO) for j in SP] for i in SP]
    return None, g


def bracket_quad_lin(terms, grad, mom):
    """{Quad[.], Lin[N]}, N of momentum mom: the derivative of Quad along the flow dh = dLin/dpi,
    dpi = -dLin/dh (gamma = 1)."""
    gh, gp = grad
    vh = gp
    vp = None if gh is None else [[-gh[i][j] for j in SP] for i in SP]
    return d_quad(terms, vh, vp, mom)


def build(pattern, free=None):
    """A density from an index pattern (factorA, factorB, eps letters or None); a factor is
    (type, index letters or None for the trace, derivative letters); repeated letters are summed."""
    fa, fb, ep = pattern
    letters = set()
    for f in (fa, fb):
        if f[1]:
            letters |= set(f[1])
        letters |= set(f[2])
    if ep:
        letters |= set(ep)
    free = free or {}
    letters = sorted(letters - set(free))
    facs, tr_letters = [], []
    for n, f in enumerate((fa, fb)):
        if f[1] is None:
            L = "T%d" % n
            tr_letters.append(L)
            facs.append((f[0], (L, L), f[2]))
        else:
            facs.append((f[0], tuple(f[1]), f[2]))
    allL = letters + tr_letters
    acc = {}
    for vals in product(SP, repeat=len(allL)):
        env = dict(free)
        env.update(zip(allL, vals))
        c = F(1)
        if ep:
            c = c * eps3(env[ep[0]], env[ep[1]], env[ep[2]])
            if c == 0:
                continue
        (tA, iA, dA), (tB, iB, dB) = facs
        kk = (key(tA, env[iA[0]], env[iA[1]]), tuple(sorted(env[x] for x in dA)),
              key(tB, env[iB[0]], env[iB[1]]), tuple(sorted(env[x] for x in dB)))
        acc[kk] = acc.get(kk, 0) + c
    return [(c, A, al, B, be) for (A, al, B, be), c in acc.items() if c != 0]


H, PI = "h", "pi"
W_PAT = [
    ("k1", ((PI, "ij", ""), (PI, "ij", ""), None)),          # pi_ij pi_ij
    ("k2", ((PI, None, ""), (PI, None, ""), None)),          # (tr pi)^2
    ("x1", ((PI, "ij", ""), (H, "ij", ""), None)),           # pi_ij h_ij
    ("x2", ((PI, None, ""), (H, None, ""), None)),           # tr pi tr h
    ("x3", ((PI, "ij", ""), (H, "lj", "k"), "ikl")),         # pi_ij e_ikl d_k h_lj
    ("x4", ((PI, "ij", "k"), (H, "lj", ""), "ikl")),         # d_k pi_ij e_ikl h_lj
    ("m1", ((H, "ij", ""), (H, "ij", ""), None)),            # h_ij h_ij
    ("m2", ((H, None, ""), (H, None, ""), None)),            # (tr h)^2
    ("m3", ((H, "ij", ""), (H, "lj", "k"), "ikl")),          # h_ij e_ikl d_k h_lj
    ("u1", ((H, "ij", "k"), (H, "ij", "k"), None)),          # d_k h_ij d_k h_ij
    ("u2", ((H, "ij", "k"), (H, "kj", "i"), None)),          # d_k h_ij d_i h_kj
    ("u3", ((H, "ij", "i"), (H, "kj", "k"), None)),          # d_i h_ij d_k h_kj
    ("u4", ((H, "ij", "i"), (H, None, "j"), None)),          # d_i h_ij d_j tr h
    ("u5", ((H, None, "k"), (H, None, "k"), None)),          # d_k tr h d_k tr h
    ("w1", ((H, "ij", ""), (H, "ij", "kk"), None)),          # h_ij Lap h_ij
    ("w2", ((H, "ij", ""), (H, "kj", "ik"), None)),          # h_ij d_i d_k h_kj
    ("w3", ((H, "ij", ""), (H, None, "ij"), None)),          # h_ij d_i d_j tr h
    ("w4", ((H, None, ""), (H, "ij", "ij"), None)),          # tr h d_i d_j h_ij
    ("w5", ((H, None, ""), (H, None, "kk"), None)),          # tr h Lap tr h
]
V_PAT = [
    ("v1", ((PI, "jk", ""), (H, "jk", "a"), None)),          # pi_jk d_a h_jk
    ("v2", ((PI, "jk", ""), (H, "ka", "j"), None)),          # pi_jk d_j h_ka
    ("v3", ((PI, "aj", ""), (H, "jk", "k"), None)),          # pi_aj d_k h_jk
    ("v4", ((PI, "aj", ""), (H, None, "j"), None)),          # pi_aj d_j tr h
    ("v5", ((PI, None, ""), (H, None, "a"), None)),          # tr pi d_a tr h
    ("v6", ((PI, None, ""), (H, "aj", "j"), None)),          # tr pi d_j h_aj
    ("y1", ((H, "jk", ""), (PI, "jk", "a"), None)),          # h_jk d_a pi_jk
    ("y2", ((H, "jk", ""), (PI, "ka", "j"), None)),          # h_jk d_j pi_ka
    ("y3", ((H, "aj", ""), (PI, "jk", "k"), None)),          # h_aj d_k pi_jk
    ("y4", ((H, "aj", ""), (PI, None, "j"), None)),          # h_aj d_j tr pi
    ("y5", ((H, None, ""), (PI, None, "a"), None)),          # tr h d_a tr pi
    ("y6", ((H, None, ""), (PI, "aj", "j"), None)),          # tr h d_j pi_aj
    ("z1", ((PI, "jl", ""), (H, "lk", ""), "ajk")),          # e_ajk pi_jl h_lk
]
EXTRA = ["c1", "c2", "c3", "d1", "d2", "alpha", "beta", "a", "b", "ca", "cb", "cc"]
NAMES = [n for n, _ in W_PAT] + [n for n, _ in V_PAT] + EXTRA
IDX = {n: i for i, n in enumerate(NAMES)}
NW, NVV = len(W_PAT), len(V_PAT)
W_T = [build(p) for _, p in W_PAT]
V_T = [[build(p, {"a": a}) for _, p in V_PAT] for a in SP]


MATTER_COMPONENTS = ("E", "P", "S")


def add_eq(rows, contribs, field_only=False):
    """sum over unknowns x_u * lf_u = 0, as polynomial identities per field component (with field_only, the
    components of the matter's densities are left out: the conditions in the absence of matter)."""
    acc = {}
    for u, lf in contribs:
        for comp, pol in lf.items():
            if field_only and comp[0] in MATTER_COMPONENTS:
                continue
            for mon, c in pol.d.items():
                row = acc.get((comp, mon))
                if row is None:
                    row = {}
                    acc[(comp, mon)] = row
                row[u] = row.get(u, 0) + c
    for row in acc.values():
        row = {u: c for u, c in row.items() if c != 0}
        if row:
            rows.append(row)


def lf_D(w):
    """(2 d_j pi_ij)[w]: on pi_ij the coefficient 2 w_i K_j."""
    out = {}
    for i in SP:
        for j in SP:
            kk = key(PI, i, j)
            out[kk] = out.get(kk, ZERO) + w[i] * K[j] * 2
    return {k: v for k, v in out.items() if not v.is_zero()}


def lf_R(f):
    out = {}
    KK = pdot(K, K)
    for i in SP:
        for j in SP:
            kk = key(H, i, j)
            out[kk] = out.get(kk, ZERO) + f * (K[i] * K[j] - (KK if i == j else ZERO))
    return {k: v for k, v in out.items() if not v.is_zero()}


def lf_EE():
    """{E[N], E[M]} = P[N dM - M dN]: on P_k the coefficient q_k - p_k."""
    return {("P", k): Q[k] - P[k] for k in SP}


def lf_EP(a):
    """{E[N], P[xi]} = -E[xi.dN] + S[N d_i xi_j], xi = e_a e^{q.x}."""
    lf = {("E",): -P[a]}
    for i in SP:
        kk = key("S", i, a)
        lf[kk] = lf.get(kk, ZERO) + Q[i]
    return lf


def lf_PP(a, b):
    """{P[xi], P[eta]} = P[xi.d eta - eta.d xi], xi = e_a e^{p.x}, eta = e_b e^{q.x}."""
    w = [(Q[a] if k == b else ZERO) - (P[b] if k == a else ZERO) for k in SP]
    return {("P", k): w[k] for k in SP if not w[k].is_zero()}


def lf_response(a):
    """{(h_ij S_ij)[N], (2 d pi)_a[xi]}: the flow of (2 d pi)_a[xi] moves h_ij by -(q_j delta_ia + q_i delta_ja)."""
    lf = {}
    for i in SP:
        for j in SP:
            dh = (-Q[j] if i == a else ZERO) + (-Q[i] if j == a else ZERO)
            kk = key("S", i, j)
            lf[kk] = lf.get(kk, ZERO) + dh
    return {k: v for k, v in lf.items() if not v.is_zero()}


def second_kind_residuals(c, cp, r, alpha, beta, a_const, ca):
    """A second kind of matter, with densities obeying the same relations and commuting with the first, enters
    C_0 as -(c E + r h_ij S_ij) and C_a as -beta cp P_a.  The parts of the three brackets that carry its
    densities, minus the right sides with the structure constants (alpha, a_const, ca) already fixed by the
    first kind: a list of linear functionals, all zero exactly when the brackets close."""
    out = [lf_scal(c * c + alpha * beta * cp, lf_EE())]
    for a in SP:
        out.append(lf_add(lf_scal(beta * c * cp, lf_EP(a)), lf_scal(-r, lf_response(a)),
                          {("E",): P[a] * (a_const * c)}))
    for a in SP:
        for b in SP:
            out.append(lf_scal(beta * beta * cp * cp + ca * beta * cp, lf_PP(a, b)))
    return [{k: v for k, v in lf.items() if not v.is_zero()} for lf in out]


def energy_bracket_condition(alpha, beta):
    """The matter's part of {C_0[N], C_0[M]} = alpha C[N dM - M dN] (units g = 1): the left side is the
    matter's bracket {E[N], E[M]}, the right side alpha times -beta P[N dM - M dN].  Returns the difference, a
    linear functional of the momentum density; it vanishes exactly when alpha beta = -1."""
    v = [Q[i] - P[i] for i in SP]
    rhs = {("P", k): v[k] * (-alpha * beta) for k in SP}
    return {k: w for k, w in lf_add(lf_EE(), lf_neg(rhs)).items() if not w.is_zero()}


def closure_system(field_only=False):
    """The closure conditions at the first order at which the brackets are not numbers, for
        C_0 = R[h] + W - (E + c1 h_ij S_ij + c2 tr h S_kk + c3 tr h E),
        C_a = 2 d_j pi_aj + V_a - beta (P_a + d1 h_aj P_j + d2 tr h P_a),
    in the form
        {C_0[N], C_0[M]}   = alpha C_i[N d_i M - M d_i N],
        {C_0[N], C_a[xi]}  = C_0[a xi.dN + b N div xi],
        {C_a[xi], C_b[eta]} = C_k[ca (xi.d eta_k - eta.d xi_k) + cb (xi_j d_k eta_j - eta_j d_k xi_j)
                                  + cc (xi_k div eta - eta_k div xi)],
    with the matter's relations {E[N], E[M]} = P[N dM - M dN], {E[N], P[xi]} = -E[xi.dN] + S[N d_i xi_j],
    {P[xi], P[eta]} = P[xi.d eta - eta.d xi].  The matter part of the first is alpha beta = -1 and is imposed
    separately (energy_bracket_condition); the matter part of the third is divided by beta.  Rows: dict unknown -> coefficient."""
    rows = []
    gRp, gRq = grad_R(P), grad_R(Q)
    contribs = []
    for n in range(NW):
        contribs.append((n, lf_add(lf_neg(bracket_quad_lin(W_T[n], gRp, P)), bracket_quad_lin(W_T[n], gRq, Q))))
    v = [Q[i] - P[i] for i in SP]
    contribs.append((IDX["alpha"], lf_neg(lf_D(v))))
    add_eq(rows, contribs, field_only)
    for a in SP:
        contribs = []
        gD = grad_D(Q, a)
        for n in range(NVV):
            contribs.append((NW + n, lf_neg(bracket_quad_lin(V_T[a][n], gRp, P))))
        for n in range(NW):
            contribs.append((n, bracket_quad_lin(W_T[n], gD, Q)))
        contribs.append((IDX["beta"], lf_EP(a)))
        contribs.append((IDX["c1"], lf_neg(lf_response(a))))
        contribs.append((IDX["c2"], lf_neg({key("S", k, k): Q[a] * (-2) for k in SP})))
        contribs.append((IDX["c3"], lf_neg({("E",): Q[a] * (-2)})))
        contribs.append((IDX["a"], lf_neg(lf_add(lf_R(P[a]), {("E",): -P[a]}))))
        contribs.append((IDX["b"], lf_neg(lf_add(lf_R(Q[a]), {("E",): -Q[a]}))))
        add_eq(rows, contribs, field_only)
    for a in SP:
        for b in SP:
            contribs = []
            gDp, gDq = grad_D(P, a), grad_D(Q, b)
            for n in range(NVV):
                contribs.append((NW + n, lf_add(lf_neg(bracket_quad_lin(V_T[b][n], gDp, P)),
                                                bracket_quad_lin(V_T[a][n], gDq, Q))))
            wa = [(Q[a] if k == b else ZERO) - (P[b] if k == a else ZERO) for k in SP]
            wb = [(Q[k] - P[k]) if a == b else ZERO for k in SP]
            wc = [(Q[b] if k == a else ZERO) - (P[a] if k == b else ZERO) for k in SP]
            for nm, w in (("ca", wa), ("cb", wb), ("cc", wc)):
                contribs.append((IDX[nm], lf_neg(lf_D(w))))
            add_eq(rows, contribs, field_only)
            contribs = [(IDX["beta"], {("P", k): wa[k] for k in SP if not wa[k].is_zero()})]
            lf1, lf1b = {}, {}
            for j in SP:
                dh = (-Q[j] if a == b else ZERO) + (-Q[a] if j == b else ZERO)
                if not dh.is_zero():
                    lf1[("P", j)] = dh
                dh = (-P[j] if a == b else ZERO) + (-P[b] if j == a else ZERO)
                if not dh.is_zero():
                    lf1b[("P", j)] = dh
            contribs.append((IDX["d1"], lf_neg(lf_add(lf1, lf_neg(lf1b)))))
            contribs.append((IDX["d2"], lf_neg(lf_add({("P", a): Q[b] * (-2)}, lf_neg({("P", b): P[a] * (-2)})))))
            for nm, w in (("ca", wa), ("cb", wb), ("cc", wc)):
                contribs.append((IDX[nm], {("P", k): w[k] for k in SP if not w[k].is_zero()}))
            add_eq(rows, contribs, field_only)
    return rows


def nullspace(rows, ncols):
    """a basis of the null space of the system (rows: dict column -> rational), and its rank."""
    M = [[F(0)] * ncols for _ in rows]
    for r, row in enumerate(rows):
        for c, v in row.items():
            M[r][c] = F(v)
    piv, r = [], 0
    for c in range(ncols):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [x - f * y for x, y in zip(M[rr], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    basis = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis, len(piv)


def vector(d):
    v = [F(0)] * len(NAMES)
    for k, c in d.items():
        v[IDX[k]] = F(c)
    return v


def solves(rows, v):
    return all(sum(c * v[u] for u, c in row.items()) == 0 for row in rows)


def rank_of(vectors):
    rows = [{i: c for i, c in enumerate(v) if c != 0} for v in vectors]
    return nullspace(rows, len(vectors[0]))[1]


def restricted(rows, keep):
    """the system with every unknown outside `keep` set to zero, on the columns `keep` renumbered."""
    cols = [IDX[k] for k in keep]
    pos = {c: i for i, c in enumerate(cols)}
    out = []
    for row in rows:
        r = {pos[u]: c for u, c in row.items() if u in pos}
        if r:
            out.append(r)
    return out


def linear_expr_density(LA, LB):
    """the density sum_ij LA_ij LB_ij of two symmetric-tensor-valued linear differential expressions,
    each a dict (i, j) -> list of (coef, component, derivative tuple)."""
    acc = {}
    for i in SP:
        for j in SP:
            for (c1, A, al) in LA[(i, j)]:
                for (c2, B, be) in LB[(i, j)]:
                    kk = (A, al, B, be)
                    acc[kk] = acc.get(kk, 0) + c1 * c2
    return [(c, A, al, B, be) for (A, al, B, be), c in acc.items() if c != 0]


def lin_ricci():
    """the first-order Ricci map of the space metric delta + h:
    R_ij = 1/2 (d_k d_i h_jk + d_k d_j h_ik - Lap h_ij - d_i d_j tr h)."""
    out = {}
    for i in SP:
        for j in SP:
            t = []
            for k in SP:
                t.append((F(1, 2), key(H, j, k), tuple(sorted((k, i)))))
                t.append((F(1, 2), key(H, i, k), tuple(sorted((k, j)))))
                t.append((F(-1, 2), key(H, i, j), (k, k)))
                t.append((F(-1, 2), key(H, k, k), tuple(sorted((i, j)))))
            out[(i, j)] = t
    return out


def lin_magnetic():
    """B_ij = 1/2 (e_ikl d_k p_lj + e_jkl d_k p_li), p = pi - 1/2 delta tr pi."""
    out = {}
    for i in SP:
        for j in SP:
            t = []
            for (x, y) in ((i, j), (j, i)):
                for k in SP:
                    for l in SP:
                        e = eps3(x, k, l)
                        if e:
                            t.append((F(e, 2), key(PI, l, y), (k,)))
                            if l == y:
                                for m in SP:
                                    t.append((F(-e, 4), key(PI, m, m), (k,)))
            out[(i, j)] = t
    return out


# ==================================================================================================
# Part B: flows of free fields on polynomial data (the three space labels are the first three variables)
# ==================================================================================================

X = P


def xmono(a, b, c):
    r = ONE
    for i, n in zip(SP, (a, b, c)):
        for _ in range(n):
            r = r * X[i]
    return r


def sample_poly(seed, deg):
    n, f = seed, ZERO
    for a in range(deg + 1):
        for b in range(deg + 1 - a):
            for c in range(deg + 1 - a - b):
                n = (n * 37 + 11) % 103
                co = F((n % 9) - 4, 1 + (n % 5))
                if co:
                    f = f + xmono(a, b, c) * co
    return f


def curl(V):
    return [V[2].diff(1) - V[1].diff(2), V[0].diff(2) - V[2].diff(0), V[1].diff(0) - V[0].diff(1)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def div3(V):
    return V[0].diff(0) + V[1].diff(1) + V[2].diff(2)


def comm(A, B):
    def C(z):
        return tuple(x - y for x, y in zip(A(B(z)), B(A(z))))
    return C


def lin(*terms):
    def A(z):
        out = None
        for c, T in terms:
            v = tuple(x * c for x in T(z))
            out = v if out is None else tuple(x + y for x, y in zip(out, v))
        return out
    return A


def zeq(a, b):
    return all((x - y).is_zero() for x, y in zip(a, b))


def znonzero(a):
    return sum(1 for x in a if not x.is_zero())


MASS_SQ = F(3, 2)


def scalar_E(N):
    """flow of int N (w^2/2 + (d phi)^2/2 + m^2 phi^2/2) on z = (phi, w), {phi(x), w(y)} = delta."""
    def A(z):
        phi, w = z
        return (N * w, sum((((N * phi.diff(i)).diff(i)) for i in SP), ZERO) - N * phi * MASS_SQ)
    return A


def scalar_P(xi):
    """flow of int xi_a w d_a phi."""
    def A(z):
        phi, w = z
        return (sum((xi[i] * phi.diff(i) for i in SP), ZERO), sum(((xi[i] * w).diff(i) for i in SP), ZERO))
    return A


def scalar_S(Th):
    """flow of int Th_ab S_ab, S_ab = d_a phi d_b phi + delta_ab (w^2/2 - (d phi)^2/2 - m^2 phi^2/2)."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        phi, w = z
        dw = trc * phi * MASS_SQ
        for i in SP:
            for j in SP:
                dw = dw + ((Th[i][j] + Th[j][i]) * phi.diff(j)).diff(i)
            dw = dw - (trc * phi.diff(i)).diff(i)
        return (trc * w, dw)
    return A


def maxwell_flow(e, b):
    """flow of a functional with gradients e = dG/dE, b = dG/dB under {E_i(x), B_j(y)} = -eps_ijk d_k delta:
    dE = curl b, dB = -curl e."""
    return tuple(curl(b)) + tuple(-c for c in curl(e))


def maxwell_E(N):
    def A(z):
        return maxwell_flow([N * x for x in z[:3]], [N * x for x in z[3:]])
    return A


def maxwell_P(xi):
    """P_a = -(E x B)_a."""
    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        return maxwell_flow([-c for c in cross(Bv, xi)], [-c for c in cross(xi, Ev)])
    return A


def maxwell_S(Th):
    """S_ab = -E_a E_b - B_a B_b + delta_ab (E^2 + B^2)/2."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        e = [sum((-(Th[i][j] + Th[j][i]) * Ev[j] for j in SP), ZERO) + trc * Ev[i] for i in SP]
        b = [sum((-(Th[i][j] + Th[j][i]) * Bv[j] for j in SP), ZERO) + trc * Bv[i] for i in SP]
        return maxwell_flow(e, b)
    return A


SCALAR_DATA = (sample_poly(9, 3), sample_poly(10, 3))


def flow_samples():
    N, M = sample_poly(1, 2), sample_poly(2, 2)
    xi = [sample_poly(3 + i, 2) for i in SP]
    eta = [sample_poly(6 + i, 2) for i in SP]
    v = [N * M.diff(i) - M * N.diff(i) for i in SP]
    xdN = sum((xi[i] * N.diff(i) for i in SP), ZERO)
    Th = [[N * xi[j].diff(i) for j in SP] for i in SP]
    br = [sum((eta[k] * xi[i].diff(k) - xi[k] * eta[i].diff(k) for k in SP), ZERO) for i in SP]
    return N, M, xi, eta, v, xdN, Th, br


# ==================================================================================================
# Part C: the Einstein map of hb = id + eps H_1 through second order (engine of the stored stress result)
# ==================================================================================================

D4 = 4
S13 = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E4 = [gen(i) for i in range(D4)]
SPACE = (1, 2, 3)
X0 = (F(1, 2), F(1, 3), F(-1, 4), F(1, 5))
FIELD_SEEDS = tuple(range(1, 15))


class Eps(object):
    """a0 + a1 eps + a2 eps^2 modulo eps^3, exact."""
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = a

    def __add__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] + y[0], x[1] + y[1], x[2] + y[2]))
        return Eps((x[0] + o, x[1], x[2]))

    __radd__ = __add__

    def __neg__(self):
        x = self.a
        return Eps((-x[0], -x[1], -x[2]))

    def __sub__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] - y[0], x[1] - y[1], x[2] - y[2]))
        return Eps((x[0] - o, x[1], x[2]))

    def __rsub__(self, o):
        x = self.a
        return Eps((o - x[0], -x[1], -x[2]))

    def __mul__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] * y[0], x[0] * y[1] + x[1] * y[0], x[0] * y[2] + x[1] * y[1] + x[2] * y[0]))
        return Eps((x[0] * o, x[1] * o, x[2] * o))

    __rmul__ = __mul__

    def inv(self):
        x = self.a
        if not x[0]:
            raise ZeroDivisionError("Eps: not a unit")
        i0 = F(1) / x[0]
        i1 = -x[1] * i0 * i0
        i2 = -(x[1] * i1 + x[2] * i0) * i0
        return Eps((i0, i1, i2))

    def __truediv__(self, o):
        if isinstance(o, Eps):
            return self * o.inv()
        return self * (F(1) / o)

    def __rtruediv__(self, o):
        return self.inv() * o

    def __eq__(self, o):
        if isinstance(o, Eps):
            return self.a == o.a
        return self.a[0] == o and not self.a[1] and not self.a[2]

    def __ne__(self, o):
        return not self.__eq__(o)

    __hash__ = None

    def __bool__(self):
        x = self.a
        return bool(x[0] or x[1] or x[2])


EPS1 = Eps((F(0), F(1), F(0)))


def part(x, j):
    """the eps^j coefficient of a jet with Eps coefficients, as a rational jet."""
    cc = {}
    for e, c in x.c.items():
        v = c.a[j] if isinstance(c, Eps) else (c if j == 0 else 0)
        if v:
            cc[e] = F(v)
    return gtg.Jet(c=cc, nv=x.nv, order=x.order)


def jz():
    return gtg.Jet.const(0, D4)


def labels(order):
    return [gtg.Jet.var(i, X0[i], D4, order) for i in range(D4)]


def omega_from_torsion(TH, HJ):
    """om[a] = Omega(hb(gamma_a)) from the torsion equation, solved in the frame."""
    z = jz()
    dg = [[[TH[k][nu].d(mu) - TH[k][mu].d(nu) for k in range(D4)] for nu in range(D4)] for mu in range(D4)]
    half = [[[sum((HJ[nu][b] * dg[mu][nu][k] for nu in range(D4) if nu != mu), z) for k in range(D4)]
             for b in range(D4)] for mu in range(D4)]
    c = [[[sum((HJ[mu][a] * half[mu][b][k] for mu in range(D4)), z) * (-ETA[k]) for k in range(D4)]
          for b in range(D4)] for a in range(D4)]
    om = []
    for a in range(D4):
        o = {}
        for b in range(D4):
            for k in range(b + 1, D4):
                t = (c[a][b][k] - c[b][k][a] + c[k][a][b]) * F(-ETA[b] * ETA[k], 2)
                if t:
                    o[(b, k)] = t
        om.append(o)
    return om


def einstein_orders(H1):
    """(G1, G2, fld): the eps and eps^2 coefficients of the Einstein map of hb = id + eps H1 on the physical
    frame, G[k][c] the component along gamma_k of G(gamma_c), as rational jets; fld the gtg field."""
    HJ = [[gtg.Jet.const(1 if m == a else 0, D4) + H1[m][a] * EPS1 for a in range(D4)] for m in range(D4)]
    TH = gtg.mat_inv(HJ)
    fld = gtg.Field(TH, om=omega_from_torsion(TH, HJ), sq=S13)
    Rj = fld.curvature_jet()

    def Rop(B):
        out = {}
        for (a, b), co in B.items():
            out = gtg.m_add(out, gtg.m_scal(co, Rj[(a, b)]))
        return out

    Ric = [gtg.ricci(Rop, E4[c], S13) for c in range(D4)]
    sc = jz()
    for c in range(D4):
        sc = sc + Ric[c].get((c,), jz())
    Gm = [[Ric[c].get((k,), jz()) - (sc * F(1, 2) if k == c else jz()) for c in range(D4)] for k in range(D4)]
    flat = all(not part(Gm[k][c], 0) for k in range(D4) for c in range(D4))
    G1 = [[part(Gm[k][c], 1) for c in range(D4)] for k in range(D4)]
    G2 = [[part(Gm[k][c], 2) for c in range(D4)] for k in range(D4)]
    return G1, G2, (fld if flat else None), TH


def space_field(seed, static=False):
    """a polynomial field of symmetric maps of the space directions, H1(e_0) = 0, depending on all four
    labels, or on the three space labels only (jets of order two about X0)."""
    t, x, y, z = labels(2)
    mons = [x, y, z, x * x, x * y, x * z, y * y, y * z, z * z, x * y * z, x * x * y, y * y * z, z * z * x]
    if not static:
        mons += [t, t * t, t * x, t * y, t * z, t * t * x, t * x * y, t * z * z, t * t * t, t * t * z]
    Hm = [[jz() for _ in range(D4)] for _ in range(D4)]
    n = seed
    for i in SPACE:
        for j in SPACE:
            if j < i:
                continue
            f = gtg.Jet.const(F(((n * 7 + 3) % 11) - 5, 13), D4)
            for mon in mons:
                n = (n * 31 + 17) % 101
                f = f + mon * F((n % 13) - 6, 5 + (n % 7))
            Hm[i][j] = f
            Hm[j][i] = f
    return Hm


# coefficients of the potential terms u1..u5, w1..w5 that closure forces in the normal form
ZERO_POT = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
W_POT = (F(3, 4), F(-1, 2), F(-1), F(1), F(-1, 4), F(1), F(-2), F(1), F(1, 2), F(-1, 2))


def potential_terms(h, trh):
    s = SPACE
    return [
        sum((h[(i, j)].d(k) * h[(i, j)].d(k) for i in s for j in s for k in s), jz()),
        sum((h[(i, j)].d(k) * h[(k, j)].d(i) for i in s for j in s for k in s), jz()),
        sum((h[(i, j)].d(i) * h[(k, j)].d(k) for i in s for j in s for k in s), jz()),
        sum((h[(i, j)].d(i) * trh.d(j) for i in s for j in s), jz()),
        sum((trh.d(k) * trh.d(k) for k in s), jz()),
        sum((h[(i, j)] * h[(i, j)].d(k).d(k) for i in s for j in s for k in s), jz()),
        sum((h[(i, j)] * h[(k, j)].d(i).d(k) for i in s for j in s for k in s), jz()),
        sum((h[(i, j)] * trh.d(i).d(j) for i in s for j in s), jz()),
        trh * sum((h[(i, j)].d(i).d(j) for i in s for j in s), jz()),
        trh * sum((trh.d(k).d(k) for k in s), jz()),
    ]


def canonical_side(TH, kin, pot, vcoef, scalar=True, vectors=True):
    """The canonical variables of the field with frame matrix TH = hb^{-1} (Eps jets): the space metric
    delta + h, its momentum density pi^{ij} = sqrt(det)(K^{ij} - gamma^{ij} K), K_ij = 1/2 d_t gamma_ij, and
        C_0 = R[h] + kin (pi_ij pi_ij - 1/2 (tr pi)^2) + sum pot_r U_r(h),
        C_a = 2 d_j pi_aj + vcoef[0] pi_jk d_a h_jk + vcoef[1] pi_jk d_j h_ka + vcoef[2] h_aj d_k pi_jk,
    as Eps jets; also sqrt(det)."""
    s = SPACE
    gam = {(i, j): sum((TH[k][i] * TH[k][j] for k in s), jz()) for i in s for j in s}
    h = {(i, j): gam[(i, j)] - (1 if i == j else 0) for i in s for j in s}
    Kd = {(i, j): gam[(i, j)].d(0) * F(1, 2) for i in s for j in s}
    gi = gtg.mat_inv([[gam[(i, j)] for j in s] for i in s])
    gu = {(i, j): gi[i - 1][j - 1] for i in s for j in s}
    T3 = [[TH[i][j] for j in s] for i in s]
    det = (T3[0][0] * (T3[1][1] * T3[2][2] - T3[1][2] * T3[2][1])
           - T3[0][1] * (T3[1][0] * T3[2][2] - T3[1][2] * T3[2][0])
           + T3[0][2] * (T3[1][0] * T3[2][1] - T3[1][1] * T3[2][0]))
    trK = sum((gu[(k, l)] * Kd[(k, l)] for k in s for l in s), jz())
    pi = {}
    for i in s:
        for j in s:
            Ku = sum((gu[(i, k)] * gu[(j, l)] * Kd[(k, l)] for k in s for l in s), jz())
            pi[(i, j)] = det * (Ku - gu[(i, j)] * trK)
    trh = sum((h[(i, i)] for i in s), jz())
    trp = sum((pi[(i, i)] for i in s), jz())
    C0 = None
    if scalar:
        Rlin = sum((h[(i, j)].d(i).d(j) for i in s for j in s), jz()) - sum((trh.d(i).d(i) for i in s), jz())
        kinetic = sum((pi[(i, j)] * pi[(i, j)] for i in s for j in s), jz()) - trp * trp * F(1, 2)
        C0 = Rlin + kinetic * kin
        if any(pot):
            C0 = C0 + sum((c * u for c, u in zip(pot, potential_terms(h, trh))), jz())
    Ca = []
    for a in (s if vectors else ()):
        v = sum((pi[(a, j)].d(j) for j in s), jz()) * 2
        v = v + sum((pi[(j, k)] * h[(j, k)].d(a) for j in s for k in s), jz()) * vcoef[0]
        v = v + sum((pi[(j, k)] * h[(k, a)].d(j) for j in s for k in s), jz()) * vcoef[1]
        v = v + sum((h[(a, j)] * pi[(j, k)].d(k) for j in s for k in s), jz()) * vcoef[2]
        Ca.append(v)
    return C0, Ca, det, h


def scalar_invariants(Hm):
    """the fourteen quadratic invariants, under the rotations and reflections of space, of a field of
    symmetric maps of space with two derivatives in all (time or space), at the point."""
    s = SPACE
    h = {(i, j): Hm[i][j] for i in s for j in s}
    trh = sum((h[(i, i)] for i in s), jz())
    out = [sum((h[(i, j)].d(0) * h[(i, j)].d(0) for i in s for j in s), jz()),
           trh.d(0) * trh.d(0),
           sum((h[(i, j)] * h[(i, j)].d(0).d(0) for i in s for j in s), jz()),
           trh * trh.d(0).d(0)]
    out += potential_terms(h, trh)
    return [x.v for x in out]


def vector_covariants(Hm, a):
    """the component a of the twelve vectors, covariant under the rotations and reflections of space, that
    are bilinear in a field of symmetric maps of space with one derivative in time and one in space."""
    s = SPACE
    h = {(i, j): Hm[i][j] for i in s for j in s}
    hd = {(i, j): Hm[i][j].d(0) for i in s for j in s}
    trh = sum((h[(i, i)] for i in s), jz())
    trd = trh.d(0)
    out = []
    for (A, B, trA, trB) in ((hd, h, trd, trh), (h, hd, trh, trd)):
        out += [sum((A[(j, k)] * B[(j, k)].d(a) for j in s for k in s), jz()),
                sum((A[(j, k)] * B[(k, a)].d(j) for j in s for k in s), jz()),
                sum((A[(a, j)] * B[(j, k)].d(k) for j in s for k in s), jz()),
                sum((A[(a, j)] * trB.d(j) for j in s), jz()),
                trA * trB.d(a),
                trA * sum((B[(a, j)].d(j) for j in s), jz())]
    return [x.v for x in out]


def potential_gradient_is_minus_the_space_einstein_map():
    """d(int U)/dh_ij = -G[h]_ij with G the first-order Einstein map of the space metric (the map G of the
    stored lattice theorem in the continuum), for the potential U with the coefficients W_POT: the variation
    is a unit symmetric map of momentum p, the lapse is constant (q = 0), the remaining field has momentum -p."""
    names = ("u1", "u2", "u3", "u4", "u5", "w1", "w2", "w3", "w4", "w5")
    terms = []
    for nm, c0 in zip(names, W_POT):
        terms += [(c * c0, A, al, B, be) for (c, A, al, B, be) in W_T[IDX[nm]]]
    pp = pdot(P, P)
    ok = True
    for i in SP:
        for j in SP:
            if j < i:
                continue
            var = [[ONE if (a, b) in ((i, j), (j, i)) else ZERO for b in SP] for a in SP]
            got = {}
            for kk, pol in d_quad(terms, var, None, P).items():
                pol = Poly({e: c for e, c in pol.d.items() if not any(e[len(SP):])})
                if not pol.is_zero():
                    got[kk] = pol
            want = {}
            for (a, b) in ([(i, j)] if i == j else [(i, j), (j, i)]):
                for k in SP:
                    for (x, y, co) in ((b, k, P[k] * P[a] * F(-1, 2)), (a, k, P[k] * P[b] * F(-1, 2))):
                        want[key(H, x, y)] = want.get(key(H, x, y), ZERO) + co
                want[key(H, a, b)] = want.get(key(H, a, b), ZERO) + pp * F(1, 2)
                for m in SP:
                    want[key(H, m, m)] = want.get(key(H, m, m), ZERO) + P[a] * P[b] * F(1, 2)
                    if a == b:
                        want[key(H, m, m)] = want[key(H, m, m)] + pp * F(-1, 2)
                        for n in SP:
                            want[key(H, m, n)] = want.get(key(H, m, n), ZERO) + P[m] * P[n] * F(1, 2)
            want = {kk: v for kk, v in want.items() if not v.is_zero()}
            ok = ok and set(got) == set(want) and all((got[kk] - want[kk]).is_zero() for kk in got)
    return ok


def frac_rank(M):
    return GA.mat_rank([[F(x) for x in row] for row in M])


# ==================================================================================================
# Part D: trigonometric polynomials on a closed generator
# ==================================================================================================

class Trig(object):
    """sum of c_k cos(k l) and s_k sin(k l), k >= 0, with rational coefficients."""
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0 and not (k[0] == "s" and k[1] == 0)}

    def __add__(self, o):
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return Trig(d)

    def __sub__(self, o):
        return self + o.scale(-1)

    def scale(self, c):
        return Trig({k: v * c for k, v in self.d.items()})

    def __mul__(self, o):
        d = {}

        def put(kind, k, v):
            if kind == "s" and k < 0:
                k, v = -k, -v
            if kind == "c" and k < 0:
                k = -k
            d[(kind, k)] = d.get((kind, k), 0) + v

        for (t1, k1), v1 in self.d.items():
            for (t2, k2), v2 in o.d.items():
                v = v1 * v2 * F(1, 2)
                if t1 == "c" and t2 == "c":
                    put("c", k1 - k2, v)
                    put("c", k1 + k2, v)
                elif t1 == "s" and t2 == "s":
                    put("c", k1 - k2, v)
                    put("c", k1 + k2, -v)
                elif t1 == "s" and t2 == "c":
                    put("s", k1 + k2, v)
                    put("s", k1 - k2, v)
                else:
                    put("s", k1 + k2, v)
                    put("s", k2 - k1, v)
        return Trig(d)

    def diff(self):
        d = {}
        for (t, k), v in self.d.items():
            if t == "c":
                d[("s", k)] = d.get(("s", k), 0) - v * k
            else:
                d[("c", k)] = d.get(("c", k), 0) + v * k
        return Trig(d)

    def mean(self):
        return F(self.d.get(("c", 0), 0))

    def top(self):
        return max([k for (_, k) in self.d] + [0])


def cosk(k):
    return Trig({("c", k): F(1)})


def sink(k):
    return Trig({("s", k): F(1)})


CELL = F(3, 2)          # the area s of the transverse cell
NEWTON = F(5, 7)        # stands for G; any positive rational would do
TEST_F = Trig({("c", 0): F(1, 3), ("c", 1): F(2), ("s", 2): F(-1, 2)})
TEST_G = Trig({("c", 1): F(-1), ("s", 1): F(3, 4), ("c", 3): F(1, 5)})
SHEAR_DATA = Trig({("c", 1): F(1, 2), ("s", 1): F(-2, 3), ("c", 2): F(3, 5), ("s", 3): F(1, 4), ("c", 4): F(-1, 7)})


def null_energy(f, h, density_const):
    """u[f] = density_const * mean(f (d h)^2); the stored null energy has density_const = s/(8G), from
    P = (1/8 pi G) int <sigma, sigma> with <sigma, sigma> = (d h)^2/2 for one component."""
    dh = h.diff()
    return (f * dh * dh).mean() * density_const


def null_energy_gradient(f, h, mode, density_const):
    dh = h.diff()
    return (f * dh * mode.diff()).mean() * density_const * 2


def mode_bracket(f, g, h, density_const, bracket_const):
    """{u[f], u[g]} at h with {a_k, b_l} = bracket_const delta_kl / k (the stored bracket has
    bracket_const = 8G/s)."""
    top = h.top() + f.top() + g.top()
    tot = F(0)
    for k in range(1, top + 1):
        fa = null_energy_gradient(f, h, cosk(k), density_const)
        fb = null_energy_gradient(f, h, sink(k), density_const)
        ga = null_energy_gradient(g, h, cosk(k), density_const)
        gb = null_energy_gradient(g, h, sink(k), density_const)
        tot += (fa * gb - fb * ga) * bracket_const / k
    return tot


# ==================================================================================================
# the checks
# ==================================================================================================

def check_first_order_constraints_are_the_stored_components_and_their_field_parts_commute():
    premise(FIRST_ORDER_ID)
    premise(LATTICE_ID)
    ok, count = True, 0
    # with h_1 = -2 H_1 (the space metric of hb = id + eps H_1 is delta + eps h_1 + ...) and
    # pi_1 = Pi[d_t h_1] = 1/2 (d_t h_1 - id tr d_t h_1):  R[h_1] = -2 e_0.E(e_0),  2 d_j pi_aj = -2 e_a.E(e_0),
    # where E is the first-order Einstein map computed from the gauge fields
    for seed in FIELD_SEEDS[:3]:
        H1 = space_field(seed)
        G1, _, fld, TH = einstein_orders(H1)
        C0, Ca, det, _ = canonical_side(TH, 0, ZERO_POT, (0, 0, 0))
        ok = ok and fld is not None and fld.torsion_free()
        ok = ok and part(C0, 1).v == -2 * ETA[0] * G1[0][0].v and bool(G1[0][0].v)
        for n, a in enumerate(SPACE):
            ok = ok and part(Ca[n], 1).v == -2 * ETA[a] * G1[a][0].v and bool(G1[a][0].v)
            count += 1
    ok = ok and count == 9
    # the field parts of the four first-order constraints commute: {R[N], (2 d pi)_a[xi]} is the number
    # sum_ij dR/dh_ij dD/dpi_ij at q = -p, and it vanishes for every p
    mp = [-P[i] for i in SP]
    for a in SP:
        gh, _ = grad_R(P)
        _, gp = grad_D(mp, a)
        tot = ZERO
        for i in SP:
            for j in SP:
                tot = tot + gh[i][j] * gp[i][j]
        ok = ok and tot.is_zero() and sum(len(gp[i][j].d) for i in SP for j in SP) == 5
    ok = ok and sum(len(grad_R(P)[0][i][j].d) for i in SP for j in SP) == 12
    GA.check("the first-order constraints R[h] and 2 d_j pi_aj are -2 e_0.E[h](e_0) and -2 e_a.E[h](e_0) "
             "of the first-order Einstein map (three polynomial fields, all four components nonzero), and "
             "their brackets with one another vanish", ok)
    return ok


def check_scalar_field_densities_obey_the_equal_time_relations():
    premise(WEYL_FLAT_ID)
    N, M, xi, eta, v, xdN, Th, br = flow_samples()
    z = SCALAR_DATA
    ok = True
    lhs1 = comm(scalar_E(N), scalar_E(M))(z)
    ok = ok and zeq(lhs1, scalar_P(v)(z)) and znonzero(lhs1) == 2
    lhs2 = comm(scalar_E(N), scalar_P(xi))(z)
    ok = ok and zeq(lhs2, lin((-1, scalar_E(xdN)), (1, scalar_S(Th)))(z)) and znonzero(lhs2) == 2
    # the stress term is there: it is not zero on the data
    ok = ok and znonzero(scalar_S(Th)(z)) == 2
    lhs3 = comm(scalar_P(eta), scalar_P(xi))(z)
    ok = ok and zeq(lhs3, scalar_P(br)(z)) and znonzero(lhs3) == 2
    GA.check("scalar field, E = e_0.T(e_0), P_a = e_a.T(e_0), S_ab = e_a.T(e_b): {E[N], E[M]} = P[N dM - M dN], "
             "{E[N], P[xi]} = -E[xi.dN] + S[N d_a xi_b], {P[eta], P[xi]} = P[eta.d xi - xi.d eta], as "
             "identities between the flows on polynomial data", ok)
    return ok


def maxwell_densities_from_the_stress_map(Ev, Bv):
    """E, P_a, S_ab from T(a) = -1/2 F a F with F = E^i e_i e_0 + I B^i e_i e_0, in Cl(1,3), at numbers."""
    I4 = mul(mul(E4[0], E4[1], S13), mul(E4[2], E4[3], S13), S13)
    Fb = {}
    for i in SP:
        rel = mul(E4[i + 1], E4[0], S13)
        Fb = GA.add(Fb, scal(F(Ev[i]), rel), scal(F(Bv[i]), mul(I4, rel, S13)))

    def T(a):
        return scal(F(-1, 2), mul(mul(Fb, a, S13), Fb, S13))

    def comp(u, w):
        return GA.dot(u, w, S13).get((), F(0)) if isinstance(GA.dot(u, w, S13), dict) else GA.dot(u, w, S13)

    en = comp(E4[0], T(E4[0]))
    mom = [comp(E4[a + 1], T(E4[0])) for a in SP]
    st = [[comp(E4[a + 1], T(E4[b + 1])) for b in SP] for a in SP]
    return en, mom, st


def check_maxwell_densities_obey_the_equal_time_relations_on_source_free_fields():
    premise(MAXWELL_ID)
    ok = True
    # the densities of the stored stress map T(a) = -1/2 F a F at a sample point
    Ev, Bv = (F(2), F(-1), F(3)), (F(1, 2), F(4), F(-2, 3))
    en, mom, st = maxwell_densities_from_the_stress_map(Ev, Bv)
    e2 = sum(x * x for x in Ev) + sum(x * x for x in Bv)
    cr = [Ev[1] * Bv[2] - Ev[2] * Bv[1], Ev[2] * Bv[0] - Ev[0] * Bv[2], Ev[0] * Bv[1] - Ev[1] * Bv[0]]
    ok = ok and en == e2 * F(1, 2) and mom == [-c for c in cr] and all(mom)
    ok = ok and all(st[a][b] == -Ev[a] * Ev[b] - Bv[a] * Bv[b] + (e2 * F(1, 2) if a == b else 0)
                    for a in SP for b in SP)
    # the relations, on fields with div E = div B = 0
    N, M, xi, eta, v, xdN, Th, br = flow_samples()
    pot = [sample_poly(30 + i, 4) for i in range(6)]
    z = tuple(curl(pot[:3])) + tuple(curl(pot[3:]))
    ok = ok and div3(list(z[:3])).is_zero() and div3(list(z[3:])).is_zero()
    lhs1 = comm(maxwell_E(N), maxwell_E(M))(z)
    ok = ok and zeq(lhs1, maxwell_P(v)(z)) and znonzero(lhs1) == 6
    lhs2 = comm(maxwell_E(N), maxwell_P(xi))(z)
    ok = ok and zeq(lhs2, lin((-1, maxwell_E(xdN)), (1, maxwell_S(Th)))(z)) and znonzero(lhs2) == 6
    ok = ok and not zeq(lhs2, lin((-1, maxwell_E(xdN)), (2, maxwell_S(Th)))(z))
    lhs3 = comm(maxwell_P(eta), maxwell_P(xi))(z)
    ok = ok and zeq(lhs3, maxwell_P(br)(z)) and znonzero(lhs3) == 6
    # off that surface the second relation fails (by terms that carry div E and div B), the first holds
    zoff = tuple(sample_poly(20 + i, 3) for i in range(6))
    ok = ok and not div3(list(zoff[:3])).is_zero()
    ok = ok and zeq(comm(maxwell_E(N), maxwell_E(M))(zoff), maxwell_P(v)(zoff))
    ok = ok and not zeq(comm(maxwell_E(N), maxwell_P(xi))(zoff),
                        lin((-1, maxwell_E(xdN)), (1, maxwell_S(Th)))(zoff))
    GA.check("Maxwell field, T(a) = -1/2 F a F: E = (E^2 + B^2)/2, P_a = -(E x B)_a, "
             "S_ab = -E_a E_b - B_a B_b + delta_ab (E^2 + B^2)/2 obey the three equal-time relations on fields "
             "with div E = div B = 0; off that surface the second fails", ok)
    return ok


def check_closure_fails_with_matter_alone():
    premise(FIRST_ORDER_ID)
    rows = closure_system()
    keep = ["alpha", "beta", "a", "b", "ca", "cb", "cc"]
    basis, rank = nullspace(restricted(rows, keep), len(keep))
    # with no added term the linear conditions force alpha = beta = 0 (and every structure constant zero),
    # against alpha beta = -1, the matter part of {C_0, C_0}
    ok = rank == 7 and len(basis) == 0
    # the matter part of {C_0, C_0}, computed from the matter's bracket of two energy densities: it is not
    # met at alpha = beta = 0, and it is met exactly when alpha beta = -1
    ok = ok and len(energy_bracket_condition(0, 0)) == 3 and not energy_bracket_condition(-1, 1)
    ok = ok and len(energy_bracket_condition(1, 1)) == 3 and not energy_bracket_condition(F(1, 2), -2)
    # the same with the terms quadratic in the field admitted but no coupling of h to the matter: beta = 0
    keep2 = [n for n in NAMES if n not in ("c1", "c2", "c3", "d1", "d2")]
    basis2, rank2 = nullspace(restricted(rows, keep2), len(keep2))
    pos = keep2.index("beta")
    ok = ok and len(keep2) == 39 and rank2 == 34 and all(v[pos] == 0 for v in basis2)
    GA.check("with no term added to the first-order constraints the closure conditions have only the zero "
             "solution in (alpha, beta, a, b, ca, cb, cc), against alpha beta = -1; with terms quadratic in "
             "the field but no coupling of h to the matter they still force beta = 0", ok)
    return ok


def trivial_directions():
    """the seven redefinitions, as directions in the space of unknowns: four changes of variable
    h -> h + q(h) with pi moved so that the bracket is kept (q = h h, tr h h, id <h, h>, id (tr h)^2), and the
    three rescalings C_0 -> (1 + mu tr h) C_0, C_a -> (1 + mu tr h) C_a, C_a -> C_a + mu h_ab C_b."""
    return [
        vector({"u1": -2, "u2": 1, "u3": 1, "w1": -2, "w2": 2, "v2": -2, "v3": -2, "y2": -2, "y3": -2}),
        vector({"w3": 1, "u4": 2, "w4": 1, "w5": -2, "u5": -2, "v4": -2, "y6": -2, "y1": -2, "v1": -2}),
        vector({"w1": -4, "u1": -4, "y4": -4, "v6": -4}),
        vector({"w5": -4, "u5": -4, "y5": -4, "v5": -4}),
        vector({"w4": 1, "w5": -1, "c3": 1, "b": -2}),
        vector({"y6": 2, "d2": 1, "cc": -2}),
        vector({"y3": 2, "d1": 1, "ca": -1, "cb": -1}),
    ]


def kinetic_direction():
    return vector({"k1": 1, "k2": F(-1, 2), "alpha": 1})


def response_direction():
    """the terms tied to beta, in the normal form (no redefinition applied)."""
    d = {"v1": -1, "v2": 2, "y3": 2, "c1": F(-1, 2), "beta": 1, "a": 1, "ca": -1}
    d.update(dict(zip(("u1", "u2", "u3", "u4", "u5", "w1", "w2", "w3", "w4", "w5"), W_POT)))
    return vector(d)


def check_closure_at_the_first_nontrivial_order_has_a_nine_dimensional_solution_space():
    premise(LATTICE_ID)
    rows = closure_system()
    basis, rank = nullspace(rows, len(NAMES))
    ok = len(NAMES) == 44 and rank == 35 and len(basis) == 9
    span = trivial_directions() + [kinetic_direction(), response_direction()]
    ok = ok and len(span) == 9 and all(solves(rows, v) for v in span) and rank_of(span) == 9
    # every solution has: no term without derivatives, no parity-odd term, no coupling to the trace of the
    # stress alone
    for nm in ("x1", "x2", "x3", "x4", "m1", "m2", "m3", "z1", "c2"):
        ok = ok and all(v[IDX[nm]] == 0 for v in basis)
    GA.check("the closure conditions on the 44 unknowns have rank 35; the nine-dimensional solution space is "
             "spanned by seven redefinitions (four changes of variable, three rescalings of the constraints), "
             "the kinetic direction and the response direction; terms without derivatives, parity-odd terms "
             "and a coupling to the trace of the stress vanish in every solution", ok)
    return ok


def check_normal_form_one_constant_and_the_response_to_the_whole_stress():
    premise(WEYL_FLAT_ID)
    premise(STRESS_ID)
    rows = closure_system()
    # remove the redefinitions: no change of variable (v3 = v4 = v5 = v6 = 0 fixes the four), unit density
    # weight (b = 0) and no rescaling of C_a (d1 = d2 = 0)
    gauge = ("v3", "v4", "v5", "v6", "b", "d1", "d2")
    fixed = [dict(r) for r in rows] + [{IDX[k]: F(1)} for k in gauge]
    basis, rank = nullspace(fixed, len(NAMES))
    ok = rank == 42 and len(basis) == 2
    kin, resp = kinetic_direction(), response_direction()
    ok = ok and solves(fixed, kin) and solves(fixed, resp) and rank_of([kin, resp]) == 2
    # so in the normal form the solutions are alpha * kin + beta * resp with alpha beta = -1: at beta = 1,
    #   W = -(pi_ij pi_ij - 1/2 (tr pi)^2) + U(h),   V_a = -pi_jk d_a h_jk + 2 pi_jk d_j h_ka + 2 h_aj d_k pi_jk,
    #   coupling -1/2 h_ab S_ab to the whole stress, {C_0, C_0} = -C_i[N dM - M dN]
    sol = [-k + r for k, r in zip(kin, resp)]
    ok = ok and solves(rows, sol) and not energy_bracket_condition(sol[IDX["alpha"]], sol[IDX["beta"]])
    # the other sign of the kinetic term (alpha = 1 at beta = 1) solves the linear system and fails the
    # matter's energy-energy bracket: that bracket fixes the sign
    wrong = [k + r for k, r in zip(kin, resp)]
    ok = ok and solves(rows, wrong) and len(energy_bracket_condition(wrong[IDX["alpha"]], wrong[IDX["beta"]])) == 3
    ok = ok and sol[IDX["k1"]] == -1 and sol[IDX["k2"]] == F(1, 2) and sol[IDX["c1"]] == F(-1, 2)
    ok = ok and [sol[IDX[n]] for n in ("u1", "u2", "u3", "u4", "u5")] == [F(3, 4), F(-1, 2), -1, 1, F(-1, 4)]
    ok = ok and [sol[IDX[n]] for n in ("w1", "w2", "w3", "w4", "w5")] == [1, -2, 1, F(1, 2), F(-1, 2)]
    # one constant: the kinetic term with another coefficient, the response with another coefficient, a
    # response to the trace of the stress, or the De Witt coefficient changed, do not close
    for change in ({"k1": -2, "k2": 1}, {"c1": F(-1, 4)}, {"c1": 0, "c2": F(-1, 6)}, {"k2": F(1, 3)}):
        other = list(sol)
        for k, c in change.items():
            other[IDX[k]] = F(c)
        ok = ok and not solves(rows, other)
    # with unit lapse the forced terms generate the stored first-order equations: d(int U)/dh = -G[h], and
    # dW/dpi = -2 (pi - 1/2 id tr pi) from the kinetic term
    ok = ok and potential_gradient_is_minus_the_space_einstein_map()
    GA.check("normal form: with the redefinitions removed the solutions are alpha (kinetic) + beta (response), "
             "alpha beta = -1; at beta = 1 the kinetic term is -(<pi, pi> - 1/2 (tr pi)^2), the matter's "
             "energy responds through -1/2 <h, S>, the potential has the ten stated coefficients, and no "
             "other multiple of the kinetic term or of the response, and no response to the trace, closes", ok)
    return ok


def scalar_identity_on(H1):
    """R[h] - K(pi) + U(h) = -2 sqrt(det) e_0.G(e_0) at orders one and two on the field hb = id + eps H1,
    with the dictionary h = -2 eps H_1 + 3 eps^2 H_1 H_1, sqrt(det) = 1 - eps tr H_1."""
    G1, G2, fld, TH = einstein_orders(H1)
    C0, _, det, hc = canonical_side(TH, -1, W_POT, (-1, 2, 2), vectors=False)
    d0, d1 = part(det, 0).v, part(det, 1).v
    ok = fld is not None and d0 == 1 and d1 == -sum(H1[i][i].v for i in SPACE)
    ok = ok and all(part(hc[(i, j)], 1).v == -2 * H1[i][j].v
                    and part(hc[(i, j)], 2).v == 3 * sum(H1[i][k].v * H1[k][j].v for k in SPACE)
                    for i in SPACE for j in SPACE)
    ok = ok and part(C0, 1).v == -2 * G1[0][0].v
    return ok and part(C0, 2).v == -2 * (G2[0][0].v + d1 * G1[0][0].v) and bool(G2[0][0].v)


def check_forced_potential_is_the_time_time_component_of_the_stored_einstein_map_on_static_fields():
    premise(STRESS_ID)
    ok, count, rows = True, 0, []
    for seed in FIELD_SEEDS[:10]:
        H1 = space_field(seed, static=True)
        ok = ok and scalar_identity_on(H1)
        inv = scalar_invariants(H1)
        ok = ok and not any(inv[:4])
        rows.append(inv[4:])
        count += 1
    # on fields that do not depend on the time the two sides are combinations of the ten space invariants;
    # equality on ten fields on which these are independent fixes the ten coefficients
    ok = ok and count == 10 and frac_rank(rows) == 10
    GA.check("on ten static fields on which the ten space invariants are independent, "
             "R[h] + U(h) = -2 sqrt(det) e_0.G(e_0) through second order", ok)
    return ok


def check_forced_kinetic_term_is_the_time_time_component_of_the_stored_einstein_map():
    premise(STRESS_ID)
    ok, count, rows = True, 0, []
    for seed in FIELD_SEEDS[10:]:
        H1 = space_field(seed)
        ok = ok and scalar_identity_on(H1)
        rows.append(scalar_invariants(H1)[:4])
        count += 1
    # the ten space coefficients being fixed on static fields, equality on fields on which the four
    # invariants with time derivatives are independent fixes the remaining four
    ok = ok and count == 4 and frac_rank(rows) == 4
    GA.check("on four fields depending on the time, on which the four invariants with time derivatives are "
             "independent, R[h] - K(pi) + U(h) = -2 sqrt(det) e_0.G(e_0) through second order, with "
             "h = -2 eps H_1 + 3 eps^2 H_1 H_1", ok)
    return ok


def check_forced_vector_terms_are_the_time_space_components_of_the_stored_einstein_map():
    premise(STRESS_ID)
    ok, count = True, 0
    cov_rows = []
    for seed in FIELD_SEEDS[:5]:
        H1 = space_field(seed)
        G1, G2, fld, TH = einstein_orders(H1)
        _, Ca, det, _ = canonical_side(TH, -1, W_POT, (-1, 2, 2), scalar=False)
        ok = ok and fld is not None
        # C_a = -2 sqrt(det) hb^{-1}(e_a).G(e_0), at orders one and two; e_k.G(e_0) = -G[k][0] for space k
        for n, a in enumerate(SPACE):
            want1 = sum(part(det * TH[k][a], 0).v * G1[k][0].v for k in SPACE)
            want2 = sum(part(det * TH[k][a], 0).v * G2[k][0].v + part(det * TH[k][a], 1).v * G1[k][0].v
                        for k in SPACE)
            ok = ok and part(Ca[n], 1).v == 2 * want1 and part(Ca[n], 2).v == 2 * want2 and bool(want2)
            cov_rows.append(vector_covariants(H1, a))
            count += 1
    ok = ok and count == 15 and frac_rank(cov_rows) == 12
    GA.check("2 d_j pi_aj + V_a(h, pi) = -2 sqrt(det) hb^{-1}(e_a).G(e_0) through second order, on five fields "
             "(fifteen components) on which the twelve covariant vectors are independent", ok)
    return ok


def check_squares_of_the_first_order_curvature_drop_out_of_every_bracket():
    premise(FIRST_ORDER_ID)
    ric, mag = lin_ricci(), lin_magnetic()
    tr_ric = {(i, j): ([t for k in SP for t in ric[(k, k)]] if i == j else []) for i in SP for j in SP}
    dens = [linear_expr_density(ric, ric), linear_expr_density(tr_ric, tr_ric),
            linear_expr_density(mag, mag), linear_expr_density(ric, mag)]
    ok = all(len(d) > 0 for d in dens) and len(dens) == 4
    zero = 0
    for d in dens:
        # the flow of R[N] moves pi, the flow of (2 d pi)_a[xi] moves h; neither changes the density
        if not bracket_quad_lin(d, grad_R(P), P):
            zero += 1
        for a in SP:
            if not bracket_quad_lin(d, grad_D(Q, a), Q):
                zero += 1
    ok = ok and zero == 16
    # a control: the forced kinetic term is moved by the flow of R[N]
    ok = ok and len(bracket_quad_lin(W_T[IDX["k1"]], grad_R(P), P)) == 6
    GA.check("the four quadratic densities built from the first-order Ricci map of space and from the "
             "symmetrised curl of pi - 1/2 id tr pi are unchanged by the flows of all four first-order "
             "constraints, so they drop out of every bracket at this order", ok)
    return ok


def check_null_energy_of_the_shear_closes_along_a_generator_only_with_the_stored_constant():
    premise(R1_ID)
    f, g, h = TEST_F, TEST_G, SHEAR_DATA
    dens, brk = CELL / (8 * NEWTON), 8 * NEWTON / CELL
    ok = True
    # the stored null energy P = u[1] generates the translation along the generator: {a_k, P} = k b_k
    one = cosk(0)
    for k in (1, 2, 3, 4):
        da = null_energy_gradient(one, h, sink(k), dens) * brk / k
        db = -null_energy_gradient(one, h, cosk(k), dens) * brk / k
        ok = ok and da == k * h.d.get(("s", k), 0) and db == -k * h.d.get(("c", k), 0)
    ok = ok and null_energy(one, h, dens) == dens * sum(F(k * k, 2) * v * v for (_, k), v in h.d.items())
    # {u[f], u[g]} = u[f g' - f' g]
    lhs = mode_bracket(f, g, h, dens, brk)
    rhs = null_energy(f * g.diff() - f.diff() * g, h, dens)
    ok = ok and lhs == rhs and lhs != 0
    # a density with another constant against the same bracket does not close
    lhs2 = mode_bracket(f, g, h, 2 * dens, brk)
    ok = ok and lhs2 == 4 * lhs and lhs2 != null_energy(f * g.diff() - f.diff() * g, h, 2 * dens)
    ok = ok and h.top() == 4 and f.top() == 2 and g.top() == 3
    GA.check("on a closed generator with the stored bracket {a_k, b_k} = 8G/(s k), the null energy density of "
             "one component of the shear, u[f] = (s/8G) mean(f (dh)^2), obeys {u[f], u[g]} = u[f g' - f' g] "
             "exactly, and twice that density does not", ok)
    return ok


NORMAL_CONSTANTS = (-1, 1, 1, -1)      # alpha, beta, a, ca of the normal form, fixed by the first kind
UNEQUAL_TRIALS = tuple((c, cp, r) for c in (F(2), F(3), F(1, 2), F(-2, 3)) for cp in (0, 1, c, c * c)
                       for r in (0, F(-1, 2), -c * F(1, 2), -c * cp * F(1, 2)))
WRONG_RESPONSE = ((1, 1, F(-1, 4)), (1, 1, 0), (1, 0, F(-1, 2)), (-1, 1, F(-1, 2)))


def second_kind_closes(c, cp, r):
    return all(not lf for lf in second_kind_residuals(F(c), F(cp), F(r), *NORMAL_CONSTANTS))


def check_two_kinds_of_matter_close_only_with_one_coupling():
    premise(STRESS_ID)
    # weight c in C_0, cp in C_a, response r: equal couplings with the response of the first kind close; a
    # kind that does not enter closes; the other sign of the energy is the same kind renamed, since
    # (-E, P, -S) obeys the three relations too
    ok = second_kind_closes(1, 1, F(-1, 2)) and second_kind_closes(0, 0, 0)
    ok = ok and second_kind_closes(-1, 1, F(1, 2))
    # unequal couplings do not close, whatever the response and whatever the weight in the momentum constraints
    failed = sum(1 for t in UNEQUAL_TRIALS if not second_kind_closes(*t))
    ok = ok and failed == 64 and len(UNEQUAL_TRIALS) == 64
    # and at equal couplings the response is forced
    ok = ok and not any(second_kind_closes(*t) for t in WRONG_RESPONSE)
    GA.check("a second kind of matter entering the constraints with weight c (and cp in the momentum "
             "constraints, response r) closes only for c = cp = 1, r = -1/2, for c = cp = 0, or for the "
             "renamed kind c = -1; unequal couplings fail", ok)
    return ok


FIELD_NAMES = tuple(n for n in NAMES if n not in ("c1", "c2", "c3", "d1", "d2", "beta"))


def check_without_matter_closure_does_not_tie_the_kinetic_term_to_the_potential():
    premise(LATTICE_ID)
    # the conditions in the absence of matter: field components only, no matter unknowns
    rows = restricted(closure_system(field_only=True), list(FIELD_NAMES))
    basis, rank = nullspace(rows, len(FIELD_NAMES))
    ok = len(FIELD_NAMES) == 38 and rank == 29 and len(basis) == 9
    pos = {n: i for i, n in enumerate(FIELD_NAMES)}

    def vac(d):
        v = [F(0)] * len(FIELD_NAMES)
        for k, c in d.items():
            v[pos[k]] = F(c)
        return v

    # the kinetic term alone closes (alpha = 1, every other structure constant zero) ...
    kin = vac({"k1": 1, "k2": F(-1, 2), "alpha": 1})
    # ... and the potential with the transport terms closes alone (alpha = 0, a = 1, ca = -1)
    d = {"v1": -1, "v2": 2, "y3": 2, "a": 1, "ca": -1}
    d.update(dict(zip(("u1", "u2", "u3", "u4", "u5", "w1", "w2", "w3", "w4", "w5"), W_POT)))
    pot = vac(d)
    ok = ok and solves(rows, kin) and solves(rows, pot) and rank_of([kin, pot]) == 2
    # so C_0 = R + lambda K + mu U closes for every lambda, mu; in particular with the two unequal
    mixed = [3 * x - 5 * y for x, y in zip(kin, pot)]
    ok = ok and solves(rows, mixed)
    # with matter the same mixture is tied: at beta = 1 the full system and the energy bracket need
    # alpha = -1 with the potential at weight one
    full = closure_system()
    tied = [-k + r for k, r in zip(kinetic_direction(), response_direction())]
    loose = [2 * k + r for k, r in zip(kinetic_direction(), response_direction())]
    ok = ok and solves(full, tied) and not energy_bracket_condition(tied[IDX["alpha"]], tied[IDX["beta"]])
    ok = ok and solves(full, loose) and len(energy_bracket_condition(loose[IDX["alpha"]], loose[IDX["beta"]])) == 3
    GA.check("without matter the conditions have rank 29 in 38 constants and the kinetic term and the "
             "potential close independently, C_0 = R + lambda K + mu U for every lambda, mu; the tie between "
             "them comes from the matter's relations (alpha beta = -1 and a = beta)", ok)
    return ok
