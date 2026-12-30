"""The mirror's conversion: stationarity, sensitivity to the deposit and the charge term: exact checks.

The fermions are three families of the fifteen, with the charges of the five-mode module in the occupation basis
(pair modes 1, 2, 3; slot modes 4, 5) exactly as in the checks of
synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio. The bosons of the
stored form are the two components of one doublet (hypercharge 1/2) and the weak boson of charge one with two
helicities; a boson state counts twice a fermion state. A species is (weight, charges); the susceptibility form is
chi(X, X') = sum of weight X X'. The equilibrium state in a space of conserved charges with prescribed charge
values is the solution of a Gram system (GA.field_solve).

Phases: unbroken, neutral gauge charges Y and T_3; broken, the electric charge alone. The interpolating form adds
6 x X(phi0) X'(phi0), x = (v/T)^2, for a condensate of the neutral component phi0, with Y and T_3 neutral.
"""
from fractions import Fraction as F
from itertools import combinations

import GA
from tp_premise import premise

GRAM = "synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio"
RELATION = "synthesis.imported-equilibrium-baryon-number-as-a-fraction-of-b-minus-l"
CHARGES = "synthesis.abelian-charges-of-the-sixteen-and-the-terms-that-break-them"
KERNEL = "dark-tower-matter.mirrors-composition"

MODES = (1, 2, 3, 4, 5)
PAIR, SLOT = (1, 2, 3), (4, 5)
EVEN = [frozenset(c) for r in range(6) for c in combinations(MODES, r) if r % 2 == 0]


def jk(S):
    return len(S & set(SLOT)), len(S & set(PAIR))


def bml(S):
    return 1 - F(2, 3) * jk(S)[1]


def sign(S):
    return -(-1) ** jk(S)[0]


def n_b(S):
    return (bml(S) + sign(S)) / 4


def n_l(S):
    return (sign(S) - 3 * bml(S)) / 4


def hyp(S):
    return F(jk(S)[0] - 1, 2) + bml(S) / 2


def t3(S):
    return F((4 in S) - (5 in S), 2)


FIFTEEN = [S for S in EVEN if jk(S) != (0, 0)]
FAMILIES = (0, 1, 2)
KEYS = ("BL", "B", "Y", "T3", "Q", "D0", "D1", "D2", "E0", "E1", "E2", "UD0")


def fermion(S, f):
    """Charges of a state of family f. D_g = B/3 - L_g; E_g is the number of the conjugate right-handed charged
    lepton e^c of family g (minus the right-handed electron number); UD0 is the number of u^c minus that of d^c
    in family 0."""
    c = {"BL": bml(S), "B": n_b(S), "Y": hyp(S), "T3": t3(S), "Q": hyp(S) + t3(S)}
    for g in FAMILIES:
        c["D%d" % g] = n_b(S) / 3 - (n_l(S) if g == f else 0)
        c["E%d" % g] = F(int(jk(S) == (2, 0) and g == f))
    c["UD0"] = F(int(f == 0) * (int(jk(S) == (0, 2)) - int(jk(S) == (2, 2))))
    return c


def boson(y, t):
    c = {k: F(0) for k in KEYS}
    c.update({"Y": F(y), "T3": F(t), "Q": F(y) + F(t)})
    return c


PHI0 = boson(F(1, 2), F(-1, 2))
SPECIES = [(F(1), fermion(S, f)) for f in FAMILIES for S in FIFTEEN]
SPECIES += [(F(2), boson(F(1, 2), F(1, 2))), (F(2), PHI0), (F(4), boson(0, 1))]
GAUGE = {"unbroken": ("Y", "T3"), "broken": ("Q",)}
FLAVOURS = ("D0", "D1", "D2")


def chi(X, Xp, x=0):
    return sum(w * c[X] * c[Xp] for w, c in SPECIES) + 6 * F(x) * PHI0[X] * PHI0[Xp]


def state(space, values, x=0):
    """The potentials mu = sum c_A X_A of the state of the space with chi(X_A, mu) = values[A], as a function
    on species, held as the coefficient dictionary."""
    M = [[chi(A, B, x) for B in space] for A in space]
    return dict(zip(space, GA.field_solve(M, [F(v) for v in values])))


def density(X, mu, x=0):
    return sum(c * chi(X, A, x) for A, c in mu.items())


def potential(mu, c):
    return sum(co * c[A] for A, co in mu.items())


def full_equilibrium(phase, x=0):
    g = GAUGE[phase]
    return state(g + ("BL",), (0,) * len(g) + (1,), x)


def check_full_equilibrium_is_stationary_under_every_subset_of_pairings():
    """(i): the full-equilibrium state at unit B - L is the state, in every larger space of conserved charges,
    that has its own values of those charges; so baryon number does not move when pairings decouple."""
    premise(GRAM)
    premise(CHARGES)
    ok = True
    extra = ("E0", "E1", "E2", "UD0")
    ratios = {"unbroken": F(28, 79), "broken": F(12, 37)}
    count = 0
    for phase in ("unbroken", "broken"):
        g = GAUGE[phase]
        mu0 = full_equilibrium(phase)
        ok = ok and density("B", mu0) == ratios[phase] and density("BL", mu0) == 1
        # the full-equilibrium state with flavours conserved separately and equal is the same state
        muf = state(g + FLAVOURS, (0,) * len(g) + (F(1, 3),) * 3)
        ok = ok and all(potential(mu0, c) == potential(muf, c) for w, c in SPECIES)
        for r in range(len(extra) + 1):
            for sub in combinations(extra, r):
                space = g + FLAVOURS + sub
                values = [density(A, mu0) for A in space]
                mu = state(space, values)
                ok = ok and all(potential(mu, c) == potential(mu0, c) for w, c in SPECIES)
                ok = ok and density("B", mu) == ratios[phase]
                count += 1
    ok = ok and count == 32
    # between the phases the state is not stationary: the two ratios differ by 88/2923
    ok = ok and ratios["unbroken"] - ratios["broken"] == F(88, 2923)
    GA.check("the full-equilibrium state is stationary under every subset of decoupled pairings, in each phase", ok)
    return ok


def kernel_baryon_coefficients(removed):
    """The unbroken phase by the potentials of the multiplets (columns Q_f, u_f, d_f, L_f, e_f for three families,
    then H), as in the check of the cited composition result: the kernel of the equilibrated reactions, then
    hypercharge neutrality and prescribed D_f and right-handed electron numbers. Returns the coefficients of
    n_B on (D_0, D_1, D_2) and on the removed right-handed numbers."""
    def col(kind, f):
        return 5 * f + ("Q", "u", "d", "L", "e").index(kind)
    H = 15
    rows = []
    r = [F(0)] * 16
    for f in FAMILIES:
        r[col("Q", f)] = F(3)
        r[col("L", f)] = F(1)
    rows.append(r)                                           # the anomalous weak process
    for f in FAMILIES:
        for g in FAMILIES:                                   # quark pairings, with mixing
            r = [F(0)] * 16
            r[col("Q", f)], r[col("u", g)], r[H] = F(-1), F(1), F(-1)
            rows.append(r)
            r = [F(0)] * 16
            r[col("Q", f)], r[col("d", g)], r[H] = F(-1), F(1), F(1)
            rows.append(r)
        if f not in removed:                                 # charged-lepton pairing, family-diagonal
            r = [F(0)] * 16
            r[col("L", f)], r[col("e", f)], r[H] = F(-1), F(1), F(1)
            rows.append(r)
    ker = GA.field_kernel(rows)

    def functional(kind_weights, fam=None, higgs=0):
        v = [F(0)] * 16
        for f in FAMILIES:
            if fam is None or f == fam:
                for kind, w in kind_weights.items():
                    v[col(kind, f)] = F(w)
        v[H] = F(higgs)
        return v
    baryon = functional({"Q": 2, "u": 1, "d": 1})
    hyper = functional({"Q": 1, "u": 2, "d": -1, "L": -1, "e": -1}, higgs=2)
    conds = [hyper]
    for f in FAMILIES:
        lep = functional({"L": 2, "e": 1}, fam=f)
        conds.append([b / 3 - l for b, l in zip(baryon, lep)])
    for f in removed:
        conds.append(functional({"e": 1}, fam=f))
    if len(ker) != len(conds):
        return None
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    M = [[dot(c, k) for k in ker] for c in conds]
    out = []
    for i in range(1, len(conds)):
        rhs = [F(int(j == i)) for j in range(len(conds))]
        co = GA.field_solve(M, rhs)
        out.append(sum(a * dot(baryon, k) for a, k in zip(co, ker)))
    return out


def check_sensitivity_of_the_mirror_share_to_the_deposit():
    """(ii): with the right-handed electron number of one flavour conserved, the baryon number as a function of
    the conserved charges, in both phases and both conventions for lepton flavour, and by the kernel method."""
    premise(GRAM)
    premise(RELATION)
    premise(KERNEL)
    ok = True
    # flavours conserved separately: n_B = p D_0 + q (D_1 + D_2) - k n(e^c_0), with n_e = -n(e^c_0)
    pins = {"unbroken": (F(6, 13), F(12, 37), F(198, 481), F(-3, 79), F(7821, 6734)),
            "broken": (F(206, 461), F(140, 461), F(198, 461), F(-7, 111), F(1221, 922))}
    mixed = {"unbroken": (F(22, 71), F(869, 994)), "broken": (F(66, 203), F(407, 406))}
    # n_e^eq = e1 D_0 + e2 (D_1 + D_2): the coefficients (e1, e2) in the two phases
    eqs = {"unbroken": (F(-185, 711), F(52, 711)), "broken": (F(-95, 333), F(16, 333))}
    for phase in ("unbroken", "broken"):
        g = GAUGE[phase]
        space = g + FLAVOURS + ("E0",)
        co = []
        for A in FLAVOURS + ("E0",):
            mu = state(space, [int(B == A) for B in space])
            co.append(density("B", mu))
        p, q, k, ne, slope = pins[phase]
        ok = ok and co == [p, q, q, -k]
        mu0 = full_equilibrium(phase)
        c = density("B", mu0)
        # the right-handed electron number of the full equilibrium per unit B - L, and the slope of the share
        ok = ok and -density("E0", mu0) == ne and k / c == slope
        # the full-equilibrium value of n_e at given flavour charges, and the equal-flavour value from it
        full = state(g + FLAVOURS, (0,) * len(g) + (1, 0, 0))
        other = state(g + FLAVOURS, (0,) * len(g) + (0, 1, 0))
        ok = ok and (-density("E0", full), -density("E0", other)) == eqs[phase]
        ok = ok and (eqs[phase][0] + 2 * eqs[phase][1]) / 3 == ne
        # an unequal deposit: the full equilibrium still has n_B = c (B - L), and the slope in y, measured from the
        # full-equilibrium n_e at these flavour charges, is the same
        dist = (F(1, 2), F(1, 5), F(3, 10))
        mud = state(g + FLAVOURS, (0,) * len(g) + dist)
        ok = ok and density("B", mud) == c and -density("E0", mud) == eqs[phase][0] * dist[0] + eqs[phase][1] * (dist[1] + dist[2])
        mu = state(space, (0,) * len(g) + dist + (density("E0", mud) - F(1, 50),))
        ok = ok and density("B", mu) == c * (1 + slope * F(1, 50))
        # measured from the equal-flavour value instead, the unequal deposit does not give that slope
        mu = state(space, (0,) * len(g) + dist + (-ne - F(1, 50),))
        ok = ok and density("B", mu) != c * (1 + slope * F(1, 50))
        # measured from the equal-flavour value the slope holds exactly when D_0 = 1/3, whatever the other two
        third = (F(1, 3), F(3, 5), F(1, 15))
        mu = state(space, (0,) * len(g) + third + (-ne - F(1, 50),))
        ok = ok and density("B", mu) == c * (1 + slope * F(1, 50))
        # a displaced deposit: n_e = n_e^eq + y at D_f = 1/3 each gives n_B = c (1 + slope y)
        y = F(1, 50)
        mu = state(space, (0,) * len(g) + (F(1, 3),) * 3 + (density("E0", mu0) - y,))
        ok = ok and density("B", mu) == c * (1 + slope * y)
        # lepton flavours equilibrated among themselves: one conserved B - L and the right-handed number
        space1 = g + ("BL", "E0")
        mu = state(space1, (0,) * len(g) + (0, 1))
        k1, slope1 = mixed[phase]
        ok = ok and -density("B", mu) == k1 and k1 / c == slope1
    # the kernel method in the unbroken phase reproduces the coefficients, and the full network has none to add
    ok = ok and kernel_baryon_coefficients(()) == [F(28, 79)] * 3
    ok = ok and kernel_baryon_coefficients((0,)) == [F(6, 13), F(12, 37), F(12, 37), F(198, 481)]
    # no conversion at all: the share is the deposit's baryon fraction over c, at most 1/c
    ok = ok and 1 / F(28, 79) == F(79, 28) and 1 / F(12, 37) == F(37, 12)
    GA.check("the share moves by 7821/6734 (unbroken) and 1221/922 (broken) per unit right-handed electron number", ok)
    return ok


def check_condensate_form_reproduces_the_imported_relation_and_the_charge_term():
    """(iii): with the condensate's term the ratio is 4(77 + 27x)/(869 + 333x), the imported relation at
    m_W^2/m_D^2 = 3x/22; the susceptibility of B - L is (869 + 333x)/(121 + 33x); the charge's free energy."""
    premise(GRAM)
    premise(RELATION)
    ok = True
    for x in (F(0), F(1, 3), F(1), F(36, 25), F(9, 4), F(10), F(1000)):
        mu0 = full_equilibrium("unbroken", x)
        c = density("B", mu0, x)
        ok = ok and c == 4 * (77 + 27 * x) / (869 + 333 * x)
        w = 3 * x / 22                                           # m_W^2/m_D^2 at m_D^2 = (11/6) g^2 T^2
        ok = ok and c == (28 + 72 * w) / (79 + 222 * w)
        # chi_eff = (B - L)/mu_(B-L): the reciprocal of the coefficient of B - L in mu0
        chi_eff = 1 / mu0["BL"]
        ok = ok and chi_eff == (869 + 333 * x) / (121 + 33 * x)
        # the charge's free energy in units N^2 T^4 is 1/(12 chi_eff); its drop from x = 0
        ok = ok and F(1, 12) / chi_eff - F(1, 12) * F(11, 79) == -F(88, 79) * x / (869 + 333 * x)
    # the two ends are the stored phases: 28/79 and 79/11 at x = 0; 12/37 and 111/11 as x grows
    ok = ok and F(4 * 27, 333) == F(12, 37) and F(333, 33) == F(111, 11)
    broken = full_equilibrium("broken")
    ok = ok and 1 / broken["BL"] == F(111, 11) and density("B", broken) == F(12, 37)
    # the slope of the charge's free energy at x = 0 is -8/6241 = -88/(79 * 869), and 6241 = 79^2
    ok = ok and F(88, 79 * 869) == F(8, 6241) and 79 * 79 == 6241
    GA.check("the condensate form gives 4(77 + 27x)/(869 + 333x) and the charge term -(8/6241) N^2 T^4 x", ok)
    return ok


# sample couplings (gamma, lambda), temperatures t = 1 - T0^2/T^2 and expectation values x (inputs, not asserted)
COUPLINGS = ((F(2, 5), F(1, 8)), (F(3, 8), F(13, 100)), (F(1, 2), F(1, 10)))
TEMPERATURES = (F(1), F(3, 4), F(1, 10))
MINIMA = (F(36, 25), F(9, 4))


def check_conditional_threshold_for_the_unbroken_phase():
    """(iv): with V/T^4 = (g/2) t x + (l/4) x^2 - (88/79) N^2 x/(869 + 333x), t = 1 - T0^2/T^2, the symmetric point
    is a local minimum exactly when 16 N^2 < 6241 g t; the broken minimum at x obeys the stated relation."""
    premise(GRAM)
    ok = True

    def slope(g, l, t, n2, x):
        """dV/dx in units T^4."""
        return g * t / 2 + l * x / 2 - F(88, 79) * n2 * 869 / (869 + 333 * x) ** 2
    for g, l in COUPLINGS:
        crit = 6241 * g / 16                                     # N^2 at which the symmetric point is lost at t = 1
        for t in TEMPERATURES:
            ok = ok and slope(g, l, t, crit * t, F(0)) == 0
            ok = ok and slope(g, l, t, crit * t * F(99, 100), F(0)) > 0 > slope(g, l, t, crit * t * F(101, 100), F(0))
        # the broken minimum at t = 1: N^2 = (79/(88 * 869)) (g/2 + l x/2) (869 + 333 x)^2
        for x in MINIMA:
            n2 = F(79, 88 * 869) * (g / 2 + l * x / 2) * (869 + 333 * x) ** 2
            ok = ok and slope(g, l, F(1), n2, x) == 0 and n2 > crit
            # the small-x form of the charge term gives a smaller N^2 at the same x: (6241/16)(g + l x)
            ok = ok and F(6241, 16) * (g + l * x) < n2
    # pinned sample: g = 2/5 gives N^2 = 6241/40, N between 12.49 and 12.50; (79/4)^2 = 6241/16
    ok = ok and 6241 * F(2, 5) / 16 == F(6241, 40) and F(1249, 100) ** 2 < F(6241, 40) < (F(1249, 100) + F(1, 100)) ** 2
    ok = ok and F(79, 4) ** 2 == F(6241, 16)
    # at v/T = 6/5 and g = 2/5, l = 1/8: the exact form needs N between 23.3 and 23.4, the small-x form
    # N^2 = (6241/16)(29/50), N about 15.0
    x = F(36, 25)
    n2 = F(79, 88 * 869) * (F(1, 5) + F(1, 16) * x) * (869 + 333 * x) ** 2
    ok = ok and F(233, 10) ** 2 < n2 < F(234, 10) ** 2
    small = F(6241, 16) * (F(2, 5) + F(1, 8) * x)
    ok = ok and small == F(6241, 16) * F(29, 50) and F(150, 10) ** 2 < small < (F(150, 10) + F(1, 10)) ** 2
    GA.check("the symmetric point is a local minimum exactly when 16 N^2 < 6241 gamma (1 - T0^2/T^2)", ok)
    return ok
