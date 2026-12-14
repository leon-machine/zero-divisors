"""Self-coupling in the frame map: exact checks at a point.

Cl(1,3), signature (+,-,-,-), I = e0 e1 e2 e3. A linear map M of the vectors is a 4 x 4 array with
M(e_a) = sum_k M[k][a] e_k. hb acts on background vectors, e = hb^{-1} is the frame map, Omega(e_mu) are four
bivectors and dOm[nu][mu] = d_nu Omega(e_mu). Field strength R(e_mu ^ e_nu) = d_mu Omega(e_nu) - d_nu Omega(e_mu)
+ Omega(e_mu) x Omega(e_nu); store curvature calR(B) = -R(hb(B)); Ricci, scalar and Einstein map as stored.
Density L = det(hb)^{-1} calR/2. Everything is evaluated with independent rational arrays for hb, Omega,
d Omega and dd Omega: Omega is not assumed to solve the torsion equation.

(i)   adjugate identity det(e) hb(B) = e^T(B I) I^{-1} on bivectors;
(ii)  L equals the polynomial -1/2 sum (e^a ^ e^b) . R(e^T((e_b ^ e_a) I) I^{-1}), of degree 2 in e;
(iii) with e = e0 + f the parts L1..L4 by degree in (f, Omega); no part of degree 0 or above 4; the frame
      derivative of L_n equals the f-derivative of L_{n+1};
(iv)  dL/de (delta) = -det(e) sum_b e^b . G(delta(hb(e_b))) at fixed Omega;
(v)   the frame derivative of the divergence part, 2 B(e0, delta; d Omega), has identically vanishing divergence;
(vi)  the Einstein map used here is lib/gtg.py's on a polynomial field.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise
import gtg

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
I4 = {(0, 1, 2, 3): F(1)}
I4INV = {(0, 1, 2, 3): F(-1)}
BLADES2 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
HALF = F(1, 2)
IDM = [[F(int(i == j)) for j in range(D)] for i in range(D)]


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def wedge(a, b):
    return scal(HALF, sub(m(a, b), m(b, a)))


def comm(A, B):
    return scal(HALF, sub(m(A, B), m(B, A)))


def vdot(a, b):
    return GA.dot(a, b, S)


def v_dot_biv(a, B):
    """a . B for a vector a and a bivector B."""
    return grade(scal(HALF, sub(m(a, B), m(B, a))), 1)


def apply(M, v):
    out = {}
    for a in range(D):
        va = v.get((a,), F(0))
        if va != 0:
            for k in range(D):
                if M[k][a] != 0:
                    out = add(out, scal(va * M[k][a], E[k]))
    return out


def adjoint(M):
    return [[F(ETA[k] * ETA[a]) * M[a][k] for a in range(D)] for k in range(D)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(D)) for j in range(D)] for i in range(D)]


def mat_add(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(D)] for i in range(D)]


def mat_inv(M):
    return [[F(x) for x in row] for row in gtg.mat_inv([[F(x) for x in row] for row in M])]


def outer2(M, N, B):
    """the polarised outermorphism on a bivector: 1/2 sum B^{mu nu} (M e_mu ^ N e_nu + N e_mu ^ M e_nu)."""
    out = {}
    for (p, q), c in B.items():
        t = add(wedge(apply(M, E[p]), apply(N, E[q])), wedge(apply(N, E[p]), apply(M, E[q])))
        out = add(out, scal(c * HALF, t))
    return out


def det(M):
    x = m(*[apply(M, E[a]) for a in range(D)])
    return x.get((0, 1, 2, 3), F(0))


def strength(Om, dOm, quad=True, lin=True):
    """R(e_mu ^ e_nu) for mu < nu as a dict on blades."""
    out = {}
    for (p, q) in BLADES2:
        r = {}
        if lin:
            r = add(r, sub(dOm[p][q], dOm[q][p]))
        if quad:
            r = add(r, comm(Om[p], Om[q]))
        out[(p, q)] = r
    return out


def r_of(R, X):
    out = {}
    for b, c in X.items():
        if R[b]:
            out = add(out, scal(c, R[b]))
    return out


def einstein(hb, R):
    """(scalar, G) with G[b] = G(e_b), in the store's sign: calR(B) = -R(hb(B))."""
    def cal(B):
        return scal(-1, r_of(R, outer2(hb, hb, B)))
    ric = []
    for c in range(D):
        acc = {}
        for a in range(D):
            if a != c:
                acc = add(acc, v_dot_biv(REC[a], cal(wedge(E[a], E[c]))))
        ric.append(acc)
    sc = sum(vdot(REC[c], ric[c]) for c in range(D))
    return sc, [sub(ric[c], scal(sc * HALF, E[c])) for c in range(D)]


def density_stored(e, R):
    hb = mat_inv(e)
    sc, _ = einstein(hb, R)
    return det(e) * sc * HALF


def bil(M, N, R):
    """B(M, N; R) = -1/2 sum_{a,b} (e^a ^ e^b) . R(P(M^T, N^T)((e_b ^ e_a) I) I^{-1})."""
    MT, NT = adjoint(M), adjoint(N)
    tot = F(0)
    for a in range(D):
        for b in range(D):
            if a == b:
                continue
            Y = m(wedge(E[b], E[a]), I4)
            X = m(outer2(MT, NT, Y), I4INV)
            tot += m(wedge(REC[a], REC[b]), r_of(R, grade(X, 2))).get((), F(0))
    return -tot * HALF


def rnd(seed):
    """a deterministic stream of small rationals."""
    state = [seed]

    def nxt():
        state[0] = (state[0] * 73 + 41) % 997
        return F((state[0] % 13) - 6, (state[0] % 4) + 1)
    return nxt


def sample(seed):
    nx = rnd(seed)
    f = [[nx() * F(1, 5) for _ in range(D)] for _ in range(D)]
    Om = [{b: nx() for b in BLADES2} for _ in range(D)]
    dOm = [[{b: nx() for b in BLADES2} for _ in range(D)] for _ in range(D)]
    delta = [[nx() for _ in range(D)] for _ in range(D)]
    return f, Om, dOm, delta


SEEDS = (5, 17, 29)


def check_adjugate_identity_and_polynomial_form_of_the_density():
    ok = True
    for seed in SEEDS:
        f, Om, dOm, _ = sample(seed)
        e = mat_add(IDM, f)
        hb = mat_inv(e)
        ok &= det(e) != 0 and mat_mul(e, hb) == IDM
        for b in BLADES2:
            B = {b: F(1)}
            lhs = scal(det(e), outer2(hb, hb, B))
            rhs = grade(m(outer2(adjoint(e), adjoint(e), m(B, I4)), I4INV), 2)
            ok &= GA.eq(lhs, rhs)
        R = strength(Om, dOm)
        ok &= density_stored(e, R) == bil(e, e, R)
        ok &= bil(e, e, R) != 0
        # degree two in e
        ok &= bil(mat_add(e, e), mat_add(e, e), R) == 4 * bil(e, e, R)
    # in the variable hb = id + H the density is not a polynomial: on H = s id it is (1 + s)^-2 times its value
    # at s = 0 (checked at s = 1, 2, -1/2 with the Omega of the first sample)
    _, Om, dOm, _ = sample(SEEDS[0])
    R0 = strength(Om, dOm)
    base = density_stored(IDM, R0)
    ok &= base != 0
    for sval in (F(1), F(2), F(-1, 2)):
        e_s = [[F(int(i == j)) / (1 + sval) for j in range(D)] for i in range(D)]
        ok &= density_stored(e_s, R0) * (1 + sval) ** 2 == base
    # one pinned value: e = id + f with the sample of seed 5
    f, Om, dOm, _ = sample(5)
    ok &= bil(mat_add(IDM, f), mat_add(IDM, f), strength(Om, dOm)) == PINNED_DENSITY
    GA.check("(i), (ii) at three rational samples with arbitrary Omega and d Omega: det(e) hb(B) = e^T(B I) I^{-1} "
             "on the six bivector blades; det(hb)^{-1} calR/2 equals the polynomial of degree two in e; one value "
             "pinned; on hb = (1 + s) id the density is (1 + s)^-2 times its value at s = 0", ok)
    return ok


def parts(e0, f, Om, dOm):
    Rd = strength(Om, dOm, quad=False)
    Rq = strength(Om, dOm, lin=False)
    return [bil(e0, e0, Rd),
            2 * bil(e0, f, Rd) + bil(e0, e0, Rq),
            bil(f, f, Rd) + 2 * bil(e0, f, Rq),
            bil(f, f, Rq)]


def stored_parts(e0, f, Om, dOm):
    """the parts of degree 1..4 in (f, Omega) of the stored density at e = e0 + f, by exact interpolation in a
    scale t: L(e0 + t f, t Omega, t d Omega) = sum t^n L_n, read off from t = 1..5 and tested at t = 6, -1."""
    def at(t):
        e = mat_add(e0, f, t)
        Omt = [scal(t, x) for x in Om]
        dOmt = [[scal(t, x) for x in row] for row in dOm]
        return density_stored(e, strength(Omt, dOmt))
    ts = [F(1), F(2), F(3), F(4), F(5)]
    vals = [at(t) / t for t in ts]          # a cubic in t: L1 + L2 t + L3 t^2 + L4 t^3, if no degree 0 or 5
    # Newton divided differences
    coef = list(vals)
    for j in range(1, 5):
        for i in range(4, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (ts[i] - ts[i - j])
    poly = [F(0)] * 5
    for j in range(4, -1, -1):
        new = [F(0)] * 5
        for k in range(4):
            new[k + 1] += poly[k]
        for k in range(5):
            new[k] -= ts[j] * poly[k]
        new[0] += coef[j]
        poly = new
    fit_ok = poly[4] == 0 and all(at(t) == sum(poly[n] * t ** (n + 1) for n in range(4)) for t in (F(6), F(-1)))
    return poly[:4], fit_ok


def check_parts_by_degree_and_the_frame_derivative_rule():
    ok = True
    for seed in SEEDS[:2]:
        f, Om, dOm, delta = sample(seed)
        nx = rnd(seed + 100)
        e0 = mat_add(IDM, [[nx() * F(1, 7) for _ in range(D)] for _ in range(D)])
        ok &= det(mat_add(e0, f)) != 0
        got, fit_ok = stored_parts(e0, f, Om, dOm)
        ok &= fit_ok and got == parts(e0, f, Om, dOm) and all(x != 0 for x in got)
        # frame derivative of L_n against the f-derivative of L_{n+1}, by exact symmetric differences
        # (each part is of degree at most two in e0 and in f)
        ep = stored_parts(mat_add(e0, delta), f, Om, dOm)[0]
        em = stored_parts(mat_add(e0, delta, -1), f, Om, dOm)[0]
        fp = stored_parts(e0, mat_add(f, delta), Om, dOm)[0]
        fm = stored_parts(e0, mat_add(f, delta, -1), Om, dOm)[0]
        d_e0 = [(p - q) * HALF for p, q in zip(ep, em)]
        d_f = [(p - q) * HALF for p, q in zip(fp, fm)]
        ok &= d_e0[0] == d_f[1] and d_e0[1] == d_f[2] and d_e0[2] == d_f[3]
        ok &= d_e0[3] == 0 and d_f[0] == 0 and d_e0[1] != 0 and d_e0[2] != 0
        # a second way for the background frame to enter the free part: L2 + mu (tr e0 - 4) B(e0, e0; Rq)
        # agrees with L2 at e0 = id and has another frame derivative there, mu tr(delta) B(id, id; Rq)
        tr_delta = sum(delta[k][k] for k in range(D))
        ok &= tr_delta * bil(IDM, IDM, strength(Om, dOm, lin=False)) != 0
    GA.check("(iii) at two samples and a general background frame e0: the stored density at e0 + f has parts of "
             "degree 1 to 4 in (f, Omega) and no others (interpolation at five scales, tested at two more), equal "
             "to the polarised forms; d/de0 L_n = d/df L_{n+1} for n = 1, 2, 3, and L4 does not depend on e0; the "
             "added term (tr e0 - 4) B(e0, e0; Rq) vanishes at e0 = id and has a nonzero frame derivative", ok)
    return ok


def check_frame_derivative_of_the_density_is_the_einstein_map():
    ok = True
    for seed in SEEDS:
        f, Om, dOm, delta = sample(seed)
        e = mat_add(IDM, f)
        hb = mat_inv(e)
        R = strength(Om, dOm)
        lhs = (density_stored(mat_add(e, delta), R) - density_stored(mat_add(e, delta, -1), R)) * HALF
        ok &= lhs == 2 * bil(e, delta, R)
        sc, G = einstein(hb, R)
        K = mat_mul(delta, hb)
        rhs = F(0)
        for b in range(D):
            Kb = apply(K, E[b])
            Gk = {}
            for c in range(D):
                co = Kb.get((c,), F(0))
                if co != 0:
                    Gk = add(Gk, scal(co, G[c]))
            rhs += vdot(REC[b], Gk)
        ok &= lhs == -det(e) * rhs and lhs != 0
        # Omega is arbitrary here, and the Einstein map is then not symmetric
        ok &= any(vdot(E[a], G[b]) != vdot(E[b], G[a]) for a in range(D) for b in range(D))
    GA.check("(iv) at three samples with arbitrary Omega: dL/de(delta) = 2 B(e, delta; R) = -det(e) sum_b "
             "e^b . G(delta(hb(e_b))), with G not symmetric", ok)
    return ok


def check_frame_derivative_of_the_divergence_part_is_identically_conserved():
    ok = True
    zero_om = [{} for _ in range(D)]
    for seed in SEEDS:
        nx = rnd(seed + 7)
        # dd Omega, symmetric in its two derivative labels
        dd = [[[None] * D for _ in range(D)] for _ in range(D)]
        for mu in range(D):
            for rho in range(mu, D):
                for sg in range(D):
                    val = {b: nx() for b in BLADES2}
                    dd[mu][rho][sg] = val
                    dd[rho][mu][sg] = val
        nonzero = False
        for a in range(D):
            div = F(0)
            terms = []
            for mu in range(D):
                delta = [[F(int(k == a and j == mu)) for j in range(D)] for k in range(D)]   # e_mu -> e_a
                Rd = strength(zero_om, dd[mu], quad=False)
                term = 2 * bil(IDM, delta, Rd)
                nonzero = nonzero or term != 0
                terms.append(term)
                div += term
            ok &= div == 0
            if seed == SEEDS[0] and a == 0:
                ok &= terms == [F(1, 3), F(1, 2), F(-5), F(25, 6)]
        ok &= nonzero
    # with a second derivative that is not symmetric the sum does not vanish
    nx = rnd(3)
    bad = [[[{b: nx() for b in BLADES2} for _ in range(D)] for _ in range(D)] for _ in range(D)]
    tot = [sum(2 * bil(IDM, [[F(int(k == a and j == mu)) for j in range(D)] for k in range(D)],
                       strength(zero_om, bad[mu], quad=False)) for mu in range(D)) for a in range(D)]
    ok &= tot == [F(-343, 12), F(1, 6), F(-19, 12), F(19, 3)]
    GA.check("(v) for three arbitrary symmetric second derivatives of Omega the divergence of the frame "
             "derivative 2 B(e0, . ; d Omega) vanishes in all four components; it does not for an array that is "
             "not symmetric", ok)
    return ok


def check_einstein_map_agrees_with_the_library_on_a_polynomial_field():
    ok = True

    def hbinv(X):
        t, x, y, z = X
        one = gtg.Jet.const(1, D)
        zero = gtg.Jet.const(0, D)
        rows = [[one + x * F(1, 3) + t * y * F(1, 5), y * F(1, 4), zero, z * z * F(1, 7)],
                [t * F(1, 6), one - z * F(1, 5) + x * x * F(1, 9), x * F(1, 8), zero],
                [zero, t * z * F(1, 4), one + y * F(1, 3), t * F(1, 9)],
                [x * y * F(1, 5), zero, z * F(1, 6), one + t * F(1, 4) - y * y * F(1, 8)]]
        return rows       # rows[mu][a]: hb^{-1}(e_mu) = sum_a rows[mu][a] gamma_a

    x0 = [F(0), F(0), F(0), F(0)]
    fld = gtg.field_from_hbinv(hbinv, x0, order=1)
    e = [[F(fld.TH[k][mu].v) for mu in range(D)] for k in range(D)]
    hb = mat_inv(e)
    Om = [{b: F(c) for b, c in fld.Omega(mu).items()} for mu in range(D)]
    dOm = [[{b: F(c) for b, c in gtg.m_val(gtg.m_d(fld.Om[mu], nu)).items()} for mu in range(D)] for nu in range(D)]
    R = strength(Om, dOm)
    sc, G = einstein(hb, R)
    Rc = fld.curvature()
    lib = [gtg.einstein(Rc, E[c], S) for c in range(D)]
    ok &= all(GA.eq(G[c], {b: F(v) for b, v in lib[c].items() if v}) for c in range(D))
    ok &= sc == F(gtg.ricci_scalar(Rc, S)) and sc != 0
    # with Omega from the torsion equation the Einstein map is symmetric
    ok &= all(vdot(E[a], G[b]) == vdot(E[b], G[a]) for a in range(D) for b in range(D))
    ok &= density_stored(e, R) == bil(e, e, R)
    # pinned values at the origin, where e = id
    ok &= e == IDM and sc == F(1537, 2592) and vdot(E[0], G[0]) == F(-1199, 5184)
    ok &= vdot(E[1], G[2]) == F(1, 32) and density_stored(e, R) == F(1537, 5184)
    GA.check("(vi) on a polynomial field with Omega solved from the torsion equation by lib/gtg.py: the Einstein "
             "map and the scalar computed here equal the library's, the map is symmetric, and the density equals "
             "the polynomial; scalar 1537/2592 and two components pinned", ok)
    return ok


PINNED_DENSITY = F(-32209, 2400)


if __name__ == "__main__":
    f, Om, dOm, _ = sample(5)
    print("pinned density:", bil(mat_add(IDM, f), mat_add(IDM, f), strength(Om, dOm)))
    fns = [check_adjugate_identity_and_polynomial_form_of_the_density,
           check_parts_by_degree_and_the_frame_derivative_rule,
           check_frame_derivative_of_the_density_is_the_einstein_map,
           check_frame_derivative_of_the_divergence_part_is_identically_conserved,
           check_einstein_map_agrees_with_the_library_on_a_polynomial_field]
    res = [fn() for fn in fns]
    print("ALL PASS" if all(res) and not GA.FAILURES else "FAILURES: %s" % GA.FAILURES)
