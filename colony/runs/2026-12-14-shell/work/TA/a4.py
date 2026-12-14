import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from GA import add, gen, mul, scal, sub

# Cl(2,4): e0 (+), e1 e2 e3 (-), e4 = e_plus (+), e5 = e_minus (-)
S6 = (1, -1, -1, -1, 1, -1)
ETA = [1, -1, -1, -1]
BL6 = GA.all_blades(6)
EV6 = [b for b in BL6 if len(b) % 2 == 0]
E = [gen(i) for i in range(6)]
ONE = GA.sc(1)
def m(*xs):
    out = GA.sc(1)
    for x in xs: out = mul(out, x, S6)
    return out
def comp(x): return [x.get(b, F(0)) for b in BL6]
def rank(rows):
    rows = [list(r) for r in rows if any(v != 0 for v in r)]
    return GA.mat_rank(rows) if rows else 0
def srank(els): return rank([comp(x) for x in els])
def vec4(c): return {(i,): F(x) for i, x in enumerate(c) if x != 0}
def Q(c): return sum(ETA[i] * F(c[i]) ** 2 for i in range(4))
ep, em = E[4], E[5]
n0 = scal(F(1, 2), add(ep, em)); ninf = sub(ep, em)
print("n0^2", m(n0, n0), "ninf^2", m(ninf, ninf), "n0.ninf", GA.dot(n0, ninf, S6))
I4 = m(E[0], E[1], E[2], E[3]); EE = m(ep, em); I6 = m(I4, EE)
P = scal(F(1, 4), m(add(ONE, EE), add(ONE, m(E[0], E[1]))))
print("P^2 = P", GA.eq(m(P, P), P))
# basis of CS = Cl^+(2,4) P
CS = []
for b in EV6:
    x = m({b: F(1)}, P)
    if x and srank(CS + [x]) > len(CS):
        CS.append(x)
    if len(CS) == 8: break
print("dim CS", len(CS), "full check", srank([m({b: F(1)}, P) for b in EV6]))
def ker_on(basis, ops):
    """common kernel of left multiplications by ops on span(basis)"""
    rows = []
    for op in ops:
        cols = [comp(m(op, x)) for x in basis]
        rows += [[cols[j][i] for j in range(len(basis))] for i in range(len(BL6))]
    rows = [r for r in rows if any(r)]
    if not rows: return list(basis)
    return [add(*[scal(v[j], basis[j]) for j in range(len(basis)) if v[j] != 0]) for v in GA.field_kernel(rows)]
def X(c): return add(n0, vec4(c), scal(-F(1, 2) * Q(c), ninf))
L0 = ker_on(CS, [n0]); Linf = ker_on(CS, [ninf])
print("dim L_0", len(L0), "dim L_inf", len(Linf), "L0 + Linf = CS", srank(L0 + Linf))
print("I6 = -I4 on L_0:", all(GA.eq(m(x, I6), scal(-1, m(I4, x))) for x in L0), " I6 = +I4 on L_inf:", all(GA.eq(m(x, I6), m(I4, x)) for x in Linf),
      " right I6 = left I6 on CS:", all(GA.eq(m(x, I6), m(I6, x)) for x in CS))
pts = [(1, 0, 0, 1), (3, 2, 2, 1), (-5, 3, 0, 4), (7, 2, 3, 6), (2, 0, 0, 0), (1, 2, 0, 0), (5, 3, 0, 0), (0, 0, 0, 0)]
for c in pts:
    Xk = X(c)
    assert m(Xk, Xk) == {}
    Lk = ker_on(CS, [Xk])
    both = ker_on(CS, [Xk, n0])
    kk = ker_on(L0, [vec4(c)]) if any(c) else L0
    print(c, "Q", Q(c), "dim L_k", len(Lk), "dim L_0 cap L_k", len(both), "dim ker(k) on L_0", len(kk),
          "equal", srank(both + kk) == len(kk) == len(both) if Q(c) == 0 else "-")
# for u in L_0: real spacetime vectors annihilating u
import itertools
print("== annihilating real spacetime vectors of vacua on L_0")
cands = [L0[0], L0[1], add(L0[0], L0[2]), add(L0[0], scal(2, L0[1]), scal(-1, L0[3])), add(L0[1], scal(3, L0[2])), add(L0[0], L0[1], L0[2], L0[3])]
dirs = []
for u in cands:
    cols = [comp(m(E[i], u)) for i in range(4)]
    rows = [[cols[j][i] for j in range(4)] for i in range(len(BL6))]
    rows = [r for r in rows if any(r)]
    kv = GA.field_kernel(rows)
    c = kv[0] if kv else None
    dirs.append(tuple(c) if c else None)
    print("  dim", len(kv), "vector", c, "Q", Q(c) if c else None)
# all six ambient real vectors annihilating u (real part of W_u)
u = cands[3]
cols = [comp(m(E[i], u)) for i in range(6)]
rows = [[cols[j][i] for j in range(6)] for i in range(len(BL6))]
rows = [r for r in rows if any(r)]
print("  real ambient vectors annihilating u:", GA.field_kernel(rows))
# pure-spinor square: u X u~ for u in the line of k inside L_0
c = (3, 2, 2, 1); k = vec4(c)
ell = ker_on(L0, [k])
sq = [m(a, {b: F(1)}, GA.reverse(bb)) for a in ell for bb in ell for b in [(), (0, 1), (4, 5), (0, 4), (2, 3)]]
gr = sorted({len(b) for x in sq for b in x})
print("== u X u'~ for u, u' on the line of k in L_0: grades", gr, "rank", srank(sq))
allsq = [m(a, {b: F(1)}, GA.reverse(bb)) for a in ell for bb in ell for b in BL6]
print("   all X: rank", srank(allsq), "grades", sorted({len(b) for x in allsq for b in x}))
g3 = [{b: v for b, v in x.items() if len(b) == 3} for x in allsq]
g3 = [x for x in g3 if x]
# compare with n0 ^ f, f in P_k
def wedge(a, b): return scal(F(1, 2), sub(m(a, b), m(b, a)))
m1 = vec4((0, F(1, 3), F(-2, 3), F(2, 3))); m2 = vec4((0, F(-2, 3), F(1, 3), F(2, 3)))
t1 = m(n0, k, m1); t2 = m(n0, k, m2)
print("   grade-3 parts: rank", srank(g3), " = span{n0 k m1, n0 k m2}:", srank(g3 + [t1, t2]) == 2 == srank([t1, t2]))

# 5D null: K = k + m e_minus
print("== K = k + m e_-")
for c, mm in [((5, 3, 0, 0), 4), ((7, 2, 3, 0), 6), ((3, 2, 2, 0), 1), ((5, 3, 0, 0), 3)]:
    k = vec4(c); K = add(k, scal(mm, em))
    u = scal(F(1, mm), m(em, k))
    e = scal(F(1, 2), add(ONE, scal(F(1, mm), k)))
    print(c, mm, "K^2", m(K, K), "| u = e_- k/m: u^2", m(u, u), "| e_- K = k e_-... : e_-K = m(u - 1)?", GA.eq(m(em, K), scal(mm, sub(u, ONE))),
          )
    if Q(c) == mm * mm:
        Kp = scal(F(1, 2 * mm), add(k, scal(mm, em))); Km = scal(F(1, 2 * mm), sub(k, scal(mm, em)))
        print("    v=K/2m, w=(k - m e_-)/2m: v^2", m(Kp, Kp), "w^2", m(Km, Km), "{v,w}", add(m(Kp, Km), m(Km, Kp)), " wv = (1+u)/2?",
              GA.eq(m(Km, Kp), scal(F(1, 2), add(ONE, u))), " vw =", GA.eq(m(Kp, Km), scal(F(1, 2), sub(ONE, u))))
