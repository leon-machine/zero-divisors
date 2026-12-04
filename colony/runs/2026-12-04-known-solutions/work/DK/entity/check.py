"""Gauge invariance of Yang-Mills with Dirac fermions at first order and at second order on tree level: exact checks.

Cl(1,3), signature (+,-,-,-); vectors are GA elements, products of vectors by GA.dot, Clifford products by GA.mul.
Plane-wave symbol: a field factor carries a leg (colour, momentum k, polarisation u); a derivative on it gives k; a
divergence d_mu T^mu has symbol K.T with K the sum of the leg momenta; the free field equations are Q(k) = 0 on gauge
quanta and ghosts and (p - m) on the right, (p' - m') on the left, for a Dirac line (incoming p, outgoing p'), whose
bilinears have symbol (p' + m') X (p + m). Odd fields carry Grassmann labels; signs from reordering are kept.

Couplings (coefficient tensor f in both bosonic terms, generators X_a of a module, masses m):
  L1 = - f_abc ((A^b.grad) A^a).A^c + f_abc (grad cb^a . A^b) c^c + j_a . A^a,   j_a the Dirac current with X_a,
  s0 A = grad c, s0 c = 0, s0 cb = -grad.A, s0 psi = 0 (the g = 0 part of the stored field-level differential,
  B eliminated at xi = 1).
(i)   AAc sector: s0 L1 = div T with T = f_abc c^c A^a.(grad ^ A^b), on shell, at exact instances, for su(2) and for
      a totally antisymmetric bracket that violates the Jacobi identity (first order needs no Jacobi identity).
(ii)  at total momentum zero (collinear null legs) the residual is (n.u1)(n.u2)[ab(f123 + f213) - (a+b)^2(f312 + f321)]:
      first order forces total antisymmetry of f.
(iii) cb c c sector: s0 L1 = div T with T = -1/2 f_abc (grad cb^a) c^b c^c.
(iv)  fermion sector: s0(j.A) - div(j c) has symbol -(m - m')(p' + m')(p + m): zero exactly for equal masses; nonzero
      at an instance with total momentum zero and unequal masses.
(v)   Dirac line emitting two gauge quanta (annihilation channel): the part symmetric in the generators is closed for the
      free charge with no ghost and only without a contact term; the antisymmetric part is closed exactly at lambda = -1,
      with ghost components Pi(k2)/q^2 and Pi(k1)/q^2.
(vi)  two-quantum sector at (k1, k2): rank of the free charge into ghost number zero is 7 = the negative index of the
      Krein form there (11, 7); the physical space has signature (4, 0); the closed Dirac vector (each component) lies in
      ker Q_B and its Krein norm is the transverse sum.
(vii) four gauge quanta: with one leg longitudinal and three transverse legs the tree amplitude is
      (mu - 1) C + (c_s - c_t + c_u) R; it vanishes for su(2) exactly at mu = 1.
"""
from fractions import Fraction as F
from itertools import permutations, product

import GA
from tp_premise import premise

FIELD_BRST_ID = "synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent"
FREE_KREIN_ID = "synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy"
GHOST_QUANTA_ID = ("synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-"
                   "second-order")
PIN_TOTAL = -944640
RANK_ID = "synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops"

SQ = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [GA.gen(m) for m in range(4)]
RE = [GA.scal(ETA[m], E[m]) for m in range(4)]


def vec(c):
    return GA.add(*[GA.scal(F(c[m]), E[m]) for m in range(4)])


def dot(u, w):
    return GA.dot(u, w, SQ)


def mul(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.mul(r, x, SQ)
    return r


def add(*xs):
    return GA.add(*xs)


def sc(c, x):
    return GA.scal(F(c), x)


# ------------------------------------------------------------------ colour
def eps3(a, b, c):
    if len({a, b, c}) < 3:
        return 0
    return 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1


def antisym_from(table):
    """Totally antisymmetric tensor with f(i,j,k) = table[(i,j,k)] for i < j < k."""
    def f(a, b, c):
        if len({a, b, c}) < 3:
            return 0
        srt = tuple(sorted((a, b, c)))
        perm = [srt.index(x) for x in (a, b, c)]
        inv = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
        return table.get(srt, 0) * (-1 if inv % 2 else 1)
    return f


# a totally antisymmetric bracket on five generators that is not a Lie bracket (every one on four generators is one)
NONLIE = antisym_from({(0, 1, 2): 1, (2, 3, 4): 1})


def jacobi_defect(f, n):
    worst = 0
    for a, b, c, d in product(range(n), repeat=4):
        v = sum(f(a, b, e) * f(e, c, d) + f(b, c, e) * f(e, a, d) + f(c, a, e) * f(e, b, d) for e in range(n))
        worst = max(worst, abs(v))
    return worst


# ------------------------------------------------------------------ first order, bosonic sectors
def L_A3(f, legs):
    """Symbol of -f_abc ((A^b.grad)A^a).A^c on three legs (colour, k, u) in the A slots."""
    tot = F(0)
    for la, lb, lc in permutations(legs):
        tot += -f(la[0], lb[0], lc[0]) * dot(lb[2], la[1]) * dot(la[2], lc[2])
    return tot


def s0L1_AAc(f, g1, g2, gh):
    """Symbol of s0 L1 on two gauge legs and one ghost leg (colour, k)."""
    val = L_A3(f, [g1, g2, (gh[0], gh[1], gh[1])])          # s0 A = grad c: the ghost leg in an A slot, u -> k
    for gj, gi in ((g1, g2), (g2, g1)):                      # s0 cb = -grad.A in f (grad cb^a . A^b) c^c
        val += f(gj[0], gi[0], gh[0]) * (-dot(gj[1], gj[2])) * dot(gj[1], gi[2])
    return val


def T_AAc(f, g1, g2, gh):
    """Symbol of T = f_abc c^c A^a.(grad ^ A^b), a vector: A^a.(grad^A^b) -> (u_a.k_b) u_b - (u_a.u_b) k_b."""
    out = {}
    for ga, gb in ((g1, g2), (g2, g1)):
        term = add(sc(dot(ga[2], gb[1]), gb[2]), sc(-dot(ga[2], gb[2]), gb[1]))
        out = add(out, sc(f(ga[0], gb[0], gh[0]), term))
    return out


NULLS = [[5, 3, 4, 0], [13, 5, 0, 12], [3, -2, -2, 1], [9, 1, 4, -8], [7, -2, 3, 6], [11, 2, -6, 9]]
POLS = [[1, 2, -1, 3], [2, 0, 1, -1], [0, 1, 1, 1], [3, -1, 2, 0]]


def first_order_instances():
    out = []
    for i, j, l in ((0, 1, 2), (3, 4, 5), (1, 3, 5), (2, 0, 4)):
        for pa, pb in ((0, 1), (2, 3), (1, 2)):
            out.append((vec(NULLS[i]), vec(NULLS[j]), vec(NULLS[l]), vec(POLS[pa]), vec(POLS[pb])))
    return out


def check_first_order_gauge_ghost_sector_is_a_divergence_on_shell():
    premise(FIELD_BRST_ID)
    ok = True
    for x in NULLS:
        ok = ok and dot(vec(x), vec(x)) == 0
    for f, n, inst in ((eps3, 3, first_order_instances()), (NONLIE, 5, first_order_instances()[:3])):
        for k1, k2, k3, u1, u2 in inst:
            K = add(k1, k2, k3)
            for a1, a2, a3 in product(range(n), repeat=3):
                g1, g2, gh = (a1, k1, u1), (a2, k2, u2), (a3, k3)
                lhs = s0L1_AAc(f, g1, g2, gh)
                rhs = dot(K, T_AAc(f, g1, g2, gh))
                ok = ok and lhs == rhs
    GA.check("AAc sector: s0 L1 = div T on shell, su(2) and a non-Lie antisymmetric bracket", ok)
    # the non-Lie bracket really violates Jacobi, su(2) does not
    GA.check("Jacobi defect: su(2) 0, the non-Lie bracket 1", jacobi_defect(eps3, 3) == 0
             and jacobi_defect(NONLIE, 5) == 1)
    # pinned instance
    k1, k2, k3, u1, u2 = first_order_instances()[0]
    val = s0L1_AAc(eps3, (0, k1, u1), (1, k2, u2), (2, k3))
    GA.check("pinned value of s0 L1 at the first instance, colours (0,1,2): %s" % val, val == F(-1629))
    # a non-antisymmetric f fails off the collinear locus too
    fbad = lambda a, b, c: eps3(a, b, c) + (1 if (a, b, c) == (0, 1, 2) or (a, b, c) == (1, 0, 2) else 0)
    k1, k2, k3, u1, u2 = first_order_instances()[0]
    K = add(k1, k2, k3)
    diff = s0L1_AAc(fbad, (0, k1, u1), (1, k2, u2), (2, k3)) - dot(K, T_AAc(fbad, (0, k1, u1), (1, k2, u2), (2, k3)))
    GA.check("a bracket symmetric in one pair leaves residual %s" % diff, diff == F(4434))
    return ok


def check_first_order_forces_total_antisymmetry_at_zero_total_momentum():
    premise(FIELD_BRST_ID)
    n = vec([5, 3, 4, 0])
    u1, u2 = vec(POLS[0]), vec(POLS[1])
    N = dot(n, u1) * dot(n, u2)
    table = {}
    vals = [3, -1, 4, 1, -5, 9, 2, 6, -5, 3, 5, -8, 9, 7, -9, 3, 2, 3, 8, -4, 6, 2, -6, 4, 3, 3, 8]
    for idx, t in enumerate(product(range(3), repeat=3)):
        table[t] = vals[idx]
    fgen = lambda a, b, c: table[(a, b, c)]
    ok = N != 0
    rows = []
    total = F(0)
    for a, b in ((1, 1), (1, -2), (2, 3), (-3, 1)):
        k1, k2, k3 = sc(a, n), sc(b, n), sc(-(a + b), n)
        for c1, c2, c3 in product(range(3), repeat=3):
            X = fgen(c1, c2, c3) + fgen(c2, c1, c3)
            Y = fgen(c3, c1, c2) + fgen(c3, c2, c1)
            val = s0L1_AAc(fgen, (c1, k1, u1), (c2, k2, u2), (c3, k3))
            ok = ok and val == N * (a * b * X - (a + b) ** 2 * Y)
            total += val * (1 + c1 + 3 * c2 + 9 * c3)
        rows.append([a * b, -(a + b) ** 2])
    ok = ok and rows == [[1, -4], [-2, -1], [6, -25], [-3, -4]]
    GA.check("weighted sum of the residuals of the generic tensor: %s" % total, total == F(PIN_TOTAL))
    # two of the configurations already give independent equations: f must be antisymmetric in each pair
    ok = ok and GA.mat_rank(GA.frac_matrix(rows[:2])) == 2
    # with su(2) the residual vanishes at all these configurations
    for a, b in ((1, 1), (1, -2), (2, 3)):
        k1, k2, k3 = sc(a, n), sc(b, n), sc(-(a + b), n)
        for c in product(range(3), repeat=3):
            ok = ok and s0L1_AAc(eps3, (c[0], k1, u1), (c[1], k2, u2), (c[2], k3)) == 0
    GA.check("zero total momentum: residual N(ab X - (a+b)^2 Y), N = %s; forces X = Y = 0" % N, ok and N == F(18))
    return ok


def check_antighost_ghost_ghost_sector_is_a_divergence():
    premise(FIELD_BRST_ID)
    ok = True
    for f, n in ((eps3, 3), (NONLIE, 5)):
        for i, j, l in ((0, 1, 2), (3, 4, 5), (5, 0, 3)):
            kb, kx, ky = vec(NULLS[i]), vec(NULLS[j]), vec(NULLS[l])
            K = add(kb, kx, ky)
            for a, b, c in product(range(n), repeat=3):
                # Grassmann order theta_cb theta_x theta_y; s0 passes the odd cb: s0[(grad cb.A)c] = -(grad cb.grad c)c
                legs = {1: (b, kx), 2: (c, ky)}
                lhs = F(0)
                rhs = F(0)
                for s1, s2 in ((1, 2), (2, 1)):
                    sign = 1 if (s1, s2) == (1, 2) else -1
                    lhs += sign * (-f(a, legs[s1][0], legs[s2][0])) * dot(kb, legs[s1][1])
                    rhs += sign * F(-1, 2) * f(a, legs[s1][0], legs[s2][0]) * dot(K, kb)
                ok = ok and lhs == rhs
    GA.check("cb c c sector: s0 L1 = div(-1/2 f (grad cb) c c) on shell", ok)
    return ok


# ------------------------------------------------------------------ first order, fermion sector
def sandwich(pp, mp, X, p, m):
    return mul(add(pp, GA.sc(mp)), X, add(p, GA.sc(m)))


def check_fermion_current_divergence_is_the_mass_difference():
    premise(FIELD_BRST_ID)
    ok = True
    cases = [([5, 1, 2, 2], 4, [5, 4, 0, 0], 3), ([5, 1, 2, 2], 4, [-5, 1, 2, 2], 4), ([5, 4, 0, 0], 3, [5, 0, 0, 4], 3),
             ([F(25, 6), F(7, 6), 0, 0], 4, [3, 0, 0, 0], 3)]
    for pc, m, ppc, mp in cases:
        p, pp = vec(pc), vec(ppc)
        ok = ok and dot(p, p) == m * m and dot(pp, pp) == mp * mp
        div = sandwich(pp, mp, GA.sub(p, pp), p, m)
        ok = ok and GA.eq(div, sc(m - mp, sandwich(pp, mp, GA.sc(1), p, m)))
        ok = ok and ((m == mp) == GA.is_zero(div))
    # the last case has p - p' + k = 0 with k = p' - p null: the residual is not a divergence there
    p, pp = vec(cases[3][0]), vec(cases[3][2])
    k = GA.sub(pp, p)
    ok = ok and dot(k, k) == 0
    res = sandwich(pp, 3, GA.sc(1), p, 4)
    GA.check("fermion sector: div j = (m - m')(p'+m')(p+m); unequal masses at K = 0 leave %s" % sorted(res.items()),
             ok and res.get((), F(0)) == F(49, 2))
    return ok


# ------------------------------------------------------------------ second order: Dirac line, two gauge quanta
P_IN, P_OUT, MASS = vec([5, 1, 2, 2]), vec([-5, 1, 2, 2]), 4
K1, K2 = vec([5, 3, 4, 0]), vec([5, -3, -4, 0])
Q2 = 2 * dot(K1, K2)
TRANS = [E[3], sc(F(1, 5), vec([0, 4, -3, 0]))]


def Pi(X):
    return sandwich(P_OUT, MASS, X, P_IN, MASS)


def G1(u, w):
    return sc(F(1) / (-2 * dot(P_IN, K1)), mul(w, add(GA.sub(P_IN, K1), GA.sc(MASS)), u))


def G2(u, w):
    return sc(F(1) / (-2 * dot(P_IN, K2)), mul(u, add(GA.sub(P_IN, K2), GA.sc(MASS)), w))


def Vcubic(u, w):
    return add(sc(dot(u, w), GA.sub(K1, K2)), sc(dot(u, add(K1, sc(2, K2))), w), sc(-dot(w, add(sc(2, K1), K2)), u))


def Gsym(u, w, nu=0):
    return add(sc(F(1, 2), add(G1(u, w), G2(u, w))), GA.sc(-nu * dot(u, w)))


def Ganti(u, w, lam):
    return add(sc(F(1, 2), GA.sub(G2(u, w), G1(u, w))), sc(F(lam) / Q2, Vcubic(u, w)))


def closed(Mf, al, be):
    """Criterion (iii)(a) of the ghost-quanta result, Clifford-valued: M(k1, w) = -al (k2.w), M(u, k2) = be (k1.u)."""
    ok = True
    for w in E:
        ok = ok and GA.eq(Pi(Mf(K1, w)), sc(-dot(K2, w), al)) and GA.eq(Pi(Mf(w, K2)), sc(dot(K1, w), be))
    return ok


def check_dirac_line_symmetric_part_is_closed_without_ghost_and_without_contact_term():
    premise(GHOST_QUANTA_ID)
    ok = dot(P_IN, P_IN) == MASS ** 2 and dot(P_OUT, P_OUT) == MASS ** 2
    ok = ok and GA.eq(GA.sub(P_IN, P_OUT), add(K1, K2)) and dot(K1, K1) == 0 and dot(K2, K2) == 0
    ok = ok and closed(lambda u, w: Gsym(u, w), {}, {})
    bad = Pi(Gsym(K1, E[1], 1))
    ok = ok and not closed(lambda u, w: Gsym(u, w, 1), {}, {})
    GA.check("Dirac line, symmetric part: closed with no ghost; a contact term nu = 1 leaves %s" % bad.get((), 0),
             ok and bad.get((), F(0)) == F(-54))
    return ok


def check_dirac_line_antisymmetric_part_is_closed_exactly_at_minus_one_with_ghost_components():
    premise(GHOST_QUANTA_ID)
    al = sc(F(1) / Q2, Pi(K2))
    be = sc(F(1) / Q2, Pi(K1))
    ok = GA.eq(be, GA.neg(al))                       # current conservation: Pi(k1 + k2) = 0
    # the contractions for every lambda: (1 + lam) Pi(w) - lam (k2.w) Pi(k1)/q^2 and -(1 + lam) Pi(u) + lam (k1.u) Pi(k2)/q^2
    for lam in (-1, 0, 2, F(-1, 3)):
        for w in E:
            ok = ok and GA.eq(Pi(Ganti(K1, w, lam)), add(sc(1 + lam, Pi(w)), sc(-lam * dot(K2, w) / Q2, Pi(K1))))
            ok = ok and GA.eq(Pi(Ganti(w, K2, lam)), add(sc(-1 - lam, Pi(w)), sc(lam * dot(K1, w) / Q2, Pi(K2))))
            ok = ok and GA.eq(Pi(G1(K1, w)), GA.neg(Pi(w))) and GA.eq(Pi(G2(K1, w)), Pi(w))
    ok = ok and closed(lambda u, w: Ganti(u, w, -1), al, be)
    for lam in (0, 1, -2, F(-1, 2)):
        ok = ok and not closed(lambda u, w, l=lam: Ganti(u, w, l), al, be)
        # no ghost components close it either: the w-part (1 + lam) w survives
        r = GA.sub(Pi(Ganti(K1, E[3], lam)), sc(-dot(K2, E[3]), al))
        ok = ok and GA.eq(r, sc(1 + lam, Pi(E[3])))
    GA.check("Dirac line, antisymmetric part: closed exactly at lambda = -1; alpha scalar part %s"
             % al.get((), 0), ok and al.get((), F(0)) == F(22, 25))
    return ok


# ------------------------------------------------------------------ the two-quantum sector: rank, positivity, norm
def two_quantum_sector():
    """V^0 basis: (mu, nu) for |g_mu>_1 |g_nu>_2, then 'ccb' = c1 cb2, 'cbc' = cb1 c2; V^-1: |g_mu>_1 cb2, cb1 |g_nu>_2."""
    idx = [(mu, nu) for mu in range(4) for nu in range(4)] + ["ccb", "cbc"]
    pos = {b: i for i, b in enumerate(idx)}
    n0 = len(idx)
    G = [[F(0)] * n0 for _ in range(n0)]
    for (mu, nu) in idx[:16]:
        for (rh, si) in idx[:16]:
            G[pos[(mu, nu)]][pos[(rh, si)]] = F(dot(E[mu], E[rh]) * dot(E[nu], E[si]))
    G[pos["ccb"]][pos["cbc"]] = G[pos["cbc"]][pos["ccb"]] = F(1)
    kc1 = [ETA[m] * dot(K1, E[m]) for m in range(4)]      # k = sum kc[m] g_m
    kc2 = [ETA[m] * dot(K2, E[m]) for m in range(4)]
    cols = []
    for mu in range(4):                                    # Q_B(|g_mu> cb2) = -(k1.g_mu) c1 cb2 + |g_mu>|k2>
        v = [F(0)] * n0
        v[pos["ccb"]] = -dot(K1, E[mu])
        for nu in range(4):
            v[pos[(mu, nu)]] += kc2[nu]
        cols.append(v)
    for nu in range(4):                                    # Q_B(cb1 |g_nu>) = |k1>|g_nu> + (k2.g_nu) cb1 c2
        v = [F(0)] * n0
        v[pos["cbc"]] = dot(K2, E[nu])
        for mu in range(4):
            v[pos[(mu, nu)]] += kc1[mu]
        cols.append(v)
    # Q_B on V^0 into V^1 (basis c1|g_nu>, |g_mu> c2)
    Q01 = [[F(0)] * n0 for _ in range(8)]
    for (mu, nu) in idx[:16]:
        Q01[nu][pos[(mu, nu)]] += -dot(K1, E[mu])
        Q01[4 + mu][pos[(mu, nu)]] += -dot(K2, E[nu])
    for nu in range(4):
        Q01[nu][pos["ccb"]] += -kc2[nu]                    # Q_B(c1 cb2) = -c1 |k2>
    for mu in range(4):
        Q01[4 + mu][pos["cbc"]] += kc1[mu]                 # Q_B(cb1 c2) = |k1> c2
    return idx, pos, G, cols, Q01


def check_two_quantum_rank_condition_and_closed_dirac_vector_norm():
    premise(FREE_KREIN_ID)
    premise(RANK_ID)
    premise(GHOST_QUANTA_ID)
    idx, pos, G, cols, Q01 = two_quantum_sector()
    n0 = len(idx)
    sigV0 = GA.congruence_signature(G)
    r = GA.mat_rank(cols)
    # nilpotency on V^-1 -> V^1 and self-consistency
    ok = all(sum(Q01[i][j] * c[j] for j in range(n0)) == 0 for c in cols for i in range(8))
    # the rank rule: H^0 has signature (p - r, q - r); compare with the form on ker Q01 directly
    ker = GA.field_kernel(Q01)
    Gk = [[sum(a[i] * G[i][j] * b[j] for i in range(n0) for j in range(n0)) for b in ker] for a in ker]
    sigK = GA.congruence_signature(Gk)
    ok = ok and sigV0 == (11, 7, 0) and r == 7 and len(ker) == 11 and sigK == (4, 0, 7)
    # the closed Dirac vector, each Clifford component: Psi = M + al c1 cb2 + be cb1 c2 with M^{mu nu} = M(g^mu, g^nu)
    al = sc(F(1) / Q2, Pi(K2))
    be = sc(F(1) / Q2, Pi(K1))
    Mfull = {(mu, nu): Pi(Ganti(RE[mu], RE[nu], -1)) for mu in range(4) for nu in range(4)}
    blades = GA.all_blades(4)
    total = F(0)
    for b in blades:
        psi = [F(0)] * n0
        for (mu, nu) in idx[:16]:
            psi[pos[(mu, nu)]] = Mfull[(mu, nu)].get(b, F(0))
        psi[pos["ccb"]] = al.get(b, F(0))
        psi[pos["cbc"]] = be.get(b, F(0))
        ok = ok and all(sum(Q01[i][j] * psi[j] for j in range(n0)) == 0 for i in range(8))
        norm = sum(psi[i] * G[i][j] * psi[j] for i in range(n0) for j in range(n0))
        trans = sum(Pi(Ganti(x, y, -1)).get(b, F(0)) ** 2 for x in TRANS for y in TRANS)
        ok = ok and norm == trans
        # without its ghost components the same vector is not closed
        if al.get(b, F(0)) != 0:
            psi[pos["ccb"]] = F(0)
            psi[pos["cbc"]] = F(0)
            ok = ok and any(sum(Q01[i][j] * psi[j] for j in range(n0)) != 0 for i in range(8))
        total += trans
    GA.check("two quanta: V^0 (11,7), rank 7, H^0 (4,0); closed Dirac vector, norm = transverse sum, total %s" % total,
             ok and total == F(3472579, 99225))
    return ok


# ------------------------------------------------------------------ second order: four gauge quanta
def V3(ka, ua, kb, ub):
    return add(sc(dot(ua, ub), GA.sub(ka, kb)), sc(dot(ua, add(ka, sc(2, kb))), ub), sc(-dot(ub, add(sc(2, ka), kb)), ua))


def four_parts(k, u):
    """The unit-colour parts: exchange and contact for the s, t, u structures."""
    d = lambda i, j: dot(u[i], u[j])
    ex = lambda i, j, l, n: dot(V3(k[i], u[i], k[j], u[j]), V3(k[l], u[l], k[n], u[n])) / (2 * dot(k[i], k[j]))
    exch = (ex(0, 1, 2, 3), ex(0, 2, 1, 3), ex(0, 3, 1, 2))
    cont = (d(0, 2) * d(1, 3) - d(0, 3) * d(1, 2), d(0, 1) * d(2, 3) - d(0, 3) * d(1, 2),
            d(0, 1) * d(2, 3) - d(0, 2) * d(1, 3))
    return exch, cont


def amp_from(parts, c, mu):
    exch, cont = parts
    return sum(c[x] * (exch[x] + mu * cont[x]) for x in range(3))


def four_amp(k, u, c, mu):
    return amp_from(four_parts(k, u), c, mu)


def colour4(f, a, n):
    cs = sum(f(a[0], a[1], e) * f(a[2], a[3], e) for e in range(n))
    ct = sum(f(a[0], a[2], e) * f(a[1], a[3], e) for e in range(n))
    cu = sum(f(a[0], a[3], e) * f(a[1], a[2], e) for e in range(n))
    return cs, ct, cu


FOUR_K = [vec([5, 3, 4, 0]), vec([5, -3, -4, 0]), vec([-5, 3, 0, 4]), vec([-5, -3, 0, -4])]
FOUR_T = [[E[3], vec([0, 4, -3, 0])], [E[3], vec([0, 4, -3, 0])], [E[2], vec([0, 4, 0, -3])],
          [E[2], vec([0, 4, 0, -3])]]


def R234(k, e):
    """The cubic vertex of legs 2, 3, 4: (e3.e4)((k3-k4).e2) + (e4.e2)((k4-k2).e3) + (e2.e3)((k2-k3).e4)."""
    return (dot(e[2], e[3]) * dot(GA.sub(k[2], k[3]), e[1]) + dot(e[3], e[1]) * dot(GA.sub(k[3], k[1]), e[2])
            + dot(e[1], e[2]) * dot(GA.sub(k[1], k[2]), e[3]))


def contact(k, e, c):
    cs, ct, cu = c
    d = lambda i, j: dot(e[i], e[j])
    return cs * (d(0, 2) * d(1, 3) - d(0, 3) * d(1, 2)) + ct * (d(0, 1) * d(2, 3) - d(0, 3) * d(1, 2)) \
        + cu * (d(0, 1) * d(2, 3) - d(0, 2) * d(1, 3))


def check_four_gauge_quanta_ward_identity_fixes_the_quartic_term_and_needs_jacobi():
    premise(FREE_KREIN_ID)
    premise(FIELD_BRST_ID)
    k = FOUR_K
    ok = all(dot(x, x) == 0 for x in k) and GA.is_zero(add(*k))
    perp = []
    for j in range(4):
        for e in FOUR_T[j]:
            ok = ok and dot(k[j], e) == 0 and e.get((0,), F(0)) == 0
        perp.append([k[j]] + FOUR_T[j])                   # a basis of the orthogonal of k_j
    # A(k1, e2, e3, e4) = (cs - ct + cu) R(2,3,4) + (mu - 1) Contact(k1, e2, e3, e4) for e_j in the orthogonal of k_j
    parts = {}
    for e2, e3, e4 in product(range(3), repeat=3):
        u = [k[0], perp[1][e2], perp[2][e3], perp[3][e4]]
        parts[(e2, e3, e4)] = (four_parts(k, u), R234(k, u))
    for (pt, R) in parts.values():
        for x in range(3):
            ok = ok and pt[0][x] + pt[1][x] == (1, -1, 1)[x] * R
    for (pt, R) in parts.values():
        for c in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 3)):
            for mu in (1, 2, F(1, 3)):
                ok = ok and amp_from(pt, c, mu) == (c[0] - c[1] + c[2]) * R + (mu - 1) * sum(
                    c[x] * pt[1][x] for x in range(3))
    # converse: C_s - C_t + C_u = 0 at e1 = k1; rank [R, C_s, C_t, C_u] = 3 and rank [C_s, C_t, C_u] = 2 over the triples
    rows4 = [[R] + list(pt[1]) for (pt, R) in parts.values()]
    ok = ok and all(r[1] - r[2] + r[3] == 0 for r in rows4)
    ok = ok and GA.mat_rank(GA.frac_matrix(rows4)) == 3 and GA.mat_rank(GA.frac_matrix([r[1:] for r in rows4])) == 2
    # su(2): zero at mu = 1 for every colour assignment; nonzero at mu = 2 somewhere
    zero1 = True
    nonzero2 = 0
    for a in product(range(3), repeat=4):
        c = colour4(eps3, a, 3)
        ok = ok and c[0] - c[1] + c[2] == 0
        for (pt, R) in parts.values():
            zero1 = zero1 and amp_from(pt, c, 1) == 0
            nonzero2 += amp_from(pt, c, 2) != 0
    # a non-Lie antisymmetric bracket: wherever the Jacobi combination is nonzero the identity fails at mu = 1
    fails = 0
    njac = 0
    pt0 = parts[(1, 1, 1)][0]
    for a in product(range(5), repeat=4):
        c = colour4(NONLIE, a, 5)
        if c[0] - c[1] + c[2] != 0:
            njac += 1
            fails += all(any(amp_from(pt, c, mu) != 0 for (pt, R) in parts.values()) for mu in (1, 2, F(1, 3)))
    u = [k[0], FOUR_T[1][0], FOUR_T[2][1], FOUR_T[3][0]]
    pin = (R234(k, u), contact(k, u, (1, 0, 0)))
    GA.check("four quanta: J R + (mu-1) Contact; su(2) zero at mu = 1, %d nonzero at mu = 2; non-Lie fails at %d of %d;"
             " R, Contact_s = %s" % (nonzero2, fails, njac, pin),
             ok and zero1 and nonzero2 == 468 and fails == njac and njac == 24 and pin == (F(12), F(12)))
    return ok and zero1


if __name__ == "__main__":
    for name in sorted(n for n in dir() if n.startswith("check_")):
        print(name, globals()[name]())
