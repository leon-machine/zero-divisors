import sys
sys.path.insert(0, 'lib')
import tp_premise, GA
tp_premise.configure('store')
import importlib.util
spec = importlib.util.spec_from_file_location("c", "store/claims/synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra/check.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
for odd in (False, True):
    for fr in c.FRAMES:
        Es = [c.projector(r, odd) for r in fr]
        ws = []
        dims = []
        for k in (1, 2, 3):
            line = c.annihilator([Es[0], Es[k]])
            dims.append(len(line))
            ws.append(c.vec(line[0]))
        orth = [c.pform(ws[i], ws[j]) for i in range(3) for j in range(i)]
        fl = c.is_flag(ws)
        _, ns = c.flag_data(ws)
        which = {}
        for occ in [(0,0,0),(0,1,1),(1,0,1),(1,1,0)]:
            a = c.atom(ns, occ)
            which[occ] = [i for i in range(4) if GA.eq(a, Es[i])]
        print(odd, fr[0], dims, orth, fl, which, GA.eq(c.add(*Es), c.scal(c.HALF, c.add(c.ONE, c.scal(-1 if odd else 1, c.GAMMA)))))
E0, E1, E2 = c.projector((1, 0, 0, 0)), c.projector((1, 1, 0, 0)), c.projector((0, 0, 1, 0))
l1 = c.vec(c.annihilator([E0, E1])[0]); l2 = c.vec(c.annihilator([E0, E2])[0]); l3 = c.vec(c.annihilator([E1, E2])[0])
print(c.pform(l1, l3), c.pform(l1, l2), GA.is_zero(c.m(E0,E1)))
E = c.projector((1,0,0,0)); dims={}
for r in c.rays(1):
    d = len(c.annihilator([E, c.projector(r, True)])); dims[d]=dims.get(d,0)+1
print(dims)
