"""R2: does E3 hold away from the first configuration? For each of the six configurations of the stored check of
field-theory.contact-interactions-tower: m (the coefficient of X in H), |m|^2, the traces of I4 H on the two
parity blocks, dim g1 (phases + I4 H) and dim g2 (split bivectors + I4 H). Exact (Fractions / QI).
"""
import importlib.util
import os
import sys

LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA  # noqa: E402,F401
import tp_premise  # noqa: E402
tp_premise.configure(os.path.join(LAB, "store"))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ST = load(LAB + "/store/claims/field-theory.contact-interactions-tower/check.py", "stored_ct")
E3 = load(LAB + "/store/claims/synthesis.stored-contact-term-with-the-unit-generates-every-even-unitary-map-of-four-modes/check.py", "e3")
which = [int(a) for a in sys.argv[1:]] or list(range(6))
biv = [E3.rep(E3.mul(E3.EV[i], E3.EV[j])) for i in range(4) for j in range(i + 1, 4)]
biv += [E3.rep(E3.mul(E3.FV[i], E3.FV[j])) for i in range(4) for j in range(i + 1, 4)]
ph = [E3.rep(E3.sc(E3.UNIT, E3.ON[j])) for j in range(4)]
ev = [i for i in range(16) if E3.PARITY[i] == 0]
od = [i for i in range(16) if E3.PARITY[i] == 1]
for n in which:
    cf = ST.CONFIGS[n]
    us = [ST._spinor(k) for k in cf]
    H = E3.to_tower(ST._H(us))
    part = E3.weight_part(H, (-1, -1, 1, 1))
    b0 = sorted(E3.X)[0]
    m = part.get(b0, E3.ZQ) / E3.X[b0]
    exact = E3.subq(part, E3.sc(m, E3.X)) == {}
    G = E3.rep(E3.sc(E3.UNIT, H))
    tr = (sum((G[i][i] for i in ev), E3.ZQ), sum((G[i][i] for i in od), E3.ZQ))
    d1 = E3.closure_dimension(ph + [G], 40)
    d2 = E3.closure_dimension(biv + [G], 140)
    print("config", n, cf, "m =", m, "part = m X:", exact, "|m|^2 =", m.re * m.re + m.im * m.im,
          "traces", tr, "dim g1 =", d1, "dim g2 =", d2, flush=True)
