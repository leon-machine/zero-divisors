"""synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon: exact checks.

Numbers of the field theory are read in span{1, I4}, I4 = g0 g1 g2 g3 of Cl(1,3) (signature +,-,-,-), held as GA
multivectors with a scalar and a pseudoscalar part. Tower modes (planes e = gen(2j), f = gen(2j+1), Q(e) = 1,
Q(f) = -1, a*_j = (e + f)/2, a_j = (e - f)/2) carry the fermion windows; on m planes the scalar part is the
normalised trace, so a state with density element rho is omega(X) = 2^m <rho X>_0.
(1)  Schwinger cocycle on the circle band: for trigonometric polynomials f, g (real: f_{-n} = conj f_n) and the
     sea P_- = span{e_k : k < 0} of P = I4 d/du (e_k = e^{-I4 k u}/sqrt(2 pi)), Tr(P_- M_f P_+ M_g P_-) minus the
     same with f, g exchanged equals (I4/2pi) int_0^{2pi} f g' du, the integral computed as the zero mode of the
     product f g'; antisymmetric; blind to the zero modes of f and g.
(2)  The same cocycle for a sea changed by a finite-rank projection that is not diagonal (a rotated pair of
     levels): unchanged, so the Schwinger term does not depend on the reference state within that class; the
     normal-ordering constant does change (the expectation of the density of a level changes).
(3)  Cycle identity: for n = 3..6 distinct points z_k of span{1, I4}, the sum over the (n-1)! cyclic
     permutations of prod_k 1/(z_k - z_sigma(k)) is 0; for n = 2 it is -(z_1 - z_2)^{-2}; the kernel
     -(1/4 pi^2) z^{-2} has weight 2 under z -> lambda z (boost weight 1 per current).
(4)  Connected correlators of bilinears in a quasi-free state are minus the cycle sums of the contractions:
     three tower modes, the pure gauge-invariant quasi-free state filling one rotated mode b = sum_j O_0j a_j
     (O rational orthogonal), bilinears a*_i a_j; the second, third and fourth cumulants equal
     -sum_cycles prod C(k, sigma(k)), C(k, l) = <a_{j_k} a*_{i_l}> for k < l and -<a*_{i_l} a_{j_k}> for k > l.
(5)  The channel boson: from [u_n, pi_m] = I4 delta_{n+m,0}/(2 pi) on the circle, the left mover d_v u_L =
     (pi + u')/2 has [(d u_L)_n, (d u_L)_m] = n delta_{n+m,0}/(4 pi); with j_b = pi^{-1/2} d_v u_L this is
     n/(4 pi^2), equal to [j_n, j_{-n}] = n/(4 pi^2) for j_n = rho_n/(2 pi) of the fermion; the null energy
     int (d u_L)^2 dv is 1/2 sum rho_{-n} rho_n (Sugawara coefficient 1/2, pi cancelling); exact in powers of pi.
(6)  Orthonormal combinations of generator densities: two generators, four levels each, the window filled sea
     (two lowest levels of each generator filled); J_a = sum_g c_ag rho^g_1 with c = [[3/5, 4/5], [-4/5, 3/5]]
     have [J_a, J_b*] acting as delta_ab on the sea and [J_a, J_b] = 0 there; a non-orthonormal c gives a cross
     term; the density of the rotated fermion channel b = (3/5) a_1 + (4/5) a_2 is not a combination of
     the two generator densities (it carries the flip bilinears 12/25 (a*_1 a_2 + a*_2 a_1)).
(7)  Octahedral cells: on the six points +-e_i of the unit sphere (GA vectors of Cl(3,0)) the equal-weight cell
     Gram of the real harmonics of degree 0 and 1 equals the continuum Gram (1/4pi) int Y Y' dOmega exactly,
     and fails at degree 2 (x1 x2 vanishes at every cell); the nine rows of degree <= 2 have rank 6; a quarter
     turn (rotor (1 - e1 e2)/sqrt 2, applied as x -> (1/2)(1 - e1e2) x (1 + e1e2)) permutes the cells and acts on
     the degree-1 rows by its rotation matrix.
(8)  Sphere harmonics to degree 3: harmonic, orthogonal across degrees and within the chosen bases,
     int <grad_S Y, grad_S Y'> = l(l+1) int Y Y', int <grad_S Y, *grad_S Y'> = 0 and
     int <*grad_S Y, *grad_S Y'> = int <grad_S Y, grad_S Y'>, with *a = a.(I3 x) computed in Cl(3,0).
"""
from fractions import Fraction as F
from itertools import permutations

import GA
from tp_premise import premise

NULLVAC = "synthesis.null-vacuum-on-a-horizon-generator"
FLUCT = "synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum"
MATTIS = "synthesis.imported-schwinger-term-and-mattis-lieb-density-algebra"
TOWER = "field-theory.imported-tower-limit"
DENS = "synthesis.density-modes-bosonise-only-along-one-null-direction"
CHAN = "synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional"
KMS = "hawking.kms-restricts-invariant-subalgebras"
SH = "synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness"
HODGE = "synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived"

S13 = (1, -1, -1, -1)
I4B = (0, 1, 2, 3)
S30 = (1, 1, 1)


# ---------------------------------------------------------------------------
# numbers of span{1, I4}
# ---------------------------------------------------------------------------

def cn(a, b=0):
    return GA.add(GA.sc(a), GA.scal(b, {I4B: F(1)}))


def cmul(x, y):
    return GA.mul(x, y, S13)


def cre(x):
    return x.get((), F(0))


def cim(x):
    return x.get(I4B, F(0))


def cconj(x):
    return cn(cre(x), -cim(x))


def cinv(x):
    a, b = cre(x), cim(x)
    n = a * a + b * b
    return cn(a / n, -b / n)


I4 = cn(0, 1)


# ---------------------------------------------------------------------------
# (1), (2) the Schwinger cocycle of multiplication operators on the circle band
# ---------------------------------------------------------------------------

def _real_trig(coeffs):
    """coeffs {n >= 1: (a, b)} plus optional 0: a; returns {n: f_n} with f_{-n} = conj f_n."""
    f = {}
    for n, ab in coeffs.items():
        if n == 0:
            f[0] = cn(ab)
        else:
            f[n] = cn(*ab)
            f[-n] = cconj(f[n])
    return f


def _cocycle(f, g, filled, K):
    """Tr(P_- M_f P_+ M_g P_-) - (f <-> g) on the levels -K..K; (M_f)_{k,k'} = f_{k-k'}."""
    levels = range(-K, K + 1)
    empty = [k for k in levels if k not in filled]
    tot = {}
    for k in filled:
        for kp in empty:
            t1 = cmul(f.get(k - kp, {}), g.get(kp - k, {}))
            t2 = cmul(g.get(k - kp, {}), f.get(kp - k, {}))
            tot = GA.add(tot, GA.sub(t1, t2))
    return tot


def _integral_term(f, g):
    """(I4/2pi) int_0^{2pi} f g' du, as I4 times the zero mode of f g' (g' has modes -I4 n g_n)."""
    gp = {n: cmul(cn(0, -n), c) for n, c in g.items()}
    zero = {}
    for n, c in f.items():
        if -n in gp:
            zero = GA.add(zero, cmul(c, gp[-n]))
    return cmul(I4, zero)


PAIRS = [
    ({1: (2, 1), 2: (-1, 3), 0: 5}, {1: (1, -2), 3: (2, 2), 0: -1}),
    ({1: (3, 0), 3: (1, -1)}, {1: (1, 2), 2: (1, 1), 3: (-2, 5)}),
    ({2: (1, 4), 4: (3, -1)}, {2: (2, -3), 4: (1, 1), 1: (7, 2)}),
]


def check_schwinger_cocycle_on_the_circle_band_is_i4_over_2pi_times_f_dg():
    premise(NULLVAC)
    premise(FLUCT)
    premise(MATTIS)
    ok = True
    K = 12
    sea = [k for k in range(-K, K + 1) if k < 0]
    values = []
    for cf, cg in PAIRS:
        f, g = _real_trig(cf), _real_trig(cg)
        c = _cocycle(f, g, sea, K)
        ok &= GA.eq(c, _integral_term(f, g))
        ok &= GA.eq(c, GA.neg(_cocycle(g, f, sea, K)))
        # blind to the zero mode
        f0 = dict(f)
        f0[0] = GA.add(f.get(0, {}), cn(11))
        ok &= GA.eq(_cocycle(f0, g, sea, K), c)
        # self-adjoint currents: the commutator is I4 times a real number
        ok &= cre(c) == 0
        values.append(cim(c))
    ok &= values == [-10, 30, -12]
    # one Fourier pair: the count of pairs k < 0 <= k + q is q (the stored central term)
    single = []
    for q in (1, 2, 5):
        f, g = {q: cn(1)}, {-q: cn(1)}
        val = _cocycle(f, g, sea, K)
        ok &= GA.eq(val, _integral_term(f, g))
        single.append(cre(val))
    ok &= single == [-1, -2, -5]
    GA.check("cocycle of M_f, M_g on the band sea equals (I4/2pi) int f g' exactly (3 pairs, q = 1, 2, 5)", ok)
    return ok


def check_schwinger_term_does_not_depend_on_a_finite_rank_change_of_the_sea():
    premise(NULLVAC)
    premise(MATTIS)
    ok = True
    K = 12
    # sea with the level -1 replaced by w = (3/5) e_{-1} + (4/5) e_0, a projection that is not diagonal:
    # P' = P - |e_-1><e_-1| + |w><w|; compute Tr(P' A (1 - P') B P') - (A <-> B) as matrices.
    levels = list(range(-K, K + 1))
    idx = {k: i for i, k in enumerate(levels)}
    n = len(levels)

    def proj(vecs):
        P = [[cn(0) for _ in range(n)] for _ in range(n)]
        for v in vecs:
            for a, va in v.items():
                for b, vb in v.items():
                    P[idx[a]][idx[b]] = GA.add(P[idx[a]][idx[b]], cmul(va, cconj(vb)))
        return P

    def mmul(A, B):
        return [[_sum([cmul(A[i][k], B[k][j]) for k in range(n) if A[i][k] and B[k][j]]) for j in range(n)]
                for i in range(n)]

    def _sum(xs):
        out = {}
        for x in xs:
            out = GA.add(out, x)
        return out

    def trace(A):
        return _sum([A[i][i] for i in range(n)])

    def mult(f):
        return [[f.get(levels[i] - levels[j], {}) for j in range(n)] for i in range(n)]

    def compl(P):
        return [[GA.sub(cn(1 if i == j else 0), P[i][j]) for j in range(n)] for i in range(n)]

    w = {-1: cn(F(3, 5)), 0: cn(F(4, 5))}
    base = [{k: cn(1)} for k in levels if k < 0]
    Pp = proj([v for v in base if -1 not in v] + [w])
    ok &= all(GA.eq(x, y) for r1, r2 in zip(mmul(Pp, Pp), Pp) for x, y in zip(r1, r2))
    for cf, cg in PAIRS[:2]:
        f, g = _real_trig(cf), _real_trig(cg)
        A, B = mult(f), mult(g)
        Q = compl(Pp)
        t = GA.sub(trace(mmul(mmul(mmul(Pp, A), Q), mmul(B, Pp))), trace(mmul(mmul(mmul(Pp, B), Q), mmul(A, Pp))))
        # the truncation edge: only the band levels well inside -K..K matter for these trigonometric polynomials
        ok &= GA.eq(t, _integral_term(f, g))
    # the normal-ordering constant does change: the occupation of level 0 is 16/25 instead of 0
    ok &= GA.eq(Pp[idx[0]][idx[0]], cn(F(16, 25)))
    GA.check("Schwinger term unchanged under a non-diagonal finite-rank change of the sea; normal-ordering constant changes", ok)
    return ok


# ---------------------------------------------------------------------------
# (3), (4) the state of the current: cycle identity and the quasi-free cumulants
# ---------------------------------------------------------------------------

def _cycles(n):
    """All n-cycles on 0..n-1 as successor maps."""
    out = []
    for p in permutations(range(1, n)):
        order = (0,) + p
        succ = [None] * n
        for a, b in zip(order, order[1:] + order[:1]):
            succ[a] = b
        out.append(succ)
    return out


def _cycle_sum(zs):
    n = len(zs)
    tot = {}
    for succ in _cycles(n):
        t = cn(1)
        for k in range(n):
            t = cmul(t, cinv(GA.sub(zs[k], zs[succ[k]])))
        tot = GA.add(tot, t)
    return tot


def check_connected_current_functions_of_the_null_vacuum_vanish_from_three_points():
    premise(NULLVAC)
    ok = True
    pts = [cn(F(1), F(1, 3)), cn(F(-2), F(2, 3)), cn(F(1, 2), F(1)), cn(F(5, 3), F(4, 3)), cn(F(-1, 4), F(5, 3)),
           cn(F(3), F(2))]
    for n in range(3, 7):
        ok &= GA.is_zero(_cycle_sum(pts[:n]))
    ok &= [len(_cycles(n)) for n in range(2, 7)] == [1, 2, 6, 24, 120]
    # the single terms are not zero: the first cycle of three points
    s3 = _cycles(3)[0]
    t = cn(1)
    for k in range(3):
        t = cmul(t, cinv(GA.sub(pts[k], pts[s3[k]])))
    ok &= GA.eq(t, cn(F(22842, 234725), F(29106, 234725)))
    # n = 2: -(z1 - z2)^-2, pinned
    d = GA.sub(pts[0], pts[1])
    ok &= GA.eq(_cycle_sum(pts[:2]), GA.neg(cmul(cinv(d), cinv(d))))
    ok &= GA.eq(_cycle_sum(pts[:2]), cn(F(-180, 1681), F(-81, 3362)))
    # weight: the kernel z^{-2} at 2z is a quarter of its value at z
    d2 = GA.scal(2, d)
    ok &= GA.eq(GA.scal(4, cmul(cinv(d2), cinv(d2))), cmul(cinv(d), cinv(d)))
    # the contraction kernel -(I4/2pi)/z squared is -(1/4pi^2) z^{-2}: (I4)^2 = -1
    ok &= GA.eq(cmul(I4, I4), cn(-1))
    GA.check("cycle sums vanish for n = 3..6 and are -(z1 - z2)^-2 for n = 2; kernel of weight 2", ok)
    return ok


def _sig(m):
    return tuple([1, -1] * m)


def _cre(j):
    return GA.add(GA.scal(F(1, 2), GA.gen(2 * j)), GA.scal(F(1, 2), GA.gen(2 * j + 1)))


def _ann(j):
    return GA.add(GA.scal(F(1, 2), GA.gen(2 * j)), GA.scal(F(-1, 2), GA.gen(2 * j + 1)))


def _lin(coeffs, maker):
    out = {}
    for j, c in enumerate(coeffs):
        out = GA.add(out, GA.scal(c, maker(j)))
    return out


def check_connected_correlators_of_bilinears_are_minus_the_cycle_sums_of_contractions():
    premise(TOWER)
    m = 3
    s = _sig(m)
    mul = lambda x, y: GA.mul(x, y, s)
    # rational orthogonal matrix (Cayley transform of an antisymmetric matrix)
    O = [[F(2, 3), F(1, 3), F(2, 3)], [F(-2, 3), F(2, 3), F(1, 3)], [F(-1, 3), F(-2, 3), F(2, 3)]]
    ok = all(sum(O[i][k] * O[j][k] for k in range(3)) == (1 if i == j else 0) for i in range(3) for j in range(3))
    b = [_lin(O[r], _ann) for r in range(3)]
    bs = [_lin(O[r], _cre) for r in range(3)]
    one = GA.sc(1)
    rho = mul(mul(bs[0], b[0]), mul(mul(b[1], bs[1]), mul(b[2], bs[2])))      # fill b_0, empty b_1, b_2
    om = lambda x: (2 ** m) * mul(rho, x).get((), F(0))
    ok &= om(one) == 1
    ok &= om(mul(bs[0], b[0])) == 1 and om(mul(bs[1], b[1])) == 0
    T = [[om(mul(_cre(i), _ann(j))) for j in range(m)] for i in range(m)]     # <a*_i a_j> = O_0i O_0j
    ok &= all(T[i][j] == O[0][i] * O[0][j] for i in range(m) for j in range(m))
    bil = [(0, 1), (1, 2), (2, 0), (1, 1), (0, 2)]

    def B(p):
        return mul(_cre(p[0]), _ann(p[1]))

    def C(ps, k, l):
        ik, jk = ps[k]
        il, jl = ps[l]
        if k < l:
            return om(mul(_ann(jk), _cre(il)))
        return -om(mul(_cre(il), _ann(jk)))

    def moment(ps, idxs):
        x = one
        for i in idxs:
            x = mul(x, B(ps[i]))
        return om(x)

    def cumulant(ps):
        n = len(ps)
        # cumulants from moments by the partition formula (ordered blocks keep the operator order)
        from itertools import combinations as comb

        def partitions(sq):
            if not sq:
                yield []
                return
            first, rest = sq[0], sq[1:]
            for k in range(len(rest) + 1):
                for others in comb(rest, k):
                    blk = (first,) + others
                    left = [x for x in rest if x not in others]
                    for p in partitions(left):
                        yield [blk] + p
        fact = [1, 1, 2, 6, 24]
        tot = F(0)
        for p in partitions(tuple(range(n))):
            r = len(p)
            term = F((-1) ** (r - 1) * fact[r - 1])
            for blk in p:
                term *= moment(ps, blk)
            tot += term
        return tot

    def cyc(ps):
        n = len(ps)
        tot = F(0)
        for succ in _cycles(n):
            t = F(1)
            for k in range(n):
                t *= C(ps, k, succ[k])
            tot += t
        return -tot

    tested = 0
    for n in (2, 3, 4):
        for start in range(len(bil)):
            ps = [bil[(start + t) % len(bil)] for t in range(n)]
            ok &= cumulant(ps) == cyc(ps)
            tested += 1
    ok &= tested == 15
    # the cumulants are not all zero here (the test is not vacuous)
    ok &= any(cyc([bil[(st + t) % 5] for t in range(3)]) != 0 for st in range(5))
    GA.check("cumulants 2..4 of bilinears in a non-diagonal pure quasi-free state are minus the cycle sums", ok)
    return ok


# ---------------------------------------------------------------------------
# (5) the channel boson and the fermion current: brackets and null energy, exact in powers of pi
# ---------------------------------------------------------------------------

def _pi(c, p):
    """A number c * pi^p with c in span{1, I4}: {p: c}."""
    return {p: c}


def _pmul(x, y):
    out = {}
    for p, c in x.items():
        for q, d in y.items():
            out[p + q] = GA.add(out.get(p + q, {}), cmul(c, d))
    return {p: c for p, c in out.items() if c}


def _padd(*xs):
    out = {}
    for x in xs:
        for p, c in x.items():
            out[p] = GA.add(out.get(p, {}), c)
    return {p: c for p, c in out.items() if c}


def _peq(x, y):
    return _padd(x, {p: GA.neg(c) for p, c in y.items()}) == {}


def check_channel_null_datum_has_the_fermion_current_bracket_and_sugawara_energy():
    premise(CHAN)
    premise(FLUCT)
    premise(SH)
    ok = True
    two_pi_inv = _pi(cn(F(1, 2)), -1)
    for nn in (1, 2, 3, 7):
        mm = -nn
        # [u_n, pi_m] = I4 delta/(2pi), [pi_n, u_m] = -I4 delta/(2pi), [u, u] = [pi, pi] = 0
        u_pi = _pmul(_pi(I4, 0), two_pi_inv)
        pi_u = _pmul(_pi(GA.neg(I4), 0), two_pi_inv)
        # (d u_L)_n = (pi_n + (u')_n)/2, (u')_n = -I4 n u_n
        # [(du)_n, (du)_m] = 1/4 ([pi_n, -I4 m u_m] + [-I4 n u_n, pi_m])
        t1 = _pmul(_pi(cmul(cn(0, -mm), cn(1)), 0), pi_u)
        t2 = _pmul(_pi(cn(0, -nn), 0), u_pi)
        br = _pmul(_pi(cn(F(1, 4)), 0), _padd(t1, t2))
        ok &= _peq(br, _pi(cn(F(nn, 4)), -1))
        jb = _pmul(_pi(cn(1), -1), br)                         # j_b = pi^{-1/2} d u_L
        ok &= _peq(jb, _pi(cn(F(nn, 4)), -2))
        # fermion: j_n = rho_n/(2 pi), [rho_n, rho_{-n}] = n (stored band relation)
        jf = _pmul(_pmul(two_pi_inv, two_pi_inv), _pi(cn(nn), 0))
        ok &= _peq(jb, jf)
    # null energy: int_0^{2pi} (d u_L)^2 dv = 2pi sum_n (du)_{-n} (du)_n = 2pi * pi * sum j_{-n} j_n
    #            = 2pi * pi * (2pi)^{-2} sum rho_{-n} rho_n: coefficient 1/2
    coef = _pmul(_pmul(_pi(cn(2), 1), _pi(cn(1), 1)), _pmul(two_pi_inv, two_pi_inv))
    ok &= _peq(coef, _pi(cn(F(1, 2)), 0))
    GA.check("channel null datum pi^-1/2 d u_L has bracket n/(4 pi^2) = that of rho_n/(2 pi); Sugawara coefficient 1/2", ok)
    return ok


# ---------------------------------------------------------------------------
# (6) orthonormal combinations of generator densities on a window
# ---------------------------------------------------------------------------

def _star(x, s):
    out = {}
    for b, c in x.items():
        g = len(b)
        sign = (-1) ** (g * (g - 1) // 2)
        for i in b:
            if s[i] == -1:
                sign = -sign
        out[b] = sign * c
    return {b: c for b, c in out.items() if c != 0}


def check_orthonormal_combinations_of_generator_densities_are_independent_currents():
    premise(TOWER)
    premise(DENS)
    premise(FLUCT)
    L = 4                                   # levels per generator
    m = 2 * L                               # mode index g * L + k
    s = _sig(m)
    mul = lambda x, y: GA.mul(x, y, s)
    comm = lambda x, y: GA.sub(mul(x, y), mul(y, x))
    mode = lambda g, k: g * L + k
    vac = GA.sc(1)
    for j in range(m):
        vac = mul(vac, mul(_ann(j), _cre(j)))
    sea = vac
    for g in (1, 0):
        for k in (1, 0):
            sea = mul(_cre(mode(g, k)), sea)
    ok = not GA.is_zero(sea)

    def rho(g, q):
        out = {}
        for k in range(L - q):
            out = GA.add(out, mul(_cre(mode(g, k)), _ann(mode(g, k + q))))
        return out

    def comb(c, q):
        return GA.add(GA.scal(c[0], rho(0, q)), GA.scal(c[1], rho(1, q)))

    C = [[F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]]
    J = [comb(C[a], 1) for a in range(2)]
    for a in range(2):
        ok &= GA.is_zero(mul(J[a], sea))
        for b in range(2):
            lhs = mul(comm(J[a], _star(J[b], s)), sea)
            ok &= GA.eq(lhs, GA.scal(1 if a == b else 0, sea))
            ok &= GA.is_zero(mul(comm(J[a], J[b]), sea))
    # depth 2: [J_a(2), J_b(2)*] acts as 2 delta_ab
    J2 = [comb(C[a], 2) for a in range(2)]
    for a in range(2):
        for b in range(2):
            ok &= GA.eq(mul(comm(J2[a], _star(J2[b], s)), sea), GA.scal(2 if a == b else 0, sea))
    # non-orthonormal rows: a cross term appears
    Jn = [comb([F(1), F(1)], 1), comb([F(0), F(1)], 1)]
    ok &= GA.eq(mul(comm(Jn[0], _star(Jn[1], s)), sea), sea)
    # the density of a rotated fermion channel is not a combination of generator densities
    bk = lambda k: GA.add(GA.scal(F(3, 5), _ann(mode(0, k))), GA.scal(F(4, 5), _ann(mode(1, k))))
    bks = lambda k: GA.add(GA.scal(F(3, 5), _cre(mode(0, k))), GA.scal(F(4, 5), _cre(mode(1, k))))
    rho_eta = {}
    for k in range(L - 1):
        rho_eta = GA.add(rho_eta, mul(bks(k), bk(k + 1)))
    diag = GA.add(GA.scal(F(9, 25), rho(0, 1)), GA.scal(F(16, 25), rho(1, 1)))
    flip = {}
    for k in range(L - 1):
        flip = GA.add(flip, mul(_cre(mode(0, k)), _ann(mode(1, k + 1))), mul(_cre(mode(1, k)), _ann(mode(0, k + 1))))
    ok &= GA.eq(GA.sub(rho_eta, diag), GA.scal(F(12, 25), flip))
    ok &= not GA.is_zero(flip)
    # and the flip part is not in the span of the generator densities: it moves a fermion between generators
    n0 = {}
    for k in range(L):
        n0 = GA.add(n0, mul(_cre(mode(0, k)), _ann(mode(0, k))))
    ok &= GA.is_zero(comm(n0, rho(0, 1))) and GA.is_zero(comm(n0, rho(1, 1)))
    ok &= not GA.is_zero(comm(n0, flip))
    GA.check("orthonormal combinations of generator densities are independent currents; channel densities are not", ok)
    return ok


# ---------------------------------------------------------------------------
# (7), (8) harmonics on the sphere
# ---------------------------------------------------------------------------

def _dfact(n):
    out = 1
    while n > 1:
        out *= n
        n -= 2
    return out


def _sphere_avg(mono):
    """(1/4pi) int x^a y^b z^c dOmega = (a-1)!!(b-1)!!(c-1)!!/(a+b+c+1)!! for a, b, c even, else 0."""
    a, b, c = mono
    if a % 2 or b % 2 or c % 2:
        return F(0)
    return F(_dfact(a - 1) * _dfact(b - 1) * _dfact(c - 1), _dfact(a + b + c + 1))


def _p(*terms):
    out = {}
    for c, e in terms:
        out[e] = out.get(e, F(0)) + F(c)
    return {e: c for e, c in out.items() if c}


def _pm(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2])
            out[e] = out.get(e, F(0)) + c1 * c2
    return {e: c for e, c in out.items() if c}


def _pa(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, F(0)) + c
    return {e: c for e, c in out.items() if c}


def _ps(c, p):
    return {e: F(c) * v for e, v in p.items() if F(c) * v}


def _pd(p, i):
    out = {}
    for e, c in p.items():
        if e[i]:
            e2 = list(e)
            e2[i] -= 1
            out[tuple(e2)] = out.get(tuple(e2), F(0)) + c * e[i]
    return {e: c for e, c in out.items() if c}


def _avg(p):
    return sum((c * _sphere_avg(e) for e, c in p.items()), F(0))


def _peval(p, x):
    tot = F(0)
    for e, c in p.items():
        t = c
        for i in range(3):
            t *= x[i] ** e[i]
        tot += t
    return tot


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
HARM = {
    0: [_p((1, (0, 0, 0)))],
    1: [_p((1, X)), _p((1, Y)), _p((1, Z))],
    2: [_p((1, (1, 1, 0))), _p((1, (1, 0, 1))), _p((1, (0, 1, 1))), _p((1, (2, 0, 0)), (-1, (0, 2, 0))),
        _p((2, (0, 0, 2)), (-1, (2, 0, 0)), (-1, (0, 2, 0)))],
    3: [_p((1, (1, 1, 1))), _p((1, (2, 1, 0)), (F(-1, 3), (0, 3, 0))), _p((1, (1, 2, 0)), (F(-1, 3), (3, 0, 0))),
        _p((2, (0, 0, 3)), (-3, (2, 0, 1)), (-3, (0, 2, 1))), _p((4, (1, 0, 2)), (-1, (3, 0, 0)), (-1, (1, 2, 0))),
        _p((4, (0, 1, 2)), (-1, (0, 3, 0)), (-1, (2, 1, 0))), _p((1, (2, 0, 1)), (-1, (0, 2, 1)))],
}


def check_octahedral_cells_carry_exact_partial_waves_to_degree_one_only():
    premise(SH)
    pts = []
    for i in range(3):
        for sgn in (1, -1):
            pts.append(GA.scal(sgn, GA.gen(i)))
    coords = [tuple(p.get((i,), F(0)) for i in range(3)) for p in pts]
    ok = all(GA.mul(p, p, S30) == GA.sc(1) for p in pts)
    rows01 = HARM[0] + HARM[1]
    cell = lambda P, Q: F(1, len(coords)) * sum((_peval(P, x) * _peval(Q, x) for x in coords), F(0))
    for P in rows01:
        for Q in rows01:
            ok &= cell(P, Q) == _avg(_pm(P, Q))
    # degree 2 fails: x1 x2 vanishes at every cell, its continuum norm is 1/15
    xy = HARM[2][0]
    ok &= cell(xy, xy) == 0 and _avg(_pm(xy, xy)) == F(1, 15)
    rows = [[_peval(P, x) for x in coords] for P in HARM[0] + HARM[1] + HARM[2]]
    ok &= GA.rank_of_vectors(rows) == 6
    # quarter turn about e3: x -> (1/2)(1 - e1e2) x (1 + e1e2)
    e12 = GA.mul(GA.gen(0), GA.gen(1), S30)
    Rl = GA.sub(GA.sc(1), e12)
    Rr = GA.add(GA.sc(1), e12)
    rot = lambda v: GA.scal(F(1, 2), GA.mul(GA.mul(Rl, v, S30), Rr, S30))
    images = [rot(p) for p in pts]
    ok &= sorted(map(lambda v: tuple(sorted(v.items())), images)) == sorted(map(lambda v: tuple(sorted(v.items())), pts))
    Rm = [[rot(GA.gen(j)).get((i,), F(0)) for j in range(3)] for i in range(3)]
    ok &= Rm == [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
    # degree-1 rows of the rotated cells = rotation matrix applied to the rows
    for i in range(3):
        row_rot = [sum(Rm[i][j] * x[j] for j in range(3)) for x in coords]
        row_img = [img.get((i,), F(0)) for img in images]
        ok &= sorted(row_rot) == sorted(row_img)
    ok &= len(rows01) == 4 and len(coords) == 6
    GA.check("octahedral cells: exact partial waves for degree <= 1, not 2; rank 6; quarter turn permutes cells", ok)
    return ok


def _grad(p):
    return [_pd(p, i) for i in range(3)]


def _gradS(p, deg):
    """grad_S p on the unit sphere for homogeneous p of degree deg: grad p - x (deg p)."""
    g = _grad(p)
    xs = [_p((1, X)), _p((1, Y)), _p((1, Z))]
    return [_pa(g[i], _ps(-deg, _pm(xs[i], p))) for i in range(3)]


def _star_table():
    """c[i][j][k]: the k-th component of e_i . (I3 e_j), from Cl(3,0)."""
    I3 = GA.mul(GA.mul(GA.gen(0), GA.gen(1), S30), GA.gen(2), S30)
    tab = [[[F(0)] * 3 for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            B = GA.mul(I3, GA.gen(j), S30)
            v = GA.mul(GA.gen(i), B, S30)
            for k in range(3):
                tab[i][j][k] = v.get((k,), F(0))
    return tab


def _starS(a):
    """*a = a . (I3 x) for a tangent field a (polynomial components), x the position."""
    tab = _star_table()
    xs = [_p((1, X)), _p((1, Y)), _p((1, Z))]
    out = [{} for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if tab[i][j][k]:
                    out[k] = _pa(out[k], _ps(tab[i][j][k], _pm(a[i], xs[j])))
    return out


def _vdot(a, b):
    return _pa(*[_pm(a[i], b[i]) for i in range(3)])


def check_sphere_harmonics_orthogonal_and_one_form_channels_have_norm_l_l_plus_one():
    premise(SH)
    premise(HODGE)
    premise(CHAN)
    ok = True
    tab = _star_table()
    ok &= tab[0][2][1] == 1 and tab[1][2][0] == -1           # *e1 = e2, *e2 = -e1 at x = e3
    allh = [(l, P) for l in sorted(HARM) for P in HARM[l]]
    for l, P in allh:
        lap = _pa(*[_pd(_pd(P, i), i) for i in range(3)])
        ok &= lap == {}
    ok &= [len(HARM[l]) for l in sorted(HARM)] == [2 * l + 1 for l in sorted(HARM)]
    for (l1, P), (l2, Q) in [(a, b) for a in allh for b in allh]:
        g = _avg(_pm(P, Q))
        if l1 != l2:
            ok &= g == 0
        gP, gQ = _gradS(P, l1), _gradS(Q, l2)
        ok &= _avg(_vdot(gP, gQ)) == l1 * (l1 + 1) * g
        ok &= _avg(_vdot(gP, _starS(gQ))) == 0
        ok &= _avg(_vdot(_starS(gP), _starS(gQ))) == _avg(_vdot(gP, gQ))
    # within each degree the chosen bases are orthogonal except where stated: Gram of degree 2 is diagonal
    G2 = [[_avg(_pm(P, Q)) for Q in HARM[2]] for P in HARM[2]]
    ok &= all(G2[i][j] == 0 for i in range(5) for j in range(5) if i != j)
    ok &= [G2[i][i] for i in range(5)] == [F(1, 15), F(1, 15), F(1, 15), F(4, 15), F(4, 5)]
    ok &= _avg(_pm(HARM[0][0], HARM[0][0])) == 1 and _avg(_pm(HARM[1][0], HARM[1][0])) == F(1, 3)
    GA.check("harmonics to degree 3: orthogonal, int |grad_S Y|^2 = l(l+1) int Y^2, exact and co-exact orthogonal", ok)
    return ok


def check_boost_weight_and_half_line_restriction():
    premise(NULLVAC)
    premise(KMS)
    ok = True
    # fermion weight 1/2 + 1/2 = 1 against the kernel (u - v)^{-1} of degree -1: lam W0(lam u, lam v) = W0(u, v)
    # at lam = 2, u = 1, v = 3 both sides are -1/2
    ok &= 2 * (F(1) / (2 * 1 - 2 * 3)) == F(-1, 2) and F(1) / (1 - 3) == F(-1, 2)
    # current weight 1 + 1 = 2 against (u - v)^{-2}: at lam = 3, u = 2, v = -1 both sides are 1/9
    ok &= 3 * 3 * (F(1) / (3 * 2 - 3 * (-1))) ** 2 == F(1, 9) and (F(1) / (2 - (-1))) ** 2 == F(1, 9)
    # a wrong weight (1/2 for the current) fails: lam^1 instead of lam^2
    ok &= 3 * (F(1) / (3 * 2 - 3 * (-1))) ** 2 != F(1, 9)
    # the symmetric point splitting of W0: 1/(-e) + 1/e = 0 at e = 1/3
    ok &= F(1) / F(-1, 3) + F(1) / F(1, 3) == 0 and F(1) / F(1, 3) == 3
    GA.check("currents have boost weight 1; the symmetric point splitting of W0 leaves no constant", ok)
    return ok


if __name__ == "__main__":
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "lib"))
    for name, fn in list(globals().items()):
        if name.startswith("check_") and callable(fn):
            fn()
    print("failures:", GA.FAILURES)
