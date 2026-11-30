"""R3: confirm members of the three-parameter family found by e1_divergence_space.py with the entity's own solver."""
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
U = m.POTENTIAL


def add(*pairs):
    out = list(U)
    for t, D in pairs:
        out = [x + t * y for x, y in zip(out, D)]
    return tuple(out)


LAP = (1, 0, 0, 0, 0, 1, 0, 0, 0, 0); IK = (0, 0, 1, 0, 0, 0, 1, 0, 0, 0)
MIX2 = (0, 0, 0, 1, 0, 0, 0, 1, 0, 0); MIX = (0, 0, 0, 1, 0, 0, 0, 0, 1, 0)
TRT = (0, 0, 0, 0, 1, 0, 0, 0, 0, 1); SWAP = (0, 1, -1, 0, 0, 0, 0, 0, 0, 0)
for label, pot, expect in [
    ("MIX family t=1 (LAP=MIX2=MIX=1)", add((1, LAP), (1, MIX2), (1, MIX)), (F(-2), F(3, 2), F(0), F(0))),
    ("SWAP family t=1 (IK=2)", add((2, IK), (1, SWAP)), (F(0), F(1, 2), F(-1), F(1, 4))),
    ("TRT t=1/2", add((F(1, 2), TRT)), (F(-2), F(1, 2), F(1), F(-1, 8))),
    ("TRT t=-2", add((-2, TRT)), (F(-2), F(1, 2), F(1), F(-3, 4))),
]:
    sol = m.cubic_solution(potential=pot)
    print(label, "->", sol, "expected", expect, "OK" if sol == expect else "MISMATCH", flush=True)
