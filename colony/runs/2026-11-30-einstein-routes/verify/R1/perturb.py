"""Targeted perturbations of the two entities' checks (referee R1). Copies check.py to a scratch file with one
textual change and runs colony/runcheck.py on it; reports which check functions fail."""
import os
import subprocess
import sys

LAB = "/home/claude/zero-divisors"
OUT = os.path.join(LAB, "colony/runs/2026-11-30-einstein-routes/verify/R1/mut")
E1 = "synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free"
E2 = "synthesis.first-order-field-with-one-scalar-mixing-in-two-frames"

PERTS = [
    # entity 1
    (E1, "p1_target_coeff", "target = -2 * dot3(mat_vec(th, zeta), mat_vec(Pi, KM))",
     "target = -3 * dot3(mat_vec(th, zeta), mat_vec(Pi, KM))"),
    (E1, "p1_kinetic_form", "X = [[2 * Pi[i][j] - (tr3(Pi) if i == j else 0)",
     "X = [[2 * Pi[i][j] - (2 * tr3(Pi) if i == j else 0)"),
    (E1, "p1_trace_z", "trace_z = m2 - 3 * m2", "trace_z = m2 - 2 * m2"),
    (E1, "p1_response_trace_only", "dw = dw + ((Th[i][j] + Th[j][i]) * phi.diff(j)).diff(i)",
     "dw = dw + ((Th[i][j] + Th[j][i]) * phi.diff(j)).diff(i) * (1 if i == j else 0)"),
    (E1, "p1_maxwell_stress_sign", "e = [sum((-(Th[i][j] + Th[j][i]) * Ev[j] for j in SP), ZERO) + trc * Ev[i] for i in SP]",
     "e = [sum(((Th[i][j] + Th[j][i]) * Ev[j] for j in SP), ZERO) + trc * Ev[i] for i in SP]"),
    (E1, "p1_vector_term", "VECTOR = (F(2), F(2), F(-1))", "VECTOR = (F(2), F(1), F(-1))"),
    # entity 2
    (E2, "p2_cone_sign", "return madd(mscal(Q(p), idmat()), dyad(p), -1)",
     "return madd(mscal(Q(p), idmat()), dyad(p), 1)"),
    (E2, "p2_frame_shift", "return madd(hprime, idmat(), 2 * c / f0 * chi), chi, hprime",
     "return madd(hprime, idmat(), c / f0 * chi), chi, hprime"),
    (E2, "p2_zeta", "zz = z + 6 * c * c / f0\n    chi = (j", "zz = z + 4 * c * c / f0\n    chi = (j"),
    (E2, "p2_pairing_weight", "return pair(a[0], b[0]) + 2 * a[1] * b[1]",
     "return pair(a[0], b[0]) + 3 * a[1] * b[1]"),
    (E2, "p2_conformal_scale", "X = system(mscal(2, idmat()), -v, p, par)",
     "X = system(mscal(3, idmat()), -v, p, par)"),
]


def run(eid, tag, old, new):
    src = open(os.path.join(LAB, "store/claims", eid, "check.py")).read()
    assert src.count(old) == 1, (tag, src.count(old))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, tag + ".py")
    open(path, "w").write(src.replace(old, new))
    r = subprocess.run([sys.executable, os.path.join(LAB, "colony/runcheck.py"), path], capture_output=True, text=True)
    fails = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    passes = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("PASS")]
    print(f"{tag}: {len(fails)} fail / {len(passes)} pass; failing: {fails}")


if __name__ == "__main__":
    for t in PERTS:
        run(*t)
