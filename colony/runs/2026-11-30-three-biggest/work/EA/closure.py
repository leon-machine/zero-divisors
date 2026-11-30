"""Scratch engine for the closure computation (attacker EA). Exact arithmetic (Fractions) throughout.

Local functionals on space R^3 of the fields h_ij, pi_ij (symmetric) and the matter densities
E (energy), P_i (momentum), S_ij (stress), smeared with test functions.  A test function N is taken as a formal
exponential with momentum p (d_i N = p_i N), M with momentum q, and the one remaining field then has momentum
k = -p - q: a local functional linear in the fields and bilinear in two test functions is a polynomial in
(p, q) for each field component, and equality modulo total derivatives is equality of polynomials.

Bracket: {h_ij(x), pi_kl(y)} = gamma * (1/2)(d_ik d_jl + d_il d_jk) delta(x - y); gamma is kept as an overall
factor of every gravitational bracket and is set to 1 here (unknown coefficients are then gamma * coefficient).
"""
from fractions import Fraction as F
from itertools import product

NV = 6  # p0 p1 p2 q0 q1 q2


class Poly(object):
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {} if d is None else {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c):
        return Poly({(0,) * NV: F(c)})

    @staticmethod
    def var(i):
        e = [0] * NV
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

    def __rsub__(self, o):
        return (-self) + o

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

    def __repr__(self):
        return "Poly(%r)" % (self.d,)


ZERO = Poly()
ONE = Poly.const(1)
P = [Poly.var(i) for i in range(3)]
Q = [Poly.var(3 + i) for i in range(3)]
K = [-(P[i] + Q[i]) for i in range(3)]


def dot(a, b):
    r = ZERO
    for i in range(3):
        r = r + a[i] * b[i]
    return r


def eps(i, j, k):
    return ((i - j) * (j - k) * (k - i)) // 2


def key(t, i, j):
    return (t, min(i, j), max(i, j))


def mono(vec, idx):
    r = ONE
    for a in idx:
        r = r * vec[a]
    return r


# ------------------------------------------------------------------------------------------------
# linear functionals:  dict comp -> Poly   (comp = ('h',i,j) i<=j, ('pi',i,j), ('E',), ('P',i), ('S',i,j))
# ------------------------------------------------------------------------------------------------

def lf_add(*xs):
    r = {}
    for x in xs:
        for k, v in x.items():
            r[k] = r.get(k, ZERO) + v
    return {k: v for k, v in r.items() if not v.is_zero()}


def lf_scal(c, x):
    return {k: v * c for k, v in x.items()}


def lf_zero(x):
    return all(v.is_zero() for v in x.values())


# ------------------------------------------------------------------------------------------------
# quadratic densities: list of terms (coef, (typeA, i, j), alpha, (typeB, k, l), beta), density smeared with
# a test function; the two fields are differentiated along the index tuples alpha, beta.
# ------------------------------------------------------------------------------------------------

def d_quad(terms, var_h, var_pi, mom):
    """Derivative of the smeared quadratic functional along the variation (dh, dpi) = (var_h, var_pi) e^{mom.x}
    (3x3 arrays of Poly, or None); the remaining field has momentum K.  Returns a linear functional."""
    out = {}
    var = {"h": var_h, "pi": var_pi}
    for (c, A, al, B, be) in terms:
        tA, i, j = A
        tB, k, l = B
        if var[tA] is not None:
            coef = var[tA][i][j] * mono(mom, al) * mono(K, be) * c
            kk = key(tB, k, l)
            out[kk] = out.get(kk, ZERO) + coef
        if var[tB] is not None:
            coef = var[tB][k][l] * mono(mom, be) * mono(K, al) * c
            kk = key(tA, i, j)
            out[kk] = out.get(kk, ZERO) + coef
    return {k: v for k, v in out.items() if not v.is_zero()}


def ham_vf(grad_h, grad_pi):
    """Hamiltonian vector field of a linear functional G with gradients (dG/dh, dG/dpi): dh = dG/dpi,
    dpi = -dG/dh (gamma = 1)."""
    vh = None if grad_pi is None else grad_pi
    vp = None if grad_h is None else [[-grad_h[i][j] for j in range(3)] for i in range(3)]
    return vh, vp


# gradients of the first-order constraints, test function of momentum m (a list of 3 Polys)

def grad_R(m):
    """R_lin[N] = int N (d_i d_j h_ij - lap h):  dR/dh_ij = m_i m_j - delta_ij m.m ; no pi-gradient."""
    mm = dot(m, m)
    g = [[m[i] * m[j] - (mm if i == j else ZERO) for j in range(3)] for i in range(3)]
    return g, None


def grad_D(m, a):
    """(2 d_j pi_ij)[xi], xi = e_a e^{m.x}: d/dpi_ij = -(m_j xi_i + m_i xi_j)."""
    g = [[ZERO for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            v = ZERO
            if i == a:
                v = v - m[j]
            if j == a:
                v = v - m[i]
            g[i][j] = v
    return None, g


def bracket_quad_lin(terms, grad, mom):
    """{Quad[M], Lin[N]} with N of momentum mom, M of the other momentum: D Quad . X_Lin."""
    vh, vp = ham_vf(*grad)
    return d_quad(terms, vh, vp, mom)


def swap_pq(lf):
    """exchange the roles of p and q in a linear functional (same remaining field)."""
    out = {}
    for k, v in lf.items():
        out[k] = Poly({(e[3], e[4], e[5], e[0], e[1], e[2]): c for e, c in v.d.items()})
    return out


# ------------------------------------------------------------------------------------------------
# builders of ansatz densities by index patterns
# ------------------------------------------------------------------------------------------------

def build(pattern, free=None):
    """pattern: (factorA, factorB, eps_idx or None); factor = (type, 'ij', 'kl..') with index letters; repeated
    letters are summed over 0..2; letters in `free` (dict letter -> value) are fixed.  A factor type 'tr' + t
    means the trace: (type, None, derivs).  Returns the list of terms."""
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
    # traces: introduce private summed letters
    tr_letters = []
    facs = []
    for n, f in enumerate((fa, fb)):
        if f[1] is None:
            L = "T%d" % n
            tr_letters.append(L)
            facs.append((f[0], (L, L), f[2]))
        else:
            facs.append((f[0], tuple(f[1]), f[2]))
    allL = letters + tr_letters
    acc = {}
    for vals in product(range(3), repeat=len(allL)):
        env = dict(free)
        env.update(zip(allL, vals))
        c = F(1)
        if ep:
            c = c * eps(env[ep[0]], env[ep[1]], env[ep[2]])
            if c == 0:
                continue
        (tA, iA, dA), (tB, iB, dB) = facs
        A = (tA, env[iA[0]], env[iA[1]])
        B = (tB, env[iB[0]], env[iB[1]])
        al = tuple(sorted(env[x] for x in dA))
        be = tuple(sorted(env[x] for x in dB))
        kk = (key(*A), al, key(*B), be)
        acc[kk] = acc.get(kk, 0) + c
    return [(c, A, al, B, be) for (A, al, B, be), c in acc.items() if c != 0]


# ------------------------------------------------------------------------------------------------
# exact linear algebra
# ------------------------------------------------------------------------------------------------

def nullspace(rows, ncols):
    """rows: list of dict col -> Fraction.  Returns a basis of the null space (lists of Fractions)."""
    M = [[F(0)] * ncols for _ in rows]
    for r, row in enumerate(rows):
        for c, v in row.items():
            M[r][c] = F(v)
    piv = []
    r = 0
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
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis, piv
