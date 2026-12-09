import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib'); sys.path.insert(0, sys.argv[1])
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
for p, q in [(1, 1), (3, 0), (1, 3), (2, 2), (0, 3)]:
    sq = GA.sig(p, q); rho = sample_density(sq, 3, p + 2 * q)
    row = []
    for P in (blade_atoms(sq)[0], orbit_atom(sq, blade_atoms(sq)[0], element(sq, 11))):
        lam, A, rest = reduce_once(sq, rho, P); row.append((lam * tau(A), tau(rest)))
    print((p, q), row)
for p, q in [(2, 2), (3, 0), (1, 3), (0, 3)]:
    sq = GA.sig(p, q); blades = GA.all_blades(p + q)
    P = blade_atoms(sq)[0]; Q = orbit_atom(sq, P, element(sq, p + 2 * q))
    b1 = next(b for b in blades if b and dsign(b, sq) == 1); nu = lin((1, ONE), (2, blade(b1)))
    print((p,q), b1, [tau(prod(sq, nu, A)) for A in (P,Q)], [tau(A) for A in (P,Q)])
