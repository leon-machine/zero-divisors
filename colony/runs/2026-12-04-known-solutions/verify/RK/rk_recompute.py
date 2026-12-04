"""RK independent recomputations (exact arithmetic). Run: python3 rk_recompute.py <LAB>"""
import sys, os
LAB = sys.argv[1]
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import GA
from GA import RF
import zm_check as Z

t = RF.var()
# (1) on-shell infrared order of the zero-momentum entity's integrands, along rays l = t u, t -> 0
m = Z.M  # 3
p_on, pp_on = (5, 4, 0, 0), (5, 0, 0, -4)
assert Z.dot(p_on, p_on) == 9 == Z.dot(pp_on, pp_on)
for u in [(2, 1, -1, 3), (3, 1, 1, 1)]:
    lam_on = Z.rlam(pp_on, p_on, (1, 0, 0, 0), u, t)
    lam_r_on = Z.radd(lam_on, Z.rscal(RF.const(-1), Z.rlam(Z.ZERO4, Z.ZERO4, (1, 0, 0, 0), u, t)))
    sig_on = Z.rsigma(p_on, u, t)
    p_off = (2, 1, -1, 3)
    lam_off = Z.rlam(vadd := tuple(Fr(p_off[i]) + [1, 0, 0, 2][i] for i in range(4)), p_off, (1, 0, 0, 0), u, t)
    print("ray", u, ": order at t->0 of lambda_R on shell:", min(Z.order_at_zero(c) for c in lam_r_on.values()),
          "; sigma on shell:", min(Z.order_at_zero(c) for c in sig_on.values()),
          "; lambda off shell:", min(Z.order_at_zero(c) for c in lam_off.values()))

# (2) gauge-change entity: on-shell dressing Y(p) = S(p - k) c, c = (1 - xi) k/(2 Q(k)^2), along k = t v
def rY(p, v, xi):
    sk = Z.rprop(p, Z.vscal(-1, v), t)
    kv, q = Z.rline(Z.ZERO4, v, t)
    c = Z.rscal(RF.const(1 - Fr(xi)) / (RF.const(2) * q * q), kv)
    return Z.rmul(sk, c)
for v in [(2, 1, -1, 3), (3, 1, 1, 1)]:
    y_on = rY(p_on, v, 0)
    y_on_m = rY(p_on, Z.vscal(-1, v), 0)
    lead = {}
    # leading coefficient at t -> 0: multiply by t^4 and evaluate at 0 (rational functions)
    t4 = t * t * t * t
    for b, c in y_on.items():
        lead[b] = (c * t4).eval(Fr(0))
    lead_m = {b: (c * t4).eval(Fr(0)) for b, c in y_on_m.items()}
    print("dressing ray", v, ": order", min(Z.order_at_zero(c) for c in y_on.values()),
          "; leading coefficient even in v:", all(lead.get(b, 0) == lead_m.get(b, 0) for b in set(lead) | set(lead_m)),
          "; nonzero:", any(lead.values()))

# (3) tree tensor: the on-shell gauge identity fixes lambda = -1 (own formulas, no stored code)
def d(a, b): return a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3]
def add(*xs): return tuple(sum(x[i] for x in xs) for i in range(4))
def sc(s, a): return tuple(Fr(s) * x for x in a)
p = (Fr(3), Fr(0), Fr(0), Fr(0)); k1 = (Fr(-2), Fr(0), Fr(-2), Fr(0)); n2 = (Fr(1), Fr(3, 5), Fr(0), Fr(4, 5))
pk1 = add(p, sc(-1, k1)); E = (d(pk1, pk1) - 9) / (2 * d(pk1, n2)); k2 = sc(E, n2); pp = add(pk1, sc(-1, k2))
P = add(p, pp); q2 = 2 * d(k1, k2)
def tau1(u, w): return d(add(sc(2, p), sc(-1, k1)), u) * d(add(sc(2, pp), k2), w) / (-2 * d(p, k1))
def tau2(u, w): return d(add(sc(2, pp), k1), u) * d(add(sc(2, p), sc(-1, k2)), w) / (-2 * d(p, k2))
def sig(u, w): return (-d(P, u) * d(add(sc(2, k1), k2), w) + d(P, add(k1, sc(-1, k2))) * d(u, w)
                       + d(add(k1, sc(2, k2)), u) * d(P, w)) / q2
def MS(u, w): return (tau1(u, w) + tau2(u, w)) / 2 - d(u, w)
def MA(u, w, lam): return (tau2(u, w) - tau1(u, w)) / 2 + lam * sig(u, w)
# a polarisation w orthogonal to k1 and k2 (transverse): solve in the (e1, e3) plane plus e2
w = (Fr(0), Fr(0), Fr(1), Fr(0))
w = add(w, sc(-d(w, k2) / d(k1, k2), k1)) if d(w, k2) else w
assert d(w, k2) == 0
for lam in (-1, 0, -2, Fr(-1, 2)):
    print("lambda", lam, ": M_S(k1,w) =", MS(k1, w), " M_A(k1,w) =", MA(k1, w, lam),
          " (w.k2 = 0, so gauge invariance needs M_A(k1,w) = 0)")
