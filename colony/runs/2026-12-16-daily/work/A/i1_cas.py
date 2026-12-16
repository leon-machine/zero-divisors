import sys, os, importlib.util, time
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
p = os.path.join(LAB, "store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/check.py")
spec = importlib.util.spec_from_file_location("d2", p); d2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d2)
t0 = time.time()
ETA = (1, -1, -1, -1)
for s in (2, 1):
  for n in (1, 2, 3):
    sols = d2.solutions(s, n)
    vals = set()
    for pp in sols[:6] + sols[-3:]:
        tot = None
        for mu in range(4):
            term = d2.fscal(ETA[mu], d2.K(d2.FRAME[mu], d2.P(d2.FRAME[mu], pp)))
            tot = term if tot is None else d2.fadd(tot, term)
        # find c with tot = c pp
        c = None
        for comp_t, comp_p in zip(tot, pp):
            for e, v in comp_p.items():
                for b, x in v.items():
                    c = comp_t.get(e, {}).get(b, F(0)) / x; break
                break
            if c is not None: break
        assert d2.fzero(d2.fsub(tot, d2.fscal(c, pp))), "not scalar"
        vals.add(c)
    print("s=%d n=%d: sum eta K_mu P_mu =" % (s, n), vals, " n(n+2s) =", n * (n + 2 * s), "t", round(time.time() - t0, 1))
