"""R3: the full set of divergence changes of U that the mismatch identity of E1 (iv) admits, with the cubic terms
solved for jointly. Engine of the entity imported read-only; exact Fractions."""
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
SP, QM, P, RM, KM = m.SP, m.QM, m.P, m.RM, m.KM


def keyed(potential, target_scale=1):
    """dict (component pair, monomial) -> [b1..b4, residual], as in the entity's mismatch_system."""
    out = {}
    zeta = [QM[i] - P[i] for i in SP]
    for a in SP:
        for b in range(a, 3):
            for c in SP:
                for d in range(c, 3):
                    th, Pi = m.unit_sym(a, b), m.unit_sym(c, d)
                    X = [[2 * Pi[i][j] - (m.tr3(Pi) if i == j else 0) for j in SP] for i in SP]
                    kin = (m.potential_bilinear(th, X, RM, [-(P[i] + RM[i]) for i in SP], potential)
                           - m.potential_bilinear(th, X, RM, [-(QM[i] + RM[i]) for i in SP], potential))
                    cub = [x - y for x, y in zip(m.cubic_terms(th, Pi, QM), m.cubic_terms(th, Pi, P))]
                    v = m.VECTOR
                    comp = -(v[0] * m.dot3(m.mat_vec(th, zeta), m.mat_vec(Pi, KM))
                             + v[1] * m.dot3(m.mat_vec(Pi, RM), m.mat_vec(th, zeta))
                             + v[2] * m.dot3(zeta, RM) * m.pair3(th, Pi))
                    target = -2 * m.dot3(m.mat_vec(th, zeta), m.mat_vec(Pi, KM))
                    res = kin - target * target_scale + comp
                    keys = set(res.d)
                    for t in cub:
                        keys |= set(t.d)
                    for key in keys:
                        out[(a, b, c, d, key)] = [t.d.get(key, F(0)) for t in cub] + [res.d.get(key, F(0))]
    return out


U = tuple(m.POTENTIAL)
Z = tuple(F(0) for _ in range(10))
DIRS = {"LAP c0+c5": (1, 0, 0, 0, 0, 1, 0, 0, 0, 0), "IK c2+c6": (0, 0, 1, 0, 0, 0, 1, 0, 0, 0),
        "MIX2 c3+c7": (0, 0, 0, 1, 0, 0, 0, 1, 0, 0), "MIX c3+c8": (0, 0, 0, 1, 0, 0, 0, 0, 1, 0),
        "TRT c4+c9": (0, 0, 0, 0, 1, 0, 0, 0, 0, 1), "SWAP c1-c2": (0, 1, -1, 0, 0, 0, 0, 0, 0, 0)}
base = keyed(U)
# the residual is linear in the potential: its change along D is residual(U + D) - residual(U)
cols = {}
for name, D in DIRS.items():
    pot = tuple(x + y for x, y in zip(U, D))
    k = keyed(pot)
    cols[name] = {key: k.get(key, [F(0)] * 5)[4] - base.get(key, [F(0)] * 5)[4] for key in set(k) | set(base)}
keys = sorted(set(base) | set().union(*[set(c) for c in cols.values()]), key=str)
names = list(DIRS)
# unknowns: y1..y4, t_D (6); equation: sum y_i b_i + sum t_D col_D + residual(U) = 0
rows = []
for key in keys:
    b = base.get(key, [F(0)] * 5)
    rows.append(b[:4] + [cols[n].get(key, F(0)) for n in names] + [b[4]])
piv, R = m.reduce_rows(rows)
print("unknowns: y1..y4,", names)
print("pivot columns:", piv, " (column 10 is the constant: a pivot there means no solution)")
free = [c for c in range(10) if c not in piv]
print("free unknowns:", [(["y1", "y2", "y3", "y4"] + names)[c] for c in free])
for r in R:
    lead = next(i for i, x in enumerate(r) if x != 0)
    terms = [f"{x}*{(['y1','y2','y3','y4'] + names)[i]}" for i, x in enumerate(r[:10]) if x != 0 and i != lead]
    print(f"{(['y1','y2','y3','y4'] + names + ['1'])[lead]} = {-r[10]} - ({' + '.join(terms) or '0'})")
