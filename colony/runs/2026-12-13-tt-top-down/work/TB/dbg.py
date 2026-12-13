import sys, importlib.util
sys.path.insert(0, "lib")
import tp_premise; tp_premise.configure("store")
spec = importlib.util.spec_from_file_location("c", "store/claims/synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source/check.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
F = c.F
sums = c.sample_sums()
for d in (3, 4, 6):
    num = c.grad_numerator(sums[d])
    print(d, [c.peval(num, x) for x in c.SPACELIKE])
for d in (3,4):
    print(d, sorted((w1, w2, eta) for w1, w2 in c.WEIGHTS for eta in (1, -1) if w1 + eta * (-1) ** d * w2 == 0))
ETA=c.ETA
kc, m1c, m2c = c.FRAMES[0]
def outer(x, y): return [[F(x[i]) * F(y[j]) + F(y[i]) * F(x[j]) for j in range(4)] for i in range(4)]
def madd(*ms): return [[sum(m[i][j] for m in ms) for j in range(4)] for i in range(4)]
def pair(A, B): return sum(ETA[i] * ETA[j] * A[i][j] * B[i][j] for i in range(4) for j in range(4))
def trace(A): return sum(ETA[i] * A[i][i] for i in range(4))
T1 = madd(outer(m1c, m1c), outer(m1c, m2c), outer(kc, m2c))
T2 = madd(outer(m2c, m2c), outer(m1c, m2c), outer(kc, kc))
for T in (T1,T2): print([sum(T[i][j] * ETA[j] * F(kc[j]) for j in range(4)) for i in range(4)])
bil=lambda A,B: pair(A, B) - F(1, 2) * trace(A) * trace(B)
npl = [[F(m1c[i]) * F(m1c[j]) - F(m2c[i]) * F(m2c[j]) for j in range(4)] for i in range(4)]
ncr = [[F(m1c[i]) * F(m2c[j]) + F(m2c[i]) * F(m1c[j]) for j in range(4)] for i in range(4)]
for A,B in [(T1,T1),(T2,T2),(T1,T2)]:
    print(bil(A,B), F(1, 2) * pair(A, npl) * pair(B, npl) + F(1, 2) * pair(A, ncr) * pair(B, ncr))
print("---- cross-check of TA's degree-4 values")
A = c.biv((1,0,0,0,0,0))   # e0 e1
h = c.hermitian(A, A)
P4 = c.pscal(F(1,4), c.cmul(h, h)[0])
num = c.grad_numerator(P4)
for x in [(0,1,2,3),(1,3,1,2),(F(1,2),2,-1,F(3,2)),(-2,1,4,-3)]:
    print(x, c.peval(num, x)/c.peval(c.QP, x)**5, " via harmonic part:", (-2)**4*24*c.peval(c.harmonic_part(P4), x)/c.peval(c.QP,x)**5)
