#!/usr/bin/env python3
"""TB scratch 2: (D), K4. Exact integer arithmetic; blade squares from lib/GA.py."""
import sys, os
from fractions import Fraction as F
from itertools import product, permutations, combinations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'lib'))
import GA

def Gf(x, y): return sum(a*b for a, b in zip(x, y)) - sum(x)*sum(y)
def e2(x): return sum(x[i]*x[j] for i in range(len(x)) for j in range(i+1, len(x)))

def blade(S): return {tuple(sorted(S)): F(1)}
def blade_q(p, q):
    """q(S) for all subsets S (as 0/1 tuples) from GA squares."""
    n = p+q; sg = GA.sig(p, q); out = {}
    for x in product((0,1), repeat=n):
        b = blade([i for i in range(n) if x[i]])
        s = GA.mul(b, b, sg); assert list(s) == [()]
        out[x] = 0 if s[()] == 1 else 1
    return out

def invariants(qv, n):
    """qv: dict from F_2^n (tuples) to {0,1}. Returns (dim radical of polar form, q on radical (0, 1 or 'mixed'), Gauss sum)."""
    vecs = list(qv)
    add = lambda x, y: tuple((a+b) % 2 for a, b in zip(x, y))
    pol = lambda x, y: (qv[add(x, y)] + qv[x] + qv[y]) % 2
    rad = [x for x in vecs if all(pol(x, y) == 0 for y in vecs)]
    rdim = len(rad).bit_length() - 1
    qr = sorted(set(qv[x] for x in rad if any(x)))
    return rdim, (qr[0] if len(qr) == 1 else ('none' if not qr else 'mixed')), sum(1 - 2*v for v in qv.values())

print("== 1. classification of quadratic forms on F_2^3 under GL_3(F_2)")
n = 3
vecs = list(product((0,1), repeat=n))
monos = [(i, j) for i in range(n) for j in range(i, n)]       # x_i x_j, i <= j
def form_from(coefs): return {x: sum(c*x[i]*x[j] for c, (i, j) in zip(coefs, monos)) % 2 for x in vecs}
def gl3():
    for cols in product(vecs, repeat=3):
        M = tuple(zip(*cols))
        d = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % 2
        if d: yield M
GL = list(gl3())
act = lambda M, x: tuple(sum(M[i][j]*x[j] for j in range(3)) % 2 for i in range(3))
seen = {}; classes = []
for coefs in product((0,1), repeat=6):
    qv = form_from(coefs); key = tuple(qv[x] for x in vecs)
    if key in seen: continue
    orbit = set()
    for M in GL:
        orbit.add(tuple(qv[act(M, x)] for x in vecs))
    for k in orbit: seen[k] = len(classes)
    classes.append((len(orbit), invariants(qv, 3)))
print(" |GL_3(F_2)| =", len(GL), "; forms:", len(seen), "; classes:", len(classes))
for sz, inv in sorted(classes, key=lambda t: str(t[1])):
    print("   orbit size", sz, " (rad dim, q on radical, Gauss sum) =", inv)

print("== 2. L/2L (L = Z^3, q = G(x,x)/2 mod 2) against blade forms")
qL = {x: (Gf(x, x)//2) % 2 for x in vecs}
assert all(Gf(x, x) % 2 == 0 for x in product(range(-2, 3), repeat=3))
# well defined mod 2L:
assert all(((Gf(x, x)//2) - (Gf(tuple(a % 2 for a in x), tuple(a % 2 for a in x))//2)) % 2 == 0 for x in product(range(-3, 4), repeat=3))
print(" L/2L:", invariants(qL, 3))
for (p, q) in ((3,0), (2,1), (1,2), (0,3)):
    bq = blade_q(p, q)
    print(f" Cl({p},{q}) blade form:", invariants(bq, 3), " identical to q_L under x -> subset of odd coordinates:", bq == qL)
print(" (Cl(2,1) is the Clifford algebra of (W, G/2) itself)")

print("== 3. isometries L/2L -> blade form of Cl(3,0), and the ones commuting with permutations of the axes")
b30 = blade_q(3, 0)
isos = [M for M in GL if all(b30[act(M, x)] == qL[x] for x in vecs)]
print(" number of isometries:", len(isos))
perm_mats = []
for s in permutations(range(3)):
    perm_mats.append(tuple(tuple(1 if s[j] == i else 0 for j in range(3)) for i in range(3)))
mm = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) % 2 for j in range(3)) for i in range(3))
equi = [M for M in isos if all(mm(M, P) == mm(P, M) for P in perm_mats)]
print(" isometries commuting with all six axis permutations:", len(equi), equi)
print(" the six isometries are the six axis permutations:", sorted(isos) == sorted(perm_mats))

print("== 4. image of the reflections in GL(L/2L)")
def refl_mat(r):
    q = Gf(r, r); assert q in (2, -2)
    cols = []
    for i in range(3):
        e = tuple(1 if j == i else 0 for j in range(3))
        c = Gf(e, r)*2//q
        cols.append(tuple((e[j] - c*r[j]) for j in range(3)))
    return tuple(zip(*cols))
red = lambda M: tuple(tuple(v % 2 for v in row) for row in M)
I3 = tuple(tuple(1 if i == j else 0 for j in range(3)) for i in range(3))
gens = {"a=(1,-1,-1)": (1,-1,-1), "c12": (-1,1,0), "c23": (0,-1,1)}
for k, r in gens.items(): print(f"  {k}: mod 2 = identity: {red(refl_mat(r)) == I3}")
grp = {I3}; frontier = [I3]; G2 = [red(refl_mat(r)) for r in gens.values()]
while frontier:
    A = frontier.pop()
    for g in G2:
        B = mm(g, A)
        if B not in grp: grp.add(B); frontier.append(B)
print(" order of the image:", len(grp), "; equals the permutation matrices:", grp == set(perm_mats))

print("== 5. reflection mod 2 = conjugation of blades by (1 + e_R)/sqrt2 ; 6. group of root blades")
sg = GA.sig(3, 0)
def conj(R, S):
    eR, eS = blade(R), blade(S)
    one = {(): F(1)}
    left = GA.add(one, eR); right = GA.sub(one, eR)
    return GA.scal(F(1, 2), GA.mul(GA.mul(left, eS, sg), right, sg))
def support(x): return [k for k, v in x.items() if v != 0]
ok = True
for r in ((1,-1,-1), (-1,1,0), (0,-1,1), (1,0,-1)):
    R = [i for i in range(3) if r[i] % 2]
    M = red(refl_mat(r))
    for x in vecs:
        S = [i for i in range(3) if x[i]]
        img = conj(R, S); sup = support(img)
        assert len(sup) == 1 and img[sup[0]] in (1, -1)
        y = act(M, x)
        ok = ok and (tuple(sorted(sup[0])) == tuple(i for i in range(3) if y[i]))
print(" for a, c12, c23, c13: blade of s_r(x) = +/- conjugate of the blade of x by (1+e_R)/sqrt2:", ok)
# group generated by e12, e23, e123
def key(x): return tuple(sorted((k, v) for k, v in x.items() if v != 0))
gensb = [blade([0,1]), blade([1,2]), blade([0,1,2])]
grpb = {key({(): F(1)}): {(): F(1)}}; fr = [{(): F(1)}]
while fr:
    A = fr.pop()
    for g in gensb:
        B = GA.mul(g, A, sg)
        if key(B) not in grpb: grpb[key(B)] = B; fr.append(B)
print(" order of the group generated by e12, e23, e123 in Cl(3,0):", len(grpb), " squares of generators:", [GA.mul(g, g, sg)[()] for g in gensb])

print("== 7. rival lattices modulo 2 (q = G/2 mod 2 in a lattice basis)")
def lattice_form(basis):
    k = len(basis); out = {}
    for c in product((0,1), repeat=k):
        v = tuple(sum(c[i]*basis[i][j] for i in range(k)) for j in range(len(basis[0])))
        g = Gf(v, v); assert g % 2 == 0
        out[c] = (g//2) % 2
    return out
print(" curvature-wall lattice (a1,a2,a3):", invariants(lattice_form(((1,-1,-1),(-1,1,-1),(-1,-1,1))), 3))
print(" K = (m, e_+, e_-):", invariants(lattice_form(((-1,1,1),(0,-1,1),(0,1,1))), 3))
print(" M + Z a3 (era lattice with the third curvature wall):", invariants(lattice_form(((1,-1,-1),(1,-1,0),(-1,-1,1))), 3))
print(" L:", invariants(lattice_form(((1,0,0),(0,1,0),(0,0,1))), 3))

print("== 8. d = 3..10 under (W_d): walls eps_{i+1} - eps_i and the dual of 2b1 + b2 + ... + b_{d-2}")
def detint(M):
    M = [[F(v) for v in row] for row in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            M[r] = [a - f*b for a, b in zip(M[r], M[i])]
    return d
for d in range(3, 11):
    cov = [2] + [1]*(d-3) + [0, 0]                 # 2b1 + b2 + ... + b_{d-2}
    k = F(sum(cov), d-1); assert k == 1
    grav = tuple(c - 1 for c in cov)               # dual vector: c - (sum c/(d-1)) (1,...,1)
    syms = [tuple((1 if j == i+1 else -1 if j == i else 0) for j in range(d)) for i in range(d-1)]
    walls = [grav] + syms
    gram = [[Gf(x, y) for y in walls] for x in walls]
    vv = list(product((0,1), repeat=d))
    qd = {x: (Gf(x, x)//2) % 2 for x in vv}
    bq = blade_q(d, 0)
    same = (qd == bq) and all(qd[x] == e2(x) % 2 for x in vv)
    R = tuple(i+1 for i in range(d) if grav[i] % 2)
    print(f" d={d}: Q(grav)={Gf(grav,grav)}, det(walls as vectors)={detint(walls)}, det Gram={detint(gram)}, "
          f"invariants {invariants(qd, d)}, q_L == blade form of Cl({d},0) identically: {same}, grav wall -> blade e_{R}")

print("== 9. general fact: even rank 3 Gram with det = 2 mod 4 forces (rad 1, q(rad) = 1, Gauss 0)")
cnt = 0; bad = 0
rng = range(-3, 4)
for a11, a22, a33 in product((-4,-2,0,2,4), repeat=3):
    for a12, a13, a23 in product(rng, repeat=3):
        Gm = ((a11,a12,a13),(a12,a22,a23),(a13,a23,a33))
        dd = detint(Gm)
        if dd % 4 != 2: continue
        cnt += 1
        qv = {}
        for x in vecs:
            val = sum(Gm[i][j]*x[i]*x[j] for i in range(3) for j in range(3))
            qv[x] = (val//2) % 2
        if invariants(qv, 3) != (1, 1, 0): bad += 1
print(f" Gram matrices tested with det = 2 mod 4: {cnt}; exceptions: {bad}")
