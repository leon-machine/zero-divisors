import sys
sys.argv = sys.argv[:1]
exec(open("/home/claude/zero-divisors/colony/runs/2026-11-30-einstein-routes/work/FA/explore1.py").read().split("lam = Fr(9, 7)")[0])
from itertools import permutations
lam = Fr(9, 7)
I, X, V = st.data(lam)
gIV = st.stabiliser([I, V])
Kf, Hf, Mf, MXf = st.forms(I, X, V)
REC = [GA.scal(Fr(ETA[i]), W[i]) for i in range(4)]
# tensors: T[(p, q)] p value index in L2W (6), q form pair index; F(e_c, e_d) = sum_p T[p,q] L2W[p], q=(c,d)
# tensor element = sum F(e_c,e_d) (x) e^c ^ e^d ; in basis L2W (x) L2W : e^c^e^d = eta_c eta_d e_c e_d
def F_of(T):   # dict q -> bivector
    out = {}
    for q in range(6):
        b = {}
        for p in range(6):
            if T[p * 6 + q] != 0:
                b = GA.add(b, GA.scal(T[p * 6 + q], L2W[p]))
        out[q] = b
    return out
def sgn(q):
    c, d = PAIRS[q]; return ETA[c] * ETA[d]
def comp_to_basis(T):
    """coefficient vector in basis L2W(x)L2W (used by the solver) from components F(e_c,e_d)."""
    return [T[p * 6 + q] * sgn(q) for p in range(6) for q in range(6)]
EPSF = {}
for q1 in range(6):
    for q2 in range(6):
        idx = PAIRS[q1] + PAIRS[q2]
        if len(set(idx)) == 4:
            EPSF[(q1, q2)] = st.EPS4[idx]
i4 = mul(mul(W[0], W[1]), mul(W[2], W[3]))
def Kv(a, b): return sc(mul(a, b))
def Mv(a, b): return Mf(a, b)
def Dv(a, b): return sc(mul(a, mul(i4, b)))      # internal dual pairing
FORMS = {
 "Y":  lambda F, G: sum(sgn(q) * Kv(F[q], G[q]) for q in range(6)),
 "Yd": lambda F, G: sum(sgn(q) * Dv(F[q], G[q]) for q in range(6)),
 "Hw": lambda F, G: sum(s * Kv(F[q1], G[q2]) for (q1, q2), s in EPSF.items()),
 "Mw": lambda F, G: sum(s * Mv(F[q1], G[q2]) for (q1, q2), s in EPSF.items()),
}
unit = []
for i in range(36):
    T = [Fr(0)] * 36; T[i] = Fr(1); unit.append(T)
def gramT(B, basis):
    Fs = [F_of(T) for T in basis]
    return [[B(a, b) for b in Fs] for a in Fs]
# Bianchi subspace
def bianchi(T):
    F = F_of(T); Rd = {}
    for q, (r, s) in enumerate(PAIRS):
        Rd[(r, s)] = F[q]; Rd[(s, r)] = GA.neg(F[q])
    out = []
    for a, b, c in combinations(range(4), 3):
        v = GA.add(comm(Rd[(a, b)], W[c]), comm(Rd[(b, c)], W[a]), comm(Rd[(c, a)], W[b]))
        out.extend([v.get((i,), Fr(0)) for i in range(4)])
    return out
alg = st.nullspace([list(r) for r in zip(*[bianchi(x) for x in unit])], 36)
print("algebraic curvatures", len(alg))
# ricci, scalar of a tensor T as curvature operator R(e_c^e_d) = F[q]
def ricci(T):
    F = F_of(T); Rd = {}
    for q, (r, s) in enumerate(PAIRS):
        Rd[(r, s)] = F[q]; Rd[(s, r)] = GA.neg(F[q])
    M = [[Fr(0)] * 4 for _ in range(4)]
    for b in range(4):
        img = {}
        for a in range(4):
            if a != b:
                img = GA.add(img, comm(REC[a], Rd[(a, b)]))    # e^a . R(e_a ^ e_b)
        for n in range(4):
            M[b][n] = st.dot(img, REC[n]) if img else Fr(0)   # component along e_n : img = sum M[b][n] e_n
    return M
def scalar(T):
    M = ricci(T); return sum(M[a][a] for a in range(4))
def ric0sq(T, T2):
    M, N = ricci(T), ricci(T2)
    s, s2 = sum(M[a][a] for a in range(4)), sum(N[a][a] for a in range(4))
    M0 = [[M[a][b] - (s / 4 if a == b else 0) for b in range(4)] for a in range(4)]
    N0 = [[N[a][b] - (s2 / 4 if a == b else 0) for b in range(4)] for a in range(4)]
    return sum(M0[a][b] * N0[b][a] for a in range(4) for b in range(4))
G = {n: gramT(f, alg) for n, f in FORMS.items()}
G["Ric0"] = [[ric0sq(a, b) for b in alg] for a in alg]
G["S2"] = [[scalar(a) * scalar(b) for b in alg] for a in alg]
flat = st.flat
for n in G: print(n, "nonzero" if any(flat(G[n])) else "ZERO")
names = ["Y", "Ric0", "S2", "Hw"]
print("rank Y,Ric0,S2,Hw:", GA.rank_of_vectors([flat(G[n]) for n in names]))
print("rank all:", GA.rank_of_vectors([flat(G[n]) for n in G]))
# restrict the 10 computed invariant forms to alg
import pickle
nL, nT = pickle.load(open("/home/claude/scratch/FA/null.pkl", "rb"))
idx = {}
for i in range(36):
    for j in range(i, 36):
        idx[(i, j)] = len(idx)
def form_matrix(x):
    return [[x.get(idx[(min(i, j), max(i, j))], Fr(0)) for j in range(36)] for i in range(36)]
algb = [comp_to_basis(T) for T in alg]
def restrict(Bm):
    BV = [[sum(Bm[i][j] * v[j] for j in range(36) if v[j] != 0) for i in range(36)] for v in algb]
    return [[sum(u[i] * BV[b][i] for i in range(36) if u[i] != 0) for b in range(20)] for u in algb]
res = [restrict(form_matrix(x)) for x in nL]
print("rank of restrictions of the 10:", GA.rank_of_vectors([flat(r) for r in res]))
print("joint with named:", GA.rank_of_vectors([flat(r) for r in res] + [flat(G[n]) for n in names]))
# express Mw, Yd in basis names
def solve(target, basis):
    cols = [flat(G[n]) for n in basis]; t = flat(G[target])
    # least squares exact via rows
    rows = [[c[i] for c in cols] + [t[i]] for i in range(len(t))]
    ns = st.nullspace(rows, len(basis) + 1)
    assert len(ns) == 1, len(ns)
    x = ns[0]; return [-c / x[-1] for c in x[:-1]]
print("Mw =", solve("Mw", names), "in", names)
print("Yd =", solve("Yd", names), "in", names)
# id tensor and scalar values
Tid = [Fr(0)] * 36
for q in range(6): Tid[q * 6 + q] = Fr(1)
Fid = F_of(Tid)
print("scalar(id)", scalar(Tid), "ricci(id)", ricci(Tid)[0][0], ricci(Tid)[1][1])
for n, f in FORMS.items():
    print(n, "(id,id) =", f(Fid, Fid))
    # linear functional B(R, id) as multiple of scalar on alg
    vals = [f(F_of(T), Fid) for T in alg]; sv = [scalar(T) for T in alg]
    ratios = {vals[i] / sv[i] for i in range(20) if sv[i] != 0}
    print("   B(R,id)/scalar:", ratios, "zero where scalar zero:", all(vals[i] == 0 for i in range(20) if sv[i] == 0))
pickle.dump((alg, G), open("/home/claude/scratch/FA/alg.pkl", "wb"))
