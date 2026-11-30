"""The audited scale relations under the rescaling that moves N at fixed G: exact checks.

Units hbar = c = 1. Numbers are held exactly as  q * pi^a * (ln 2)^b  with q a Fraction and a, b integers
(class Num), so that pi and ln 2 are never approximated; sums are formed only between numbers with the same
(a, b). Every scale is carried through its square (H2 = H^2, N2 = N^2, MP2 = M_P^2, ...), so all exponents are
integers.

Three exact models of the stored pure D-term rung action on the null-lift locus (kappa = 0, constant W = w0):
  A: H = 48, lambda = 32;   B: H = 63, lambda = 49;   C: H = 48, lambda = 24,
with couplings g = 2/3, g' = 1/2 and Newton's constant G = (pi/ln 2)/1008^2. A and B share the level
xi = 52000/9 (m* = 2080) and differ in H; A and C share H and differ in the level (xi_C = 12000, m* = 4320).
The horizon counts pi N^2/ln 2 are the whole numbers 441, 256, 441.
Ambient space Cl(3,5) in GA.py: spacetime e_0..e_3, the plane e_+, e_- of n_inf = e_+ + e_- and
n_0 = (e_+ - e_-)/2, and one rung plane e_6, e_7 (squares +1, -1) with the null pair v = (e_6 + e_7)/2,
w = (e_6 - e_7)/2 (v w + w v = 1). Frozen point I = n_inf + (Lambda/6) n_0, rung component
c = -lambda w + (H^2/lambda) v; on the lift locus Q(c) = -Q(I), so I + c is null.

(1) every monomial relation of the audited table holds in A, B and C, each quantity computed from its own
    stored definition;
(2) the scalings that carry every monomial relation of the table to itself form a space of dimension 10; with
    G pinned the three exponents of N, of the level and of the Majorana scale are still independent on it;
    the rescaling of the route (weights W_RS) and the change of unit (weights W_DIM) both lie in it;
(3) the non-monomial relations: a vacuum at one level for every H, source-free with one constant w0 for every
    H at kappa = 0; the weak-scale relation; the Casimir value; joint freedom of (N, v/H);
(4) the stored formulas that are not carried to themselves, each stored as excluded, failed or conditional;
(5) the anomaly-corrected de Sitter rate with Lambda restored: a bound N^2 >= 508/(45 pi), no value;
(6) whole horizon counts: the rescaling restricted to them.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise


# --------------------------------------------------------------------------------------------------
# numbers q * pi^a * (ln 2)^b
# --------------------------------------------------------------------------------------------------

class Num(object):
    __slots__ = ("q", "a", "b")

    def __init__(self, q, a=0, b=0):
        self.q = F(q)
        self.a, self.b = (a, b) if self.q else (0, 0)       # zero has no transcendental type

    def __mul__(self, o):
        o = o if isinstance(o, Num) else Num(o)
        return Num(self.q * o.q, self.a + o.a, self.b + o.b)

    __rmul__ = __mul__

    def inv(self):
        return Num(1 / self.q, -self.a, -self.b)

    def __truediv__(self, o):
        o = o if isinstance(o, Num) else Num(o)
        return self * o.inv()

    def __rtruediv__(self, o):
        return Num(o) * self.inv()

    def __pow__(self, k):
        return Num(self.q ** k, self.a * k, self.b * k)

    def __add__(self, o):
        o = o if isinstance(o, Num) else Num(o)
        if (self.a, self.b) != (o.a, o.b):
            raise ValueError("sum of numbers of different transcendental type")
        return Num(self.q + o.q, self.a, self.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, Num) else Num(o)
        return self + Num(-o.q, o.a, o.b)

    def __eq__(self, o):
        o = o if isinstance(o, Num) else Num(o)
        return (self.q, self.a, self.b) == (o.q, o.a, o.b)

    def __ne__(self, o):
        return not self.__eq__(o)

    def rational(self):
        return self.a == 0 and self.b == 0

    def whole(self):
        return self.rational() and self.q.denominator == 1


PI = Num(1, 1, 0)
LN2 = Num(1, 0, 1)

# --------------------------------------------------------------------------------------------------
# the models
# --------------------------------------------------------------------------------------------------

SQ = (1, -1, -1, -1, 1, -1, 1, -1)
NINF = GA.add(GA.gen(4), GA.gen(5))
N0 = GA.scal(F(1, 2), GA.sub(GA.gen(4), GA.gen(5)))
VV = GA.scal(F(1, 2), GA.add(GA.gen(6), GA.gen(7)))
WW = GA.scal(F(1, 2), GA.sub(GA.gen(6), GA.gen(7)))
GC, GP = F(2, 3), F(1, 2)                        # g, g'
CLEV = GP * GP / (GC * GC + GP * GP)             # m* = CLEV * xi at kappa = 0
G_NEWTON = Num(F(1, 1008 ** 2), 1, -1)           # G = (pi/ln 2)/1008^2
MODELS = {"A": (F(48), F(32)), "B": (F(63), F(49)), "C": (F(48), F(24))}     # (H, lambda)
MR2 = F(10 ** 6)                                 # Majorana scale squared, the same in A, B, C
EPS2 = F(1, 10 ** 4)                             # asymmetry per mode, squared
MD4 = F(81)                                      # Dirac datum of the seesaw, fourth power


def frozen_point(Lam):
    return GA.add(NINF, GA.scal(Lam / 6, N0))


def rung_component(H2, lam):
    return GA.add(GA.scal(-lam, WW), GA.scal(H2 / lam, VV))


def quantities(H, lam):
    """Every quantity of the table from its own stored definition, in the model (H, lambda)."""
    q = {}
    H2 = H * H
    Lam = 3 * H2
    I = frozen_point(Lam)
    c = rung_component(H2, lam)
    q["H2"] = Num(H2)
    q["Lam"] = Num(Lam)
    q["QI"] = Num(GA.dot(I, I, SQ))                           # the frozen point's norm, computed in Cl(3,5)
    q["Qc"] = Num(GA.dot(c, c, SQ))                           # the rung component's norm on the locus
    lift = GA.add(I, c)
    q["lift"] = Num(GA.dot(lift, lift, SQ))                   # Q(I + c): zero on the null-lift locus
    q["G"] = G_NEWTON
    q["MP2"] = 1 / G_NEWTON                                   # G = M_P^-2
    q["N2"] = q["MP2"] / q["QI"]                              # N^2 = M_P^2/Q(I)
    q["A"] = 4 * PI / q["H2"]                                 # horizon area (imported Gibbons-Hawking)
    q["S"] = q["A"] / (4 * G_NEWTON)                          # area law
    q["Jcap"] = q["A"] / (4 * LN2 * G_NEWTON)                 # kappa_c = 1/(4 ln 2) per Planck area
    q["Jnat"] = q["A"] / (4 * G_NEWTON)                       # kappa_c = 1/4
    q["T2"] = q["QI"] / (4 * PI * PI)                         # T = sqrt(Q(I))/(2 pi)
    q["beta2"] = 4 * PI * PI / q["H2"]                        # KMS period 2 pi/H
    q["rho2"] = Num(F(12) / Lam)                              # tube point
    q["ell2"] = Num(F(3) / Lam)                               # de Sitter radius
    q["alphaE"] = Num(F(-3) / (4 * Lam))                      # Euler coefficient
    q["wald"] = Num(-3 * 2) * PI / (2 * q["Lam"] * G_NEWTON)  # Euler shift at chi = 2
    q["IEH"] = Num(-1) * PI * q["MP2"] / q["H2"]              # Euclidean action of the four-sphere
    q["rhoLam"] = q["Lam"] / (8 * PI * G_NEWTON)              # vacuum density of Lambda
    q["alphaBF"] = 16 * PI * G_NEWTON * q["QI"]               # coupling of the frozen-point action
    nstar = (H2 * H2 / (lam * lam) + lam * lam) / 2
    m = (H2 * H2 / (lam * lam) - lam * lam) / 2
    q["mstar"] = Num(m)
    q["xi"] = Num(m / CLEV)
    q["Nstar"] = Num(nstar)
    q["v2"] = Num(2 * nstar)
    q["vH2"] = q["v2"] / q["H2"]
    q["vMP2"] = q["v2"] * G_NEWTON
    q["mu2"] = Num(GC * GC * nstar / 2)                       # M_W^2
    q["muH2"] = q["mu2"] / q["H2"]
    q["muMP2"] = q["mu2"] * G_NEWTON
    q["eps2"] = Num(EPS2)
    q["Qch2"] = q["eps2"] * q["N2"]                           # Q = epsilon N
    q["lamh"] = Num(1)
    q["PPhi"] = 2 * q["lamh"] * q["H2"] / (PI * q["MP2"])     # thermal-holographic amplitude at T = H/2 pi
    q["carr"] = Num(2)
    q["nlight"] = 2 * PI * q["N2"] / (q["carr"] * LN2)        # light rays at c arrays per ray
    q["MR2"] = Num(MR2)
    q["mD4"] = Num(MD4)
    q["m32"] = q["mD4"] / q["MR2"]                            # m_3 M_R fixed by the Dirac data
    q["frac"] = q["Lam"] / q["MP2"]                           # Lambda/Lambda_max at Lambda_max = M_P^2
    return q


# the audited monomial relations: (label, {symbol: exponent}, constant); the product equals the constant
RELATIONS = [
    ("G Lambda N^2 = 3", {"G": 1, "Lam": 1, "N2": 1}, Num(3)),
    ("Lambda = 3 H^2", {"Lam": 1, "H2": -1}, Num(3)),
    ("Q(I) = H^2", {"QI": 1, "H2": -1}, Num(1)),
    ("Q(c) = -H^2 on the lift locus", {"Qc": 1, "H2": -1}, Num(-1)),
    ("G M_P^2 = 1", {"G": 1, "MP2": 1}, Num(1)),
    ("N^2 H^2 = M_P^2", {"N2": 1, "H2": 1, "MP2": -1}, Num(1)),
    ("A H^2 = 4 pi", {"A": 1, "H2": 1}, 4 * PI),
    ("S = A/4G", {"S": 1, "G": 1, "A": -1}, Num(F(1, 4))),
    ("S = pi N^2", {"S": 1, "N2": -1, "xi": 1, "G": 1}, PI),
    ("|J| = pi N^2/ln 2 (capacity convention)", {"Jcap": 1, "N2": -1}, PI / LN2),
    ("|J| ln 2 = S", {"Jcap": 1, "S": -1}, 1 / LN2),
    ("|J| = pi N^2 (one-nat convention)", {"Jnat": 1, "N2": -1}, PI),
    ("T^2 = Q(I)/4 pi^2", {"T2": 1, "QI": -1}, 1 / (4 * PI * PI)),
    ("beta^2 T^2 = 1", {"beta2": 1, "T2": 1}, Num(1)),
    ("rho^2 Lambda = 12 (tube point)", {"rho2": 1, "Lam": 1}, Num(12)),
    ("l^2 Lambda = 3", {"ell2": 1, "Lam": 1}, Num(3)),
    ("alpha_E Lambda = -3/4", {"alphaE": 1, "Lam": 1}, Num(F(-3, 4))),
    ("Euler shift = -pi N^2 at chi = 2", {"wald": 1, "N2": -1}, Num(-1) * PI),
    ("I_EH = -pi N^2", {"IEH": 1, "N2": -1}, Num(-1) * PI),
    ("rho_Lambda = Lambda/8 pi G", {"rhoLam": 1, "G": 1, "Lam": -1}, 1 / (8 * PI)),
    ("|alpha| N^2 = 16 pi (frozen-point action)", {"alphaBF": 1, "N2": 1}, 16 * PI),
    ("G v^2 N^2 = (v/H)^2", {"G": 1, "v2": 1, "N2": 1, "vH2": -1}, Num(1)),
    ("(v/H)^2 = (v/M_P)^2 N^2", {"vH2": 1, "vMP2": -1, "N2": -1}, Num(1)),
    ("mu^2/H^2 = (mu/M_P)^2 N^2 (Casimir value)", {"muH2": 1, "muMP2": -1, "N2": -1}, Num(1)),
    ("M_W^2 = g^2 v^2/4", {"mu2": 1, "v2": -1}, Num(GC * GC / 4)),
    ("m* = g'^2 xi/(g^2 + g'^2)", {"mstar": 1, "xi": -1}, Num(CLEV)),
    ("Q^2 = epsilon^2 N^2", {"Qch2": 1, "eps2": -1, "N2": -1}, Num(1)),
    ("P_Phi = 2 lambda/(pi N^2)", {"PPhi": 1, "lamh": -1, "N2": 1}, 2 / PI),
    ("light rays = 2 pi N^2/(c ln 2)", {"nlight": 1, "carr": 1, "N2": -1}, 2 * PI / LN2),
    ("m_3 M_R = Dirac data", {"m32": 1, "MR2": 1, "mD4": -1}, Num(1)),
    ("Lambda/M_P^2 = 3/N^2", {"frac": 1, "N2": 1}, Num(3)),
]

# weights per squared symbol: W_RS is the rescaling H -> sH at fixed G, level, Majorana scale and couplings
# (to leading order in H^4/v^4 for v^2 and the tree masses); W_DIM is the mass dimension
W_RS = {"G": 0, "H2": 2, "Lam": 2, "QI": 2, "Qc": 2, "MP2": 0, "N2": -2, "A": -2, "S": -2, "Jcap": -2,
        "Jnat": -2, "T2": 2, "beta2": -2, "rho2": -2, "ell2": -2, "alphaE": -2, "wald": -2, "IEH": -2,
        "rhoLam": 2, "alphaBF": 2, "v2": 0, "vH2": -2, "vMP2": 0, "mu2": 0, "muH2": -2, "muMP2": 0,
        "mstar": 0, "xi": 0, "Qch2": -2, "eps2": 0, "PPhi": 2, "lamh": 0, "nlight": -2, "carr": 0,
        "m32": 0, "MR2": 0, "mD4": 0, "frac": 2}
W_DIM = {"G": -2, "H2": 2, "Lam": 2, "QI": 2, "Qc": 2, "MP2": 2, "N2": 0, "A": -2, "S": 0, "Jcap": 0,
         "Jnat": 0, "T2": 2, "beta2": -2, "rho2": -2, "ell2": -2, "alphaE": -2, "wald": 0, "IEH": 0,
         "rhoLam": 4, "alphaBF": 0, "v2": 2, "vH2": 0, "vMP2": 0, "mu2": 2, "muH2": 0, "muMP2": 0,
         "mstar": 2, "xi": 2, "Qch2": 0, "eps2": 0, "PPhi": 0, "lamh": 0, "nlight": 0, "carr": 0,
         "m32": 2, "MR2": 2, "mD4": 4, "frac": 0}
SYMBOLS = sorted(W_RS)


def product(q, exps):
    out = Num(1)
    for s, e in exps.items():
        out = out * q[s] ** e
    return out


def weight(exps, w):
    return sum(e * w[s] for s, e in exps.items())


def row(exps):
    return [F(exps.get(s, 0)) for s in SYMBOLS]


def unit_row(s):
    return [F(1) if t == s else F(0) for t in SYMBOLS]


# --------------------------------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------------------------------

def check_every_audited_monomial_relation_holds_in_three_exact_models():
    premise("synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations")
    premise("synthesis.smallness-monomials-exact-hierarchy-casimir")
    premise("synthesis.imported-gibbons-hawking-entropy")
    premise("synthesis.de-sitter-entropy-pi-n-squared")
    premise("synthesis.de-sitter-mode-count")
    premise("synthesis.de-sitter-temperature-frozen-point-norm")
    premise("synthesis.de-sitter-field-fixes-the-observer-tube-point")
    premise("synthesis.euler-term-horizon-entropy-shift")
    premise("synthesis.promoted-norm-weyl-clock-flat-weight")
    premise("synthesis.frozen-point-action-is-bf-transport-broken-by-the-blade-i-wedge-x")
    premise("standard-model.imported-frozen-point-dictionary")
    premise("synthesis.rung-field-on-the-lift-locus")
    premise("dark-energy.vacuum-region-registration-condition")
    premise("dark-matter.stored-asymmetry-charge-not-number")
    premise("synthesis.holographic-thermal-fluctuations-fall-short-in-the-descent-window")
    premise("synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping")
    premise("synthesis.majorana-scale-free-on-pati-salam-route")
    premise("synthesis.promoted-norm-one-global-pair")
    ok = len(RELATIONS) == 31 and len(SYMBOLS) == 38
    held = 0
    for name in ("A", "B", "C"):
        q = quantities(*MODELS[name])
        for label, exps, const in RELATIONS:
            good = product(q, exps) == const
            held += 1 if good else 0
            ok = ok and good
    ok = ok and held == 93
    qa, qb, qc = (quantities(*MODELS[n]) for n in ("A", "B", "C"))
    # what moves and what does not between A and B (one level, two values of H)
    ok = ok and qa["N2"] == Num(441, -1, 1) and qb["N2"] == Num(256, -1, 1) and qc["N2"] == qa["N2"]
    ok = ok and qa["Jcap"] == 441 and qb["Jcap"] == 256 and qa["S"] == Num(441, 0, 1)
    ok = ok and qa["xi"] == qb["xi"] == F(52000, 9) and qc["xi"] == 12000
    ok = ok and qa["xi"] * G_NEWTON == qb["xi"] * G_NEWTON and qa["MR2"] * G_NEWTON == qb["MR2"] * G_NEWTON
    ok = ok and qa["Nstar"] == 3104 and qb["Nstar"] == 4481 and qc["Nstar"] == 4896
    ok = ok and qa["vH2"] == F(97, 36) and qb["vH2"] == F(8962, 3969) and qc["vH2"] == F(17, 4)
    ok = ok and qa["Qc"] == -2304 and qb["Qc"] == -3969
    ok = ok and qa["lift"] == 0 and qb["lift"] == 0 and qc["lift"] == 0
    # the inputs that enter no relation with H or G are pinned by value
    ok = ok and qa["Qch2"] == Num(F(441, 10000), -1, 1) and qa["m32"] == F(81, 1000000)
    ok = ok and qa["nlight"] == 441 and qb["nlight"] == 256 and qa["PPhi"] == Num(F(2, 441), 0, -1)
    ok = ok and qa["T2"] == Num(576, -2, 0) and qa["rho2"] == F(1, 576) and qa["IEH"] == Num(-441, 0, 1)
    ok = ok and GA.eq(GA.add(GA.mul(VV, WW, SQ), GA.mul(WW, VV, SQ)), GA.sc(1))
    GA.check("(i) each of the 31 monomial relations of the audited table holds in the three exact models "
             "(93 evaluations), every quantity computed from its own stored definition; A and B have one "
             "level xi G and one Majorana scale and N^2 = 441 ln 2/pi against 256 ln 2/pi, A and C have one "
             "N and two levels", ok)
    return ok


def check_scalings_preserving_the_monomial_relations_move_n_the_level_and_the_majorana_scale_independently():
    premise("synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations")
    premise("synthesis.smallness-monomials-exact-hierarchy-casimir")
    premise("synthesis.majorana-scale-free-on-pati-salam-route")
    E = [row(exps) for _, exps, _ in RELATIONS]
    r = GA.field_rank(E)
    ok = r == 28 and len(SYMBOLS) - r == 10
    # the two named scalings carry every relation to itself
    ok = ok and all(weight(exps, W_RS) == 0 for _, exps, _ in RELATIONS)
    ok = ok and all(weight(exps, W_DIM) == 0 for _, exps, _ in RELATIONS)
    ok = ok and W_RS["N2"] == -2 and W_RS["G"] == 0 and W_RS["xi"] == 0 and W_RS["MR2"] == 0
    ok = ok and W_RS["S"] == W_RS["Jcap"] == W_RS["vH2"] == W_RS["muH2"] == -2
    # with G pinned, the exponents of N^2, the level and the Majorana scale are independent of the row
    # space and of one another: no monomial N^a (xi G)^b (M_R^2 G)^c, (a, b, c) != 0, is a consequence
    ok = ok and sum(unit_row("G")) == 1 and len(unit_row("G")) == 38
    pinned = E + [unit_row("G")]
    r0 = GA.field_rank(pinned)
    r3 = GA.field_rank(pinned + [unit_row("N2"), unit_row("xi"), unit_row("MR2")])
    ok = ok and r0 == 29 and r3 == 32
    ok = ok and GA.field_rank(pinned + [unit_row("N2")]) == 30
    # control: quantities that the table does tie to N are not independent of it once G is pinned
    ok = ok and GA.field_rank(pinned + [unit_row("N2"), unit_row("S")]) == 30
    ok = ok and GA.field_rank(pinned + [unit_row("N2"), unit_row("Jcap")]) == 30
    ok = ok and GA.field_rank(pinned + [unit_row("N2"), unit_row("H2")]) == 30
    ok = ok and GA.field_rank(pinned + [unit_row("N2"), unit_row("v2"), unit_row("vH2")]) == 31
    GA.check("(ii) the exponent matrix of the 31 relations in 38 symbols has rank 28, so the scalings that "
             "carry every relation to itself form a space of dimension 10 containing the rescaling of the "
             "norm at fixed G (weight -1 on N, -2 on the entropy, the counts, (v/H)^2 and each mass in Hubble "
             "units; 0 on G, the level and the Majorana scale) and the change of unit; with G pinned the "
             "exponents of N, the level and the Majorana scale stay independent (rank 29 to 32), while the "
             "entropy, the count and H are tied to N (rank 30)", ok)
    return ok


def V_pure_d_term(H2, zeta):
    """The stored D-term potential along the lift family as a rational function of lambda (kappa = 0)."""
    lam = GA.RF.var()
    c = GA.RF.const
    u2 = c(H2 * H2) / (lam * lam)
    m = (u2 - lam * lam) * c(F(1, 2))
    half_m = m * c(F(1, 2))
    return (c(GC * GC / 4) * m * m + c(GP * GP) * (half_m - c(zeta)) * (half_m - c(zeta))) * c(F(1, 2))


def check_vacuum_at_one_level_for_every_h_is_source_free_with_one_constant_and_the_weak_scale_relation():
    premise("synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus")
    premise("synthesis.d-term-level-free-at-fixed-n")
    premise("synthesis.constant-d-term-level-fixes-weak-scale-against-planck-under-promotion")
    premise("synthesis.imported-einstein-cartan-matter-coupling")
    ok = True
    vstar = {}
    for name in ("A", "B", "C"):
        H, lam = MODELS[name]
        q = quantities(H, lam)
        xi = q["xi"].q
        V = V_pure_d_term(H * H, xi / 2)
        d1 = V.deriv()
        ok = ok and d1.eval(lam) == 0 and d1.deriv().eval(lam) > 0 and d1.eval(lam + 1) != 0
        ok = ok and 0 < lam < H
        vstar[name] = V.eval(lam)
        # the closed form of the vacuum value: no H in it
        ok = ok and vstar[name] == GC * GC * GP * GP * xi * xi / (8 * (GC * GC + GP * GP))
        # the stored dependence of the weak scale on H at fixed level, and the weak-scale relation
        ok = ok and q["Nstar"] * q["Nstar"] == q["mstar"] * q["mstar"] + q["H2"] * q["H2"]
        lhs = q["vMP2"] * q["vMP2"]
        ok = ok and lhs == 4 * CLEV * CLEV * (q["xi"] * G_NEWTON) ** 2 + 4 * q["N2"] ** -2
        # joint map: (v/H)^4 = 4 (1 + c^2 xi^2/H^4)
        ok = ok and q["vH2"] * q["vH2"] == 4 * (1 + CLEV * CLEV * q["xi"] * q["xi"] / (q["H2"] * q["H2"]))
    ok = ok and vstar["A"] == vstar["B"] == F(54080000, 81) and vstar["C"] == 2880000
    # with the constant w0 = -V* of the level, the vacuum stress vanishes in A and in B: the de Sitter
    # rate of the frame equation is the frozen point's norm in both, with one set of constants of the action
    w0 = -vstar["A"]
    for name in ("A", "B"):
        q = quantities(*MODELS[name])
        lam_eff = q["Lam"] + 8 * PI * G_NEWTON * Num(vstar[name] + w0)
        ok = ok and lam_eff == q["Lam"] and lam_eff / 3 == q["QI"]
    # without the constant the two rates differ, by the same amount in A and B
    shift = 8 * PI * G_NEWTON * Num(vstar["A"]) / 3
    ok = ok and shift == Num(F(54080000 * 8, 81 * 3 * 1008 ** 2), 2, -1)
    # with the stored added invariant kappa N*^2 the vacuum value moves with H: by kappa (H_B^4 - H_A^4)
    kap = F(1, 5)
    na, nb = quantities(*MODELS["A"])["Nstar"].q, quantities(*MODELS["B"])["Nstar"].q
    ok = ok and kap * (nb * nb - na * na) == kap * (63 ** 4 - 48 ** 4) == 2088909
    GA.check("(iii) at kappa = 0 the frames of A, B, C are minima along the lift family at their levels; the "
             "vacuum value of the potential is g^2 g'^2 xi^2/(8 (g^2 + g'^2)), the same in A and B "
             "(54080000/81), so one constant w0 makes the vacuum source-free for every H at that level; "
             "N*^2 = m*^2 + H^4, (v/M_P)^4 = 4 c^2 (xi G)^2 + 4 N^-4 and (v/H)^4 = 4 (1 + c^2 xi^2/H^4) hold "
             "in all three; with kappa N*^2 added the vacuum value moves by kappa (H_B^4 - H_A^4) = 2088909", ok)
    return ok


def check_stored_formulas_not_carried_to_themselves_by_the_rescaling():
    premise("synthesis.majorana-scale-not-carried-by-rung-frame-boost")
    premise("families.why-kinematic-attacks-had-fail")
    premise("synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall")
    premise("synthesis.promoted-norm-one-global-pair")
    qa, qb = quantities(*MODELS["A"]), quantities(*MODELS["B"])
    ok = True
    # (a) the weight-two Majorana tie M^2 = k^2 (v^4/(2 H^2) - H^2): the factor k^2 it needs differs
    #     between A and B at one Majorana scale
    ka = qa["MR2"] / (qa["v2"] * qa["v2"] / (2 * qa["H2"]) - qa["H2"])
    kb = qb["MR2"] / (qb["v2"] * qb["v2"] / (2 * qb["H2"]) - qb["H2"])
    ok = ok and ka == F(1125000, 6817) and kb == F(3969000000, 24405761) and ka != kb
    # (b) the Zel'dovich-Weinberg relation m_h^3 ~ M_P^2 H, squared: mh2^3 = const MP2^2 H2
    zw = {"mu2": 3, "MP2": -2, "H2": -1}
    ok = ok and weight(zw, W_DIM) == 0 and weight(zw, W_RS) == -2
    ok = ok and product(qa, zw) != product(qb, zw)
    # (c) the de Sitter root of the anomaly-corrected equation with Lambda neglected, H^2 = Mbar_P^2/(2 alpha)
    #     with Mbar_P^-2 = 8 pi G and alpha = 127/(720 pi^2): N^2 = 16 pi alpha = 127/(45 pi)
    alpha = Num(F(127, 720), -2, 0)
    root = 16 * PI * alpha
    ok = ok and root == Num(F(127, 45), -1, 0)
    ok = ok and weight({"N2": 1}, W_RS) == -2 and qa["N2"] != root and qb["N2"] != root
    # (d) the cut-off convention Lambda_max = M_P^2 of the Liouville fraction is a relation between
    #     symbols of weight 0 only (it names no Lambda of a solution); the fraction itself has weight 2
    ok = ok and weight({"frac": 1}, W_RS) == 2 and qa["frac"] != qb["frac"]
    ok = ok and qa["frac"] * qa["N2"] == 3 and qb["frac"] * qb["N2"] == 3
    GA.check("(iv) three stored formulas are not carried to themselves: the weight-two Majorana tie (it needs "
             "k^2 = 1125000/6817 in A and 3969000000/24405761 in B at one Majorana scale), the relation "
             "m_h^3 ~ M_P^2 H (weight -2), and the de Sitter root N^2 = 127/(45 pi) of the anomaly-corrected "
             "equation with Lambda neglected; the Liouville fraction 3/N^2 moves with N", ok)
    return ok


def check_anomaly_corrected_de_sitter_rate_with_lambda_restored_bounds_n_below_and_fixes_nothing():
    premise("synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall")
    # with x = 2 alpha H_p^2/Mbar^2 and y = 2 alpha Lambda/(3 Mbar^2) = 16 pi alpha/N^2 the equation
    # 3 Mbar^2 H_p^2 (1 - x) = Lambda Mbar^2 reads x (1 - x) = y; real roots exactly for y <= 1/4
    alpha = Num(F(127, 720), -2, 0)
    y_times_n2 = 16 * PI * alpha
    bound = 4 * y_times_n2                                   # N^2 >= 64 pi alpha
    ok = bound == Num(F(508, 45), -1, 0)
    # the small root is a function of y for every 0 < y <= 1/4: exact instances with rational roots
    count = 0
    for y, x in ((F(3, 16), F(1, 4)), (F(2, 9), F(1, 3)), (F(1, 4), F(1, 2)), (F(99, 10000), F(1, 100))):
        ok = ok and x * (1 - x) == y and x <= F(1, 2) and (1 - 2 * x) ** 2 == 1 - 4 * y
        ok = ok and (1 - x) * (1 - (1 - x)) == y              # the large root 1 - x
        count += 1
    ok = ok and count == 4
    # no real root above 1/4: the discriminant 1 - 4 y is negative
    ok = ok and 1 - 4 * F(26, 100) < 0
    # first-order shift of the rate at small y: H_p^2 = (Lambda/3)(1 + y + 2 y^2 + ...), since x = y + y^2 + 2 y^3 ...
    yy = F(1, 10 ** 6)
    ok = ok and (yy + yy ** 2) * (1 - (yy + yy ** 2)) - yy == -2 * yy ** 3 - yy ** 4
    GA.check("(v) with Lambda restored the anomaly-corrected de Sitter rate obeys x (1 - x) = 16 pi alpha/N^2, "
             "x = 2 alpha H_p^2/Mbar_P^2: real exactly for N^2 >= 64 pi alpha = 508/(45 pi) at "
             "alpha = 127/(720 pi^2), with the small root x = y + y^2 + O(y^3); a lower bound of order one "
             "on N and no value", ok)
    return ok


def check_whole_horizon_counts_restrict_the_rescaling_to_ratios_of_whole_numbers():
    premise("synthesis.de-sitter-mode-count")
    premise("synthesis.constant-d-term-level-fixes-weak-scale-against-planck-under-promotion")
    qa, qb = quantities(*MODELS["A"]), quantities(*MODELS["B"])
    ok = qa["Jcap"].whole() and qb["Jcap"].whole() and qa["Jcap"] == 441 and qb["Jcap"] == 256
    # the one-nat count of the same models is ln 2 times the capacity count: not of rational type
    ok = ok and qa["Jnat"] == Num(441, 0, 1) and not qa["Jnat"].rational()
    ok = ok and qa["Jnat"] / qa["Jcap"] == LN2
    # the rescaling between two whole counts: s^2 = n/n'
    s2 = qb["H2"] / qa["H2"]
    ok = ok and s2 == F(441, 256) and s2 == qa["Jcap"] / qb["Jcap"]
    # for every whole n there is a model at the level of A with count n: H^2 = 1008^2/n; the frame need not
    # be rational, the invariants are: N*^2 = m*^2 + H^4 and the relations in squares
    mstar = F(2080)
    ok = ok and qa["mstar"] == mstar and qb["mstar"] == mstar
    done = 0
    for n in (1, 2, 7, 441, 1000003):
        H2 = F(1008 ** 2, n)
        nstar2 = mstar * mstar + H2 * H2
        N2 = (1 / G_NEWTON) / Num(H2)
        jcap = (4 * PI / Num(H2)) / (4 * LN2 * G_NEWTON)
        ok = ok and jcap == n and N2 == Num(n, -1, 1)
        v4 = 4 * nstar2                                       # v^4 = 4 N*^2
        ok = ok and Num(v4) * G_NEWTON ** 2 == 4 * (Num(mstar) * G_NEWTON) ** 2 + 4 * N2 ** -2
        ok = ok and nstar2 > mstar * mstar                    # a frame with 0 < lambda^2 = N* - m* exists
        done += 1
    ok = ok and done == 5
    GA.check("(vi) the models A and B have whole horizon counts 441 and 256 in the capacity convention "
             "(the one-nat count is ln 2 times that), the rescaling between them has s^2 = 441/256, and at "
             "the level of A a model exists with every whole count tried (1, 2, 7, 441, 1000003), with "
             "N^2 = n ln 2/pi", ok)
    return ok
