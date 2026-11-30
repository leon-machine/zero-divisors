import sys, os, importlib.util
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
spec = importlib.util.spec_from_file_location("ck", os.path.join(LAB, "store/claims/synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order/check.py"))
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
rows = ck.closure_system()
for i, v in enumerate(ck.trivial_directions() + [ck.kinetic_direction(), ck.response_direction()]):
    print(i, ck.solves(rows, v))
mp = [-ck.P[i] for i in ck.SP]
for a in ck.SP:
    gh, _ = ck.grad_R(ck.P); _, gp = ck.grad_D(mp, a)
    tot = ck.ZERO
    for i in ck.SP:
        for j in ck.SP:
            tot = tot + gh[i][j] * gp[i][j]
    print(a, tot.is_zero(), sum(len(gp[i][j].d) for i in ck.SP for j in ck.SP))
print(sum(len(ck.grad_R(ck.P)[0][i][j].d) for i in ck.SP for j in ck.SP))
H1 = ck.space_field(1)
G1, _, fld, TH = ck.einstein_orders(H1)
C0, Ca, det = ck.canonical_side(TH, 0, [0 for _ in ck.W_POT], (0, 0, 0))
print(fld is not None, fld.torsion_free(), ck.part(C0,1).v, -2*G1[0][0].v)
