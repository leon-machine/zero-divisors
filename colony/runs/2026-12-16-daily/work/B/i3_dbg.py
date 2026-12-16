import sys, importlib.util
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import tp_premise
tp_premise.configure("/home/claude/zero-divisors/store")
spec = importlib.util.spec_from_file_location("chk", "/home/claude/zero-divisors/store/claims/synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes/check.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from fractions import Fraction as F
from itertools import product, combinations
import GA
prod, dagger, scalar, tau, ONE, HALF = m.prod, m.dagger, m.scalar, m.tau, m.ONE, m.HALF
# (i)
sq = m.SQ8
e, f, v, w, on, off, p0 = m.modes(4, sq)
bminus = prod(sq, *f)
t = m.record_generator(sq, v, w, on)
print("T props", dagger(t, sq) == GA.neg(t), prod(sq, t, t, t) == GA.neg(t))
for (a, b, h) in m.TRIPLES[:1]:
    cos, sin = F(a, h), F(b, h)
    pi = GA.add(prod(sq, on[2], off[3]), prod(sq, off[2], on[3]))
    rot = GA.add(GA.sub(ONE, pi), GA.scal(cos, pi), GA.scal(sin, GA.sub(prod(sq, v[2], w[3]), prod(sq, v[3], w[2]))))
    us = GA.add(off[0], prod(sq, on[0], rot)); u = m.rotation(sq, t, cos, sin)
    print("u == stored", u == us, "unitary", prod(sq, u, dagger(u, sq)) == ONE)
    for (x, y) in ((F(3,5), F(4,5)), (F(-4,5), F(3,5))):
        psi = prod(sq, GA.add(GA.scal(x, v[0]), GA.scal(y, v[1])), v[2], p0)
        atom = prod(sq, psi, dagger(psi, sq))
        print(" atom idem", prod(sq, atom, atom) == atom, scalar(atom))
        image = prod(sq, u, atom, dagger(u, sq))
        print(" tau_2(image)", tau(sq, bminus, F(2), image), "expected", (1 + 2*x*y*sin*2)/16)
u = m.rotation(sq, t, F(0), F(1))
psi = prod(sq, GA.add(GA.scal(F(3, 5), v[0]), GA.scal(F(4, 5), v[1])), v[2], p0)
image = prod(sq, u, psi, dagger(psi, sq), dagger(u, sq))
print("full record:", tau(sq, bminus, F(2), image), tau(sq, bminus, F(-2), image))
for sign in (1, -1):
    psi = prod(sq, GA.add(v[0], GA.scal(F(sign), v[1])), v[2], p0)
    atom = GA.scal(HALF, prod(sq, psi, dagger(psi, sq)))
    b1 = GA.scal(HALF, prod(sq, GA.add(e[0], e[1]), GA.add(f[0], f[1])))
    b2 = GA.scal(HALF, prod(sq, GA.sub(e[0], e[1]), GA.sub(f[0], f[1])))
    found = None
    for sg in product((1, -1), repeat=4):
        fa = ONE
        for s, b in zip(sg, (b1, b2, prod(sq, e[2], f[2]), prod(sq, e[3], f[3]))):
            fa = prod(sq, fa, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), b))))
        if fa == atom: found = sg
    print("sign", sign, "flag atom signs", found)
    image = prod(sq, u, atom, dagger(u, sq))
    for s2 in (1, -1):
        y = GA.add(prod(sq, v[0], v[3], p0), GA.scal(F(s2), prod(sq, v[1], v[2], p0)))
        print("   image == proj of s14 %+d s23:" % s2, image == GA.scal(HALF, prod(sq, y, dagger(y, sq))))
    print("   weights", [tau(sq, bminus, c, image) for c in m.C_VALUES])
g = GA.scal(F(1, 5), prod(sq, GA.sub(e[0], GA.scal(F(2), e[1])), GA.sub(f[0], GA.scal(F(2), f[1]))))
print("g unitary", prod(sq, g, dagger(g, sq)) == ONE, prod(sq, g, dagger(g, sq)))
print(" g v1 g^-1 =", prod(sq, g, v[0], dagger(g, sq)) == GA.add(GA.scal(F(3,5), v[0]), GA.scal(F(4,5), v[1])), prod(sq, g, v[0], dagger(g, sq)))
ug, gu = prod(sq, u, g), prod(sq, g, u)
strings = {}
vals_ug = {}; vals_gu = set()
for bits in product((0, 1), repeat=4):
    p = ONE
    for j, bit in enumerate(bits): p = prod(sq, p, on[j] if bit else off[j])
    vals_ug[bits] = tau(sq, bminus, F(2), prod(sq, ug, p, dagger(ug, sq)))
    vals_gu.add(tau(sq, bminus, F(2), prod(sq, gu, p, dagger(gu, sq))))
print("ug:", {k: str(x) for k, x in vals_ug.items() if x != F(1,16)}); print("gu:", vals_gu)
print("---- (iii)")
sq, e, f, v, w, on, off, p0, i4 = m.unit_setting()
bminus = prod(sq, *f)
b = [prod(sq, e[j], f[j]) for j in range(4)]
print("b = 1 - 2 on:", all(b[j] == GA.sub(ONE, GA.scal(F(2), on[j])) for j in range(4)))
u = GA.scal(HALF, prod(sq, GA.add(ONE, prod(sq, i4, b[0])), GA.add(ONE, prod(sq, i4, b[1]))))
print(prod(sq, u, dagger(u, sq)) == ONE, prod(sq, u, e[0], dagger(u, sq)) == GA.neg(prod(sq, i4, f[0])), prod(sq, dagger(u, sq), bminus, u) == GA.neg(prod(sq, e[0], e[1], f[2], f[3])))
bs = [prod(sq, e[0], f[2]), prod(sq, e[1], f[3]), prod(sq, e[2], f[0]), prod(sq, e[3], f[1])]
tab = {}
for signs in product((1, -1), repeat=4):
    atom = ONE
    for s, bb in zip(signs, bs): atom = prod(sq, atom, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), bb))))
    image = prod(sq, u, atom, dagger(u, sq))
    tab[signs] = (tau(sq, bminus, F(2), image), tau(sq, bminus, HALF, image))
for k, x in tab.items(): print(k, x, k[0]*k[1], k[0]*k[1]*k[2]*k[3])
atom = ONE
for bb in bs: atom = prod(sq, atom, GA.scal(HALF, GA.add(ONE, bb)))
for (a2, b2, h2) in m.TRIPLES:
    cos, sin = F(a2, h2), F(b2, h2)
    ut = prod(sq, GA.add(GA.sc(cos), GA.scal(sin, prod(sq, i4, b[0]))), GA.add(GA.sc(cos), GA.scal(sin, prod(sq, i4, b[1]))))
    print(a2, b2, h2, tau(sq, bminus, F(2), prod(sq, ut, atom, dagger(ut, sq))), (1 + (2 * cos * sin) ** 2 * 2) / 16, (1 - (2 * cos * sin) ** 2 * 2) / 16)
uq = GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), prod(sq, i4, b[0], b[1])))
print("uq", prod(sq, uq, dagger(uq, sq)) == ONE, tau(sq, bminus, F(2), prod(sq, uq, atom, dagger(uq, sq))))
print("---- (iv)")
gens = e + [prod(sq, i4, x) for x in f]
print([ (prod(sq, g, g) == ONE, dagger(g, sq) == g, GA.reverse(g) == g) for g in gens])
full = prod(sq, v[0], v[1], v[2], v[3], p0); yplus = GA.add(p0, full)
piplus = GA.scal(HALF, prod(sq, yplus, dagger(yplus, sq)))
print("piplus idem", prod(sq, piplus, piplus) == piplus, scalar(piplus), "P0 null", prod(sq, GA.reverse(p0), p0) == {}, "yplus not null", prod(sq, GA.reverse(yplus), yplus) != {})
vectors = []
for coeffs in m.EIGHT_VECTORS:
    y = {}
    for c, g in zip(coeffs, gens):
        if c: y = GA.add(y, GA.scal(F(c), g))
    vectors.append((y, sum(F(c) * F(c) for c in coeffs)))
for word in m.PRODUCTS:
    g = ONE; norm = F(1)
    for k in word:
        g = prod(sq, g, vectors[k][0]); norm *= vectors[k][1]
    psi = prod(sq, g, p0)
    image = GA.scal(1 / norm, prod(sq, psi, dagger(psi, sq)))
    print(word, "g~g ok", prod(sq, GA.reverse(g), g) == GA.sc(norm), "dag=rev", dagger(g, sq) == GA.reverse(g), "null", prod(sq, GA.reverse(psi), psi) == {},
          "img", image == GA.scal(1 / norm, prod(sq, g, p0, GA.reverse(g))), "val", scalar(prod(sq, piplus, image)))
t4 = GA.sub(prod(sq, v[0], v[1], v[2], v[3]), prod(sq, w[3], w[2], w[1], w[0]))
u4 = m.rotation(sq, t4, F(3, 5), F(4, 5))
print("quartic", scalar(prod(sq, piplus, u4, p0, dagger(u4, sq))))
t = m.record_generator(sq, v, w, on); u = m.rotation(sq, t, F(0), F(1))
psi = prod(sq, GA.add(v[0], v[1]), v[2], p0); atom = GA.scal(HALF, prod(sq, psi, dagger(psi, sq)))
y = GA.sub(prod(sq, v[0], v[3], p0), prod(sq, v[1], v[2], p0)); pi14 = GA.scal(HALF, prod(sq, y, dagger(y, sq)))
print("rec", scalar(prod(sq, pi14, u, atom, dagger(u, sq))))
yminus = GA.sub(p0, full); piminus = GA.scal(HALF, prod(sq, yminus, dagger(yminus, sq)))
flip = prod(sq, e[0], e[3])
print("moved", pi14 == prod(sq, flip, piminus, GA.reverse(flip)), pi14 == prod(sq, flip, piplus, GA.reverse(flip)))
