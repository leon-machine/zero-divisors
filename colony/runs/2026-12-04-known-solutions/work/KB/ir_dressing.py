"""Attack on the on-shell dressing: the dressing X(p) = int S(p - l) c(l), c = (1 - xi) l/(2 Q(l)^2), at an on-shell
p, has an integrand of order t^-4 at l = t u -> 0: logarithmically infrared divergent in four dimensions; off shell
it is t^-3 (integrable)."""
import sys
sys.path.insert(0, "/home/claude/phys-graph/lib")
exec(open("/home/claude/phys-graph/store/claims/synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field/check.py").read().replace("from tp_premise import premise", "premise = lambda x: None"))
t = RF.var()
def dressing(p, u, xi=0):
    _, q = rline(ZERO4, u, t)
    cvec = rscal(RF.const(1 - Fr(xi)) * t / (RF.const(2) * q * q), lift(vec(u)))
    return rmul(rprop(p, vscal(-1, u), t), cvec)
for p, name in [((5, 4, 0, 0), "on shell"), ((2, 1, -1, 3), "off shell")]:
    for u in [(2, 1, -1, 3), (1, 0, 0, 0), (3, 1, 1, 1)]:
        x = dressing(p, u)
        print(name, u, min(order_at_zero(c) for c in x.values()))
# leading coefficient on shell: (p + m) u / (-2 p.u) times (1 - xi)/(2 Q(u)^2): even under u -> -u, so the angular
# average does not remove it
p = (5, 4, 0, 0)
for u in [(2, 1, -1, 3), (1, 0, 0, 0)]:
    lead = GA.scal(Fr(1) / (-2 * dot(p, u) * 2 * dot(u, u) ** 2), mul(shell(p), vec(u)))
    leadm = GA.scal(Fr(1) / (-2 * dot(p, vscal(-1, u)) * 2 * dot(u, u) ** 2), mul(shell(p), vec(vscal(-1, u))))
    print("even leading term:", GA.eq(lead, leadm), not GA.is_zero(lead))
