"""R3: targeted perturbations of the new or changed check functions of the four entities.
Each perturbation copies check.py to verify/R3/mut/<tag>.py with one textual change and runs colony/runcheck.py."""
import os
import subprocess
import sys

LAB = "/home/claude/zero-divisors"
OUT = os.path.join(LAB, "colony/runs/2026-11-30-einstein-routes/verify/R3/mut")
E1 = "synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free"
E2 = "synthesis.first-order-field-with-one-scalar-mixing-in-two-frames"
E3 = "synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric"
E4 = "synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms"

PERTS = [
    # E1, new function: pointwise form of U
    (E1, "e1_fdform_entry", "FIRST_DERIVATIVE_FORM = (F(-1, 4), F(-1, 2), F(1),",
     "FIRST_DERIVATIVE_FORM = (F(-1, 2), F(-1, 2), F(1),"),
    (E1, "e1_raise_by_zero", "pot[i] = pot[i] + 1", "pot[i] = pot[i] + 0"),
    (E1, "e1_fdform_is_U", "FIRST_DERIVATIVE_FORM = (F(-1, 4), F(-1, 2), F(1), F(-1, 2), F(1, 4), F(0), F(0), F(0), F(0), F(0))",
     "FIRST_DERIVATIVE_FORM = (F(3, 4), F(-1, 2), F(-1), F(1), F(-1, 4), F(1), F(-2), F(1), F(1, 2), F(-1, 2))"),
    # E2, changed function: strength and model C exactly at z = 0
    (E2, "e2_strength_coeff", "strength = 2 * c * c / (z * f0 + 6 * c * c)",
     "strength = 3 * c * c / (z * f0 + 6 * c * c)"),
    (E2, "e2_modelC_mu", "mu = 2 * c * c / (f0 * w)", "mu = c * c / (f0 * w)"),
    (E2, "e2_modelC_static_third", "== (1 + F(1, 3) * Q(p) / (Q(p) - 1 / (3 * mu))) / f0",
     "== (1 + F(1, 2) * Q(p) / (Q(p) - 1 / (3 * mu))) / f0"),
    (E2, "e2_aux_chi_sign", "chi = c * scalar_curv(H, p) / w", "chi = -c * scalar_curv(H, p) / w"),
    # E3, changed functions
    (E3, "e3_weyl_trace_pin", "ok = ok and 12 * fns[\"Ric0\"](Ti, Ti) == fns[\"S2\"](Ti, Ti)",
     "ok = ok and 11 * fns[\"Ric0\"](Ti, Ti) == fns[\"S2\"](Ti, Ti)"),
    (E3, "e3_scalar_formula_sign", "ok = ok and scalar(T) == q * tr - khk", "ok = ok and scalar(T) == q * tr + khk"),
    # E4, new function: mu against b
    (E4, "e4_mu_plus_X", "        mu = -X\n", "        mu = X\n"),
    (E4, "e4_trace_sign", "== b * Q(p) * scalar_curv(H, p)", "== -b * Q(p) * scalar_curv(H, p)"),
    (E4, "e4_mass_side", "((1 / (3 * mu) > 0) == (b < 0))", "((1 / (3 * mu) > 0) == (b > 0))"),
    (E4, "e4_wave_sign", "ok = ok and d2 == [-x for x in cosine[:11]]", "ok = ok and d2 == [x for x in cosine[:11]]"),
    (E4, "e4_X_is_b_over_2", "        X = b / 3\n", "        X = b / 2\n"),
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
    print(f"{tag}: {len(fails)} fail / {len(passes)} pass; failing: {fails}", flush=True)
    if not fails and not passes:
        print(r.stdout[-800:], r.stderr[-800:])


if __name__ == "__main__":
    only = sys.argv[1:]
    for t in PERTS:
        if not only or t[1] in only:
            run(*t)
