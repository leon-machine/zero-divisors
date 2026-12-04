"""RK perturbations of the tree-tensor check (exact arithmetic). Run: python3 tt_perturb.py <LAB>"""
import sys, os
LAB = sys.argv[1]
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tt_check as T
from fractions import Fraction as Fr

ann = T.ANNIHILATION
comp = T.scattering_channel()
pairs = [(0, 1), (1, 2), (0, 2)]
# P1: flip the sign of the cubic Yang-Mills vertex: the Born tensor should follow lambda = +1, not -1
m = T.Model(cubic=-1)
ok_m1, _ = T.agree(m, ann, -1, pairs)
ok_p1, nz = T.agree(m, ann, +1, pairs)
print("P1 cubic sign flipped: agrees with lambda=-1:", ok_m1, "; with lambda=+1:", ok_p1, "(nonzero", nz, ")")

# P2: break the emission vertex: weight the outgoing-momentum term by 2 (vertex no longer (p_in + p_out).u)
class Bad(T.Model):
    def emit(self, phA, phB, A):
        (vA, qA), (vB, qB), (a, e, k) = phA, phB, A
        X = self.X[a]
        return T.UNIT * (T.dot(qA, e) * T.ip(vA, T.apply(X, vB)) + 2 * T.dot(qB, e) * T.ip(vB, T.apply(X, vA)))
okb, _ = T.agree(Bad(), ann, -1, pairs)
okb2, _ = T.agree(Bad(), comp, -1, pairs)
print("P2 asymmetric emission vertex: agrees (annihilation):", okb, "; (Compton):", okb2)

# Control: the unperturbed model in a third channel of my own (rational null momenta, on-shell scalars)
p = (Fr(3), Fr(0), Fr(0), Fr(0))           # m^2 = 9
k1 = (Fr(-2), Fr(0), Fr(-2), Fr(0))        # absorbed quantum (null), incoming as -k1
# emitted quantum: k2 = E (1, s, 0, c) with c^2 + s^2 = 1: take (3/5, 4/5); energy fixed by Q(p') = 9
s_, c_ = Fr(3, 5), Fr(4, 5)
# p' = p - k1 - k2; Q(p') = Q(p - k1) - 2 (p - k1).k2 ; Q(p - k1) = 9 - 2 p.k1
pk1 = tuple(p[i] - k1[i] for i in range(4))
d = lambda a, b: a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3]
n2 = (Fr(1), s_, Fr(0), c_)
E = (d(pk1, pk1) - 9) / (2 * d(pk1, n2))
k2 = tuple(E * x for x in n2)
pp = tuple(pk1[i] - k2[i] for i in range(4))
assert d(pp, pp) == 9 and d(k1, k1) == 0 == d(k2, k2) and d(k1, k2) != 0
okc, nzc = T.agree(T.Model(), (p, pp, k1, k2), -1, [(0, 1), (2, 0), (1, 3)])
print("Control, own channel k2 =", k2, ": agrees with lambda=-1:", okc, "(nonzero", nzc, ")")
