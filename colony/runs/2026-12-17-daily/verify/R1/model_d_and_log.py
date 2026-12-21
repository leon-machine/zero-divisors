"""R1: model D's paired term at a generic configuration (own GA code), the logarithmic profile's
fourth derivatives by the quotient rule (no complex numbers), and the identification question."""
import sys
sys.path.insert(0, '.')
from einstein_cross_term import *

k = scal(3, vec([1, 1, 0, 0])); l = scal(2, vec([1, -1, 0, 0]))
m1 = vec([0, 0, F(3, 5), F(4, 5)]); m2 = vec([0, 0, F(-4, 5), F(3, 5)])
kl = dot(k, l)

def bdotv(B, a):
    return g(scal(F(1, 2), sub(mul(B, a, S), mul(a, B, S))), 1)

def Rsym(p, h):
    return lambda B: scal(F(-1, 2), wedge(p, h(bdotv(B, p))))

def theta(p, R1, R2):
    """a . Theta(b) = (p^a) . (R1R2 + R2R1)(p^b); returns Theta as a function on basis vectors"""
    imgs = []
    for b in range(D):
        pb = wedge(p, E[b])
        v = add(R1(R2(pb)), R2(R1(pb)))
        # Theta(e_b) = sum_a e^a ((p^e_a).v)  (scalar product of bivectors)
        imgs.append(add(*[scal(mul(wedge(p, E[a]), v, S).get((), F(0)), EUP[a]) for a in range(D)] + [{}]))
    return imgs

for (q1, q2, lam) in ((F(1), F(-2), None), (F(1), F(-2), F(1, 3)), (F(2), F(3), F(-1, 2))):
    q = add(scal(q1, m1), scal(q2, m2)); Qq = dot(q, q)
    if lam is None:
        lam = -Qq / (2 * kl)
    k1 = add(q, scal(lam, k)); p = add(l, k1); Qp = dot(p, p)
    mp = [sub(m, scal(dot(m, q) / kl, k)) for m in (m1, m2)]
    outs = [nplus(*mp), ncross(*mp)]; ins = [nplus(m1, m2), ncross(m1, m2)]
    Rs = Rsym(k1, Pmap(k))
    M = [[pair_map_field(outs[a], theta(p, Rs, Rsym(l, ins[b]))) for b in range(2)] for a in range(2)]
    nq = [dot(q, n(q)) for n in ins]
    form = [[-F(1, 2) * kl ** 2 * (nq[a] * nq[b] - (F(1, 2) * Qq ** 2 if a == b else 0))
             - (F(1, 4) * kl ** 2 * Qq * Qp if a == b else 0) for b in range(2)] for a in range(2)]
    print("model D  q=(%s,%s) lam=%s Q(p)=%s  M^D=%s  formula agrees: %s" % (q1, q2, lam, Qp, M, M == form))

# ---- logarithmic profile f = -kappa log(y1^2 + y2^2), kappa = 1: f_1 = -2 y1 / r^2; quotient rule on P / r^(2n)
def pd(P, i):
    out = {}
    for (a, b), c in P.items():
        if i == 0 and a: out[(a - 1, b)] = out.get((a - 1, b), 0) + c * a
        if i == 1 and b: out[(a, b - 1)] = out.get((a, b - 1), 0) + c * b
    return {m: c for m, c in out.items() if c}
def pm(P, Q):
    out = {}
    for (a, b), c in P.items():
        for (x, y), d in Q.items():
            out[(a + x, b + y)] = out.get((a + x, b + y), 0) + c * d
    return {m: c for m, c in out.items() if c}
def padd(P, Q, s=1):
    out = dict(P)
    for m, c in Q.items(): out[m] = out.get(m, 0) + s * c
    return {m: c for m, c in out.items() if c}
R2 = {(2, 0): F(1), (0, 2): F(1)}
def drat(P, n, i):      # d_i (P / r^{2n}) = (d_i P r^2 - 2n (2 y_i) P) / r^{2n+2}
    yi = {(1, 0): F(2)} if i == 0 else {(0, 1): F(2)}
    return padd(pm(pd(P, i), R2), pm(pm(yi, P), {(0, 0): F(n)}), -1), n + 1
def deriv(seq):          # seq of indices after the first d_1 or d_2
    first = seq[0]
    P, n = ({(1, 0): F(-2)} if first == 0 else {(0, 1): F(-2)}), 1
    for i in seq[1:]:
        P, n = drat(P, n, i)
    return P, n
def ev(Pn, b):
    P, n = Pn
    return sum(c * b[0] ** a * b[1] ** bb for (a, bb), c in P.items()) / (b[0] ** 2 + b[1] ** 2) ** n
for b in ((F(1), F(2)), (F(3), F(-1)), (F(1, 2), F(1, 3))):
    d1111 = ev(deriv([0, 0, 0, 0]), b); d1122 = ev(deriv([0, 0, 1, 1]), b); d2222 = ev(deriv([1, 1, 1, 1]), b)
    d1112 = ev(deriv([0, 0, 0, 1]), b); d1222 = ev(deriv([0, 1, 1, 1]), b)
    dpp = d1111 - 2 * d1122 + d2222; dpc = 2 * (d1112 - d1222); dcc = 4 * d1122
    r4 = (b[0] ** 2 + b[1] ** 2) ** 2
    lap = ev(deriv([0, 0]), b) + ev(deriv([1, 1]), b)
    print("log profile b=%s: harmonic %s, trace-free %s, eig^2 of D^4 f * |b|^8 = %s (48^2 = 2304); half: 24^2 = %s" %
          (b, lap == 0, dpp + dcc == 0, (dpp ** 2 + dpc ** 2) * r4 ** 2, (dpp ** 2 + dpc ** 2) * r4 ** 2 / 4))
