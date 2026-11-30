"""Referee E: test the entity's normal form (v) and the uniqueness claim on my own system (closure_E2.py)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from closure_E2 import unknowns, system, nullspace, rref, show

names = unknowns(False)
rows, _ = system(names, 10, False)
idx = {n: i for i, n in enumerate(names)}
NF_ = {"pp": -1, "trp2": F(1, 2),
       "dkh_dkh": F(3, 4), "dkhij_dihkj": F(-1, 2), "divh_divh": -1, "divh_dtau": 1, "dtau_dtau": F(-1, 4),
       "h_lap_h": 1, "h_ddh": -2, "h_dd_tau": 1, "tau_ddh": F(1, 2), "tau_lap_tau": F(-1, 2),
       "djp_h": 2, "p_djh": 2, "p_dah": -1, "c1": F(-1, 2), "beta": 1, "alpha": -1, "a": 1, "ca": -1}
v = [F(NF_.get(n, 0)) for n in names]
res = [sum(r[i] * v[i] for i in range(len(v))) for r in rows]
print("entity normal form solves my system:", not any(res), " alpha*beta =", NF_["alpha"] * NF_["beta"])
# uniqueness: add the normalisation conditions b = 0, d1 = d2 = 0, and fix V-coefficients moved by the 4 changes
# of variable: which 4? use the entity's choice implicitly: require the solution to agree with NF on the V coeffs
# not in NF's support among those the redefinitions move. Here: impose b=d1=d2=0 and four V coefficients = 0
# (pa_divh, pa_dtau, trp_dtau, trp_divh), then count.
extra = []
for n in ["b", "d1", "d2", "pa_divh", "pa_dtau", "trp_dtau", "trp_divh"]:
    e = [F(0)] * len(names); e[idx[n]] = F(1); extra.append(e)
ns, piv = nullspace(rows + extra, len(names))
print("with the 7 normalisations: rank", len(piv), "null dimension", len(ns))
for b in ns:
    print("  ", show(b, names))
# no other multiple of the kinetic term, response, or U: perturb each and test
def solves(w):
    return not any(sum(r[i] * w[i] for i in range(len(w))) for r in rows)
for grp, keys in [("kinetic", ["pp", "trp2"]), ("response c1", ["c1"]),
                  ("potential U", ["dkh_dkh", "dkhij_dihkj", "divh_divh", "divh_dtau", "dtau_dtau", "h_lap_h", "h_ddh",
                                   "h_dd_tau", "tau_ddh", "tau_lap_tau"])]:
    w = list(v)
    for k in keys:
        w[idx[k]] *= 2
    print("doubling", grp, "still solves:", solves(w))
