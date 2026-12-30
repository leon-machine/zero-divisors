"""Scratch: spinor harmonics as restricted monogenics (KB1, KB2)."""
import os, sys, time
from fractions import Fraction as F
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA, tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
L = tp_premise.premise("synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness")
Poly, mono, XC, X_MV, vgrad, mvd, S3, mean = L["Poly"], L["mono"], L["XC"], L["X_MV"], L["vgrad"], L["mvd"], L["S3"], L["sphere_mean"]
BL = GA.all_blades(3)
print("blades", BL)
def mmul(A, B): return GA.mul(A, B, S3)
def msc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0: out[b] = w
    return out
def euler_mv(A):
    return GA.add(*[msc(XC[i], mvd(A, i)) for i in range(3)])
def gam(A):   # (x ^ grad) A = x grad A - E A
    return GA.sub(mmul(X_MV, vgrad(A)), euler_mv(A))
def hat(A): return {b: (c if len(b) % 2 == 0 else c * (-1)) for b, c in A.items()}
def rev(A): return {b: (c if (len(b)*(len(b)-1)//2) % 2 == 0 else c * (-1)) for b, c in A.items()}
def ip(A, B):  # sphere mean of <A^dagger B>_0
    return mean(mmul(rev(A), B).get((), Poly()))
def mono_proj(h, k):
    P = GA.sub(h, msc(F(1, 2*k+1), mmul(X_MV, vgrad(h))))
    Qm = msc(F(1, 2*k+1), vgrad(h))
    return P, Qm
def coeffvec(A, k):
    v = []
    for b in BL:
        c = A.get(b, Poly())
        for e in L["monos"](k):
            v.append(c.t.get(e, F(0)))
    return v
def P1(c): return Poly({(0,0,0): F(c)})
t0 = time.time()
for k in range(0, 5):
    H = L["harmonic_basis"](k)
    Ps, Qs = [], []
    ok = True
    for h in H:
        for b in BL:
            hb = {b: h}
            P, Qm = mono_proj(hb, k)
            ok &= vgrad(P) == {}
            ok &= vgrad(Qm) == {}
            ok &= GA.sub(hb, GA.add(P, mmul(X_MV, Qm))) == {}
            ok &= GA.sub(gam(P), msc(F(-k), P)) == {}
            xQ = mmul(X_MV, Qm)
            ok &= GA.sub(gam(xQ), msc(F(k+1), xQ)) == {}
            Ps.append(P); Qs.append(xQ)
    rP = GA.mat_rank([coeffvec(P, k) for P in Ps])
    rQ = GA.mat_rank([coeffvec(q, k) for q in Qs]) if k else 0
    print(k, ok, "dim M_k", rP, "dim xM_{k-1}", rQ, 8*(k+1), 8*k, time.time()-t0)
    # orthogonality M_k vs x M_{k-1} on the sphere
    if k <= 3:
        bad = 0
        for P in Ps[::3]:
            for q in Qs[::5]:
                if ip(P, q) != 0: bad += 1
        print("   non-orthogonal pairs:", bad)
        # eigenvalues of Tc = (1 - Gamma) hat on even/odd parts
        for P in Ps[:8]:
            for par in (0, 1):
                Pp = {b: c for b, c in P.items() if len(b) % 2 == par}
                if not Pp: continue
                lam = (k+1) * (1 if par == 0 else -1)
                Tc = GA.sub(hat(Pp), gam(hat(Pp)))
                assert GA.sub(Tc, msc(F(lam), Pp)) == {}, "Tc on M"
                xP = mmul(X_MV, Pp)
                Tc = GA.sub(hat(xP), gam(hat(xP)))
                assert GA.sub(Tc, msc(F(lam), xP)) == {}, "Tc on xM"
        print("   Tc eigenvalues ok: +-(k+1) =", k+1)
