"""synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope:
exact checks.

(1) The growing solution of the first-order field equations in the radiation field, Psi = A0 g(x),
    g = 3 (sin x - x cos x)/x^3, x = k eta/sqrt 3: its slice data on the comoving slice, the smallness of its
    matter contrast, and the stored projection zeta_inf = -[R (cos x + x sin x) + (delta_c/4) cos x] = -(3/2) A0;
    the variant with the deposit uniform and at rest on the slice, zeta_inf = -psi (cos x + x sin x); the
    constraint and the relabelling of time to the flat slice, on which the member is the time-shift direction
    (1, 3, 0) of the stored modulation result.
(2) The two members of channel G: amplitude and index on the band k_* 2^j, -8 <= j <= 5, the ratio of their
    spectra at the ends, the variance of zeta on the band, the thermal floor.
(3) Channel M: Bogoliubov maps of a shell of momenta form a group, reach every positive ratio at the stored
    price, act on mixed references by the same ratio, and carry no energy to speak of on the observed band
    (shell k_*/8 to 8 k_*, the two laws on k_*/4 to 4 k_*: share below 2e-74 on the thermal deposit, 2.4e-98 over a pure reference).
(4) The table of the 74 postulates: seven classes, their counts, the twenty tested member by member; the table
    is compared with the store (each listed id is a postulate under store/claims at a version not below the listed one).
(5) Sources after the descent: no mode leaves the Hubble length on the stored stages; their ledger rows; the
    rows of the white deposit and of a dilatation-invariant slice datum; all outside the three-sigma window.
    The stored defect row.
(6) A source whose zeta has the causal range 2/(aH): the stored finite-range bound gives (16/(3 pi)) X^-3.
"""
import os
import re
from fractions import Fraction as F

import GA
import tp_premise
from tp_premise import premise

SLICE = "synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit"
BAND = "synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands"
RANGE = "synthesis.finite-range-descent-deposit-cannot-seed-cmb"
LEDGER = "synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources"
RECORD = "synthesis.imported-planck-2018-lcdm-parameters"
SHIFT = "synthesis.adiabatic-deposit-modulation-is-a-time-shift"

AS = F(21, 10 ** 10)               # the record's amplitude at the pivot
NOBS = F(-351, 10 ** 4)            # the record's index n_s - 1
SIG = F(42, 10 ** 4)               # its standard deviation


# ------------------------------------------------------------------------------------------- exact series
def fact(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


def sadd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c}


def sshift(p, m, c=1):
    return {e + m: v * c for e, v in p.items()}


def sder(p):
    return {e - 1: c * e for e, c in p.items() if e}


def smul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            out[e1 + e2] = out.get(e1 + e2, 0) + c1 * c2
    return {e: c for e, c in out.items() if c}


def below(p, top):
    return {e: c for e, c in p.items() if e <= top}


def trig_series(top):
    sin = {n: F((-1) ** ((n - 1) // 2), fact(n)) for n in range(1, top + 8, 2)}
    cos = {n: F((-1) ** (n // 2), fact(n)) for n in range(0, top + 8, 2)}
    return sin, cos


def solutions(top):
    sin, cos = trig_series(top)
    g = below(sadd(sshift(sin, -3, 3), sshift(cos, -2, -3)), top)
    d = below(sadd(sshift(cos, -3), sshift(sin, -2)), top)
    return sin, cos, g, d


def curv(p):
    """comoving curvature perturbation of a solution Psi: R = (3/2) Psi + (x/2) Psi'"""
    return sadd(sshift(p, 0, F(3, 2)), sshift(sder(p), 1, F(1, 2)))


# ------------------------------------------------------------------------------------------------ checks
def check_growing_solution_slice_data_and_projection():
    premise(SLICE)
    premise(SHIFT)
    top = 24
    sin, cos, g, d = solutions(top)
    ode = lambda p: below(sadd(sder(sder(p)), sshift(sder(p), -1, 4), p), top - 4)
    GA.check("g and d solve Psi'' + 4 Psi'/x + Psi = 0", ode(g) == {} and ode(d) == {})
    cxs = sadd(cos, sshift(sin, 1))                                     # cos x + x sin x
    dc = lambda p: sshift(p, 2, -2)                                     # delta_c = -2 x^2 Psi
    # member, pure growing solution Psi = A0 g: the stored projection returns (3/2) A0, so zeta_inf = -(3/2) A0
    lhs = sadd(smul(curv(g), cxs), sshift(smul(dc(g), cos), 0, F(1, 4)))
    GA.check("projection of the growing solution is 3/2 to every order kept", below(lhs, top - 6) == {0: F(3, 2)})
    lhs_d = sadd(smul(curv(d), cxs), sshift(smul(dc(d), cos), 0, F(1, 4)))
    GA.check("the decaying solution is projected out", below(lhs_d, top - 6) == {})
    # comoving slice (u = 0): psi = R, delta = delta_c; contrast over zeta_inf is (4/3) x^2 g = (4/3) x^2 - (2/15) x^4
    ratio = sshift(dc(g), 0, F(-2, 3))
    GA.check("matter contrast of the growing member on its comoving slice: (4/3) x^2 - (2/15) x^4 + ...",
             (ratio.get(0, 0), ratio[2], ratio[4]) == (0, F(4, 3), F(-2, 15)))
    Rg = curv(g)
    GA.check("its slice curvature: psi/A0 = 3/2 - x^2/4 + ...", (Rg[0], Rg[2]) == (F(3, 2), F(-1, 4)))
    # variant: deposit uniform and at rest on the slice, (psi, delta, u) = (psi, 0, 0): delta_c = 0 fixes
    # D = -A0 g/d, and R = psi; the Wronskian identity R_g d - g R_d = 3/(2 x^3) gives psi (cos + x sin) = (3/2) A0
    wr = below(sadd(smul(curv(g), d), sshift(smul(g, curv(d)), 0, -1)), top - 8)
    GA.check("R_g d - g R_d = 3/(2 x^3)", wr == {-3: F(3, 2)})
    GA.check("d x^3 = cos x + x sin x", below(sshift(d, 3), top - 4) == below(cxs, top - 4))
    GA.check("control: the uniform variant carries a decaying part, D/A0 = -g/d = -x^3 + ...",
             below(smul(g, {3: F(-1)}), 3) == {3: F(-1)} and d[-3] == 1)
    # constraint with delta = 0, v = 0, at rational samples: (k/a)^2 psi = H kappa - (3/2) H^2 delta
    for a, H, k, psi in ((F(2), F(3, 7), F(5, 11), F(1, 13)), (F(7, 3), F(2, 5), F(1, 9), F(-3, 4))):
        delta, v = F(0), F(0)
        kappa = ((k / a) ** 2 * psi + F(3, 2) * H ** 2 * delta) / H
        X = a * H / k
        dH = kappa / (3 * H)
        GA.check("expansion datum of the uniform member: delta_H = psi/(3 X^2)", dH == psi / (3 * X ** 2))
        GA.check("its local density parameter: Omega - 1 = -2 psi/(3 X^2)", delta - 2 * dH == -2 * psi / (3 * X ** 2))
        GA.check("leading stored formula returns -psi",
                 F(3, 2) * X ** 2 * (delta - 2 * dH) - delta / 4 - 2 * X * v == -psi)
        # relabelling of time to the flat slice: Hc xi = psi; w = 1/3
        xi = psi
        psi2, delta2, u2 = psi - xi, delta - 4 * xi, F(0) + xi
        GA.check("on the flat slice the invariants R and delta_c are unchanged",
                 psi2 == 0 and psi2 + u2 == psi and delta2 + 4 * u2 == delta)
        dlnT = delta2 / 4
        dlnn, dlne = 3 * dlnT, F(0)
        GA.check("there the member is the time-shift direction (1, 3, 0): S_Q = S_m = 0 and zeta = delta ln T_d",
                 dlnn - 3 * dlnT == 0 and F(3, 4) * (dlne + dlnn - 3 * dlnT) == 0 and dlnT == -psi)
    # the same constraint with general slice data: the leading stored formula is -psi - delta/4 - 2 X v exactly
    for a, H, k, psi, delta, v in ((F(2), F(3, 7), F(5, 11), F(1, 13), F(2, 9), F(-1, 6)),
                                   (F(7, 3), F(2, 5), F(1, 9), F(-3, 4), F(-5, 8), F(3, 10))):
        kappa = ((k / a) ** 2 * psi + F(3, 2) * H ** 2 * delta) / H
        X = a * H / k
        dH = kappa / (3 * H)
        GA.check("general data: (3/2) X^2 (Omega - 1) = -psi, so zeta_inf leads with -psi - delta/4 - 2 X v",
                 F(3, 2) * X ** 2 * (delta - 2 * dH) == -psi
                 and F(3, 2) * X ** 2 * (delta - 2 * dH) - delta / 4 - 2 * X * v == -(psi + delta / 4 + 2 * X * v))
    return True


def check_two_members_differ_in_amplitude_and_index_on_the_observed_band():
    premise(RECORD)
    premise(RANGE)
    premise(SLICE)
    A1, N1 = AS, NOBS                      # member 1: the record's band data
    A2, N2 = AS / 10, F(0)                 # member 2: a tenth of the amplitude, no tilt
    GA.check("the members differ in amplitude and in index", A1 != A2 and N1 != N2 and A1 / A2 == 10)
    GA.check("member 2 misses the measured index by between 8 and 9 standard deviations",
             8 * SIG < N2 - NOBS < 9 * SIG)
    KAPPA = F("0.05") * F("299792.458") / F("67.4")          # k_*/(a_0 H_0)
    JLO, JHI = -8, 5
    GA.check("the band k_* 2^j, -8 <= j <= 5, holds the present Hubble scale and 32 k_*",
             222 < KAPPA < 223 and 2 ** 7 < KAPPA < 2 ** (-JLO) and 2 ** JHI == 32 and JHI - JLO == 13)
    # ratio of the two spectra at the ends: 10 * 2^(j N1); N1 = -351/10000
    GA.check("j = -8: ratio 10 * 2^(2808/10000) between 12.1 and 12.2",
             -8 * N1 == F(2808, 10 ** 4) and 121 ** 10000 < 2 ** 2808 * 100 ** 10000 < 122 ** 10000)
    GA.check("j = 5: ratio 10 * 2^(-1755/10000) between 8.8 and 8.9",
             5 * N1 == F(-1755, 10 ** 4) and 88 ** 10000 * 2 ** 1755 < 100 ** 10000 < 89 ** 10000 * 2 ** 1755)
    # variance of zeta: the law on the 13 octaves of the band and a cut within one octave on each side, 15 octaves,
    # each below A 2^(3159/10000) ln 2 < A (5/4)
    GA.check("2^(3159/10000) < 5/4", -9 * N1 == F(3159, 10 ** 4) and 2 ** 3159 * 4 ** 10000 < 5 ** 10000)
    var_bound = (JHI - JLO + 2) * A1 * F(5, 4)
    GA.check("variance of zeta below 4e-8: a perturbation", var_bound < F(4, 10 ** 8) < 1)
    # the deposit's own thermal noise under the members' rule (flat-slice terms): stored below 4e-41 at the pivot,
    # index +1, for every descent temperature up to 1e12 GeV
    floor_top = F(4, 10 ** 41) * 2 ** JHI
    GA.check("thermal floor at the top of the band below 1.3e-39, far under both members",
             floor_top < F(13, 10 ** 40) and floor_top * 10 ** 28 < A2 * F(88, 100))
    # the pivot is outside the descent's Hubble length by more than 2.2e5 (stored), so at 32 k_* by more than 6875
    Xmin = F(22, 10) * 10 ** 5 / 32
    x2 = 1 / (3 * Xmin ** 2)
    GA.check("x_d^2 below 1e-8 on the whole band", Xmin == 6875 and x2 < F(1, 10 ** 8))
    GA.check("contrast of the growing member below 2e-8 of zeta there", F(4, 3) * x2 < F(2, 10 ** 8))
    return True


def check_band_bogoliubov_maps_reach_every_ratio_and_cost_no_energy():
    premise(BAND)
    premise(RECORD)
    ts = (F(2), F(3), F(1, 2), F(5, 7), F(11, 3))
    def ab(t):
        return (t + 1 / t) / 2, (t - 1 / t) / 2
    for t in ts:
        al, be = ab(t)
        rho = t * t
        GA.check("alpha^2 - beta^2 = 1", al * al - be * be == 1)
        GA.check("ratio of the slice spectrum is t^2", (al + be) ** 2 == rho)
        GA.check("price: n = beta^2 and 4 n rho = (rho - 1)^2", 4 * be * be * rho == (rho - 1) ** 2)
        for N in (F(0), F(1, 3), F(40), F(10 ** 6)):
            # mixed reference of occupation N: spectrum (1 + 2N) |chi|^2, after the map (1 + 2N)(alpha + beta)^2 |chi|^2
            GA.check("same ratio over a mixed reference", (1 + 2 * N) * (al + be) ** 2 / (1 + 2 * N) == rho)
            GA.check("occupation after the map: N + (2N + 1) beta^2",
                     N * (al * al + be * be) + be * be == N + (2 * N + 1) * be * be)
    for t1 in ts:
        for t2 in ts:
            a1, b1 = ab(t1)
            a2, b2 = ab(t2)
            GA.check("the maps compose: t1 then t2 is t1 t2",
                     (a1 * a2 + b1 * b2, a1 * b2 + b1 * a2) == ab(t1 * t2))
    # two members on k = k_* 2^j, -2 <= j <= 2: rho_1 = 4 (k/k_*)^-2, rho_2 = 9 (k/k_*)^2
    nmax = F(0)
    for j in range(-2, 3):
        r = F(2) ** j
        for t in (2 / r, 3 * r):
            al, be = ab(t)
            nmax = max(nmax, be * be)
        GA.check("the two members differ at every sample momentum", 4 / r ** 2 != 9 * r ** 2)
    GA.check("amplitudes 4 and 9 at the pivot, exponents -2 and +2; largest occupation 20449/576",
             nmax == F(20449, 576) and nmax < 36)
    # energy: k_*/(a_d T_d) = kappa (H_0/T_0)(g_s/g_s0)^(1/3) < 2e-26 for g_s <= 1e4
    T0 = F("2.7255") * F("8.617333262e-14")                                       # GeV
    H0 = F("67.4") * 1000 / F("3.0856775814913673e22") * F("6.582119569e-25")     # GeV
    KAPPA = F("0.05") * F("299792.458") / F("67.4")
    GA.check("(g_s/g_s0)^(1/3) < 14 for g_s <= 1e4, g_s0 = 43/11", 14 ** 3 * 43 > 10 ** 4 * 11)
    y = KAPPA * H0 / T0 * 14
    GA.check("k_*/(a_d T_d) below 2e-26", F(19, 10 ** 27) < y < F(2, 10 ** 26))
    # the two laws hold on k_*/4 <= k <= 4 k_*; t returns to 1 monotonically within one octave on each side, so
    # the shell is k_*/8 <= k <= 8 k_* and the occupations stay below their values at the ends of the laws.
    # band energy over the thermal energy of one bosonic degree of freedom is below n_max (k_2/(a T))^4, k_2 = 8 k_*
    share = 36 * (8 * F(2, 10 ** 26)) ** 4
    GA.check("energy share of the shell quanta below 2.4e-98, above 2.3e-98 at these bounds",
             F(23, 10 ** 99) < share < F(24, 10 ** 99) and share < F(1, 10 ** 97))
    # over the thermal deposit (occupation N < aT/k on the shell) the added occupation is (2N + 1) beta^2
    y2 = 8 * F(2, 10 ** 26)
    share_th = F(540, 3 ** 4) * (F(2, 3) * y2 ** 3 + F(1, 4) * y2 ** 4)
    GA.check("over the thermal deposit (N < aT/k) the added energy share is below 2e-74, above 1e-74 at these bounds",
             F(1, 10 ** 74) < share_th < F(2, 10 ** 74))
    return True


# the 74 entities of status postulate, with the version read and the class of the audit
#  A algebra and values, B numbers of the laws and relations among them, C structure, identification, rule,
#  M model specification of the simulations, O recording premises, H states of horizon and boundary-mode systems
#  that are not the fields on the collar, D tested member by member (names the descent, its deposit, its wall,
#  the gravitational field on the collar, or a class of states that includes the fields on the collar)
POSTULATES = {
    "dark-matter.d-democracy-total-mass": (4, "D"),
    "dark-matter.e-equal-mass-per-unit-ball": (1, "D"),
    "dark-matter.hyp-u-equal-rank-one-eigenvalues": (3, "B"),
    "dark-matter.odd-towers-populated": (2, "D"),
    "dark-matter.p1-single-frozen-point": (3, "D"),
    "dark-matter.p2-indifference": (2, "D"),
    "dark-matter.p3-nearest-dimension-representatives": (3, "C"),
    "dark-matter.p5-boundary-modes-hold-entropy-not": (1, "H"),
    "dark-matter.premise-cpt-covariance": (4, "C"),
    "dark-matter.premise-flag-as-datum": (4, "D"),
    "dark-matter.r1-equal-mass-per-quantum": (1, "B"),
    "dark-matter.r2-one-quantum-per-unit-ball": (3, "D"),
    "dark-matter.r3-one-cell-per-unshared-direction": (3, "C"),
    "dark-matter.single-ideal-at-residues-zero-and-four": (1, "C"),
    "dark-tower-matter.h1-momentum": (2, "C"),
    "dark-tower-matter.h2-identification": (1, "C"),
    "dark-tower-matter.hypothesis-s-slot-statistics": (2, "C"),
    "dark-tower-matter.u-transposition-rule": (4, "C"),
    "families.hyp-face-identification": (3, "C"),
    "families.slot-covariance-of-mass-law": (1, "C"),
    "hawking.joint-j3-s-wave-reduction": (4, "H"),
    "hawking.premise-i-interface-identification": (1, "H"),
    "lepton.hyp-c-constituent": (2, "C"),
    "neutrino.h-second-stage-hierarchical": (1, "B"),
    "neutrino.m-framework-realises-majorana-term-scale": (1, "B"),
    "neutrino.r-descent-reheats-below-lower-heavy": (1, "D"),
    "neutrino.real-breaking-assumption": (2, "B"),
    "one-relation.recorded-sectors-superselected-premise": (1, "O"),
    "one-relation.recording-irreversible-stated-so-it-can": (1, "O"),
    "one-relation.supervenience-stated-so-it-can-be": (1, "O"),
    "rungs.hyp-r-rung-reading": (2, "C"),
    "scrambling.indifference-structural-premise-series": (2, "D"),
    "scrambling.intrinsic-clock-ic-flagged-premise": (3, "H"),
    "sheaf.tameness": (1, "D"),
    "simulations.c-odd-towers-collisionless": (3, "M"),
    "simulations.s1-one-species-per-tower": (3, "M"),
    "simulations.s2-sheet-fluid": (3, "M"),
    "simulations.s3-mirror-cluster": (4, "M"),
    "simulations.s4-our-matter": (2, "M"),
    "simulations.s5-halos": (2, "M"),
    "singularity.c1-curvature-cutoff": (5, "H"),
    "singularity.c2-cell-density": (4, "H"),
    "singularity.c3-counted-epoch": (1, "H"),
    "singularity.l-boundary-mode-locality": (2, "H"),
    "singularity.p-univalence": (2, "D"),
    "singularity.q-joint-quasi-freeness-s-wave": (3, "H"),
    "singularity.r-regularity-fixed-locus": (4, "H"),
    "singularity.rate-models-kinematic-inputs-l-u": (2, "H"),
    "standard-model.no-spectator-slots": (2, "C"),
    "standard-model.premise-ew-equal-weight": (1, "B"),
    "standard-model.slot-module-hypothesis": (5, "C"),
    "synthesis.c-loc-local-horizon-premise": (6, "D"),
    "synthesis.colour-angle-registered-free-input": (1, "B"),
    "synthesis.common-ceiling-coupling-premise": (1, "B"),
    "synthesis.continuum-completion-premise": (2, "A"),
    "synthesis.down-type-126-weight-registered-free-input": (1, "B"),
    "synthesis.field-space-premise-parallel-frozen-point": (2, "D"),
    "synthesis.hadamard-deposit-premise": (4, "D"),
    "synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields": (3, "C"),
    "synthesis.majorana-scale-free-input": (2, "B"),
    "synthesis.matter-asymmetry-registered-free-input": (6, "D"),
    "synthesis.n-plus-null-ground-state": (12, "D"),
    "synthesis.number-n-registered-free-input": (2, "B"),
    "synthesis.pre-descent-contracting-kasner-stage-premise": (1, "D"),
    "synthesis.pre-descent-state-carried-into-descended-phase-premise": (1, "D"),
    "synthesis.premise-canonical-pair-on-the-two-null-directions": (1, "D"),
    "synthesis.premise-minimal-non-commutativity": (2, "A"),
    "synthesis.premise-positivity-of-values": (3, "A"),
    "synthesis.premise-superposition-over-the-integers": (2, "A"),
    "synthesis.premise-the-bit": (2, "A"),
    "synthesis.r-lambda-regularity-cosmological-horizon": (5, "D"),
    "synthesis.rung-unit-second-free-number": (4, "B"),
    "synthesis.tube-point-clause-invariant-under-boost-commuting-symmetries": (3, "H"),
    "synthesis.window-reading-array-killing-energy": (3, "H"),
}


def store_versions_and_status():
    """id -> (version, status) of every entity under store/claims and store/objects, from the front matter"""
    out = {}
    paths = []
    for kind in ("claims", "objects"):
        base = os.path.join(tp_premise._STORE or "", kind)
        if os.path.isdir(base):
            paths += [os.path.join(base, name, "entity.md") for name in sorted(os.listdir(base))]
    for ent in paths:
        if not os.path.exists(ent):
            continue
        with open(ent, encoding="utf-8") as fh:
            head = fh.read().split("\n## ", 1)[0]
        pid = re.search(r"^id:\s*(\S+)", head, re.M)
        ver = re.search(r"^version:\s*(\d+)", head, re.M)
        st = re.search(r"^status:\s*(\S+)", head, re.M)
        if pid and ver and st:
            out[pid.group(1)] = (int(ver.group(1)), st.group(1))
    return out


def store_postulates():
    """id -> version of every entity of status postulate under store/claims, read from the front matter"""
    base = os.path.join(tp_premise._STORE or "", "claims")
    out = {}
    for name in sorted(os.listdir(base)):
        ent = os.path.join(base, name, "entity.md")
        if not os.path.exists(ent):
            continue
        with open(ent, encoding="utf-8") as fh:
            head = fh.read().split("\n## ", 1)[0]
        if re.search(r"^status: postulate\s*$", head, re.M):
            pid = re.search(r"^id:\s*(\S+)", head, re.M).group(1)
            out[pid] = int(re.search(r"^version:\s*(\d+)", head, re.M).group(1))
    return out


def store_tombstones():
    """ids listed in store/tombstones.yaml (retired ids), read line by line"""
    path = os.path.join(tp_premise._STORE or "", "tombstones.yaml")
    out = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"^- (?:id:\s*)?(\S+)\s*$", line)
                if m:
                    out.add(m.group(1))
    return out


def check_table_of_the_postulates_is_sorted_into_seven_classes():
    in_store = store_postulates()
    # one-sided on purpose: a postulate added to the store later, or a later version of a listed one, is
    # outside the table's scope and is reported by staleness, not by a failure of this check
    GA.check("the store holds at least the 74 postulates of the table", len(in_store) >= 74)
    # a postulate of the table later proved or re-kinded as a definition (at a newer version) is also a change after the table's date
    allv = store_versions_and_status()
    # a postulate of the table retired later (listed in store/tombstones.yaml) is likewise a change after the table's date
    retired = store_tombstones()
    GA.check("every postulate of the table is in the store at a version not below the listed one, still a "
             "postulate there or proved, or re-kinded as a definition, at a newer version, or retired by tombstone",
             all(pid in retired or (pid in allv and allv[pid][0] >= ver
                 and (allv[pid][1] == "postulate" or (allv[pid][1] in ("proved", "defined") and allv[pid][0] > ver)))
                 for pid, (ver, _) in POSTULATES.items()))
    GA.check("no retired postulate of the table is still an entity of the store",
             all(pid not in allv for pid in POSTULATES if pid in retired))
    count = {}
    for pid, (ver, cls) in POSTULATES.items():
        count[cls] = count.get(cls, 0) + 1
    GA.check("74 postulates in the table", len(POSTULATES) == 74)
    GA.check("class counts: A 5, B 12, C 15, M 6, O 3, H 13, D 20",
             count == {"A": 5, "B": 12, "C": 15, "M": 6, "O": 3, "H": 13, "D": 20})
    GA.check("the classes exhaust the table", 5 + 12 + 15 + 6 + 3 + 13 + 20 == 74)
    GA.check("every version read is a positive whole number, the largest 12",
             all(isinstance(v, int) and v >= 1 for v, _ in POSTULATES.values())
             and max(v for v, _ in POSTULATES.values()) == 12)
    tested = sorted(p for p, (_, c) in POSTULATES.items() if c == "D")
    GA.check("the Hadamard-deposit premise, both Kasner premises and both indifference premises are tested",
             all(p in tested for p in ("synthesis.hadamard-deposit-premise",
                                       "synthesis.pre-descent-contracting-kasner-stage-premise",
                                       "synthesis.pre-descent-state-carried-into-descended-phase-premise",
                                       "scrambling.indifference-structural-premise-series",
                                       "dark-matter.p2-indifference")))
    GA.check("regions of the ids: 14 dark-matter, 23 synthesis", sum(p.startswith("dark-matter.") for p in POSTULATES) == 14
             and sum(p.startswith("synthesis.") for p in POSTULATES) == 23)
    return True


def isqrt(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


def index_of(f, kappa, P):
    """index 3 - 2 nu of a row of the stored ledger, nu^2 = (f^2 + 4 kappa)/(4 (1 - P)^2); None if nu is irrational"""
    nu2 = (f * f + 4 * kappa) / (4 * (1 - P) ** 2)
    rn, rd = isqrt(nu2.numerator), isqrt(nu2.denominator)
    if rn * rn != nu2.numerator or rd * rd != nu2.denominator:
        return None
    return 3 - 2 * F(rn, rd)


def check_no_exit_after_the_descent_and_every_row_misses_the_window():
    premise(LEDGER)
    premise(RANGE)
    premise(SLICE)
    premise(RECORD)
    LO, HI = NOBS - 3 * SIG, NOBS + 3 * SIG
    GA.check("three-sigma window of the index", (LO, HI) == (F(-477, 10 ** 4), F(-225, 10 ** 4)))
    inside = lambda n: LO <= n <= HI
    # power-law stages a = t^p of the descended phase: d(aH)/dt = p (p - 1) t^(p - 2)
    for p, want in ((F(1, 2), 2), (F(2, 3), 0)):
        GA.check("a H decreases on the stage: no mode leaves the Hubble length", p * (p - 1) < 0)
        GA.check("ledger row of the stage", index_of(3 * p - 1, F(0), p) == want and not inside(F(want)))
        GA.check("D - 9 q^2 = 12 p - 8", (3 * p - 1) ** 2 - 9 * (1 - p) ** 2 == 12 * p - 8)
    GA.check("dust sits on the threshold, radiation is blue", 12 * F(2, 3) - 8 == 0 and 12 * F(1, 2) - 8 == -2)
    # matter with the constant: (aH/H_0)^2 = Om/a + OL a^2 has its least value 3 (OL)^(1/3) (Om/2)^(2/3)
    Om, OL = F(315, 1000), F(685, 1000)
    m3 = 27 * OL * Om ** 2 / 4
    GA.check("least a H after entry between 0.878 and 0.879 of a_0 H_0", F(878, 1000) ** 6 < m3 < F(879, 1000) ** 6)
    inside_by = F(222) / F(879, 1000)
    GA.check("so the pivot, more than 222 times a_0 H_0, is inside by more than 252 when a H is least",
             252 < inside_by < 253)
    # rows that are not mode equations: white deposit under the three readings, filled ball, area law,
    # a dilatation-invariant slice datum (weight 0), the Kaluza-Klein potential at the vacuum end
    rows = {"white, flat slice at rest": F(3), "white, flat slice with momentum noise": F(1),
            "white, uniform expansion": F(-1), "filled ball, uniform expansion": F(0),
            "area law at fixed temperature": F(0), "dilatation-invariant slice datum": F(0),
            "Kaluza-Klein potential, p = 1/2": index_of(2 * (F(-1, 2) - F(1, 2)), F(0), F(1, 2)),
            "vacuum of a conformal field inside the Hubble length": F(2)}
    GA.check("Kaluza-Klein potential at the vacuum end has index -1", rows["Kaluza-Klein potential, p = 1/2"] == -1)
    GA.check("eight rows, none inside the window", len(rows) == 8 and not any(inside(n) for n in rows.values()))
    GA.check("the rows' indices are -1, -1, 0, 0, 0, 1, 2, 3", sorted(rows.values()) == [-1, -1, 0, 0, 0, 1, 2, 3])
    GA.check("the nearest rows, index 0, miss by between 8 and 9 standard deviations",
             min(abs(n - NOBS) for n in rows.values()) == -NOBS and 8 * SIG < -NOBS < 9 * SIG)
    # tree-level couplings: 4 nu^2 <= 7, index at least 3 - sqrt 7 > 0.35
    GA.check("3 - sqrt 7 > 0.35", F(265, 100) ** 2 > 7 and 3 - F(265, 100) == F(35, 100) and not inside(F(35, 100)))
    return True


def check_causal_range_bound_before_a_mode_enters():
    premise(RANGE)
    premise(RECORD)
    # stored: Delta^2 <= (2/(3 pi)) sigma^2 (k R)^3. Causal range R = 2 eta = 2/(a H) in the radiation field: k R = 2/X
    GA.check("(2/3)(2)^3 = 16/3", F(2, 3) * 2 ** 3 == F(16, 3))
    ALO = F(20, 10 ** 10)                       # the record's amplitude is at least 2.0e-9
    PILO = F(314, 100)                          # pi > 3.14
    for s2, xmax in ((F(1), 946), (F(1, 10 ** 6), 9), (F(4, 10 ** 8), 3)):
        v = 16 * s2 / (3 * PILO * ALO)          # X^3 must not exceed this
        GA.check("largest whole X allowed by the bound", xmax ** 3 <= v < (xmax + 1) ** 3)
    GA.check("with variance one the source must act within a factor 947 of entry", 947 ** 3 > 16 / (3 * PILO * ALO))
    # a spectrum bounded by a multiple of k^3 on a band of ratio B cannot be a power law of index N_obs there
    # unless its amplitude at the lower end is below the bound: ratio of bound to a red law across 13 octaves
    GA.check("across the 13 octaves of the band the k^3 bound falls by 2^39 while the measured law rises",
             3 * 13 == 39 and NOBS < 0)
    return True
