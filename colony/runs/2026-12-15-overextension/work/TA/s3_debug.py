import sys, importlib.util
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
p = '/home/claude/zero-divisors/store/claims/synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal/check.py'
spec = importlib.util.spec_from_file_location('c', p); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
from itertools import product, permutations
print('ball', len(c.BALL), len(set(c.BALL.values())), c.BALL_CLASH)
small = {c.mob_norm(((a, b), (cc, d))) for a, b, cc, d in product((-1, 0, 1), repeat=4) if a * d - b * cc in (1, -1)}
print('small', len(small), small <= set(c.BALL.values()))
par = c.mat_mul(c.M1, c.M2); print('par', par, c.mat_pow(par, 5))
nil = c.mat_sub(par, c.ID3); print(c.mat_pow(nil,2) != c.ZERO3, c.mat_pow(nil,3) == c.ZERO3, c.order(par,60))
tr = c.mat_mul(c.M12, c.M1); print('tr', c.order(tr, 60), c.mat_pow(c.mat_sub(tr, c.ID3), 3) == c.ZERO3)
print('orders', c.order(c.mat_mul(c.M12, c.M23), 12), c.order(c.mat_mul(c.M1, c.M23), 12))
perms = {c.mat_mod2(c.matrix_of(lambda v, s=s: c.vec(tuple(c.coords(v)[s[i]] for i in range(3))))) for s in permutations(range(3))}
print('perms', len(perms))
# (v)
print('rank', c.GA.rank_of_vectors([[b.get(k, F(0)) for k in c.BLADES] for b in c.BASIS8]))
print('integral', sum(1 for x in c.BASIS8 for y in c.BASIS8 if all(cc.denominator == 1 for cc in c.in_basis8(c.m(x, y)))))
print(c.in_basis8(c.m(c.SW, c.SV)))
frame = [c.coords(x) for x in (c.E, c.EP, c.EM)]; print('frame det', c.det3(frame))
print(c.frame_coords(c.refl(c.C12, c.EP)))
print([c.frame_coords(c.refl(g, x)) for g in (c.A1, c.C23) for x in (c.E, c.EP, c.EM)])
# (vii)
print(c.labelled_orbit(F(22,7)), c.labelled_orbit(F(13,4)))
for name, (p_, d, q, period) in c.QUADS.items():
    n = 6 * len(period) + 12
    print(name, c.cf_quad(p_, d, q, n)[:14], c.cf_quad(p_ + q, d, q, n)[:8], c.cf_quad(-p_, d, -q, n)[:10], c.cf_quad(-p_ * q, d * q * q, p_ * p_ - d, n)[:10], c.cf_quad(-p_ - q, d, -q, n)[:10])
print(c.cf_quad(0,7,-1,6))
print(c.ERA1, c.charpoly(c.ERA1), c.charpoly(c.ERA2), c.charpoly(c.mat_mul(c.ERA2, c.ERA2)))
