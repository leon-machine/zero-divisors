"""Referee RC: targeted perturbations of the two check files. Each perturbation is one textual replacement;
the perturbed copy is run with colony/runcheck.py and must FAIL."""
import subprocess, sys, os
LAB = "/home/claude/phys-graph"
HERE = os.path.dirname(os.path.abspath(__file__))
P = {
 "A": [
  ("A1 surface gravity 1/(2M) in the KMS block", "        kappa = 1 / (4 * M)\n        beta_over_pi = 8 * M", "        kappa = 1 / (2 * M)\n        beta_over_pi = 8 * M"),
  ("A2 exterior parameter with the other sign of time (U = -e^{+kappa u})", "U1, U2 = -1 / x1 ** 2, -1 / x2 ** 2", "U1, U2 = -x1 ** 2, -x2 ** 2"),
  ("A3 Fermi symbol with the opposite orientation", "m = 1 / (1 + q ** 2)\n", "m = q ** 2 / (1 + q ** 2)\n"),
  ("A4 slope jump replaced by equal slopes", "diff = 2 / (U - 4 * Up) - 1 / (U - Up)", "diff = 1 / (U - 1 * Up) - 1 / (U - Up)"),
  ("A5 C^1 map with a different half-power coefficient", "val = sgn * (q ** 2 + F(4, 3) * q ** 3 + q ** 4 / 2)", "val = sgn * (q ** 2 + F(3, 3) * q ** 3 + q ** 4 / 2)"),
  ("A6 rotation-gauge field along e_t dropped", "Om_a = GA.sub(GA.scal(kc * (-beta * bp), SIG_R), GA.scal(-bp, SIG_R))", "Om_a = GA.scal(bp, SIG_R)"),
  ("A7 kernel return asked at theta = 4 pi (c = +1)", "c_full = _num(-1)", "c_full = _num(1)"),
  ("A8 sheet normal replaced by the outgoing null vector", "    n = GA.sub(G0, G1)\n    vals = []", "    n = GA.add(G0, G1)\n    vals = []"),
 ],
 "B": [
  ("B1 radial reversal replaced by transverse reversal", "rr = atom(s0=-1)", "rr = atom(s2=-1)"),
  ("B2 mass term acting on the left (swaps the eigenspaces)", "third = GA.scal(-F(mf), m(phi, G0))", "third = GA.scal(-F(mf), m(G0, phi))"),
  ("B3 continuation in the opposite direction for the unit -J", "    D = lin((1, A[\"Pp\"]), (Q, A[\"Pm\"]))\n    Di = lin((1, A[\"Pp\"]), (1 / F(Q), A[\"Pm\"]))", "    Qe = Q if GA.eq(unit, A[\"J\"]) else 1 / F(Q)\n    D = lin((1, A[\"Pp\"]), (Qe, A[\"Pm\"]))\n    Di = lin((1, A[\"Pp\"]), (1 / F(Qe), A[\"Pm\"]))"),
  ("B4 non-unitary coupling row", "((F(3, 5), F(0)), (F(0), F(4, 5)), F(9, 25))", "((F(3, 5), F(0)), (F(0), F(3, 5)), F(9, 25))"),
  ("B5 sphere coupling without gamma^0 gamma^1 on the left", "second = GA.scal(F(lw), m(S01, phi, G0, IS3))", "second = GA.scal(F(lw), m(phi, G0, IS3))"),
  ("B6 I sigma_3 replaced by the radial bivector", "IS3 = m(G2, G1) ", "IS3 = m(G1, G0) "),
 ],
}
for key in ("A", "B"):
    src = open(os.path.join(HERE, "check%s_orig.py" % key)).read()
    for name, old, new in P[key]:
        if src.count(old) != 1:
            print("SKIP (pattern count %d): %s" % (src.count(old), name)); continue
        d = os.path.join(HERE, "tmp_" + name.split()[0]); os.makedirs(d, exist_ok=True)
        f = os.path.join(d, "check.py"); open(f, "w").write(src.replace(old, new))
        out = subprocess.run([sys.executable, os.path.join(LAB, "colony/runcheck.py"), f], capture_output=True, text=True).stdout
        fails = [l[:150] for l in out.splitlines() if l.startswith("FAIL")]
        print(("CAUGHT  " if fails else "MISSED  ") + name); [print("    ", l) for l in fails]
