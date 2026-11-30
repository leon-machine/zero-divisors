"""Second pass, entity 2: rerun the new Jacobi check on all 76076 triples and break it by perturbations.
Imports a COPY of the entity's check.py (helpers only); the perturbations are mine."""
import sys, shutil, importlib, random
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise
tp_premise.premise = lambda *a, **k: None
shutil.copy('/home/claude/zero-divisors/store/claims/synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels/check.py', 'ck2_copy.py')
ck = importlib.import_module('ck2_copy')
v, w, P, psi, phi, blades, mats, coords = ck._module()
n = 16
B = ck._bivector_family(mats, blades); Bd = ck._dual(B)
Cso = ck._tensor(B, Bd); CN = ck._cas([ck._one(n)])
FB = B + [ck._one(n)]; N = len(FB) + 2 * n
def D_of(a, b): return ck._D(ck._combo((a, Cso), (b, CN)), n)
runs = {'sugawara (1/6, 1/2)': D_of(F(1, 6), F(1, 2)),
        'scaled (1/3, 1)': D_of(F(1, 3), F(1)),
        '(1/5, 1/2)': D_of(F(1, 5), F(1, 2)),
        '(1/6, 1/2 + 1/64)': D_of(F(1, 6), F(1, 2) + F(1, 64)),
        '(1/4, 1/2)': D_of(F(1, 4), F(1, 2))}
names = list(runs)
tables = ck._structure_constants(FB, n, [runs[k] for k in names])
res = {}
for k, sc in zip(names, tables):
    res[k] = ck._jacobi_on_all_triples(sc, N)
    print(k, len(sc), res[k])
assert res['sugawara (1/6, 1/2)'][2] == 0 and res['scaled (1/3, 1)'][2] == 0
assert all(res[k][2] > 0 for k in names[2:])
# single-constant perturbations of the passing table
sc0 = tables[0]
random.seed(7)
keys = sorted(sc0)
picks = {'a current-current bracket': next(p for p in keys if p[0] < 46 and p[1] < 46),
         'a current-channel bracket': next(p for p in keys if p[0] < 46 and 46 <= p[1] < 62),
         'a channel-dual bracket': next(p for p in keys if 46 <= p[0] < 62 and p[1] >= 62)}
for name, pair in picks.items():
    sc = dict(sc0); c = dict(sc[pair]); k0 = sorted(c)[0]; c[k0] = c[k0] * 2; sc[pair] = c
    r = ck._jacobi_on_all_triples(sc, N)
    print('one coefficient doubled in', name, pair, '->', r)
    assert r[2] > 0
print('ok')
