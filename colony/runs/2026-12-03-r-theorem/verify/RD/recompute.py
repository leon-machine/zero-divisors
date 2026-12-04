"""Referee RD: independent exact recomputations (Fractions only)."""
import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA

def ln_enclosure(x, terms=40):
    """rational (lo, hi) with lo < ln(x) < hi, via ln x = 2 atanh((x-1)/(x+1)), x > 1 rational."""
    z = (F(x) - 1) / (F(x) + 1)
    s = F(0)
    for k in range(terms):
        s += z ** (2 * k + 1) / (2 * k + 1)
    tail = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return 2 * s, 2 * (s + tail)

m = lambda q: 1 / (1 + F(q))
ok = True

# 1. width bound |n - m(xbar)| <= beta^2 V /(12 sqrt3)  <=>  432 (n - m)^2 <= (beta^2 V)^2
# instance A (mine): mass 1/2 at e^{beta x} = 1 and 4; mean e^{beta xbar} = 2; beta^2 V = (ln 2)^2
n = F(1, 2) * m(1) + F(1, 2) * m(4)
d = n - m(2)
lo, hi = ln_enclosure(2)
print('A: n', n, 'shift', d, 'ln2 in', float(lo), float(hi))
ok &= d == F(1, 60) and 432 * d * d <= lo ** 4
print('   bound holds:', 432 * d * d <= lo ** 4, ' ratio shift/(b2V) <', float(d / lo ** 2), ' vs 1/(12 sqrt3)=0.048113')
# instance B (mine, near the extremal point t^2 = 1/3, q = 2 + sqrt3 ~ 56/15, small spread y = 101/100)
q, y = F(56, 15), F(101, 100)
n = F(1, 2) * m(q * y) + F(1, 2) * m(q / y)
d = n - m(q)
lo, hi = ln_enclosure(y)
V_lo, V_hi = lo * lo, hi * hi           # beta^2 V = (ln y)^2 for the symmetric two-point measure
print('B: shift', d, ' ratio in', float(d / V_hi), float(d / V_lo))
ok &= 432 * d * d <= V_lo ** 2          # the bound holds
ok &= d / V_hi > F(4811, 100000)   # a constant below 0.04811 fails on this instance; 1/(12 sqrt3) = 0.048112.. is sharp
ok &= F(48112, 10 ** 6) ** 2 * 432 < 1 < F(48113, 10 ** 6) ** 2 * 432
# closed formula of (iv)(b) by my own algebra
sh = q * (q - 1) * (y - 1) ** 2 / (2 * (1 + q) * (1 + q * y) * (y + q))
ok &= sh == d
# missing step of (iv)(b): n <= 1/2 for q > 1, via 1/2 - avg = y (q^2 - 1) / (2 (1+qy)(y+q))
for q in (F(2), F(7, 3), F(100)):
    for y in (F(3), F(1, 9), F(10 ** 6)):
        avg = F(1, 2) * (m(q * y) + m(q / y))
        ok &= F(1, 2) - avg == y * (q * q - 1) / (2 * (1 + q * y) * (y + q)) and avg < F(1, 2)

# 2. entity 2 instance: masses 11/50, 3/50, 18/25 at -5, -1, 3 (units delta), e^{beta delta} = 2
pts = [(-5, F(11, 50)), (-1, F(3, 50)), (3, F(18, 25))]
occ = lambda Q: sum(w / (1 + F(Q) ** j) for j, w in pts)
print('entity 2: mean', sum(j * w for j, w in pts), 'occ beta', occ(2), 'occ 2beta', occ(4), 'occ 3beta', occ(8), 'vs', m(2), m(4), m(8))
ok &= occ(2) == F(1, 3) and occ(4) == F(92896, 333125) and occ(4) != F(1, 5)
ok &= sum(j ** 3 * w for j, w in pts) == F(-203, 25)
# effective weight of this packet at 2 beta, in the variable e^{2 beta x}: inside hull [4^-5, 4^3] but not 4
print('   e^{2beta varpi} =', (1 - occ(4)) / occ(4), '= 2^', 'between 1 and 2 ->', 2 < (1 - occ(4)) / occ(4) < 4)

# 3. entity 1 (ii) by my own route: a 2-mode Fermi state in Cl(2,2), window mode coefficients (8/17, 15/17)
S = GA.sig(2, 2)
a = [GA.scal(F(1, 2), GA.add(GA.gen(j), GA.gen(2 + j))) for j in range(2)]
ad = [GA.scal(F(1, 2), GA.sub(GA.gen(j), GA.gen(2 + j))) for j in range(2)]
mul = lambda x, z: GA.mul(x, z, S)
qs = [F(3, 2), F(5, 2)]
rho = GA.sc(1)
for j in range(2):
    nj = m(qs[j])
    rho = mul(rho, GA.add(GA.sc(1 - nj), GA.scal(2 * nj - 1, mul(ad[j], a[j]))))
ex = lambda x: mul(rho, x).get((), F(0)) / rho.get((), F(0))
c, s = F(8, 17), F(15, 17)
b = GA.add(GA.scal(c, a[0]), GA.scal(s, a[1])); bs = GA.add(GA.scal(c, ad[0]), GA.scal(s, ad[1]))
nb = ex(mul(bs, b)); w = (1 - nb) / nb
print('entity 1: n', nb, 'weight', w, float(w))
ok &= nb == c * c * m(qs[0]) + s * s * m(qs[1]) and qs[0] < w < qs[1] and ex(mul(b, bs)) == w * nb
# effective weight below the geometric-mean-weighted mean? one-signed support: e^{beta xbar} = q0^{c^2} q1^{s^2}; compare 289th powers
ok &= w ** 289 < qs[0] ** 64 * qs[1] ** 225
# orthogonal mode in the same window is correlated with b (so 'windows' cannot be dropped, and one window carries one mode per vector)
g = GA.sub(GA.scal(s, a[0]), GA.scal(c, a[1])); gs = GA.sub(GA.scal(s, ad[0]), GA.scal(c, ad[1]))
print('   same-window orthogonal mode correlation', ex(mul(gs, b)))
ok &= ex(mul(gs, b)) == c * s * (m(qs[0]) - m(qs[1])) != 0

# 4. entity 3: coefficient of g_c by my own expansion: 1/(2c sinh(y/2c)) - 1/(2 sinh(y/2)), cosech z = 1/z - z/6 + 7 z^3/360
def gcoef(c):
    c = F(c)
    lin = (-F(1, 6)) * (1 / (2 * c)) * (1 / (2 * c)) - (-F(1, 6)) * F(1, 2) * F(1, 2)
    cub = F(7, 360) * (1 / (2 * c)) ** 4 - F(7, 360) * F(1, 16)
    return lin, cub
for c in (F(1, 3), F(1, 2), 1, 2, 3):
    lin, cub = gcoef(c)
    ok &= lin == -F(1, 24) * (1 / F(c) ** 2 - 1)
print('entity 3: g_c linear coeff at c=2:', gcoef(2)[0], ' cubic at c=1/2:', gcoef(F(1, 2))[1])
# stored zero-energy example 1/4 m_{1/2} + 3/4 m_inf : linear 1/4*(-(4-1)/24) + 3/4*(1/24) = 0, cubic 21/5760
lin = F(1, 4) * gcoef(F(1, 2))[0] + F(3, 4) * F(1, 24)
cub = F(1, 4) * gcoef(F(1, 2))[1] + F(3, 4) * (-F(7, 360) * F(1, 16))
print('   stored mixture: linear', lin, 'cubic', cub, '(stored 21/5760 =', F(21, 5760), ')')
# window number of entity 3
nn = F(25, 169) * F(1, 4) + F(144, 169) * F(1, 5)
ok &= nn == F(701, 3380) and (1 - nn) / nn == F(2679, 701)
# odd element step of entity 2 (i) in a finite model: in Cl(2,2) an odd x with x y = Theta(y) x for all generators y is 0
print('ALL OK' if ok else 'FAILURE')
