"""Second-pass E: model C static factors at mu = 1/12 and 1/27, model A static and cone ratios.
Own route via referee-E's component helpers (recompute_E1: linearised Einstein in index components, no GA)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'referee-E'))
from fractions import Fraction as F
from recompute_E1 import einstein, madd, ETAM, dyad, dot, tr, pair, flat, R4
from modelC_newton import solve_h

e0 = [F(1), F(0), F(0), F(0)]
T = dyad(e0)
for mu in (F(1, 12), F(1, 27)):
    def gmu(h, p, mu=mu):
        G = einstein(h, p); Rs = -tr(G)
        return madd((F(1), G), (mu * Rs, madd((dot(p, p), ETAM), (F(-1), dyad(p)))))
    out = []
    for p in ([F(0), F(1), F(0), F(0)], [F(0), F(3), F(0), F(0)], [F(0), F(5), F(0), F(0)], [F(0), F(1), F(2), F(2)]):
        r = pair(T, solve_h(gmu, T, p)) / pair(T, solve_h(einstein, T, p))
        Q = dot(p, p)
        out.append((Q, r, r == 1 + F(1, 3) * Q / (Q - 1 / (3 * mu))))
    print("model C mu =", mu, out)

# model A: S_beta = T + beta/3 trT (id - p p/Q); static ratio and cone residue after reset
def piT(Tm, p):
    Q = dot(p, p)
    return madd((tr(Tm) / 3, ETAM), (-tr(Tm) / (3 * Q), dyad(p)))
p = [F(0), F(2), F(1), F(2)]
base = pair(T, solve_h(einstein, T, p))
for beta in (F(0), F(1), F(-3), F(1, 2), F(3)):
    S = madd((F(1), T), (beta, piT(T, p)))
    r = pair(T, solve_h(einstein, S, p)) / base
    print("model A beta", beta, "static ratio", r, "== 1 - beta/3:", r == 1 - beta / 3,
          "cone factor after reset", (1 / r) if r else None)
