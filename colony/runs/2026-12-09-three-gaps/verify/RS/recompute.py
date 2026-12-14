"""RS referee: independent exact recomputations (own route) for the three sharpness entities."""
import sys
from fractions import Fraction as F
from itertools import combinations, product

sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA  # noqa: E402

H = F(1, 2)


def S(c):
    return GA.sc(F(c))


def setup(m):
    sq = tuple(s for _ in range(m) for s in (1, -1))
    e = [GA.gen(2 * k) for k in range(m)]
    f = [GA.gen(2 * k + 1) for k in range(m)]
    return sq, e, f


def M(sq, *xs):
    r = S(1)
    for x in xs:
        r = GA.mul(r, x, sq)
    return r


def dag(x, sq):
    # blade inverse = reverse, then multiply by the squares of the generators in the blade
    out = {}
    for b, c in GA.reverse(x).items():
        s = 1
        for i in b:
            s *= sq[i]
        out[b] = c * s
    return out


def L(*terms):
    r = {}
    for c, x in terms:
        r = GA.add(r, GA.scal(F(c), x))
    return r


def tau(x):
    return x.get((), F(0))


def ladders(m):
    sq, e, f = setup(m)
    v = [L((H, e[k]), (H, f[k])) for k in range(m)]
    w = [L((H, e[k]), (-H, f[k])) for k in range(m)]
    p = [M(sq, f[k], e[k]) for k in range(m)]
    return sq, e, f, v, w, p


def atom_of(sq, y, P):
    """atom y P y^dagger / n."""
    Y = M(sq, y, P, dag(y, sq))
    n = tau(M(sq, P, dag(y, sq), y)) / tau(P)
    return GA.scal(1 / n, Y)


def dens(A):
    return GA.scal(1 / tau(A), A)


out = []

# ---------- Entity 1 (iii): one mode, weight 1/3, second ensemble 5/9, 4/9 ----------
sq, e, f, v, w, p = ladders(1)
P0 = L((H, S(1)), (H, p[0]))           # v P0 = 0
n = M(sq, w[0], v[0])
assert M(sq, v[0], P0) == {} and GA.add(P0, n) == S(1)
rho = L((1, S(1)), (F(1, 3), p[0]))    # density 1 + (1 - 2t) p at t = 1/3
assert rho == GA.add(GA.scal(F(2, 3), dens(P0)), GA.scal(F(1, 3), dens(n)))
A1 = atom_of(sq, L((2, S(1)), (1, w[0])), P0)
A2 = L((H, S(1)), (-H, e[0]))
mix = GA.add(GA.scal(F(5, 9), dens(A1)), GA.scal(F(4, 9), dens(A2)))
out.append(("E1(iii) 5/9 omega_A1 + 4/9 omega_A2 == state of weight 1/3", mix == rho))
out.append(("E1(iii) A1, A2 not orthogonal", M(sq, A1, A2) != {}))
out.append(("E1(iii) half weight: (P0+n)/2 == ((1+e)/2+(1-e)/2)/2", GA.add(P0, n) == S(1)))

# ---------- Entity 1 (iv)(c): two modes (1/3, 1/4) conditioned on n0 ----------
sq, e, f, v, w, p = ladders(2)
n0, n1 = M(sq, w[0], v[0]), M(sq, w[1], v[1])
I = S(1)


def th(nk, t):
    return L((t, nk), (1 - t, GA.sub(I, nk)))


rho = GA.scal(4, M(sq, th(n0, F(1, 3)), th(n1, F(1, 4))))
assert tau(rho) == 1
C = M(sq, n0, rho, n0)
wR = tau(C)
sig = GA.scal(1 / wR, C)
sig2 = M(sq, sig, sig)
# sharp on an atom iff sigma = B / tau(B) iff sigma^2 = sigma / tau(B) with B an atom: test proportionality
c2 = tau(sig2) / tau(sig)
out.append(("E1(iv)(c) weight of record n0 = 1/3", wR == F(1, 3)))
out.append(("E1(iv)(c) conditional density not proportional to an idempotent (sharp on no atom)",
            GA.sub(sig2, GA.scal(c2, sig)) != {}))
out.append(("E1(iv)(c) conditional weights 1/4, 3/4 on n0n1, n0(1-n1)",
            tau(M(sq, sig, n0, n1)) == F(1, 4) and tau(M(sq, sig, n0, GA.sub(I, n1))) == F(3, 4)))

# ---------- Counter-model to 'sharpness of conditional states NEEDS (GS)' ----------
# omega = 1/2 omega_{n0 n1} + 1/2 omega_{(1-n0)(1-n1)}: not sharp, records n0, 1-n0 are not atoms,
# yet both conditional states are sharp on atoms.
a = M(sq, n0, n1)
b = M(sq, GA.sub(I, n0), GA.sub(I, n1))
rho = GA.add(GA.scal(H, dens(a)), GA.scal(H, dens(b)))
r2 = M(sq, rho, rho)
# rho = 2 (a + b) is the density of the projector a + b; it is sharp on an atom only if a + b is an atom,
# and a + b is not: a is a self-adjoint element of its corner that is not a multiple of a + b.
ab = GA.add(a, b)
not_sharp = (GA.sub(r2, GA.scal(tau(r2) / tau(rho), rho)) != {}) or (
    M(sq, ab, a, ab) == a and M(sq, ab, ab) == ab and a != {} and GA.sub(a, GA.scal(tau(a) / tau(ab), ab)) != {})
# the conditional densities are a / tau(a), b / tau(b); a = n0 n1 and b are occupation atoms (corner k a):
# check the corner of a: a x a is a multiple of a for every blade x
def corner_is_line(P):
    for bl in GA.all_blades(len(sq)):
        y = M(sq, P, {bl: F(1)}, P)
        if GA.sub(y, GA.scal(tau(y) / tau(P), P)) != {}:
            return False
    return True
atoms_ok = corner_is_line(a) and corner_is_line(b)
conds_sharp = True
for R in (n0, GA.sub(I, n0)):
    s = M(sq, R, rho, R)
    s = GA.scal(1 / tau(s), s)
    s2 = M(sq, s, s)
    conds_sharp = conds_sharp and GA.sub(s2, GA.scal(tau(s2) / tau(s), s)) == {}
out.append(("COUNTER: correlated mixture not sharp, conditional states on n0 and 1-n0 both sharp on atoms",
            not_sharp and conds_sharp and atoms_ok))

# ---------- Entity 2 (iv)(c): weight 1/3 with two partners, 7/8 with three; own partial trace ----------


def restrict(rho_B, nsys):
    """density on the first nsys modes: keep blades on generators 0..2 nsys - 1 (by (F))."""
    return {b: c for b, c in rho_B.items() if all(i < 2 * nsys for i in b)}


sq3, e3, f3, v3, w3, p3 = ladders(3)
P0_3 = M(sq3, *[L((H, S(1)), (H, p3[k])) for k in range(3)])
y = L((1, S(1)), (H, M(sq3, w3[0], w3[1])), (H, M(sq3, w3[0], w3[2])))
A = atom_of(sq3, y, P0_3)
rA = restrict(dens(A), 1)
out.append(("E2 weight 1/3: restriction of atom (1 + w0w1/2 + w0w2/2)P0 is 1 + p0/3",
            rA == L((1, S(1)), (F(1, 3), p3[0]))))
sq4, e4, f4, v4, w4, p4 = ladders(4)
P0_4 = M(sq4, *[L((H, S(1)), (H, p4[k])) for k in range(4)])
y = L((1, S(1)), (2, M(sq4, w4[0], w4[1])), (1, M(sq4, w4[0], w4[2])), (1, M(sq4, w4[0], w4[3])),
      (1, M(sq4, w4[0], w4[1], w4[2], w4[3])))
A = atom_of(sq4, y, P0_4)
rA = restrict(dens(A), 1)
out.append(("E2 weight 7/8: restriction is 1 + (1 - 7/4) p0 = 1 - (3/4) p0",
            rA == L((1, S(1)), (F(-3, 4), p4[0]))))
# 1/2 not a rational square; 7 not a sum of three rational squares (Legendre: 7 = 4^0 (8*0 + 7)),
# exhaustive in a box for a^2 + b^2 + c^2 = 7 d^2
out.append(("E2 7 d^2 != a^2+b^2+c^2 for |a|,|b|,|c| < 40, 1 <= d <= 14",
            not any(a * a + b * b + c * c == 7 * d * d for d in range(1, 15)
                    for a in range(40) for b in range(a, 40) for c in range(b, 40))))
out.append(("E2 2 not a square of a rational: no a/b, b <= 200", not any(a * a == 2 * b * b for b in range(1, 201)
                                                                       for a in range(1, 400))))
# one partner for t = 1/3: weights of the ensemble, Lagrange two coordinates must give 1 - beta^2 = 8/9 square?
beta = F(1, 3)
out.append(("E2 1 - beta^2 = 8/9 for t = 1/3 (not a square since 8 = 2 * 4)", 1 - beta * beta == F(8, 9)))
# Q(sqrt 2): t = sqrt2 - 1, conjugate -sqrt2 - 1 < 0; product = (sqrt2-1)(-sqrt2-1) = -(2) + 1 = -1
out.append(("E2 Q(sqrt2) norm of sqrt2 - 1 is -1", (-1) * (-1) - 2 * 1 * 1 == -1))

# ---------- Entity 3 (iv): commutant dimensions by partition counting ----------


def dims(weights):
    cnt = {}
    for r in range(len(weights) + 1):
        for s in combinations(weights, r):
            E = sum(s)
            cnt[E] = cnt.get(E, 0) + 1
    return sum(c * c for c in cnt.values())


seq = [dims([2 * j + 1 for j in range(l)]) for l in range(1, 9)]
out.append(("E3 commutant dims 2,4,8,18,48,138,428,1392", seq == [2, 4, 8, 18, 48, 138, 428, 1392]))
# window straddling the sea: weights kappa(k + 1/2) for k = -1, 0 -> 2K in {-1, +1}
straddle = dims([-1, 1])
out.append(("E3 window k in {-1, 0} (2K weights -1, +1): resonance already at two modes (dim 6 > 4)",
            straddle == 6))
out.append(("E3 window k in {-2..1} (2K weights -3,-1,1,3): dim", dims([-3, -1, 1, 3])))
# integer weights j + 1 (not half-integer): first resonance at three modes 1 + 2 = 3
out.append(("E3 integer weights j+1: dims", [dims(list(range(1, l + 1))) for l in range(1, 6)]))

# (iv)(e): numbers at q = 1/2, l = 4
q = F(1, 2)
Z = F(1)
for j in range(4):
    Z *= 1 + q ** (2 * j + 1)
out.append(("E3 Z = 114939/65536", Z == F(114939, 65536)))
out.append(("E3 least weight 1/114939, resonant 256/114939",
            q ** 16 / Z == F(1, 114939) and q ** 8 / Z == F(256, 114939)))

# ---------- Entity 3 (iv)(c) in GA (not the Fock matrices): resonant pure state, O value 1 ----------
sq, e, f, v, w, p = ladders(4)
Pe = M(sq, *[M(sq, w[k], v[k]) for k in range(4)])     # entity 3: off_j = w_j v_j, v creates
z = GA.add(M(sq, v[0], v[3], Pe), M(sq, v[1], v[2], Pe))
Om = GA.add(M(sq, v[0], v[3], w[2], w[1]), M(sq, v[1], v[2], w[3], w[0]))
nz = tau(M(sq, dag(z, sq), z))
valO = tau(M(sq, z, dag(z, sq), Om)) / nz
Kel = {}
for j in range(4):
    Kel = GA.add(Kel, GA.scal(F(2 * j + 1, 2), M(sq, v[j], w[j])))
Kz = M(sq, Kel, z)
out.append(("E3 O self-adjoint", dag(Om, sq) == Om))
out.append(("E3 resonant state: K z = 4 z, omega(O) = 1", Kz == GA.scal(4, z) and valO == 1))
ons = [tau(M(sq, z, dag(z, sq), M(sq, v[j], w[j]))) / nz for j in range(4)]
out.append(("E3 omega(on_j) = 1/2 each", ons == [H] * 4))

# ---------- Entity 3 (ii): one mode 1/5, ensembles, 9/25 and 8/25 ----------
sq, e, f, v, w, p = ladders(1)
Pe = M(sq, w[0], v[0])
on = M(sq, v[0], w[0])
a_ = GA.add(GA.scal(2, Pe), M(sq, v[0], Pe))
b_ = GA.sub(GA.scal(2, Pe), M(sq, v[0], Pe))
Aa, Ab = atom_of(sq, a_, Pe), atom_of(sq, b_, Pe)
lhs = GA.add(GA.scal(F(4, 5), dens(Pe)), GA.scal(F(1, 5), dens(on)))
rhs = GA.add(GA.scal(H, dens(Aa)), GA.scal(H, dens(Ab)))
out.append(("E3(ii) 4/5, 1/5 occupation ensemble == 1/2, 1/2 of a, b", lhs == rhs))
out.append(("E3(ii) overlap 9/25", tau(M(sq, Aa, Ab)) / tau(Aa) == F(9, 25)))
c_ = GA.add(Pe, GA.scal(2, M(sq, v[0], Pe)))
Ac = atom_of(sq, c_, Pe)
out.append(("E3(ii) weight of Pi_c is 8/25", tau(M(sq, lhs, Ac)) == F(8, 25)))

for label, val in out:
    print(("PASS " if val is True else ("FAIL " if val is False else "INFO ")) + label + ("" if isinstance(val, bool) else ": " + str(val)))
