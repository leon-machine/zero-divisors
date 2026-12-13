"""K2: the degree-4 polarisation sum of the two transverse trace-free directions and locality."""
from itertools import product
from core import *
from s1_momentum import riem, nplus, ncross, NULLS, mdot

def P2(k, A, B):
    kv = vec(k)
    out = -sp(A, wedge(kv, E[0])) * sp(B, wedge(kv, E[0]))
    for i in (1, 2, 3):
        out += sp(A, wedge(kv, E[i])) * sp(B, wedge(kv, E[i]))
    return out

def IB(B):
    return m(I4, B)

def P4_a(k, A, B, C, D):
    return F(1, 4) * (P2(k, A, C) * P2(k, B, D) + P2(k, A, D) * P2(k, B, C) - P2(k, A, B) * P2(k, C, D))

def P4_b(k, A, B, C, D):
    return F(1, 4) * (P2(k, A, C) * P2(k, B, D) - P2(k, A, IB(C)) * P2(k, B, IB(D)))

def P4_phys(k, m1, m2, A, B, C, D):
    tot = F(0)
    for H in (nplus(m1, m2), ncross(m1, m2)):
        R = riem(H, k)
        tot += sp(A, apply_map(R, B)) * sp(C, apply_map(R, D))
    return tot

ok = True
nz = 0
for k, (m1, m2) in NULLS:
    mk = tuple(-x for x in k); k2 = tuple(2 * x for x in k)
    for A, B, C, D in product(BIV, repeat=4):
        p = P4_phys(k, m1, m2, A, B, C, D)
        ok = ok and p == P4_a(k, A, B, C, D) == P4_b(k, A, B, C, D)
        ok = ok and P4_a(mk, A, B, C, D) == p and P4_a(k2, A, B, C, D) == 16 * p
        nz += p != 0
print("on the cone: sum over n+, nx equals both polynomial forms, even, degree 4:", ok, "nonzero entries", nz)

# ---- exact derivatives of N/Q^m
def padd(p, q, c=1):
    out = dict(p)
    for e, v in q.items():
        out[e] = out.get(e, 0) + c * v
    return {e: v for e, v in out.items() if v != 0}

def pmul(p, q):
    out = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0) + v1 * v2
    return {e: v for e, v in out.items() if v != 0}

def pd(p, mu):
    out = {}
    for e, v in p.items():
        if e[mu]:
            f = list(e); f[mu] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + v * e[mu]
    return out

def peval(p, x):
    tot = F(0)
    for e, v in p.items():
        t = F(v)
        for i in range(4):
            t *= F(x[i]) ** e[i]
        tot += t
    return tot

QP = {(2, 0, 0, 0): F(1), (0, 2, 0, 0): F(-1), (0, 0, 2, 0): F(-1), (0, 0, 0, 2): F(-1)}

def dfrac(N, mpow, mu):
    """d_mu (N / Q^m) = (d_mu N Q - m N d_mu Q) / Q^(m+1)"""
    return padd(pmul(pd(N, mu), QP), pmul(N, pd(QP, mu)), -mpow), mpow + 1

def deriv_f(idxs):
    """numerator and power for d_{mu1} ... d_{mur} (1/Q) (lower-index derivatives)."""
    N, mp = {(0, 0, 0, 0): F(1)}, 1
    for mu in idxs:
        N, mp = dfrac(N, mp, mu)
    return N, mp

DER = {}
def d4(x, idxs):
    key = tuple(sorted(idxs))
    if key not in DER:
        DER[key] = deriv_f(key)
    N, mp = DER[key]
    return peval(N, x) / (peval(QP, x) ** mp)

def quad(A, B):
    """coefficients M[mu][nu] of P2(k)[A,B] = sum M k^mu k^nu"""
    e = [tuple(1 if i == mu else 0 for i in range(4)) for mu in range(4)]
    M = [[F(0)] * 4 for _ in range(4)]
    for mu in range(4):
        M[mu][mu] = P2(e[mu], A, B)
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s_ = tuple(e[mu][i] + e[nu][i] for i in range(4))
            M[mu][nu] = M[nu][mu] = F(1, 2) * (P2(s_, A, B) - P2(e[mu], A, B) - P2(e[nu], A, B))
    return M

def quartic(A, B, C, D):
    """coefficient tensor of P4_a as dict over index 4-tuples."""
    MAC, MBD, MAD, MBC, MAB, MCD = quad(A, C), quad(B, D), quad(A, D), quad(B, C), quad(A, B), quad(C, D)
    T = {}
    for mu, nu, rho, sig in product(range(4), repeat=4):
        v = F(1, 4) * (MAC[mu][nu] * MBD[rho][sig] + MAD[mu][nu] * MBC[rho][sig] - MAB[mu][nu] * MCD[rho][sig])
        if v != 0:
            T[(mu, nu, rho, sig)] = v
    return T

def P4d_f(T, x, sign=1):
    """P4(sign d) f at x, d^mu = eta^{mu mu} d_mu."""
    tot = F(0)
    for idxs, v in T.items():
        up = 1
        for i in idxs:
            up *= ETA[i]
        tot += v * up * d4(x, idxs)
    return sign ** 4 * tot

def reflected(T, x):
    """P4(-d)[f(-.)](x): each derivative of y -> f(-y) carries (-1), each -d carries (-1): evaluate at -x."""
    mx = tuple(-F(c) for c in x)
    tot = F(0)
    for idxs, v in T.items():
        up = 1
        for i in idxs:
            up *= ETA[i]
        tot += v * up * ((-1) ** 4) * ((-1) ** 4) * d4(mx, idxs)
    return tot

SPACELIKE = [(0, 1, 2, 3), (1, 3, 1, 2), (F(1, 2), 2, -1, F(3, 2)), (-2, 1, 4, -3)]
# box(1/Q) = 0
print("box(1/Q) = 0 at the four points:", all(sum(ETA[mu] * d4(x, (mu, mu)) for mu in range(4)) == 0 for x in SPACELIKE))
tests = [(BIV[0], BIV[0], BIV[0], BIV[0]), (BIV[0], BIV[1], BIV[0], BIV[1]), (BIV[0], BIV[3], BIV[2], BIV[5]), (BIV[3], BIV[3], BIV[3], BIV[3])]
for (A, B, C, D) in tests:
    T = quartic(A, B, C, D)
    vals = []
    okl = True
    for x in SPACELIKE:
        t1, t2 = P4d_f(T, x), reflected(T, x)
        vals.append(t1)
        for eta, c in product((1, -1), (F(1), F(2), F(1, 2))):
            okl = okl and ((t1 + eta * c * t2 == 0) == (c == 1 and eta == -1))
        for eta in (1, -1):
            okl = okl and ((t1 - eta * t2 == 0) == (eta == 1))
    print("test", [bcomp(X).index(1) for X in (A, B, C, D)], "P4(d)(1/Q):", vals, "locality table ok:", okl)
