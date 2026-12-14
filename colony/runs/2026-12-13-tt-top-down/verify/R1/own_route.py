"""R1's own exact recomputations (Fractions, GA.py; no floats)."""
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA
from GA import mul, add, scal, sub

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [GA.gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BL = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BIV = [{b: F(1)} for b in BL]


def m(*xs):
    o = GA.sc(1)
    for x in xs:
        o = mul(o, x, S)
    return o


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g and c != 0}


def wedge(a, b):
    return grade(scal(F(1, 2), sub(m(a, b), m(b, a))), 2)


def bdot(B, a):
    return grade(scal(F(1, 2), sub(m(B, a), m(a, B))), 1)


def vd(a, b):
    return m(a, b).get((), F(0))


def hp(A, B):
    z = m(A, B)
    return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))


def num_times(z, X):   # (alpha + beta I4) X
    return add(scal(z[0], X), scal(z[1], m(I4, X)))


def comps(X):
    return [X.get(b, F(0)) for b in BL]


# ---------------- entity 1 ----------------
def R_k(h, k, B):
    return scal(F(-1, 2), wedge(k, h(bdot(B, k))))


def nplus(m1, m2):
    return lambda a: sub(scal(vd(a, m1), m1), scal(vd(a, m2), m2))


def ncross(m1, m2):
    return lambda a: add(scal(vd(a, m1), m2), scal(vd(a, m2), m1))


def rot(R, X):
    return m(R, X, GA.reverse(R))


def own_null_k():
    k = vec((7, 2, 3, 6))
    m1 = vec((0, F(3, 7), F(-6, 7), F(2, 7)))
    m2 = vec((0, F(6, 7), F(2, 7), F(-3, 7)))
    ok = vd(k, k) == 0 and vd(k, m1) == 0 and vd(k, m2) == 0 and vd(m1, m2) == 0 and vd(m1, m1) == -1 == vd(m2, m2)
    f1, f2 = m(k, m1), m(k, m2)
    sig = [s for s in (1, -1) if GA.eq(f2, scal(s, m(I4, f1)))]
    assert len(sig) == 1
    sig = sig[0]
    # sigma from I4 = sigma (k ^ n) m1 m2, n null with n.k = 1, n.m_i = 0
    n = vec((F(1, 14), F(-2, 98), F(-3, 98), F(-6, 98)))
    ok = ok and vd(n, n) == 0 and vd(n, k) == 1 and vd(n, m1) == 0 and vd(n, m2) == 0
    ok = ok and GA.eq(m(wedge(k, n), m1, m2), scal(sig, I4))
    # orientation of (m1, m2, kappa/omega): det of spatial parts
    a, b, c = [F(3, 7), F(-6, 7), F(2, 7)], [F(6, 7), F(2, 7), F(-3, 7)], [F(2, 7), F(3, 7), F(6, 7)]
    det = (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))
    np_, nx_ = nplus(m1, m2), ncross(m1, m2)
    for B in BIV:
        wp = R_k(np_, k, B)
        ok = ok and GA.eq(wp, scal(F(-1, 2), num_times(hp(f1, B), f1)))
        ok = ok and GA.eq(R_k(nx_, k, B), scal(sig, m(I4, wp)))
    # rotation of m1 toward m2 by theta, half angle cos 12/13 sin 5/13
    ch, sh = F(12, 13), F(5, 13)
    ct, st = ch * ch - sh * sh, 2 * ch * sh
    c2, s2 = ct * ct - st * st, 2 * ct * st
    Rr = [x for x in (add(GA.sc(ch), scal(s * sh, m(m1, m2))) for s in (1, -1))
          if GA.eq(grade(rot(x, m1), 1), add(scal(ct, m1), scal(st, m2)))][0]
    ok = ok and GA.eq(rot(Rr, k), k)
    # (R.h)(a) = R h(R~ a R) R~ ; check R.n+ = c2 n+ + s2 nx on basis vectors
    for e in E:
        lhs = grade(rot(Rr, np_(grade(m(GA.reverse(Rr), e, Rr), 1))), 1)
        ok = ok and GA.eq(lhs, add(scal(c2, np_(e)), scal(s2, nx_(e))))
        lhs = grade(rot(Rr, nx_(grade(m(GA.reverse(Rr), e, Rr), 1))), 1)
        ok = ok and GA.eq(lhs, add(scal(-s2, np_(e)), scal(c2, nx_(e))))
    for B in BIV:   # (R.W)(B) = R W(R~ B R) R~ = (cos 2t + sigma sin 2t I4) W(B)
        RW = grade(rot(Rr, R_k(np_, k, grade(m(GA.reverse(Rr), B, Rr), 2))), 2)
        ok = ok and GA.eq(RW, num_times((c2, sig * s2), R_k(np_, k, B)))
    # null rotation v = m1 - 2 m2
    v = sub(m1, scal(2, m2))
    Rv = add(GA.sc(1), scal(F(1, 2), m(k, v)))
    ok = ok and GA.eq(m(Rv, GA.reverse(Rv)), GA.sc(1)) and GA.eq(rot(Rv, k), k)
    for nn in (np_, nx_):
        moved = lambda a, nn=nn: grade(rot(Rv, nn(grade(m(GA.reverse(Rv), a, Rv), 1))), 1)
        diff = lambda a, moved=moved, nn=nn: sub(moved(a), nn(a))
        # displacement: diff(a) = (a.k) xi + (a.xi) k ; read xi off: take a = n (n.k = 1) -> diff(n) = xi + (n.xi) k
        # test: diff(a) - (a.k) X - (a.X) k = 0 for X = diff(n) - (1/2)(n.diff(n)) k
        dn = diff(n)
        X = sub(dn, scal(vd(n, dn) / 2, k))
        nonzero = any(not GA.is_zero(diff(e)) for e in E)
        ok = ok and nonzero and all(GA.eq(diff(e), add(scal(vd(e, k), X), scal(vd(e, X), k))) for e in E)
        for B in BIV:
            ok = ok and GA.eq(R_k(moved, k, B), R_k(nn, k, B))
    return ok, sig, det


def weyl_space_from_lines():
    """span of w_f = (f|.) f over f = k ^ m for several null k: a construction of W independent of the check."""
    data = [((3, 2, 2, 1), (0, 1, -1, 0)), ((1, 0, 0, 1), (0, 1, 0, 0)), ((1, 1, 0, 0), (0, 0, 1, 0)),
            ((1, 0, 1, 0), (0, 0, 0, 1)), ((5, 3, 4, 0), (0, 0, 0, 1)), ((5, 0, 3, 4), (0, 1, 0, 0)),
            ((7, 2, 3, 6), (0, 3, -6, 2)), ((3, 1, 2, 2), (0, 0, 1, -1)), ((9, 1, 4, 8), (0, 4, -1, 0))]
    mats = []
    for k, mm in data:
        kv, mv = vec(k), vec(mm)
        assert vd(kv, kv) == 0 and vd(kv, mv) == 0
        f = m(kv, mv)
        for z in ((F(1), F(0)), (F(0), F(1))):
            cols = [comps(num_times(z, num_times(hp(f, B), f))) for B in BIV]
            mats.append([cols[j][i] for i in range(6) for j in range(6)])
    basis = []
    for r in mats:
        if GA.mat_rank(basis + [r]) > len(basis):
            basis.append(r)
    return basis


def apply(Mflat, B):
    c = comps(B)
    return {BL[i]: sum(Mflat[6 * i + j] * c[j] for j in range(6)) for i in range(6)}


def monos(n):
    out = []
    for c in combinations_with_replacement(range(4), n):
        e = [0] * 4
        for i in c:
            e[i] += 1
        out.append(tuple(e))
    return out


def poly_solution_dim(W, n):
    """real dim of fields sum_{a,e} c x^e W_a with grad (W(x) B) = 0 for every blade B."""
    cols = [(a, e) for a in range(len(W)) for e in monos(n)]
    idx = {c: i for i, c in enumerate(cols)}
    rows = {}
    for (a, e), ci in idx.items():
        for J, B in enumerate(BIV):
            X = {b: c for b, c in apply(W[a], B).items() if c != 0}
            for mu in range(4):
                if e[mu] == 0:
                    continue
                d = list(e)
                d[mu] -= 1
                for bl, c in m(REC[mu], X).items():
                    key = (J, bl, tuple(d))
                    rows.setdefault(key, [F(0)] * len(cols))[ci] += e[mu] * c
    return len(cols) - GA.mat_rank(list(rows.values()))


# ---------------- polynomials in 4 variables (contravariant components) ----------------
def padd(p, q, c=1):
    o = dict(p)
    for e, v in q.items():
        o[e] = o.get(e, 0) + c * v
    return {e: v for e, v in o.items() if v != 0}


def pmul(p, q):
    o = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            o[e] = o.get(e, 0) + v1 * v2
    return {e: v for e, v in o.items() if v != 0}


def pd(p, mu):
    o = {}
    for e, v in p.items():
        if e[mu]:
            f = list(e)
            f[mu] -= 1
            o[tuple(f)] = o.get(tuple(f), 0) + v * e[mu]
    return o


def lap(p):   # nabla^2 = sum eta^{mu mu} d^2
    o = {}
    for mu in range(4):
        o = padd(o, pd(pd(p, mu), mu), ETA[mu])
    return o


def peval(p, x):
    t = F(0)
    for e, v in p.items():
        term = F(v)
        for i in range(4):
            term *= F(x[i]) ** e[i]
        t += term
    return t


def unit(mu):
    return {tuple(1 if i == mu else 0 for i in range(4)): F(1)}


QP = {tuple(2 if i == mu else 0 for i in range(4)): F(ETA[mu]) for mu in range(4)}


def apply_op(P, num, qpow):
    """P(nabla) applied to num / Q^qpow, with k^mu -> eta^{mu mu} d_mu; returns list of (numerator, power)."""
    terms = [(num, qpow, F(1))]
    out = []
    for e, coef in P.items():
        cur = [(num, qpow)]
        for mu in range(4):
            for _ in range(e[mu]):
                nxt = []
                for N, p in cur:
                    # d_mu (N / Q^p) = (dN Q - p N dQ) / Q^{p+1}, times eta^{mu mu}
                    dn = padd(pmul(pd(N, mu), QP), pmul(N, pd(QP, mu)), -p)
                    nxt.append(({ee: ETA[mu] * v for ee, v in dn.items()}, p + 1))
                cur = nxt
        for N, p in cur:
            out.append(({ee: coef * v for ee, v in N.items()}, p))
    # bring to a common power
    top = max(p for _, p in out)
    tot = {}
    for N, p in out:
        tot = padd(tot, pmul(N, ppow(QP, top - p)))
    return tot, top


def ppow(p, n):
    o = {(0, 0, 0, 0): F(1)}
    for _ in range(n):
        o = pmul(o, p)
    return o


def harmonic_part(P, d):
    H, G, j = {}, dict(P), 0
    from math import factorial  # integer factorials only
    while G:
        c = F((-1) ** j * factorial(d - j), 4 ** j * factorial(j) * factorial(d))
        H = padd(H, pmul(ppow(QP, j), G), c)
        G = lap(G)
        j += 1
    return H


def entity3_identity(P, d):
    from math import factorial
    H = harmonic_part(P, d)
    N, top = apply_op(P, {(0, 0, 0, 0): F(1)}, 1)
    rhs = pmul({ee: F((-2) ** d * factorial(d)) * v for ee, v in H.items()}, ppow(QP, top - (d + 1)))
    return N == rhs and not lap(H), H


# ---------------- entity 2: P4 and -59/16807 ----------------
def Pi_poly(A, B):
    """stored photon sum on the cone: -<A(k^g0)>_0 <B(k^g0)>_0 + sum_i <A(k^gi)>_0 <B(k^gi)>_0, as a polynomial."""
    def lin(X, i):   # <X (k ^ e_i)>_0 as linear polynomial in k components
        o = {}
        for mu in range(4):
            val = m(X, wedge(E[mu], E[i])).get((), F(0))
            if val:
                o = padd(o, unit(mu), val)
        return o
    out = {}
    for i, s in ((0, -1), (1, 1), (2, 1), (3, 1)):
        out = padd(out, pmul(lin(A, i), lin(B, i)), s)
    return out


def P4_def_at(k, m1, m2, A, B, C, D):
    s = F(0)
    for nn in (nplus(m1, m2), ncross(m1, m2)):
        s += m(A, R_k(nn, k, B)).get((), F(0)) * m(C, R_k(nn, k, D)).get((), F(0))
    return s


def main():
    res = {}
    ok, sig, det = own_null_k()
    res['E1 own null k=(7,2,3,6): R[n+]=-1/2(f|.)f, R[nx]=sigma I4 R[n+], 2theta, null rotations'] = (ok, sig, det)
    W = weyl_space_from_lines()
    res['E1 dim span of (f|.)f lines'] = len(W)
    for n in (2, 3):
        dn = poly_solution_dim(W, n)
        res['E1 poly solutions n=%d real dim, (n+1)(n+5)' % n] = (dn, F(dn, 2), (n + 1) * (n + 5))
    # entity 2: identity (i) at own null k with mixed bivectors, and -59/16807
    k = vec((7, 2, 3, 6))
    m1 = vec((0, F(3, 7), F(-6, 7), F(2, 7)))
    m2 = vec((0, F(6, 7), F(2, 7), F(-3, 7)))
    A, B, C, D = add(BIV[0], scal(2, BIV[4])), add(BIV[3], BIV[1]), sub(BIV[2], BIV[5]), add(BIV[0], scal(3, BIV[3]))
    kk = (7, 2, 3, 6)
    PI = lambda X, Y: peval(Pi_poly(X, Y), kk)
    lhs = P4_def_at(k, m1, m2, A, B, C, D)
    rhs = F(1, 4) * (PI(A, C) * PI(B, D) + PI(A, D) * PI(B, C) - PI(A, B) * PI(C, D))
    res['E2 (i) P4 identity at own k, mixed bivectors'] = (lhs, rhs, lhs == rhs)
    A0 = BIV[0]
    pi = Pi_poly(A0, A0)
    P4 = {e: v / 4 for e, v in pmul(pi, pi).items()}
    N, top = apply_op(P4, {(0, 0, 0, 0): F(1)}, 1)
    xi = (0, 1, 2, 3)
    val = peval(N, xi) / peval(QP, xi) ** top
    res['E2 P4(d)(1/Q) at e1+2e2+3e3, A=B=C=D=e0e1'] = val
    ok4, H4 = entity3_identity(P4, 4)
    res['E3 identity on the E2 quartic, and H(xi)'] = (ok4, peval(H4, xi))
    # entity 3: own cubic
    P3 = padd(padd(padd(ppow(unit(0), 3), pmul(pmul(unit(0), unit(1)), unit(2)), 2),
                   pmul(ppow(unit(3), 2), unit(1)), -1), ppow(unit(2), 3), 5)
    ok3, H3 = entity3_identity(P3, 3)
    res['E3 identity, own cubic k0^3+2k0k1k2-k3^2k1+5k2^3'] = ok3
    # own quintic built partly on the cone-vanishing direction
    P5 = padd(pmul(QP, ppow(padd(unit(1), unit(3), 2), 3)), pmul(ppow(unit(0), 4), unit(2)))
    ok5, H5 = entity3_identity(P5, 5)
    res['E3 identity, own quintic Q (k1+2k3)^3 + k0^4 k2'] = ok5
    Pz = pmul(QP, pmul(unit(1), unit(2)))
    res['E3 P = Q k1 k2 vanishes on cone -> H_P = 0'] = harmonic_part(Pz, 4) == {}
    for kname, v in res.items():
        print(kname, '->', v)


if __name__ == '__main__':
    main()
