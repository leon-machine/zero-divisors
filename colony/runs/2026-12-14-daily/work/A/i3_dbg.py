import sys, os
sys.path.insert(0, 'lib')
import tp_premise, GA
tp_premise.configure('store')
import importlib.util
spec = importlib.util.spec_from_file_location("c", "store/claims/synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form/check.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
w = c.Weyl(1, c.ALL_PLUS)
x = {(0,0,0,0): GA.qi(1,0)}
for i in range(8):
    for j in range(i+1, 8):
        lhs = c.st_add(w.zf(i, w.zf(j, x)), w.zf(j, w.zf(i, x)), -1)
        if lhs or c.A_GRAM[i][j]:
            print(i, j, lhs, c.A_GRAM[i][j])
en = c.st_scal(c.J, w.q_weyl([[v/2 for v in r] for r in c.L_Z], x))
print('en', en)
hz = {}
for i in range(8):
    hz = c.st_add(hz, w.zf(i, w.zf(i, x)))
print('hz', hz)
print('---- iv')
from itertools import product
mono3 = [n for n in product(range(4), repeat=4) if sum(n) <= 3]
for cc in (1, -1):
    for pol in [(1,1,1,1), (-1,-1,-1,-1), (1,1,-1,-1)]:
        w = c.Weyl(cc, pol)
        herm = True
        for x, y in ((c.TEST_STATES[-1], c.TEST_STATES[-2]), (c.TEST_STATES[3], c.TEST_STATES[-2])):
            for i in range(8):
                herm &= w.form(w.zf(i, x), y) == w.form(x, w.zf(i, y))
        positive = all(w.weight(n) > 0 for n in mono3)
        energies = [sum(F(pol[k] * (2 * n[k] + 1), 4) for k in range(4)) for n in mono3]
        print(cc, pol, 'herm', herm, 'pos', positive, min(energies), max(energies), w.weight((1,0,0,0)), w.weight((1,1,0,0)))
