"""Referee E: closure at the same order without matter (field components only, matter unknowns dropped)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from closure_E2 import unknowns, system, nullspace, show, FIELDS
names = [n for n in unknowns(False) if n not in ("c1", "c2", "c3", "d1", "d2", "beta")]
rows, _ = system(names, 10, False)
nf = len(FIELDS)
keep = [i for i in range(len(rows)) if FIELDS[i % nf][0] in ("h", "pi")]
rows = [rows[i] for i in keep]
ns, piv = nullspace(rows, len(names))
print("vacuum: unknowns", len(names), "rank", len(piv), "null", len(ns))
for v in ns:
    print("  ", show(v, names))
