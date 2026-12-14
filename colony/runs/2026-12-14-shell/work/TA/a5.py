from h import *
g0 = E[0]
s1 = m(E[1], E[0]); s3 = m(E[3], E[0]); Is3 = m(I4, s3)
qp = scal(F(1, 2), add(ONE, s3)); qm = scal(F(1, 2), sub(ONE, s3))
def wedge(a, b): return scal(F(1, 2), sub(m(a, b), m(b, a)))
def cpair(x, y):
    z = m(x, y); return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))
def comm(a, b): return sub(m(a, b), m(b, a))
def acomm(a, b): return add(m(a, b), m(b, a))

print("== (C) massive: split into a Witt pair; bracket identity")
# Weyl spinors psi in Cl^+ q_+ ; k_psi = psi g0 psi~
basis_p = []
for b in EVEN:
    x = m({b: F(1)}, qp)
    if x and span_rank(basis_p + [x]) > len(basis_p): basis_p.append(x)
print("dim Cl^+ q_+", len(basis_p))
def spin(coeffs): return add(*[scal(c, x) for c, x in zip(coeffs, basis_p) if c != 0])
samples = [((1, 0, 0, 0), (0, 0, 1, 0)), ((1, 2, 0, -1), (0, 1, 3, 1)), ((2, -1, 1, 1), (1, 1, 0, 2)), ((1, 0, 0, 0), (3, 0, 0, 0)), ((1, 1, 1, 1), (2, 0, -1, 3))]
for c1, c2 in samples:
    p1, p2 = spin(c1), spin(c2)
    k1 = m(p1, g0, rev(p1)); k2 = m(p2, g0, rev(p2))
    assert grades(k1) == [1] and m(k1, k1) == {} and m(k1, p1) == {} and m(k2, p2) == {}
    br = m(rev(p1), p2)            # in q_- Cl^+ q_+ = span{1, I4} s1 q_+
    base = m(s1, qp)
    # solve br = (a + b I4) s1 q_+
    # find a, b by linear algebra
    cols = [comp(base), comp(m(I4, base))]
    M = [[cols[j][i] for j in range(2)] + [comp(br)[i]] for i in range(16)]
    # least: solve via rank
    import itertools
    a_ = b_ = None
    rows = [r for r in M if any(r)]
    # gaussian
    A = [r[:] for r in rows]
    sol = None
    if span_rank([base, m(I4, base), br]) == 2 or br == {}:
        # solve 2 unknowns from two independent rows
        for r1, r2 in itertools.combinations(rows, 2):
            det = r1[0] * r2[1] - r1[1] * r2[0]
            if det != 0:
                a_ = (r1[2] * r2[1] - r1[1] * r2[2]) / det; b_ = (r1[0] * r2[2] - r1[2] * r2[0]) / det; break
        if br == {}: a_, b_ = F(0), F(0)
    ksum = add(k1, k2); Qk = m(ksum, ksum).get((), F(0))
    dot12 = GA.dot(k1, k2, S)
    anti = GA.eq(m(rev(p2), p1), scal(-1, br))
    print(c1, c2, "bracket z =", (a_, b_), "|z|^2", None if a_ is None else a_ * a_ + b_ * b_, " 2 k1.k2 =", 2 * dot12, " Q(k1+k2) =", Qk, "antisym", anti)
print("== Witt pair of a massive k:  k/m = a + a*")
for c, mm, c1 in [((5, 3, 0, 0), 4, None), ((5, 0, 0, 3), 4, None), ((3, 2, 2, 0), 1, None)]:
    k = vec(c)
    # find null k1 with k.k1 = m^2/2 : search small rationals
    found = None
    for cand in [(F(a), F(b), F(cc), F(d)) for a in range(1, 6) for b in range(-4, 5) for cc in range(-4, 5) for d in range(-4, 5)]:
        if Q(cand) == 0:
            t = F(mm * mm, 2) / mdot(c, cand) if mdot(c, cand) != 0 else None
            if t:
                k1 = tuple(t * x for x in cand); found = k1; break
    k1 = vec(found); k2 = sub(k, k1)
    a = scal(F(1, mm), k1); ast = scal(F(1, mm), k2)
    e = scal(F(1, 2), add(ONE, scal(F(1, mm), k)))
    print(c, mm, "k1", found, "k2 null", m(k2, k2) == {}, "{a,a*} =", acomm(a, ast), " a a* e:", GA.eq(scal(F(1,2), add(ONE, a, ast)), e),
          " [a,a*]^2 =", m(comm(a, ast), comm(a, ast)))

print("== (D) element level at a null pair")
for c, (m1c, m2c) in [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))), ((3, 2, 2, 1), ((0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3))))]:
    k = vec(c); m1 = vec(m1c); m2 = vec(m2c); om = F(c[0])
    ks = scal(F(1) / (4 * om * om), m(g0, k, g0))
    B = comm(k, ks)
    print(c, "{k,k*} =", acomm(k, ks), " [k,k*] = B, grades", grades(B), "B^2 =", m(B, B))
    f = m(k, m1); fs = m(ks, m1)
    print("   f = k m1, f* = k* m1: f^2", m(f, f), "f*^2", m(fs, fs), "{f,f*} =", acomm(f, fs), " [f,f*] = ", "-B" if GA.eq(comm(f, fs), scal(-1, B)) else ("B" if GA.eq(comm(f, fs), B) else comm(f, fs)))
    f2 = m(k, m2)
    print("   {k m2, f*} =", acomm(f2, fs), "  (f|f*) =", cpair(f, fs), " P_k P_k = 0:", all(m(x, y) == {} for x in (f, f2) for y in (f, f2)))
    # helicity two: W = (f|.) f, W* = (f*|.) f* as real 6x6 on bivectors
    def cmul(z, X): return add(scal(z[0], X), scal(z[1], m(I4, X)))
    def Wmap(g): return lambda X: cmul(cpair(g, X), g)
    def mat(fn): 
        cols = [comp(fn({b: F(1)}), BIV) for b in BIV]
        return [[cols[j][i] for j in range(6)] for i in range(6)]
    def mm_(A_, B_): return [[sum(A_[i][l] * B_[l][j] for l in range(6)) for j in range(6)] for i in range(6)]
    W, Ws = mat(Wmap(f)), mat(Wmap(fs))
    AC = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(mm_(W, Ws), mm_(Ws, W))]
    CM = [[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(mm_(W, Ws), mm_(Ws, W))]
    isscalar = lambda M_: all(M_[i][j] == (M_[0][0] if i == j else 0) for i in range(6) for j in range(6))
    print("   helicity two: {W,W*} scalar?", isscalar(AC), "rank", rank(AC), "trace", sum(AC[i][i] for i in range(6)), "| [W,W*] scalar?", isscalar(CM), "rank", rank(CM), "trace", sum(CM[i][i] for i in range(6)))
    # distinct null momenta
k1 = vec((1, 0, 0, 1)); k2 = vec((3, 2, 2, 1))
print("== distinct null momenta: {k1,k2} =", acomm(k1, k2))
