"""Referee R1, entity 1: own recomputation in exact arithmetic (GA.py, Fractions).

Route: my own basis of CS (greedy from even blades times P), my own coordinates by elimination, the
invariant forms and the commutant as null spaces of explicit linear systems, my own S-orthogonal basis
by Gram-Schmidt with pivoting, the anticommutator lift in Cl(p,q) with the rational squares a S(f_i, f_i)
(not normalised to +-1), and the commutator bound through the oscillator operator on Hermite polynomial
parts (a route the entity does not use).
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

S6 = (1, 1, -1, -1, -1, -1)      # e0, nu, e1, e2, e3, e-
E0, NU, E1, E2, E3, EM = [GA.gen(i) for i in range(6)]
def m(*xs, sq=S6):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, sq)
    return out
ONE = GA.sc(1)
I6 = m(E0, E1, E2, E3, NU, EM)
P = GA.scal(F(1, 4), m(GA.add(ONE, m(E0, NU, E1, E2)), GA.add(ONE, m(E0, NU, E3, EM))))
Z = m(E0, NU)
BL6 = GA.all_blades(6)

def vec(x, blades):
    return [x.get(b, F(0)) for b in blades]

# greedy basis of CS
basis = []
for b in BL6:
    if len(b) % 2:
        continue
    cand = m({b: F(1)}, P)
    if GA.rank_of_vectors([vec(x, BL6) for x in basis + [cand]]) > len(basis):
        basis.append(cand)
N = len(basis)

def solve(A, rhs):
    """Solve A x = rhs exactly (A: rows x cols, consistent, full column rank); raise if inconsistent."""
    rows = [list(r) + [v] for r, v in zip(A, rhs)]
    ncol = len(A[0]); piv = []; r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]; rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    if any(all(x == 0 for x in row[:-1]) and row[-1] != 0 for row in rows):
        raise ValueError('inconsistent')
    x = [F(0)] * ncol
    for i, c in enumerate(piv):
        x[c] = rows[i][-1]
    return x

BMAT = [[vec(bv, BL6)[k] for bv in basis] for k in range(len(BL6))]
def coords(x):
    return solve(BMAT, vec(x, BL6))
def lmat(X, right=False):
    cols = [coords(m(b, X) if right else m(X, b)) for b in basis]
    return [[cols[j][i] for j in range(N)] for i in range(N)]
def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A):
    return [list(r) for r in zip(*A)]

# reversion form: reverse(psi) phi = (s + t I6) P
def st(psi, phi):
    x = m(GA.reverse(psi), phi)
    s, t = solve([[a, b] for a, b in zip(vec(P, BL6), vec(m(I6, P), BL6))], vec(x, BL6))
    return s, t
SG = [[st(a, b)[0] for b in basis] for a in basis]
TG = [[st(a, b)[1] for b in basis] for a in basis]
AG = [[-x for x in r] for r in TG]
BIV = [{(i, j): F(1)} for i in range(6) for j in range(i + 1, 6)]
LB = [lmat(B) for B in BIV]
LI6 = lmat(I6)
LZ = lmat(Z)

def nullity_forms(gens, sym=None):
    rows = []
    for X in gens:
        for i in range(N):
            for j in range(N):
                # (X^T F + F X)_{ij} = sum_k X_{ki} F_{kj} + F_{ik} X_{kj}
                r = [F(0)] * (N * N)
                for k in range(N):
                    r[k * N + j] += X[k][i]
                    r[i * N + k] += X[k][j]
                rows.append(r)
    return N * N - GA.mat_rank(rows)
def nullity_commutant(gens):
    rows = []
    for X in gens:
        for i in range(N):
            for j in range(N):
                r = [F(0)] * (N * N)   # (T X - X T)_{ij}
                for k in range(N):
                    r[i * N + k] += X[k][j]
                    r[k * N + j] -= X[i][k]
                rows.append(r)
    return N * N - GA.mat_rank(rows)

ok = True
def rep(label, cond):
    global ok
    ok &= bool(cond)
    GA.check(label, bool(cond))

rep('dim CS = 8', N == 8)
rep('S symmetric, T antisymmetric', all(SG[i][j] == SG[j][i] and TG[i][j] == -TG[j][i] for i in range(N) for j in range(N)))
rep('signature of S is (4,4)', GA.congruence_signature(SG) == (4, 4, 0))
rep('A(psi,phi) = S(psi, phi I6) on the basis', AG == mm(SG, lmat(I6, right=True)))
rep('invariant real bilinear forms under 15 bivectors: dimension 2', nullity_forms(LB) == 2)
rep('commutant of 15 bivectors: dimension 2', nullity_commutant(LB) == 2)
rep('adding I6 to the 15 bivectors leaves 2 invariant forms', nullity_forms(LB + [LI6]) == 2)
theta = [[-x for x in r] for r in mm(LZ, LI6)]
ID = [[F(int(i == j)) for j in range(N)] for i in range(N)]
rep('theta = -Z I6 is an involution', mm(theta, theta) == ID)
rep('S(., theta .) positive definite', GA.congruence_signature(mm(SG, theta)) == (8, 0, 0))
# S restricted to the +1 eigenspace of theta, where Z = +I6
plus = [[(ID[i][k] + theta[i][k]) / 2 for i in range(N)] for k in range(N)]
plus_b = []
for v in plus:
    if GA.rank_of_vectors(plus_b + [v]) > len(plus_b):
        plus_b.append(v)
Sres = [[sum(u[i] * SG[i][j] * w[j] for i in range(N) for j in range(N)) for w in plus_b] for u in plus_b]
rep('theta = +1 space has dim 4 and S is positive definite there', len(plus_b) == 4 and GA.congruence_signature(Sres) == (4, 0, 0))
ZonPlus = all(mm(LZ, [[x] for x in v]) == mm(LI6, [[x] for x in v]) for v in plus_b)
rep('Z = +I6 on that space', ZonPlus)
rep('theta commutes with exactly 7 bivectors', sum(1 for X in LB if mm(theta, X) == mm(X, theta)) == 7)

# S-orthogonal basis by Gram-Schmidt with pivoting (rational, no square roots)
def sval(u, w):
    return sum(u[i] * SG[i][j] * w[j] for i in range(N) for j in range(N))
pool = [list(r) for r in ID] + [[F(int(i == a) + int(i == b)) for i in range(N)] for a in range(N) for b in range(a + 1, N)]
fb = []
for v in pool:
    w = list(v)
    for f in fb:
        c = sval(w, f) / sval(f, f)
        w = [x - c * y for x, y in zip(w, f)]
    if any(w) and sval(w, w) != 0 and GA.rank_of_vectors(fb + [w]) > len(fb):
        fb.append(w)
    if len(fb) == N:
        break
rep('S-orthogonal rational basis found', len(fb) == 8 and all(sval(fb[i], fb[j]) == 0 for i in range(8) for j in range(8) if i != j))
FB = tr(fb)              # columns f_i in old coordinates
def newc(v):             # coordinates in f-basis
    return solve(FB, v)

def lift_checks(a):
    sq = tuple(a * sval(f, f) for f in fb)   # rational squares, not +-1
    gens = [GA.gen(i) for i in range(8)]
    def z(v):  # v in old coordinates
        c = newc(v); out = {}
        for ci, g in zip(c, gens):
            if ci:
                out = GA.add(out, GA.scal(ci, g))
        return out
    def mul8(*xs):
        return m(*xs, sq=sq)
    def Q0(L):
        out = {}
        for i, f in enumerate(fb):
            Xf = [sum(L[r][k] * f[k] for k in range(N)) for r in range(N)]
            fdual = [x / sval(f, f) for x in f]
            out = GA.add(out, GA.scal(F(1) / (4 * a), mul8(z(Xf), z(fdual))))
        return out
    LX = lmat(m(E0, E1))
    q = Q0(LX)
    good = all(GA.eq(GA.sub(mul8(q, z(f)), mul8(z(f), q)), z([sum(LX[r][k] * f[k] for k in range(N)) for r in range(N)])) for f in fb)
    rep(f'a={a}: [Q0(e0e1), z(psi)] = z(e0e1 psi)', good)
    # +1 eigenspace of e0e1, my own basis
    ev = [[(ID[i][k] + LX[i][k]) / 2 for i in range(N)] for k in range(N)]
    wp = []
    for v in ev:
        if GA.rank_of_vectors(wp + [v]) > len(wp):
            wp.append(v)
    evm = [[(ID[i][k] - LX[i][k]) / 2 for i in range(N)] for k in range(N)]
    wm = []
    for v in evm:
        if GA.rank_of_vectors(wm + [v]) > len(wm):
            wm.append(v)
    om = mul8(*[z(w) for w in wp]); omp = mul8(*[z(w) for w in wm])
    rep(f'a={a}: null eigenspaces of dim 4; Q0 om = 2 om, Q0 om\' = -2 om\', both nonzero',
        len(wp) == 4 and len(wm) == 4 and all(sval(u, w) == 0 for u in wp for w in wp)
        and om != {} and omp != {} and GA.eq(mul8(q, om), GA.scal(2, om)) and GA.eq(mul8(q, omp), GA.scal(-2, omp)))
    # half turn of Z
    t = Q0([[x / 2 for x in r] for r in LZ])
    t2 = mul8(t, t); t3 = mul8(t2, t); t4 = mul8(t2, t2); t5 = mul8(t4, t)
    minpoly = GA.add(t5, GA.scal(F(5, 4), t3), GA.scal(F(1, 4), t))
    rep(f'a={a}: t(t^2+1/4)(t^2+1) = 0, t(t^2+1/4) != 0, t(t^2+1) != 0, (t^2+1/4)(t^2+1) != 0',
        minpoly == {} and GA.add(t3, GA.scal(F(1, 4), t)) != {} and GA.add(t3, t) != {}
        and GA.add(t4, GA.scal(F(5, 4), t2), GA.sc(F(1, 4))) != {})
    # spectral projectors (my own normalisations) and their traces = 16 * scalar part
    p0 = GA.scal(4, GA.add(t4, GA.scal(F(5, 4), t2), GA.sc(F(1, 4))))          # onto t = 0
    ph = GA.scal(F(16, 3), GA.neg(GA.add(t4, t2)))                              # onto t^2 = -1/4
    p1 = GA.scal(F(4, 3), GA.add(t4, GA.scal(F(1, 4), t2)))                     # onto t^2 = -1
    mult = [16 * p.get((), F(0)) for p in (p0, ph, p1)]
    rep(f'a={a}: traces of spectral projectors 6, 8, 2 (so multiplicities 6, 4+4, 1+1)', mult == [6, 8, 2])
    return mult

r1 = lift_checks(1)
r2 = lift_checks(-1)
rep('a = 1 and a = -1 agree', r1 == r2)

# commutator: harmonic-oscillator route. q = x, p = I7 c d/dx would give q^2 + p^2 = x^2 - c^2 d^2/dx^2;
# on p(x) exp(-x^2/(2c)) this acts on the polynomial part as L p = -c^2 p'' + 2 c x p' + c p (c > 0).
def Lop(poly, c):     # poly: list of coefficients
    n = len(poly)
    out = [F(0)] * (n)
    for k, a_ in enumerate(poly):
        if a_ == 0:
            continue
        if k >= 2:
            out[k - 2] += -c * c * a_ * k * (k - 1)
        out[k] += 2 * c * a_ * k + c * a_
    return out
c = F(3, 2)
diag = [Lop([F(int(i == k)) for i in range(8)], c)[k] for k in range(8)]
rep('oscillator: L is triangular with diagonal c(2n+1)', diag == [c * (2 * k + 1) for k in range(8)])
E = lambda ns: sum(c * (2 * n + 1) for n in ns) / (4 * c)
rep('E = (1/4c) sum over four modes >= 1, minimum 1 at n = 0', E((0, 0, 0, 0)) == 1)
ns = (1, 0, 2, 0)   # N_b = n1 + n2 = 1, N_a = n3 + n4 = 2: s = 1/2, n = 1
s_ = F(ns[2] + ns[3] - ns[0] - ns[1], 2)
rep('one energy: E(1,0,2,0) = 5/2 = |s| + 1 + n with s = 1/2, n = 1', E(ns) == F(5, 2) == abs(s_) + 1 + 1)
# multiplicity table for |s| + 1 + n by direct count
from itertools import product
cnt = {}
for v in product(range(7), repeat=4):
    Nb, Na = v[0] + v[1], v[2] + v[3]
    s2 = Na - Nb
    nn = (Na + Nb - abs(s2)) // 2
    if Na + Nb <= 6:
        cnt[(s2, nn)] = cnt.get((s2, nn), 0) + 1
rep('multiplicity (n+1)(n+2|s|+1) by direct count for total degree <= 6',
    all(v == (nn + 1) * (nn + abs(s2) + 1) for (s2, nn), v in cnt.items()))
print('ALL OK' if ok else 'SOMETHING FAILED')
