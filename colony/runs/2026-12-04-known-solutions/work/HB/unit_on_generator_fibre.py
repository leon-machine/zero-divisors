"""Scratch (attack on the gauge-covariance entity, clause (i)): which unit is the complex structure of the Dirac
solution space, and do left I_4 and right I sigma_3 agree on the fibre E_k = even / ker(k .)?
Massive plane wave at rest: psi = psi0 exp(-I s3 m t); D psi I s3 = m psi g0 reduces to g0 psi0 = psi0 g0 ... we test the
algebraic condition p psi0 = m psi0 g0 for p = m g0 and its image under left I4 and right I s3."""
import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA
SQ = GA.sig(1, 3)
def m(*xs):
    o = GA.sc(1)
    for x in xs:
        o = GA.mul(o, x, SQ)
    return o
G0, G1, G2, G3 = [GA.gen(i) for i in range(4)]
I4 = m(G0, G1, G2, G3)
IS3 = m(G2, G1)
mass = F(2)
p = GA.scal(mass, G0)
# a solution amplitude: psi0 with g0 psi0 g0 = psi0 (commutes with g0): psi0 = 1 + 3 g1g2 + (1/2) g2g3...
psi0 = GA.add(GA.sc(1), GA.add(GA.scal(F(3), m(G1, G2)), GA.scal(F(1, 2), m(G2, G3))))
sol = lambda x: GA.eq(m(p, x), GA.scal(mass, m(x, G0)))
print('psi0 solves:', sol(psi0))
print('psi0 I sigma3 (right) solves:', sol(m(psi0, IS3)))
print('I4 psi0 (left) solves:', sol(m(I4, psi0)))
# fibre: k ingoing null, does [I4 X] = [X I s3] in E_k?
k = GA.sub(G0, G1)
X = psi0
d = GA.sub(m(I4, X), m(X, IS3))
print('k (I4 X - X I s3) == 0 ?', GA.eq(m(k, d), GA.sc(0)))
