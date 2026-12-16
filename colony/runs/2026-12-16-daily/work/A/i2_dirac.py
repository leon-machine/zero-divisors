"""I2 scratch: Dirac self-energy and vertex logarithms at gauge parameter one; contracted identity."""
import sys, os, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
from fractions import Fraction as F
t0 = time.time()
M4 = GA.sig(1, 3); E4 = GA.sig(4, 0)
ZERO = {}
def vec(c): return GA.add(*[GA.scal(F(x), GA.gen(i)) for i, x in enumerate(c) if x != 0]) if any(c) else {}
def vd(u, w, sq): return sum((c * w.get(b, 0) * sq[b[0]] for b, c in u.items()), F(0))
def frame(sq):
    e = [GA.gen(i) for i in range(4)]
    return e, [GA.scal(sq[i], e[i]) for i in range(4)]
def V0(u1, k1, u2, k2, u3, k3, sq):
    return (vd(u1, u2, sq) * vd(GA.sub(k1, k2), u3, sq) + vd(u2, u3, sq) * vd(GA.sub(k2, k3), u1, sq)
            + vd(u3, u1, sq) * vd(GA.sub(k3, k1), u2, sq))
def d4_roots():
    pts = []
    for i in range(4):
        for j in range(i + 1, 4):
            for si in (1, -1):
                for sj in (1, -1):
                    c = [0, 0, 0, 0]; c[i], c[j] = si, sj; pts.append(vec(c))
    return pts
def mvadd(*xs): return GA.add(*xs)
def avg(fn):
    """average over the D4 roots of Q(l)^2 fn(l) (fn multivector valued)."""
    pts = d4_roots()
    return GA.scal(F(1, len(pts)), GA.add(*[GA.scal(vd(l, l, E4) ** 2, fn(l)) for l in pts]))
# multivector series in eps: lists of multivectors
def ms_mul(a, b, sq, N):
    out = [dict() for _ in range(N + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= N and x and y:
                out[i + j] = GA.add(out[i + j], GA.mul(x, y, sq))
    return out
def ms_scal_series(s, a, N):
    out = [dict() for _ in range(N + 1)]
    for i, c in enumerate(s):
        for j, y in enumerate(a):
            if i + j <= N and c != 0 and y:
                out[i + j] = GA.add(out[i + j], GA.scal(c, y))
    return out
def S_series(q0, q1, m1, sq, N):
    """S(q0 + eps q1) with mass eps m1: ((q0 + eps (q1 + m1)) / (Q(q0 + eps q1) - eps^2 m1^2)."""
    num = [q0, GA.add(q1, GA.sc(m1)) if m1 else q1] + [dict()] * (N - 1)
    den = [vd(q0, q0, sq), 2 * vd(q0, q1, sq), vd(q1, q1, sq) - m1 * m1][:N + 1]
    return ms_scal_series(GA.ps_inv(den + [F(0)] * (N + 1 - len(den)), N), num[:N + 1], N)
e, re = frame(E4)
def sandwich(X, sq=E4):
    fr, rf = frame(sq)
    return GA.add(*[GA.mul(GA.mul(rf[c], X, sq), fr[c], sq) for c in range(4)])
p = vec((1, 2, -1, 3)); h = vec((2, 0, 1, 1)); m = F(3)
# sigma(p; l) = - sum e^c S(p - l) e_c / Q(l): eps^1 coefficient with p -> eps p, m -> eps m
def sigma1(l):
    S = S_series(GA.neg(l), p, m, E4, 1)
    return GA.scal(-1 / vd(l, l, E4), sandwich(S[1]))
a_sig = avg(sigma1)
print("A(sigma^(1)) =", a_sig, " p =", p, "(expect p - 4m)")
# other routing: loop momentum on the Dirac line: - sum e^c S(l) e_c / Q(p - l)
def sigma1b(l):
    den = GA.ps_inv([vd(l, l, E4), -2 * vd(l, p, E4)], 1)   # 1/Q(l - eps p)
    S0 = GA.scal(1 / vd(l, l, E4), l)                        # S(l) massless leading; mass term is eps m / Q
    S1 = GA.scal(1 / vd(l, l, E4), GA.sc(m))
    return GA.scal(-1, GA.add(GA.scal(den[1], sandwich(S0)), GA.scal(den[0], sandwich(S1))))
print("A(sigma^(1)), other routing =", avg(sigma1b))
# lambda(h; 0,0; l) = - sum e^c S(-l) h S(-l) e_c / Q(l) at eps^0
def lam0(l):
    S = GA.scal(-1 / vd(l, l, E4), l)
    return GA.scal(-1 / vd(l, l, E4), sandwich(GA.mul(GA.mul(S, h, E4), S, E4)))
print("A(lambda) =", avg(lam0), " h =", h, "(expect -h)")
# nu(h; l) = sum e_d S(-l) e_c V((h,0),(e^c,-l),(e^d,l)) / Q(l)^2
def nu0(l):
    S = GA.scal(-1 / vd(l, l, E4), l)
    tot = {}
    for c in range(4):
        for d in range(4):
            v = V0(h, ZERO, re[c], GA.neg(l), re[d], l, E4)
            if v:
                tot = GA.add(tot, GA.scal(v, GA.mul(GA.mul(e[d], S, E4), e[c], E4)))
    return GA.scal(1 / vd(l, l, E4) ** 2, tot)
print("A(nu) =", avg(nu0), "(expect -3h)")
print("time", time.time() - t0)
