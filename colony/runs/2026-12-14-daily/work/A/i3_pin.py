import sys
sys.path.insert(0, 'lib')
import tp_premise, GA
tp_premise.configure('store')
import importlib.util
spec = importlib.util.spec_from_file_location("c", "store/claims/synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form/check.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
LX = c.lmat(c.m6(c.E0, c.E1))
for cc in (1, -1, F(-3,2)):
    w = c.Weyl(cc, c.ALL_PLUS)
    print(cc, 'Q(e0e1) vac =', w.q_weyl(LX, {(0,0,0,0): GA.qi(1,0)}))
    print(cc, 'Q(e0e1) z1 =', w.q_weyl(LX, {(1,0,0,0): GA.qi(1,0)}))
