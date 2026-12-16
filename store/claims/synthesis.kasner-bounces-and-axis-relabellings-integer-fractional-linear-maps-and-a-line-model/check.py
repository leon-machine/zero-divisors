"""Kasner bounces and axis relabellings: integer fractional linear maps, a line model. Exact checks.

S is the space of velocities of the three logarithmic scales, with the quadratic form Q(v) = -C(v) =
-(v1 v2 + v2 v3 + v3 v1), half the stored DeWitt form G: in Cl(S), v^2 = Q(v) and x y + y x = G(x, y).
Cl(S) is computed in the orthonormal frame e = (-1, 1, 1), e_+ = (0, -1, 1), e_- = (0, 1, 1) of squares
(1, 1, -1); the axes are t1 = -e + e_-, t2 = (e_- - e_+)/2, t3 = (e_- + e_+)/2.

(i)   The axes are null with t_l t_m + t_m t_l = -1; Q has signature (2, 1); the stored parametrisation is
      N(u) = -u t1 + (1 + u) t2 + u (1 + u) t3 with N(u).N(u') = -(u - u')^2 / 2.
(ii)  The stored transition law is v -> -a v a^{-1} with a = t1 - t2 - t3 followed by the normalisation; the
      exchanges of axes are the versors t_l - t_m; integer matrices; the actions on u.
(iii) Relations, the reduction modulo 2, and the action on u as integer fractional linear maps (a ball of words).
(iv)  The stored model of a line: n_0 = t2, n_inf = 2 t3, e; N(u) = X(u e); e_+ is the exchange of axes 2 and 3
      (the transported reciprocal); the epoch step is the null rotation 1 - n_inf e / 2; the era step; the Taub
      points; the six frames.
(v)   v = t2 and w = -t3 are a switch; the ring of the axes has the eight products as a basis with integer
      structure constants; the ring of the orthonormal frame has index 16 in it; the frame spans a sublattice
      of index 2 that the exchange of axes 1 and 2 does not preserve.
(vi)  Scope: with the origin at t2 and the DeWitt form the stored reciprocal acts as u -> 1/(2u) and its product
      with the point reflection has order 4; with the form 4Q and the frame t2/2, t3, -a_1/2 the whole model
      holds again (the choice is the dilation of the frame, not the factor of the form); the era lattice, its
      completion, and the integral lattices containing it.
(vii) Orbits: rational parameters reach an axis; tails of continued fractions of quadratic irrationals under the
      generators; the era maps with one and two epochs and their characteristic polynomials.
"""
from fractions import Fraction as F
from itertools import permutations, product

import GA
from GA import add, gen, mul, neg, scal, sub
from tp_premise import premise

SQ = (1, 1, -1)
E, EP, EM = gen(0), gen(1), gen(2)
T1 = add(neg(E), EM)
T2 = scal(F(1, 2), sub(EM, EP))
T3 = scal(F(1, 2), add(EM, EP))
AXES = (T1, T2, T3)
ONE = GA.sc(F(1))


def vec(x):
    return add(scal(x[0], T1), scal(x[1], T2), scal(x[2], T3))


def coords(v):
    assert all(len(k) == 1 for k in v)
    e, cp, cm = v.get((0,), F(0)), v.get((1,), F(0)), v.get((2,), F(0))
    return (-e, e - cp + cm, e + cp + cm)


def frame_coords(v):
    return (v.get((0,), F(0)), v.get((1,), F(0)), v.get((2,), F(0)))


def m(*xs):
    r = ONE
    for x in xs:
        r = mul(r, x, SQ)
    return r


def scalar_of(x):
    assert set(x.keys()) <= {()}
    return x.get((), F(0))


def Q(v):
    return scalar_of(m(v, v))


def anti(x, y):
    """x y + y x, a scalar for vectors: the stored DeWitt form G(x, y)."""
    return scalar_of(add(m(x, y), m(y, x)))


def refl(a, v):
    """The versor action of the vector a: v -> -a v a^{-1}."""
    return scal(-1 / Q(a), m(a, v, a))


def conj(r, rinv, v):
    return m(r, v, rinv)


def c_function(x):
    """The stored constraint function C on velocities."""
    return x[0] * x[1] + x[1] * x[2] + x[2] * x[0]


def dewitt(x, y):
    """The stored DeWitt form G on velocities."""
    return sum(a * b for a, b in zip(x, y)) - sum(x) * sum(y)


def sigma(v):
    return sum(coords(v))


def n_of(u):
    return vec((-u, 1 + u, u * (1 + u)))


def p_stored(u):
    d = 1 + u + u * u
    return (-u / d, (1 + u) / d, u * (1 + u) / d)


def law_stored(p, a):
    """The stored BKL transition law with bouncing axis a (0-based)."""
    d = 1 + 2 * p[a]
    return tuple((-p[i] / d) if i == a else (p[i] + 2 * p[a]) / d for i in range(3))


INF = "inf"


def param(v):
    """The parameter u of a null vector proportional to N(u); INF for the ray of t3."""
    x = coords(v)
    k = x[0] + x[1]
    if k == 0:
        assert x[0] == 0 and x[1] == 0 and x[2] != 0
        return INF
    u = -x[0] / k
    assert x == tuple(k * c for c in coords(n_of(u)))
    return u


A1, A2, A3 = vec((1, -1, -1)), vec((-1, 1, -1)), vec((-1, -1, 1))
WALLS = (A1, A2, A3)
C12, C23, C13 = vec((1, -1, 0)), vec((0, 1, -1)), vec((1, 0, -1))
C21 = neg(C12)
US = [F(3, 2), F(7, 3), F(5), F(22, 7), F(-4, 9), F(13, 4), F(1001, 999), F(-8, 3)]
UBIG = [F(13, 4), F(3, 2), F(22, 7), F(7, 3), F(5)]
XS = [(F(1), F(2), F(-3)), (F(2, 3), F(-1, 5), F(4)), (F(-7), F(1, 2), F(1, 3)), (F(1), F(1), F(1))]


def matrix_of(f):
    """Integer matrix of a linear map of S in the basis of the axes (columns are the images of the axes)."""
    cols = [coords(f(t)) for t in AXES]
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def mat_pow(a, n):
    r = ID3
    for _ in range(n):
        r = mat_mul(r, a)
    return r


def mat_sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(3)) for i in range(3))


def mat_apply(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(3)) for i in range(3))


def mat_mod2(a):
    return tuple(tuple(int(c) % 2 for c in row) for row in a)


def order(a, cap):
    r = a
    for n in range(1, cap + 1):
        if r == ID3:
            return n
        r = mat_mul(r, a)
    return None


def charpoly(a):
    """Coefficients (c2, c1, c0) of det(x - a) = x^3 + c2 x^2 + c1 x + c0."""
    tr = a[0][0] + a[1][1] + a[2][2]
    a2 = mat_mul(a, a)
    tr2 = a2[0][0] + a2[1][1] + a2[2][2]
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    return (-tr, (tr * tr - tr2) / 2, -det)


ID3 = tuple(tuple(F(int(i == j)) for j in range(3)) for i in range(3))
ZERO3 = tuple(tuple(F(0) for _ in range(3)) for _ in range(3))
M1, M2, M3 = [matrix_of(lambda v, a=a: refl(a, v)) for a in WALLS]
M12, M23, M13 = [matrix_of(lambda v, c=c: refl(c, v)) for c in (C12, C23, C13)]
GENS = {"s": M1, "b": M12, "c": M23}
# the same three generators as fractional linear maps of u, as integer 2 x 2 matrices up to sign
MOB = {"s": ((-1, 0), (0, 1)), "b": ((-1, -1), (0, 1)), "c": ((0, 1), (1, 0))}


def mob_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mob_norm(a):
    flat = [c for row in a for c in row]
    lead = next(c for c in flat if c != 0)
    return a if lead > 0 else tuple(tuple(-c for c in row) for row in a)


def mob_act(a, u):
    if u == INF:
        return INF if a[1][0] == 0 else F(a[0][0], a[1][0])
    den = a[1][0] * u + a[1][1]
    return INF if den == 0 else (a[0][0] * u + a[0][1]) / den


def ball(radius):
    """Words of length at most radius in the three generators: matrix on S -> matrix on u (up to sign)."""
    seen = {ID3: ((1, 0), (0, 1))}
    frontier = [ID3]
    clash = False
    for _ in range(radius):
        nxt = []
        for g in frontier:
            for k in "sbc":
                h = mat_mul(GENS[k], g)
                mh = mob_norm(mob_mul(MOB[k], seen[g]))
                if h in seen:
                    clash = clash or seen[h] != mh
                else:
                    seen[h] = mh
                    nxt.append(h)
        frontier = nxt
    return seen, clash


BALL, BALL_CLASH = ball(7)
BALL_SAMPLE = list(BALL.items())[::7]
MOB_US = (F(3, 2), F(-4, 9), F(5))
CAP = 60
PLANE = [vec((1, -1, 0)), vec((0, 1, -1))]
SWITCH_SAMPLES = ((F(2), F(3)), (F(-1), F(5)), (F(7), F(7)))

# (iv) the stored model of the line
N0 = T2
NINF = scal(F(2), T3)
EPLUS = neg(sub(N0, scal(F(1, 2), NINF)))


def lift(u, n0=N0, ninf=NINF, e=E):
    """The stored point embedding X(x) = n_0 + x + Q(x) n_inf / 2 at x = u e."""
    x = scal(u, e)
    return add(n0, x, scal(Q(x) / 2, ninf)) if u != 0 else n0


R_EPOCH = add(ONE, m(NINF, scal(F(-1, 2), E)))
R_EPOCH_INV = add(ONE, m(NINF, scal(F(1, 2), E)))

# (v) the switch
SV, SW = T2, neg(T3)
BASIS8 = [m(x, y) for x in (ONE, E) for y in (ONE, SV, SW, m(SV, SW))]
BLADES = GA.all_blades(3)


def in_basis8(x):
    """Coordinates of x in BASIS8 (the basis is triangular enough to solve by rank and Cramer-free elimination)."""
    rows = [[b.get(k, F(0)) for k in BLADES] for b in BASIS8]
    target = [x.get(k, F(0)) for k in BLADES]
    # solve sum_i c_i rows[i] = target by Gaussian elimination on the 8 x 8 transpose
    n = 8
    aug = [[rows[i][j] for i in range(n)] + [target[j]] for j in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [c / pv for c in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [c - f * d for c, d in zip(aug[r], aug[col])]
    return [aug[i][n] for i in range(n)]


def det_frac(rows):
    """Determinant of a square matrix of Fractions by elimination."""
    a = [list(r) for r in rows]
    n = len(a)
    d = F(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] != 0), None)
        if piv is None:
            return F(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            d = -d
        d *= a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] / a[col][col]
            if f != 0:
                a[r] = [x - f * y for x, y in zip(a[r], a[col])]
    return d


# the eight blades of the orthonormal frame e, e_+, e_-: a Z-basis of the copy of Cl_Z(2,1) it generates
FRAME_BLADES = [m(x, y, z) for x in (ONE, E) for y in (ONE, EP) for z in (ONE, EM)]

# (vi) scope: the same model written with the DeWitt form itself; the Hecke family
EPLUS_G = sub(scal(F(1, 2), T3), T2)


def scaled_model(lam, us):
    """The model of clause (iv) for the form lam Q with the frame n_0 = k t2, n_inf = (2/(lam k)) t3, e = -k a_1,
    k^2 = 1/lam (lam a rational square). Returns (Q'(e), n_0 .' n_inf, all X(ue) = k N(u), the vector e_+ in axis
    coordinates, its action on N(u) as a list of parameters)."""
    k = next(F(1, j) for j in range(1, 20) if F(1, j * j) == 1 / lam)
    sq = tuple(lam * s for s in SQ)
    n0, ninf, e = scal(k, T2), scal(2 / (lam * k), T3), scal(-k, A1)

    def mm(x, y):
        return mul(x, y, sq)

    def qq(x):
        return mm(x, x).get((), F(0))

    def dd(x, y):
        return add(mm(x, y), mm(y, x)).get((), F(0)) / 2
    same = all(GA.eq(add(n0, scal(u, e), scal(qq(scal(u, e)) / 2, ninf)), scal(k, n_of(u))) for u in us)
    eplus = neg(sub(n0, scal(F(1, 2), ninf)))
    acts = [param(scal(-1 / qq(eplus), mm(mm(eplus, n_of(u)), eplus))) for u in us]
    return qq(e), dd(n0, ninf), same, coords(eplus), acts


def hecke_cos2(q):
    """In the conformal space of a line with Q(e) = q: (b . e_+)^2 / (Q(b) Q(e_+)) for the point reflection b."""
    sq = (q, 1, -1)
    e, ep, em = gen(0), gen(1), gen(2)
    ninf = add(em, ep)
    b = sub(e, scal(F(q, 2), ninf))

    def mm(x, y):
        return mul(x, y, sq)
    qb = mm(b, b).get((), F(0))
    qe = mm(ep, ep).get((), F(0))
    bd = add(mm(b, ep), mm(ep, b)).get((), F(0)) / 2
    return bd * bd / (qb * qe), qb


def gram_era(x, y, z):
    """DeWitt Gram matrix of a_1, c_21 and a third vector v with G(v, a_1) = x, G(v, c_21) = y, G(v, v) = z."""
    return [[F(2), F(-2), F(x)], [F(-2), F(2), F(y)], [F(x), F(y), F(z)]]


def det3(g):
    return (g[0][0] * (g[1][1] * g[2][2] - g[1][2] * g[2][1]) - g[0][1] * (g[1][0] * g[2][2] - g[1][2] * g[2][0])
            + g[0][2] * (g[1][0] * g[2][1] - g[1][1] * g[2][0]))


def era_classes(k, window, reach):
    """Classes of (x, y, z), x + y = k, under v -> v + m a_1 + n c_21, by the invariants reached in a window."""
    classes = set()
    for x in range(-window, window + 1):
        for z in range(-window, window + 1):
            y = k - x
            best = None
            for mm_ in range(-reach, reach + 1):
                for nn in range(-reach, reach + 1):
                    x2 = x + 2 * mm_ - 2 * nn
                    z2 = z + 2 * mm_ * x + 2 * nn * y + 2 * (mm_ - nn) ** 2
                    key = (abs(x2), abs(z2), x2, z2)
                    best = key if best is None or key < best else best
            classes.add(best)
    return classes


# (vii) orbits
def labelled_orbit(u):
    """Bounces of the labelled epoch N(u) until no weight is negative: the list of bouncing axes and the end."""
    v = n_of(u)
    axes = []
    while True:
        x = coords(v)
        s = sum(x)
        p = [c / s for c in x]
        neg_axes = [i for i in range(3) if p[i] < 0]
        if not neg_axes:
            return axes, tuple(p)
        assert len(neg_axes) == 1
        axes.append(neg_axes[0] + 1)
        v = refl(WALLS[neg_axes[0]], v)


def isqrt(n):
    r = 0
    step = 1
    while step * step <= n:
        step *= 2
    while step:
        if (r + step) * (r + step) <= n:
            r += step
        step //= 2
    return r


def floor_quad(p, d, q):
    """Floor of (p + sqrt d) / q for integers p, d > 0 not a square, q != 0."""
    if q < 0:
        # (p + sqrt d)/q = (-p - sqrt d)/(-q)
        n = -p - isqrt(d) - 1
        return n // (-q)
    return (p + isqrt(d)) // q


def cf_quad(p, d, q, count):
    """The first partial quotients of (p + sqrt d)/q, exact; requires q | d - p^2 (arranged by scaling)."""
    if (d - p * p) % q != 0:
        p, d, q = p * abs(q), d * q * q, q * abs(q)
    out = []
    for _ in range(count):
        a = floor_quad(p, d, q)
        out.append(a)
        p = a * q - p
        q = (d - p * p) // q
    return out


def tail_period(seq, period):
    """True if the sequence ends, over its last three periods, in repetitions of a rotation of the period."""
    n = len(period)
    tail = seq[-3 * n:]
    return any(tail == (list(period[r:]) + list(period[:r])) * 3 for r in range(n))


QUADS = {"golden": (1, 5, 2, (1,)), "silver": (1, 2, 1, (2,)), "root7": (0, 7, 1, (1, 1, 1, 4)),
         "root13": (3, 13, 2, (3,)), "mixed": (5, 19, 3, (2, 1, 3, 1, 2, 8))}
ERA1 = mat_mul(M23, mat_mul(M12, M1))
ERA2 = mat_mul(M23, mat_pow(mat_mul(M12, M1), 2))


def check_axes_are_null_and_the_kasner_circle_is_the_null_cone():
    premise("synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue")
    premise("synthesis.bkl-bounces-no-framewise-invariant")
    ok = all(Q(t) == 0 for t in AXES)
    ok = ok and all(anti(AXES[i], AXES[j]) == -1 for i in range(3) for j in range(3) if i != j)
    gram = [[anti(s, t) / 2 for t in AXES] for s in AXES]
    ok = ok and GA.congruence_signature(gram) == (2, 1, 0)
    # Q = -C = G/2 in the coordinates of the axes
    ok = ok and all(Q(vec(x)) == -c_function(x) and 2 * Q(vec(x)) == dewitt(x, x) for x in XS)
    ok = ok and all(anti(vec(x), vec(y)) == dewitt(x, y) for x in XS for y in XS)
    # on the plane of zero sum Q is positive definite, so a nonzero null vector has nonzero sum
    ok = ok and GA.congruence_signature([[anti(s, t) / 2 for t in PLANE] for s in PLANE]) == (2, 0, 0)
    # the stored parametrisation
    ok = ok and all(Q(n_of(u)) == 0 for u in US)
    ok = ok and all(anti(n_of(u), n_of(w)) == -(u - w) ** 2 for u in US for w in US)
    ok = ok and all(tuple(c / sigma(n_of(u)) for c in coords(n_of(u))) == p_stored(u) for u in US)
    ok = ok and p_stored(F(2)) == (F(-2, 7), F(3, 7), F(6, 7))
    ok = ok and GA.eq(n_of(F(0)), T2) and GA.eq(n_of(F(-1)), T1)
    ok = ok and all(coords(sub(n_of(u), add(T2, scal(u, E), scal(u * u, T3)))) == (0, 0, 0) for u in US)
    GA.check("(i) the axes are null with t_l t_m + t_m t_l = -1, signature (2, 1), Q = -C = G/2, positive on the "
             "plane of zero sum; N(u) is null, N(u).N(u') = -(u - u')^2/2, N(0) = t2, N(-1) = t1, "
             "N(u) = t2 + u e + u^2 t3, and N(2) normalises to (-2/7, 3/7, 6/7)", ok)
    return ok


def check_bounce_law_and_exchanges_are_integer_versors():
    premise("synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue")
    premise("synthesis.bkl-bounces-no-framewise-invariant")
    ok = all(Q(a) == 1 for a in WALLS) and all(Q(c) == 1 for c in (C12, C23, C13))
    ok = ok and anti(A1, C12) == 2 and anti(A1, C23) == 0 and anti(C12, C23) == -1
    # the stored law is the versor action of a_l followed by the normalisation
    for u in UBIG:
        p = p_stored(u)
        img = coords(refl(A1, vec(p)))
        s = sum(img)
        ok = ok and p[0] < 0 and s == 1 + 2 * p[0] and tuple(c / s for c in img) == law_stored(p, 0)
    q = law_stored(p_stored(F(13, 4)), 0)
    ok = ok and q[0] == F(52, 133)
    for a in range(3):
        for x in XS:
            img = coords(refl(WALLS[a], vec(x)))
            ok = ok and img == tuple((-x[i]) if i == a else x[i] + 2 * x[a] for i in range(3))
    # integer matrices (columns are the images of the axes)
    ok = ok and M1 == ((-1, 0, 0), (2, 1, 0), (2, 0, 1))
    ok = ok and M12 == ((0, 1, 0), (1, 0, 0), (0, 0, 1)) and M23 == ((1, 0, 0), (0, 0, 1), (0, 1, 0))
    ok = ok and coords(refl(A1, T1)) == (-1, 2, 2)
    # the actions on the stored parameter
    for u in US:
        v = n_of(u)
        ok = ok and param(refl(A1, v)) == -u and param(refl(C12, v)) == -1 - u and param(refl(C23, v)) == 1 / u
        ok = ok and param(refl(A2, v)) == -u - 2 and param(refl(A3, v)) == -u / (1 + 2 * u)
        ok = ok and param(refl(C13, v)) == -u / (1 + u)
        ok = ok and param(refl(C12, refl(A1, v))) == u - 1
        ok = ok and param(refl(C23, refl(C12, refl(A1, v)))) == 1 / (u - 1)
    ok = ok and M2 == mat_mul(M12, mat_mul(M1, M12)) and M3 == mat_mul(M13, mat_mul(M1, M13))
    GA.check("(ii) Q(a_l) = Q(c_lm) = 1; the stored law is v -> -a_l v a_l^{-1} then the normalisation (p_1' = 52/133 "
             "at u = 13/4); integer matrices; u -> -u, -1-u, 1/u, -u-2, -u/(1+2u); epoch u - 1, era 1/(u - 1)", ok)
    return ok


def check_relations_reduction_modulo_two_and_integer_fractional_linear_maps():
    premise("synthesis.bkl-bounces-no-framewise-invariant")
    ok = all(mat_mul(g, g) == ID3 for g in (M1, M2, M3, M12, M23, M13))
    ok = ok and order(mat_mul(M12, M23), CAP) == 3 and order(mat_mul(M1, M23), CAP) == 2
    # two walls: a unipotent element with one Jordan block, of infinite order, fixing the third axis
    par = mat_mul(M1, M2)
    nil = mat_sub(par, ID3)
    ok = ok and mat_mul(nil, nil) != ZERO3 and mat_mul(nil, mat_mul(nil, nil)) == ZERO3 and order(par, CAP) is None
    ok = ok and mat_apply(par, (0, 0, 1)) == (0, 0, 1) and mat_pow(par, 5)[2] == (90, 110, 1)
    tr = mat_mul(M12, M1)
    nil = mat_sub(tr, ID3)
    ok = ok and order(tr, CAP) is None and mat_mul(nil, nil) != ZERO3 and mat_mul(nil, mat_mul(nil, nil)) == ZERO3
    # modulo 2 the walls act trivially and the six permutations of the axes act faithfully
    ok = ok and all(mat_mod2(g) == mat_mod2(ID3) for g in (M1, M2, M3))
    perms = {mat_mod2(matrix_of(lambda v, s=s: vec(tuple(coords(v)[s[i]] for i in range(3)))))
             for s in permutations(range(3))}
    ok = ok and len(perms) == 6
    ok = ok and det3([coords(a) for a in WALLS]) == -4 and all(c % 2 == 1 for a in WALLS for c in coords(a))
    # a ball of words: the action on S determines and is determined by the fractional linear map
    ok = ok and not BALL_CLASH and len(BALL) == 74 and len(set(BALL.values())) == 74
    small = {mob_norm(((a, b), (c, d))) for a, b, c, d in product((-1, 0, 1), repeat=4) if a * d - b * c in (1, -1)}
    ok = ok and len(small) == 20 and small <= set(BALL.values())
    for g, mb in BALL_SAMPLE:
        for u in MOB_US:
            w = mob_act(mb, u)
            ok = ok and w != INF and param(vec(mat_apply(g, coords(n_of(u))))) == w
    GA.check("(iii) relations s^2 = 1, (c_12 c_23)^3 = 1, (s_1 c_23)^2 = 1; s_1 s_2 and c_12 s_1 unipotent of "
             "infinite order; walls trivial and permutations faithful modulo 2, wall vectors of index 4; 74 elements in the ball of "
             "radius 7, each one integer fractional linear map, the 20 with entries in {-1, 0, 1} included", ok)
    return ok


def check_stored_model_of_a_line_and_the_era_map():
    premise("transport.totality")
    premise("transport.group-null-rotations")
    premise("transport.descent-read-out-map")
    premise("synthesis.bkl-bounces-no-framewise-invariant")
    ok = Q(N0) == 0 and Q(NINF) == 0 and anti(N0, NINF) == -2 and Q(E) == 1
    ok = ok and anti(E, N0) == 0 and anti(E, NINF) == 0 and GA.eq(E, neg(A1))
    ok = ok and all(GA.eq(lift(u), n_of(u)) for u in US + [F(0)])
    # the stored e_+ is the exchange of axes 2 and 3
    ok = ok and GA.eq(EPLUS, EP) and GA.eq(EPLUS, neg(C23)) and Q(EPLUS) == 1
    ok = ok and GA.eq(m(EPLUS, N0, EPLUS), scal(F(-1, 2), NINF)) and GA.eq(m(EPLUS, NINF, EPLUS), scal(-2, N0))
    ok = ok and GA.eq(m(EPLUS, E, EPLUS), neg(E))
    for u in US:
        x = scal(u, E)
        img = m(EPLUS, lift(u), EPLUS)
        ok = ok and GA.eq(img, neg(add(scal(Q(x), N0), x, scal(F(1, 2), NINF))))
        ok = ok and GA.eq(img, scal(-Q(x), lift(1 / u))) and param(img) == 1 / u
    # the epoch step is the stored null rotation R_x = 1 + v x with v = n_inf and x = -e/2
    ok = ok and GA.eq(m(R_EPOCH, R_EPOCH_INV), ONE) and GA.eq(m(C21, A1), neg(R_EPOCH))
    ok = ok and GA.eq(C21, sub(E, scal(F(1, 2), NINF))) and param(refl(C12, lift(F(-1, 2)))) == F(-1, 2)
    ok = ok and GA.eq(conj(R_EPOCH, R_EPOCH_INV, NINF), NINF)
    ok = ok and GA.eq(m(R_EPOCH, R_EPOCH, R_EPOCH), add(ONE, m(NINF, scal(F(-3, 2), E))))
    for u in US:
        ok = ok and GA.eq(conj(R_EPOCH, R_EPOCH_INV, lift(u)), lift(u - 1))
        era = m(EPLUS, conj(R_EPOCH, R_EPOCH_INV, lift(u)), EPLUS)
        ok = ok and param(era) == 1 / (u - 1)
    # the rational orbit: u = 1 is carried to the origin, and the reciprocal sends the origin to the ideal point
    at_origin = conj(R_EPOCH, R_EPOCH_INV, lift(F(1)))
    ok = ok and GA.eq(at_origin, N0) and coords(lift(F(1))) == (-1, 2, 2)
    ideal = m(EPLUS, at_origin, EPLUS)
    ok = ok and GA.eq(ideal, scal(F(-1, 2), NINF)) and param(ideal) == INF and coords(ideal) == (0, 0, -1)
    # the fixed points of the reciprocal: Schwarzschild's exponents and the third Taub point
    ok = ok and GA.eq(refl(EPLUS, lift(F(1))), lift(F(1))) and GA.eq(refl(EPLUS, T1), T1)
    ok = ok and GA.eq(lift(F(-1)), T1)
    # the six frames: an ordered pair of axes as origin and point at infinity
    frames = 0
    for l_, m_, n_ in permutations(range(3)):
        n0, ninf, e = AXES[l_], scal(F(2), AXES[m_]), neg(WALLS[n_])
        good = Q(e) == 1 and anti(n0, ninf) == -2 and anti(e, n0) == 0 and anti(e, ninf) == 0
        for u in US:
            x = coords(lift(u, n0, ninf, e))
            good = good and (x[n_], x[l_], x[m_]) == coords(n_of(u))
        frames += 1 if good else 0
    ok = ok and frames == 6
    GA.check("(iv) n_0 = t2, n_inf = 2 t3, e = -a_1: N(u) = X(u e); e_+ = t3 - t2 is the exchange of axes 2 and 3 "
             "and acts as u -> 1/u; the epoch step is 1 - n_inf e/2 = -c_21 a_1; the era step; u = 1 goes to the "
             "origin t2 and then to the ideal point; fixed points N(1) = (-1, 2, 2) and t1; six frames", ok)
    return ok


def check_two_axes_are_a_switch_and_the_frame_lattice_is_not_preserved():
    premise("synthesis.set-and-clear-of-a-bit-generate-the-hyperbolic-plane")
    premise("synthesis.integer-clifford-algebras-contain-no-switch")
    ok = GA.is_zero(m(SV, SV)) and GA.is_zero(m(SW, SW)) and GA.eq(add(m(SV, SW), m(SW, SV)), ONE)
    ok = ok and GA.eq(m(E, E), ONE) and GA.anticommutes(E, SV, SQ) and GA.anticommutes(E, SW, SQ)
    ok = ok and GA.eq(T1, add(neg(E), SV, neg(SW))) and GA.eq(EP, neg(add(SV, SW))) and GA.eq(EM, sub(SV, SW))
    for al, be in SWITCH_SAMPLES:
        x = add(scal(al, SV), scal(be, SW))
        ok = ok and GA.eq(m(x, x), GA.sc(al * be))
    # the eight products are a basis of Cl(S), with integer structure constants
    ok = ok and GA.rank_of_vectors([[b.get(k, F(0)) for k in BLADES] for b in BASIS8]) == 8
    integral = sum(1 for x in BASIS8 for y in BASIS8 if all(c.denominator == 1 for c in in_basis8(m(x, y))))
    ok = ok and integral == 64
    ok = ok and in_basis8(m(SW, SV)) == [1, 0, 0, -1, 0, 0, 0, 0]
    # the ring of the orthonormal frame, a copy of Cl_Z(2,1), lies in the ring of the axes with index 16
    sub_rows = [in_basis8(x) for x in FRAME_BLADES]
    ok = ok and all(c.denominator == 1 for row in sub_rows for c in row) and abs(det_frac(sub_rows)) == 16
    # the orthonormal frame spans a sublattice of index 2, not preserved by the exchange of axes 1 and 2
    frame = [coords(x) for x in (E, EP, EM)]
    ok = ok and det3(frame) == 2
    ok = ok and frame_coords(refl(C12, EP)) == (1, F(1, 2), F(-1, 2))
    ok = ok and all(c.denominator == 1 for g in (A1, C23) for x in (E, EP, EM) for c in frame_coords(refl(g, x)))
    GA.check("(v) v = t2, w = -t3: v^2 = w^2 = 0, v w + w v = 1, (alpha v + beta w)^2 = alpha beta; e^2 = 1 "
             "anticommutes with both; t1 = -e + v - w; the eight products are a basis with integer structure "
             "constants; the ring of the orthonormal frame has index 16; the frame lattice has index 2 and c_12 "
             "sends e_+ to e + e_+/2 - e_-/2", ok)
    return ok


def check_scope_the_scale_and_the_era_lattice():
    premise("conformal.minimal-nondegenerate-completion")
    premise("transport.totality")
    # (a) with the DeWitt form itself: n_inf = t3, Q'(e) = 2, and the stored e_+ is t3/2 - t2
    ok = anti(T2, T3) == -1 and anti(E, E) == 2 and anti(EPLUS_G, EPLUS_G) == 1
    for u in US:
        ok = ok and GA.eq(add(T2, scal(u, E), scal(anti(scal(u, E), scal(u, E)) / 2, T3)), n_of(u))
        ok = ok and param(refl(EPLUS_G, n_of(u))) == 1 / (2 * u)
    ok = ok and coords(EPLUS_G) == (0, -1, F(1, 2))
    mg = matrix_of(lambda v: refl(EPLUS_G, v))
    ok = ok and order(mat_mul(M12, mg), CAP) == 4 and order(mat_mul(M12, M23), CAP) == 3
    ok = ok and mat_apply(mg, (1, 0, 0)) == (1, 1, F(-1, 2))
    ok = ok and [hecke_cos2(q) for q in (1, 2, 3)] == [(F(1, 4), 1), (F(1, 2), 2), (F(3, 4), 3)]
    # the form 4Q = 2G with the frame t2/2, t3, -a_1/2: the model of (iv) again, reciprocal u -> 1/u
    qe, dot, same, ep4, acts = scaled_model(F(4), US)
    ok = ok and qe == 1 and dot == -1 and same and ep4 == (0, F(-1, 2), F(1, 2)) and acts == [1 / u for u in US]
    qe, dot, same, ep1, acts = scaled_model(F(1), US)
    ok = ok and qe == 1 and dot == -1 and same and ep1 == (0, -1, 1) and acts == [1 / u for u in US]
    # (b) the era lattice Z a_1 + Z c_21
    era = [A1, C21]
    gram2 = [[anti(s, t) / 2 for t in era] for s in era]
    ok = ok and gram2 == [[1, -1], [-1, 1]] and GA.congruence_signature(gram2) == (1, 0, 1)
    ok = ok and GA.eq(add(A1, C21), neg(T3))
    gram3 = [[anti(s, t) / 2 for t in AXES] for s in AXES]
    ok = ok and GA.congruence_signature(gram3) == (2, 1, 0) and GA.mat_rank(gram3) == 3
    # an isometry fixing a_1 and c_21 sends t2 to t2 + s t3 with Q unchanged: Q(t2 + s t3) = -s
    ok = ok and all(Q(add(T2, scal(s, T3))) == -s for s in (F(1), F(-2), F(1, 3)))
    ok = ok and anti(T2, A1) == 0 and anti(T2, C21) == 1 and anti(T3, A1) == 0 and anti(T3, C21) == 0
    # integral lattices A + Z v: determinant -2 k^2, and exactly four classes at k = 1
    ok = ok and all(det3(gram_era(x, y, z)) == -2 * (x + y) ** 2
                    for x, y, z in product(range(-3, 4), repeat=3))
    ok = ok and det3(gram_era(0, 1, 2)) == -2 and det3(gram_era(1, 1, 0)) == -8
    ok = ok and era_classes(1, 4, 9) == {(0, 0, 0, 0), (0, 1, 0, -1), (1, 0, -1, 0), (1, 1, -1, -1)}
    c32 = neg(C23)
    ok = ok and (anti(c32, A1), anti(c32, C21), anti(c32, c32)) == (0, -1, 2)
    ok = ok and (anti(EPLUS_G, A1), anti(EPLUS_G, C21), anti(EPLUS_G, EPLUS_G)) == (0, -1, 1)
    d = sub(A1, C21)
    ok = ok and Q(d) == 4 and GA.eq(refl(d, A1), C21) and GA.eq(refl(d, C21), A1)
    GA.check("(vi) with the origin at t2 and the DeWitt form the stored e_+ is t3/2 - t2, acts as u -> 1/(2u), is "
             "not in the lattice, and its product with c_12 has order 4 (3 for c_23); cos^2 = q/4; with the form 4Q "
             "and the frame t2/2, t3, -a_1/2 the model holds again with e_+ = (t3 - t2)/2 acting as u -> 1/u; the era lattice has Gram "
             "[[1,-1],[-1,1]], radical t3, completion of signature (2, 1); determinant -2 k^2; four classes "
             "at k = 1, c_32 in the even class (0, -1, 2) and the DeWitt e_+ in the odd class (0, -1, 1)", ok)
    return ok


def check_orbits_tails_and_era_maps():
    premise("synthesis.bkl-bounces-no-framewise-invariant")
    # rational labelled orbits end on an axis; 22/7 = [3; 7] and 13/4 = [3; 4]
    axes, end = labelled_orbit(F(22, 7))
    ok = len(axes) == 10 and axes == [1, 2, 1, 2, 3, 2, 3, 2, 3, 2] and end == (0, 1, 0)
    axes, end = labelled_orbit(F(13, 4))
    ok = ok and axes == [1, 2, 1, 2, 3, 2, 3] and end == (0, 0, 1)
    # tails: the generators u -> u + 1, -u, 1/u keep the period of a quadratic irrational
    for name, (p, d, q, period) in QUADS.items():
        n = 6 * len(period) + 12
        ok = ok and tail_period(cf_quad(p, d, q, n), period)
        ok = ok and tail_period(cf_quad(p + q, d, q, n), period)
        ok = ok and tail_period(cf_quad(p, d, -q, n), period)
        ok = ok and tail_period(cf_quad(-p * q, d * q * q, p * p - d, n), period)
        ok = ok and tail_period(cf_quad(p + q, d, -q, n), period)
    ok = ok and cf_quad(0, 7, 1, 9) == [2, 1, 1, 1, 4, 1, 1, 1, 4] and cf_quad(1, 2, 1, 4) == [2, 2, 2, 2]
    ok = ok and cf_quad(0, 7, -1, 6) == [-3, 2, 1, 4, 1, 1]
    # the era maps with one and two epochs
    ok = ok and ERA1 == ((2, 1, 0), (2, 0, 1), (-1, 0, 0)) and charpoly(ERA1) == (-2, -2, 1)
    ok = ok and charpoly(ERA2) == (-5, -5, 1) and charpoly(mat_mul(ERA2, ERA2)) == (-35, 35, -1)
    for u in US:
        x = coords(n_of(u))
        ok = ok and mat_apply(ERA1, x) == tuple((u - 1) ** 2 * c for c in coords(n_of(1 / (u - 1))))
        ok = ok and mat_apply(ERA2, x) == tuple((u - 2) ** 2 * c for c in coords(n_of(1 / (u - 2))))
    ok = ok and order(ERA1, CAP) is None and order(ERA2, CAP) is None
    GA.check("(vii) 22/7 reaches an axis after 10 bounces and 13/4 after 7; the periods (1), (2), (1,1,1,4), (3), "
             "(2,1,3,1,2,8) survive u + 1, -u, 1/u, -1 - u; the era maps with one and two epochs have "
             "characteristic polynomials (x + 1)(x^2 - 3x + 1) and (x + 1)(x^2 - 6x + 1)", ok)
    return ok
