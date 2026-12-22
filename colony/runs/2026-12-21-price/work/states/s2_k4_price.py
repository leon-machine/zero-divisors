# T2: the complex unit removes the fibre; split dependence (K4); the price reading (R2).
from common import *

# ---- complex scalars: adjoin I4 = g0 g1 g2 g3 (commutes with e_j, f_j); the adjoint negates I4
k = 2
sq = (1, -1, 1, -1, 1, -1, -1, -1)
e = [GA.gen(0), GA.gen(2)]; f = [GA.gen(1), GA.gen(3)]
I4 = M(GA.gen(4), GA.gen(5), GA.gen(6), GA.gen(7), sq=sq)
NEG = {1, 3, 5, 6, 7}   # generators negated by the adjoint
def dagc(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        out[b] = c * (-1) ** (g * (g - 1) // 2) * (-1) ** sum(1 for i in b if i in NEG)
    return out
p1 = M(f[0], e[0], sq=sq)
F1 = f[0]; F2 = M(f[1], p1, sq=sq)
ok = GA.eq(M(I4, I4, sq=sq), GA.sc(-1)) and all(GA.commutes(I4, g, sq) for g in e + f) and GA.eq(dagc(I4), GA.neg(I4))
for Fj in (F1, F2):
    Y = M(I4, Fj, sq=sq)
    ok &= GA.eq(dagc(Y), Y) and GA.eq(M(Y, Y, sq=sq), GA.sc(1))
ok &= GA.eq(M(F1, F2, sq=sq), GA.neg(M(I4, F1, I4, F2, sq=sq)))
GA.check("complex unit: I4 F_j is self-adjoint of square 1 and F1 F2 = -(I4 F1)(I4 F2), a product of local observables", ok)

# ---- K4 (a): rotation of the null pairs by an orthogonal rational matrix keeps the adjoint but not the product rule
k = 2
sq, e, f = setup(k)
one = GA.sc(1)
a, b = F(3, 5), F(4, 5)
A = [[a, -b], [b, a]]
e2 = [GA.add(GA.scal(A[0][j], e[0]), GA.scal(A[1][j], e[1])) for j in range(2)]
f2 = [GA.add(GA.scal(A[0][j], f[0]), GA.scal(A[1][j], f[1])) for j in range(2)]
ok = all(GA.eq(M(e2[j], e2[j], sq=sq), one) and GA.eq(M(f2[j], f2[j], sq=sq), GA.sc(-1)) and GA.eq(dag(e2[j]), e2[j]) and GA.eq(dag(f2[j]), GA.neg(f2[j])) for j in range(2))
ok &= all(GA.anticommutes(x, y, sq) for x in e2 + f2 for y in e2 + f2 if x is not y)
GA.check("K4: the rotated frame (3/5, 4/5) is orthonormal, adapted, with the same adjoint", ok)
E, Fs, P, p = copies(k, sq, e, f)
E2, Fs2, P2, p2 = copies(k, sq, e2, f2)
def msa(om, Es, Ps):
    loc = [[one, Es[j], Ps[j]] for j in range(2)]
    for idx in product(range(3), repeat=2):
        xs = [loc[j][idx[j]] for j in range(2)]
        r = F(1)
        for x in xs: r *= om(x)
        if om(M(*xs, sq=sq)) != r: return False
    return True
def gibbs(r1, r2):
    return GA.scal(F(1, 4), M(GA.add(one, GA.scal(r1, p[0])), GA.add(one, GA.scal(r2, p[1])), sq=sq))
grid = [F(-1), F(-1, 3), F(0), F(1, 2), F(4, 5), F(1)]
res = []
for r1 in grid:
    for r2 in grid:
        om = omega_from_rho(gibbs(r1, r2), 2, sq)
        res.append(msa(om, E, P) and (msa(om, E2, P2) == (r1 == r2)))
GA.check("K4: every even product state 1/4(1 + r1 p1)(1 + r2 p2) obeys the rule in the stored split; in the rotated split iff r1 = r2 (36 rational pairs)", all(res))
# the obstruction is one two-point value, linear in r1 - r2
vals = []
for (r1, r2) in [(F(1, 2), F(0)), (F(1), F(-1)), (F(1, 3), F(1, 7))]:
    om = omega_from_rho(gibbs(r1, r2), 2, sq)
    vals.append(om(M(E2[0], E2[1], sq=sq)) == a * b * (r1 - r2) and om(M(Fs2[0], Fs2[1], sq=sq)) == -(r1 - r2) * a * b
                and om(P2[0]) == a * a * r1 + b * b * r2)
GA.check("K4: in the rotated split omega(E'_1 E'_2) = -omega(F'_1 F'_2) = ab(r1 - r2), a product of observables, and omega(p'_1) = a^2 r1 + b^2 r2", all(vals))

# ---- K4 (b): the order of the rungs (the Klein twist) matters for states that are not even
Eo, Fo, Po, _ = copies(k, sq, e, f, order=[1, 0])
h = F(1, 2)
rho = GA.scal(F(1, 4), M(GA.add(one, GA.scal(h, E[0]), GA.scal(h, P[0])), GA.add(one, GA.scal(h, E[1]), GA.scal(h, P[1])), sq=sq))
om = omega_from_rho(rho, 2, sq)
GA.check("K4: the product state with x_j = z_j = 1/2 in rung order (1,2) is a state and fails the rule in order (2,1)",
         is_state(om, 2, sq) and msa(om, E, P) and not msa(om, Eo, Po))
GA.check("K4: for even product states the two orders agree",
         all(msa(omega_from_rho(gibbs(r1, r2), 2, sq), Eo, Po) for r1 in grid for r2 in grid))
# ---- per-rung Witt boost and particle-hole keep every rung copy (so the rule as a property of the copies)
t = F(4)
ok = True
for j in range(2):
    v = GA.scal(F(1, 2), GA.add(e[j], f[j])); w = GA.scal(F(1, 2), GA.sub(e[j], f[j]))
    eb = GA.add(GA.scal(t, v), GA.scal(1 / t, w)); fb = GA.sub(GA.scal(t, v), GA.scal(1 / t, w))
    ok &= GA.eq(M(fb, eb, sq=sq), p[j])                      # same parity, so same twist
    span = [GA.basis_vector_of(x, GA.all_blades(4)) for x in (one, e[j], f[j], p[j])]
    for x in (eb, fb, GA.neg(f[j])):
        ok &= GA.rank_of_vectors(span + [GA.basis_vector_of(x, GA.all_blades(4))]) == 4
GA.check("K4: Witt boosts (t = 4) and particle-hole v <-> w map each rung's Cl(1,1) onto itself and keep p_j", ok)

# ---- R2: the price reading. Functionals invariant under conjugation by the local blades of every rung
for k in (2, 3):
    sq, e, f = setup(k); E, Fs, P, p = copies(k, sq, e, f)
    bl = GA.all_blades(2 * k)
    grp = [x for j in range(k) for x in (E[j], Fs[j], P[j])]
    # Ad(g) acts on blades by signs; a functional is invariant iff it vanishes on every blade flipped by some g
    inv = [bb for bb in bl if all(GA.eq(GA.mul(GA.mul(g, {bb: F(1)}, sq), g, sq), GA.scal(GA.mul(g, g, sq)[()], {bb: F(1)})) for g in grp)]
    GA.check(f"R2 k={k}: the only blade fixed by conjugation with every local blade is the scalar; invariant states = scalar part", inv == [()])
print("FAILURES:", GA.FAILURES)
