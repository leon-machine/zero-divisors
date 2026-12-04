"""The Hodge split of tangent fields on the two-sphere, derived: exact checks.

Cl(3,0), with the polynomial multivectors of the premise's check (EXPORTS of
synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness): x is the position vector,
grad the vector derivative, I3 = e1e2e3. On the unit sphere, for a polynomial vector field B extending a tangent
field b and a polynomial f:
  P(A)     = x.(x^A)                 (tangent projection; grade 1 of x (x^A))
  grad_S f = P(grad f)
  div_S b  = <grad B>_0 - x.((x.grad) B)
  curl_S b = the I3 coefficient of x^(grad^B)
  *b       = b.(I3 x)                (grade 1 of b I3 x, the quarter turn in the tangent plane)
  Delta_S f = div_S grad_S f.
Equalities on the sphere are tested by the normal form modulo Q(x) - 1; integrals by the exact sphere mean.

(i)    div_S, curl_S, grad_S do not depend on the extension;
(ii)   Delta_S f = grad^2 f - E^2 f - E f on the sphere (E = x.grad); Delta_S Y = -l(l+1) Y on H_l;
(iii)  **b = -b, div_S *b = -curl_S b, curl_S grad_S f = 0, curl_S *grad_S f = Delta_S f;
(iv)   the sphere means of div_S b and curl_S b vanish; the channel norms l(l+1); exact and co-exact orthogonal;
(v)    the degree -1 extension: x.(grad^A) = (n+1) A for a homogeneous tangent A of degree n, and the polar
       coefficient 2s(2s+2n+1) of grad^2 (Q^s G);
(vi)   no nonzero polynomial tangent field has zero div_S and curl_S;
(vii)  every polynomial tangent field P(e_k x^a), |a| <= 2, is grad_S p + *grad_S q with p, q sums of harmonics,
       and the 30 fields grad_S Y, *grad_S Y (l = 1, 2, 3) are independent;
(viii) for an orthonormal basis of H_l the sum of squares is the constant 2l + 1 (mean normalisation), and
       the full gradient has mean square l(2l+1) times that of Y.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SH_ID = "synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness"
L = {}


def _load(exports):
    L.update(exports)
    return L


def _p(c):
    return L["Poly"]({(0, 0, 0): F(c)}) if c != 0 else L["Poly"]()


def g(A, k):
    return {b: c for b, c in A.items() if len(b) == k}


def mmul(A, B):
    return GA.mul(A, B, L["S3"])


def mscale(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0:
            out[b] = w
    return out


def comp(A, i):
    return A.get((i,), L["Poly"]())


def vec(cs):
    return L["mv_vec"](cs)


def dot(a, b):
    return g(mmul(a, b), 0).get((), L["Poly"]())


def wedge(a, b):
    return g(mmul(a, b), 2)


def tproj(A):
    X = L["X_MV"]
    return g(mmul(X, wedge(X, A)), 1)


def grad_s(f):
    return tproj(L["vgrad"]({(): f}))


def xgrad(B):
    XC, mvd = L["XC"], L["mvd"]
    return GA.add(*[mscale(XC[i], mvd(B, i)) for i in range(3)])


def div_s(B):
    X = L["X_MV"]
    return g(L["vgrad"](B), 0).get((), L["Poly"]()) - dot(X, xgrad(B))


def curl_s(B):
    X = L["X_MV"]
    return g(mmul(X, g(L["vgrad"](B), 2)), 3).get((0, 1, 2), L["Poly"]())


I3 = {(0, 1, 2): F(1)}


def star(b):
    return g(mmul(mmul(I3, L["X_MV"]), b), 1)


def lap_s(f):
    return div_s(grad_s(f))


def on_s(p):
    return L["vanishes_on_sphere"](p)


def von_s(V):
    return all(on_s(c) for c in V.values())


def vsub(A, B):
    return GA.add(A, mscale(_p(-1), B))


def euler(p):
    return L["euler"](p)


def basic_tangent(maxdeg):
    out = []
    for k in range(maxdeg + 1):
        for a in L["monos"](k):
            for i in range(3):
                out.append(tproj({(i,): L["mono"](a)}))
    return out


def project_to_degree(f, l):
    """The component in H_l of the restriction of f, by the exact sphere Gram."""
    H = L["HARM"][l]
    mean = L["sphere_mean"]
    G = [[mean(a * b) for b in H] for a in H]
    r = [mean(a * f) for a in H]
    co = GA.field_solve(G, r)
    out = L["Poly"]()
    for c, b in zip(co, H):
        out = out + b * c
    return out


# --------------------------------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------------------------------

def check_surface_operators_do_not_depend_on_the_extension():
    _load(premise(SH_ID))
    ok = True
    mono, QX = L["mono"], L["QX"]
    qm1 = QX - 1
    Cs = [vec([mono((1, 0, 0)), _p(2), mono((0, 1, 1))]), vec([_p(0), mono((0, 0, 2)), mono((1, 1, 0))])]
    for b in basic_tangent(1):
        ok &= on_s(dot(L["X_MV"], b))                                  # tangent on the sphere
        for C in Cs:
            B2 = GA.add(b, mscale(qm1, C))
            ok &= on_s(div_s(B2) - div_s(b))
            ok &= on_s(curl_s(B2) - curl_s(b))
        ok &= not on_s(div_s(GA.add(b, mscale(qm1 * qm1 + 1, Cs[0]))) - div_s(b))  # a change off the ideal shows
    for a in L["monos"](2):
        f = mono(a)
        ok &= von_s(vsub(grad_s(f + qm1 * mono((0, 1, 0))), grad_s(f)))
    # the quarter turn at the north pole: *e1 = e2, *e2 = -e1
    X0 = {(2,): F(1)}
    ok &= g(GA.mul(GA.mul({(0,): F(1)}, I3, (1, 1, 1)), X0, (1, 1, 1)), 1) == {(1,): F(1)}
    ok &= g(GA.mul(GA.mul({(1,): F(1)}, I3, (1, 1, 1)), X0, (1, 1, 1)), 1) == {(0,): F(-1)}
    GA.check("grad_S, div_S, curl_S depend only on values on the sphere; *e1 = e2 at e3", ok)
    return ok


def check_sphere_laplacian_is_the_angular_part_of_grad_squared():
    _load(premise(SH_ID))
    ok = True
    for k in range(0, 4):
        for a in L["monos"](k):
            f = L["mono"](a)
            ok &= on_s(lap_s(f) - L["laplacian"](f) + euler(euler(f)) + euler(f))
    for l in range(0, 5):
        for Y in L["HARM"][l]:
            ok &= on_s(lap_s(Y) + Y * (l * (l + 1)))
            ok &= not on_s(lap_s(Y) + Y * (l * (l + 1) + 1))
    ok &= on_s(lap_s(L["mono"]((1, 0, 0))) + L["mono"]((1, 0, 0)) * 2)
    GA.check("Delta_S = grad^2 - E^2 - E on the sphere; Delta_S Y = -l(l+1) Y for l <= 4", ok)
    return ok


def check_quarter_turn_exchanges_divergence_and_curl():
    _load(premise(SH_ID))
    ok = True
    for b in basic_tangent(2):
        ok &= von_s(GA.add(star(star(b)), b))
        ok &= on_s(div_s(star(b)) + curl_s(b))
        ok &= on_s(dot(star(b), b))
        ok &= on_s(dot(star(b), star(b)) - dot(b, b))
    for k in range(0, 4):
        for a in L["monos"](k):
            f = L["mono"](a)
            ok &= on_s(curl_s(grad_s(f)))
            ok &= on_s(div_s(star(grad_s(f))))
            ok &= on_s(curl_s(star(grad_s(f))) - lap_s(f))
    Y = L["HARM"][2][0]
    ok &= not on_s(curl_s(star(grad_s(Y))) + lap_s(Y))
    ok &= on_s(curl_s(star(grad_s(Y))) - Y * (-6))                    # l = 2: -l(l+1) = -6
    # at the point x = (2/3, 2/3, 1/3) of the sphere, *grad_S x_1 = (e1 - x x_1)(I3 x) = (0, 1/3, -2/3)
    pt = {(0,): F(2, 3), (1,): F(2, 3), (2,): F(1, 3)}
    t = GA.add({(0,): F(1)}, GA.scal(F(-2, 3), pt))
    st = g(GA.mul(GA.mul(t, I3, (1, 1, 1)), pt, (1, 1, 1)), 1)
    ok &= st == {(1,): F(1, 3), (2,): F(-2, 3)}
    ok &= len(basic_tangent(2)) == 30
    GA.check("**b = -b; div_S *b = -curl_S b; curl_S grad_S = 0; curl_S *grad_S = Delta_S", ok)
    return ok


def check_green_identities_and_channel_norms():
    _load(premise(SH_ID))
    ok = True
    mean = L["sphere_mean"]
    for b in basic_tangent(2):
        ok &= mean(div_s(b)) == 0 and mean(curl_s(b)) == 0
    for k in range(0, 3):
        for a in L["monos"](k):
            f = L["mono"](a)
            for b in basic_tangent(1):
                ok &= mean(dot(grad_s(f), b)) == -mean(f * div_s(b))
    allh = [(l, Y) for l in range(0, 4) for Y in L["HARM"][l]]
    for l1, Y1 in allh:
        gY1 = grad_s(Y1)
        for l2, Y2 in allh:
            gY2 = grad_s(Y2)
            m = mean(Y1 * Y2)
            ok &= mean(dot(gY1, gY2)) == l2 * (l2 + 1) * m
            ok &= mean(dot(star(gY1), star(gY2))) == l2 * (l2 + 1) * m
            ok &= mean(dot(gY1, star(gY2))) == 0
    Y = L["HARM"][1][2]
    ok &= mean(dot(grad_s(Y), grad_s(Y))) == F(2, 3)
    GA.check("sphere means of div_S and curl_S vanish; Green; norms l(l+1); exact and co-exact orthogonal", ok)
    return ok


def check_degree_minus_one_extension_of_a_tangent_field():
    _load(premise(SH_ID))
    ok = True
    X = L["X_MV"]
    vg = L["vgrad"]
    # homogeneous fields tangent everywhere: A = *grad Y (degree l) and A = x.(x^e_k x^a) (degree |a| + 2)
    fields = []
    for l in range(1, 4):
        for Y in L["HARM"][l]:
            fields.append((l, g(mmul(mmul(vg({(): Y}), I3), X), 1)))
    for a in L["monos"](1):
        for i in range(3):
            fields.append((3, tproj({(i,): L["mono"](a)})))
    for n, A in fields:
        ok &= dot(X, A) == 0
        ok &= all(c.t == {} or all(sum(e) == n for e in c.t) for c in A.values())
        xc = g(mmul(X, g(vg(A), 2)), 1)                            # x.(grad^A)
        ok &= GA.add(xc, mscale(_p(-(n + 1)), A)) == {}
        Cb = GA.add(g(vg(A), 2), mscale(_p(-(n + 1)), wedge(X, A)))  # the bivector of grad^B on the sphere
        ok &= von_s(g(mmul(X, Cb), 1))                              # x.C = 0 there: C is a multiple of I3 x
    # grad^2 (Q^s G) = 2s(2s + 2n + 1) Q^{s-1} G + Q^s grad^2 G for homogeneous G of degree n, s = 1, 2, 3
    QX, lap = L["QX"], L["laplacian"]
    for n, G in [(2, L["HARM"][2][1]), (3, L["mono"]((1, 2, 0))), (1, L["mono"]((0, 0, 1)))]:
        Qs1 = _p(1)
        for s in range(1, 4):
            Qs = Qs1 * QX
            ok &= lap(Qs * G) == Qs1 * G * (2 * s * (2 * s + 2 * n + 1)) + Qs * lap(G)
            Qs1 = Qs
    # at 2s + n = -1 the coefficient is 2s(2s + 2n + 1) = -(n + 1) n, so r^{-1-n} G is harmonic iff Delta_S G = 0
    ok &= all((-(n + 1)) * ((-(n + 1)) + 2 * n + 1) == -(n + 1) * n for n in range(0, 6))
    GA.check("degree -1 extension: x.(grad^A) = (n+1)A, so grad^B is normal-dual; polar coefficient k(k+1)", ok)
    return ok


def check_no_nonzero_polynomial_tangent_field_has_zero_divergence_and_curl():
    _load(premise(SH_ID))
    ok = True
    mean = L["sphere_mean"]
    T = basic_tangent(2)
    D = [(div_s(b), curl_s(b)) for b in T]
    GV = [[mean(dot(a, b)) for b in T] for a in T]
    GD = [[mean(p[0] * q[0] + p[1] * q[1]) for q in D] for p in D]
    rv, rd = GA.mat_rank(GV), GA.mat_rank(GD)
    ok &= rv == rd == GA.mat_rank(GV + GD)
    ok &= len(T) == 30 and rv == 23
    GA.check("no nonzero polynomial tangent field (degree <= 2 data) has zero div_S and curl_S; rank 23", ok)
    return ok


def check_polynomial_tangent_fields_split_into_gradient_and_quarter_turned_gradient():
    _load(premise(SH_ID))
    ok = True
    top = 0
    for b in basic_tangent(2):
        dv, cv = div_s(b), curl_s(b)
        p, q = _p(0), _p(0)
        for l in range(1, 6):
            dl, cl = project_to_degree(dv, l), project_to_degree(cv, l)
            p = p + dl * F(-1, l * (l + 1))
            q = q + cl * F(-1, l * (l + 1))
            if dl != 0 or cl != 0:
                top = max(top, l)
        ok &= L["sphere_mean"](dv) == 0
        res = vsub(vsub(b, grad_s(p)), star(grad_s(q)))
        ok &= von_s(res)
    ok &= top == 3
    # the fields grad_S Y and *grad_S Y, l = 1, 2, 3, are independent: Gram of rank 2(3 + 5 + 7)
    fs = []
    for l in range(1, 4):
        for Y in L["HARM"][l]:
            fs.append(grad_s(Y))
            fs.append(star(grad_s(Y)))
    G = [[L["sphere_mean"](dot(a, b)) for b in fs] for a in fs]
    ok &= GA.mat_rank(G) == 30
    GA.check("polynomial tangent fields are grad_S p + *grad_S q with p, q harmonic sums to degree 3", ok)
    return ok


def check_orthonormal_sum_of_squares_is_constant_and_gradient_norm():
    _load(premise(SH_ID))
    ok = True
    mean = L["sphere_mean"]
    vg = L["vgrad"]
    for l in range(0, 5):
        B = L["HARM"][l]
        n = len(B)
        G = [[mean(a * b) for b in B] for a in B]
        Ginv = [GA.field_solve(G, [F(int(i == j)) for i in range(n)]) for j in range(n)]
        Ssum = _p(0)
        for i in range(n):
            for j in range(n):
                Ssum = Ssum + B[i] * B[j] * Ginv[j][i]
        ok &= on_s(Ssum - (2 * l + 1))
        for Y in B:
            gY = vg({(): Y})
            ok &= mean(dot(gY, gY)) == l * (2 * l + 1) * mean(Y * Y)
            ok &= all(L["laplacian"](c) == 0 for c in gY.values())       # d_i Y is harmonic of degree l - 1
    GA.check("sum of squares of an orthonormal basis of H_l is 2l + 1; mean |grad Y|^2 = l(2l+1) mean Y^2", ok)
    return ok


if __name__ == "__main__":
    import os
    import sys
    import tp_premise
    tp_premise.configure(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    for name, fn in list(globals().items()):
        if name.startswith("check_") and callable(fn):
            fn()
    print("failures:", GA.FAILURES)
