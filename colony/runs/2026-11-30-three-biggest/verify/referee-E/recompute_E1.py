"""Referee E, independent recomputation for
synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models.

Own route: index components (signature +,-,-,-) in exact Fractions, no GA.py and no helper of the entity's check.
Overall signs and factors of the linearised curvature are irrelevant to every statement tested (Theta is quadratic
in the curvature; solvability of G_p[q] = Theta is unchanged by scaling G_p), so only index structure matters.

Model D: (a) build Theta_ab = p^c p^d P_{c a d b}, P = R1.R2 + R2.R1 (composition on bivectors), from the
linearised Riemann tensor of two exponential waves; (b) generate by machine ALL symmetric maps bilinear in
eps1, eps2 and of degree four in k1, k2 that products of vectors, maps and scalars formed from k1, k2, eps1, eps2,
eta give (not the entity's hand list); (c) rank test on fresh data, including polarisations with a displacement
part Delta_k[w], w.k = 0 (still eps(k) = 0, tr eps = 0), which the entity's samples do not use.
Model A: exchange, static ratio, and the sign of the scalar residue.
Model C: kernels at a different mu.
"""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
import sys

ETA = [1, -1, -1, -1]
R4 = range(4)


def low(v):
    return [ETA[i] * v[i] for i in R4]


def dot(a, b):
    return sum(ETA[i] * a[i] * b[i] for i in R4)


# a symmetric map is held by its covariant components M[a][b] (indices down)
def outer(x, y):
    xl, yl = low(x), low(y)
    return [[xl[a] * yl[b] + yl[a] * xl[b] for b in R4] for a in R4]


def dyad(x):
    xl = low(x)
    return [[xl[a] * xl[b] for b in R4] for a in R4]


ETAM = [[F(ETA[a]) if a == b else F(0) for b in R4] for a in R4]


def madd(*terms):
    out = [[F(0)] * 4 for _ in R4]
    for c, M in terms:
        for a in R4:
            for b in R4:
                out[a][b] += c * M[a][b]
    return out


def act(M, v):
    """the vector M(v): components up, (M v)^b = eta^{bb} M_{ab} v^a."""
    return [ETA[b] * sum(M[a][b] * v[a] for a in R4) for b in R4]


def compose_sym(A, B):
    """the symmetric part of A o B, as covariant components: (AB)_{ab} = A_{ac} eta^{cc} B_{cb}."""
    AB = [[sum(A[a][c] * ETA[c] * B[c][b] for c in R4) for b in R4] for a in R4]
    return [[AB[a][b] + AB[b][a] for b in R4] for a in R4]


def tr(M):
    return sum(ETA[a] * M[a][a] for a in R4)


def pair(A, B):
    return sum(ETA[a] * ETA[b] * A[a][b] * B[a][b] for a in R4 for b in R4)


def riemann(h, k):
    """linearised Riemann R_{abcd} of h_{ab} e^{k.x}: 1/2 (k_b k_c h_ad + k_a k_d h_bc - k_a k_c h_bd - k_b k_d h_ac)."""
    kl = low(k)
    return [[[[F(1, 2) * (kl[b] * kl[c] * h[a][d] + kl[a] * kl[d] * h[b][c] - kl[a] * kl[c] * h[b][d]
                          - kl[b] * kl[d] * h[a][c]) for d in R4] for c in R4] for b in R4] for a in R4]


def einstein(h, p):
    """linearised Einstein tensor of h e^{p.x} (index down), from the Riemann tensor by contraction."""
    R = riemann(h, p)
    ric = [[sum(ETA[c] * R[c][a][c][b] for c in R4) for b in R4] for a in R4]
    sc = sum(ETA[a] * ric[a][a] for a in R4)
    return [[ric[a][b] - F(1, 2) * ETAM[a][b] * sc for b in R4] for a in R4]


def compose_riem(R1, R2):
    """(R1 o R2)_{ab cd} = 1/2 R1_{ab}^{ef} R2_{ef cd}."""
    out = [[[[F(0)] * 4 for _ in R4] for _ in R4] for _ in R4]
    for a, b, c, d in product(R4, R4, R4, R4):
        s = F(0)
        for e in R4:
            for f in R4:
                if e != f:
                    s += ETA[e] * ETA[f] * R1[a][b][e][f] * R2[e][f][c][d]
        out[a][b][c][d] = s / 2
    return out


def theta(k1, e1, k2, e2):
    p = [k1[i] + k2[i] for i in R4]
    R1, R2 = riemann(e1, k1), riemann(e2, k2)
    A, B = compose_riem(R1, R2), compose_riem(R2, R1)
    pu = p  # components up
    Th = [[sum(pu[c] * pu[d] * (A[c][a][d][b] + B[c][a][d][b]) for c in R4 for d in R4) for b in R4] for a in R4]
    return Th, p


# ----------------------------------------------------------------------------------------------- the generated list
def generated_fields(k1, e1, k2, e2):
    """every product (scalar monomial) x (map) of eps-degree (1,1) and momentum degree 4, by machine."""
    vecs = {}  # name -> (vector, deg eps1, deg eps2, deg k)
    base = {"k1": (k1, 0, 0, 1), "k2": (k2, 0, 0, 1)}
    vecs.update(base)
    for _ in range(2):
        for name, (v, d1, d2, dk) in list(vecs.items()):
            for en, E, i1, i2 in (("e1", e1, 1, 0), ("e2", e2, 0, 1)):
                if d1 + i1 <= 1 and d2 + i2 <= 1:
                    w = act(E, v)
                    vecs[en + "(" + name + ")"] = (w, d1 + i1, d2 + i2, dk)
    vl = list(vecs.items())
    scal = []  # (value, d1, d2, dk)
    for (n1, (x, a1, a2, ak)), (n2, (y, b1, b2, bk)) in combinations_with_replacement(vl, 2):
        if a1 + b1 <= 1 and a2 + b2 <= 1:
            val = dot(x, y)
            if True:
                scal.append((val, a1 + b1, a2 + b2, ak + bk))
    scal.append((pair(e1, e2), 1, 1, 0))
    maps = [(ETAM, 0, 0, 0), (e1, 1, 0, 0), (e2, 0, 1, 0), (compose_sym(e1, e2), 1, 1, 0)]
    for (n1, (x, a1, a2, ak)), (n2, (y, b1, b2, bk)) in combinations_with_replacement(vl, 2):
        if a1 + b1 <= 1 and a2 + b2 <= 1:
            maps.append((outer(x, y), a1 + b1, a2 + b2, ak + bk))
    # scalar monomials of up to three factors
    monos = [(F(1), 0, 0, 0)]
    for r in (1, 2, 3):
        for combo in combinations_with_replacement(range(len(scal)), r):
            v, d1, d2, dk = F(1), 0, 0, 0
            for j in combo:
                v *= scal[j][0]
                d1 += scal[j][1]
                d2 += scal[j][2]
                dk += scal[j][3]
            if d1 <= 1 and d2 <= 1 and dk <= 4:
                monos.append((v, d1, d2, dk, combo))
    out = []
    keys = []
    for mi, (M, m1, m2, mk) in enumerate(maps):
        for mono in monos:
            v, d1, d2, dk = mono[:4]
            if m1 + d1 == 1 and m2 + d2 == 1 and mk + dk == 4:
                out.append([[v * M[a][b] for b in R4] for a in R4])
                keys.append((mi, mono[4] if len(mono) > 4 else ()))
    return out, keys


def rank(rows):
    rows = [list(r) for r in rows]
    rk, col = 0, 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][col]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / pv
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def tt_data(k, a, coef, wcoef):
    """for null k = (k0, kv): m1 = (0, a) with a.kv = 0, m2 = (0, kv x a); eps = c1 (Q(m2) m1m1 - Q(m1) m2m2)
    + c2 (m1m2 + m2m1) + Delta_k[w], w = w1 m1 + w2 m2 + w3 k (w.k = 0)."""
    kv = k[1:]
    assert sum(x * y for x, y in zip(a, kv)) == 0
    m1 = [F(0)] + [F(x) for x in a]
    m2 = [F(0)] + [F(x) for x in cross(kv, a)]
    assert dot(m1, k) == 0 and dot(m2, k) == 0 and dot(m1, m2) == 0
    c1, c2 = coef
    eps = madd((c1 * dot(m2, m2), dyad(m1)), (-c1 * dot(m1, m1), dyad(m2)), (c2, outer(m1, m2)))
    w = [wcoef[0] * m1[i] + wcoef[1] * m2[i] + wcoef[2] * k[i] for i in R4]
    eps = madd((F(1), eps), (F(1), outer(k, w)))
    assert all(x == 0 for x in act(eps, k)) and tr(eps) == 0
    return eps


NULLS = [((3, 2, 2, 1), (1, -1, 0)), ((7, 2, 3, 6), (3, -2, 0)), ((9, 4, 4, 7), (1, -1, 0)),
         ((9, 1, 4, 8), (4, -1, 0)), ((15, 2, 5, 14), (5, -2, 0)), ((11, -6, 2, 9), (1, 3, 0)),
         ((3, -1, 2, -2), (2, 1, 0))]
COEFS = [(1, 0), (0, 1), (2, -3), (F(1, 2), 1), (-1, 4)]
WS = [(0, 0, 0), (1, 2, 3), (-2, 0, 1), (0, F(1, 3), 0)]


def samples(n, with_w):
    out, idx = [], 0
    for i in range(len(NULLS)):
        for j in range(len(NULLS)):
            if i == j:
                continue
            k1 = [F(x) for x in NULLS[i][0]]
            k2 = [F(x) for x in NULLS[j][0]]
            w1 = WS[idx % 4] if with_w else (0, 0, 0)
            w2 = WS[(idx + 1) % 4] if with_w else (0, 0, 0)
            e1 = tt_data(k1, NULLS[i][1], COEFS[idx % 5], w1)
            e2 = tt_data(k2, NULLS[j][1], COEFS[(idx + 2) % 5], w2)
            idx += 1
            out.append((k1, e1, k2, e2))
    return out[:n]


def flat(M):
    return [M[a][b] for a in R4 for b in R4]


def model_d(n, with_w):
    rows, aug = [], []
    sizes = set()
    nonzero = 0
    for (k1, e1, k2, e2) in samples(n, with_w):
        assert all(x == 0 for x in flat(einstein(e1, k1))) and all(x == 0 for x in flat(einstein(e2, k2)))
        Th, p = theta(k1, e1, k2, e2)
        assert dot(p, p) != 0
        # symmetric and conserved
        assert all(Th[a][b] == Th[b][a] for a in R4 for b in R4)
        assert all(x == 0 for x in act(Th, p))
        nonzero += 1 if any(flat(Th)) else 0
        qs, keys = generated_fields(k1, e1, k2, e2)
        sizes.add(len(qs))
        Gs = [flat(einstein(q, p)) for q in qs]
        T = flat(Th)
        for r in range(16):
            rows.append([G[r] for G in Gs])
            aug.append([G[r] for G in Gs] + [T[r]])
    return rank(rows), rank(aug), sizes, nonzero


def model_d_control(n):
    """control: target = G_p[q] for q a fixed combination of generated fields: must be solvable."""
    rows, aug = [], []
    for (k1, e1, k2, e2) in samples(n, True):
        p = [k1[i] + k2[i] for i in R4]
        qs, _ = generated_fields(k1, e1, k2, e2)
        target = flat(einstein(madd((F(3), qs[5]), (F(-2), qs[17]), (F(1), qs[-1])), p))
        Gs = [flat(einstein(q, p)) for q in qs]
        for r in range(16):
            rows.append([G[r] for G in Gs])
            aug.append([G[r] for G in Gs] + [target[r]])
    return rank(rows), rank(aug)


def model_a():
    """S_beta = T + beta/3 tr T (eta - p p/Q(p)); field h = 2(S - 1/2 eta tr S)/Q(p) (8 pi G = 1, up to sign);
    exchange X = 1/2 <T1, h[S_beta(T2)]>."""
    p = [F(2), F(1), F(-1), F(3)]          # Q(p) = 4 - 11 = -7, spacelike
    Qp = dot(p, p)
    P = madd((F(1), ETAM), (-1 / Qp, dyad(p)))   # projector, covariant components eta_ab - p_a p_b/Q

    def conserve(M):
        # P M P in covariant components: P_a^c M_cd P^d_b
        Pm = [[P[a][c] * ETA[c] for c in R4] for a in R4]   # mixed
        return [[sum(Pm[a][c] * M[c][d] * Pm[b][d] for c in R4 for d in R4) for b in R4] for a in R4]
    T1 = conserve([[F(x) for x in r] for r in [[1, 2, 0, 1], [2, -1, 3, 0], [0, 3, 2, 1], [1, 0, 1, 4]]])
    T2 = conserve([[F(x) for x in r] for r in [[2, 0, 1, 1], [0, 1, 1, 0], [1, 1, -3, 2], [1, 0, 2, 1]]])
    assert all(x == 0 for x in act(T1, p)) and all(x == 0 for x in act(T2, p))
    res = {}
    for beta in (F(0), F(1), F(-2), F(3, 5)):
        S = madd((F(1), T2), (beta * tr(T2) / 3, P))
        assert all(x == 0 for x in act(S, p))
        h = madd((2 / Qp, S), (-tr(S) / Qp, ETAM))
        # the field solves G_p[h] = c S for one fixed c (the sign/normalisation of this route)
        G = einstein(h, p)
        ratio = None
        for a in R4:
            for b in R4:
                if S[a][b] != 0:
                    ratio = G[a][b] / S[a][b]
                    break
            if ratio is not None:
                break
        assert all(G[a][b] == ratio * S[a][b] for a in R4 for b in R4)
        X = F(1, 2) * pair(T1, h)
        Bf = pair(T1, T2) - F(1, 2) * tr(T1) * tr(T2)
        assert X == (Bf - beta / 6 * tr(T1) * tr(T2)) / Qp, beta
        res[beta] = ratio
    # static bodies: T = m e0 e0 at spatial momentum
    ps = [F(0), F(2), F(-1), F(2)]
    Ps = madd((F(1), ETAM), (-1 / dot(ps, ps), dyad(ps)))
    e0 = [F(1), F(0), F(0), F(0)]
    A, B = madd((F(5), dyad(e0))), madd((F(2), dyad(e0)))
    ratios = []
    for beta in (F(0), F(-3), F(3, 2), F(3)):
        S = madd((F(1), B), (beta * tr(B) / 3, Ps))
        h = madd((2 / dot(ps, ps), S), (-tr(S) / dot(ps, ps), ETAM))
        ratios.append(F(1, 2) * pair(A, h))
    ratios = [r / ratios[0] for r in ratios]
    assert ratios == [1, 2, F(1, 2), 0], ratios
    # scalar residue: the beta part of the exchange is -(beta/6) trT1 trT2/Q(p); for two static bodies the
    # graviton part 1/2 m1 m2/Q and the scalar part -(beta/6) m1 m2/Q: same sign (attractive, healthy) iff beta < 0
    return ratios


def model_c(mu):
    """G^mu_p[h] = G_p[h] + mu (Q(p) eta - p p) R_p[h], R_p[h] = -tr G_p[h] (scalar = minus trace of Einstein)."""
    def basis():
        out = []
        for a in R4:
            for b in range(a, 4):
                M = [[F(0)] * 4 for _ in R4]
                M[a][b] = F(1)
                M[b][a] = F(1)
                out.append(M)
        return out

    def gmu(h, p):
        G = einstein(h, p)
        Rs = -tr(G)
        return madd((F(1), G), (mu * Rs, madd((dot(p, p), ETAM), (F(-1), dyad(p)))))
    out = {}
    pts = {"null": [F(9), F(1), F(4), F(8)], "shell": None, "off": [F(2), F(1), F(1), F(1)]}
    # a momentum with Q(p) = 1/(3 mu): mu = 1/27 -> Q = 9: p = (5, 4, 0, 0)
    pts["shell"] = [F(5), F(4), F(0), F(0)]
    assert dot(pts["shell"], pts["shell"]) == 1 / (3 * mu)
    for name, p in pts.items():
        k0 = 10 - rank([flat(einstein(h, p)) for h in basis()])
        k1 = 10 - rank([flat(gmu(h, p)) for h in basis()])
        joint = 10 - rank([flat(einstein(h, p)) + flat(gmu(h, p)) for h in basis()])
        out[name] = (k0, k1, joint)
    # the identity in the kernel on the shell, helicity zero
    assert all(x == 0 for x in flat(gmu(ETAM, pts["shell"])))
    return out


if __name__ == "__main__":
    what = sys.argv[1:] or ["a", "c", "d"]
    if "a" in what:
        print("model A static ratios at beta = 0, -3, 3/2, 3:", model_a())
    if "c" in what:
        print("model C kernels (stored, model, joint) at mu = 1/27:", model_c(F(1, 27)))
    if "d" in what:
        r0, r1, sizes, nz = model_d(12, False)
        print("model D, TT polarisations, 12 pairs: rank", r0, "augmented", r1, "generated list sizes", sizes,
              "Theta nonzero on", nz)
        r0, r1, sizes, nz = model_d(12, True)
        print("model D, polarisations with Delta_k[w] parts, 12 pairs: rank", r0, "augmented", r1, "sizes", sizes,
              "nonzero", nz)
        print("model D control (target in the span):", model_d_control(6))
