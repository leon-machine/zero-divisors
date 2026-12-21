"""Change of lepton number by two units through exchange of a heavy neutral singlet at low energy: exact checks.

Cl(1,3), signature (+,-,-,-).  Numbers of the field theory are pairs (A, B) standing for A + B * unit, the unit
a coefficient in front of the Clifford product with square -1; the chirality element is I_4 inside the product
times that unit.  Flavour indices 0, 1, 2; doublet components 0, 1; eps the antisymmetric symbol.  Rates are
held as (rational, power of pi) and the enclosure of the temperature T_W uses rational bounds on pi.

(i)    the heavy line between two vertices of one chirality is its scalar part; the contact coefficient and the
       stored light block;
(ii)   the squared amplitudes: the scalar part of the chiral product of two null momenta, the sum over doublet
       components;
(iii)  the kinetic bookkeeping by enumeration of every process, flavour by flavour and in total;
(iv)   the rational coefficients of the cross-sections, the reaction densities and the damping rate;
(v)    the enclosure of T_W and the bound at the stored cap.
"""
from fractions import Fraction as F

import GA
from GA import add, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [GA.gen(i) for i in range(4)]
SEESAW_ID = "neutrino.seesaw-what-gauge-invariance-proves-what"
EPS = [[0, 1], [-1, 0]]
# a rational example: three flavours, two heavy singlets
Y = [[F(1), F(2)], [F(-1), F(1, 2)], [F(3), F(0)]]
MR = [F(5), F(7)]
HALF_V2 = F(9)                      # v^2 / 2 in the example
MU = [F(2), F(-3), F(5)]            # flavour potentials over T in the example


def vec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)] + [{}])


def clean(x):
    return {b: v for b, v in x.items() if v != 0}


def prod(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = mul(out, x, S)
    return clean(out)


I4 = prod(E[0], E[1], E[2], E[3])
ONE = {(): F(1)}


def cmul(x, y):
    """(A + B u)(C + D u), u u = -1, u commuting with everything."""
    a, b = x
    c, d = y
    return (clean(sub(mul(a, c, S), mul(b, d, S))), clean(add(mul(a, d, S), mul(b, c, S))))


def cadd(x, y):
    return (clean(add(x[0], y[0])), clean(add(x[1], y[1])))


def real(a):
    return (clean(a), {})


def projector(sign):
    """(1 + sign * unit * I_4) / 2."""
    return (clean(scal(F(1, 2), ONE)), clean(scal(F(sign, 2), I4)))


def kappa():
    return [[sum(Y[a][i] * Y[b][i] / MR[i] for i in range(2)) for b in range(3)] for a in range(3)]


def iso(a, b, c, d):
    return EPS[a][b] * EPS[c][d] + EPS[a][d] * EPS[c][b]


def check_heavy_line_between_vertices_of_one_chirality_and_the_contact_coefficient():
    premise(SEESAW_ID)
    k = vec((3, 1, -2, 1))
    qk = prod(k, k).get((), F(0))
    M = F(5)
    line_ok = clean(sub(prod(sub(k, scal(M, ONE)), add(k, scal(M, ONE))), scal(qk - M * M, ONE))) == {}
    PL, PR = projector(-1), projector(1)
    G5 = ({}, I4)
    alg = (cmul(G5, G5) == real(ONE) and cmul(PL, PL) == PL and cmul(PL, PR) == ({}, {})
           and cadd(cmul(G5, real(k)), cmul(real(k), G5)) == ({}, {})
           and cmul(cmul(PL, real(k)), PL) == ({}, {})
           and cmul(cmul(PL, real(add(k, scal(M, ONE)))), PL) == cmul(real(scal(M, ONE)), PL)
           and cmul(cmul(PL, real(add(k, scal(M, ONE)))), PR) == cmul(real(k), PR))
    # the exchange coefficient at invariant q and at zero
    kap = kappa()

    def kap_at(q):
        return [[sum(-Y[a][i] * Y[b][i] * MR[i] / (q - MR[i] ** 2) for i in range(2)) for b in range(3)]
                for a in range(3)]

    limit = kap_at(F(0)) == kap and kap[0][0] == F(27, 35) and kap[0][1] == F(-2, 35)
    q = F(1, 100)
    close = all(abs(kap_at(q)[a][b] - kap[a][b]) * 2499 <= sum(abs(Y[a][i] * Y[b][i]) / MR[i] for i in range(2))
                for a in range(3) for b in range(3))
    # the light block of the stored block inversion, by an exact congruence, with m_D = Y v / sqrt 2 (v^2/2 = 9)
    D = [[Y[a][i] * 3 for i in range(2)] for a in range(3)]
    full = [[F(0)] * 3 + D[a] for a in range(3)] + [[D[a][i] for a in range(3)] + [MR[i] if j == i else F(0)
                                                                                 for j in range(2)] for i in range(2)]
    U = [[F(1) if r == c else F(0) for c in range(5)] for r in range(5)]
    for a in range(3):
        for i in range(2):
            U[a][3 + i] = -D[a][i] / MR[i]
    UB = [[sum(U[r][x] * full[x][c] for x in range(5)) for c in range(5)] for r in range(5)]
    blocks = [[sum(UB[r][x] * U[c][x] for x in range(5)) for c in range(5)] for r in range(5)]
    light = [[blocks[a][b] for b in range(3)] for a in range(3)]
    seesaw = (light == [[-HALF_V2 * kap[a][b] for b in range(3)] for a in range(3)]
              and all(blocks[a][3 + i] == 0 for a in range(3) for i in range(2)) and blocks[3][3] == 5)
    ok = line_ok and qk == 3 and alg and limit and close and seesaw
    GA.check("(i) (k - M)(k + M) = Q(k) - M^2 at k = (3, 1, -2, 1), M = 5; with the chirality element I_4 times "
             "the unit in front of the product, its square is 1, it anticommutes with k, the projectors are "
             "idempotent and orthogonal, P k P = 0 and P (k + M) P = M P for one chirality and P (k + M) P' = k P' "
             "for opposite ones; for three flavours and two singlets of masses 5 and 7 the exchange coefficient "
             "sum_i Y Y M_i/(M_i^2 - q) is kappa = Y M^{-1} Y~ at q = 0 (entries 27/35, -2/35) and within "
             "q/(M^2 - q) of it at q = 1/100; the exact congruence that removes the off-diagonal block leaves "
             "the light block -(v^2/2) kappa and the heavy block unchanged", ok)
    return ok


def check_squared_amplitudes_scalar_part_of_the_chiral_product_and_the_doublet_sum():
    p1, p2 = vec((5, 3, 4, 0)), vec((3, 0, 0, -3))
    p3 = vec((2, 0, 2, 0))
    null = all(prod(p, p) == {} for p in (p1, p2, p3))
    PL = projector(-1)
    chain = cmul(cmul(PL, real(p1)), real(p2))
    s = 4 * chain[0].get((), F(0))
    unit_part = chain[1].get((), F(0))
    dot12 = prod(p1, p2).get((), F(0))
    t13 = 4 * cmul(cmul(PL, real(p1)), real(p3))[0].get((), F(0))
    # centre-of-mass average of 2 p1.p3 over the six directions +-e_j (exact for a linear function of the direction)
    w = F(4)
    q1 = (w, 0, 0, w)
    avg = sum(2 * (w * w - sgn * w * q1[j]) for j in (1, 2, 3) for sgn in (1, -1)) / 6
    total = sum(iso(a, b, c, d) ** 2 for a in range(2) for b in range(2) for c in range(2) for d in range(2))
    cross = sum(EPS[a][b] * EPS[c][d] * EPS[a][d] * EPS[c][b] for a in range(2) for b in range(2)
                for c in range(2) for d in range(2))
    sym = all(iso(a, b, c, d) == iso(a, d, c, b) == iso(c, b, a, d) for a in range(2) for b in range(2)
              for c in range(2) for d in range(2))
    ok = (null and s == 2 * dot12 and s == 30 and unit_part == 0 and t13 == 4 and avg == 2 * w * w
          and 2 * avg == 4 * w * w and total == 12 and cross == 2 and sym)
    GA.check("(ii) for null p_1 = (5, 3, 4, 0), p_2 = (3, 0, 0, -3): 4 <P p_1 p_2>_0 = 2 p_1.p_2 = 30 and the "
             "coefficient of the unit in the scalar part is zero; 2 p_1.p_3 = 4 for p_3 = (2, 0, 2, 0); in the "
             "centre-of-mass frame the average of 2 p_1.p_3 over the six directions +-e_j is half of "
             "2 p_1.p_2; the sum over the four doublet indices of (eps_ab eps_cd + eps_ad eps_cb)^2 is 12, "
             "the cross sum is 2, and the symbol is symmetric under exchange of the two rung indices and of "
             "the two lepton indices", ok)
    return ok


WEIGHT = [[F(1), F(2), F(0)], [F(5), F(3), F(1)], [F(4), F(7), F(2)]]     # not symmetric: a test of the bookkeeping


def enumerate_flows(w_first, w_second):
    """Every process on three flavours and two components.  w(fa, fb) stands for |kappa_ab|^2.  Returns the
    two reaction densities and the first-order change of the lepton number of each flavour, units T^6/pi^5."""
    lep = [(a, c) for a in range(3) for c in range(2)]
    flow = [F(0)] * 3
    gamma_a = gamma_b = F(0)
    # two lepton doublets to two conjugate rung doublets, its reverse and the two conjugate processes:
    # each reaction changes the lepton number of each of its two flavours by one unit
    for i, (fa, ca) in enumerate(lep):
        for (fb, cb) in lep[i:]:
            s_in = F(1, 2) if (fa, ca) == (fb, cb) else F(1)
            for b in range(2):
                for d in range(b, 2):
                    s_out = F(1, 2) if b == d else F(1)
                    rate = s_in * s_out * w_first(fa, fb) * iso(ca, b, cb, d) ** 2 * F(1, 16)
                    gamma_a += rate
                    for f in (fa, fb):
                        flow[f] += rate * (-2) * (MU[fa] + MU[fb])
    # a lepton doublet and a rung doublet to their conjugates, and the conjugate process: the potential is
    # that of the initial lepton doublet, and the lepton number of both flavours changes by one unit
    for (fa, ca) in lep:
        for b in range(2):
            for (fb, cb) in lep:
                for d in range(2):
                    rate = w_second(fa, fb) * iso(ca, b, cb, d) ** 2 * F(1, 32)
                    gamma_b += rate
                    for f in (fa, fb):
                        flow[f] += rate * (-2) * MU[fb]
    return gamma_a, gamma_b, flow


def check_kinetic_bookkeeping_by_enumeration_of_every_process():
    kap = kappa()
    k2 = [[kap[a][b] ** 2 for b in range(3)] for a in range(3)]
    gamma_a, gamma_b, flow = enumerate_flows(lambda a, b: k2[a][b], lambda a, b: k2[a][b])
    total = sum(flow)
    kk = [sum(k2[a]) for a in range(3)]
    tr = sum(kk)
    want_total = -3 * sum(kk[a] * MU[a] for a in range(3))
    want_flow = [-F(3, 2) * sum(k2[a][b] * (MU[a] + MU[b]) for b in range(3)) for a in range(3)]
    # the density of flavour a per unit potential is 4 T^3/pi^2, so L_a = 4 mu_a and the naive -Gamma_a L_a
    # is -3 kk_a mu_a in the same units
    naive = [-3 * kk[a] * MU[a] for a in range(3)]
    # the second class alone with weights that are not symmetric: the potential of the initial doublet
    zero = lambda a, b: F(0)
    second = enumerate_flows(zero, lambda a, b: WEIGHT[a][b])[2]
    want_second = [-F(3, 4) * sum(WEIGHT[a][b] * MU[a] + WEIGHT[b][a] * MU[b] for b in range(3))
                   for a in range(3)]
    gamma = [F(3) * kk[a] / 4 for a in range(3)]          # in units of T^3 / pi^3
    ok = (total == want_total and flow == want_flow and gamma_a == F(3, 16) * tr and gamma_b == F(3, 8) * tr
          and gamma_b == 2 * gamma_a and 2 * gamma_a + gamma_b == F(3, 4) * tr
          and total == F(-1203063, 19600) and flow[1] == F(-11271, 19600) and naive[1] == F(73881, 19600)
          and flow != naive and sum(naive) == total
          and second == want_second and second == [F(-39, 4), F(-9, 4), F(-54)]
          and gamma[0] == F(1761, 2450) and kk[0] == F(1174, 1225) and max(kk) <= tr)
    GA.check("(iii) enumerating every process on three flavours and two components with the factor 1/2 for "
             "two identical particles in or out: the reaction densities are (3/16) Tr(kappa kappa~) and "
             "(3/8) Tr(kappa kappa~) in units of T^6/pi^5; flavour by flavour the first-order change of lepton "
             "number is -(3/2) sum_b |kappa_ab|^2 (mu_a + mu_b)/T, and in total "
             "-3 sum_a (kappa kappa~)_aa mu_a/T = -1203063/19600 for the example with potentials 2, -3, 5; "
             "for the middle flavour the change is -11271/19600 while -Gamma_a L_a would be +73881/19600; the "
             "second class alone with weights that are not symmetric gives "
             "-(3/4) sum_b (w_ab mu_a + w_ba mu_b)/T = -39/4, -9/4, -54, which fixes the potential as that "
             "of the initial doublet; divided by the density 4 mu_a T^2/pi^2 the weights of the total are "
             "(3/4)(kappa kappa~)_aa T^3/pi^3", ok)
    return ok


def check_rational_coefficients_of_cross_sections_reaction_densities_and_the_damping_rate():
    # numbers are (rational, power of pi)
    def times(*xs):
        r, n = F(1), 0
        for a, b in xs:
            r, n = r * a, n + b
        return (r, n)

    phase = (F(1, 8), -1)                          # two-body phase space of massless particles
    thermal = (F(1, 2), -4)                        # integral of s e^{-(E1+E2)/T} over both momenta, per T^6
    flux = F(1, 2)                                 # 1/(2 s) times s
    sigma_a = times((flux, 0), (F(1, 2), 0), phase, (F(12), 0))     # summed over components, per |kappa|^2
    sigma_b = times((flux, 0), phase, (F(12), 0), (F(1, 2), 0))     # the average of -t is s/2
    dens_a = times((F(1, 4), 0), (F(12), 0), phase, thermal)
    dens_b = times((F(12), 0), (F(1, 2), 0), phase, thermal)
    number = (F(4), -2)                            # lepton number of one flavour per mu/T, per T^3
    rate = (F(3) / number[0], -5 - number[1])      # per (kappa kappa~)_aa T^3
    in_m = (rate[0] * 4, rate[1])                  # kappa = -2 m / v^2
    # the expansion law squared, H^2 = (8 pi^3 g/90) T^4 / M_P^2, and T_W^2 = pi^6 v^8 H^2 / (9 mbar^4 T^4)
    g = F(427, 4)
    tw2 = (F(8) * g / 90 / 9, 3 + 6)
    ok = (sigma_a == (F(3, 8), -1) and sigma_b == (F(3, 8), -1) and (sigma_a[0] * 4, -1) == (F(3, 2), -1)
          and dens_a == (F(3, 16), -5) and dens_b == (F(3, 8), -5) and rate == (F(3, 4), -3)
          and in_m == (F(3), -3) and tw2 == (F(4) * g / 405, 9) and tw2[0] == F(427, 405))
    GA.check("(iv) cross-sections summed over components: 3 |kappa_ab|^2/(8 pi) = 3 |m_ab|^2/(2 pi v^4) for "
             "each class; reaction densities 3/16 and 3/8 times |kappa_ab|^2 T^6/pi^5; damping rate "
             "(3/4)(kappa kappa~)_aa T^3/pi^3 = 3 (m m~)_aa T^3/(pi^3 v^4); with H^2 = (8 pi^3 g/90) T^4/M_P^2 "
             "and g = 427/4, T_W^2 = 4 pi^9 g v^8/(405 M_P^2 mbar^4) = (427/405) pi^9 v^8/(M_P^2 mbar^4)", ok)
    return ok


def check_enclosure_of_the_temperature_and_the_bound_at_the_stored_cap():
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    v = F(24622, 100)                              # GeV
    mp = F(1220890) * 10 ** 13                     # GeV, the non-reduced Planck mass
    g = F(427, 4)
    ev = F(1, 10 ** 9)                             # GeV
    m_lo, m_hi = F(50, 1000) * ev, F(60, 1000) * ev

    def tw2(pi, mbar):
        return 4 * pi ** 9 * g * v ** 8 / (405 * mp ** 2 * mbar ** 4)

    lo, hi = tw2(pi_lo, m_hi), tw2(pi_hi, m_lo)
    cap = F(73) * 10 ** 7
    inside = (F(148) * 10 ** 11) ** 2 < lo < (F(149) * 10 ** 11) ** 2 and (F(213) * 10 ** 11) ** 2 < hi < (
        F(214) * 10 ** 11) ** 2
    margin = lo > (20000 * cap) ** 2 and lo < (21000 * cap) ** 2
    # the published form with two internal states of a lepton doublet and v/sqrt2 in place of v: the same number
    published = F(2) ** 2 * pi_lo ** 9 * g * (v ** 8 / 16) * 16 / (81 * 5 * mp ** 2 * m_hi ** 4)
    # the loss for a rate c times larger, c <= 10: e^x - 1 <= x/(1 - x), x <= c/20000
    loss = [F(c, 20000) / (1 - F(c, 20000)) for c in (1, 10)]
    ok = (pi_lo ** 2 < F(10) and pi_hi > pi_lo and inside and margin and published == lo
          and loss == [F(1, 19999), F(1, 1999)])
    GA.check("(v) with 333/106 < pi < 355/113, v = 246.22 GeV, M_P = 1.220890 x 10^19 GeV, g = 427/4 and "
             "(0.050 eV)^2 <= mbar^2 <= (0.060 eV)^2: 1.48 x 10^13 GeV < T_W < 2.14 x 10^13 GeV (the lower end "
             "between 1.48 and 1.49, the upper between 2.13 and 2.14); the lower end exceeds 20000 times the "
             "cap 7.3 x 10^8 GeV (and is below 21000 times it); the published form with two internal states "
             "and v/sqrt2 gives the same number; the bound x/(1 - x) at x = c/20000 is 1/19999 for c = 1 and "
             "1/1999 for c = 10", ok)
    return ok


if __name__ == "__main__":
    check_heavy_line_between_vertices_of_one_chirality_and_the_contact_coefficient()
    check_squared_amplitudes_scalar_part_of_the_chiral_product_and_the_doublet_sum()
    check_kinetic_bookkeeping_by_enumeration_of_every_process()
    check_rational_coefficients_of_cross_sections_reaction_densities_and_the_damping_rate()
    check_enclosure_of_the_temperature_and_the_bound_at_the_stored_cap()
    print("failures:", GA.FAILURES)
