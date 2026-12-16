import sys, os, importlib.util
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
p = os.path.join(LAB, "store/claims/synthesis.stored-contact-term-with-the-unit-generates-every-even-unitary-map-of-four-modes/check.py")
spec = importlib.util.spec_from_file_location("c", p); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
QI = c.QI
H = c.to_tower(c.stored_contact_term()[0])
T, Y2, Y3, m = c.separating_generator(H)
Xd = c.dag(c.X)
print(1, c.subq(Y2, c.sc(c.UNIT, c.addq(c.sc(m, c.X), c.sc(m.conj(), Xd)))) == {})
print(2, c.subq(Y3, c.subq(c.sc(m, c.X), c.sc(m.conj(), Xd))) == {})
print(3, c.subq(T, c.subq(c.X, Xd)) == {}, all(x.im == 0 for x in T.values()), len(T))
print(4, c.addq(c.mul(c.mul(T, T), T), T) == {}, c.addq(c.dag(T), T) == {})
print(5, c.tau(F(0), c.E0), c.tau(F(2), c.E0), c.mul(c.E0, c.E0) == c.E0)
u = c.rotation(T, F(3, 5), F(4, 5))
print(6, c.subq(c.mul(u, c.dag(u)), c.ID8) == {}, all(x.im == 0 for x in u.values()))
Eu = c.mul(c.mul(u, c.E0), c.dag(u))
for cc in (F(0), F(1), F(-1), F(2), F(-2), F(1, 2)):
    print(cc, c.tau(cc, Eu), QI((1 - 2 * F(3,5) * F(4,5) * cc) / 16), c.tau(cc, Eu) == QI((1 - 2 * F(3,5) * F(4,5) * cc) / 16))
G = c.sc(4, Y2)
print(7, c.addq(c.mul(c.mul(G, G), G), G) == {}, c.addq(c.dag(G), G) == {})
u2 = c.rotation(G, F(3, 5), F(4, 5))
print(8, (c.tau(F(1), c.mul(c.mul(u2, c.E0), c.dag(u2))).re - F(1, 16)) * 16, m.im * 4)
