"""I2 scratch: model D's cross term between a plane-fronted shock component and a probe wave, on shell.

Stored formula (four-models result, clause (viii)): for two waves eps1 e^{k1.x}, eps2 e^{k2.x} the bilinear part of
Theta at p = k1 + k2 is a.Theta_p(b) = (p ^ a).(R1 R2 + R2 R1)(p ^ b), R_j = R_{k_j}[eps_j],
R_k[h](B) = -1/2 k ^ h(B . k).
Shock component: h_s(a) = (a.k) k at momentum k1 = q + lam k (q transverse); probe eps in N_l at k2 = l;
outgoing p = l + q + lam k null  <=>  lam = -Q(q) / (2 k.l).  Pair Theta_p with the outgoing N_p.
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'lib')
import GA
from GA import add, mul, scal, sub

S = GA.sig(1, 3)
ETA = (1, -1, -1, -1)
E = [GA.gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
H = F(1, 2)


def vec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)] + [{}])


def g(x, r):
    return {b: v for b, v in x.items() if len(b) == r and v != 0}


def dot(a, b):
    return GA.dot(a, b, S)


def wedge(a, b):
    return g(scal(H, sub(mul(a, b, S), mul(b, a, S))), 2)


def bdotv(B, a):
    return g(scal(H, sub(mul(B, a, S), mul(a, B, S))), 1)


def sp(A, B):
    return mul(A, B, S).get((), F(0))


def curv(k, h):
    return lambda B: scal(-H, wedge(k, h(bdotv(B, k))))


def theta(p, R1, R2, a, b):
    pb = wedge(p, b)
    v = add(R1(R2(pb)), R2(R1(pb)))
    return sp(wedge(p, a), v)          # (p^a).X = <(p^a) X>_0 up to the store's sign convention


def npol(m1, m2):
    plus = lambda a: sub(scal(dot(a, m1), m1), scal(dot(a, m2), m2))
    cross = lambda a: add(scal(dot(a, m1), m2), scal(dot(a, m2), m1))
    return plus, cross


def pair(eps, T):
    """sum_a eps(e_a) . T(e^a) with T given as a bilinear function T(a, b)."""
    return sum(T(eps(E[i]), REC[i]) for i in range(4))


k = vec((1, 0, 0, 1))
for omega, q1, q2 in ((1, 1, 0), (1, 0, 1), (2, 1, 1), (1, 2, 1), (3, 1, -2), (1, 3, 4)):
    l = vec((omega, 0, 0, -omega))
    q = vec((0, q1, q2, 0))
    kl = dot(k, l)
    lam = -dot(q, q) / (2 * kl)
    k1 = add(q, scal(lam, k))
    p = add(l, k1)
    assert dot(p, p) == 0 and dot(l, l) == 0
    m1, m2 = vec((0, 1, 0, 0)), vec((0, 0, 1, 0))
    m1p = add(m1, scal(-dot(m1, p) / dot(k, p), k))
    m2p = add(m2, scal(-dot(m2, p) / dot(k, p), k))
    assert dot(m1p, p) == 0 and dot(m2p, p) == 0 and dot(m1p, m2p) == 0 and dot(m1p, m1p) == -1
    hs = lambda a: scal(dot(a, k), k)
    Rs = curv(k1, hs)
    ins = npol(m1, m2)
    outs = npol(m1p, m2p)
    M = []
    for eo in outs:
        row = []
        for ei in ins:
            Rp = curv(l, ei)
            row.append(pair(eo, lambda a, b: theta(p, Rs, Rp, a, b)))
        M.append(row)
    tr = M[0][0] + M[1][1]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    # conservation: Theta_p(p, b) = 0
    Rp = curv(l, ins[0])
    cons = all(theta(p, Rs, Rp, p, REC[i]) == 0 for i in range(4))
    qq = -dot(q, q)
    print("omega", omega, "q", (q1, q2), "matrix", M, "trace", tr, "det", det, "conserved", cons,
          " det/(kl^4 |q|^8):", det / (kl ** 4 * qq ** 4), " M/(kl^2):", [[x / kl ** 2 for x in r] for r in M])
