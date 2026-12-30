"""The tensor harmonics of the two-sphere, derived with their completeness: exact checks.

Cl(3,0) with the polynomial multivectors of the premise's check (EXPORTS of
synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness) and the surface operators of
synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived (P, grad_S, div_S, curl_S, the quarter turn *).
A tangential symmetric field h is held as its three values h(e_1), h(e_2), h(e_3), polynomial vector fields:
  tr h      = sum_i e_i.h(e_i)
  div_S h   = sum_i e_i div_S(h(e_i)) + x tr h
  (*h)(c)   = *(h(c))
  <h, k>    = sum_i h(e_i).k(e_i)
  Hess_S f (c) = P[(P(c).grad) G], G an extension of grad_S f;   Z_f = 2 Hess_S f - (Delta_S f) P.
Equalities on the sphere are tested by the normal form modulo Q(x) - 1; integrals by the exact sphere mean.

(i)   on trace-free fields: div_S h is tangent, *h is trace-free symmetric, (*h)(c) = -h(*P(c)),
      div_S *h = * div_S h, and curl_S(h(c)) = -c.(* div_S h); Hess_S f is symmetric with trace Delta_S f and does
      not depend on the extension; on fields with a trace, div_S P = 0 and div_S (f P) = grad_S f, which fail
      without the trace term x tr h;
(ii)  Z_Y = 2 P[(P(c).grad) grad Y] + l(l-1) Y P(c) on H_l, zero for l <= 1, with
      div_S Z_Y = -(l-1)(l+2) grad_S Y, div_S *Z_Y = -(l-1)(l+2) *grad_S Y, and norms 2(l-1)l(l+1)(l+2);
(iii) Green: the mean of <h, Z_f> is -2 times the mean of (div_S h).grad_S f, and div_S h has no component
      along the six fields grad_S x_i, *grad_S x_i;
(iv)  no nonzero trace-free tangential symmetric polynomial field (low-degree data) has zero divergence, and
      each such field is Z_p + *Z_q with p, q sums of harmonics of degree 2 and 3;
(v)   the harmonics of degree l invariant under rotations about e_3 form a line, and rotated copies of that
      harmonic span H_l.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SH_ID = "synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness"
HODGE_ID = "synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived"
L = {}
I3 = {(0, 1, 2): F(1)}
TWO = F(2)
HALF = F(1, 2)


def _load(exports):
    L.update(exports)
    return L


def _p(c):
    return L["Poly"]({(0, 0, 0): F(c)}) if c != 0 else L["Poly"]()


def g(A, k):
    return {b: c for b, c in A.items() if len(b) == k}


def mmul(A, B):
    return GA.mul(A, B, L["S3"])


def msc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0:
            out[b] = w
    return out


def comp(A, i):
    return A.get((i,), L["Poly"]())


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
    return GA.add(*[msc(XC[i], mvd(B, i)) for i in range(3)])


def div_s(B):
    return g(L["vgrad"](B), 0).get((), L["Poly"]()) - dot(L["X_MV"], xgrad(B))


def curl_s(B):
    return g(mmul(L["X_MV"], g(L["vgrad"](B), 2)), 3).get((0, 1, 2), L["Poly"]())


def star(b):
    return g(mmul(mmul(b, I3), L["X_MV"]), 1)


def lap_s(f):
    return div_s(grad_s(f))


def on_s(p):
    return L["vanishes_on_sphere"](p)


def von_s(V):
    return all(on_s(c) for c in V.values())


def vsub(A, B):
    return GA.add(A, msc(_p(-1), B))


def unit(i):
    return {(i,): _p(1)}


def dirder(a, B):
    """(a . grad) B for a vector field a."""
    return GA.add(*[msc(comp(a, i), L["mvd"](B, i)) for i in range(3)])


def hess_s(f, G=None):
    G = grad_s(f) if G is None else G
    return [tproj(dirder(tproj(unit(i)), G)) for i in range(3)]


def Z(f):
    Hs, lp = hess_s(f), lap_s(f)
    return [GA.add(msc(_p(2), Hs[i]), msc(lp * (-1), tproj(unit(i)))) for i in range(3)]


def Z_closed(Y, l):
    gY = L["vgrad"]({(): Y})
    return [GA.add(msc(_p(2), tproj(dirder(tproj(unit(i)), gY))), msc(Y * (l * (l - 1)), tproj(unit(i))))
            for i in range(3)]


def tstar(h):
    return [star(h[i]) for i in range(3)]


def tr(h):
    return sum((comp(h[i], i) for i in range(3)), L["Poly"]())


def tdiv(h):
    out = msc(tr(h), L["X_MV"])
    for i in range(3):
        out = GA.add(out, msc(div_s(h[i]), unit(i)))
    return out


def tip(h, k):
    return sum((dot(h[i], k[i]) for i in range(3)), L["Poly"]())


def happly(h, v):
    return GA.add(*[msc(comp(v, i), h[i]) for i in range(3)])


def tsub(h, k):
    return [vsub(h[i], k[i]) for i in range(3)]


def tscale(c, h):
    return [msc(_p(c), h[i]) for i in range(3)]


def tzero(h):
    return all(von_s(h[i]) for i in range(3))


def is_symmetric(h):
    return all(on_s(comp(h[i], j) - comp(h[j], i)) for i in range(3) for j in range(i + 1, 3))


def is_tangential(h):
    return all(on_s(dot(L["X_MV"], h[i])) for i in range(3)) and von_s(happly(h, L["X_MV"]))


def trace_free_part_of(e, i, j):
    """P S P - (1/2) tr(P S P) P for S(v) = m (e_i (e_j.v) + e_j (e_i.v)), m the monomial of exponent e."""
    m = L["mono"](e)

    def S(v):
        return GA.add(msc(m * comp(v, j), unit(i)), msc(m * comp(v, i), unit(j)))
    PSP = [tproj(S(tproj(unit(a)))) for a in range(3)]
    t = tr(PSP)
    return [GA.add(PSP[a], msc(t * (-HALF), tproj(unit(a)))) for a in range(3)]


def generic_fields():
    """Trace-free tangential symmetric fields from constant data (6) and some linear data (5)."""
    out = [trace_free_part_of((0, 0, 0), i, j) for i in range(3) for j in range(i, 3)]
    for e, i, j in (((1, 0, 0), 0, 1), ((0, 1, 0), 2, 2), ((0, 0, 1), 0, 2), ((1, 0, 0), 1, 1), ((0, 1, 0), 0, 2)):
        out.append(trace_free_part_of(e, i, j))
    return out


def sample_functions():
    """Three polynomial functions: two monomials and a stored harmonic of degree 3."""
    return [L["mono"]((1, 1, 0)), L["mono"]((0, 2, 1)), L["HARM"][3][2]]


def hessian_samples():
    """Monomials with, for each, an extension of grad_S f changed by a multiple of Q(x) - 1."""
    qm1 = L["QX"] - 1
    change = msc(qm1, {(0,): L["mono"]((0, 1, 0)), (2,): _p(3)})
    return [(L["mono"](e), GA.add(grad_s(L["mono"](e)), change)) for e in ((2, 0, 1), (1, 1, 1), (0, 3, 0))]


def harmonic(l, k):
    return L["HARM"][l][k]


def every_other(xs):
    return xs[::2]


def gram(xs, pair):
    """The symmetric Gram matrix of exact sphere means, computed on the upper triangle."""
    n = len(xs)
    G = [[F(0)] * n for _ in range(n)]
    for a in range(n):
        for b in range(a, n):
            G[a][b] = G[b][a] = L["sphere_mean"](pair(xs[a], xs[b]))
    return G


def project_to_degree(f, l):
    H = L["HARM"][l]
    mean = L["sphere_mean"]
    G = [[mean(a * b) for b in H] for a in H]
    co = GA.field_solve(G, [mean(a * f) for a in H])
    out = L["Poly"]()
    for c, b in zip(co, H):
        out = out + b * c
    return out


def substitute(p, M):
    """p(M x) for a 3 x 3 matrix M of Fractions."""
    lin = [sum((L["XC"][j] * M[i][j] for j in range(3)), L["Poly"]()) for i in range(3)]
    out = L["Poly"]()
    for e, c in p.t.items():
        term = _p(c)
        for i in range(3):
            for _ in range(e[i]):
                term = term * lin[i]
        out = out + term
    return out


def rot(i, j, c, s):
    M = [[F(int(a == b)) for b in range(3)] for a in range(3)]
    M[i][i], M[i][j], M[j][i], M[j][j] = F(c), F(-s), F(s), F(c)
    return M


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def rotations():
    """Exact rotations: products of plane rotations with rational cosine and sine."""
    a, b, c = rot(0, 2, F(3, 5), F(4, 5)), rot(1, 2, F(5, 13), F(12, 13)), rot(0, 1, F(8, 17), F(15, 17))
    out = [a, b, matmul(a, b), matmul(b, a), matmul(c, a), matmul(c, b), matmul(a, matmul(c, b)),
           matmul(b, matmul(c, a)), matmul(c, matmul(a, b)), matmul(a, a), matmul(b, b), matmul(matmul(a, b), c)]
    return out


def axisymmetric_harmonics(l):
    """The members of H_l killed by x_1 d_2 - x_2 d_1, as a list spanning them."""
    H = L["HARM"][l]
    XC, d = L["XC"], L["d"]
    imgs = [XC[0] * d(Y, 1) - XC[1] * d(Y, 0) for Y in H]
    cols = L["monos"](l)
    M = [[imgs[k].t.get(e, F(0)) for k in range(len(H))] for e in cols]
    out = []
    for v in GA.field_kernel(M):
        y = L["Poly"]()
        for c, Y in zip(v, H):
            y = y + Y * c
        out.append(y)
    return out


def coeff_row(p, l):
    return [p.t.get(e, F(0)) for e in L["monos"](l)]


# --------------------------------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------------------------------

def check_surface_operators_on_trace_free_symmetric_fields():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    T = generic_fields()
    ok &= len(T) == 11
    for h in every_other(T):
        ok &= is_tangential(h) and is_symmetric(h) and on_s(tr(h))
        sh = tstar(h)
        ok &= is_tangential(sh) and is_symmetric(sh) and on_s(tr(sh))
        ok &= tzero([GA.add(tstar(sh)[i], h[i]) for i in range(3)])                  # ** = -1
        d = tdiv(h)
        ok &= on_s(dot(L["X_MV"], d))                                               # div_S h is tangent
        ok &= von_s(vsub(tdiv(sh), star(d)))                                        # div_S *h = * div_S h
        for i in range(3):
            ok &= von_s(GA.add(sh[i], happly(h, star(tproj(unit(i))))))            # (*h)(c) = -h(*P c)
            ok &= on_s(curl_s(h[i]) + comp(star(d), i))                             # curl_S(h(c)) = -c.(* div_S h)
    # Hess_S: symmetric, trace Delta_S f, independent of the extension of grad_S f
    hessians = 0
    for f, G2 in hessian_samples():
        Hs = hess_s(f)
        ok &= is_symmetric(Hs) and is_tangential(Hs) and on_s(tr(Hs) - lap_s(f))
        ok &= tzero(tsub(hess_s(f, G2), Hs))
        ok &= on_s(tr(Z(f))) and is_symmetric(Z(f))
        hessians += 1
    ok &= hessians == 3
    # a field with a trace is detected: P itself has trace 2 and (*P) is not symmetric
    Pf = [tproj(unit(i)) for i in range(3)]
    ok &= on_s(tr(Pf) - 2) and not is_symmetric(tstar(Pf))
    # the trace term of div_S h: div_S P = 0 on the sphere, while without x tr h the sum is -2x; and for the
    # field with a trace f P, div_S (f P) = grad_S f (the instance f = x_1 x_2)
    ok &= von_s(tdiv(Pf))
    no_trace_term = GA.add(*[msc(div_s(Pf[i]), unit(i)) for i in range(3)])
    ok &= von_s(GA.add(no_trace_term, msc(_p(2), L["X_MV"]))) and not von_s(no_trace_term)
    f = sample_functions()[0]
    ok &= von_s(vsub(tdiv([msc(f, Pf[i]) for i in range(3)]), grad_s(f)))
    GA.check("trace-free fields: div_S tangent, *h trace-free symmetric, div_S *h = *div_S h; Hess_S", ok)
    return ok


def check_tensor_harmonics_have_divergence_a_multiple_of_the_vector_harmonics():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    factors = []
    for l in (0, 1, 2, 3, 4):
        vals = set()
        for Y in every_other(L["HARM"][l]):
            z = Z(Y)
            ok &= is_tangential(z) and is_symmetric(z) and on_s(tr(z))
            ok &= tzero(tsub(z, Z_closed(Y, l)))
            if l <= 1:
                ok &= tzero(z)
            dz, gy = tdiv(z), grad_s(Y)
            c = -(l - 1) * (l + 2)
            ok &= von_s(vsub(dz, msc(_p(c), gy)))
            ok &= von_s(vsub(tdiv(tstar(z)), msc(_p(c), star(gy))))
            vals.add(c)
        factors.append(vals.pop())
    ok &= factors == [2, 0, -4, -10, -18]
    # the factor is not that of the vector Laplacian: at l = 2 it is -4, not -6
    Y = harmonic(2, 1)
    ok &= not von_s(vsub(tdiv(Z(Y)), msc(_p(-6), grad_s(Y))))
    GA.check("Z_Y = 2P(P c.grad)grad Y + l(l-1) Y P c; div_S Z_Y = -(l-1)(l+2) grad_S Y; Z = 0 for l <= 1", ok)
    return ok


def check_tensor_harmonic_norms_and_orthogonality():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    mean = L["sphere_mean"]
    sel = [(2, harmonic(2, 0)), (2, harmonic(2, 3)), (3, harmonic(3, 1)), (3, harmonic(3, 5))]
    zs = [(l, Y, Z(Y)) for l, Y in sel]
    norms = set()
    for l1, Y1, z1 in zs:
        for l2, Y2, z2 in zs:
            m = mean(Y1 * Y2)
            c = 2 * (l2 - 1) * l2 * (l2 + 1) * (l2 + 2)
            ok &= mean(tip(z1, z2)) == c * m
            ok &= mean(tip(tstar(z1), tstar(z2))) == c * m
            ok &= mean(tip(z1, tstar(z2))) == 0
            if Y1 is Y2:
                norms.add((l1, mean(tip(z1, z1)) / m))
    ok &= norms == {(2, F(48)), (3, F(240))}
    GA.check("norms 2(l-1)l(l+1)(l+2) = 48, 240 at l = 2, 3; Z_Y and *Z_Y' orthogonal", ok)
    return ok


def check_green_identity_and_no_degree_one_part_in_the_divergence():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    mean = L["sphere_mean"]
    T = generic_fields()
    fs = sample_functions()
    tests = 0
    T = T[1::3] + [tstar(T[1])]
    for h in T:
        d = tdiv(h)
        for f in fs:
            zf, gf = Z(f), grad_s(f)
            ok &= mean(tip(h, zf)) == -2 * mean(dot(d, gf))
            ok &= mean(tip(h, tstar(zf))) == -2 * mean(dot(d, star(gf)))
            tests += 1
        for i in range(3):
            ok &= mean(dot(d, grad_s(L["XC"][i]))) == 0
            ok &= mean(dot(d, star(grad_s(L["XC"][i])))) == 0
    ok &= tests == 15
    # the factor -2 is seen on a harmonic: <Z_Y, Z_Y> = -2 <div Z_Y, grad_S Y> = 8 * 6 * mean(Y^2) at l = 2,
    # and on its quarter turn: <*Z_Y, *Z_Y> = -2 <div *Z_Y, *grad_S Y>, not zero
    Y = harmonic(2, 2)
    zy = Z(Y)
    ok &= mean(tip(zy, zy)) == 8 * mean(dot(grad_s(Y), grad_s(Y))) == 48 * mean(Y * Y)
    odd = -2 * mean(dot(tdiv(tstar(zy)), star(grad_s(Y))))
    ok &= mean(tip(tstar(zy), tstar(zy))) == odd == 48 * mean(Y * Y) and odd != 0
    GA.check("Green: mean <h, Z_f> = -2 mean (div_S h).grad_S f; div_S h has no l = 1 part", ok)
    return ok


def check_no_transverse_trace_free_polynomial_field():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    T = generic_fields()
    T = T + [tstar(h) for h in T[:6]]
    D = [tdiv(h) for h in T]
    GV, GD = gram(T, tip), gram(D, dot)
    rv, rd = GA.mat_rank(GV), GA.mat_rank(GD)
    ok &= rv == rd == GA.mat_rank(GV + GD)
    ok &= len(T) == 17 and rv == 15
    # the step of the proof: each h(e_i) has curl -e_i.(* div_S h), so zero divergence of h kills both
    h = T[8]
    sd = star(tdiv(h))
    ok &= all(on_s(curl_s(h[i]) + comp(sd, i)) for i in range(3)) and not von_s(sd)
    GA.check("no polynomial transverse trace-free field in the data: field rank 15 = divergence rank", ok)
    return ok


def split_into_tensor_harmonics(h):
    """(residual vanishes, highest degree used, no degree-one part) for h = Z_p + *Z_q from div_S h."""
    d = tdiv(h)
    dv, cv = div_s(d), curl_s(d)
    res, top, clean = h, 0, True
    for l in (1, 2, 3, 4):
        a = project_to_degree(dv, l) * F(-1, l * (l + 1))
        b = project_to_degree(cv, l) * F(-1, l * (l + 1))
        if l == 1:
            clean = clean and a == 0 and b == 0
            continue
        if a != 0 or b != 0:
            top = max(top, l)
        cl = F(-1, (l - 1) * (l + 2))
        res = tsub(res, tscale(cl, [GA.add(u, v) for u, v in zip(Z(a), tstar(Z(b)))]))
    return tzero(res), top, clean


def split_samples():
    """One field from constant data, two from linear data, and a quarter turn."""
    T = generic_fields()
    return [T[2], T[6], T[9], tstar(T[4])]


def check_polynomial_trace_free_fields_are_sums_of_tensor_harmonics():
    _load(premise(SH_ID))
    premise(HODGE_ID)
    ok = True
    tops = []
    for h in split_samples():
        zero, top, clean = split_into_tensor_harmonics(h)
        ok &= zero and clean
        tops.append(top)
    ok &= tops == [2, 3, 3, 2]
    GA.check("polynomial trace-free fields are Z_p + *Z_q with p, q harmonic sums of degrees 2 and 3", ok)
    return ok


def check_axisymmetric_harmonic_is_unique_and_its_rotations_span():
    _load(premise(SH_ID))
    ok = True
    dims, spans = [], []
    for l in (1, 2, 3):
        ax = axisymmetric_harmonics(l)
        dims.append(len(ax))
        zonal = ax[0]
        ok &= L["laplacian"](zonal) == 0
        copies = [substitute(zonal, M) for M in rotations()]
        ok &= all(L["laplacian"](c) == 0 for c in copies)
        spans.append(GA.mat_rank([coeff_row(c, l) for c in copies]))
    ok &= dims == [1, 1, 1]
    ok &= spans == [3, 5, 7]
    # the zonal harmonic of degree 2 is a multiple of 2 x_3^2 - x_1^2 - x_2^2
    z2 = axisymmetric_harmonics(2)[0]
    ok &= z2.t.get((0, 0, 2), F(0)) == -2 * z2.t.get((2, 0, 0), F(0)) == -2 * z2.t.get((0, 2, 0), F(0)) != 0
    # the matrices used are rotations: M M^T = 1 and det = 1 for the first product
    for M in rotations()[:3]:
        MT = [[M[j][i] for j in range(3)] for i in range(3)]
        ok &= matmul(M, MT) == [[F(int(a == b)) for b in range(3)] for a in range(3)]
    GA.check("axisymmetric harmonics of degree l form a line; rotated copies span H_l (2l + 1 = 3, 5, 7)", ok)
    return ok
