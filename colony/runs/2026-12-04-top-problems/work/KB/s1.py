import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
from itertools import combinations_with_replacement
import GA

SQ = GA.sig(1, 3)
def vec(c):
    return GA.add(*[GA.scal(F(c[m]), GA.gen(m)) for m in range(4)])
def comp(v):
    return [v.get((m,), F(0)) for m in range(4)]
def dot(u, w):
    return GA.dot(u, w, SQ)

# ---------------- graded Fock space on modes with a signed-permutation Krein symmetry
class Modes(object):
    def __init__(self, par, J):
        self.par, self.J, self.n = par, J, len(par)

def normal(lst, par):
    lst = list(lst); sg = 1
    for i in range(1, len(lst)):
        j = i
        while j > 0 and lst[j-1] > lst[j]:
            if par[lst[j-1]] and par[lst[j]]:
                sg = -sg
            lst[j-1], lst[j] = lst[j], lst[j-1]
            j -= 1
    for i in range(len(lst)-1):
        if lst[i] == lst[i+1] and par[lst[i]]:
            return 0, None
    return sg, tuple(lst)

def sector(V, T):
    return [w for w in combinations_with_replacement(range(V.n), T)
            if not any(w[i] == w[i+1] and V.par[w[i]] for i in range(T-1))]

def dG(V, X, xpar, vecd):
    out = {}
    for st, c0 in vecd.items():
        passed = 0
        for r, j in enumerate(st):
            sg0 = -1 if (xpar and passed % 2) else 1
            for i in range(V.n):
                if X[i][j] == 0: continue
                sg, w2 = normal(st[:r] + (i,) + st[r+1:], V.par)
                if sg == 0: continue
                out[w2] = out.get(w2, F(0)) + c0*sg0*sg*X[i][j]
            passed += V.par[j]
    return {w: c for w, c in out.items() if c != 0}

def pos_norm(w):
    out = 1; i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]: j += 1
        f = 1
        for t in range(2, j-i+1): f *= t
        out *= f; i = j
    return F(out)

def krein(V, x, y):
    tot = F(0)
    for w, c in y.items():
        lst = []; sg = 1
        for j in w:
            i, s = V.J[j]; lst.append(i); sg *= s
        s2, w2 = normal(lst, V.par)
        if s2 and w2 in x:
            tot += x[w2]*c*sg*s2*pos_norm(w2)
    return tot

def gluon_block(k, off, n):
    """Q1 e_m = -(k.e_m) c ; Q1 cb = k, on modes off..off+5 = e0..e3, c, cb."""
    Q = [[F(0)]*n for _ in range(n)]
    for m in range(4):
        Q[off+4][off+m] = -dot(k, GA.gen(m))
        Q[off+m][off+5] = comp(k)[m]
    return Q

def Jgl(off):
    return {off: (off, -1), off+1: (off+1, 1), off+2: (off+2, 1), off+3: (off+3, 1), off+4: (off+5, 1), off+5: (off+4, 1)}

K1 = vec((5, 3, 4, 0)); K2 = vec((5, -3, -4, 0))

# ---- check A: Gupta-Bleuler subsidiary condition, no ghosts
def gb(T):
    V = Modes([0]*4, {0: (0, -1), 1: (1, 1), 2: (2, 1), 3: (3, 1)})
    L = [[F(0)]*4 for _ in range(4)]   # annihilation part: L = derivation z_m -> coefficient; as dGamma of rank... use explicit
    S = sector(V, T); Sm = sector(V, T-1) if T else []
    # L = sum_m Q(g_m) k^m d/dz_m : on monomial removes one z_m with multiplicity
    kc = comp(K1)
    def Lop(w):
        out = {}
        for m in set(w):
            mult = w.count(m)
            lst = list(w); lst.remove(m)
            out[tuple(lst)] = out.get(tuple(lst), F(0)) + SQ[m]*kc[m]*mult
        return out
    di = {w: i for i, w in enumerate(Sm)}
    M = [[F(0)]*len(S) for _ in Sm]
    for j, w in enumerate(S):
        for w2, c in Lop(w).items():
            M[di[w2]][j] = c
    ker = GA.field_kernel(M) if Sm else [[F(int(i == j)) for i in range(len(S))] for j in range(len(S))]
    vs = [{S[i]: v[i] for i in range(len(S)) if v[i] != 0} for v in ker]
    G = [[krein(V, a, b) for b in vs] for a in vs]
    return len(ker), GA.congruence_signature(G) if vs else (0, 0, 0)
for T in range(4):
    print('GB', T, gb(T))

# ---- check B: nilpotency against ghost parity
def nil(par_gh, T):
    V = Modes([0]*4 + [par_gh]*2, Jgl(0))
    Q = gluon_block(K1, 0, 6)
    bad = 0
    for w in sector(V, T):
        if dG(V, Q, 1, dG(V, Q, 1, {w: F(1)})): bad += 1
    return bad
print('nil odd', [nil(1, T) for T in range(4)], 'even', [nil(0, T) for T in range(4)])
V = Modes([0]*6, Jgl(0)); Q = gluon_block(K1, 0, 6)
print(dG(V, Q, 1, dG(V, Q, 1, {(0, 5): F(1)})))

# ---- check C: two momenta, one quantum each
V2 = Modes(([0]*4 + [1, 1])*2, dict(list(Jgl(0).items()) + list(Jgl(6).items())))
Q2a = gluon_block(K1, 0, 12); Q2b = gluon_block(K2, 6, 12)
Q2 = [[Q2a[i][j] + Q2b[i][j] for j in range(12)] for i in range(12)]
gh = ([0]*4 + [1, -1])*2
S11 = [w for w in sector(V2, 2) if w[0] < 6 <= w[1]]
S0 = [w for w in S11 if gh[w[0]] + gh[w[1]] == 0]
S1 = [w for w in S11 if gh[w[0]] + gh[w[1]] == 1]
Sm1 = [w for w in S11 if gh[w[0]] + gh[w[1]] == -1]
print(len(S11), len(S0), len(S1), len(Sm1))
def mat(src, dst):
    di = {w: i for i, w in enumerate(dst)}
    M = [[F(0)]*len(src) for _ in dst]
    for j, w in enumerate(src):
        for w2, c in dG(V2, Q2, 1, {w: F(1)}).items():
            M[di[w2]][j] = c
    return M
ker = GA.field_kernel(mat(S0, S1))
print('dim ker', len(ker), 'rank im', GA.mat_rank(mat(Sm1, S0)))
vs = [{S0[i]: v[i] for i in range(len(S0)) if v[i] != 0} for v in ker]
G = [[krein(V2, a, b) for b in vs] for a in vs]
print('sig', GA.congruence_signature(G))
print('gram ghost', krein(V2, {(4, 11): F(1)}, {(5, 10): F(1)}), krein(V2, {(4, 11): F(1)}, {(4, 11): F(1)}))
# closure conditions: Psi = M^{mn} e_m(1) e_n(2) + al c1 cb2 + be cb1 c2
E1 = GA.gen(3); E2 = vec((0, F(4, 5), F(-3, 5), 0))
kap = dot(K1, K2)
ok = True
for v in vs:
    M = [[v.get((m, 6+n), F(0)) for n in range(4)] for m in range(4)]
    al = v.get((4, 11), F(0)); be = v.get((5, 10), F(0))
    k1 = comp(K1); k2 = comp(K2)
    # k1.M : sum_m g_mm k1^m M^{mn}
    k1M = [sum(SQ[m]*k1[m]*M[m][n] for m in range(4)) for n in range(4)]
    Mk2 = [sum(SQ[n]*k2[n]*M[m][n] for n in range(4)) for m in range(4)]
    ok &= k1M == [-al*x for x in k2] and Mk2 == [be*x for x in k1]
    MM = sum(SQ[m]*SQ[n]*M[m][n]**2 for m in range(4) for n in range(4))
    tt = F(0)
    for a in (E1, E2):
        for b in (E1, E2):
            ca, cb = comp(a), comp(b)
            tt += sum(SQ[m]*SQ[n]*ca[m]*cb[n]*M[m][n] for m in range(4) for n in range(4))**2
    nrm = krein(V2, v, v)
    ok &= (nrm == MM + 2*al*be == tt)
    print(al, be, MM, tt, nrm)
print('closure', ok)
