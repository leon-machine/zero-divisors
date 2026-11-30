"""Covariance of powers of the flat wave operator under special conformal maps; the Thomas operator twice;
the Robertson-Walker identity for the trace."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA

ETA = [1, -1, -1, -1]
# polynomials in x^0..x^3: dict exponent-tuple -> Fraction
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, F(0)) + s * v
        if r[k] == 0:
            del r[k]
    return r
def pscal(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            r[k] = r.get(k, F(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}
def pd(p, i):
    r = {}
    for k, v in p.items():
        if k[i] > 0:
            kk = list(k); kk[i] -= 1
            r[tuple(kk)] = r.get(tuple(kk), F(0)) + v * k[i]
    return r
def X(i):
    k = [0, 0, 0, 0]; k[i] = 1
    return {tuple(k): F(1)}
def box(p):
    r = {}
    for i in range(4):
        r = padd(r, pscal(ETA[i], pd(pd(p, i), i)))
    return r
def boxj(p, j):
    for _ in range(j):
        p = box(p)
    return p
def euler(p):   # x . grad
    r = {}
    for i in range(4):
        r = padd(r, pmul(X(i), pd(p, i)))
    return r
QX = {}
for i in range(4):
    QX = padd(QX, pscal(ETA[i], pmul(X(i), X(i))))
def K(b, delta, f):
    """special conformal generator on a scalar of scaling dimension delta (weight w = -delta), lower index b:
    K_b f = 2 x_b (x.grad f) - Q(x) d_b f + 2 delta x_b f, x_b = eta_bb x^b, d_b = d/dx^b."""
    xb = pscal(ETA[b], X(b))
    return padd(padd(pscal(2, pmul(xb, euler(f))), pmul(QX, pd(f, b)), -1), pscal(2 * delta, pmul(xb, f)))
# a generic polynomial of degree 6
import itertools
def generic(deg, seed):
    p = {}
    n = seed
    for k in itertools.product(range(deg + 1), repeat=4):
        if sum(k) <= deg:
            n = (n * 7 + 3) % 11
            if n:
                p[k] = F(n - 5, 1 + (sum(k) % 3)) if n != 5 else F(2)
    return p
f = generic(6, 4)
ok = True
for j in (1, 2, 3):
    for delta in (F(-1), F(0), F(1), F(2), F(1, 2)):
        for b in range(4):
            lhs = padd(boxj(K(b, delta, f), j), K(b, delta + 2 * j, boxj(f, j)), -1)
            rhs = pscal(4 * j * (delta + j - 2), pd(boxj(f, j - 1), b))
            ok = ok and lhs == rhs
print("box^j K^(delta) - K^(delta+2j) box^j = 4 j (delta + j - 2) d_b box^(j-1):", ok)
# residual nonzero unless delta = 2 - j
res = {(j, d): padd(boxj(K(0, d, f), j), K(0, d + 2 * j, boxj(f, j)), -1) != {} for j in (1, 2) for d in (F(0), F(1))}
print("nonzero residual (j, delta):", res)

# Thomas operator twice on weight zero, flat chart. Tractor T = s n_inf + mu + r n_0 held as (s, [mu_0..mu_3], r),
# mu a vector with upper components; a.mu = eta_aa mu^a. Connection: nabla_a T = d_a T + a (n_inf.T) - n_inf (a.T),
# with n_0.n_inf = 1: n_inf.T = r, a.T = eta_aa mu^a  -> (d_a s - eta_aa mu^a, d_a mu + r e_a, d_a r)
def nabla(a, T):
    s, mu, r = T
    s2 = padd(pd(s, a), pscal(ETA[a], mu[a]), -1)
    mu2 = [pd(m, a) for m in mu]
    mu2[a] = padd(mu2[a], r)
    return (s2, mu2, pd(r, a))
def tbox(T):
    s = {}; mu = [{}, {}, {}, {}]; r = {}
    for a in range(4):
        T2 = nabla(a, nabla(a, T))
        s = padd(s, pscal(ETA[a], T2[0])); r = padd(r, pscal(ETA[a], T2[2]))
        mu = [padd(mu[i], pscal(ETA[a], T2[1][i])) for i in range(4)]
    return (s, mu, r)
def thomas_density(sig, w, n=4):
    # (w(n+2w-2) sigma, (n+2w-2) grad sigma, -(box sigma)) on the flat chart (J = 0); grad with upper index
    c = n + 2 * w - 2
    grad = [pscal(ETA[i] * c, pd(sig, i)) for i in range(4)]
    return (pscal(w * c, sig), grad, pscal(-1, box(sig)))
D1 = thomas_density(f, 0)
B = tbox(D1)
print("top and middle slots of box(D sigma) vanish:", B[0] == {} and all(m == {} for m in B[1]),
      "; bottom slot = -box^2 sigma:", B[2] == pscal(-1, boxj(f, 2)))
# at the conformal weight w = -1 the Thomas operator is -n_0 box (the stored display at n + 2w - 2 = 0)
D2 = thomas_density(f, -1)
print("w=-1: top, middle zero:", D2[0] == {} and all(m == {} for m in D2[1]))
# first application lands at weight -1: the scale-free second-order operator on weight zero does not exist:
# check frozen-point contraction instead: I.D sigma with I = n_inf (flat scale): n_inf . (D sigma) = bottom slot coefficient
print("flat-scale contraction I.D sigma = -box sigma:", D1[2] == pscal(-1, box(f)))

# Robertson-Walker identity in conformal time, series about eta0: a = sum a_n (eta-eta0)^n
N = 9
a = [F(3), F(1, 2), F(-1, 3), F(2, 5), F(1, 7), F(-1, 4), F(1, 9), F(2, 11), F(1, 13)]
def d(x): return [x[k + 1] * (k + 1) for k in range(len(x) - 1)] + [F(0)]
def m(x, y): return GA.ps_mul(x, y, N)
def lin(*terms):
    out = [F(0)] * N
    for c, x in terms:
        out = [o + c * v for o, v in zip(out, x)]
    return out
ainv = GA.ps_inv(a, N)
s1 = m(d(a), ainv)            # sigma'
s2 = d(s1); s3 = d(s2); s4 = d(s3)
a2 = m(a, a); a2inv = m(ainv, ainv)
H2 = m(m(s1, s1), a2inv)      # H^2 = sigma'^2 / a^2
q = m(s2, a2inv)              # addot/a = sigma''/a^2
R = lin((6, lin((1, q), (1, H2))))
Eul = lin((24, m(H2, q)))
a4 = m(a2, a2)
# box R for a function of eta, store signature: box = (1/a^4) d_eta (a^2 d_eta)
boxR = m(m(a2inv, a2inv), d(m(a2, d(R))))
lhs1 = m(a4, boxR)
rhs1 = lin((6, s4), (-36, m(m(s1, s1), s2)))
lhs2 = m(a4, lin((1, Eul), (F(2, 3), boxR)))
rhs2 = lin((4, s4))
K_ = N - 5
print("a^4 box R = 6 s'''' - 36 s'^2 s'':", lhs1[:K_] == rhs1[:K_], "; a^4 (E + (2/3) box R) = 4 s'''':", lhs2[:K_] == rhs2[:K_])
print("a^4 E = 8 (s'^3)':", m(a4, Eul)[:K_] == lin((8, d(m(m(s1, s1), s1))))[:K_])
