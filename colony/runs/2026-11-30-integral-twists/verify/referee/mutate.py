"""Targeted perturbations of the entity's check (copy in this folder; the entity is not edited)."""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, "../../../../.."))
src = open(os.path.join(HERE, "orig_check.py")).read()
MUT = [
 ("M1 target 1+sqrt2 -> 1+sqrt3 for Z^3", "target = _qenc(unit, 2)", "target = _qenc(unit, 3)"),
 ("M2 twist-1/3 Weber form f1(3r)/f1(r) -> f(3r)/f(r)", "F(1, 3): _idiv(w3[1], w1[1]),", "F(1, 3): _idiv(w3[0], w1[0]),"),
 ("M3 degree-three lattice -> degree five (m^2+5n^2)", "s = m * m + 3 * n * n\n", "s = m * m + 5 * n * n\n"),
 ("M4 self-dual ratio sqrt6 -> sqrt7 in the entropy sum", "    r6 = _sqrt(6)\n    c = (_dn(pl * r6[0])", "    r6 = _sqrt(7)\n    c = (_dn(pl * r6[0])"),
 ("M5 wrong root Z^6 = 3 - 2 sqrt2 for f_1(sqrt6)^6", "_overlap(_ipow(gd, 6), _qenc((F(4), F(2)), 2))", "_overlap(_ipow(gd, 6), _qenc((F(4), F(-2)), 2))"),
 ("M6 twist-1/6 inversion constant 1/(3r) -> 1/(2r)", "inv = _phi_direct(F(1, 6), 1 / (3 * r), TERMS)", "inv = _phi_direct(F(1, 6), 1 / (2 * r), TERMS)"),
 ("M7 twist 1/3 duality 2/(3r) -> 1/(r)", "dual = _phi_direct(F(1, 3), 2 / (3 * r), TERMS)", "dual = _phi_direct(F(1, 3), 1 / r, TERMS)"),
]
for name, a, b in MUT:
    assert src.count(a) == 1, name
    p = os.path.join(HERE, "mut_check.py")
    open(p, "w").write(src.replace(a, b))
    out = subprocess.run([sys.executable, os.path.join(LAB, "colony/runcheck.py"), p], capture_output=True, text=True)
    fails = [l.split()[1] for l in out.stdout.splitlines() if l.startswith("FAIL")]
    print(name, "->", "KILLED by " + ",".join(fails) if fails else "SURVIVES", flush=True)
os.remove(os.path.join(HERE, "mut_check.py"))
