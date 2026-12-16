"""I3 scratch (B): the stored model couplings of system and record, on four modes over Q.
Cl_Q(4,4): e_j idx j (j=0..3), f_j idx 4+j.  Tower labelling: v_j = (e_j+f_j)/2 creates, w_j = v_j^dagger,
on_j = v_j w_j, off_j = w_j v_j.
U_rec  = off_0 + on_0 R,  R = (1 - Pi) + c Pi + s (v_a w_b - v_b w_a), Pi = 'pair (a,b) holds one quantum'
         (synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit@1), a=2, b=3.
U_sel  = off_1 + on_1 X, X the even self-adjoint exchange of a quantum between rungs 3 and 4 (here modes 2,3)
         (synthesis.selector-candidates-on-the-tower-integer-states-parity-deterministic-laws@1 (ii)).
Question: the balanced (bidegree (2,2)) part of u^dagger B_- u, and the extreme flag-atom weights of tau_c o Ad(u).
"""
import sys
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import product, combinations, permutations
import GA
SQ = GA.sig(4, 4); ONE = GA.sc(1)
def P(*xs):
    out = ONE
    for x in xs: out = GA.mul(out, x, SQ)
    return out
def dag(x):
    out = {}
    for b, c in x.items():
        g = len(b); s = F(-1) ** (g * (g - 1) // 2)
        for k in b: s *= SQ[k]
        out[b] = s * c
    return out
e = [GA.gen(i) for i in range(4)]; f = [GA.gen(4 + i) for i in range(4)]
v = [GA.scal(F(1, 2), GA.add(e[i], f[i])) for i in range(4)]; w = [dag(x) for x in v]
on = [P(v[i], w[i]) for i in range(4)]; off = [P(w[i], v[i]) for i in range(4)]
Bm = P(*f)
def bideg(b): return (sum(1 for k in b if k < 4), sum(1 for k in b if k >= 4))
def balanced(x): return {b: c for b, c in x.items() if bideg(b)[0] == bideg(b)[1]}
def tau(c, x): return P(GA.add(ONE, GA.scal(c, Bm)), x).get((), F(0))

def U_rec(c, s, sysm=0, a=2, b=3):
    Pi = GA.add(P(on[a], off[b]), P(off[a], on[b]))
    R = GA.add(GA.sub(ONE, Pi), GA.scal(c, Pi), GA.scal(s, GA.sub(P(v[a], w[b]), P(v[b], w[a]))))
    return GA.add(off[sysm], P(on[sysm], R))
def U_sel(sysm=1, a=2, b=3):
    X = GA.add(P(v[a], w[b]), P(v[b], w[a]), P(on[a], on[b]), P(off[a], off[b]))   # swap on one-quantum, id elsewhere
    return GA.add(off[sysm], P(on[sysm], X))

def report(name, u):
    print("==", name)
    print("  u u^dag = 1:", GA.eq(P(u, dag(u)), ONE), " even:", all(len(b) % 2 == 0 for b in u))
    X = P(dag(u), Bm, u)
    bal = balanced(X)
    print("  u^dag B_- u commutes-with-u test (== B_-):", GA.eq(X, Bm), "; balanced part has", len(bal), "blades; bidegrees:",
          sorted(set(bideg(b) for b in X)))
    if bal:
        print("   balanced part:", {b: str(c) for b, c in sorted(bal.items())})
    return X, bal

for (c, s) in [(F(0), F(1)), (F(3, 5), F(4, 5))]:
    u = U_rec(c, s)
    X, bal = report("U_rec c=%s s=%s" % (c, s), u)
u = U_sel(); report("U_sel (controlled exchange)", u)
# odd coupling U'' = off_1 e_4 + on_1 e_3  (modes: system 1, records 2,3 here: e[3], e[2])
upp = GA.add(P(off[1], e[3]), P(on[1], e[2])); report("U'' (odd coupling)", upp)
up = GA.add(off[1], P(on[1], e[2])); report("U' (neither even nor odd)", up)

# extreme weights over a family of rational flags: frames of V_+ and V_- from signed permutations and a few reflections
def flags():
    out = []
    perms = list(permutations(range(4)))
    for pe in perms:
        us = [e[i] for i in range(4)]; ups = [f[pe[i]] for i in range(4)]
        out.append([P(us[i], ups[i]) for i in range(4)])
    # skew frames: (e_i +- e_j)/.., (f_k +- f_l)
    for (i, j) in combinations(range(4), 2):
        rest = [k for k in range(4) if k not in (i, j)]
        for (k, l) in combinations(range(4), 2):
            rest2 = [m for m in range(4) if m not in (k, l)]
            us = [GA.add(e[i], e[j]), GA.sub(e[i], e[j]), e[rest[0]], e[rest[1]]]
            for sgn in (1, -1):
                ups = [GA.add(f[k], GA.scal(sgn, f[l])), GA.sub(f[l], GA.scal(sgn, f[k])) if False else GA.sub(GA.scal(sgn, f[l]), f[k]), f[rest2[0]], f[rest2[1]]]
                bs = []
                for a_, b_ in zip(us, ups):
                    q = P(a_, a_).get((), F(0))
                    bs.append(GA.scal(1 / q, P(a_, b_)))
                out.append(bs)
    return out
FL = flags()
print("flags sampled:", len(FL))
def extremes(u, cval=F(1)):
    """min and max over sampled flag atoms of the coefficient kappa in tau_c(u E u^dag) = (1 + kappa c)/16"""
    X = balanced(P(dag(u), Bm, u))
    if not X: return (F(0), F(0))
    lo = hi = F(0)
    for bs in FL:
        for eps in product((1, -1), repeat=4):
            E = ONE
            for s_, b_ in zip(eps, bs): E = P(E, GA.scal(F(1, 2), GA.add(ONE, GA.scal(s_, b_))))
            k = 16 * P(X, E).get((), F(0))
            lo = min(lo, k); hi = max(hi, k)
    return lo, hi
for name, u in [("U_rec c=0", U_rec(F(0), F(1))), ("U_rec 3/5", U_rec(F(3, 5), F(4, 5))), ("U_sel", U_sel())]:
    print(name, "kappa range over sampled flag atoms:", extremes(u))
