from h import *

g0 = E[0]
s1 = m(E[1], E[0]); s3 = m(E[3], E[0]); Is3 = m(I4, s3)
qp = scal(F(1, 2), add(ONE, s3)); qm = scal(F(1, 2), sub(ONE, s3))
def cpair(x, y):
    z = m(x, y); return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))
def wedge(a, b): return scal(F(1, 2), sub(m(a, b), m(b, a)))

# null momenta with transverse unit m1, m2 (orthogonal to k and e0)
NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((3, 2, 2, 1), ((0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3)))),
         ((-5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))))]
for c, (m1c, m2c) in NULLS:
    k = vec(c); m1 = vec(m1c); m2 = vec(m2c)
    Sk = kernel_of(lambda x: m(k, x), EVEN)
    Pk = kernel_of(lambda x: m(k, x), BIV)
    prods_even = [m(a, {b: F(1)}, rev(bb)) for a in Sk for bb in Sk for b in EVEN]
    prods_odd = [m(a, {b: F(1)}, rev(bb)) for a in Sk for bb in Sk for b in ODD]
    print(c, "dim S_k", len(Sk), "dim P_k", len(Pk),
          "span S X S~ (X even): rank", span_rank(prods_even), "grades", sorted({len(b) for x in prods_even for b in x}),
          "= P_k", span_rank(prods_even + Pk) == 2,
          "| X odd: rank", span_rank(prods_odd), "grades", sorted({len(b) for x in prods_odd for b in x}),
          "contains k", in_span(k, prods_odd), "and I4 k", in_span(m(I4, k), prods_odd))
    # psi psi~ alone (X = 1), and psi g0 psi~
    sq = [m(a, rev(a)) for a in Sk]
    print("   psi psi~ rank", span_rank([m(a, rev(bb)) for a in Sk for bb in Sk]), " psi g0 psi~ for basis:",
          [ (in_span(m(a, g0, rev(a)), [k]), m(a,g0,rev(a)) != {}) for a in Sk])
    # Weyl lines
    for name, q, sgn in (("+", qp, 1), ("-", qm, -1)):
        ell = []
        for a in Sk:
            x = m(a, q)
            if x and span_rank(ell + [x]) > len(ell): ell.append(x)
        # unit: L_I4 vs R_Is3
        unit = all(GA.eq(m(I4, x), scal(sgn, m(x, Is3))) for x in ell)
        # bilinear into P_k : psi s1 phi~
        vals = [m(a, s1, rev(bb)) for a in ell for bb in ell]
        symm = all(GA.eq(m(a, s1, rev(bb)), m(bb, s1, rev(a))) for a in ell for bb in ell)
        bil = all(GA.eq(m(m(I4, a), s1, rev(bb)), m(I4, m(a, s1, rev(bb)))) and GA.eq(m(a, s1, rev(m(I4, bb))), m(I4, m(a, s1, rev(bb)))) for a in ell for bb in ell)
        print("   line", name, "dim", len(ell), "L_I4 = %+d R_Is3" % sgn, unit, "| psi s1 phi~: rank", span_rank(vals), "in P_k", span_rank(vals + Pk) == 2,
              "symmetric", symm, "I4-bilinear", bil, "| psi phi~ (X=1) zero:", all(m(a, rev(bb)) == {} for a in ell for bb in ell))
    # rotation about the spatial direction: D_k = I4 g0 n ; rotor exp(theta/2 D)
    om = F(c[0]); n = scal(F(1) / om, sub(k, scal(om, g0)))
    Bk = m(g0, n); Dk = m(I4, Bk)
    ca, sa = F(4, 5), F(3, 5)
    R = add(GA.sc(ca), scal(sa, Dk))
    print("   R R~ = 1", GA.eq(m(R, rev(R)), ONE), "R k R~ = k", GA.eq(m(R, k, rev(R)), k), "D^2", m(Dk, Dk))
    ph = lambda cc, ss: add(GA.sc(cc), scal(ss, I4))
    w_half = [s for s in (1, -1) if all(GA.eq(m(R, a), m(ph(ca, s * sa), a)) for a in Sk)]
    ct, st = ca * ca - sa * sa, 2 * ca * sa
    w_one = [s for s in (1, -1) if all(GA.eq(m(R, f, rev(R)), m(ph(ct, s * st), f)) for f in Pk)]
    print("   phase on S_k: exp(%s I4 theta/2)" % w_half, " on P_k: exp(%s I4 theta)" % w_one, "(theta: cos 7/25)")
    # null rotations
    for (c1, c2) in ((1, 0), (0, 1), (2, -3)):
        v = add(scal(c1, m1), scal(c2, m2))
        Rv = add(ONE, scal(F(1, 2), m(k, v)))
        assert GA.eq(m(Rv, rev(Rv)), ONE) and GA.eq(m(Rv, k, rev(Rv)), k)
        assert all(GA.eq(m(Rv, a), a) for a in Sk) and all(GA.eq(m(Rv, f, rev(Rv)), f) for f in Pk)
    print("   null rotations fix S_k and P_k pointwise: True")
    # partner
    kbar = m(g0, k, g0); ks = scal(F(1) / (4 * om * om), kbar)
    print("   partner k* : {k,k*}=1", GA.eq(add(m(k, ks), m(ks, k)), ONE), "k*^2=0", m(ks, ks) == {}, "idempotent k*k", GA.eq(m(ks, k, ks, k), m(ks, k)),
          "k(1-k*k)=0", m(k, sub(ONE, m(ks, k))) == {}, " Lambda(k) = k g0/2k0 = k k* ?", GA.eq(scal(F(1) / (2 * om), m(k, g0)), m(k, ks)))
    # partner moved by null rotation
    v = m1; Rv = add(ONE, scal(F(1, 2), m(k, v)))
    ks2 = m(Rv, ks, rev(Rv))
    print("   null rotation moves partner:", not GA.eq(ks2, ks), " k* -> k* + ", sub(ks2, ks))

# polarisation sums
print("== polarisation sums")
def stored_quad(k, A, B):
    t = -m(A, wedge(k, E[0])).get((), F(0)) * m(B, wedge(k, E[0])).get((), F(0))
    for i in (1, 2, 3):
        t += m(A, wedge(k, E[i])).get((), F(0)) * m(B, wedge(k, E[i])).get((), F(0))
    return t
for c in [(1, 0, 0, 1), (3, 2, 2, 1), (-5, 3, 0, 4), (2, 0, 0, 0), (1, 2, 0, 3), (0, 1, 1, 3)]:
    k = vec(c)
    ok = all(stored_quad(k, {a: F(1)}, {b: F(1)}) == F(-1, 2) * m({a: F(1)}, k, {b: F(1)}, k).get((), F(0)) for a in BIV for b in BIV)
    print(c, "stored quadratic = -1/2 <A k B k>_0 on all 36 pairs:", ok)
for c, (m1c, m2c) in NULLS:
    k = vec(c); m1 = vec(m1c); m2 = vec(m2c)
    ok = True
    for a in BIV:
        for b in BIV:
            A = {a: F(1)}; B = {b: F(1)}
            tr = sum(m(A, wedge(k, e)).get((), F(0)) * m(B, wedge(k, e)).get((), F(0)) for e in (m1, m2))
            ok = ok and tr == F(-1, 2) * m(A, k, B, k).get((), F(0))
    print(c, "transverse sum = -1/2 <A k B k>_0:", ok, "; k B k = 2 k^(B.k) in P_k:",
          all(in_span(m(k, {b: F(1)}, k), kernel_of(lambda x: m(k, x), BIV)) for b in BIV))
