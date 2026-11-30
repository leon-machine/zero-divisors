"""Weight-zero scalars against the anomaly weights: exact checks.

(i)   the count: with the stored weights of a real scalar, a Weyl field and a gauge vector, and the weights
      of a weight-zero scalar that the stored Fact (c) fixes, the stored content of 48 Weyl fields and 12
      vectors is cancelled in both anomaly weights by a whole number of weight-zero scalars only with no
      scalar of weight minus one, and then by 36; with the eight stored scalar components the two weights
      ask for 254/7 and 37; with any nonzero number of such scalars the three conditions have no solution;
(ii)  on flat spacetime box^j K^(Delta) - K^(Delta + 2j) box^j = 4 j (Delta + j - 2) d_b box^(j-1) for the
      special conformal generator K on scalars of scaling dimension Delta = -w: on weight zero the wave
      operator is not covariant and its square is;
(iii) the Thomas operator applied twice to a density of weight zero, on the flat chart, is the square of the
      wave operator in the slot of n_0; contracted with the flat scale it is the wave operator;
(iv)  in Cl(2,4) the elements that commute with the six Lorentz bivectors and with E = e_+ e_- are the span
      of 1, I_4, E, I_4 E; two are odd under reversion; the 36 elements odd under reversion split by type;
      for the 36 components of a linear map of the bivectors of Cl(1,3) (the curvature operator): the
      commutant of the Lorentz action has dimension 2 and the cyclic identity leaves 20;
(v)   the homogeneous polynomial solutions of box^2 phi = 0 of degree n are 2 n^2 + 2 in number (1 at
      n = 0), those of box phi = 0 are (n + 1)^2; the regulated zero-point sums of the stored attachment
      result with the weight-zero module added;
(vi)  on the Robertson-Walker field in conformal time, with s = log a: a^4 E = 8 (s'^3)',
      a^4 box R = 6 s'''' - 36 s'^2 s'', so a^4 (alpha E + b box R) = 4 alpha s'''' at b = (2/3) alpha; and
      the arithmetic of the Reading: the numbers that follow under the hypotheses (A), (E), (S), (Q), two of
      them held by no stored result, against the stored record (not results of the entity).
"""
from fractions import Fraction as F
from itertools import product

import GA
from GA import gen, mul, sub
from tp_premise import premise

ANOM = "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall"
SAKH = "synthesis.imported-sakharov-induced-gravity-coefficients"
ATTM = "synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations"
THOM = "mass.imported-thomas-operator"
SLIC = "synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit"
PLAN = "synthesis.imported-planck-2018-lcdm-parameters"
EINS = "synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins"

ETA = [1, -1, -1, -1]


# ---------------------------------------------------------------- (i) the count
def _det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def stored_weights():
    """Rows (Euler, Weyl-square in units of the scalar's, zero-point) for a real scalar of weight minus one,
    a Weyl field and a gauge vector: clause (ii) of the anomaly result and the L^4 coefficient
    (1/2)(2 N_V + N_S - 2 N_W) of clause (iv) of the attachment result, in units of the scalar's."""
    return {"scalar": (F(1), F(1), F(1)), "weyl": (F(11, 2), F(3), F(-2)), "vector": (F(62), F(12), F(2))}


def weight_zero_weights():
    """The weights of a weight-zero scalar for which the stored Fact (c) holds: the content (n_0, n_{1/2},
    n'_0) = (0, 4 n_1, 3 n_1) cancels all three for every n_1."""
    w = stored_weights()
    return tuple(-(4 * w["weyl"][i] + w["vector"][i]) / 3 for i in range(3))


def check_count_of_weight_zero_scalars_for_the_stored_content():
    premise(ANOM)
    premise(SAKH)
    premise(ATTM)
    w = stored_weights()
    z = weight_zero_weights()
    ok = z == (F(-28), F(-8), F(2))
    n_weyl, n_vec, n_scal = 48, 12, 8
    eul = n_weyl * w["weyl"][0] + n_vec * w["vector"][0]
    wsq = n_weyl * w["weyl"][1] + n_vec * w["vector"][1]
    ok = ok and eul == 1008 and wsq == 288 and eul + n_scal == 1016 and wsq + n_scal == 296
    # the number of weight-zero scalars each weight asks for, as a function of the number n0 of scalars
    sols = []
    for n0 in range(0, 400):
        need_e = (eul + n0 * w["scalar"][0]) / (-z[0])
        need_w = (wsq + n0 * w["scalar"][1]) / (-z[1])
        if need_e == need_w:
            sols.append((n0, need_e))
    ok = ok and sols == [(0, F(36))]
    # the difference of the two conditions does not contain n0: 720 = 20 n'
    ok = ok and eul - wsq == 720 and z[1] - z[0] == 20 and F(720, 20) == 36
    ok = ok and (eul + n_scal) / (-z[0]) == F(254, 7) and (wsq + n_scal) / (-z[1]) == 37
    # zero-point count at (0, 48, 12, 36) and with the eight scalars
    zp = n_weyl * w["weyl"][2] + n_vec * w["vector"][2] + 36 * z[2]
    ok = ok and zp == 0 and zp + n_scal == 8
    # all three conditions, unknowns (n0, n_weyl, n') for one vector: the unique solution (0, 4, 3)
    M = [[w["scalar"][i], w["weyl"][i], z[i]] for i in range(3)]
    rhs = [-w["vector"][i] for i in range(3)]
    d = _det3(M)
    sol = []
    for j in range(3):
        Mj = [[(rhs[i] if k == j else M[i][k]) for k in range(3)] for i in range(3)]
        sol.append(_det3(Mj) / d)
    ok = ok and d == 75 and sol == [0, 4, 3]
    # with n0 fixed and nonzero the three conditions in (n_weyl, n_vec, n') have no solution at all:
    # the coefficient matrix has rank two and the scalar's column is outside its image
    M2 = [[w["weyl"][i], w["vector"][i], z[i]] for i in range(3)]
    aug = [M2[i] + [w["scalar"][i]] for i in range(3)]
    ok = ok and _det3(M2) == 0 and GA.mat_rank(M2) == 2 and GA.mat_rank(aug) == 3
    GA.check("(i) weights (-28, -8, 2) from the stored Fact (c); 48 Weyl fields and 12 vectors: both anomaly "
             "weights cancel with a whole number of weight-zero scalars only at no scalar, by 36; with eight "
             "scalars 254/7 against 37; any nonzero number of scalars leaves the three conditions unsolvable", ok)
    return ok


# ---------------------------------------------------------------- polynomials in x^0..x^3
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, F(0)) + s * v
        if r[k] == 0:
            del r[k]
    return r


def pscal(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            r[k] = r.get(k, F(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pd(p, i):
    r = {}
    for k, v in p.items():
        if k[i] > 0:
            kk = list(k)
            kk[i] -= 1
            r[tuple(kk)] = r.get(tuple(kk), F(0)) + v * k[i]
    return r


def X(i):
    k = [0, 0, 0, 0]
    k[i] = 1
    return {tuple(k): F(1)}


def box(p, j=1):
    for _ in range(j):
        r = {}
        for i in range(4):
            r = padd(r, pscal(ETA[i], pd(pd(p, i), i)))
        p = r
    return p


def euler(p):
    r = {}
    for i in range(4):
        r = padd(r, pmul(X(i), pd(p, i)))
    return r


def qx():
    r = {}
    for i in range(4):
        r = padd(r, pscal(ETA[i], pmul(X(i), X(i))))
    return r


def special_conformal(b, delta, f):
    """K_b f = 2 x_b (x . grad f) - Q(x) d_b f + 2 Delta x_b f, with x_b = (e_b . e_b) x^b and d_b = d/dx^b,
    on a scalar of scaling dimension Delta (conformal weight w = -Delta)."""
    xb = pscal(ETA[b], X(b))
    return padd(padd(pscal(2, pmul(xb, euler(f))), pmul(qx(), pd(f, b)), -1), pscal(2 * delta, pmul(xb, f)))


def generic_poly(deg, seed):
    p = {}
    n = seed
    for k in product(range(deg + 1), repeat=4):
        if sum(k) <= deg:
            n = (n * 7 + 3) % 11
            if n:
                p[k] = F(n - 5, 1 + (sum(k) % 3)) if n != 5 else F(2)
    return p


def sample_poly():
    """The sample: a polynomial of degree six in the four coordinates with 189 terms."""
    f = generic_poly(6, 4)
    ok = len(f) == 189 and sum(f.values()) == F(139, 2) and f[(1, 2, 0, 3)] == -3
    ok = ok and box(f, 3) == {(0, 0, 0, 0): F(-4224)}
    return f, ok


def check_powers_of_the_wave_operator_intertwine_one_weight_each():
    f, ok = sample_poly()
    ok = ok and all(pd(box(f, 2), b) != {} for b in range(4))
    # rows (j, Delta, c): box^j K^(Delta) - K^(Delta + 2j) box^j = c d_b box^(j-1), c = 4 j (Delta + j - 2)
    rows = [(1, F(0), -4), (1, F(1), 0), (1, F(2), 4), (1, F(-1), -8), (1, F(1, 2), -2),
            (2, F(0), 0), (2, F(1), 8), (2, F(2), 16), (2, F(-1), -8), (2, F(1, 2), 4),
            (3, F(0), 12), (3, F(1), 24), (3, F(2), 36), (3, F(-1), 0), (3, F(1, 2), 18)]
    for jj, delta, c in rows:
        ok = ok and c == 4 * jj * (delta + jj - 2)
        for b in range(4):
            lhs = padd(box(special_conformal(b, delta, f), jj),
                       special_conformal(b, delta + 2 * jj, box(f, jj)), -1)
            ok = ok and lhs == pscal(c, pd(box(f, jj - 1), b))
            # the remainder vanishes exactly on the rows with c = 0: weight zero pairs with the square,
            # weight minus one with the wave operator, weight one with the cube
            ok = ok and (lhs == {}) == (c == 0)
    ok = ok and [(jj, delta) for jj, delta, c in rows if c == 0] == [(1, F(1)), (2, F(0)), (3, F(-1))]
    # dilations: box^j lowers the degree by 2 j, so a polynomial in box that maps one weight to one weight
    # is a single power
    g = pmul(X(0), pmul(X(1), pmul(X(1), pmul(X(2), pmul(X(3), X(3))))))
    ok = ok and euler(g) == pscal(6, g) and euler(box(g, 2)) == pscal(2, box(g, 2)) and box(g, 2) != {}
    GA.check("(ii) box^j K^(Delta) - K^(Delta + 2j) box^j = 4 j (Delta + j - 2) d_b box^(j-1), j = 1, 2, 3, "
             "five dimensions, four directions, on a sextic of 189 terms; on weight zero box is not covariant "
             "and box^2 is", ok)
    return ok


# ---------------------------------------------------------------- (iii) the Thomas operator twice
def _nabla(a, T):
    """Tractor T = s n_inf + mu + r n_0 held as (s, [mu^0..mu^3], r), n_0 . n_inf = 1. On the flat chart
    nabla_a T = d_a T + e_a (n_inf . T) - n_inf (e_a . T) = (d_a s - e_a . mu, d_a mu + r e_a, d_a r)."""
    s, mu, r = T
    s2 = padd(pd(s, a), pscal(ETA[a], mu[a]), -1)
    mu2 = [pd(m, a) for m in mu]
    mu2[a] = padd(mu2[a], r)
    return (s2, mu2, pd(r, a))


def _tractor_box(T):
    s, mu, r = {}, [{}, {}, {}, {}], {}
    for a in range(4):
        T2 = _nabla(a, _nabla(a, T))
        s = padd(s, pscal(ETA[a], T2[0]))
        r = padd(r, pscal(ETA[a], T2[2]))
        mu = [padd(mu[i], pscal(ETA[a], T2[1][i])) for i in range(4)]
    return (s, mu, r)


def _thomas_on_density(sig, w, n=4):
    """The stored display on the flat chart (J = 0): (w (n + 2w - 2) sigma, (n + 2w - 2) grad sigma,
    -box sigma)."""
    c = n + 2 * w - 2
    grad = [pscal(ETA[i] * c, pd(sig, i)) for i in range(4)]
    return (pscal(w * c, sig), grad, pscal(-1, box(sig)))


def check_thomas_operator_twice_on_weight_zero_is_the_square_of_the_wave_operator():
    premise(THOM)
    f, ok = sample_poly()
    D1 = _thomas_on_density(f, 0)
    ok = ok and D1[0] == {} and D1[1] == [pscal(2 * ETA[i], pd(f, i)) for i in range(4)]
    ok = ok and D1[2] == pscal(-1, box(f))
    # D sigma has weight -1 = 1 - n/2, where n + 2w - 2 = 0 and the Thomas operator is -n_0 times the tractor
    # wave operator: its value on D sigma
    B = _tractor_box(D1)
    ok = ok and B[0] == {} and all(m == {} for m in B[1]) and B[2] == pscal(-1, box(f, 2)) and B[2] != {}
    # so D(D sigma) = -n_0 (x) box(D sigma) = (box^2 sigma) n_0 (x) n_0
    DD_bottom = pscal(-1, B[2])
    ok = ok and DD_bottom == box(f, 2)
    # at weight -1 the first application is already -n_0 box sigma (the conformally coupled scalar)
    D2 = _thomas_on_density(f, -1)
    ok = ok and D2[0] == {} and all(m == {} for m in D2[1]) and D2[2] == pscal(-1, box(f))
    # the sign of the connection: for a density of weight one the first slot of nabla_a (D sigma) vanishes
    # (the Thomas operator is a prolongation), and D sigma = (4 sigma, 4 grad sigma, -box sigma) there
    D3 = _thomas_on_density(f, 1)
    ok = ok and D3[0] == pscal(4, f) and all(_nabla(a, D3)[0] == {} for a in range(4))
    ok = ok and any(_nabla(a, D3)[1] != [{}, {}, {}, {}] for a in range(4))
    # the tractor connection is flat on the flat chart: the frozen point n_inf is parallel
    ninf = ({(0, 0, 0, 0): F(1)}, [{}, {}, {}, {}], {})
    ok = ok and all(_nabla(a, ninf) == ({}, [{}, {}, {}, {}], {}) for a in range(4))
    GA.check("(iii) on the flat chart D sigma = (0, 2 grad sigma, -box sigma) at weight zero, the tractor wave "
             "operator of D sigma is -(box^2 sigma) n_0, so D D sigma = (box^2 sigma) n_0 (x) n_0", ok)
    return ok


# ---------------------------------------------------------------- (iv) Cl(2,4)
def check_lorentz_invariant_weight_zero_elements_of_the_conformal_algebra():
    S = GA.sig(2, 4)              # generators 0, 1 of square +1 and 2..5 of square -1
    g0, ep, g1, g2, g3, em = [gen(i) for i in range(6)]      # gamma_0, e_+, gamma_1..3, e_-
    ok = all(mul(x, x, S) == {(): F(s)} for x, s in ((g0, 1), (ep, 1), (g1, -1), (g2, -1), (g3, -1), (em, -1)))
    lor = [mul(g0, g1, S), mul(g0, g2, S), mul(g0, g3, S), mul(g1, g2, S), mul(g1, g3, S), mul(g2, g3, S)]
    E = mul(ep, em, S)
    blades = GA.all_blades(6)
    idx = {b: i for i, b in enumerate(blades)}
    nb = len(blades)
    gens = lor + [E]
    ok = ok and nb == 64 and len(gens) == 7
    # joint centraliser of the six Lorentz bivectors and E, as the kernel of a linear map
    A = [[F(0)] * nb for _ in range(nb * len(gens))]
    for n, L in enumerate(gens):
        for b in blades:
            c = sub(mul({b: F(1)}, L, S), mul(L, {b: F(1)}, S))
            for bb, v in c.items():
                A[n * nb + idx[bb]][idx[b]] = v
    ok = ok and GA.mat_rank(A) == 60 and nb - GA.mat_rank(A) == 4

    def inv(b, with_e=True):
        x = {b: F(1)}
        return all(GA.commutes(x, L, S) for L in lor) and (not with_e or GA.commutes(x, E, S))

    def rev_odd(b):
        x = {b: F(1)}
        return GA.eq(GA.reverse(x), GA.neg(x))

    central = [b for b in blades if inv(b)]
    ok = ok and central == [(), (1, 5), (0, 2, 3, 4), (0, 1, 2, 3, 4, 5)]
    ok = ok and [rev_odd(b) for b in central] == [False, True, False, True]
    odd = [b for b in blades if rev_odd(b)]
    by_grade = {g: sum(1 for b in odd if len(b) == g) for g in range(7)}
    ok = ok and len(odd) == 36 and by_grade == {0: 0, 1: 0, 2: 15, 3: 20, 4: 0, 5: 0, 6: 1}
    ok = ok and [b for b in odd if inv(b)] == [(1, 5), (0, 1, 2, 3, 4, 5)]
    # the 36 by grade and by the number of vectors of the added plane: 6 + 8 + 1, 4 + 12 + 4, 1
    tab = {}
    for b in odd:
        key = (len(b), sum(1 for i in b if i in (1, 5)))
        tab[key] = tab.get(key, 0) + 1
    ok = ok and tab == {(2, 0): 6, (2, 1): 8, (2, 2): 1, (3, 0): 4, (3, 1): 12, (3, 2): 4, (6, 2): 1}
    # the vectors: the Lorentz-invariant ones are e_+ and e_-, and neither commutes with E
    vec_inv = [b for b in blades if len(b) == 1 and inv(b, with_e=False)]
    ok = ok and vec_inv == [(1,), (5,)] and not any(GA.commutes({b: F(1)}, E, S) for b in vec_inv)
    # the null vectors of the added plane have weights +1 and -1 under E
    npl, nmi = GA.add(ep, em), sub(ep, em)
    ok = ok and GA.eq(sub(mul(E, npl, S), mul(npl, E, S)), GA.scal(-2, npl))
    ok = ok and GA.eq(sub(mul(E, nmi, S), mul(nmi, E, S)), GA.scal(2, nmi))
    ok = ok and curvature_operator_counts() == (2, 16, 20, 16, 17, True, False)
    GA.check("(iv) Cl(2,4): the centraliser of the Lorentz bivectors and E is span{1, I_4, E, I_4 E}, dimension "
             "4; of the 36 elements odd under reversion (15 + 20 + 1) two are in it; no vector is; the linear "
             "maps of the bivectors of Cl(1,3): commutant of the Lorentz action 2, cyclic identity leaves 20", ok)
    return ok


def curvature_operator_counts():
    """The 36 components of a linear map M of the bivectors of Cl(1,3), M(B_C) = sum_A m[A][C] B_A.
    Returns (dimension of the commutant of the six Lorentz actions B -> (L B - B L)/2, rank of the cyclic
    identity, dimension of its solutions, rank with the functional tr(M o I_4) added, rank with tr(M) added,
    whether the identity map satisfies the cyclic identity, whether the duality map does)."""
    premise(EINS)
    S4 = GA.sig(1, 3)
    e = [gen(a) for a in range(4)]
    pairs = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    B = [mul(e[a], e[b], S4) for a, b in pairs]
    key = [tuple(pairs[A]) for A in range(6)]

    def comps(x):
        return [x.get(k, F(0)) for k in key]

    def half(x, y, sgn):
        return GA.scal(F(1, 2), GA.add(mul(x, y, S4), GA.scal(sgn, mul(y, x, S4))))

    # the six Lorentz actions as 6 x 6 matrices, and the duality B -> I_4 B
    acts = [[comps(half(L, B[C], -1)) for C in range(6)] for L in B]          # acts[L][C][A]
    I4 = mul(mul(e[0], e[1], S4), mul(e[2], e[3], S4), S4)
    dual = [comps(mul(I4, B[C], S4)) for C in range(6)]                       # dual[C][A]
    idx = lambda A, C: 6 * A + C
    rows = []
    for act in acts:
        # (M a - a M)[A][C] = sum_D m[A][D] a[D][C] - a[A][D] m[D][C], with a[A][C] = act[C][A]
        for A in range(6):
            for C in range(6):
                row = [F(0)] * 36
                for Dd in range(6):
                    row[idx(A, Dd)] += act[C][Dd]
                    row[idx(Dd, C)] -= act[Dd][A]
                rows.append(row)
    commutant = 36 - GA.mat_rank(rows)

    def apply(m, x):                      # M on a bivector x
        out = {}
        cx = comps(x)
        for C in range(6):
            for A in range(6):
                if cx[C] and m[A][C]:
                    out = GA.add(out, GA.scal(cx[C] * m[A][C], B[A]))
        return out

    def cyclic(m):
        vals = []
        for a in range(4):
            for b in range(a + 1, 4):
                for c in range(b + 1, 4):
                    v = GA.add(half(apply(m, mul(e[a], e[b], S4)), e[c], -1),
                               half(apply(m, mul(e[b], e[c], S4)), e[a], -1),
                               half(apply(m, mul(e[c], e[a], S4)), e[b], -1))
                    vals += [v.get((d,), F(0)) for d in range(4)]
        return vals

    unit = lambda A, C: [[F(1) if (r, c) == (A, C) else F(0) for c in range(6)] for r in range(6)]
    cols = [cyclic(unit(A, C)) for A in range(6) for C in range(6)]
    cyc = [[cols[n][r] for n in range(36)] for r in range(16)]
    rank_cyc = GA.mat_rank(cyc)
    tr_dual = [F(0)] * 36                 # tr(M o dual) = sum_{A,C} m[A][C] dual[A][C]
    tr_id = [F(0)] * 36
    for A in range(6):
        tr_id[idx(A, A)] = F(1)
        for C in range(6):
            tr_dual[idx(A, C)] = dual[A][C]
    ident = [[F(1) if r == c else F(0) for c in range(6)] for r in range(6)]
    dual_m = [[dual[C][A] for C in range(6)] for A in range(6)]
    return (commutant, rank_cyc, 36 - rank_cyc, GA.mat_rank(cyc + [tr_dual]), GA.mat_rank(cyc + [tr_id]),
            not any(cyclic(ident)), not any(cyclic(dual_m)))


# ---------------------------------------------------------------- (v) modules and regulated sums
def _monomials(n):
    return [k for k in product(range(n + 1), repeat=4) if sum(k) == n]


def _kernel_dim(n, j):
    """Dimension of the homogeneous polynomials of degree n killed by box^j."""
    dom = _monomials(n)
    if n < 2 * j:
        return len(dom)
    cod = _monomials(n - 2 * j)
    cidx = {k: i for i, k in enumerate(cod)}
    M = [[F(0)] * len(dom) for _ in cod]
    for c, k in enumerate(dom):
        for kk, v in box({k: F(1)}, j).items():
            M[cidx[kk]][c] = v
    return len(dom) - GA.mat_rank(M)


def _reg_sum(mult, L, m):
    """sum over 1 <= k <= L of mult(k) k (1 - k^2/L^2)^m."""
    return sum(mult(k) * k * (1 - F(k * k, L * L)) ** m for k in range(1, L + 1))


def check_weight_zero_module_and_the_regulated_sums_of_the_content():
    premise(ATTM)
    ok = True
    for n in range(0, 7):
        harm = _kernel_dim(n, 1)
        biharm = _kernel_dim(n, 2)
        ok = ok and harm == (n + 1) ** 2
        ok = ok and biharm == (1 if n == 0 else 2 * n * n + 2)
        # the same count as energies k - 1 and k + 1 of multiplicity k^2
        ok = ok and biharm == (n + 1) ** 2 + ((n - 1) ** 2 if n >= 2 else 0)
    # regulated zero-point sums, cut-off f = (1 - x^2)^m, energy = degree - w (the scalar module has
    # energies k = n + 1 of multiplicity k^2, as stored; the weight-zero module energies n)
    for m_, int_x3f, int_xf in ((2, F(1, 24), F(1, 6)), (3, F(1, 40), F(1, 8))):
        for L in (5, 8, 13):
            scal = _reg_sum(lambda k: k * k, L, m_)
            zero = _reg_sum(lambda k: 2 * k * k + 2, L, m_)
            lin = sum(k * (1 - F(k * k, L * L)) ** m_ for k in range(1, L + 1))
            ok = ok and zero == 2 * scal + 2 * lin
            if m_ == 2:
                ok = ok and lin == F(L * L, 6) - F(1, 12) - F(1, 12 * L * L)
                ok = ok and scal == F(L ** 4, 24) - F(1, 8) + F(1, 12 * L * L)
    # so, with the factor 1/2 of the zero-point energy, the coefficients of (L^4, L^2) per field are
    # (int x^3 f / 2, 0) for the scalar module and (int x^3 f, int x f) for the weight-zero module
    ok = ok and (F(1, 4) - F(2, 6) + F(1, 8), F(1, 2) - F(2, 4) + F(1, 6)) == (F(1, 24), F(1, 6))
    # content: L^4 coefficient (1/2)(2 N_V + N_S + 2 N_Z - 2 N_W) int x^3 f and
    # L^2 coefficient -(N_V - N_W/4 - N_Z) int x f
    def l4(nv, nw, ns, nz):
        return F(1, 2) * (2 * nv + ns + 2 * nz - 2 * nw)

    def l2(nv, nw, ns, nz):
        return -(nv - F(nw, 4) - nz)

    ok = ok and l4(12, 48, 72, 0) == 0 and l4(12, 48, 0, 36) == 0 and l4(12, 48, 8, 36) == 4
    ok = ok and l2(12, 48, 0, 0) == 0 and l2(12, 48, 0, 36) == 36 and l2(12, 48, 72, 0) == 0
    # the four conditions together (two anomaly weights, L^4, L^2) force no weight-zero scalar:
    # (n0, n_weyl, n') = (0, 4, 3) n_1 from the first three, and L^2 then reads 3 n_1 = 0
    ok = ok and l2(1, 4, 0, 3) == 3 and l4(1, 4, 0, 3) == 0
    GA.check("(v) biharmonic polynomials of degree n: 2 n^2 + 2 (1 at n = 0), harmonic (n + 1)^2; regulated "
             "sums: the weight-zero module is two scalar modules plus sum k f; content (12, 48, 0, 36): L^4 "
             "coefficient 0, L^2 coefficient +36 int x f", ok)
    return ok


# ---------------------------------------------------------------- (vi) the trace on the Robertson-Walker field
N = 10


def _d(x):
    return [x[k + 1] * (k + 1) for k in range(len(x) - 1)] + [F(0)]


def _m(x, y):
    return GA.ps_mul(x, y, N)


def _lin(*terms):
    out = [F(0)] * N
    for c, x in terms:
        out = [o + c * v for o, v in zip(out, x)]
    return out


def _rw_series(a):
    """Truncated series in conformal time for a scale factor a, with s = log a, E = 24 H^2 addot/a and
    R = 6 (addot/a + H^2) as stored: returns a^4 E, a^4 box R and the first, second and fourth derivatives
    of s."""
    ainv = GA.ps_inv(a, N)
    s1 = _m(_d(a), ainv)
    s2 = _d(s1)
    s4 = _d(_d(s2))
    a2, a2inv = _m(a, a), _m(ainv, ainv)
    H2 = _m(_m(s1, s1), a2inv)
    q = _m(s2, a2inv)
    R = _lin((6, q), (6, H2))
    Eul = _lin((24, _m(H2, q)))
    a4 = _m(a2, a2)
    boxR = _m(_m(a2inv, a2inv), _d(_m(a2, _d(R))))
    return _m(a4, Eul), _m(a4, boxR), s1, s2, s4


def check_trace_on_the_robertson_walker_field_is_fourth_order_in_the_logarithm_of_the_scale_factor():
    premise(ANOM)
    premise(SLIC)
    premise(PLAN)
    ok = True
    keep = N - 2             # the truncated series are exact through this many coefficients, and no further
    samples = (([F(3), F(1, 2), F(-1, 3), F(2, 5), F(1, 7), F(-1, 4), F(1, 9), F(2, 11), F(1, 13), F(-3, 17)],
                (F(-1, 6), F(802, 315), F(2893, 7560))),
               ([F(1), F(2), F(1, 5), F(-1, 2), F(3, 7), F(1, 3), F(-2, 9), F(1, 11), F(5, 13), F(1, 19)],
                (F(-1728, 5), F(45576, 175), F(-7524, 175))))
    for a, lead in samples:
        a4E, a4boxR, s1, s2, s4 = _rw_series(a)
        ok = ok and (a4E[0], a4boxR[0], s4[0]) == lead
        cube = _lin((8, _d(_m(_m(s1, s1), s1))))
        rhs = _lin((6, s4), (-36, _m(_m(s1, s1), s2)))
        comb = _lin((1, a4E), (F(2, 3), a4boxR))
        ok = ok and a4E[:keep] == cube[:keep]
        ok = ok and a4boxR[:keep] == rhs[:keep] and a4boxR[:keep + 1] != rhs[:keep + 1]
        ok = ok and comb[:keep] == _lin((4, s4))[:keep] and comb[:keep + 1] != _lin((4, s4))[:keep + 1]
        # another multiple of box R does not give a linear trace
        ok = ok and _lin((1, a4E), (F(1, 3), a4boxR))[:keep] != _lin((2, s4))[:keep]
    # amplitude under (Q): Euclidean quadratic form 3 b (box s)^2, so Delta^2_s = 1/(48 pi^2 b); at
    # b = (2/3) alpha with alpha = W/(5760 pi^2): 48 pi^2 b = W/180, Delta^2_s = 180/W, and with zeta = s/2: 45/W
    amps = []
    for W in (1008, 1016):
        q2 = 48 * F(2, 3) * F(W, 5760)
        ok = ok and q2 == F(W, 180)
        amps.append(F(1, 4) / q2)
    ok = ok and amps == [F(5, 112), F(45, 1016)]
    # the stored slice formula at x_d -> 0 on the data (psi, delta, u) = (-s, -2 s, s/2): zeta = s/2
    psi, delta, u = F(-1), F(-2), F(1, 2)
    ok = ok and -psi - delta / 4 - 2 * u == F(1, 2) and delta + 4 * u == 0
    # against the stored record A_s = (2.100 +- 0.030) x 10^-9: whole parts of the ratios
    As_lo, As_hi = F(2070, 10 ** 12), F(2130, 10 ** 12)
    ratios = [amps[1] / As_hi // 1, amps[1] / As_lo // 1, amps[0] / As_hi // 1, amps[0] / As_lo // 1]
    ok = ok and ratios == [20794055, 21396781, 20959087, 21566597]
    # the value of b at which the amplitude 1/(192 pi^2 b) equals A_s, and the count 16/(pi^2 A_s) of the
    # published response formula against the stored counts
    pi_lo, pi_hi = F(314159, 10 ** 5), F(314160, 10 ** 5)
    ok = ok and [1 / (192 * pi_hi ** 2 * As_hi) // 1, 1 / (192 * pi_lo ** 2 * As_lo) // 1] == [247752, 254934]
    need_lo, need_hi = 16 / (pi_hi ** 2 * As_hi), 16 / (pi_lo ** 2 * As_lo)
    ok = ok and [need_lo // 1, need_hi // 1] == [761094533, 783160230]
    ok = ok and [need_lo // c for c in (8, 296, 888, 1008, 1016)] == [95136816, 2571265, 857088, 755054, 749108]
    GA.check("(vi) a^4 E = 8 (s'^3)', a^4 box R = 6 s'''' - 36 s'^2 s'', a^4 (E + (2/3) box R) = 4 s''''; "
             "amplitudes 45/1016 and 5/112 under the named hypotheses, between 2.0 and 2.2 x 10^7 times the "
             "stored A_s; the response count 16/(pi^2 A_s) exceeds each stored count named by more than 7 x 10^5",
             ok)
    return ok


if __name__ == "__main__":
    fns = [check_count_of_weight_zero_scalars_for_the_stored_content,
           check_powers_of_the_wave_operator_intertwine_one_weight_each,
           check_thomas_operator_twice_on_weight_zero_is_the_square_of_the_wave_operator,
           check_lorentz_invariant_weight_zero_elements_of_the_conformal_algebra,
           check_weight_zero_module_and_the_regulated_sums_of_the_content,
           check_trace_on_the_robertson_walker_field_is_fourth_order_in_the_logarithm_of_the_scale_factor]
    for fn in fns:
        fn()
    print("failures:", GA.FAILURES)
