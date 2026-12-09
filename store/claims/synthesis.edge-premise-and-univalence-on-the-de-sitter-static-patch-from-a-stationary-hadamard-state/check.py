"""(H_E) and (P) on the static patch of the de Sitter field, in the dilation gauge on one flat chart: exact checks.

Cl(1,3), e_0 with Q(e_0) = 1.  The de Sitter field of Hubble rate H: hb(a) = sigma a, sigma(x) = 1 - H^2 Q(x)/4,
Omega(a) = -(a ^ grad sigma)/sigma, grad sigma = -(H^2/2) x.  n = e_0 + e_1 (future null), m = (e_0 - e_1)/2, n.m = 1.
The horizon N_n = {x.n = 0} = {y + s n}, y in span(e_2, e_3); the static flow f_t is the background boost of the
(e_0, e_1) plane of rapidity H t, with rotor U_t, U_t n U_t~ = e^{Ht} n.

(i)   sigma is invariant under every background Lorentz rotor; the displaced field is the rotation gauge change of
      hb by the constant rotor: hb^{-1}(f a; f x) = U hb^{-1}(a; x) U~; the region sigma > 0 holds the slice x.e_0 = 0,
      the right wedge and N_n;
(ii)  on N_n sigma is constant along generators, Omega(n).n = 0, the physical tangent of lambda = s/sigma is n on every
      generator; f_t multiplies lambda by e^{Ht} and fixes y; U_t~ n U_t = e^{-Ht} n and U_t~ acts on the fibre E_n as
      e^{Ht/2}: the class generator field goes to e^{Ht/2} psi(e^{Ht} lambda, y);
(iii) the Killing field xi = H((x.m) n - (x.n) m) is tangent to N_n, xi = H s n there (surface gravity H in lambda);
      its physical norm on the orbit of radius rho is H rho / sigma <= 1 with equality only at H rho = 2, where the
      orbit is in free fall: the acceleration is (x/rho^2)(1 - H^2 rho^2/4);
(iv)  the conformal weight: d_a (a ^ v) = 3 v, so D(sigma^{3/2} chi) = sigma^{5/2} grad chi; the flat vacuum kernel is
      covariant under rotors; in lambda and the area density d^2y/sigma^2 the restricted kernel is the null vacuum's
      (the powers of sigma cancel to sigma^{-2}), and the null-vacuum kernel is invariant under the weight-1/2 dilation;
(v)   separation: a profile supported in [a, b] is moved off itself by the dilation by e^{H delta} > b/a; N
      anticommuting Majorana elements have (sum)^2 = N, so a common odd expectation is at most N^{-1/2}.
Exact arithmetic only (Fractions); e^{Ht/2} = s rational.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
UNIV_ID = "synthesis.univalence-of-killing-stationary-states-of-the-generator-modes"
ETERNAL_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
GCOV_ID = "synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit"
HS_ID = "synthesis.hadamard-scaling-limit-premise"
DSH_ID = "synthesis.de-sitter-horizon-translation-is-conformal-null-rotation"
NULLVAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
FLAT_ID = "synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes"
WEYL_ID = ("synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-"
           "schwarzian")
CONF_ID = "synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness"
DIMOCK_ID = "synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field"
MICRO_ID = "synthesis.imported-microlocal-hadamard-condition"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"
RESTRICT_ID = ("synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-"
               "thin-layer-limits-under-the-generator-car")
GTG_ID = "synthesis.imported-gtg-dictionary"
TWO_UNITS_ID = "synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share"

G = [GA.gen(i) for i in range(4)]
ONE = GA.sc(1)
# pinned exact fingerprints of the sampled computations, so that a changed sample or formula is noticed
FP_FIELD = F(1334487162424309871, 34965456275153250)
FP_HORIZON = F(1379114303, 552960)
FP_NORM = F(238931, 19890)
FP_CONF = F(-64528739, 16416)
FP_SEP = F(1737, 20)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


def vec(c):
    return GA.add(*[GA.scal(F(ci), G[i]) for i, ci in enumerate(c)])


def vdot(a, b):
    return scalar(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))


def sandwich(R, a):
    return m(R, a, GA.reverse(R))


def wedge(a, b):
    return GA.scal(F(1, 2), GA.sub(m(a, b), m(b, a)))


def bdotv(B, v):
    """The contraction B . v of a bivector with a vector."""
    return GA.scal(F(1, 2), GA.sub(m(B, v), m(v, B)))


E0, E1, E2, E3 = G
N = GA.add(E0, E1)
M = GA.scal(F(1, 2), GA.sub(E0, E1))


def sigma(x, H):
    return 1 - H * H * vdot(x, x) / 4


def grad_sigma(x, H):
    return GA.scal(-H * H / 2, x)


def hinv(a, x, H):
    return GA.scal(1 / sigma(x, H), a)


def omega(a, x, H):
    return GA.scal(-1 / sigma(x, H), wedge(a, grad_sigma(x, H)))


def boost_rotor(s):
    """Boost of the (e_0, e_1) plane with U n U~ = s^2 n."""
    ch, sh = (s + 1 / s) / 2, (s - 1 / s) / 2
    for sg in (1, -1):
        R = GA.add(GA.sc(ch), GA.scal(sg * sh, m(E1, E0)))
        if GA.eq(sandwich(R, N), GA.scal(s * s, N)):
            return R
    return None


def unit_action(R, a):
    """a -> R a R~ / (R R~) for an even R with scalar R R~ (an exact rational Lorentz transformation)."""
    return GA.scal(1 / scalar(m(R, GA.reverse(R))), sandwich(R, a))


def proj(t, k):
    return GA.scal(F(1) / (2 * vdot(t, k)), m(t, k))


def even(seed):
    blades = [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]
    return {b: F((seed * (j + 2) * 7 + j * j + 3) % 11 - 5, 1 + (seed + j) % 3) for j, b in enumerate(blades)}


POINTS = ((F(1, 3), F(1, 2), F(2), F(-1)), (F(-2, 5), F(1, 7), F(0), F(3)), (F(0), F(2), F(1), F(1)),
          (F(1), F(1), F(5, 2), F(-4)))


def check_static_flow_is_a_background_boost_with_a_constant_rotor_gauge_change():
    premise(DSH_ID)
    premise(GTG_ID)
    premise(GCOV_ID)
    premise(DIMOCK_ID)
    ok = True
    fp = F(0)
    for H in (F(1), F(2, 3)):
        for s in (F(3), F(3, 2)):
            Ut = boost_rotor(s)
            ok = ok and Ut is not None and GA.eq(m(Ut, GA.reverse(Ut)), ONE)
            ok = ok and GA.eq(sandwich(Ut, M), GA.scal(1 / (s * s), M))
            ok = ok and GA.eq(sandwich(Ut, E2), E2) and GA.eq(sandwich(Ut, E3), E3)
            for p in POINTS:
                x = vec(p)
                fx = sandwich(Ut, x)
                ok = ok and sigma(fx, H) == sigma(x, H)
                for c in ((1, 0, 0, 0), (2, -1, 3, 5), (0, 1, 0, 0), (0, 0, 1, -2)):
                    a = vec(c)
                    lhs = hinv(sandwich(Ut, a), fx, H)
                    ok = ok and GA.eq(lhs, sandwich(Ut, hinv(a, x, H)))
                    # the rotation-gauge field is carried the same way (the rotor is constant)
                    ok = ok and GA.eq(omega(sandwich(Ut, a), fx, H), sandwich(Ut, omega(a, x, H)))
                    fp += vdot(lhs, vec((1, 3, -2, 5))) + sigma(x, H)
        # other Lorentz rotors (rational, unnormalised): sigma invariant, so every null plane through the origin
        # is the horizon of a static patch of the same field
        for R in (GA.add(GA.sc(2), m(E1, E2)), GA.add(GA.sc(3), m(E0, E2)), GA.add(GA.sc(1), GA.scal(2, m(E2, E3)))):
            for p in POINTS:
                x = vec(p)
                ok = ok and sigma(unit_action(R, x), H) == sigma(x, H)
            n2 = unit_action(R, N)
            ok = ok and vdot(n2, n2) == 0
        # the region: the slice x.e_0 = 0, the right wedge and the horizon lie in sigma > 0
        for (y2, y3) in ((F(0), F(0)), (F(3), F(-7)), (F(100), F(1))):
            for sv in (F(-50), F(0), F(9)):
                xh = GA.add(GA.scal(sv, N), GA.scal(y2, E2), GA.scal(y3, E3))
                ok = ok and vdot(xh, N) == 0 and sigma(xh, H) == 1 + H * H * (y2 * y2 + y3 * y3) / 4 and sigma(xh, H) >= 1
            for (t, x1) in ((F(0), F(5)), (F(3), F(4)), (F(-7), F(8))):
                xw = vec((t, x1, y2, y3))
                ok = ok and x1 > abs(t) and sigma(xw, H) > 1
            ok = ok and sigma(vec((0, 7, y2, y3)), H) > 0
        # the future hyperboloid Q(x) = 4/H^2 is where sigma = 0
        ok = ok and sigma(vec((F(5, 2) / H, F(3, 2) / H, 0, 0)), H) == 0
    ok = ok and GA.eq(m(boost_rotor(F(2)), boost_rotor(F(3))), boost_rotor(F(6)))
    ok = ok and fp == FP_FIELD
    GA.check("de Sitter dilation gauge: sigma Lorentz invariant, hb^{-1}(f a; f x) = U hb^{-1}(a; x) U~, region", ok)
    return ok


def check_static_flow_acts_on_the_horizon_generator_field_as_the_boost():
    premise(DSH_ID)
    premise(GCOV_ID)
    premise(ETERNAL_ID)
    premise(UNIV_ID)
    premise(HS_ID)          # the anticommutation relations of the generator field on a piece of N at the edge
    premise(RESTRICT_ID)    # the flux trace is a contraction: the relations extend from the edge by the flow
    premise(TWO_UNITS_ID)   # the fibre E_n: left I_4 and right I sigma_3, and the null vacuum they share
    ok = True
    fp = F(0)
    Lk = proj(E0, N)
    # the flow carries the edge relations to every compact support: with e^{H|t|} = 2 per step, six steps move
    # lambda-supports in [-60, 60] into (-1, 1), five do not
    ok = ok and [k for k in range(1, 9) if F(60) / 2 ** k < 1][0] == 6
    # on the range of the stored projector left I_4 commutes with the rotor of the flow (the unit is not moved)
    I4 = m(E0, E1, E2, E3)
    ok = ok and GA.eq(m(I4, Lk), m(Lk, I4)) and GA.eq(m(I4, I4), GA.sc(-1))
    for seed in (1, 3):
        X = m(Lk, even(seed))
        I_S3 = m(E2, E1)                                   # right unit I sigma_3 = e_2 e_1
        for s0 in (F(2), F(5, 4)):
            U0 = GA.reverse(boost_rotor(s0))
            ok = ok and GA.eq(m(U0, m(X, I_S3)), m(m(U0, X), I_S3)) and GA.eq(m(U0, m(I4, X)), m(I4, m(U0, X)))
            ok = ok and GA.eq(m(U0, m(X, I_S3)), GA.scal(s0, m(X, I_S3)))
    for H in (F(1), F(2, 3)):
        for (y2, y3) in ((F(0), F(0)), (F(3), F(-1)), (F(1, 2), F(4))):
            y = GA.add(GA.scal(y2, E2), GA.scal(y3, E3))
            sg = sigma(y, H)
            for lam in (F(-3), F(1, 5), F(7)):
                sv = sg * lam                                  # lambda = s / sigma(y)
                x = GA.add(y, GA.scal(sv, N))
                ok = ok and sigma(x, H) == sg                  # sigma constant along the generator
                # dx/dlambda = sigma n, physical tangent hb^{-1}(sigma n) = n on every generator
                ok = ok and GA.eq(hinv(GA.scal(sg, N), x, H), N)
                # free fall: Omega(n) . n = 0
                ok = ok and GA.is_zero(bdotv(omega(N, x, H), N))
                for s in (F(3), F(5, 4)):
                    Ut = boost_rotor(s)
                    fx = sandwich(Ut, x)
                    # the flow fixes y and multiplies s, hence lambda, by e^{Ht} = s^2
                    ok = ok and GA.eq(fx, GA.add(y, GA.scal(s * s * sv, N)))
                    ok = ok and vdot(GA.sub(fx, y), M) / sigma(fx, H) == s * s * lam
                    fp += vdot(fx, M) * sg
    for s in (F(2), F(3), F(5, 4)):
        Ut = boost_rotor(s)
        kt = sandwich(GA.reverse(Ut), N)
        ok = ok and GA.eq(kt, GA.scal(1 / (s * s), N))          # U_t~ n U_t = e^{-Ht} n
        ok = ok and GA.eq(m(GA.reverse(Ut), Lk), m(Lk, GA.reverse(Ut)))
        for seed in (1, 2, 5):
            X = even(seed)
            # on the class of X modulo ker_n: n (U_t~ X - s X) = 0, the weight e^{Ht/2}
            ok = ok and GA.is_zero(m(N, GA.sub(m(GA.reverse(Ut), X), GA.scal(s, X))))
            Y = m(GA.reverse(Ut), m(Lk, X))
            ok = ok and GA.eq(Y, GA.scal(s, m(Lk, X)))
            fp += scalar(m(Y, Y)) + Y.get((0, 1), F(0))
    ok = ok and fp == FP_HORIZON
    GA.check("on N_n: lambda = s/sigma affine with tangent n; the static flow is e^{Ht/2} psi(e^{Ht} lambda, y)", ok)
    return ok


def check_killing_norm_is_at_most_one_with_equality_on_the_free_fall_orbit():
    premise(DSH_ID)
    premise(GTG_ID)
    ok = True
    fp = F(0)

    def xi(x, H):
        return GA.scal(H, GA.sub(GA.scal(vdot(x, M), N), GA.scal(vdot(x, N), M)))

    for H in (F(1), F(2, 3), F(5)):
        # xi is the generator of the boost: first-order part of f_t at s = e^{Ht/2} checked through the eigenvectors
        ok = ok and GA.eq(xi(N, H), GA.scal(H, N)) and GA.eq(xi(M, H), GA.scal(-H, M)) and GA.is_zero(xi(E2, H))
        # on the horizon xi = H s n: tangent to the generators, null, vanishing on the edge s = 0
        for sv in (F(-2), F(0), F(3)):
            xh = GA.add(GA.scal(sv, N), GA.scal(F(3), E2))
            ok = ok and GA.eq(xi(xh, H), GA.scal(H * sv, N))
        for rho in (F(1, 2) / H, 1 / H, 2 / H, 3 / H, 10 / H):
            x = GA.scal(rho, E1)
            sg = sigma(x, H)
            ok = ok and sg == 1 + H * H * rho * rho / 4
            ok = ok and GA.eq(xi(x, H), GA.scal(H * rho, E0))                  # future-directed in the right wedge
            norm = H * rho / sg                                                 # physical norm of xi
            ok = ok and vdot(hinv(xi(x, H), x, H), hinv(xi(x, H), x, H)) == norm * norm
            ok = ok and 1 - norm == (1 - H * rho / 2) ** 2 / sg
            ok = ok and (norm == 1) == (H * rho == 2)
            # acceleration of the orbit: v = e_0 (unit physical velocity at eta = 0), dx/dtau = sigma e_0,
            # dv/dtau = (sigma/rho) x/rho, plus Omega(dx/dtau) . v
            acc = GA.add(GA.scal(sg / (rho * rho), x), bdotv(omega(GA.scal(sg, E0), x, H), E0))
            ok = ok and GA.eq(acc, GA.scal((1 - H * H * rho * rho / 4) / (rho * rho), x))
            ok = ok and GA.is_zero(acc) == (H * rho == 2)
            fp += norm + vdot(acc, E1)
        ok = ok and sigma(GA.scal(2 / H, E1), H) == 2 and H * (1 / H) / sigma(GA.scal(1 / H, E1), H) == F(4, 5)
    ok = ok and fp == FP_NORM
    GA.check("Killing norm H rho/sigma <= 1, equal to 1 only on the free-fall orbit H rho = 2; xi = H s n on N_n", ok)
    return ok


def check_conformal_vacuum_weights_and_the_null_vacuum_in_the_physical_parameter():
    premise(CONF_ID)
    premise(WEYL_ID)
    premise(FLAT_ID)
    premise(NULLVAC_ID)
    premise(MICRO_ID)
    premise(QF_ID)
    ok = True
    fp = F(0)
    # d_a (a ^ v) = 3 v in four dimensions (reciprocal frame e^0 = e_0, e^i = -e_i)
    recip = [E0, GA.neg(E1), GA.neg(E2), GA.neg(E3)]
    for c in ((1, 2, 3, 4), (0, 1, 0, 0), (F(1, 2), -3, 0, 7)):
        v = vec(c)
        tot = GA.add(*[m(recip[i], wedge(G[i], v)) for i in range(4)])
        ok = ok and GA.eq(tot, GA.scal(3, v))
    # D psi = sigma (grad psi + (1/2) d_a Omega(a) psi) with psi = sigma^{3/2} chi: the terms in grad sigma cancel.
    # sigma = 4 (so sigma^{1/2} = 2 is rational): take x with Q(x) = -12 at H = 1.
    H = F(1)
    for p in ((F(2), F(4), F(0), F(0)), (F(0), F(2), F(2), F(2)), (F(1), F(3), F(2), F(0))):
        x = vec(p)
        sg = sigma(x, H)
        ok = ok and sg == 4
        root = F(2)
        g = grad_sigma(x, H)
        for seed in (1, 4):
            chi = even(seed)
            term_grad = GA.scal(F(3, 2) * root, m(g, chi))                       # grad(sigma^{3/2}) chi
            half_div_omega = GA.scal(F(1, 2), GA.add(*[m(recip[i], omega(G[i], x, H)) for i in range(4)]))
            term_conn = GA.scal(root ** 3, m(half_div_omega, chi))               # (1/2) d_a Omega(a) sigma^{3/2} chi
            ok = ok and GA.is_zero(GA.add(term_grad, term_conn))
            ok = ok and GA.eq(half_div_omega, GA.scal(-F(3, 2) / sg, g))
            fp += scalar(m(term_grad, term_grad))
    # covariance of the flat vacuum kernel I_4 (grad D_+)(z) e_0 under psi -> U~ psi(f x): U~ (U z U~) U = z
    for s in (F(2), F(3, 2)):
        Ut = boost_rotor(s)
        for c in ((1, 2, 3, 4), (0, 1, -1, 0)):
            z = vec(c)
            ok = ok and GA.eq(m(GA.reverse(Ut), sandwich(Ut, z), Ut), z)
    # the restricted kernel: profiles carry sigma^{-3/2} each, ds ds' = sigma^2 dlambda dlambda',
    # 1/(s - s') = 1/(sigma (lambda - lambda')): total sigma^{-3} sigma^2 sigma^{-1} = sigma^{-2}, the area density
    for (sg, root) in ((F(4), F(2)), (F(9, 4), F(3, 2)), (F(1), F(1))):
        for (lam, lam2) in ((F(1), F(3)), (F(-2), F(5, 7))):
            flat = (1 / root ** 3) * (1 / root ** 3) * sg * sg / (sg * lam - sg * lam2)
            ok = ok and root * root == sg and flat == (1 / (sg * sg)) * 1 / (lam - lam2)
            # the profile map F -> sigma^{-3/2} F(s/sigma) is isometric from d(lambda) d^2y/sigma^2 to ds d^2y
            ok = ok and (1 / root ** 3) ** 2 * sg == 1 / (sg * sg)
            fp += flat
    # the null vacuum kernel 1/(u - v) is invariant under the weight-1/2 dilation u -> s^2 u
    for s in (F(3), F(5, 4)):
        for (u, v) in ((F(1), F(4)), (F(-2), F(1, 3))):
            ok = ok and s * s / (s * s * u - s * s * v) == 1 / (u - v)
    ok = ok and fp == FP_CONF
    GA.check("conformal vacuum: weight 3/2, rotor covariance, null vacuum in lambda with area density sigma^{-2}", ok)
    return ok


def check_dilation_separates_odd_elements_and_finite_chains_do_not_give_evenness():
    premise(UNIV_ID)
    premise(NULLVAC_ID)
    ok = True
    fp = F(0)
    # a profile supported in a <= lambda <= b is moved by k steps of the dilation by r = e^{H delta} to
    # [r^k a, r^k b]; the first separating step, and the gap r^k a - b left at that step, are pinned
    first, gaps = [], []
    for (a, b, r) in ((F(1), F(8), F(9)), (F(2, 5), F(3), F(9)), (F(1), F(2), F(9, 4)), (F(1), F(8), F(4)),
                      (F(1), F(60), F(2))):
        k = [k for k in range(1, 12) if r ** k * a > b][0]
        first.append(k)
        gaps.append(r ** k * a - b)
        ok = ok and not (r ** (k - 1) * a > b)
        fp += k * (r ** k * a - b)
    ok = ok and first == [1, 1, 1, 2, 6]
    ok = ok and gaps == [F(1), F(3, 5), F(1, 4), F(8), F(4)]
    # the time-mean bound of the pinned theorem, (2 tau T - tau^2)/T^2 <= 2 tau/T, at tau = 1 and T = 1, 4, 10
    bounds = [(2 * T - 1) / (T * T) for T in (F(1), F(4), F(10))]
    ok = ok and bounds == [F(1), F(7, 16), F(19, 100)]
    ok = ok and all(bd <= 2 / T for bd, T in zip(bounds, (F(1), F(4), F(10))))
    # N anticommuting Majorana elements: (sum)^2 = N, so a state gives them a common value at most N^{-1/2}
    squares = []
    for n in (2, 4, 5):
        sq = GA.sig(n, 0)
        tot = GA.add(*[GA.gen(i) for i in range(n)])
        t2 = GA.mul(tot, tot, sq)
        ok = ok and GA.eq(t2, GA.sc(scalar(t2)))
        squares.append(scalar(t2))
        # odd elements at disjoint places anticommute
        ok = ok and all(GA.anticommutes(GA.gen(i), GA.gen(j), sq) for i in range(n) for j in range(i))
        fp += scalar(t2) * n
    ok = ok and squares == [2, 4, 5]
    # the volume element of an even number of Majorana generators implements the grading; of an odd number it is central
    parity = []
    for n in (4, 5):
        sq = GA.sig(n, 0)
        vol = GA.sc(1)
        for i in range(n):
            vol = GA.mul(vol, GA.gen(i), sq)
        parity.append(sum(1 for i in range(n) if GA.anticommutes(vol, GA.gen(i), sq)))
    ok = ok and parity == [4, 0]
    ok = ok and fp == FP_SEP
    GA.check("dilation separation, the N^{-1/2} bound on finite chains, the grading by the volume element", ok)
    return ok


if __name__ == "__main__":
    fs = [check_static_flow_is_a_background_boost_with_a_constant_rotor_gauge_change,
          check_static_flow_acts_on_the_horizon_generator_field_as_the_boost,
          check_killing_norm_is_at_most_one_with_equality_on_the_free_fall_orbit,
          check_conformal_vacuum_weights_and_the_null_vacuum_in_the_physical_parameter,
          check_dilation_separates_odd_elements_and_finite_chains_do_not_give_evenness]
    print(all([f() for f in fs]))
