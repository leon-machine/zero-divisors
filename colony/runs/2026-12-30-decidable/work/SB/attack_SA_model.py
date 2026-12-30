"""Scratch: SA's selector structure (omega, s, kappa, R) declares event k by the UNCONDITIONAL weight omega(E_k),
each event on its own rungs. Test it on two events. Exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
exec(open('compute1.py').read().split("for u in (F(0)")[0])
rho = rho_of(F(-1, 2))
# (1) two commuting records on the stored entangled state
for (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1)):
    Fa, Gb = proj(A[i], 1), proj(B[j], 1)
    pa, pb, pab = val(rho, Fa), val(rho, Gb), val(rho, mul(Fa, Gb))
    print('settings', (i + 1, j + 1), 'omega(E1)', pa, 'omega(E2)', pb, 'frequency of (+,+) declared by the structure', pa * pb, 'weight of the pair under (P)', pab)
print('S of the declared outcomes: 0; stored value 14/5')
# (2) the same projector recorded twice: one mode pair, psi = 3/5 phi0 + 4/5 phi1 (weight 9/25)
p = F(9, 25)
print('same record twice: frequency of declared (+,-) =', p * (1 - p), '; weight under (P) of E(1-E)E = 0')
# n rungs: counts
for n in (4,):
    N = 2 ** n
    c = -((-(p * N).numerator) // (p * N).denominator)
    print('n =', n, 'declared (+,-) on', c * (N - c), 'of', N * N, 'pairs of strings')
