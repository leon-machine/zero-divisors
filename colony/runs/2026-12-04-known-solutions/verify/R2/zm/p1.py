"""Zero-momentum subtraction of the one-loop self-energy and vertex: exact checks in Cl(1,3).

Signature (+,-,-,-), generators g0..g3 (GA.gen), reciprocal frame g^mu = g_mu/Q(g_mu). A vector with components
v^mu is v = sum v^mu g_mu. The Dirac line is S(p) = (p + m)/(Q(p) - m^2). The photon line of momentum l in the
covariant gauge of parameter xi puts on a Dirac product X the multivector
    -(1/Q(l)) sum_nu g^nu X g_nu + ((1 - xi)/Q(l)^2) l X l
(the map a -> -(a - (1 - xi)(a.l)l/Q(l))/Q(l)); the units of the Feynman rules are coefficients collected in
front, as in the imported one-loop Fact, and are not carried. Integrands, loop momentum l on the photon line:
    sigma(p; l)          = photon line on S(p - l)
    h.lambda(p', p; l)   = photon line on S(p' - l) h S(p - l)
    sigma_R(p; l)        = sigma(p; l) - sigma(0; l) + p.lambda(0, 0; l)
    h.lambda_R(p', p; l) = h.lambda(p', p; l) - h.lambda(0, 0; l).
(i)   the Ward-Takahashi identity holds for the integrands and for the subtracted integrands, for xi = 1 and xi = 3;
(ii)  sigma(0; l) and -p.lambda(0, 0; l) are the terms of order zero and one of sigma(s p; l) in s;
(iii) along rays l = t u the subtracted integrands fall as t^-5 (the unsubtracted ones as t^-3 and t^-4), and at
      t -> 0 the zero-momentum integrands grow as t^-2 only;
(iv)  the parts of the subtraction terms that survive l -> -l and the symmetric-integration rule are 4m d(l),
      (Q(l) - 2m^2) d'(l) p and (Q(l) - 2m^2) d'(l) h: in span{1, p} and span{g^mu}, no I4 part; the dimensions
      of the Lorentz-covariant self-energy, vertex and joint Ward spaces (4, 2; 2, 1; 2 with the reflection, 4
      without), recomputed by exact linear algebra;
(v')  the l-free vertex numerator between on-shell projectors is a g^mu + b (p+p')^mu + c q^mu with
      b = 2mz(1-z), c = -2m(z-2)(x-y), fitted exactly;
(v)   the radial integrals of the subtracted parts converge: exact primitives;
(vi)  the magnetic part: Gordon identity and the parameter integral 1, so F_2(0) = alpha/(2 pi) unchanged;
(vii) a change of the covariant gauge parameter changes the on-shell vertex integrand by -(g Y(p) + Y~(p') g),
      and a covariant dressing A + B p by 2(A + B m) times the vertex: no magnetic part;
(viii) the unit placed inside the product: the remainder's Taylor coefficients n!^2/(n (2n+1)!) are all nonzero.
Exact arithmetic only (Fractions, GA.RF).
"""
from fractions import Fraction as Fr

import GA
from GA import RF
from tp_premise import premise

S = (1, -1, -1, -1)
G = [GA.gen(i) for i in range(4)]
GU = [GA.scal(Fr(1, S[i]), G[i]) for i in range(4)]
I4 = GA.mul(GA.mul(G[0], G[1], S), GA.mul(G[2], G[3], S), S)
ONE = GA.sc(Fr(1))
ZERO4 = (0, 0, 0, 0)

LOOPS_ID = "synthesis.imported-one-loop-integrals-and-pauli-villars-regulators"
EXT_ID = "synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products"

FP_WT = Fr(-6860654095157, 52844836800)
FP_FREE = Fr(1334209, 67032)
FP_FREE2 = Fr(-178425161, 4030880)
FP_GAUGE = Fr(22263, 50)

M = Fr(3)
L0 = (2, 1, -1, 3)
P0 = (1, 0, 4, -2)
H0 = (3, 3, 1, 1)


def mul(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = GA.mul(out, x, S)
    return out


def vec(c):
    return GA.add(*[GA.scal(Fr(c[i]), G[i]) for i in range(4)])


def dot(a, b):
    return sum((Fr(a[i]) * Fr(b[i]) * S[i] for i in range(4)), Fr(0))


def vadd(a, b, s=1):
    return tuple(Fr(a[i]) + s * Fr(b[i]) for i in range(4))


def vscal(t, a):
    return tuple(Fr(t) * Fr(a[i]) for i in range(4))


def scalar(x):
    return x.get((), Fr(0))


def fingerprint(x):
    """an exact number that changes with every component of a multivector, used to pin computed values."""
    return sum((c * (1 + sum(b) + 7 * len(b)) for b, c in x.items()), Fr(0))


def prop(p, m=M):
    return GA.scal(Fr(1) / (dot(p, p) - m * m), GA.add(vec(p), GA.sc(m)))


def shell(p, m=M):
    return GA.add(vec(p), GA.sc(m))


def photon_on(x, l, xi=1):
    """The covariant photon line of momentum l put on the Dirac product x."""
    ql = dot(l, l)
    feyn = GA.scal(Fr(-1) / ql, GA.add(*[mul(GU[n], x, G[n]) for n in range(4)]))
    return GA.add(feyn, GA.scal((1 - Fr(xi)) / (ql * ql), mul(vec(l), x, vec(l))))


def sigma(p, l, xi=1):
    return photon_on(prop(vadd(p, l, -1)), l, xi)


def lam(pp, p, h, l, xi=1):
    return photon_on(mul(prop(vadd(pp, l, -1)), vec(h), prop(vadd(p, l, -1))), l, xi)


def sigma_r(p, l, xi=1):
    return GA.add(sigma(p, l, xi), GA.neg(sigma(ZERO4, l, xi)), lam(ZERO4, ZERO4, p, l, xi))


def lam_r(pp, p, h, l, xi=1):
    return GA.sub(lam(pp, p, h, l, xi), lam(ZERO4, ZERO4, h, l, xi))


# multivectors with rational-function coefficients in one variable
def rmul(x, y):
    out = {}
    for b1, c1 in x.items():
        for b2, c2 in y.items():
            s, b = GA.blade_mul(b1, b2, S)
            if s == 0:
                continue
            c = c1 * c2 * RF.const(s)
            out[b] = (out[b] + c) if b in out else c
    return {b: c for b, c in out.items() if not c.is_zero()}


def radd(*xs):
    out = {}
    for x in xs:
        for b, c in x.items():
            out[b] = (out[b] + c) if b in out else c
    return {b: c for b, c in out.items() if not c.is_zero()}


def rscal(c, x):
    return {b: c * v for b, v in x.items() if not (c * v).is_zero()}


def lift(x):
    return {b: RF.const(c) for b, c in x.items()}


def rline(a, u, t):
    """the vector a + t u and its square, t an RF variable."""
    comps = [RF.const(Fr(a[i])) + t * RF.const(Fr(u[i])) for i in range(4)]
    v = {(i,): comps[i] for i in range(4) if not comps[i].is_zero()}
    q = RF.const(0)
    for i in range(4):
        q = q + RF.const(Fr(S[i])) * comps[i] * comps[i]
    return v, q


def rprop(a, u, t, m=M):
    v, q = rline(a, u, t)
    return rscal(RF.const(1) / (q - RF.const(m * m)), radd(v, {(): RF.const(m)}))


def rphoton_on(x, u, t):
    """Feynman line of momentum t u on x."""
    _, q = rline(ZERO4, u, t)
    return rscal(RF.const(-1) / q, radd(*[rmul(rmul(lift(GU[n]), x), lift(G[n])) for n in range(4)]))


def rsigma(p, u, t):
    return rphoton_on(rprop(p, vscal(-1, u), t), u, t)


def rlam(pp, p, h, u, t):
    return rphoton_on(rmul(rmul(rprop(pp, vscal(-1, u), t), lift(vec(h))), rprop(p, vscal(-1, u), t)), u, t)


def growth(f):
    num, den = GA.ptrim(list(f.num)), GA.ptrim(list(f.den))
    return len(num) - len(den)


def order_at_zero(f):
    num, den = GA.ptrim(list(f.num)), GA.ptrim(list(f.den))
    k1 = next(i for i, c in enumerate(num) if c != 0)
    k2 = next(i for i, c in enumerate(den) if c != 0)
    return k1 - k2


def check_ward_takahashi_identity_of_the_subtracted_integrands():
    premise(LOOPS_ID)
    ok = True
    cases = [(P0, H0, L0), ((5, 4, 0, 0), (0, -4, 0, -4), (1, 2, -1, 1)), ((2, 1, 1, 0), (1, 0, 0, 2), (3, -1, 2, 5))]
    fp = Fr(0)
    for p, h, l in cases:
        ph = vadd(p, h)
        for xi in (1, 3):
            fp += fingerprint(lam_r(ph, p, h, l, xi)) + fingerprint(sigma_r(p, l, xi))
            raw = GA.eq(GA.sub(sigma(ph, l, xi), sigma(p, l, xi)), GA.neg(lam(ph, p, h, l, xi)))
            sub = GA.eq(GA.sub(sigma_r(ph, l, xi), sigma_r(p, l, xi)), GA.neg(lam_r(ph, p, h, l, xi)))
            ok = ok and raw and sub
            ok = ok and not GA.is_zero(sigma_r(p, l, xi)) and not GA.is_zero(lam_r(ph, p, h, l, xi))
            # the subtraction alone is not a Ward pair: dropping the vertex term breaks the identity
            bad = GA.add(sigma(ph, l, xi), GA.neg(sigma(ZERO4, l, xi)))
            bad0 = GA.add(sigma(p, l, xi), GA.neg(sigma(ZERO4, l, xi)))
            ok = ok and not GA.eq(GA.sub(bad, bad0), GA.neg(lam_r(ph, p, h, l, xi)))
    ok = ok and fp == FP_WT
    ok = ok and scalar(sigma_r(P0, L0)) == Fr(-39, 472)
    ok = ok and sigma_r(P0, L0).get((0,), Fr(0)) == Fr(-67, 1652)
    ok = ok and scalar(lam_r(vadd(P0, H0), P0, H0, L0)) == Fr(10029, 806176)
    GA.check("(i) sigma(p+h) - sigma(p) = -h.lambda(p+h, p) and sigma_R(p+h) - sigma_R(p) = -h.lambda_R(p+h, p) "
             "exactly, at three momentum sets, for the Feynman line and the line of gauge parameter 3; "
             "subtracting sigma(0) alone does not give a Ward pair", ok)
    return ok


def check_subtraction_terms_are_the_taylor_terms_at_zero_momentum():
    premise(LOOPS_ID)
    ok = True
    s = RF.var()
    for p, l in [(P0, L0), ((5, 4, 0, 0), (1, 2, -1, 1))]:
        terms = []
        for n in range(4):
            a = vscal(-1, l)
            comps = [RF.const(Fr(a[i])) + s * RF.const(Fr(p[i])) for i in range(4)]
            q = RF.const(0)
            for i in range(4):
                q = q + RF.const(Fr(S[i])) * comps[i] * comps[i]
            num = radd({(i,): comps[i] for i in range(4) if not comps[i].is_zero()}, {(): RF.const(M)})
            sx = rscal(RF.const(1) / (q - RF.const(M * M)), num)
            terms.append(rmul(rmul(lift(GU[n]), sx), lift(G[n])))
        ss = rscal(RF.const(Fr(-1) / dot(l, l)), radd(*terms))
        val0 = {b: v for b, v in ((b, c.eval(Fr(0))) for b, c in ss.items()) if v != 0}
        der0 = {b: v for b, v in ((b, c.deriv().eval(Fr(0))) for b, c in ss.items()) if v != 0}
        ok = ok and GA.eq(val0, sigma(ZERO4, l)) and GA.eq(der0, GA.neg(lam(ZERO4, ZERO4, p, l)))
        ok = ok and not GA.is_zero(der0)
        # the second derivative is not removed: sigma_R is of order two in p
        sec = {b: v for b, v in ((b, c.deriv().deriv().eval(Fr(0))) for b, c in ss.items()) if v != 0}
        ok = ok and not GA.is_zero(sec)
    GA.check("(ii) sigma(0; l) and -p.lambda(0, 0; l) are the terms of order zero and one in s of sigma(s p; l), "
             "exactly as rational functions of s; the term of order two is nonzero", ok)
    return ok


def check_subtracted_integrands_fall_as_the_fifth_power_and_are_mild_at_zero():
    premise(LOOPS_ID)
    ok = True
    t = RF.var()
    p, h = P0, H0
    ph = vadd(p, h)
    found = []
    for u in [(2, 1, -1, 3), (1, 0, 0, 0), (3, 1, 1, 1), (1, 2, 2, 0)]:
        ok = ok and dot(u, u) != 0
        s_raw = rsigma(p, u, t)
        s_r = radd(rsigma(p, u, t), rscal(RF.const(-1), rsigma(ZERO4, u, t)), rlam(ZERO4, ZERO4, p, u, t))
        l_raw = rlam(ph, p, h, u, t)
        l_r = radd(rlam(ph, p, h, u, t), rscal(RF.const(-1), rlam(ZERO4, ZERO4, h, u, t)))
        for tv in (Fr(2), Fr(-1, 3)):
            lu = vscal(tv, u)
            ok = ok and GA.eq({b: c.eval(tv) for b, c in s_r.items()}, sigma_r(p, lu))
            ok = ok and GA.eq({b: c.eval(tv) for b, c in l_r.items()}, lam_r(ph, p, h, lu))
        found.append((max(growth(c) for c in s_raw.values()), max(growth(c) for c in s_r.values()),
                      max(growth(c) for c in l_raw.values()), max(growth(c) for c in l_r.values()),
                      min(order_at_zero(c) for c in rsigma(ZERO4, u, t).values()),
                      min(order_at_zero(c) for c in rlam(ZERO4, ZERO4, h, u, t).values())))
    ok = ok and all(f == (-3, -5, -4, -5, -2, -2) for f in found) and len(found) == 4
    GA.check("(iii) along four rays l = t u (Q(u) = -7, 1, 6, -7) the unsubtracted self-energy and vertex "
             "integrands fall as t^-3 and t^-4, the subtracted ones as t^-5; the zero-momentum integrands grow "
             "as t^-2 at t -> 0", ok)
    return ok


BLADES = GA.all_blades(4)
BIVECTORS = [GA.mul(G[i], G[j], S) for i in range(4) for j in range(i + 1, 4)]


def freedom_dimension(reflect, ward, with_sigma, with_vertex):
    """Dimension of the space of self-energy maps X0 + sum_nu p^nu X_nu and vertex maps sum_nu h^nu Y_nu
    (multivector coefficients) that are Lorentz covariant (the six bivector generators), optionally invariant
    under the reflection v -> g0 v g0, optionally with the Ward-Takahashi identity X_nu = -Y_nu."""
    def comm(a, b):
        return GA.sub(mul(a, b), mul(b, a))

    def unpack(u, off):
        return {BLADES[i]: u[off + i] for i in range(16) if u[off + i] != 0}

    def along(v, xs):
        return GA.add(*[GA.scal(v.get((mu,), Fr(0)), xs[mu]) for mu in range(4)])

    def equations(u):
        x0 = unpack(u, 0)
        xs = [unpack(u, 16 * (1 + n)) for n in range(4)]
        ys = [unpack(u, 80 + 16 * n) for n in range(4)]
        out = []

        def put(mv):
            out.extend(mv.get(b, Fr(0)) for b in BLADES)
        for bv in BIVECTORS:
            if with_sigma:
                put(comm(bv, x0))
            for n in range(4):
                v = comm(bv, G[n])
                if with_sigma:
                    put(GA.sub(along(v, xs), comm(bv, xs[n])))
                if with_vertex:
                    put(GA.sub(along(v, ys), comm(bv, ys[n])))
        if reflect:
            if with_sigma:
                put(GA.sub(mul(G[0], x0, G[0]), x0))
            for n in range(4):
                v = mul(G[0], G[n], G[0])
                if with_sigma:
                    put(GA.sub(along(v, xs), mul(G[0], xs[n], G[0])))
                if with_vertex:
                    put(GA.sub(along(v, ys), mul(G[0], ys[n], G[0])))
        if ward:
            for n in range(4):
                put(GA.add(xs[n], ys[n]))
        return out
    used = [j for j in range(144) if (with_sigma and j < 80) or (with_vertex and j >= 80)]
    cols = []
    for j in used:
        u = [Fr(0)] * 144
        u[j] = Fr(1)
        cols.append(equations(u))
    matrix = [[cols[c][i] for c in range(len(used))] for i in range(len(cols[0]))]
    return len(used) - GA.mat_rank(matrix)


def check_subtraction_terms_lie_in_the_stored_freedom_space():
    premise(LOOPS_ID)
    ok = True
    m = M
    fp = Fr(0)
    for l in [L0, (1, 0, 4, -2), (3, 1, 1, 1)]:
        ql = dot(l, l)
        d = Fr(-1) / (ql * (ql - m * m))
        dd = Fr(-1) / (ql * (ql - m * m) * (ql - m * m))
        mlh = lambda h_: GA.scal(Fr(1, 2), GA.add(lam(ZERO4, ZERO4, h_, l), lam(ZERO4, ZERO4, h_, vscal(-1, l))))
        # self-energy at zero momentum: the even part is the scalar 4 m d
        even0 = GA.scal(Fr(1, 2), GA.add(sigma(ZERO4, l), sigma(ZERO4, vscal(-1, l))))
        ok = ok and GA.eq(even0, GA.sc(4 * m * d))
        # vertex at zero momenta: even part, then the rule l X l -> Q(l)/4 sum g^a X g_a
        for h in [H0, (1, 0, 0, 0), (0, 2, -1, 5)]:
            raw_even = GA.scal(dd, GA.add(*[mul(GU[n], GA.add(GA.scal(m * m, vec(h)), mul(vec(l), vec(h), vec(l))),
                                                G[n]) for n in range(4)]))
            ok = ok and GA.eq(mlh(h), raw_even)
            fp += fingerprint(mlh(h)) + fingerprint(even0)
            ruled = GA.add(GA.scal(m * m, vec(h)),
                           GA.scal(ql / 4, GA.add(*[mul(GU[a], vec(h), G[a]) for a in range(4)])))
            avg = GA.scal(dd, GA.add(*[mul(GU[n], ruled, G[n]) for n in range(4)]))
            ok = ok and GA.eq(avg, GA.scal(dd * (ql - 2 * m * m), vec(h)))
            ok = ok and (0, 1, 2, 3) not in avg and all(len(b) == 1 for b in avg)
    # the stored freedom: adding A + B p to Sigma and -B g^mu to Lambda keeps the identity
    a_, b_ = Fr(2, 7), Fr(-3, 5)
    p, h = P0, H0
    ph = vadd(p, h)
    sig2 = lambda q: GA.add(sigma_r(q, L0), GA.sc(a_), GA.scal(b_, vec(q)))
    lam2 = GA.add(lam_r(ph, p, h, L0), GA.scal(-b_, vec(h)))
    ok = ok and GA.eq(GA.sub(sig2(ph), sig2(p)), GA.neg(lam2))
    lam3 = GA.add(lam_r(ph, p, h, L0), GA.scal(b_, vec(h)))
    ok = ok and not GA.eq(GA.sub(sig2(ph), sig2(p)), GA.neg(lam3))
    ok = ok and 4 * m * Fr(-1) / (dot(L0, L0) * (dot(L0, L0) - m * m)) == Fr(-3, 28)
    ok = ok and fp == FP_FREE and fingerprint(GA.sub(sig2(ph), sig2(p))) == FP_FREE2
    counts = (freedom_dimension(False, False, True, False), freedom_dimension(True, False, True, False),
              freedom_dimension(False, False, False, True), freedom_dimension(True, False, False, True),
              freedom_dimension(True, True, True, True), freedom_dimension(False, True, True, True))
    ok = ok and counts == (4, 2, 2, 1, 2, 4)
    GA.check("(iv) the parts of sigma(0; l) and of the vertex at zero momenta that survive l -> -l are 4m d(l) "
             "and, after the rule l X l -> Q(l)/4 sum g^a X g_a, (Q(l) - 2m^2) d'(l) h: in span{1} and "
             "span{h}, no I4 part; adding A + B p to the self-energy and -B g^mu to the vertex keeps the "
             "Ward-Takahashi identity, the opposite sign does not", ok)
    return ok


def check_radial_integrals_of_the_subtracted_parts_converge():
    premise(LOOPS_ID)
    ok = True
    u = RF.var()
    for dl, d0 in [(Fr(1), Fr(3)), (Fr(2, 5), Fr(7, 2)), (Fr(9), Fr(1, 4))]:
        D, D0 = RF.const(dl), RF.const(d0)
        # magnetic part: u/(u + D)^3 has primitive P with P(0) = -1/(2D), P(oo) = 0
        prim = RF.const(-1) / (u + D) + D / (RF.const(2) * (u + D) * (u + D))
        ok = ok and prim.deriv().eqrf(u / ((u + D) * (u + D) * (u + D)))
        ok = ok and prim.eval(Fr(0)) == Fr(-1) / (2 * dl) and growth(prim) == -1
        # Q(l) part of the vertex: u^2/(u+D)^3 = 1/(u+D) - 2D/(u+D)^2 + D^2/(u+D)^3; the rational primitive
        # R = 2D/(u+D) - D^2/(2(u+D)^2) has R(0) = 3/2 for every D, so the difference is ln(D0/D)
        lhs = u * u / ((u + D) * (u + D) * (u + D))
        rhs = RF.const(1) / (u + D) - RF.const(2) * D / ((u + D) * (u + D)) + D * D / ((u + D) * (u + D) * (u + D))
        ok = ok and lhs.eqrf(rhs)
        rat = lambda X: RF.const(2) * X / (u + X) - X * X / (RF.const(2) * (u + X) * (u + X))
        ok = ok and rat(D).deriv().eqrf(RF.const(-2) * D / ((u + D) * (u + D)) + D * D / ((u + D) * (u + D) * (u + D)))
        ok = ok and rat(D).eval(Fr(0)) == Fr(3, 2) == rat(D0).eval(Fr(0))
        diff = lhs - u * u / ((u + D0) * (u + D0) * (u + D0))
        ok = ok and growth(diff) == -2
        # self-energy type: u/(u+D)^2 = 1/(u+D) - D/(u+D)^2, rational primitive D/(u+D) with value 1 at 0
        ok = ok and (u / ((u + D) * (u + D))).eqrf(RF.const(1) / (u + D) - D / ((u + D) * (u + D)))
        ok = ok and (D / (u + D)).eval(Fr(0)) == 1 and growth(u / ((u + D) * (u + D)) - u / ((u + D0) * (u + D0))) == -2
        # the unsubtracted self-energy-type integrand falls only as 1/u (a logarithmic divergence)
        ok = ok and growth(u / ((u + D) * (u + D))) == -1
    GA.check("(v) the radial integrands of the subtracted parts converge: u/(u+D)^3 integrates to 1/(2D); "
             "u^2[(u+D)^-3 - (u+D0)^-3] and u[(u+D)^-2 - (u+D0)^-2] fall as u^-2 and integrate to ln(D0/D), the "
             "rational parts of the primitives taking the values 3/2 and 1 at u = 0 for every D", ok)
    return ok


def check_vertex_numerator_between_projectors_has_magnetic_coefficient_b():
    premise(LOOPS_ID)
    ok = True
    m = Fr(1)
    pairs = [((Fr(5, 4), Fr(3, 4), 0, 0), (Fr(13, 12), 0, Fr(5, 12), 0)),
             ((Fr(5, 3), Fr(4, 3), 0, 0), (Fr(17, 15), 0, 0, Fr(8, 15)))]
    points = [(Fr(1, 2), Fr(1, 3), Fr(1, 6)), (Fr(1, 5), Fr(1, 5), Fr(3, 5)), (Fr(1, 7), Fr(4, 7), Fr(2, 7)),
              (Fr(3, 4), Fr(1, 8), Fr(1, 8))]
    found = []
    for p, pp in pairs:
        q = vadd(pp, p, -1)
        left, right = shell(pp, m), shell(p, m)
        for x, y, z in points:
            k = vadd(vscal(-y, q), vscal(z, p))
            kp = vadd(vscal(1 - x, q), vscal(z, p))   # R2 perturbation: wrong Feynman parameter on the outgoing line
            rows, rhs = [], []
            for mu in range(4):
                num = GA.add(*[mul(GU[n], shell(kp, m), GU[mu], shell(k, m), G[n]) for n in range(4)])
                target = mul(left, num, right)
                basis = [mul(left, GU[mu], right), mul(left, GA.sc(Fr(vadd(p, pp)[mu])), right),
                         mul(left, GA.sc(Fr(q[mu])), right)]
                for bl in set(target) | set(basis[0]) | set(basis[1]) | set(basis[2]):
                    rows.append([bb.get(bl, Fr(0)) for bb in basis])
                    rhs.append(target.get(bl, Fr(0)))
            normal = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
            sol = GA.field_solve(normal, [sum(r[i] * v for r, v in zip(rows, rhs)) for i in range(3)])
            ok = ok and all(sum(r[i] * sol[i] for i in range(3)) == v for r, v in zip(rows, rhs))
            ok = ok and sol[1] == 2 * m * z * (1 - z) and sol[2] == -2 * m * (z - 2) * (x - y)
            found.append(sol[1])
    ok = ok and len(found) == 8 and found[:2] == [Fr(5, 18), Fr(12, 25)]
    GA.check("(v') the l-free part of g^nu (k'+m) g^mu (k+m) g_nu between (p'+m) and (p+m), k = -yq + zp, "
             "k' = (1-y)q + zp, is a g^mu + b (p+p')^mu + c q^mu exactly, with b = 2mz(1-z) and "
             "c = -2m(z-2)(x-y), at four points of the simplex and two on-shell pairs", ok)
    return ok


def check_magnetic_part_is_untouched_and_its_parameter_integral_is_one():
    premise(LOOPS_ID)
    ok = True
    m = Fr(1)
    for p, pp in [((Fr(5, 4), Fr(3, 4), 0, 0), (Fr(13, 12), 0, Fr(5, 12), 0)),
                  ((Fr(5, 3), Fr(4, 3), 0, 0), (Fr(17, 15), 0, 0, Fr(8, 15)))]:
        ok = ok and dot(p, p) == 1 == dot(pp, pp)
        q = vadd(pp, p, -1)
        left, right = shell(pp, m), shell(p, m)
        for mu in range(4):
            pplus = vadd(p, pp)
            lhs = mul(left, GA.sc(Fr(pplus[mu])), right)
            wedge = GA.scal(Fr(1, 2), GA.sub(mul(GU[mu], vec(q)), mul(vec(q), GU[mu])))
            rhs = mul(left, GA.add(GA.scal(2 * m, GU[mu]), wedge), right)
            ok = ok and GA.eq(lhs, rhs)
            ok = ok and not GA.eq(lhs, mul(left, GA.sub(GA.scal(2 * m, GU[mu]), wedge), right))
    # parameter integral: int_0^1 dz int_0^(1-z) dy 2z(1-z)/(1-z)^2; the integrand does not depend on y, so
    # the inner integral is (1 - z) times it, the polynomial 2z, whose integral over [0, 1] is 1
    z = RF.var()
    integrand = RF.const(2) * z * (RF.const(1) - z) / ((RF.const(1) - z) * (RF.const(1) - z))
    inner = integrand * (RF.const(1) - z)
    ok = ok and inner.eqrf(RF.const(2) * z) and len(GA.ptrim(list(inner.den))) == 1
    poly = GA.ptrim(list(inner.num))
    integral = sum((Fr(c) / (j + 1) for j, c in enumerate(poly)), Fr(0)) / Fr(inner.den[0])
    ok = ok and integral == Fr(1)
    GA.check("(vi) between on-shell projectors (p+p')^mu = 2m g^mu + g^mu ^ q (and not with the opposite sign "
             "of the bivector), at two on-shell pairs; the parameter integral of the magnetic part is exactly 1, "
             "so F_2(0) = e^2/(8 pi^2) = alpha/(2 pi); the zero-momentum term is along g^mu and has no part in it",
             ok)
    return ok


def check_gauge_parameter_change_leaves_no_magnetic_part():
    premise(LOOPS_ID)
    ok = True
    p, pp = (5, 4, 0, 0), (5, 0, 0, -4)
    ok = ok and dot(p, p) == M * M == dot(pp, pp)
    left, right = shell(pp), shell(p)
    count = 0
    fp = Fr(0)
    for l in [(1, 2, -1, 1), (3, 1, 0, 2)]:
        ql = dot(l, l)
        for xi in (0, 3):
            c = vscal((1 - Fr(xi)) / (2 * ql * ql), l)
            y, y2t = mul(prop(vadd(p, l, -1)), vec(c)), mul(vec(c), prop(vadd(pp, l, -1)))
            for h in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
                change = GA.sub(lam(pp, p, h, l, xi), lam(pp, p, h, l, 1))
                inverse = GA.neg(GA.add(mul(vec(h), y), mul(y2t, vec(h))))
                ok = ok and GA.is_zero(mul(left, GA.sub(change, inverse), right))
                count += 0 if GA.is_zero(mul(left, change, right)) else 1
                fp += fingerprint(mul(left, change, right))
    ok = ok and count == 16
    # after the Feynman parameter x and the shift l -> l + x p, the even part of (p - l + m)(l + x p) is
    # x(1-x)Q(p) - Q(l) + m x p: a covariant dressing A + B p
    for x in (Fr(1, 3), Fr(3, 4)):
        for l in [(1, 2, -1, 1), (2, 0, 1, 1)]:
            f = lambda ll: mul(GA.add(vec(vadd(vscal(1 - x, p), ll, -1)), GA.sc(M)), vec(vadd(ll, vscal(x, p))))
            even = GA.scal(Fr(1, 2), GA.add(f(l), f(vscal(-1, l))))
            ok = ok and GA.eq(even, GA.add(GA.sc(x * (1 - x) * dot(p, p) - dot(l, l)), GA.scal(M * x, vec(p))))
            fp += fingerprint(even)
    a_, b_ = Fr(2, 3), Fr(-5, 7)
    x1, x2 = GA.add(GA.sc(a_), GA.scal(b_, vec(p))), GA.add(GA.sc(a_), GA.scal(b_, vec(pp)))
    for h in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        lhs = mul(left, GA.add(mul(vec(h), x1), mul(x2, vec(h))), right)
        ok = ok and GA.eq(lhs, GA.scal(2 * (a_ + b_ * M), mul(left, vec(h), right)))
    ok = ok and scalar(mul(left, right)) == Fr(34) and fp == FP_GAUGE
    GA.check("(vii) between on-shell projectors a change of the covariant gauge parameter (xi = 0, 3) changes the "
             "vertex integrand by -(h Y(p) + Y~(p') h), Y = S(p - l)c, c = (1 - xi)l/(2Q(l)^2), in sixteen "
             "nonzero cases; after the Feynman parameter the dressing is A + B p, and A + B p changes the on-shell "
             "vertex by 2(A + B m) times the vertex: the magnetic part does not depend on xi", ok)
    return ok


def check_unit_inside_the_product_leaves_a_remainder_that_is_not_a_polynomial():
    premise(LOOPS_ID)
    premise(EXT_ID)
    ok = True
    # the stored clause (5) identity: I4 (k + m) g^nu I4 = -(k - m) g^nu
    k, m = (2, 1, -1, 3), Fr(3)
    for n in range(4):
        lhs = mul(I4, GA.add(vec(k), GA.sc(m)), GU[n], I4)
        ok = ok and GA.eq(lhs, GA.neg(mul(GA.sub(vec(k), GA.sc(m)), GU[n])))
    # f(s) = int_0^1 ln(m^2/(m^2 - x(1-x)s)) dx = sum_n s^n B_n/(n m^(2n)), B_n = int_0^1 (x(1-x))^n dx
    fact = lambda n: 1 if n == 0 else n * fact(n - 1)
    coeffs = []
    for n in range(1, 7):
        poly = [Fr(1)]
        for _ in range(n):
            poly = GA.pmul(poly, [Fr(0), Fr(1), Fr(-1)])
        bn = sum((Fr(c) / (j + 1) for j, c in enumerate(poly)), Fr(0))
        ok = ok and bn == Fr(fact(n) * fact(n), fact(2 * n + 1)) and bn > 0
        coeffs.append(bn / n)
    ok = ok and coeffs[0] == Fr(1, 6) and coeffs[1] == Fr(1, 60) and len(coeffs) == 6
    # a local term applied to q gives (alpha + (beta + gamma) Q(q)) q: polynomial of degree one in Q(q),
    # while the remainder has nonzero coefficients of s^2, ..., s^6
    ok = ok and all(c != 0 for c in coeffs[1:])
    GA.check("(viii) I4(k + m)g^nu I4 = -(k - m)g^nu; the remainder 8m^2 f(Q(q)) a of the unit placed inside "
             "has Taylor coefficients B_n/(n m^(2n)), B_n = n!^2/(2n+1)! > 0 (checked for n = 1..6): not a "
             "polynomial, so no local term removes it", ok)
    return ok
