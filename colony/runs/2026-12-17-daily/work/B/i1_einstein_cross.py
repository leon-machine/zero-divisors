"""I1, attacker B: Einstein's cross term between a plane-fronted component and a wave of the two free
directions, by a route that does not use the stored second-order stress.

Route: the second-order part of the contracted curvature of the derived metric g = eta + h, computed from its
definition (connection coefficients, then their derivative and their product), on two plane waves; frame
components and Fractions only.  A derivative of a wave of momentum p is p times the wave times the unit; every
term of the contracted curvature has two derivatives, so the unit enters squared: overall factor -1 (kept).

Kinematics as in the day 2 script: k = e0 + e3, h_s(a) = (a.k) k at momentum k1 = q + lam k (q in the transverse
plane), wave eps in N_l at null l, outgoing p = l + k1.
"""
from fractions import Fraction as F
from itertools import product

ETA = [1, -1, -1, -1]
R4 = range(4)


def low(v):
    return [ETA[i] * v[i] for i in R4]


def dot(a, b):
    return sum(ETA[i] * a[i] * b[i] for i in R4)


def outer(a, b):
    """lower-index tensor a_mu b_nu from upper-index vectors"""
    al, bl = low(a), low(b)
    return [[al[i] * bl[j] for j in R4] for i in R4]


def tadd(*ts):
    return [[sum(t[i][j] for t in ts) for j in R4] for i in R4]


def tscal(c, t):
    return [[c * t[i][j] for j in R4] for i in R4]


def raise1(H):
    """H^rho_nu"""
    return [[ETA[r] * H[r][n] for n in R4] for r in R4]


def raise2(H):
    return [[ETA[r] * ETA[s] * H[r][s] for s in R4] for r in R4]


def dH(H, p):
    """S[s][m][n] = p_m H_sn + p_n H_sm - p_s H_mn  (p upper-index vector)"""
    pl = low(p)
    return [[[pl[m] * H[s][n] + pl[n] * H[s][m] - pl[s] * H[m][n] for n in R4] for m in R4] for s in R4]


def gamma1(H, p):
    S = dH(H, p)
    return [[[F(1, 2) * ETA[r] * S[r][m][n] for n in R4] for m in R4] for r in R4]


def gamma2(H1, p1, H2, p2):
    U1, U2 = raise2(H1), raise2(H2)
    S1, S2 = dH(H1, p1), dH(H2, p2)
    return [[[-F(1, 2) * sum(U1[r][s] * S2[s][m][n] + U2[r][s] * S1[s][m][n] for s in R4)
              for n in R4] for m in R4] for r in R4]


def ricci1(H, p):
    G = gamma1(H, p)
    pl = low(p)
    return [[-(sum(pl[r] * G[r][m][n] for r in R4) - pl[n] * sum(G[r][r][m] for r in R4))
             for n in R4] for m in R4]


def ricci2(H1, p1, H2, p2, keep_products=True, keep_second=True):
    """cross part of the contracted curvature, bilinear in the two waves, at momentum p1 + p2"""
    P = [p1[i] + p2[i] for i in R4]
    Pl = low(P)
    Ga, Gb = gamma1(H1, p1), gamma1(H2, p2)
    G2 = gamma2(H1, p1, H2, p2)
    ta = [sum(Ga[r][r][s] for r in R4) for s in R4]
    tb = [sum(Gb[r][r][s] for r in R4) for s in R4]
    out = [[F(0)] * 4 for _ in R4]
    for m, n in product(R4, R4):
        x = F(0)
        if keep_second:
            x += sum(Pl[r] * G2[r][m][n] for r in R4) - Pl[n] * sum(G2[r][r][m] for r in R4)
        if keep_products:
            x += sum(ta[s] * Gb[s][m][n] + tb[s] * Ga[s][m][n] for s in R4)
            x -= sum(Ga[r][n][s] * Gb[s][r][m] + Gb[r][n][s] * Ga[s][r][m] for r in R4 for s in R4)
        out[m][n] = -x
    return out


def pair_up(m_a, m_b, T, kind):
    """<eps', T> with eps' = n_plus or n_cross of (m_a, m_b), T lower-index"""
    if kind == 0:
        return sum((m_a[i] * m_a[j] - m_b[i] * m_b[j]) * T[i][j] for i in R4 for j in R4)
    return sum((m_a[i] * m_b[j] + m_b[i] * m_a[j]) * T[i][j] for i in R4 for j in R4)


def npol(m1, m2):
    return [tadd(outer(m1, m1), tscal(-1, outer(m2, m2))), tadd(outer(m1, m2), outer(m2, m1))]


def vadd(a, b, c=1):
    return [a[i] + c * b[i] for i in R4]


def disp(p, xi):
    return tadd(outer(p, xi), outer(xi, p))


K = [F(1), F(0), F(0), F(1)]
M1 = [F(0), F(1), F(0), F(0)]
M2 = [F(0), F(0), F(1), F(0)]


def kinematics(l, q):
    kl = dot(K, l)
    lam = -(dot(q, q) + 2 * dot(l, q)) / (2 * kl)
    k1 = vadd(q, K, lam)
    p = vadd(l, k1)
    assert dot(p, p) == 0 and dot(l, l) == 0 and dot(q, K) == 0
    return kl, lam, k1, p


def frames(l, p):
    """transverse frames at l and at p in the gauge m.k = 0 (the null rotation about k)"""
    ml = [vadd(m, K, -dot(m, l) / dot(K, l)) for m in (M1, M2)]
    mp = [vadd(m, K, -dot(m, p) / dot(K, p)) for m in (M1, M2)]
    for mm, mom in ((ml, l), (mp, p)):
        assert dot(mm[0], mom) == 0 and dot(mm[1], mom) == 0 and dot(mm[0], mm[1]) == 0
        assert dot(mm[0], mm[0]) == -1 and dot(mm[1], mm[1]) == -1 and dot(mm[0], K) == 0
    return ml, mp


def matrix(l, q, hs=None, ins=None, out_frame=None, **kw):
    kl, lam, k1, p = kinematics(l, q)
    ml, mp = frames(l, p)
    hs = hs or outer(K, K)
    ins = ins or npol(*ml)
    mp = out_frame or mp
    return [[pair_up(mp[0], mp[1], ricci2(hs, k1, e, l, **kw), kind) for e in ins] for kind in (0, 1)], kl, lam, k1, p


if __name__ == "__main__":
    CASES = [((1, 0, 0, -1), (0, 1, 0, 0)), ((1, 0, 0, -1), (0, 0, 1, 0)), ((2, 0, 0, -2), (0, 1, 1, 0)),
             ((1, 0, 0, -1), (0, 2, 1, 0)), ((3, 0, 0, -3), (0, 1, -2, 0)), ((1, 0, 0, -1), (0, 3, 4, 0)),
             ((F(5, 2), 2, 0, F(-3, 2)), (0, 1, 3, 0)), ((F(13, 2), 2, 6, F(-3, 2)), (0, -2, 5, 0)),
             ((F(25, 6), 0, 4, F(-7, 6)), (0, 7, F(1, 3), 0))]
    print("== 1. Einstein cross term, gauge m.k = 0: matrix / (k.l)^2, and the linear term for comparison")
    for l, q in CASES:
        l = [F(x) for x in l]; q = [F(x) for x in q]
        M, kl, lam, k1, p = matrix(l, q)
        print(" l", [str(x) for x in l], "q", [str(x) for x in q[1:3]], "lam", lam,
              " M/(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in M])
    # linear normalisation: Ricci1 of a wave of N_p at an off-shell momentum p' is (1/2) Q(p') eps
    pp = [F(3), F(1), F(2), F(1)]
    e = npol(M1, M2)[0]
    R1 = ricci1(e, pp)
    print(" linear part on a transverse trace-free map at momentum of square", dot(pp, pp), ": <n+, R1> =",
          pair_up(M1, M2, R1, 0), "(expect Q(p) = ", dot(pp, pp), " times <n+,n+>/2 = 1)")

    print("== 2. first-order gauge freedom")
    l = [F(5, 2), F(2), F(0), F(-3, 2)]; q = [F(0), F(1), F(3), F(0)]
    kl, lam, k1, p = kinematics(l, q)
    ml, mp = frames(l, p)
    M0, *_ = matrix(l, q)
    xi = [F(2), F(-1), F(3), F(5)]
    # (a) displacement of the plane-fronted component
    Ma, *_ = matrix(l, q, hs=tadd(outer(K, K), disp(k1, xi)))
    print(" (a) h_s + Delta_{k1}[xi]: change", [[str(Ma[i][j] - M0[i][j]) for j in (0, 1)] for i in (0, 1)])
    # (b) displacement of the incoming wave
    Mb, *_ = matrix(l, q, ins=[tadd(e, disp(l, xi)) for e in npol(*ml)])
    d = [[Mb[i][j] - M0[i][j] for j in (0, 1)] for i in (0, 1)]
    print(" (b) eps + Delta_l[xi]: change", [[str(x) for x in r] for r in d], " Q(q) =", dot(q, q),
          " change/Q(q):", [[str(x / dot(q, q)) for x in r] for r in d])
    # (c) another transverse frame at p (m' + c p): the outgoing directions change by a displacement
    mp2 = [vadd(mp[0], p, F(3, 7)), vadd(mp[1], p, F(-2, 5))]
    Mc, *_ = matrix(l, q, out_frame=mp2)
    d = [[Mc[i][j] - M0[i][j] for j in (0, 1)] for i in (0, 1)]
    print(" (c) outgoing frame m' + c p: change", [[str(x) for x in r] for r in d],
          " change/Q(q):", [[str(x / dot(q, q)) for x in r] for r in d])
    # (d) another transverse frame at l (m + c l)
    ml2 = [vadd(ml[0], l, F(1, 3)), vadd(ml[1], l, F(-4, 3))]
    Md, *_ = matrix(l, q, ins=npol(*ml2))
    d = [[Md[i][j] - M0[i][j] for j in (0, 1)] for i in (0, 1)]
    print(" (d) incoming frame m + c l: change", [[str(x) for x in r] for r in d],
          " change/Q(q):", [[str(x / dot(q, q)) for x in r] for r in d])

    print("== 3. controls: the method must be able to fail")
    for kw in ({"keep_products": False}, {"keep_second": False}):
        Mx, kl, *_ = matrix(l, q, **kw)
        print(" ", kw, " M/(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in Mx])

    print("== 4. off shell: transverse block of the cross term for eps(k) = 0, any lam (front function), any q")
    for lamx in (F(0), F(1), F(-7, 3), F(11, 5)):
        k1 = vadd(q, K, lamx)
        lx = [F(2), F(1), F(-1), F(1, 2)]        # not null: the wave off shell too
        mlx = [vadd(m, K, -dot(m, lx) / dot(K, lx)) for m in (M1, M2)]
        for e_i, e in enumerate(npol(*mlx)):
            R = ricci2(outer(K, K), k1, e, lx)
            blk = [[sum(a[i] * b[j] * R[i][j] for i in R4 for j in R4) for b in (M1, M2)] for a in (M1, M2)]
            eb = [[sum(a[i] * b[j] * ETA[i] * ETA[j] * e[i][j] for i in R4 for j in R4) for b in (M1, M2)] for a in (M1, M2)]
            klx = dot(K, lx)
            print("  lam", lamx, "pol", e_i, " block/(kl)^2:", [[str(x / klx ** 2) for x in r] for r in blk],
                  " eps block:", [[str(x) for x in r] for r in eb])
