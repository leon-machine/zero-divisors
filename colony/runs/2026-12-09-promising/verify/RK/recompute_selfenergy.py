"""Referee RK: independent recomputation of the one-loop logarithms of SU(2) Yang-Mills at gauge parameter one.

Route (different from the entity's): Euclidean action S = 1/4 F^a F^a + 1/2 (d.A)^2 + cbar(-d.D)c, one-loop
effective action Gamma_1 = 1/2 Tr ln K[B] - Tr ln M[B] - Tr ln Dslash[B] with K derived by hand from the action:
  K_{nu mu} = -D^2 delta + D_nu D_mu - d_nu d_mu + 2 ad(F_{mu nu}),  D = d + ad(B),  M = -d.D.
Plane-wave backgrounds u T_a e^{i k x}; every factor i is bookkept separately (K1, M1 carry one i, K2 none).
Logs: Gamma_1 log coefficient = (1/16 pi^2) * avg_{S^3}( |l|^4 * degree -4 part ). Averages on the 24 Hurwitz units
(+-1,0,0,0), (+-1/2)^4 whose moments up to degree 5 are checked against the exact S^3 moments.
Ghost functions by Feynman rules from the same action (Gamma_2 = p^2 - VV, Gamma_3 = V + VVV).
Dirac: Euclidean gamma traces by the recursive trace formula (no Clifford product code), doublet T = 1/2.
Exact Fractions only.
"""
from fractions import Fraction as F
from itertools import permutations, product

NS = 3  # series length (orders eps^0..eps^2)


# ---------------- truncated series in eps
def s_const(c):
    return [F(c)] + [F(0)] * (NS - 1)


def s_add(a, b):
    return [x + y for x, y in zip(a, b)]


def s_scale(c, a):
    return [F(c) * x for x in a]


def s_mul(a, b):
    r = [F(0)] * NS
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(NS - i):
            r[i + j] += x * b[j]
    return r


def s_inv(a):
    r = [F(0)] * NS
    r[0] = 1 / a[0]
    for n in range(1, NS):
        r[n] = -sum(a[j] * r[n - j] for j in range(1, n + 1)) / a[0]
    return r


# vectors with series components: v = v0 + eps v1 (lists of 4 Fractions)
def sv(v0, v1=(0, 0, 0, 0)):
    return [[F(v0[m]), F(v1[m])] + [F(0)] * (NS - 2) for m in range(4)]


def sdot(a, b):
    r = [F(0)] * NS
    for m in range(4):
        r = s_add(r, s_mul(a[m], b[m]))
    return r


def svadd(a, b):
    return [s_add(a[m], b[m]) for m in range(4)]


# ---------------- design and its check
def hurwitz():
    pts = []
    for m in range(4):
        for s in (1, -1):
            v = [F(0)] * 4
            v[m] = F(s)
            pts.append(v)
    for signs in product((1, -1), repeat=4):
        pts.append([F(s, 2) for s in signs])
    return pts


def sphere_moment(a):
    if any(x % 2 for x in a):
        return F(0)
    num = 1
    for x in a:
        for t in range(x - 1, 0, -2):
            num *= t
    n = sum(a) // 2
    den = 1
    for j in range(n):
        den *= 4 + 2 * j
    return F(num, den)


def design_ok():
    pts = hurwitz()
    for a in product(range(6), repeat=4):
        if sum(a) > 5:
            continue
        avg = sum((p[0] ** a[0] * p[1] ** a[1] * p[2] ** a[2] * p[3] ** a[3] for p in pts), F(0)) / len(pts)
        if avg != sphere_moment(a):
            return False
    return True


def average(fn, order):
    pts = hurwitz()   # unit vectors, |l|^4 = 1
    return sum((fn(p)[order] for p in pts), F(0)) / len(pts)


# ---------------- colour su(2), f = epsilon, C = 2
def eps3(a, b, c):
    return F((a - b) * (b - c) * (c - a), 2)


def ad(a):
    # (ad_a)_{bc} = f_{bac}
    return [[eps3(b, a, c) for c in range(3)] for b in range(3)]


def mm(A, B):
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


# ---------------- operator symbols on (Lorentz x colour) = 12 dims, entries series
def idx(mu, a):
    return 3 * mu + a


def K1(l_in, k, u, a):
    """Symbol / i of K1 for one leg (u, colour a, momentum k), mapping l_in -> l_in + k (all series vectors)."""
    lo = svadd(l_in, k)
    A = ad(a)
    R = [[[F(0)] * NS for _ in range(12)] for _ in range(12)]
    ul = s_add(sdot(lo, u), sdot(u, l_in))
    for nu in range(4):
        for mu in range(4):
            coef = [F(0)] * NS
            if nu == mu:
                coef = s_add(coef, s_scale(-1, ul))
            coef = s_add(coef, s_mul(lo[nu], u[mu]))
            coef = s_add(coef, s_mul(u[nu], l_in[mu]))
            coef = s_add(coef, s_scale(2, s_add(s_mul(k[mu], u[nu]), s_scale(-1, s_mul(k[nu], u[mu])))))
            for b in range(3):
                for c in range(3):
                    if A[b][c]:
                        R[idx(nu, b)][idx(mu, c)] = s_scale(A[b][c], coef)
    return R


def K2(ui, ai, uj, aj):
    """K2 for the ordered pair (apply leg i first, then leg j); real, no momenta."""
    P = mm(ad(aj), ad(ai))
    R = [[[F(0)] * NS for _ in range(12)] for _ in range(12)]
    for nu in range(4):
        for mu in range(4):
            c = F(0)
            if nu == mu:
                c -= sum(F(uj[m]) * ui[m] for m in range(4))
            c += F(uj[nu]) * ui[mu]
            c += 2 * (F(uj[mu]) * ui[nu] - F(uj[nu]) * ui[mu])
            if c:
                for b in range(3):
                    for d in range(3):
                        if P[b][d]:
                            R[idx(nu, b)][idx(mu, d)] = s_const(c * P[b][d])
    return R


def smm(A, B):
    n = len(A)
    R = [[[F(0)] * NS for _ in range(n)] for _ in range(n)]
    nzB = [[t for t in range(n) if any(B[t][j])] for j in range(n)]
    for i in range(n):
        Ai = A[i]
        for j in range(n):
            acc = [F(0)] * NS
            for t in nzB[j]:
                if any(Ai[t]):
                    acc = s_add(acc, s_mul(Ai[t], B[t][j]))
            R[i][j] = acc
    return R


def strace(A):
    r = [F(0)] * NS
    for i in range(len(A)):
        r = s_add(r, A[i][i])
    return r


def prop(l):
    return s_inv(sdot(l, l))


def zero():
    return sv((0, 0, 0, 0))


def scal_mat(s, A):
    return [[s_mul(s, x) for x in row] for row in A]


# ---------------- two-point
def two_point_gauge(l0, k, u, w):
    """-1/4 * sum over the two orders of Tr(G K1 G K1), legs (u, a=0, k) and (w, b=0, -k), / i^2 handled by caller."""
    l = sv(l0)
    kk = sv((0, 0, 0, 0), k)
    mk = sv((0, 0, 0, 0), [-x for x in k])
    U, W = sv(u), sv(w)
    tot = [F(0)] * NS
    for (ka, ua), (kb, ub) in (((kk, U), (mk, W)), ((mk, W), (kk, U))):
        A = K1(l, ka, ua, 0)
        l1 = svadd(l, ka)
        B = K1(l1, kb, ub, 0)
        # Tr(G(l) ... ): operator product B G(l1) A G(l)
        t = strace(smm(B, scal_mat(prop(l1), A)))
        tot = s_add(tot, s_mul(t, prop(l)))
    # 1/2 Tr ln: second-order part -1/4 Tr(GK1GK1) per ordered pair; i^2 = -1 from the two K1
    return s_scale(F(-1, 4) * -1, tot)


def two_point_ghost(l0, k, u, w):
    """-Tr ln M: +1/2 Tr(G M1 G M1); M1 / i = -(l_out . u) ad_a; i^2 = -1."""
    l = sv(l0)
    kk = sv((0, 0, 0, 0), k)
    mk = sv((0, 0, 0, 0), [-x for x in k])
    U, W = sv(u), sv(w)
    tot = [F(0)] * NS
    A = ad(0)
    trAA = sum(A[i][j] * A[j][i] for i in range(3) for j in range(3))
    for (ka, ua), (kb, ub) in (((kk, U), (mk, W)), ((mk, W), (kk, U))):
        l1 = svadd(l, ka)
        l2 = svadd(l1, kb)
        f = s_mul(s_scale(-1, sdot(l1, ua)), s_scale(-1, sdot(l2, ub)))
        tot = s_add(tot, s_mul(s_mul(f, prop(l)), prop(l1)))
    return s_scale(F(1, 2) * -1 * trAA, tot)


def gtrace(vs):
    """Euclidean trace of a product of slashed vectors (lists of series vectors), tr 1 = 4."""
    if not vs:
        return s_const(4)
    if len(vs) % 2:
        return [F(0)] * NS
    r = [F(0)] * NS
    for j in range(1, len(vs)):
        rest = vs[1:j] + vs[j + 1:]
        sign = 1 if j % 2 == 1 else -1
        r = s_add(r, s_scale(sign, s_mul(sdot(vs[0], vs[j]), gtrace(rest))))
    return r


def two_point_dirac(l0, k, u, w, T=F(1, 2)):
    """-Tr ln Dslash, second order: +1/2 Tr(D0^-1 D1 D0^-1 D1); D0 = i lslash, D0^-1 = -i lslash/l^2, D1 = uslash X.
    colour: tr_C(X_a X_a) = -T (complex trace, h = 1)."""
    l = sv(l0)
    kk = sv((0, 0, 0, 0), k)
    mk = sv((0, 0, 0, 0), [-x for x in k])
    U, W = sv(u), sv(w)
    tot = [F(0)] * NS
    for (ka, ua), (kb, ub) in (((kk, U), (mk, W)), ((mk, W), (kk, U))):
        l1 = svadd(l, ka)
        # operator product: [D0^-1(l) D1_b] [D0^-1(l1) D1_a], momenta l -> l1 -> l
        t = gtrace([l, ub, l1, ua])
        tot = s_add(tot, s_mul(s_mul(t, prop(l)), prop(l1)))
    # (-i)^2 = -1, colour -T, factor +1/2
    return s_scale(F(1, 2) * -1 * -T, tot)


def coeffs(fn):
    k = (1, 2, -1, 3)
    pairs = [((2, 0, 1, 1), (1, -1, 3, 2)), ((0, 1, 1, -2), (3, 1, 0, 1)), ((1, 1, 0, 2), (-1, 2, 2, 1))]

    def d(a, b):
        return sum(F(x) * y for x, y in zip(a, b))
    rows, vals = [], []
    for u, w in pairs:
        rows.append((d(k, k) * d(u, w), d(k, u) * d(k, w)))
        vals.append(average(lambda p: fn(p, k, u, w), 2))
    det = rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
    c1 = (vals[0] * rows[1][1] - rows[0][1] * vals[1]) / det
    c2 = (rows[0][0] * vals[1] - rows[1][0] * vals[0]) / det
    return c1, c2, c1 * rows[2][0] + c2 * rows[2][1] == vals[2]


# ---------------- three-point
def tree3(us, ks, cols):
    """Multilinear coefficient of the cubic term f_abc (d_mu A^a_nu) A^b_mu A^c_nu, divided by i."""
    tot = F(0)
    for s in permutations(range(3)):
        x, y, z = s
        d = lambda a, b: sum(F(p) * q for p, q in zip(a, b))
        tot += eps3(cols[x], cols[y], cols[z]) * d(ks[x], us[y]) * d(us[x], us[z])
    return tot


def three_point_gauge(l0, us, ks, cols):
    """Third-order part of 1/2 Tr ln K: -1/2 Tr(GK1GK2) [all orders] + 1/6 Tr((GK1)^3); returned / i (overall).
    Each K1 carries i: triangle i^3 = -i -> factor -1; K1K2 term i^1 -> factor +1."""
    l = sv(l0)
    K = [sv((0, 0, 0, 0), k) for k in ks]
    U = [sv(u) for u in us]
    tri = [F(0)] * NS
    for s in permutations(range(3)):
        cur = l
        mats = []
        props = [prop(l)]
        for i in s:
            mats.append(K1(cur, K[i], U[i], cols[i]))
            cur = svadd(cur, K[i])
            props.append(prop(cur))
        # operator product applied in order s[0], s[1], s[2]: M2 G M1 G M0 G(l)
        P = scal_mat(props[1], mats[0])
        P = smm(mats[1], P)
        P = scal_mat(props[2], P)
        P = smm(mats[2], P)
        tri = s_add(tri, s_mul(strace(P), props[0]))
    # 1/2 * 1/3 * (Tr over ordered triples counts each cyclic class 3 times? No: Tr((G K1)^3) with K1 = sum of
    # three legs gives all 3^3 words; the multilinear part is the 6 permutations) -> 1/6 * sum over 6 perms
    tri = s_scale(F(1, 6) * -1, tri)
    swo = [F(0)] * NS
    # -1/2 Tr(G K1 G K2) - 1/2 Tr(G K2 G K1) = -Tr(GK1GK2) by cyclicity, times the 1/2 of 1/2 Tr ln:
    # write it as -1/4 * sum over both placements, both orders inside K2; computed directly over all words
    for i in range(3):
        j, m = [x for x in range(3) if x != i]
        for (p, q) in ((j, m), (m, j)):
            # word: K1_i first then K2(p then q)
            l1 = svadd(l, K[i])
            A = K1(l, K[i], U[i], cols[i])
            B = K2(us[p], cols[p], us[q], cols[q])
            t = strace(smm(B, scal_mat(prop(l1), A)))
            swo = s_add(swo, s_mul(t, prop(l)))
            # word: K2(p then q) first then K1_i
            l2 = svadd(svadd(l, K[p]), K[q])
            A2 = K1(l2, K[i], U[i], cols[i])
            t2 = strace(smm(A2, scal_mat(prop(l2), B)))
            swo = s_add(swo, s_mul(t2, prop(l)))
    # 1/2 Tr ln -> second-order term of ln: -1/2 X^2, X = G(K1+K2); cross terms GK1GK2 + GK2GK1 -> -1/2 each, * 1/2
    swo = s_scale(F(-1, 4), swo)
    return tri, swo


def three_point_ghost(l0, us, ks, cols):
    """-Tr ln M third order: -1/3 Tr((G M1)^3); M1 = i * (-(l_out.u) ad_a): i^3 = -i -> factor -1 (per i)."""
    l = sv(l0)
    K = [sv((0, 0, 0, 0), k) for k in ks]
    U = [sv(u) for u in us]
    tot = [F(0)] * NS
    for s in permutations(range(3)):
        cur = l
        col = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        f = prop(l)
        for i in s:
            nxt = svadd(cur, K[i])
            f = s_mul(f, s_scale(-1, sdot(nxt, U[i])))
            col = mm(ad(cols[i]), col)
            cur = nxt
            f = s_mul(f, prop(cur))
        # last prop is G(l) again (cur == l at full order since sum k = 0); we multiplied G(l) twice: undo one
        f = s_mul(f, s_inv(prop(l)))
        ctr = sum(col[i][i] for i in range(3))
        tot = s_add(tot, s_scale(ctr, f))
    return s_scale(F(-1, 3) * -1, tot)


def three_point_dirac(l0, us, ks, cols):
    """-Tr ln Dslash third order: -1/3 Tr((D0^-1 D1)^3). D0^-1 = -i lslash / l^2: (-i)^3 = i -> factor +1 per i.
    Colour: doublet X_a = -i sigma_a / 2, complex traces tr(X_a X_b X_c) = (i/8) * 2i... computed: tr = -(1/4) eps_abc
    for the cyclic order? tr(sigma_a sigma_b sigma_c) = 2 i eps_abc -> tr(X_a X_b X_c) = (-i/2)^3 2i eps = -(1/4)eps."""
    l = sv(l0)
    K = [sv((0, 0, 0, 0), k) for k in ks]
    U = [sv(u) for u in us]
    tot = [F(0)] * NS
    for s in permutations(range(3)):
        cur = l
        vecs = []
        props = prop(l)
        moms = [l]
        for i in s:
            cur = svadd(cur, K[i])
            moms.append(cur)
            props = s_mul(props, prop(cur))
        props = s_mul(props, s_inv(prop(l)))
        # operator product, applied in order s0, s1, s2: [S(l) D1_{s2}] [S(l2) D1_{s1}] [S(l1) D1_{s0}]
        # with S(p) = pslash (momentum of the line the vertex outputs into); trace over the cycle
        l1, l2 = moms[1], moms[2]
        vecs = [l, U[s[2]], l2, U[s[1]], l1, U[s[0]]]
        t = gtrace(vecs)
        # colour: product X_{s2} X_{s1} X_{s0}, trace = -(1/4) eps(s2, s1, s0)
        ctr = F(-1, 4) * eps3(cols[s[2]], cols[s[1]], cols[s[0]])
        tot = s_add(tot, s_scale(ctr, s_mul(t, props)))
    return s_scale(F(-1, 3), tot)



def ghost_functions():
    """Gh2 and GhV by Feynman rules of cbar(-d.D)c = (d_mu cbar^a) f_adb A^d_mu c^b (after integration by parts).
    Vertex (antighost a out, momentum p_out; ghost b in; gluon d, polarisation e) = f_adb * (-i)(p_out . e).
    Gamma_2 = p^2 - (VV loop), Gamma_3 = V + (VVV loop); phases bookkept as powers of (-i)."""
    P = (1, 3, 2, -1)
    al = (2, 1, 0, 1)
    E = [tuple(int(m == n) for n in range(4)) for m in range(4)]
    d = lambda a, b: sum(F(x) * y for x, y in zip(a, b))
    # ghost two-point, colours a = b = 0; internal gluon d (momentum l), internal ghost e (momentum p - l)
    def gh2(l0):
        l = sv(l0)
        p = sv((0, 0, 0, 0), P)
        pl = svadd(p, [s_scale(-1, x) for x in l])
        tot = [F(0)] * NS
        for dd in range(3):
            for e in range(3):
                c = eps3(e, dd, 0) * eps3(0, dd, e)
                if c:
                    # V1 = f_{e d b}(-i (p-l)_mu), V2 = f_{a d e}(-i p_mu), gluon delta_mu_nu / l^2
                    tot = s_add(tot, s_scale(c, s_mul(s_mul(sdot(pl, p), prop(l)), prop(pl))))
        # loop = (-i)^2 * tot = -tot; Gamma_2 = p^2 - loop = p^2 + tot
        return tot
    g2 = average(gh2, 2) / d(P, P)
    # ghost vertex: antighost a=0 out p' = P (eps), ghost b=2 in with p = 0, gluon c=1 in (alpha), k = p'
    a, b, c = 0, 2, 1
    tree = eps3(a, c, b) * d(P, al)        # times (-i)

    def diagA(l0):
        l = sv(l0)
        pp = sv((0, 0, 0, 0), P)
        ml = [s_scale(-1, x) for x in l]
        A = sv(al)
        ppl = svadd(pp, ml)
        tot = [F(0)] * NS
        for dd in range(3):
            for e in range(3):
                for e2 in range(3):
                    col = eps3(e, dd, b) * eps3(e2, c, e) * eps3(a, dd, e2)
                    if not col:
                        continue
                    # (p - l).p' with p = 0: (-l).p'; (p' - l).alpha; vertex 3 p'_nu contracted with (p-l)_mu
                    num = s_mul(sdot(ml, pp), sdot(ppl, A))
                    den = s_mul(s_mul(prop(l), prop(l)), prop(ppl))
                    tot = s_add(tot, s_scale(col, s_mul(num, den)))
        return tot    # phase (-i)^3 / (-i) = -1 applied below

    def diagB(l0):
        l = sv(l0)
        pp = sv((0, 0, 0, 0), P)
        ml = [s_scale(-1, x) for x in l]
        ppl = svadd(pp, ml)       # p' - l, gluon e momentum (into vertex 2)
        tot = [F(0)] * NS
        for mu in range(4):
            for nu in range(4):
                lmu = l[mu]
                pnu = pp[nu]
                if not any(lmu) or not any(pnu):
                    continue
                for dd in range(3):
                    for e in range(3):
                        for e1 in range(3):
                            col = eps3(e1, dd, b) * eps3(a, e, e1)
                            if not col:
                                continue
                            # triple vertex, incoming (c, alpha, k=p'), (d, e_mu, -l), (e, e_nu, -(p'-l)), / i
                            legs = [(c, sv(al), pp), (dd, sv(E[mu]), ml), (e, sv(E[nu]), [s_scale(-1, x) for x in ppl])]
                            v3 = [F(0)] * NS
                            for s in permutations(range(3)):
                                x, y, z = s
                                f = eps3(legs[x][0], legs[y][0], legs[z][0])
                                if f:
                                    v3 = s_add(v3, s_scale(f, s_mul(sdot(legs[x][2], legs[y][1]),
                                                                     sdot(legs[x][1], legs[z][1]))))
                            term = s_mul(s_mul(lmu, pnu), v3)
                            den = s_mul(s_mul(prop(l), prop(l)), prop(ppl))
                            tot = s_add(tot, s_scale(col, s_mul(term, den)))
        return tot    # phase (-i)(-i)(i) / (-i) = +1
    A = -average(diagA, 1)
    B = average(diagB, 1)
    return g2, A / tree, B / tree


def main():
    out = {}
    out["design"] = design_ok()
    g = coeffs(two_point_gauge)
    gh = coeffs(two_point_ghost)
    di = coeffs(two_point_dirac)
    # tree two-point (transverse part): k^2 u.w - (k.u)(k.w), colour h = 1; units of C = 2 for gauge/ghost,
    # T = 1/2 for Dirac (already inside)
    out["gauge loop per C"] = (g[0] / 2, g[1] / 2, g[2])
    out["ghost loop per C"] = (gh[0] / 2, gh[1] / 2, gh[2])
    out["dirac per T"] = (di[0] / F(1, 2), di[1] / F(1, 2), di[2])
    # three-point
    ks = [(1, 2, -1, 3), (2, -1, 1, 1)]
    ks.append(tuple(-a - b for a, b in zip(*ks)))
    us = [(2, 0, 1, 1), (1, -1, 3, 2), (0, 1, 1, -2)]
    cols = (0, 1, 2)
    tree = tree3(us, ks, cols)
    tri = average(lambda p: three_point_gauge(p, us, ks, cols)[0], 1)
    swo = average(lambda p: three_point_gauge(p, us, ks, cols)[1], 1)
    gho = average(lambda p: three_point_ghost(p, us, ks, cols), 1)
    dir3 = average(lambda p: three_point_dirac(p, us, ks, cols), 1)
    out["tree3/i"] = tree
    out["V3 parts per C (tri, quartic-cubic, ghost)"] = (tri / tree / 2, swo / tree / 2, gho / tree / 2)
    out["V3 gauge per C"] = (tri + swo + gho) / tree / 2
    out["V3 Dirac per T"] = dir3 / tree / F(1, 2)
    # second configuration (different momenta and polarisations): the multiple of the tree vertex must agree
    ks2 = [(3, 0, 1, -1), (-1, 2, 2, 0)]
    ks2.append(tuple(-a - b for a, b in zip(*ks2)))
    us2 = [(1, 3, 0, 2), (2, 2, -1, 1), (1, 0, 4, -1)]
    t2 = tree3(us2, ks2, cols)
    tot2 = average(lambda p: s_add(*three_point_gauge(p, us2, ks2, cols)), 1)
    gho2 = average(lambda p: three_point_ghost(p, us2, ks2, cols), 1)
    out["V3 gauge per C, config 2"] = (tot2 + gho2) / t2 / 2
    g2, ga, gb = ghost_functions()
    out["Gh2 per C"] = g2 / 2
    out["GhV parts per C (A three ghost vertices, B with cubic vertex)"] = (ga / 2, gb / 2)
    G2 = out["gauge loop per C"][0] + out["ghost loop per C"][0]
    V3 = out["V3 gauge per C"]
    GhV = (ga + gb) / 2
    out["V3 - G2 (per C)"] = V3 - G2
    out["GhV - Gh2 (per C)"] = GhV - g2 / 2
    out["b per C"] = -2 * (GhV - g2 / 2 - G2 / 2)
    out["b per T"] = -2 * (-out["dirac per T"][0] / 2)
    for kk, v in out.items():
        print(kk, ":", v)
    return out


if __name__ == "__main__":
    main()
