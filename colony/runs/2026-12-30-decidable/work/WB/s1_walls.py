"""Scratch S1 (WB): the two walls on L(4,1) x S^2, signature (4,2). Exact arithmetic."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../../lib"))
from fractions import Fraction as F
import GA
from GA import congruence_signature, mul, add, gen, sc, scal, reverse

E3 = (1, 1, 1)
def det(M):
    M = [list(map(F, r)) for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            M[r] = [M[r][j] - f * M[i][j] for j in range(n)]
    return d
def rotor(w, x, y, z):
    return add(sc(w), scal(x, {(1, 2): F(1)}), scal(-y, {(0, 2): F(1)}), scal(z, {(0, 1): F(1)}))
B = {(1, 2): F(1)}
def adjoint(R):
    n2 = mul(R, reverse(R), E3); r = n2.get((), F(0))
    O = [[F(0)] * 3 for _ in range(3)]
    for b in range(3):
        v = mul(mul(R, gen(b), E3), reverse(R), E3)
        for a in range(3): O[a][b] = v.get((a,), F(0)) / r
    return O
SAMPLES = [(1, 0, 0, 0), (1, 2, 0, 1), (2, -1, 1, 3), (0, 1, 1, 1), (3, 1, -2, 0), (1, 1, 2, -3), (0, 0, 1, 2)]
# rational points of S^2 by stereographic projection
def sph(u, v):
    d = 1 + u*u + v*v
    return (F(2*u)/d, F(2*v)/d, (F(1) - u*u - v*v)/d)
ZS = [sph(F(0), F(0)), sph(F(1), F(0)), sph(F(1,2), F(-2)), sph(F(3), F(1,3)), (F(0), F(0), F(-1)), sph(F(-2,5), F(7,3))]

# least module S = Cl(3,0) p, p = (1+e3)/2, basis b = (p, e1 p, e2 p, e1e2 p), product <b~ c>_0 = delta/2
p = add(sc(F(1, 2)), scal(F(1, 2), gen(2)))
basis = [p, mul(gen(0), p, E3), mul(gen(1), p, E3), mul(mul(gen(0), gen(1), E3), p, E3)]
def sprod(a, b):
    return mul(reverse(a), b, E3).get((), F(0))
assert [[sprod(a, b) for b in basis] for a in basis] == [[F(1,2) if i == j else 0 for j in range(4)] for i in range(4)]
def zmat(z):
    """2 <b_i~ z b_j>_0 : matrix of left multiplication by z in the orthonormalised basis (symmetric, square 1)."""
    zz = add(scal(z[0], gen(0)), scal(z[1], gen(1)), scal(z[2], gen(2)))
    return [[2 * sprod(a, mul(zz, b, E3)) for b in basis] for a in basis]
for z in ZS:
    Z = zmat(z)
    assert all(Z[i][j] == Z[j][i] for i in range(4) for j in range(4))
    assert [[sum(Z[i][k]*Z[k][j] for k in range(4)) for j in range(4)] for i in range(4)] == [[1 if i==j else 0 for j in range(4)] for i in range(4)]
    assert congruence_signature(Z) == (2, 2, 0)
print("position vector on least module: symmetric involution of signature (2,2) at", len(ZS), "points")

def bil(M, u, v): return sum(u[i] * M[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))

# coordinates of T*M: (sigma1, sigma2, sigma3, X1, X2, X3)
def GA_wall(O, t):
    """wall A: (I - (1-t) l l^T) on sigma, diag(-1,-1,+1) on X."""
    l = O[1]
    G = [[F(0)] * 6 for _ in range(6)]
    for c in range(3):
        for d in range(3): G[c][d] = (1 if c == d else 0) - (1 - t) * l[c] * l[d]
    G[3][3] = G[4][4] = F(-1); G[5][5] = F(1)
    return G
def frameB(O):
    """rows: O1.sigma, X1, X2, X3 (the four directions carrying the module), then O3.sigma, O2.sigma, as vectors in R^6."""
    e = lambda i: [F(1) if j == i else F(0) for j in range(6)]
    return [list(O[0]) + [F(0)]*3, e(3), e(4), e(5), list(O[2]) + [F(0)]*3, list(O[1]) + [F(0)]*3]
def GB_wall(O, z, t):
    """wall B: -z on the module block span(O1.sigma, X1, X2, X3), +1 on O3.sigma, t on O2.sigma."""
    fr = frameB(O); Z = zmat(z)
    blk = [[F(0)] * 6 for _ in range(6)]
    for i in range(4):
        for j in range(4): blk[i][j] = -Z[i][j]
    blk[4][4] = F(1); blk[5][5] = t
    # G = fr^T blk fr (fr orthogonal: columns are the dual frame)
    return [[sum(fr[a][i] * blk[a][b] * fr[b][j] for a in range(6) for b in range(6)) for j in range(6)] for i in range(6)]

for s in SAMPLES:
    R = rotor(*s); O = adjoint(R); OB = adjoint(mul(B, R, E3))
    for z in ZS:
        for t in [F(1), F(1,3), F(0), F(-1,2)]:
            GA_, GB_ = GA_wall(O, t), GB_wall(O, z, t)
            assert GA_wall(OB, t) == GA_ and GB_wall(OB, z, t) == GB_       # single valued on L(4,1) x S^2
            assert det(GA_) == t and det(GB_) == t                           # simple zero: tame, same counting fn
            sig = (4, 2, 0) if t > 0 else ((3, 2, 1) if t == 0 else (3, 3, 0))
            assert congruence_signature(GA_) == sig and congruence_signature(GB_) == sig, (congruence_signature(GA_), congruence_signature(GB_))
            if t == 0:
                th = list(O[1]) + [F(0)]*3
                assert all(sum(GA_[i][j]*th[j] for j in range(6)) == 0 for i in range(6))
                assert all(sum(GB_[i][j]*th[j] for j in range(6)) == 0 for i in range(6))
print("walls A and B: single valued, det = t, signatures (4,2)|(3,3), radical O2.sigma on both")

# ---- wall A, two rungs. T_2 basis: sigma(3), X(3), r1..r4 (rungs: a1,a2,b1,b2 any fixed basis)
def h1_A(O, t):
    h = [[F(0)] * 10 for _ in range(10)]
    G = GA_wall(O, t)
    for i in range(6):
        for j in range(6): h[i][j] = G[i][j]
    for i in range(2): h[6+i][8+i] = h[8+i][6+i] = F(1)
    return h
def wallform_A(O):
    l = O[1]
    h = [[F(0)] * 10 for _ in range(10)]
    for c in range(3):
        for d in range(3): h[c][d] = (1 if c == d else 0) - l[c] * l[d]
    h[3][3] = h[4][4] = F(-1); h[5][5] = F(1)
    h[6][6] = F(1)                                         # r1 positive
    for b in range(3):
        for d in range(3): h[7+b][7+d] = O[0][b]*O[0][d] - O[2][b]*O[2][d]   # g1 +, g2 null, g3 -
    for c in range(3):
        for b in range(3): h[c][7+b] = h[7+b][c] = l[c] * O[1][b]             # theta . g2 = 1
    return h
for s in SAMPLES:
    R = rotor(*s); O = adjoint(R); OB = adjoint(mul(B, R, E3))
    h0 = wallform_A(O)
    assert wallform_A(OB) == h0
    assert [row[:6] for row in h0[:6]] == GA_wall(O, F(0))
    assert congruence_signature(h0) == (6, 4, 0) == congruence_signature(h1_A(O, F(1)))
    def nfr(OO):
        X1 = [F(0)]*3 + [F(1), F(0), F(0)] + [F(0)]*4
        X2 = [F(0)]*3 + [F(0), F(1), F(0)] + [F(0)]*4
        th_g2 = list(OO[1]) + [F(0)]*3 + [F(0)] + [-x for x in OO[1]]
        g3 = [F(0)]*7 + list(OO[2])
        n = [X2, th_g2, g3]
        f = [[sum(OO[b][a] * n[b][i] for b in range(3)) for i in range(10)] for a in range(3)]
        return [X1] + f
    f, fB = nfr(O), nfr(OB)
    assert f == fB
    gram = [[bil(h0, x, y) for y in f] for x in f]
    assert congruence_signature(gram) == (0, 4, 0)
print("wall A: two-rung wall form single valued, restricts to G, signature (6,4), global negative 4-frame; range 5 <= 10-4-1 =", 10-4-1)

# ---- wall B, three rungs. T_3 basis: sigma(3), X(3), r1..r6 ; g_a = sum_b O_ab r_{3+b}
def wallform_B(O, z):
    h = [[F(0)] * 12 for _ in range(12)]
    G0 = GB_wall(O, z, F(0))
    for i in range(6):
        for j in range(6): h[i][j] = G0[i][j]
    h[6][6] = F(-1); h[7][7] = h[8][8] = F(1)             # r1 negative, r2, r3 positive
    for b in range(3):
        for d in range(3): h[9+b][9+d] = O[0][b]*O[0][d] - O[2][b]*O[2][d]
    for c in range(3):
        for b in range(3): h[c][9+b] = h[9+b][c] = O[1][c] * O[1][b]
    return h
def h1_B(O, z, t):
    h = [[F(0)] * 12 for _ in range(12)]
    G = GB_wall(O, z, t)
    for i in range(6):
        for j in range(6): h[i][j] = G[i][j]
    for i in range(3): h[6+i][9+i] = h[9+i][6+i] = F(1)
    return h
for s in SAMPLES[:5]:
    R = rotor(*s); O = adjoint(R); OB = adjoint(mul(B, R, E3))
    for z in ZS:
        h0 = wallform_B(O, z)
        assert wallform_B(OB, z) == h0
        assert [row[:6] for row in h0[:6]] == GB_wall(O, z, F(0))
        assert congruence_signature(h0) == (7, 5, 0) == congruence_signature(h1_B(O, z, F(1)))
        def nfr(OO):
            r1 = [F(0)]*6 + [F(1)] + [F(0)]*5
            th_g2 = list(OO[1]) + [F(0)]*6 + [-x for x in OO[1]]
            g3 = [F(0)]*9 + list(OO[2])
            n = [r1, th_g2, g3]
            return [[sum(OO[b][a] * n[b][i] for b in range(3)) for i in range(12)] for a in range(3)]
        f, fB = nfr(O), nfr(OB)
        assert f == fB
        gram = [[bil(h0, x, y) for y in f] for x in f]
        assert congruence_signature(gram) == (0, 3, 0)
        # the nu part: h0 restricted to the module block is -z; f is orthogonal to the whole of T*M's V1 part
        fr = frameB(O)
        for a in range(3):
            for i in range(5):
                v = fr[i] + [F(0)]*6
                assert bil(h0, f[a], v) == 0
print("wall B: three-rung wall form single valued, restricts to G, signature (7,5), negative bundle = nu + trivial rank 3; range 5 <=", 12-5-1)
