import sys
LAB='/home/claude/zero-divisors'
sys.path.insert(0, LAB+'/lib')
import tp_premise, GA
tp_premise.configure(LAB+'/store')
sys.path.insert(0, LAB+'/store/claims/synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole')
from check import *
I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
pts = MOMENTA + [k for k, _ in NULLS[:2]]
rows=[]; ok=True
for p in pts:
    for A in VECS:
        c1 = mapvec(mscal(mdot(p, A), idmat()), p)
        c2 = mapvec(outer(p, A), p)
        ok = ok and c2 == [Q(p) * F(A[n]) + mdot(p, A) * F(p[n]) for n in range(D)]
        rows += [[c1[n], c2[n]] for n in range(D)]
print('vec', ok, len(rows), rank(rows))
p, A = MOMENTA[0], VECS[0]
print(mapvec(mscal(mdot(p, A), cone(p)), p), mdot(p,A), Q(p))
bsamples = [add(wedge(E[0], E[1]), scal(F(2), wedge(E[2], E[3]))),
            add(wedge(E[0], E[2]), add(scal(F(-1), wedge(E[1], E[3])), scal(F(3), wedge(E[1], E[2])))),
            add(wedge(E[0], E[3]), wedge(E[1], E[2]))]
rows=[]; ok=True
for p in pts:
    for B in bsamples:
        cols=[]
        for Bx in (B, g2(mul(I4, B, S))):
            x = comps(vdotB(vec(p), Bx))
            ok = ok and mdot(x, p) == 0
            img = mapvec(outer(p, x), p)
            ok = ok and img == [Q(p) * xi for xi in x]
            cols.append(img)
        rows += [[cols[0][n], cols[1][n]] for n in range(D)]
print('biv', ok, len(rows), rank(rows))
R = mul(mul(E[1], E[2], S), mul(E[1], E[2], S), S)
print(clean(R))
