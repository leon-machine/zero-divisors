"""Scratch KB3: tensor harmonics on the two-sphere from two applications of the stored split."""
import os, sys, time
from fractions import Fraction as F
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA, tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
L = tp_premise.premise("synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness")
Poly, mono, XC, X_MV, vgrad, mvd, S3, mean = L["Poly"], L["mono"], L["XC"], L["X_MV"], L["vgrad"], L["mvd"], L["S3"], L["sphere_mean"]
on_s = L["vanishes_on_sphere"]
def _p(c): return Poly({(0, 0, 0): F(c)}) if c != 0 else Poly()
def g(A, k): return {b: c for b, c in A.items() if len(b) == k}
def mmul(A, B): return GA.mul(A, B, S3)
def msc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0: out[b] = w
    return out
def comp(A, i): return A.get((i,), Poly())
def dot(a, b): return g(mmul(a, b), 0).get((), Poly())
def wedge(a, b): return g(mmul(a, b), 2)
def tproj(A): return g(mmul(X_MV, wedge(X_MV, A)), 1)
def grad_s(f): return tproj(vgrad({(): f}))
def xgrad(B): return GA.add(*[msc(XC[i], mvd(B, i)) for i in range(3)])
def div_s(B): return g(vgrad(B), 0).get((), Poly()) - dot(X_MV, xgrad(B))
def curl_s(B): return g(mmul(X_MV, g(vgrad(B), 2)), 3).get((0, 1, 2), Poly())
I3 = {(0, 1, 2): F(1)}
def star(b): return g(mmul(mmul(b, I3), X_MV), 1)
def von_s(V): return all(on_s(c) for c in V.values())
def vsub(A, B): return GA.add(A, msc(_p(-1), B))
E = [{(i,): _p(1)} for i in range(3)]
def dirder(a, B):   # (a . grad) B for a vector field a
    return GA.add(*[msc(comp(a, i), mvd(B, i)) for i in range(3)])
def hess_s(f):      # the tensor c -> P[(Pc . grad) grad_S f], as its three values on e_i
    G = grad_s(f)
    return [tproj(dirder(tproj(E[i]), G)) for i in range(3)]
def lap_s(f): return div_s(grad_s(f))
def Z(f):
    Hs = hess_s(f); lp = lap_s(f)
    return [GA.add(msc(_p(2), Hs[i]), msc(lp * (-1), tproj(E[i]))) for i in range(3)]
def tstar(h): return [star(h[i]) for i in range(3)]
def tr(h): return sum((comp(h[i], i) for i in range(3)), Poly())
def tdiv(h):
    out = msc(tr(h), X_MV)
    for i in range(3):
        out = GA.add(out, msc(div_s(h[i]), E[i]))
    return out
def tip(h, k): return sum((dot(h[i], k[i]) for i in range(3)), Poly())
def happly(h, v): return GA.add(*[msc(comp(v, i), h[i]) for i in range(3)])
def tsub(h, k): return [vsub(h[i], k[i]) for i in range(3)]
def tzero(h): return all(von_s(h[i]) for i in range(3))
t0 = time.time()
ok = True
HARM = {l: L["harmonic_basis"](l) for l in range(0, 6)}
for l in range(0, 5):
    for Y in HARM[l]:
        z = Z(Y)
        ok &= all(on_s(dot(X_MV, z[i])) for i in range(3))            # tangent values
        ok &= von_s(happly(z, X_MV))                                  # Z(x) = 0
        ok &= all(on_s(comp(z[i], j) - comp(z[j], i)) for i in range(3) for j in range(3))
        ok &= on_s(tr(z))
        c = -(l - 1) * (l + 2)
        ok &= von_s(vsub(tdiv(z), msc(_p(c), grad_s(Y))))
        ok &= von_s(vsub(tdiv(tstar(z)), msc(_p(c), star(grad_s(Y)))))
        # closed form 2 P[(Pc.grad) grad Y] + l(l-1) Y Pc
        zz = [GA.add(msc(_p(2), tproj(dirder(tproj(E[i]), vgrad({(): Y})))), msc(Y * (l * (l - 1)), tproj(E[i]))) for i in range(3)]
        ok &= tzero(tsub(z, zz))
        if l <= 1: ok &= tzero(z)
print("Z_Y tangent, symmetric, trace-free, div Z = -(l-1)(l+2) grad_S Y, Z = 0 for l<=1:", ok, time.time() - t0)
# Gram
ok = True
allh = [(l, Y) for l in range(2, 5) for Y in HARM[l]]
ZS = [(l, Y, Z(Y)) for l, Y in allh]
for l1, Y1, z1 in ZS[::2]:
    for l2, Y2, z2 in ZS[::3]:
        m = mean(Y1 * Y2)
        ok &= mean(tip(z1, z2)) == 2 * (l2 - 1) * l2 * (l2 + 1) * (l2 + 2) * m
        ok &= mean(tip(z1, tstar(z2))) == 0
        ok &= mean(tip(tstar(z1), tstar(z2))) == 2 * (l2 - 1) * l2 * (l2 + 1) * (l2 + 2) * m
print("Gram 2(l-1)l(l+1)(l+2), even/odd orthogonal:", ok, time.time() - t0)
# generic trace-free symmetric tangential polynomial fields: P S P - (1/2) tr(PSP) P, S = monomial * symmetric unit
def generic(N):
    out = []
    for k in range(N + 1):
        for e in L["monos"](k):
            for i in range(3):
                for j in range(i, 3):
                    def S(v, i=i, j=j, e=e):   # S(v) = m (e_i (e_j.v) + e_j (e_i.v)) / (1 or 2)
                        return GA.add(msc(mono(e) * comp(v, j), E[i]), msc(mono(e) * comp(v, i), E[j]))
                    PSP = [tproj(S(tproj(E[a]))) for a in range(3)]
                    t = tr(PSP)
                    out.append([GA.add(PSP[a], msc(t * F(-1, 2), tproj(E[a]))) for a in range(3)])
    return out
T = generic(1)
print("generic fields:", len(T), time.time() - t0)
ok = True
for h in T[:10]:
    ok &= on_s(tr(h)) and von_s(happly(h, X_MV)) and all(on_s(dot(X_MV, h[i])) for i in range(3))
    ok &= all(on_s(comp(h[i], j) - comp(h[j], i)) for i in range(3) for j in range(3))
    sh = tstar(h)
    ok &= on_s(tr(sh)) and all(on_s(comp(sh[i], j) - comp(sh[j], i)) for i in range(3) for j in range(3))
    ok &= von_s(vsub(tdiv(sh), star(tdiv(h))))                        # div *h = * div h
    ok &= on_s(dot(X_MV, tdiv(h)))                                    # div h is tangent
    for i in range(3):
        ok &= von_s(GA.add(sh[i], happly(h, star(tproj(E[i])))))      # (*h)(c) = -h(*Pc)
        ok &= mean(dot(tdiv(h), grad_s(XC[i]))) == 0 and mean(dot(tdiv(h), star(grad_s(XC[i])))) == 0
    for f in (mono((1, 1, 0)), mono((0, 2, 1)), HARM[3][2]):
        ok &= mean(tip(h, Z(f))) == -2 * mean(dot(tdiv(h), grad_s(f)))
print("generic: *h symmetric TF, div *h = *div h, Green, no l=1 in div:", ok, time.time() - t0)
# no transverse trace-free polynomial field: rank of fields = rank of divergences
GV = [[mean(tip(a, b)) for b in T] for a in T]
Dv = [tdiv(h) for h in T]
GD = [[mean(dot(a, b)) for b in Dv] for a in Dv]
rv, rd = GA.mat_rank(GV), GA.mat_rank(GD)
print("rank fields", rv, "rank divergences", rd, "joint", GA.mat_rank(GV + GD), time.time() - t0)
# expansion
def project_to_degree(f, l):
    H = HARM[l]
    G = [[mean(a * b) for b in H] for a in H]
    r = [mean(a * f) for a in H]
    co = GA.field_solve(G, r)
    out = Poly()
    for c, b in zip(co, H): out = out + b * c
    return out
ok = True; top = 0
for h in T[::4]:
    d = tdiv(h)
    dv, cv = div_s(d), curl_s(d)
    res = h
    for l in range(1, 6):
        a, b = project_to_degree(dv, l) * F(-1, l * (l + 1)), project_to_degree(cv, l) * F(-1, l * (l + 1))
        if l == 1:
            ok &= (a == 0 and b == 0)
            continue
        if a != 0 or b != 0: top = max(top, l)
        cl = F(-1, (l - 1) * (l + 2))
        res = tsub(res, [GA.add(msc(_p(cl), u), msc(_p(cl), v)) for u, v in zip(Z(a), tstar(Z(b)))])
    ok &= tzero(res)
print("expansion h = sum Z_p + *Z_q exact:", ok, "top degree", top, time.time() - t0)
