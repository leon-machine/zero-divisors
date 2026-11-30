"""Integral twists of a window array and the exact entropy at twist one third: exact checks.

Notation of synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter: an array of
ratio r and twist delta has weights (kappa/r)(k + delta); at the Hawking temperature its partition function in
the symmetric ordering is  Phi_delta(r) = q^{B_2(delta)/2} prod_w (1 + q^w),  q = e^{-2 pi/r},  w over
k + delta and k + 1 - delta, k >= 0,  B_2(a) = a^2 - a + 1/6.  Weber's functions on the real variable s, with
x = e^{-pi s}:   f = x^{-1/24} prod (1 + x^{2n-1}),  f_1 = x^{-1/24} prod (1 - x^{2n-1}),
f_2 = sqrt2 x^{1/12} prod (1 + x^{2n}).

Arithmetic: Fractions only.  Enclosures are pairs (lo, hi) of rationals rounded outward to multiples of
10^-40; pi, square roots, exponentials and logarithms come from the certified bounds of series.py.  Numbers
of Q(sqrt2) and Q(sqrt3) are pairs (a, b) = a + b sqrt(d) of Fractions.  Rotors are elements of GA.py's
Clifford engine: in the plane with squares (1, 1), J = e1 e2; in the plane with squares (1, 3) the second
generator stands for sqrt3 times a unit vector, so e1 e2 there is sqrt3 J and the rotors of order three and
six have rational components.
"""
from fractions import Fraction as F

import GA
import series
from tp_premise import premise

DEN = 10 ** 40
KPROD = 30              # factors kept in each Weber product
TERMS = 10              # modes kept in each tower of a defining product
TOL18 = F(1, 10 ** 18)  # widths of the Weber enclosures
TOL15 = F(1, 10 ** 15)  # widths of the entropy and logarithm enclosures
_CACHE = {}


# ---------------------------------------------------------------------------- enclosures
def _dn(x):
    return series.round_down(x, DEN)


def _up(x):
    return series.round_up(x, DEN)


def _pi():
    if "pi" not in _CACHE:
        _CACHE["pi"] = series.pi_bracket(40)
    return _CACHE["pi"]


def _sqrt(n):
    if ("sqrt", n) not in _CACHE:
        _CACHE[("sqrt", n)] = series.sqrt_bounds(F(n), 36)
    return _CACHE[("sqrt", n)]


def _imul(a, b):
    """Product of two enclosures of positive numbers."""
    return (_dn(a[0] * b[0]), _up(a[1] * b[1]))


def _idiv(a, b):
    return (_dn(a[0] / b[1]), _up(a[1] / b[0]))


def _iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _ipow(a, n):
    out = (F(1), F(1))
    for _ in range(n):
        out = _imul(out, a)
    return out


def _iexp(a):
    """Enclosure of exp on an enclosure of a nonnegative number."""
    return (series.exp_bounds(_dn(a[0]))[0], series.exp_bounds(_up(a[1]))[1])


def _ilog(a):
    return (series.log_bounds(a[0])[0], series.log_bounds(a[1])[1])


def _overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def _width(a):
    return a[1] - a[0]


def _digits(x, places):
    """floor(x 10^places): the decimal expansion of x cut after `places` places."""
    y = F(x) * 10 ** places
    return y.numerator // y.denominator


def _cut(a, places):
    """The common truncation of both ends of an enclosure after `places` places, or None if they differ."""
    lo, hi = _digits(a[0], places), _digits(a[1], places)
    return lo if lo == hi else None


def _weber(s):
    """Enclosures of (f, f_1, f_2) at s, s an enclosure of a positive number with e^{-2 pi s} < 1/2."""
    if ("weber", s) in _CACHE:
        return _CACHE[("weber", s)]
    pl, pu = _pi()
    a = (_dn(pl * s[0]), _up(pu * s[1]))                       # pi s
    big = _iexp(a)
    x = _idiv((F(1), F(1)), big)                               # e^{-pi s}
    if not _imul(x, x)[1] < F(1, 2):
        raise ValueError("argument too small for the tail bound")
    e24 = _iexp((a[0] / 24, a[1] / 24))                        # x^{-1/24}
    e12 = _iexp((a[0] / 12, a[1] / 12))                        # x^{-1/12}
    odd_plus = odd_minus = even_plus = (F(1), F(1))
    xp = x                                                     # x^{2n-1}
    for _ in range(KPROD):
        odd_plus = _imul(odd_plus, (1 + xp[0], 1 + xp[1]))
        odd_minus = _imul(odd_minus, (1 - xp[1], 1 - xp[0]))
        xe = _imul(xp, x)                                      # x^{2n}
        even_plus = _imul(even_plus, (1 + xe[0], 1 + xe[1]))
        xp = _imul(xe, x)
    # omitted factors: sum_{n > K} x^{2n-1} = x^{2K+1}/(1 - x^2) <= 2 x^{2K+1} =: T (and the even sum is smaller);
    # 1 <= prod (1 + y) <= 1 + 2 T and 1 - T <= prod (1 - y) <= 1 for T <= 1
    t = 2 * xp[1]
    f = _imul(_imul(e24, odd_plus), (F(1), 1 + 2 * t))
    f1 = _imul(_imul(e24, odd_minus), (1 - t, F(1)))
    f2 = _imul(_imul(_idiv(_sqrt(2), e12), even_plus), (F(1), 1 + 2 * t))
    _CACHE[("weber", s)] = (f, f1, f2)
    return f, f1, f2


def _b2(a):
    return a * a - a + F(1, 6)


def _phi_direct(delta, r, terms):
    """Enclosure of Phi_delta(r) from its defining product, r rational; the twist 0 includes the factor 2
    of its mode of weight zero."""
    pl, pu = _pi()
    c = (_dn(2 * pl / r), _up(2 * pu / r))                     # 2 pi / r
    half = _b2(delta) / 2
    if half <= 0:
        pref = _iexp((c[0] * -half, c[1] * -half))
    else:
        pref = _idiv((F(1), F(1)), _iexp((c[0] * half, c[1] * half)))
    prod = pref
    for k in range(terms):
        for w in (k + delta, k + 1 - delta):
            qw = _idiv((F(1), F(1)), _iexp((c[0] * w, c[1] * w)))
            prod = _imul(prod, (1 + qw[0], 1 + qw[1]))
    # omitted: sum over both towers of q^w, w >= terms, is at most 2 q^terms/(1 - q) <= 4 q^terms
    tail = 4 * _idiv((F(1), F(1)), _iexp((c[0] * terms, c[1] * terms)))[1]
    return _imul(prod, (F(1), 1 + 2 * tail))


def _entropy_third():
    """Enclosure of the entropy sum at (r^2, delta) = (2/3, 1/3): sum over w = k + 1/3, k + 2/3 of
    s(pi sqrt6 w), s(x) = ln(1 + e^{-x}) + x/(e^x + 1) (the function of the cited theorem's check)."""
    pl, pu = _pi()
    r6 = _sqrt(6)
    c = (_dn(pl * r6[0]), _up(pu * r6[1]))                     # 2 pi / r = pi sqrt6
    lo, hi = F(0), F(0)
    terms = 12
    for k in range(terms):
        for w in (k + F(1, 3), k + F(2, 3)):
            e = _iexp((c[0] * w, c[1] * w))
            ln = (series.log_bounds(_dn(1 + 1 / e[1]))[0], series.log_bounds(_up(1 + 1 / e[0]))[1])
            lo += _dn(ln[0] + c[0] * w / (e[1] + 1))
            hi += _up(ln[1] + c[1] * w / (e[0] + 1))
    hi += 4 * (c[1] * (terms + 1) + 1) / _iexp((c[0] * terms, c[1] * terms))[0]      # s(x) < (x + 1) e^{-x}
    return lo, hi


# ---------------------------------------------------------------------------- quadratic fields
def _qmul(u, v, d):
    return (u[0] * v[0] + d * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def _qpow(u, n, d):
    out = (F(1), F(0))
    for _ in range(n):
        out = _qmul(out, u, d)
    return out


def _qnorm(u, d):
    return u[0] * u[0] - d * u[1] * u[1]


def _qenc(u, d):
    """Enclosure of a + b sqrt(d), b of either sign."""
    lo, hi = _sqrt(d)
    return (u[0] + u[1] * (lo if u[1] >= 0 else hi), u[0] + u[1] * (hi if u[1] >= 0 else lo))


# ---------------------------------------------------------------------------- rotors
def _order(t, bound):
    """Order of a rotor R of a Euclidean plane with R + reverse(R) = t: the least n >= 1 with
    R^n + reverse(R)^n = 2, by T_0 = 2, T_1 = t, T_{n+1} = t T_n - T_{n-1}; 0 if it exceeds bound."""
    prev, cur = 2, t
    for n in range(1, bound + 1):
        if cur == 2:
            return n
        prev, cur = cur, t * cur - prev
    return 0


TWISTS = (F(1, 2), F(1, 3), F(1, 4), F(1, 6), F(0))


def check_integral_twists_are_five_and_three_of_them_have_a_real_self_dual_point():
    premise("synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter")
    premise("synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points")
    # twice the scalar part of the window rotor e^{2 pi J delta}: an integer t of size at most 2
    trace = {F(1, 2): -2, F(1, 3): -1, F(1, 4): 0, F(1, 6): 1, F(0): 2}
    for delta in TWISTS:
        t = trace[delta]
        GA.check("the rotor with R + reverse(R) = t has the twist's denominator as its order", _order(t, 12) == delta.denominator)
    GA.check("the integers t with a rotor of finite order are five", [t for t in range(-6, 7) if _order(t, 48)] == [-2, -1, 0, 1, 2])
    GA.check("orders 2, 3, 4, 6, 1", [_order(trace[d], 12) for d in TWISTS] == [2, 3, 4, 6, 1])
    # the rotors themselves: twists 1/4 and 1/2 in the plane with squares (1, 1); twists 1/3 and 1/6 in the
    # plane with squares (1, 3), where e1 e2 is sqrt3 J
    sq = (1, 1)
    one = GA.sc(1)
    j = GA.mul(GA.gen(0), GA.gen(1), sq)
    GA.check("J^2 = -1: the quarter twist's rotor is J, the half twist's is -1", GA.eq(GA.mul(j, j, sq), GA.sc(-1)))
    GA.check("J + reverse(J) = 0", GA.is_zero(GA.add(j, GA.reverse(j))))
    sq3 = (1, 3)
    b = GA.mul(GA.gen(0), GA.gen(1), sq3)
    GA.check("(sqrt3 J)^2 = -3", GA.eq(GA.mul(b, b, sq3), GA.sc(-3)))
    om = GA.scal(F(1, 2), GA.sub(b, one))                      # e^{2 pi J/3}
    rho = GA.scal(F(1, 2), GA.add(b, one))                     # e^{2 pi J/6}
    om2 = GA.mul(om, om, sq3)
    rho2 = GA.mul(rho, rho, sq3)
    GA.check("third twist: R^2 + R + 1 = 0", GA.is_zero(GA.add(om2, om, one)))
    GA.check("third twist: R^3 = 1", GA.eq(GA.mul(om2, om, sq3), one))
    GA.check("third twist: R reverse(R) = 1 and R + reverse(R) = -1",
             GA.eq(GA.mul(om, GA.reverse(om), sq3), one) and GA.eq(GA.add(om, GA.reverse(om)), GA.sc(-1)))
    GA.check("sixth twist: R^2 - R + 1 = 0", GA.is_zero(GA.add(rho2, GA.neg(rho), one)))
    GA.check("sixth twist: R^2 is the third twist's rotor and R^3 = -1",
             GA.eq(rho2, om) and GA.eq(GA.mul(rho2, rho, sq3), GA.sc(-1)))
    # rotors with integer components: four in Z[J] (norm a^2 + b^2), six in Z[e^{2 pi J/3}] (norm a^2 - ab + b^2)
    box = range(-3, 4)
    GA.check("the rotors a + c J of Z[J] are 1, -1, J, -J",
             [(a, c) for a in box for c in box if a * a + c * c == 1] == [(-1, 0), (0, -1), (0, 1), (1, 0)])
    GA.check("the rotors a + c R_{1/3} of the lattice with a sixth of a turn are six",
             [(a, c) for a in box for c in box if a * a - a * c + c * c == 1] == [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, 0), (1, 1)])
    # the constant of a duality r -> c/r: c = -12 B_2(delta) = 1 - 12 (delta - 1/2)^2
    consts = [-12 * _b2(d) for d in TWISTS]
    GA.check("c = 1, 2/3, 1/4, -1/3, -2", consts == [F(1), F(2, 3), F(1, 4), F(-1, 3), F(-2)])
    GA.check("c = 1 - 12 (delta - 1/2)^2: the ground conic r^2 = c",
             all(-12 * _b2(d) == 1 - 12 * (d - F(1, 2)) ** 2 for d in TWISTS + (F(2, 7), F(3, 5))))
    GA.check("B_2 = -1/12, -1/18, -1/48, 1/36, 1/6", [_b2(d) for d in TWISTS] == [F(-1, 12), F(-1, 18), F(-1, 48), F(1, 36), F(1, 6)])
    GA.check("the integral twists with a positive constant are 1/2, 1/3, 1/4",
             [d for d, c in zip(TWISTS, consts) if c > 0] == [F(1, 2), F(1, 3), F(1, 4)])
    # among them the rotor has integer components along 1 and J exactly where 1/r is an integer (the parity clause)
    GA.check("1/r^2 = 1, 3/2, 4: an integer square at twists 1/2 and 1/4 only",
             [1 / c for c in consts[:3]] == [F(1), F(3, 2), F(4)])
    return True


def check_weber_forms_of_the_five_partition_functions_and_their_inversions():
    premise("synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter")
    premise("synthesis.imported-theta-function-identities")
    tol = TOL18
    r = F(4, 5)
    w1 = _weber((r, r))
    w2 = _weber((2 * r, 2 * r))
    w3 = _weber((3 * r, 3 * r))
    forms = {F(1, 2): _imul(w1[0], w1[0]),                    # f(r)^2
             F(1, 3): _idiv(w3[1], w1[1]),                    # f_1(3r)/f_1(r)
             F(1, 4): w2[0],                                  # f(2r)
             F(1, 6): _idiv(w3[0], w1[0]),                    # f(3r)/f(r)
             F(0): _imul(w1[1], w1[1])}                       # f_1(r)^2
    for delta in TWISTS:
        direct = _phi_direct(delta, r, TERMS)
        GA.check("the defining product equals the Weber form", _overlap(direct, forms[delta]) and _width(direct) < tol and _width(forms[delta]) < tol)
    GA.check("the five values are distinct (the forms are not interchangeable)",
             all(not _overlap(forms[a], forms[b]) for a in TWISTS for b in TWISTS if a < b))
    # twist 1/3: invariant under r -> 2/(3r); twist 1/6: inverted under r -> 1/(3r); twist 0: sent to f_2^2
    dual = _phi_direct(F(1, 3), 2 / (3 * r), TERMS)
    GA.check("twist 1/3: Phi(2/(3r)) = Phi(r)", _overlap(dual, forms[F(1, 3)]) and _width(dual) < tol)
    inv = _phi_direct(F(1, 6), 1 / (3 * r), TERMS)
    prod = _imul(inv, forms[F(1, 6)])
    GA.check("twist 1/6: Phi(1/(3r)) Phi(r) = 1", prod[0] <= 1 <= prod[1] and _width(prod) < tol)
    GA.check("twist 1/6 is not invariant under r -> 1/(3r): Phi(4/5) = 1.140... is not 1", _cut(forms[F(1, 6)], 3) == 1140)
    zero_dual = _phi_direct(F(0), 1 / r, TERMS)
    GA.check("twist 0: Phi(1/r) = f_2(r)^2", _overlap(zero_dual, _imul(w1[2], w1[2])) and _width(zero_dual) < tol)
    GA.check("twist 0: Phi(1/r) differs from Phi(r)", not _overlap(zero_dual, forms[F(0)]))
    # the two ends, exactly.  ln f(s), ln f_1(s) ~ pi s/24 and ln f_2(s) ~ -pi s/12 as s -> infinity; inversion
    # exchanges f_1 and f_2.  A form is a list of (function, multiple of r, power).
    lead = {0: F(1, 24), 1: F(1, 24), 2: F(-1, 12)}
    swap = {0: 0, 1: 2, 2: 1}
    shape = {F(1, 2): [(0, 1, 2)], F(1, 3): [(1, 3, 1), (1, 1, -1)], F(1, 4): [(0, 2, 1)],
             F(1, 6): [(0, 3, 1), (0, 1, -1)], F(0): [(1, 1, 2)]}
    for delta in TWISTS:
        far = sum(pw * m * lead[fn] for fn, m, pw in shape[delta])
        near = sum(pw * lead[swap[fn]] / m for fn, m, pw in shape[delta])
        GA.check("ln Phi ~ pi r/12 as r -> infinity", far == F(1, 12))
        GA.check("ln Phi ~ -pi B_2(delta)/r as r -> 0", near == -_b2(delta))
        GA.check("so a duality r -> c/r needs c = -12 B_2(delta)", near / far == -12 * _b2(delta))
    # the image of twist 0 under r -> 1/r is f_2(r)^2: its far end is the near end of f_1(r)^2 and conversely
    image = [(2, 1, 2)]
    GA.check("f_2(r)^2: ln ~ -pi r/6 as r -> infinity", sum(pw * m * lead[fn] for fn, m, pw in image) == F(-1, 6))
    GA.check("f_2(r)^2: ln ~ pi/(12 r) as r -> 0", sum(pw * lead[swap[fn]] / m for fn, m, pw in image) == F(1, 12))
    # the Weber relations used in the proof, at this r: f f_1 f_2 = sqrt2, f^8 = f_1^8 + f_2^8, f f_1 = f_1(2r)
    p3 = _imul(_imul(w1[0], w1[1]), w1[2])
    sq = _imul(p3, p3)
    GA.check("f f_1 f_2 = sqrt2", sq[0] <= 2 <= sq[1] and _width(sq) < tol)
    GA.check("f^8 = f_1^8 + f_2^8", _overlap(_ipow(w1[0], 8), _iadd(_ipow(w1[1], 8), _ipow(w1[2], 8))))
    GA.check("f(r) f_1(r) = f_1(2r)", _overlap(_imul(w1[0], w1[1]), w2[1]))
    return True


def check_degree_three_theta_identity_by_a_sixth_turn_of_the_lattice():
    premise("synthesis.imported-theta-function-identities")
    # the turn: with squares (1, 3) the vector m e1 + n e2 has square m^2 + 3 n^2, and right multiplication by
    # rho = (1 + e1 e2)/2 = e^{pi J/3} sends it to ((m - 3n)/2) e1 + ((m + n)/2) e2
    sq3 = (1, 3)
    e1, e2 = GA.gen(0), GA.gen(1)
    rho = GA.scal(F(1, 2), GA.add(GA.sc(1), GA.mul(e1, e2, sq3)))
    GA.check("rho reverse(rho) = 1", GA.eq(GA.mul(rho, GA.reverse(rho), sq3), GA.sc(1)))
    ok_map = ok_norm = ok_half = True
    image = set()
    box = range(-7, 8)
    for m in box:
        for n in box:
            v = GA.add(GA.scal(m, e1), GA.scal(n, e2))
            w = GA.mul(v, rho, sq3)
            a, b = F(m - 3 * n, 2), F(m + n, 2)
            ok_map = ok_map and GA.eq(w, GA.add(GA.scal(a, e1), GA.scal(b, e2)))
            ok_norm = ok_norm and a * a + 3 * b * b == m * m + 3 * n * n
            if (m + n) % 2 == 1:
                ok_half = ok_half and a.denominator == 2 and b.denominator == 2 and (a - b).denominator == 1 and (a - b) % 2 == 0
                image.add((a, b))
    GA.check("the turn is v -> v rho with the stated components", ok_map)
    GA.check("it preserves m^2 + 3 n^2", ok_norm)
    GA.check("pairs with m + n odd go to half-odd pairs whose difference is even", ok_half)
    GA.check("and the map is injective on the box", len(image) == sum(1 for m in box for n in box if (m + n) % 2 == 1))
    # coefficients: 2 #{(m, n): m + n odd, m^2 + 3 n^2 = N} = #{(a, b) half-odd: a^2 + 3 b^2 = N} for N <= 40
    top = 40
    reach = 7                                                  # 7^2 > 40, so every pair with square at most 40 is in the box
    left = [0] * (top + 1)
    right = [0] * (top + 1)
    for m in range(-reach, reach + 1):
        for n in range(-reach, reach + 1):
            s = m * m + 3 * n * n
            if s <= top and (m + n) % 2 == 1:
                left[s] += 2
            a, b = F(2 * m + 1, 2), F(2 * n + 1, 2)
            s = a * a + 3 * b * b
            if s <= top:
                right[int(s)] += 1
    GA.check("theta_3(s) theta_3(3s) - theta_4(s) theta_4(3s) = theta_2(s) theta_2(3s), coefficient by coefficient", left == right)
    GA.check("first coefficients: 4 x + 4 x^3 + 8 x^7 + ...", left[1] == 4 and left[3] == 4 and left[7] == 8 and left[2] == 0 and sum(left) == 76)
    return True


def _six_values():
    """Enclosures of f, f_1, f_2 at A, 2A, 3A, 6A with A = 1/sqrt6 = sqrt6/6."""
    r6 = _sqrt(6)
    pts = [(r6[0] / 6, r6[1] / 6), (r6[0] / 3, r6[1] / 3), (r6[0] / 2, r6[1] / 2), r6]
    return [_weber(p) for p in pts]


def check_exact_value_at_twist_one_third():
    premise("synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter")
    premise("synthesis.imported-theta-function-identities")
    tol = TOL18
    # --- the algebra, exactly.  p = (F F')^2 solves p^2 = 2 + 2p: p = 1 + sqrt3
    p = (F(1), F(1))
    GA.check("p = 1 + sqrt3 solves p^2 - 2p - 2 = 0", _qmul(p, p, 3) == (2 + 2 * p[0], 2 * p[1]))
    root = (F(2), F(-1))                                       # sqrt(c d) = 2/p^2 = 2 - sqrt3
    GA.check("2/p^2 = 2 - sqrt3", _qmul(root, _qmul(p, p, 3), 3) == (F(2), F(0)))
    g = _qmul(root, root, 3)
    GA.check("g = c d = 7 - 4 sqrt3", g == (F(7), F(-4)))
    one_minus = (1 - g[0], -g[1])
    GA.check("(1 - g)^2 = 12 g, so (1 - g)^2/(2g) = 6", _qmul(one_minus, one_minus, 3) == (12 * g[0], 12 * g[1]))
    zeta = (F(3), F(2))                                        # Z^6
    z2 = _qmul(zeta, zeta, 2)
    GA.check("zeta = 3 + 2 sqrt2 solves zeta^2 - 6 zeta + 1 = 0", (z2[0] - 6 * zeta[0] + 1, z2[1] - 6 * zeta[1]) == (0, 0))
    unit = (F(1), F(1))
    GA.check("zeta = (1 + sqrt2)^2", _qpow(unit, 2, 2) == zeta)
    GA.check("the other root is 1/zeta = 3 - 2 sqrt2 < 1", _qmul(zeta, (F(3), F(-2)), 2) == (F(1), F(0)) and _cut(_qenc((F(3), F(-2)), 2), 5) == 17157)
    GA.check("f_1(sqrt6)^6 = 2 sqrt2 (1 + sqrt2) = 4 + 2 sqrt2", _qmul((F(0), F(2)), unit, 2) == (F(4), F(2)))
    GA.check("(4 + 2 sqrt2)(4 - 2 sqrt2) = 8 = sqrt2^6", _qmul((F(4), F(2)), (F(4), F(-2)), 2) == (F(8), F(0)))
    # the elimination, as identities of rational functions on a grid: with c + d = 1 - c d,
    # (1 - c^2)/(2c) = 2d/(1 - d^2) and their sum of reciprocals is (1 - cd)^2/(2cd)
    for c in (F(1, 7), F(2, 5), F(3, 4)):
        d = (1 - c) / (1 + c)
        GA.check("c + d = 1 - c d", c + d == 1 - c * d)
        zc = (1 - c * c) / (2 * c)
        GA.check("the two expressions for Z^6 agree", zc == 2 * d / (1 - d * d))
        GA.check("Z^6 + Z^-6 = (1 - cd)^2/(2cd)", zc + 1 / zc == (1 - c * d) ** 2 / (2 * c * d))
        # Z^24 = (1 - c^2)^3/(F^24 c^6) with F^24 c^2 (1 - c^2) = 16
        GA.check("Z^24 = (1 - c^2)^4/(16 c^4)", (1 - c * c) ** 3 * (c * c * (1 - c * c)) / (16 * c ** 6) == zc ** 4)
    # --- the six Weber values, enclosed
    (fa, ga, ha), (fb, gb, hb), (fc, gc, hc), (fd, gd, hd) = _six_values()
    GA.check("enclosures are narrower than 10^-18", all(_width(v) < tol for v in (fa, ga, ha, fb, gb, hb, fc, gc, hc, fd, gd, hd)))
    GA.check("inversion: f(6A) = f(A), f_1(6A) = f_2(A), f_2(6A) = f_1(A)", _overlap(fd, fa) and _overlap(gd, ha) and _overlap(hd, ga))
    GA.check("inversion: f(3A) = f(2A), f_1(3A) = f_2(2A), f_2(3A) = f_1(2A)", _overlap(fc, fb) and _overlap(gc, hb) and _overlap(hc, gb))
    GA.check("the inversions are not vacuous: f_1(A) and f_2(A) differ", not _overlap(ga, ha))
    GA.check("duplication: F G = G' and F' H' = H", _overlap(_imul(fa, ga), gb) and _overlap(_imul(fb, hb), ha))
    hg = _imul(ha, gb)
    hg2 = _imul(hg, hg)
    GA.check("H G' = sqrt2", hg2[0] <= 2 <= hg2[1] and _width(hg2) < tol)
    lhs = _imul(_imul(fa, fa), _imul(fb, fb))
    rhs = _iadd(_imul(_imul(ga, ga), _imul(hb, hb)), _imul(_imul(ha, ha), _imul(gb, gb)))
    GA.check("degree three at A: (F F')^2 = (G H')^2 + (H G')^2", _overlap(lhs, rhs))
    GA.check("(F F')^2 = 1 + sqrt3", _overlap(lhs, _qenc(p, 3)) and _width(lhs) < tol)
    c = _ipow(_idiv(ga, fa), 4)
    d = _ipow(_idiv(hb, fb), 4)
    GA.check("c d = 7 - 4 sqrt3", _overlap(_imul(c, d), _qenc(g, 3)))
    cd_lo, cd_hi = _imul(c, d)
    whole = _iadd(_iadd(c, d), (cd_lo, cd_hi))
    GA.check("c + d + c d = 1", whole[0] <= 1 <= whole[1] and _width(whole) < tol)
    GA.check("c = 0.08516... and d = 0.84303...", _cut(c, 5) == 8516 and _cut(d, 5) == 84303)
    z = _idiv(ha, gb)                                          # Z = f_1(6A)/f_1(2A)
    GA.check("Z is also f_1(3 r)/f_1(r) at r = 2A", _overlap(z, _idiv(gd, gb)))
    z3 = _ipow(z, 3)
    target = _qenc(unit, 2)
    GA.check("Z^3 = 1 + sqrt2 within 10^-18", _overlap(z3, target) and _width(z3) < tol and _width(target) < tol)
    GA.check("Z^3 = 2.414213562373095...", _cut(z3, 15) == 2414213562373095)
    GA.check("Z = 1.34150...: above 1, as the choice of root needs", _cut(z, 5) == 134150)
    z6 = _imul(z3, z3)
    total = _iadd(z6, _idiv((F(1), F(1)), z6))
    GA.check("Z^6 + Z^-6 = 6", total[0] <= 6 <= total[1] and _width(total) < tol)
    GA.check("f_1(sqrt6)^6 = 4 + 2 sqrt2", _overlap(_ipow(gd, 6), _qenc((F(4), F(2)), 2)))
    GA.check("f_1(sqrt(2/3))^6 = 4 - 2 sqrt2", _overlap(_ipow(gb, 6), _qenc((F(4), F(-2)), 2)))
    return True


def check_closed_forms_of_the_stored_numbers_at_twist_one_third():
    premise("synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter")
    direct = _entropy_third()
    r2lo, r2hi = _sqrt(2)
    unit_lo, unit_hi = _ilog((1 + r2lo, 1 + r2hi))             # ln(1 + sqrt2)
    closed = (unit_lo / 3, unit_hi / 3)
    GA.check("the entropy sum is (1/3) ln(1 + sqrt2) within 10^-15",
             _overlap(direct, closed) and _width(direct) < TOL15 and _width(closed) < TOL15)
    GA.check("S = 0.2937911...", _cut(closed, 7) == 2937911 and _cut(direct, 7) == 2937911)
    GA.check("in the stored interval (0.29379, 0.29380)", _cut(closed, 5) == 29379)
    l2lo, l2hi = series.ln_bounds(2)
    per_bit = (3 * l2lo / unit_hi, 3 * l2hi / unit_lo)         # arrays per ln 2: 3 ln 2/ln(1 + sqrt2)
    GA.check("3 ln 2/ln(1 + sqrt2) = 2.35931...", _cut(per_bit, 5) == 235931)
    GA.check("in the stored interval (2.35, 2.36)", _cut(per_bit, 2) == 235)
    r6lo, r6hi = _sqrt(6)
    per_period = (unit_lo / r6hi, unit_hi / r6lo)              # S/r = ln(1 + sqrt2)/sqrt6
    GA.check("ln(1 + sqrt2)/sqrt6 = 0.35981...", _cut(per_period, 5) == 35981)
    GA.check("in the stored interval (0.3598, 0.3599)", _cut(per_period, 4) == 3598)
    GA.check("S/r: (1/3)/sqrt(2/3) = 1/sqrt6", F(1, 3) ** 2 / F(2, 3) == F(1, 6))
    GA.check("ln(1 + sqrt2) = 0.881373587...", _cut((unit_lo, unit_hi), 9) == 881373587)
    return True


def check_no_whole_number_of_bits_with_an_array_at_twist_one_third():
    premise("synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter")
    premise("synthesis.residue-from-mode-entropy")
    unit = (F(1), F(1))
    GA.check("the norm of 1 + sqrt2 is -1 and that of 2 is 4", _qnorm(unit, 2) == -1 and _qnorm((F(2), F(0)), 2) == 4)
    # (1 + sqrt2)^a = 2^b only for a = b = 0: the norms are (-1)^a and 4^b, and the powers grow
    ok = True
    hits = []
    for a in range(0, 25):
        u = _qpow(unit, a, 2)
        ok = ok and _qnorm(u, 2) == (-1) ** a and (a == 0 or u[1] > 0)
        hits += [(a, b) for b in range(0, 25) if u == (F(2 ** b), F(0))]
    GA.check("norm of the a-th power is (-1)^a, and it is rational only for a = 0", ok)
    GA.check("the only coincidence with a power of 2 is (1 + sqrt2)^0 = 2^0", hits == [(0, 0)])
    GA.check("(1 + sqrt2)^3 = 7 + 5 sqrt2 and (1 + sqrt2)^4 = 17 + 12 sqrt2", _qpow(unit, 3, 2) == (7, 5) and _qpow(unit, 4, 2) == (17, 12))
    # the entropy of n2 arrays at twist 1/2, n4 at 1/4, n3 at 1/3 is (n2/2 + n4/4) ln 2 + (n3/3) ln(1 + sqrt2);
    # times 12: (6 n2 + 3 n4) ln 2 + 4 n3 ln(1 + sqrt2)
    GA.check("12 (1/2, 1/4, 1/3) = (6, 3, 4)", (12 * F(1, 2), 12 * F(1, 4), 12 * F(1, 3)) == (6, 3, 4))
    sols = [(n2, n4) for n2 in range(0, 9) for n4 in range(0, 9) if 6 * n2 + 3 * n4 == 12]
    GA.check("one bit without twist 1/3: (n2, n4) = (0, 4), (1, 2), (2, 0)", sols == [(0, 4), (1, 2), (2, 0)])
    # sampled illustration with enclosures: for 1 <= n3 <= 48 the number 4 n3 ln(1 + sqrt2)/ln 2 is not an integer
    r2lo, r2hi = _sqrt(2)
    unit_lo, unit_hi = _ilog((1 + r2lo, 1 + r2hi))
    l2lo, l2hi = series.ln_bounds(2)
    separated = 0
    for n3 in range(1, 49):
        lo, hi = 4 * n3 * unit_lo / l2hi, 4 * n3 * unit_hi / l2lo
        if lo.numerator // lo.denominator == hi.numerator // hi.denominator and lo > lo.numerator // lo.denominator:
            separated += 1
    GA.check("4 n3 ln(1 + sqrt2)/ln 2 lies strictly between consecutive integers for n3 = 1..48", separated == 48)
    # under the area law (kappa_c = 1/(4 <s>)): sixteen arrays at twist 1/3 in u units give the registered
    # residue only if 16 ln(1 + sqrt2) = 3 u ln 2, that is u = 16 ln(1 + sqrt2)/(3 ln 2), which is no integer
    units = (16 * unit_lo / (3 * l2hi), 16 * unit_hi / (3 * l2lo))
    GA.check("sixteen such arrays carry 6.78... bits, between 6 and 7 units", _cut(units, 2) == 678)
    return True


def check_pell_step_of_the_stored_chsh_records_is_the_square_of_the_same_unit():
    # stored recursion (x, Q) -> (3x + 4Q, 2x + 3Q) on x^2 - 2 Q^2 = -1 from (1, 1); here: multiplication by
    # (1 + sqrt2)^2 = 3 + 2 sqrt2 = Z^6, so x_n + Q_n sqrt2 = (1 + sqrt2)^(2n + 1)
    unit = (F(1), F(1))
    x, q = 1, 1
    ok = True
    seq = []
    for n in range(0, 6):
        seq.append((x, q))
        ok = ok and _qpow(unit, 2 * n + 1, 2) == (F(x), F(q)) and x * x - 2 * q * q == -1
        x, q = 3 * x + 4 * q, 2 * x + 3 * q
    GA.check("x_n + Q_n sqrt2 = (1 + sqrt2)^(2n + 1)", ok)
    GA.check("the stored values 2 x_n/Q_n: 2, 14/5, 82/29, 478/169", [F(2 * a, b) for a, b in seq[:4]] == [F(2), F(14, 5), F(82, 29), F(478, 169)])
    return True
