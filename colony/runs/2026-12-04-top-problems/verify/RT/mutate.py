"""Referee RT: targeted perturbations of the three checks. Copies check.py, applies one textual mutation,
runs colony/runcheck.py on the copy, and reports which check functions fail."""
import os, subprocess, sys, shutil
LAB = "/home/claude/phys-graph"
HERE = os.path.dirname(os.path.abspath(__file__))
E1 = "synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class"
E2 = "synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order"
E3 = "synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces"
MUT = [
 # entity, label, old, new
 (E1, "1a radial weight 1/2 -> 1 (rho = r dr)", "return [GA.scal(s, UP[1]), UP[0], UP[2], UP[3]]", "return [GA.scal(s * s, UP[1]), UP[0], UP[2], UP[3]]"),
 (E1, "1b adjoint of the gauge field: beta -> 2 beta in hbT only", "return GA.sub(b, GA.scal(beta * GA.dot(b, E[1], S13), E[0]))", "return GA.sub(b, GA.scal(2 * beta * GA.dot(b, E[1], S13), E[0]))"),
 (E1, "1c model: G(dt,dt) 1 -> 2 (det no longer -r)", "return [[n * n - r, -n, F(0), F(0)], [-n, F(1), F(0), F(0)]", "return [[n * n - r, -n, F(0), F(0)], [-n, F(2), F(0), F(0)]"),
 (E1, "1d completion: H(n0,ninf) = -1 -> +1", "h[4][5] = h[5][4] = F(-1)", "h[4][5] = h[5][4] = F(1)"),
 (E1, "1e completion: transversal dt(u) = 1/m -> 1", "enumerate([F(0), 1 / m, F(0), F(0)])", "enumerate([F(0), F(1), F(0), F(0)])"),
 (E1, "1f cosmological series: lam/m^2 -> lam/m", "a[3] = lam / (m * m)", "a[3] = lam / m"),
 (E1, "1g far-side signature claim (2,2) -> (1,3)", "ok = ok and det(G) == -r and sig(G) == (2, 2, 0)", "ok = ok and det(G) == -r and sig(G) == (1, 3, 0)"),
 (E1, "1h sample count 23 -> 22 (the label says 22)", "ok = ok and count == 23", "ok = ok and count == 22"),
 (E2, "2a null vector k = e_t - e_r -> e_t - 2 e_r", "K = GA.sub(E[0], E[1]) ", "K = GA.sub(E[0], GA.scal(2, E[1])) "),
 (E2, "2b N: mass term -2Mr -> -Mr (field unchanged)", "return Q2 - 2 * M * r + r * r - L * r ** 4 / 3", "return Q2 - M * r + r * r - L * r ** 4 / 3"),
 (E2, "2c charged order two -> three (g N == r^3)", "ok = ok and g * Npol(M, Q2, L, r) == r ** 2", "ok = ok and g * Npol(M, Q2, L, r) == r ** 3"),
 (E2, "2d Killing covector coefficient -2H/f -> -2H", "return GA.add(DT, GA.scal(-h2 / (1 - h2), DR))", "return GA.add(DT, GA.scal(-h2, DR))"),
 (E2, "2e charge sign in the field: -Q2 -> +Q2", "return (2 * M * r - Q2 + L * r ** 4 / 3) / (r * r)", "return (2 * M * r + Q2 + L * r ** 4 / 3) / (r * r)"),
 (E2, "2f charged far side claimed (0,4) -> (2,2)", "ok = ok and GA.congruence_signature(diag(-Nm, -r / Nm, -1, -1))[:2] == (0, 4)", "ok = ok and GA.congruence_signature(diag(-Nm, -r / Nm, -1, -1))[:2] == (2, 2)"),
 (E3, "3a l = (e0 - e1)/2 -> e0 - e1 (k.l = 2)", "LV = GA.scal(F(1, 2), GA.sub(E[0], E[1]))", "LV = GA.scal(F(1), GA.sub(E[0], E[1]))"),
 (E3, "3b corank-one profile weights (1/2,0,0,0) -> (1/2,1/2,0,0)", "R = rescaled(sigma, u, (1, 0, 0, 0))\n            ok = ok and R == [[sigma, u, 0, 0]", "R = rescaled(sigma, u, (1, 1, 0, 0))\n            ok = ok and R == [[sigma, u, 0, 0]"),
 (E3, "3c pulse H = sigma/(2 rho) -> sigma/rho", "H = sigma / (2 * u * u)\n    cov", "H = sigma / (u * u)\n    cov"),
 (E3, "3d zero-rotation transition entry (s+2m) -> (s+m)", "T = [[-(s + 2 * m) / (2 * (s + m)), s / 2], [1 / (s + m), F(1)]]", "T = [[-(s + m) / (2 * (s + m)), s / 2], [1 / (s + m), F(1)]]"),
 (E3, "3e face rank claim 2 -> 3", "ok = ok and GA.field_rank(G0) == 2 and len(GA.field_kernel(G0)) == 2", "ok = ok and GA.field_rank(G0) == 3 and len(GA.field_kernel(G0)) == 2"),
 (E3, "3f k not null: k = e0 + e1 -> e0 + e1 + e2", "KV = GA.add(E[0], E[1]) ", "KV = GA.add(GA.add(E[0], E[1]), E[2]) "),
]
for ent, label, old, new in MUT:
    src = open(f"{LAB}/store/claims/{ent}/check.py").read()
    if src.count(old) != 1:
        print(f"SKIP {label}: pattern count {src.count(old)}"); continue
    d = os.path.join(HERE, "mut", label.split()[0]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "check.py"), "w").write(src.replace(old, new))
    p = subprocess.run([sys.executable, f"{LAB}/colony/runcheck.py", os.path.join(d, "check.py")], capture_output=True, text=True, cwd=LAB)
    out = p.stdout + p.stderr
    fails = [l.split()[1] for l in out.splitlines() if l.startswith(("FAIL", "ERROR"))]
    npass = sum(1 for l in out.splitlines() if l.startswith("PASS"))
    print(f"{label}\n    -> {len(fails)} failing, {npass} passing: {', '.join(fails) if fails else 'NOT DETECTED'}")
    if not fails and npass == 0: print(out[-600:])
