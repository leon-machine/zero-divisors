"""Targeted perturbations of the two entities' checks (copies only; the entities are not edited).
Usage: python3 perturb.py  -> writes perturbed copies under ./mut/ and runs colony/runcheck.py on each."""
import os, subprocess, sys
LAB = "/home/claude/zero-divisors"
HERE = os.path.dirname(os.path.abspath(__file__))
E1 = LAB + "/store/claims/synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric/check.py"
E2 = LAB + "/store/claims/synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms/check.py"
MUTS = [
 ("e1_euclidean_contraction", E1, "return sum(sgn(q) * sc(mul(F[q], G[q])) for q in range(6))",
                                  "return sum(1 * sc(mul(F[q], G[q])) for q in range(6))"),
 ("e1_curvature_half_to_one", E1, "img = GA.scal(Fr(1, 2), wedge(kv,", "img = GA.scal(Fr(1, 1), wedge(kv,"),
 ("e1_schouten_sixth_to_fifth", E1, "P = [[(M[a][b] - (s / 6 if a == b else 0)) / 2",
                                    "P = [[(M[a][b] - (s / 5 if a == b else 0)) / 2"),
 ("e1_stelle_west_vector", E1, "V = GA.sub(X, GA.scal(Fr(3) / lam, I))", "V = GA.sub(X, GA.scal(Fr(2) / lam, I))"),
 ("e2_einstein_trace_coeff", E2, "return madd(out, idmat(), -F(1, 2) * (Q(p) * tau - mdot(p, hp)))",
                                 "return madd(out, idmat(), -F(1, 3) * (Q(p) * tau - mdot(p, hp)))"),
 ("e2_vector_ghosts", E2, "tscale(-2, a4_triple(1))", "tscale(-1, a4_triple(1))"),
 ("e2_exchange_scalar_part", E2, "-trS / (3 * q * (a - 3 * b * q))", "-trS / (3 * q * (a - 2 * b * q))"),
 ("e2_residue_sign", E2, "dc = -F(1) / r", "dc = F(1) / r"),
 ("e2_smap_not_conserved", E2, "madd(mscal(Q(p), idmat()), dyad(p), -1))", "madd(mscal(Q(p), idmat()), dyad(p), -2))"),
]
os.makedirs(os.path.join(HERE, "mut"), exist_ok=True)
only = sys.argv[1:]
for name, src, old, new in MUTS:
    if only and not any(o in name for o in only):
        continue
    txt = open(src).read()
    assert txt.count(old) == 1, (name, txt.count(old))
    d = os.path.join(HERE, "mut", name)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "check.py"), "w").write(txt.replace(old, new))
    r = subprocess.run(["python3", LAB + "/colony/runcheck.py", os.path.join(d, "check.py")],
                       capture_output=True, text=True, cwd=LAB)
    lines = [l.split("   ")[0] for l in r.stdout.splitlines() if l.startswith(("PASS", "FAIL"))]
    nf = sum(l.startswith("FAIL") for l in lines)
    print(f"== {name}: {nf} of {len(lines)} functions fail")
    for l in lines:
        if l.startswith("FAIL"):
            print("   ", l)
