"""Scratch: second-order Born tensor of a scalar line from the stored Lagrangian. Exact."""
import sys
sys.path.insert(0, "/home/claude/phys-graph/lib")
from fractions import Fraction as F
from GA import QI
ETA = [1, -1, -1, -1]
I = QI(0, 1)
def q(x): return x if isinstance(x, QI) else QI(F(x), 0)
def dot(u, w): 
    s = q(0)
    for i in range(4): s = s + q(u[i]) * q(w[i]) * ETA[i]
    return s
def vadd(u, w): return tuple(q(a) + q(b) for a, b in zip(u, w))
def vsc(c, u): return tuple(q(c) * q(a) for a in u)
def kadd(*ks): return tuple(sum(k[i] for k in ks) for i in range(4))

# so(3) in a skew basis: T'_a = sum_b B[a][b] L_b, L_b the standard generators (L_b)_{ij} = -eps_{bij}
def eps(i, j, k): return F((i - j) * (j - k) * (k - i), 2)
L = [[[-eps(b, i, j) for j in range(3)] for i in range(3)] for b in range(3)]
B = [[1, 1, 0], [0, 2, 1], [1, 0, 3]]
def madd(A, C): return [[A[i][j] + C[i][j] for j in range(3)] for i in range(3)]
def msc(c, A): return [[c * A[i][j] for j in range(3)] for i in range(3)]
def mmul(A, C): return [[sum(A[i][k] * C[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
Z = [[F(0)] * 3 for _ in range(3)]
X = []
for a in range(3):
    M = Z
    for b in range(3): M = madd(M, msc(F(B[a][b]), L[b]))
    X.append(M)
def comm(A, C): return madd(mmul(A, C), msc(-1, mmul(C, A)))
# structure constants f[a][b][c]: [X_a, X_b] = f_ab^c X_c ; solve by linear algebra on the 3 independent matrices
import GA
def coords(M):
    # M = sum c_c X_c, solve using entries (0,1),(0,2),(1,2)
    rows = [[X[c][i][j] for c in range(3)] for (i, j) in ((0, 1), (0, 2), (1, 2))]
    rhs = [M[i][j] for (i, j) in ((0, 1), (0, 2), (1, 2))]
    sol = GA.field_solve([[QI(x) for x in r] for r in rows], [QI(x) for x in rhs])
    return [s.re for s in sol]
f = [[coords(comm(X[a], X[b])) for b in range(3)] for a in range(3)]
# invariant form kappa_ab = -(1/2) tr(X_a X_b) * c0
def tr(M): return sum(M[i][i] for i in range(3))
C0 = F(1, 4)
kap = [[-C0 * tr(mmul(X[a], X[b])) / 2 for b in range(3)] for a in range(3)]
flow = [[[sum(f[a][b][d] * kap[d][c] for d in range(3)) for c in range(3)] for b in range(3)] for a in range(3)]
assert all(flow[a][b][c] == -flow[a][c][b] == flow[b][c][a] for a in range(3) for b in range(3) for c in range(3))
kinv_rows = GA.field_solve  # invert kappa column by column
def kap_solve(rhs): return GA.field_solve([[QI(x) for x in r] for r in kap], rhs)

def gauge_source(A1, k1, A2, k2, coef=F(1)):
    """j_a^nu at wavevector k1+k2 from the cross terms of two modes A[a] = 4-vector, e^{I k.x}. order g (g=1)."""
    qv = kadd(k1, k2)
    out = []
    for a in range(3):
        tot = tuple(q(0) for _ in range(4))
        for (Ab, kb, Ac, kc) in ((A1, k1, A2, k2), (A2, k2, A1, k1)):
            for b in range(3):
                for c in range(3):
                    fc = flow[a][b][c]
                    if fc == 0: continue
                    # A^b_mu d^mu A^c nu = I (Ab.kc) Ac ; -A^b_mu d^nu A^c mu = -I kc (Ab.Ac); d_mu(A^b mu A^c nu) = I (q.Ab) Ac
                    t = vadd(vsc(I * dot(Ab[b], kc), Ac[c]), vsc(-I * dot(Ab[b], Ac[c]), kc))
                    t = vadd(t, vsc(I * dot(qv, Ab[b]), Ac[c]))
                    tot = vadd(tot, vsc(-coef * fc, t))
        out.append(tot)
    return out, qv

def apply_X(Avec_by_colour, vec_fn, phi):
    """sum_a c_a X_a phi with c_a scalars"""
    res = [q(0)] * 3
    for a in range(3):
        c = vec_fn(Avec_by_colour[a])
        for i in range(3):
            for j in range(3):
                res[i] = res[i] + c * X[a][i][j] * phi[j]
    return res

def scalar_source1(A, kA, phi, kphi):
    """-[d_mu(A^mu phi) + A^mu d_mu phi] on modes: -I[(k.A)+(kphi.A)] X phi, k = kA+kphi"""
    k = kadd(kA, kphi)
    return apply_X(A, lambda Aa: -I * (dot(k, Aa) + dot(kphi, Aa)), phi), k

def scalar_source2(A1, A2, phi):
    """- (A1.A2 + A2.A1) phi cross term: -(X_a X_b + X_b X_a) (A1^a . A2^b) phi"""
    res = [q(0)] * 3
    for a in range(3):
        for b in range(3):
            c = dot(A1[a], A2[b])
            M = madd(mmul(X[a], X[b]), mmul(X[b], X[a]))
            for i in range(3):
                for j in range(3):
                    res[i] = res[i] - c * M[i][j] * phi[j]
    return res

def born(p, pp, k1, k2, a, b, u, w, m2, phi0, lam_scale=F(1)):
    """amputated order-g^2 source at wavevector -p' ; incoming scalar e^{-I p x}; quanta e^{+I k x}."""
    A1 = [u if c == a else (0, 0, 0, 0) for c in range(3)]
    A2 = [w if c == b else (0, 0, 0, 0) for c in range(3)]
    kphi = tuple(-x for x in p)
    def prop_scalar(src, k):   # (box + m2) -> (-k^2 + m2)
        d = m2 - dot(k, k)
        return [s / d for s in src]
    s1, ka = scalar_source1(A1, k1, phi0, kphi); ph1 = prop_scalar(s1, ka)
    s2, kb = scalar_source1(A2, k2, phi0, kphi); ph2 = prop_scalar(s2, kb)
    t1, kf = scalar_source1(A2, k2, ph1, ka)
    t2, kf2 = scalar_source1(A1, k1, ph2, kb)
    assert kf == kf2 == tuple(-x for x in pp)
    ct = scalar_source2(A1, A2, phi0)
    j, qv = gauge_source(A1, k1, A2, k2, lam_scale)
    # kappa_ab box A^b = j_a ; box -> -q^2
    A2nd = []
    cols = [kap_solve([j[a_][nu] for a_ in range(3)]) for nu in range(4)]
    for c in range(3):
        A2nd.append(tuple(cols[nu][c] / (-dot(qv, qv)) for nu in range(4)))
    t3, kf3 = scalar_source1(A2nd, qv, phi0, kphi)
    return [t1[i] + t2[i] + ct[i] + t3[i] for i in range(3)]

def stored(p, pp, k1, k2, a, b, u, w, phi0, lam=F(-1)):
    P = kadd(p, pp); q2 = 2 * dot(k1, k2)
    two = lambda v: tuple(2 * x for x in v)
    tau1 = dot(kadd(two(p), tuple(-x for x in k1)), u) * dot(kadd(two(pp), k2), w) / (-2 * dot(p, k1))
    tau2 = dot(kadd(two(pp), k1), u) * dot(kadd(two(p), tuple(-x for x in k2)), w) / (-2 * dot(p, k2))
    sig = (-dot(P, u) * dot(kadd(two(k1), k2), w) + dot(P, kadd(k1, tuple(-x for x in k2))) * dot(u, w)
           + dot(kadd(k1, two(k2)), u) * dot(P, w)) / q2
    Xa, Xb = X[a], X[b]
    def qm(c, M): return [[c * M[i][j] for j in range(3)] for i in range(3)]
    M = [[q(0)] * 3 for _ in range(3)]
    parts = [(tau1, mmul(Xb, Xa)), (tau2, mmul(Xa, Xb)), (-dot(u, w), madd(mmul(Xa, Xb), mmul(Xb, Xa))), (q(lam) * sig, comm(Xa, Xb))]
    res = [q(0)] * 3
    for c, Mx in parts:
        for i in range(3):
            for j in range(3):
                res[i] = res[i] + c * Mx[i][j] * phi0[j]
    return res

p = (5, 1, 2, 2); pp = (-5, 1, 2, 2); k1 = (5, 3, 4, 0); k2 = (5, -3, -4, 0)
m2 = dot(p, p); assert dot(pp, pp) == m2 and kadd(pp, k1, k2) == p
print("m2", m2)
phi0 = [q(1), q(2), q(-1)]
ok = True
for a in range(3):
    for b in range(3):
        for u, w in (((1, 2, 0, 3), (2, -1, 1, 1)), ((0, 1, 0, 0), (0, 0, 0, 1)), (k1, (1, 1, 1, 1))):
            l = born(p, pp, k1, k2, a, b, u, w, m2, phi0)
            r = stored(p, pp, k1, k2, a, b, u, w, phi0)
            if not all(x == y for x, y in zip(l, r)):
                ok = False; print("MISMATCH", a, b, [str(x) for x in l], [str(y) for y in r])
print("born == stored (lam=-1):", ok)
l = born(p, pp, k1, k2, 0, 1, (1, 2, 0, 3), (2, -1, 1, 1), m2, phi0, lam_scale=F(2))
r = stored(p, pp, k1, k2, 0, 1, (1, 2, 0, 3), (2, -1, 1, 1), phi0, lam=F(-2))
print("scaled cubic -> lam=-2:", all(x == y for x, y in zip(l, r)))
