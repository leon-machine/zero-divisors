import sys
sys.path.insert(0, "lib")
from fractions import Fraction as Fr
import GA
from GA import mul, add, sub, scal, sc, gen, is_zero, eq, reverse

def grade(x, r):
    return {b: c for b, c in x.items() if len(b) == r}
def vec(cs):
    out = {}
    for i, c in enumerate(cs):
        if c != 0:
            out[(i,)] = Fr(c)
    return out
def flat(x, blades):
    return [x.get(b, Fr(0)) for b in blades]
def kernel_dim(maps_basis, blades):
    # maps_basis: list of images (as elements) of a basis; kernel dim = n - rank
    M = [flat(v, blades) for v in maps_basis]
    return len(M) - GA.rank_of_vectors(M)

S = GA.sig(1, 3)
BL = GA.all_blades(4)
one = sc(1)
def m3(a, b, c): return mul(mul(a, b, S), c, S)

# ---------- T3a: the massive symbol is type P and not type N
k = vec([5, 3, 0, 0]); m = Fr(4)
assert mul(k, k, S) == sc(16)
a = sub(k, sc(m))
P = scal(Fr(1, 2), add(one, scal(1 / m, k)))     # (1 + k/m)/2
print("T3a (k-m)P = 0:", is_zero(mul(a, P, S)), " P^2=P:", eq(mul(P, P, S), P),
      " P central:", all(GA.commutes(P, gen(i), S) for i in range(4)))
# left kernel {x: (k-m) x = 0} dimension
imgs = [mul(a, {b: Fr(1)}, S) for b in BL]
print("     dim {x : (k-m)x = 0} =", kernel_dim(imgs, BL), "of 16")
# null vectors v with (k - m) v = 0 ?  vectors v with (k-m)v=0
imgs = [mul(a, gen(i), S) for i in range(4)]
print("     vectors annihilated by k-m: dim", kernel_dim(imgs, BL))
# elements of pure grade in the annihilator of k - m
for r in range(5):
    Br = [b for b in BL if len(b) == r]
    imgs = [mul(a, {b: Fr(1)}, S) for b in Br]
    print("     grade", r, "elements with (k-m)x=0: dim", kernel_dim(imgs, BL))
# is P a product w v of two vectors? P is not even: grade-1 part nonzero
print("     grade-1 part of P nonzero (so P is no product of two vectors):", not is_zero(grade(P, 1)))
# pseudo-inverse sigma = (k - m)/(4 m^2), polynomial in k
sg = scal(1 / (4 * m * m), a)
print("T3c(i) a sg a = a:", eq(m3(a, sg, a), a), " sg a sg = sg:", eq(m3(sg, a, sg), sg))

# ---------- T3b: module of the massive Dirac symbol
g0, g1, g2, g3 = gen(0), gen(1), gen(2), gen(3)
s3 = mul(g3, g0, S)
I4 = mul(mul(g0, g1, S), mul(g2, g3, S), S)
Is3 = mul(I4, s3, S)
q = scal(Fr(1, 2), add(one, s3))
w = mul(add(one, g0), q, S)
print("T3b g0 w = w:", eq(mul(g0, w, S), w), " Is3 w = w I4:", eq(mul(Is3, w, S), mul(w, I4, S)))
even = [b for b in BL if len(b) % 2 == 0]
# bijection psi -> psi w from even field (8) onto ideal Cl q (8)
imgs = [mul({b: Fr(1)}, w, S) for b in even]
print("     rank of psi -> psi w on the even field:", GA.rank_of_vectors([flat(v, BL) for v in imgs]))
imgs_q = [mul({b: Fr(1)}, q, S) for b in BL]
print("     dim of Cl(1,3) q:", GA.rank_of_vectors([flat(v, BL) for v in imgs_q]))
# symbol on even field: S(psi) = k psi - m psi g0 ; (S psi) w = (k - m)(psi w)
ok = True
for b in even:
    psi = {b: Fr(1)}
    Spsi = sub(mul(k, psi, S), scal(m, mul(psi, g0, S)))
    ok = ok and eq(mul(Spsi, w, S), mul(a, mul(psi, w, S), S))
print("     (k psi - m psi g0) w = (k - m)(psi w) on the even basis:", ok)
imgs = [sub(mul(k, {b: Fr(1)}, S), scal(m, mul({b: Fr(1)}, g0, S))) for b in even]
print("     kernel of the even symbol: dim", kernel_dim(imgs, BL), "of 8")
# is the even symbol a one-sided multiplication by an element c of Cl(1,3)?  solve c psi = k psi - m psi g0 for psi = 1: c = k - m g0;
c = sub(k, scal(m, g0))
print("     even symbol equals left mult by k - m g0 ?", all(eq(mul(c, {b: Fr(1)}, S), sub(mul(k, {b: Fr(1)}, S), scal(m, mul({b: Fr(1)}, g0, S)))) for b in even))

# ---------- T3c(ii): null k, pseudo-inverses are potential maps in the gauge of a reference vector
kn = vec([3, 2, 2, 1]); assert is_zero(mul(kn, kn, S))
# partner w0 null with k.w0 = 1/2
g = lambda u, v: grade(scal(Fr(1, 2), add(mul(u, v, S), mul(v, u, S))), 0).get((), Fr(0))
w0 = scal(1 / (4 * Fr(3) * 3), vec([3, -2, -2, -1]))   # g0 k g0 / (4 k0^2)
print("T3c(ii) w0 null:", is_zero(mul(w0, w0, S)), " k w0 + w0 k = 1:", eq(add(mul(kn, w0, S), mul(w0, kn, S)), one),
      " k w0 k = k:", eq(m3(kn, w0, kn), kn))
# transverse eps: eps.k = 0
eps = vec([0, 1, -1, 0]); print("     eps.k =", g(eps, kn), " eps.w0 =", g(eps, w0))
eps2 = add(eps, vec([0, 0, 1, -2]))   # another transverse vector not orthogonal to w0
print("     eps2.k =", g(eps2, kn), " eps2.w0 =", g(eps2, w0))
for e_ in (eps, eps2):
    F = mul(kn, e_, S)       # k eps = k ^ eps since k.eps = 0
    apot = scal(2, grade(mul(w0, F, S), 1))   # 2 w0 . F
    print("     a = 2 w0.F :  k a = F:", eq(mul(kn, apot, S), F), " w0.a =", g(apot, w0), " k.a =", g(apot, kn),
          " a - eps multiple of k:", GA.rank_of_vectors([flat(sub(apot, e_), BL), flat(kn, BL)]) <= 1)
# null rotation R = 1 + k u fixes k, moves w0 by -u - Q(u) k and a transverse vector by 2(u.eps) k
u = sub(eps, scal(g(eps, w0) * 2, kn))   # make u orthogonal to k and w0
u = vec([0, 1, -1, 0]); print("     u.k, u.w0 =", g(u, kn), g(u, w0))
R = add(one, mul(kn, u, S)); Ri = sub(one, mul(kn, u, S))
print("     R k R^-1 = k:", eq(m3(R, kn, Ri), kn),
      " R w0 R^-1 = w0 - u - Q(u) k:", eq(m3(R, w0, Ri), sub(sub(w0, u), scal(g(u, u), kn))),
      " R eps R^-1 = eps + 2(u.eps) k:", eq(m3(R, eps, Ri), add(eps, scal(2 * g(u, eps), kn))))
