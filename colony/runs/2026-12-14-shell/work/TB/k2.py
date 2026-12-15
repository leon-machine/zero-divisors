import sys
sys.path.insert(0, "lib")
from fractions import Fraction as Fr
import GA
from GA import mul, add, sub, scal, sc, gen, is_zero, eq, reverse

S = GA.sig(1, 3); BL = GA.all_blades(4)
def grade(x, r): return {b: c for b, c in x.items() if len(b) == r}
def flat(x): return [x.get(b, Fr(0)) for b in BL]
def rank(vs): return GA.rank_of_vectors([flat(v) for v in vs]) if vs else 0
def m(*xs):
    out = xs[0]
    for x in xs[1:]: out = mul(out, x, S)
    return out
def nullspace(rows, ncols):
    # rows: list of row vectors (Fractions); return basis of {v: rows v = 0}
    M = [r[:] for r in rows]; piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]; M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fcol in free:
        v = [Fr(0)] * ncols; v[fcol] = Fr(1)
        for i, c in enumerate(piv): v[c] = -M[i][fcol]
        basis.append(v)
    return basis

g = [gen(i) for i in range(4)]
I4 = m(g[0], g[1], g[2], g[3]); s3 = m(g[3], g[0]); s1 = m(g[1], g[0]); Is3 = m(I4, s3)
k = {(0,): Fr(3), (1,): Fr(2), (2,): Fr(2), (3,): Fr(1)}
assert is_zero(m(k, k))
even = [b for b in BL if len(b) % 2 == 0]
# S_k = even psi with k psi = 0
rows = list(zip(*[flat(m(k, {b: Fr(1)})) for b in even]))
ns = nullspace([list(r) for r in rows], len(even))
Sk = [{even[i]: v[i] for i in range(len(even)) if v[i] != 0} for v in ns]
print("dim S_k (even, k psi = 0):", len(Sk))
# Gamma psi = I4 psi Is3 ; halves
def Gam(p): return m(I4, p, Is3)
def proj(p, s): return scal(Fr(1, 2), add(p, scal(s, Gam(p))))
Vp = [proj(p, 1) for p in Sk]; Vm = [proj(p, -1) for p in Sk]
print("dim V+ , V- :", rank(Vp), rank(Vm))
def basis_of(vs):
    out = []
    for v in vs:
        if rank(out + [v]) > len(out): out.append(v)
    return out
Vp, Vm = basis_of(Vp), basis_of(Vm)
for name, V, sgn in (("V+", Vp, 1), ("V-", Vm, -1)):
    print(name, " L_I4 = -sgn R_Is3:", all(eq(m(I4, p), scal(-sgn, m(p, Is3))) for p in V),
          "  psi rev(psi) = 0:", all(is_zero(m(p, reverse(p))) for p in V))
# photon line P_k
biv = [b for b in BL if len(b) == 2]
rows = list(zip(*[flat(m(k, {b: Fr(1)})) for b in biv]))
ns = nullspace([list(r) for r in rows], len(biv))
Pk = [{biv[i]: v[i] for i in range(6) if v[i] != 0} for v in ns]
print("dim P_k:", len(Pk))
# images of bilinear maps psi X rev(phi), X even, on each pair of halves
def span_img(A, B, Xs):
    return basis_of([m(p, X, reverse(q)) for p in A for q in B for X in Xs])
evenX = [{b: Fr(1)} for b in even]
oddX = [{b: Fr(1)} for b in BL if len(b) % 2 == 1]
for nm, A, B in (("V+,V+", Vp, Vp), ("V-,V-", Vm, Vm), ("V+,V-", Vp, Vm), ("S_k,S_k", Sk, Sk)):
    im = span_img(A, B, evenX)
    grades = sorted({len(b) for v in im for b in v})
    inP = rank(Pk + im) == len(Pk)
    imo = span_img(A, B, oddX)
    go = sorted({len(b) for v in imo for b in v})
    print(nm, ": even X image dim", len(im), "grades", grades, "inside P_k:", inP, "| odd X image dim", len(imo), "grades", go,
          "| inside span{k, I4 k}:", rank([k, m(I4, k)] + imo) == 2)
# two-sided annihilator k Cl k
kk = basis_of([m(k, {b: Fr(1)}, k) for b in BL])
print("dim k Cl k:", len(kk), " by grade:", {r: rank([grade(v, r) for v in kk if grade(v, r)]) for r in range(5)})
# quadratic over left I4 and right-unit phase sign on each half
p = Vp[0]; f = m(p, s1, reverse(p))
print("V+: f != 0:", not is_zero(f), " f(I4 psi) = -f:", eq(m(m(I4, p), s1, reverse(m(I4, p))), scal(-1, f)))
# phase: psi (c + s Is3) with c^2+s^2=1: c=3/5, s=4/5 ; cos2 = -7/25, sin2 = 24/25
c_, s_ = Fr(3, 5), Fr(4, 5)
for name, V, sgn in (("V+", Vp, 1), ("V-", Vm, -1)):
    p = V[0]; f = m(p, s1, reverse(p)); pr = m(p, add(sc(c_), scal(s_, Is3)))
    fr = m(pr, s1, reverse(pr))
    for sg in (1, -1):
        target = m(add(sc(Fr(-7, 25)), scal(sg * Fr(24, 25), I4)), f)
        if eq(fr, target): print(name, ": psi e^{Is3 t} -> e^{%+d * 2 I4 t} f" % sg)
# rotation about k in the transverse plane: left rotor acting; weight with left I4
# transverse unit vectors m1, m2 orthogonal to k and g0-part: choose m1,m2 orthonormal spacelike, orthogonal to k and to n
m1 = {(1,): Fr(1, 3)*0 + Fr(0)}
