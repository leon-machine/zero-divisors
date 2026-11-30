"""R3: does the mismatch identity of E1 (iv) reject every form of U that differs from it by a divergence?
Uses the entity's own engine (imported read-only from the store copy). Exact Fractions only."""
import importlib.util
import os
import sys
from fractions import Fraction as F

LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise  # noqa: E402
tp_premise.configure(os.path.join(LAB, "store"))
path = os.path.join(LAB, "store/claims/synthesis.path-independence-with-one-generator-the-constraints-with-matter-"
                    "and-what-it-leaves-free/check.py")
spec = importlib.util.spec_from_file_location("e1check", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

U = list(m.POTENTIAL)
FD = list(m.FIRST_DERIVATIVE_FORM)


def same_at_unit_lapse(pot):
    return all((m.potential_bilinear(m.unit_sym(a, b), m.unit_sym(c, d), m.RM, m.minus_r(), pot)
                - m.potential_bilinear(m.unit_sym(a, b), m.unit_sym(c, d), m.RM, m.minus_r(), U)).is_zero()
               for a in m.SP for b in m.SP for c in m.SP for d in m.SP if b >= a and d >= c)


def plus(v, w, t):
    return tuple(x + t * y for x, y in zip(v, w))


# divergence directions in the ten-term basis (order of the closure theorem's list)
SWAP = (0, 1, -1, 0, 0, 0, 0, 0, 0, 0)           # d_k h_ij d_i h_kj - d_i h_ij d_k h_kj is a divergence
LAP = (1, 0, 0, 0, 0, 1, 0, 0, 0, 0)             # h Lap h + d h d h is a divergence
TRT = (0, 0, 0, 0, 1, 0, 0, 0, 0, 1)             # tau Lap tau + d tau d tau
MIX = (0, 0, 0, 1, 0, 0, 0, 0, 1, 0)             # tau dd h + d tau . div h
cases = {
    "U itself": tuple(U),
    "FD (entity's first-derivative form)": tuple(FD),
    "FD + SWAP": plus(FD, SWAP, 1),
    "FD - (1/3) SWAP": plus(FD, SWAP, F(-1, 3)),
    "U + SWAP": plus(U, SWAP, 1),
    "U + LAP": plus(U, LAP, 1),
    "U + TRT": plus(U, TRT, F(1, 2)),
    "U + MIX": plus(U, MIX, F(-2)),
    "U + 2 SWAP - LAP + TRT": plus(plus(plus(U, SWAP, 2), LAP, -1), TRT, 1),
}
for name, pot in cases.items():
    print(f"{name:32s} same at unit lapse: {same_at_unit_lapse(pot)}   cubic solution: {m.cubic_solution(potential=pot)}",
          flush=True)
