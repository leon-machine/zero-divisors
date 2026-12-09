"""Referee RH: independent exact recomputation for the double-wedge entity.
(A) cross block s*z*W with z ANY unit of span{1, Iσ3}: projection for every z (the pure stationary
    doubly-KMS quasi-free family is at least a circle, in fact the unitary commutant of h_+);
    pulled back through explicit horizon maps (W j = -j R on N, W j' = +j' R on N'), the restriction
    to N and to N' is the null vacuum iff z = -Iσ3 (eps = +1) and x = 1; computed, not hand-coded.
(B) two-channel model: Y = diag(-Iσ3, z2) restricts to the null vacuum on N for every z2.
(C) on the fibre E_k (k = e_t + e_rho), left I4 and right Iσ3 agree on a 2-dim half, opposite on the other.
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA
SQ = GA.sig(1, 3)
G = [GA.gen(i) for i in range(4)]
def m(*xs):
    o = GA.sc(1)
    for x in xs: o = GA.mul(o, x, SQ)
    return o
IS3 = m(G[2], G[1]); I4 = m(G[0], G[1], G[2], G[3])
def num(a, b=0): return GA.add(GA.sc(F(a)), GA.scal(F(b), IS3))
def conj(z): return GA.reverse(z)          # reverse of a + b Iσ3 is a - b Iσ3
def mat_mul(A, B):
    n, k, p = len(A), len(B), len(B[0])
    return [[GA.add(*[m(A[i][l], B[l][j]) for l in range(k)]) for j in range(p)] for i in range(n)]
def adj(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def meq(A, B): return all(GA.eq(A[i][j], B[i][j]) for i in range(len(A)) for j in range(len(A[0])))
ok = True
units = [num(1), num(-1), num(0, 1), num(0, -1), num(F(3,5), F(4,5)), num(F(-5,13), F(12,13)), num(F(8,17), F(-15,17))]
hits = []
for q in (F(1,2), F(2,3), F(3)):
    for x in (1, 2):
        c = 1/(1+q**(2*x)); s = q**x/(1+q**(2*x))
        cx1 = 1/(1+q**2); sx1 = q/(1+q**2)
        A0 = [[num(cx1), num(0, sx1)], [num(0, -sx1), num(1-cx1)]]      # null vacuum, basis (future, past)
        for z in units:
            # symbol on K_+ (+) K_- (fibre basis: e_+, e_- = W e_+)
            C = [[num(c), GA.scal(s, z)], [GA.scal(s, conj(z)), num(1-c)]]
            ok = ok and meq(mat_mul(C, C), C) and meq(adj(C), C)
            # horizon maps as 2x2 matrices from (future, past) profiles to (e_+, e_-):
            # N: future -> K_+ (e_+); past phi^- = R phi^+ -> j(R phi^+) = -W j(phi^+) = -e_-
            jN = [[num(1), num(0)], [num(0), num(-1)]]
            # N': past (U<0) -> K_+; future = R(past) -> j'(R phi) = +W j'(phi) = +e_-; generator reversed,
            # so the past half carries the Mellin label of e_+ with h -> -h: Fermi block 1-c there iff x... :
            # in the fibre basis this is the same fibre with the roles of future and past exchanged
            jNp = [[num(0), num(1)], [num(1), num(0)]]
            CN = mat_mul(adj(jN), mat_mul(C, jN))
            # on N' the K_+ fibre at label w is the past-half fibre at label -w (b'_{-t}); diag blocks c(-w)=1-c(w)
            # are produced by evaluating C at q -> 1/q for the K_+ fibre:
            ci = 1/(1+(1/q)**(2*x)); si = (1/q)**x/(1+(1/q)**(2*x))
            Ci = [[num(ci), GA.scal(si, z)], [GA.scal(si, conj(z)), num(1-ci)]]
            CNp = mat_mul(adj(jNp), mat_mul(Ci, jNp))
            gN, gNp = meq(CN, A0), meq(CNp, A0)
            ok = ok and (gN == gNp) and (gN == (x == 1 and GA.eq(z, num(0, -1))))
            if gN: hits.append((q, x))
ok = ok and len(hits) == 3
print("A: projection for every unit z; null vacuum on N and on N' iff z = -I s3 and x = 1:", ok)
# (B) two channels in K_+: horizon channel (index 0) and a channel off the range of j_+ (index 1)
q = F(2,3); c = 1/(1+q**2); s = q/(1+q**2)
okB = True
for z2 in units:
    Y = [num(0, -1), z2]
    C = [[num(0)]*4 for _ in range(4)]   # basis e_+0, e_+1, e_-0, e_-1
    for a in range(2):
        C[a][a] = num(c); C[2+a][2+a] = num(1-c)
        C[a][2+a] = GA.scal(s, Y[a]); C[2+a][a] = GA.scal(s, conj(Y[a]))
    okB = okB and meq(mat_mul(C, C), C) and meq(adj(C), C)
    jN = [[num(1), num(0)], [num(0), num(0)], [num(0), num(0)], [num(0), num(-1)]]
    jN = [[num(1), num(0)], [num(0), num(0)], [num(0), num(-1)], [num(0), num(0)]]
    okB = okB and meq(mat_mul(adj(jN), mat_mul(C, jN)), [[num(c), num(0, s)], [num(0, -s), num(1-c)]])
print("B: every z2 on the complement gives a pure stationary state with the null vacuum on N:", okB)
# (C) the two units on E_k = even / ker(L_k), modelled as k Cl+ via X -> kX
k = GA.add(G[0], GA.scal(F(3,5), G[1]), GA.scal(F(4,5), G[2]))
blades = [(), (0,1), (0,2), (0,3), (1,2), (1,3), (2,3), (0,1,2,3)]
basis = [{b: F(1)} for b in blades]
imgs = [m(k, X) for X in basis]
allb = sorted({b for x in imgs for b in x})
def coords(x): return [x.get(b, F(0)) for b in allb]
r = GA.mat_rank([coords(y) for y in imgs])
# action on k Cl+: left I4 on the class becomes Y -> -I4 Y ; right Iσ3 is Y -> Y Iσ3
L = lambda Y: GA.neg(m(I4, Y)); R = lambda Y: m(Y, IS3)
agree = [GA.sub(L(y), R(y)) for y in imgs]; opp = [GA.add(L(y), R(y)) for y in imgs]
ra = GA.mat_rank([coords(y) for y in agree]); ro = GA.mat_rank([coords(y) for y in opp])
# kernel of (L - R) has dim r - ra, kernel of (L + R) has dim r - ro
print("C: dim E_k =", r, "; dim{L_I4 = R_Is3} =", r - ra, "; dim{L_I4 = -R_Is3} =", r - ro)
ok = ok and okB and r == 4 and r - ra == 2 and r - ro == 2
print("ALL", ok)
