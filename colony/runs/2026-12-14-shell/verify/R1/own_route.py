"""R1 independent recomputations (exact, Fractions, lib/GA.py)."""
import sys, itertools
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from GA import mul, add, sub, scal, sc, gen, reverse

S = GA.sig(1, 3)
E = [gen(i) for i in range(4)]
ETA = [1, -1, -1, -1]
I4 = {(0, 1, 2, 3): F(1)}
BL = GA.all_blades(4)
M = lambda *xs: _m(xs, S)
def _m(xs, s):
    r = xs[0]
    for x in xs[1:]:
        r = mul(r, x, s)
    return r
def vec(c): return add(*[scal(c[i], E[i]) for i in range(4)])
def grade(x, g): return {b: c for b, c in x.items() if len(b) == g}
def ip(a, b):  # vector inner product
    return sum(F(ETA[i]) * a[i] * b[i] for i in range(4))
def rank(vs, blades=BL):
    return GA.mat_rank([[v.get(b, F(0)) for b in blades] for v in vs]) if vs else 0

out = []
def rep(label, ok):
    out.append(label); GA.check(label, ok)

# ---------- E1 (12): k R_k[h](B) = -Ric(B.k) at non-null and null k, own h, B
REC = [scal(ETA[i], E[i]) for i in range(4)]
def hmap(H, v):  # symmetric map from symmetric matrix H (in g-orthonormal comps: h(e_j) = sum_i H[i][j] eta_i... use h(e_j)=sum_i H[i][j] e^i)
    # h(v) for vector multivector v
    comps = [v.get((j,), F(0)) for j in range(4)]
    return add(*[scal(sum(H[i][j] * comps[j] for j in range(4)), REC[i]) for i in range(4)])
def wedge(a, b): return grade(M(a, b), 2) if True else None
def R(H, k, B):
    Bk = grade(M(B, k), 1)  # B . k for bivector B, vector k: grade-1 part of Bk
    return scal(F(-1, 2), grade(M(k, hmap(H, Bk)), 2))
def Ric(H, k, b):
    return add(*[grade(M(REC[a], R(H, k, grade(M(E[a], b), 2))), 0 if False else 1) for a in range(4)])
# note e^a . X for bivector X = grade-1 part of e^a X
H = [[F(2), F(1), F(0), F(-3)], [F(1), F(5), F(2), F(1)], [F(0), F(2), F(-1), F(4)], [F(-3), F(1), F(4), F(7)]]
Bs = [add(M(E[0], E[2]), scal(3, M(E[1], E[3]))), add(scal(2, M(E[0], E[1])), scal(-5, M(E[2], E[3])), M(E[1], E[2]))]
for kc in [(2, 1, 3, 1), (5, 3, 0, 4), (7, 2, 3, 6)]:
    k = vec([F(c) for c in kc])
    for B in Bs:
        lhs = M(k, R(H, k, B))
        rhs = scal(-1, Ric(H, k, grade(M(B, k), 1)))
        rep(f'E1(i)(d) kR(B) = -Ric(B.k) at k={kc}', GA.eq(lhs, rhs))
# null k: dimension of the curvature space with k R = 0 for all B
kc = (7, 2, 3, 6); k = vec([F(c) for c in kc])
syms = []
for i in range(4):
    for j in range(i, 4):
        Hm = [[F(0)] * 4 for _ in range(4)]; Hm[i][j] = F(1); Hm[j][i] = F(1); syms.append(Hm)
biv = [b for b in BL if len(b) == 2]
def Rvec(Hm):  # curvature as a vector of 36 numbers
    return [R(Hm, k, {b: F(1)}).get(c, F(0)) for b in biv for c in biv]
def kRvec(Hm):
    return [M(k, R(Hm, k, {b: F(1)})).get(c, F(0)) for b in biv for c in BL]
import copy
Rmat = [Rvec(Hm) for Hm in syms]
rkR = GA.mat_rank(Rmat)
# kernel of kR map within h space, then image under R
A = [kRvec(Hm) for Hm in syms]  # 10 rows
# find nullspace of A^T combination: solve sum c_i A_i = 0
n = len(syms)
cols = list(zip(*A))
# gaussian nullspace
Mx = [list(r) for r in cols]
def nullspace(Mx, n):
    Mx = [r[:] for r in Mx]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(Mx)) if Mx[i][c] != 0), None)
        if p is None: continue
        Mx[r], Mx[p] = Mx[p], Mx[r]
        pv = Mx[r][c]; Mx[r] = [x / pv for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c] != 0:
                f = Mx[i][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        v = [F(0)] * n; v[fcol] = F(1)
        for i, pc in enumerate(piv): v[pc] = -Mx[i][fcol]
        basis.append(v)
    return basis
ns = nullspace(Mx, n)
curv = [[sum(v[i] * Rmat[i][t] for i in range(n)) for t in range(36)] for v in ns]
dimcurv = GA.mat_rank(curv)
rep(f'E1(ii) null k={kc}: h-space with kR=0 has dim {len(ns)}, curvatures dim {dimcurv} (expect 3 = L_k(2) + lambda(1)); total curvature rank {rkR}', dimcurv == 3)

# ---------- E1 (4): square of a vacuum element at my null k = 7e0+2e1+3e2+6e3
k0 = ip([F(c) for c in kc], [F(1), F(0), F(0), F(0)])
e0 = E[0]; s1 = M(E[1], E[0]); s3 = M(E[3], E[0])
qp = scal(F(1, 2), add(sc(1), s3))
Lam = scal(F(1, 2 * k0), M(k, e0))
X = add(sc(2), scal(3, M(E[1], E[2])), scal(-1, M(E[0], E[3])), scal(F(1, 2), I4))  # an even element of my choice
psi = M(Lam, X, qp)
rep('E1(v) psi = Lambda X q+ is nonzero, even, k psi = 0', psi != {} and all(len(b) % 2 == 0 for b in psi) and M(k, psi) == {})
beta = M(psi, s1, reverse(psi))
rep('E1(v) beta(psi,psi) = psi sigma1 rev(psi) is a nonzero bivector with k beta = 0 (in P_k)', beta != {} and all(len(b) == 2 for b in beta) and M(k, beta) == {})
# compare with the stored photon line P_k = {k ^ v : v.k = 0}: beta = k^v for some v orth k
# check beta lies in span{k^m1, I4 k^m1} for m1 orth to k and e0
m1 = vec([F(0), F(3), F(-2), F(0)])  # 2*3 - 3*2 = 0 orth to spatial (2,3,6)
f1 = grade(M(k, m1), 2); f2 = M(I4, f1)
rep('E1(v) beta lies in span{f1, I4 f1} (the stored photon line)', rank([f1, f2, beta]) == 2)
vv = M(psi, e0, reverse(psi))
rep('E1(v) psi e0 rev(psi) is a nonzero multiple of k', vv != {} and rank([k, vv]) == 1)
# I4 psi vs right I sigma3
IS = M(I4, s3)
rep('E1(v) on l_k^+: I4 psi = psi I sigma3', GA.eq(M(I4, psi), M(psi, IS)))
# weight: beta(I4 psi, I4 psi) = I4^2 beta = -beta  (bilinear over left I4)
rep('E1(v) beta(I4psi,I4psi) = -beta(psi,psi) (bilinear for left I4)', GA.eq(M(M(I4, psi), s1, reverse(M(I4, psi))), scal(-1, beta)))

# ---------- E1 (iii)/(vii): my massive momentum k = 3e0 + 2e1 + 2e2, m = 1
km = vec([F(3), F(2), F(2), F(0)]); m = F(1)
sym = sub(km, sc(m))
ker = []
for b in BL:
    x = M(add(km, sc(m)), {b: F(1)})
    ker.append(x)
rk = rank(ker)
leftmap = [M(sym, {b: F(1)}) for b in BL]
rep(f'E1(ii) massive: rank of L_(k-m) = {rank(leftmap)} (kernel 16-rank = 8), image of L_(k+m) dim {rk}', rank(leftmap) == 8 and rk == 8)
em = scal(F(1, 2), add(sc(1), scal(1 / m, km)))
rep('E1(iii) e_m idempotent, non-central, (k-m)e_m = 0', GA.eq(M(em, em), em) and M(sym, em) == {} and not GA.eq(M(em, E[3]), M(E[3], em)))
# no pure-parity kernel element: kernel restricted to even blades
ev = [b for b in BL if len(b) % 2 == 0]; od = [b for b in BL if len(b) % 2 == 1]
rep('E1(iii) k-m injective on even and on odd elements', rank([M(sym, {b: F(1)}) for b in ev]) == 8 and rank([M(sym, {b: F(1)}) for b in od]) == 8)
# my extra: k + m I4 is square-zero and associated to k - m by units
n4 = add(km, scal(m, I4))
rep('R1 extra: (k + m I4)^2 = 0 on the shell, and (1-I4)(k-m) = (k+mI4)(1+I4)', M(n4, n4) == {} and GA.eq(M(sub(sc(1), I4), sym), M(n4, add(sc(1), I4))))
# (vii) |z|^2 identity: split km = k1 + k2, k1 null, k.k1 = m^2/2
# k1 = a(1, u) with u unit spatial; k.k1 = a(3 - 2u1 - 2u2) = 1/2 ; choose u = (0,0,1): a = 1/6
k1c = [F(1, 6), F(0), F(0), F(1, 6)]; k1 = vec(k1c); k2 = sub(km, k1)
rep('E1(vii) k2 = k - k1 null, Witt pair a=k1/m, a*=k2/m', M(k2, k2) == {} and GA.eq(add(M(k1, k2), M(k2, k1)), sc(m * m)))
# spinor for a null vector: psi_i = Lambda(k_i) Y q+ scaled so psi e0 rev psi = k_i
def spinor_for(kv, Y):
    kk0 = kv.get((0,), F(0))
    p = M(scal(F(1, 2 * kk0), M(kv, e0)), Y, qp)
    v = M(p, e0, reverse(p))
    # v = c k for real c>0 ; need sqrt scaling: choose Y to make c a square; return p, c
    c = v.get((0,), F(0)) / kk0
    return p, c
p1, c1 = spinor_for(k1, sc(1)); p2, c2 = spinor_for(k2, sc(1))
zq = M(reverse(p1), p2)  # = z sigma1 q+
# 2 k1'.k2' with k_i' = c_i k_i ; |z|^2 should equal Q(k1'+k2') = 2 c1 c2 k1.k2
zs = M(zq, s1)  # z sigma1 q+ sigma1 = z q-  ; extract z: z q- has scalar part z0/2, I4 part zI/2
z0 = 2 * zs.get((), F(0)); zI = 2 * zs.get((0, 1, 2, 3), F(0))
lhs = 2 * c1 * c2 * GA.dot(k1, k2, S) if hasattr(GA, 'dot') else None
k1k2 = M(k1, k2).get((), F(0))
rep(f'E1(vii) |z|^2 = Q(k1+k2) for the spinor momenta: {z0*z0+zI*zI} vs {2*c1*c2*k1k2}', z0 * z0 + zI * zI == 2 * c1 * c2 * k1k2)

# ---------- E2: an odd commutator equal to 2 I4; B^2 = 1; f g + g f = 1 at my k
c = sub(M(E[0], M(E[1], E[2], E[3])), M(M(E[1], E[2], E[3]), E[0]))
rep('E2(iv) qualifier: [e0, e1e2e3] = 2 I4 (odd elements: an I4-valued commutator exists)', GA.eq(c, scal(2, I4)))
kstar = scal(F(1, 4 * k0 * k0), M(e0, k, e0))
Bw = sub(M(k, kstar), M(kstar, k))
fg = grade(M(k, m1), 2)
m1n = scal(F(1, 1), m1)  # Q(m1) = -13 ; normalise: use m1 with Q=-13, so f g + g f = 13
g = grade(M(kstar, m1), 2)
rep('E2(i),(ii) at k=(7,2,3,6): B^2 = 1, kk*+k*k=1, fg+gf = -Q(m1) = 13, fg = 13 kk*', GA.eq(M(Bw, Bw), sc(1)) and GA.eq(add(M(k, kstar), M(kstar, k)), sc(1)) and GA.eq(add(M(fg, g), M(g, fg)), sc(13)) and GA.eq(M(fg, g), scal(13, M(k, kstar))))
# trace symmetry with I4 on even elements
X1 = add(M(E[0], E[1]), scal(2, M(E[2], E[3])), sc(1)); Y1 = add(scal(3, M(E[0], E[2])), I4, M(E[1], E[3]))
cm = sub(M(X1, Y1), M(Y1, X1))
rep('E2(iv) even X,Y: commutator has no grade-0 and no grade-4 part', cm.get((), F(0)) == 0 and cm.get((0, 1, 2, 3), F(0)) == 0)

# ---------- E3 (7): xAx/Q^p, n = 6, grade 3 (p=4 works) and grade 2 (fails), my own route (interpolation in eps)
def check_middle(n, r, p, x):
    Sg = GA.sig(1, n - 1); Eg = [gen(i) for i in range(n)]; etag = [1] + [-1] * (n - 1)
    A = {}
    for t, bl in enumerate(itertools.combinations(range(n), r)):
        A[bl] = F(t % 3 + 1) * (1 if t % 2 == 0 else -1)
    X = add(*[scal(x[i], Eg[i]) for i in range(n)])
    Q = sum(etag[i] * x[i] * x[i] for i in range(n))
    tot = {}
    for a in range(n):
        def N(eps):
            Xe = add(X, scal(eps, Eg[a]))
            return _m([Xe, A, Xe], Sg)
        N1 = scal(F(1, 2), sub(N(1), N(-1)))
        dQ = 2 * etag[a] * x[a]
        deriv = add(scal(F(1) / Q ** p, N1), scal(-p * dQ / Q ** (p + 1), N(0)))
        tot = add(tot, _m([scal(etag[a], Eg[a]), deriv], Sg))  # e^a = eta_a e_a
    return tot
x6 = [F(5), F(1), F(-2), F(1), F(2), F(1, 2)]  # Q = 25-1-4-1-4-1/4 > 0
rep('E3(v) n=6, r=3, p=4: gradient of xAx/Q^4 vanishes', check_middle(6, 3, 4, x6) == {})
rep('E3(v) n=6, r=3, p=3: does not vanish', check_middle(6, 3, 3, x6) != {})
rep('E3(v) n=6, r=2, p=3: does not vanish', check_middle(6, 2, 3, x6) != {})
rep('E3(v) n=4, r=2, p=3: vanishes', check_middle(4, 2, 3, x6[:4]) == {})
rep('E3(v) n=2, r=1, p=2: vanishes', check_middle(2, 1, 2, [F(3), F(1)]) == {})
# one-sided K acts on a vector-valued constant solution of nabla a = 0, changing grade
def grad_K_const(a_vec, x):
    X = vec(x); Q = ip(x, x); tot = {}
    for i in range(4):
        def N(eps): return M(add(X, scal(eps, E[i])), a_vec)
        N1 = scal(F(1, 2), sub(N(1), N(-1)))
        dQ = 2 * ETA[i] * x[i]
        d = add(scal(F(1) / Q ** 2, N1), scal(-2 * dQ / Q ** 3, N(0)))
        tot = add(tot, M(scal(ETA[i], E[i]), d))
    return tot
av = vec([F(1), F(2), F(-1), F(3)])
rep('R1 extra: K(a) = x a / Q^2 solves nabla = 0 for a constant VECTOR a (one-sided K is not grade-preserving but acts on grade-1 solutions)', grad_K_const(av, [F(3), F(1), F(1), F(1, 2)]) == {})
print('FAILURES:', GA.FAILURES)
