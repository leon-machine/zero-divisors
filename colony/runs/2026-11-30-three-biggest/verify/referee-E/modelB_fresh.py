"""Referee E: model B on fresh data, reusing the entity's field-expansion helpers (lib/gtg.py route) but with a
new potential, new densities, new drift velocities and c = 5 and c = -2. Predicted: the combination
div(T_A2 + c T_B2 + G2/kappa) is 0 when both dusts fall in phi, and (c^2 - c) div T_B2 when B falls in c phi."""
import importlib.util, os, sys
from fractions import Fraction as F
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "check_E1_orig.py")).read()
src = (lambda s, a, b: (s.count(a) == 1 or sys.exit("no match")) and s.replace(a, b))(src, "phi = x * x * F(1, 2) + y * y * z * F(1, 3) - x * z * z * z * F(1, 4) + x * y * F(1, 5) + z * z * F(2, 3)",
                  "phi = y * y * F(3, 7) - x * x * z * F(2, 5) + x * y * z * F(1, 6) + z * F(1, 3) + x * z * z * F(1, 9)")
src = (lambda s, a, b: (s.count(a) == 1 or sys.exit("no match")) and s.replace(a, b))(src, "rhoB = x * F(1, 2) + y * z * F(1, 3) + F(2, 5)", "rhoB = z * F(-1, 3) + x * y * F(2, 7) + F(1, 4)")
src = (lambda s, a, b: (s.count(a) == 1 or sys.exit("no match")) and s.replace(a, b))(src, "wB = [jz(), z * F(1, 2) - x * y * F(1, 3), x * F(1, 4), y * y * F(1, 5)]",
                  "wB = [jz(), y * F(1, 3), x * z * F(2, 5) - z * F(1, 6), x * F(-1, 2)]")
open(os.path.join(HERE, "_modelB.py"), "w").write(src)
spec = importlib.util.spec_from_file_location("mb", os.path.join(HERE, "_modelB.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for c in (F(5), F(-2)):
    H1, srcm, TA2, TB2, TB2c = m.two_dusts(3, c)
    G1, G2, good = m.einstein_orders(H1)
    dA, dB, dBc, dG = m.flat_div(TA2), m.flat_div(TB2), m.flat_div(TB2c), m.flat_div(G2)
    closed = [a + c * b + g / m.KAPPA for a, b, g in zip(dA, dB, dG)]
    defect = [a + c * b + g / m.KAPPA for a, b, g in zip(dA, dBc, dG)]
    print("c =", c, "torsion/flat ok:", good, "closed:", closed == [0] * 4,
          "defect == (c^2-c) div T_B2:", defect == [(c * c - c) * b for b in dB], "div T_B2 nonzero:", any(dB))
os.remove(os.path.join(HERE, "_modelB.py"))
