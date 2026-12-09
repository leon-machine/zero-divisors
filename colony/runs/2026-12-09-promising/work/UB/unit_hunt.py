"""UB scratch: exact checks for the unit audit (Cl(1,3), GA.py, Fractions only)."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as Fr
import GA
SQ = GA.sig(1, 3)
g0, g1, g2, g3 = (GA.gen(i) for i in range(4))
def M(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.mul(r, x, SQ)
    return r
one = GA.sc(1)
I4 = M(g0, g1, g2, g3)
s1, s2, s3 = M(g1, g0), M(g2, g0), M(g3, g0)
Is3 = M(I4, s3)
blades = [GA.basis_vector_of(b, None) if False else b for b in []]
# basis of the algebra as elements
def blade(idx):
    r = one
    for i in idx:
        r = M(r, GA.gen(i))
    return r
from itertools import combinations
ALL = [blade(c) for n in range(5) for c in combinations(range(4), n)]
EVEN = [blade(c) for n in (0, 2, 4) for c in combinations(range(4), n)]
def coords(x):
    # coordinates of x on ALL
    out = []
    for b in ALL:
        k = list(b.keys())[0]
        out.append(Fr(x.get(k, 0)) / Fr(b[k]))
    return out
def rank(vs):
    return GA.mat_rank([coords(v) for v in vs]) if vs else 0
ok = True
def chk(label, c):
    global ok
    ok = ok and bool(c)
    print(('PASS ' if c else 'FAIL ') + label)

# (0) units
chk('I4^2=-1, Is3^2=-1, Is3 = g2 g1', GA.eq(M(I4, I4), GA.sc(-1)) and GA.eq(M(Is3, Is3), GA.sc(-1)) and GA.eq(Is3, M(g2, g1)))
L = lambda a: (lambda x: M(a, x))
R = lambda a: (lambda x: M(x, a))
Gam = lambda x: M(I4, x, Is3)                    # chirality on even values
# (1) on even values L_I4 = - Gamma R_Is3 ; Gamma^2 = 1
chk('(1) L_I4 = -Gamma R_Is3 on even', all(GA.eq(M(I4, e), GA.neg(Gam(M(e, Is3)))) for e in EVEN))
chk('(1) Gamma^2 = 1 on even', all(GA.eq(Gam(Gam(e)), e) for e in EVEN))
# (2) mode operator of the even form: phi' = G phi, G = M A0 + B_k
Is3inv = GA.neg(Is3)
def A0(x): return M(g0, x, g0, Is3inv)
def Bk(k):
    kap = GA.add(GA.scal(k[0], g1), GA.scal(k[1], g2), GA.scal(k[2], g3))
    return lambda x: GA.neg(M(g0, kap, x, Is3inv))
for k, Mm in [((Fr(1), Fr(2), Fr(-3)), Fr(5)), ((Fr(2, 3), Fr(0), Fr(1)), Fr(-7, 2))]:
    B = Bk(k)
    G = lambda x: GA.add(GA.scal(Mm, A0(x)), B(x))
    k2 = sum(c * c for c in k)
    chk('(2) G^2 = -(k^2+M^2)', all(GA.eq(G(G(e)), GA.scal(-(k2 + Mm * Mm), e)) for e in EVEN))
    chk('(2) right Is3 commutes with A0 and B_k', all(GA.eq(A0(M(e, Is3)), M(A0(e), Is3)) and GA.eq(B(M(e, Is3)), M(B(e), Is3)) for e in EVEN))
    chk('(2) left I4 ANTIcommutes with A0, commutes with B_k', all(GA.eq(A0(M(I4, e)), GA.neg(M(I4, A0(e)))) and GA.eq(B(M(I4, e)), M(I4, B(e))) for e in EVEN))
    chk('(2) so left I4 does not commute with G when M != 0', any(not GA.eq(G(M(I4, e)), M(I4, G(e))) for e in EVEN))
    # two-level structure over the right unit: H = unit * G, i.e. H x = G(x) Is3 ... choose H := -R_Is3^{-1}... 
    H3 = lambda x: M(A0(x), Is3)      # mass part  (sigma_3 of the sector), = g0 x g0
    H1 = lambda x: GA.scal(1, M(B(x), Is3))   # momentum part (k sigma_1), = -g0 kappa x
    chk('(2) H3^2 = 1, H1^2 = k^2, H3 H1 = -H1 H3, both commute with right Is3',
        all(GA.eq(H3(H3(e)), e) and GA.eq(H1(H1(e)), GA.scal(k2, e)) and GA.eq(H3(H1(e)), GA.neg(H1(H3(e))))
            and GA.eq(H3(M(e, Is3)), M(H3(e), Is3)) and GA.eq(H1(M(e, Is3)), M(H1(e), Is3)) for e in EVEN))
    # sigma_2 of the sector := unit^{-1} sigma_3 sigma_1 / k : check (H3 H1 x) Is3^{-1} squares to k^2 and anticommutes with both
    H2 = lambda x: M(H3(H1(x)), Is3inv)
    chk('(2) H2 = R^-1 H3 H1 completes the Pauli triple over the right unit',
        all(GA.eq(H2(H2(e)), GA.scal(k2, e)) and GA.eq(H2(H3(e)), GA.neg(H3(H2(e)))) and GA.eq(H2(H1(e)), GA.neg(H1(H2(e)))) for e in EVEN))
    # with left I4 in place of the unit the triple fails: L_I4 H3 H1 does not anticommute with H3
    H2w = lambda x: GA.neg(M(I4, H3(H1(x))))
    chk('(2) the same with left I4: H2w COMMUTES with H3 (no Pauli triple, M-part not a sigma_3)',
        all(GA.eq(H2w(H3(e)), H3(H2w(e))) for e in EVEN))
# (3) chiral rotation: the phase of a mass term is an I4 phase; opposite I4 phases on the chiral halves are the charge rotation
c, s = Fr(3, 5), Fr(4, 5)
eI = GA.add(GA.sc(c), GA.scal(s, I4)); eIm = GA.add(GA.sc(c), GA.scal(-s, I4))
eR = GA.add(GA.sc(c), GA.scal(s, Is3)); eRm = GA.add(GA.sc(c), GA.scal(-s, Is3))
chk('(3) g0 e^{I4 b} = e^{-I4 b} g0 ; Is3 commutes with g0 and with e^{I4 b}', GA.eq(M(g0, eI), M(eIm, g0)) and GA.commutes(Is3, g0, SQ) and GA.commutes(Is3, eI, SQ))
Pp = lambda x: GA.scal(Fr(1, 2), GA.add(x, Gam(x))); Pm = lambda x: GA.scal(Fr(1, 2), GA.sub(x, Gam(x)))
chk('(3) opposite I4 phases on the halves = one right-unit (charge) phase',
    all(GA.eq(GA.add(M(eI, Pp(e)), M(eIm, Pm(e))), M(e, eRm)) for e in EVEN))
chk('(3) opposite right-unit phases on the halves = one I4 phase (the chiral rotation)',
    all(GA.eq(GA.add(M(Pp(e), eR), M(Pm(e), eRm)), M(e, eIm)) for e in EVEN))
# (4) the bispinor form: Psi = psi (1+g0) P, P = (1+s3)/2 ; right I4 on the ideal is right Is3 on psi
P = GA.scal(Fr(1, 2), GA.add(one, s3)); U = M(GA.add(one, g0), P)
emb = lambda x: M(x, U)
chk('(4) psi -> psi(1+g0)P injective on even (rank 8)', rank([emb(e) for e in EVEN]) == 8)
chk('(4) Psi I4 = (psi Is3)(1+g0)P', all(GA.eq(M(emb(e), I4), emb(M(e, Is3))) for e in EVEN))
chk('(4) (psi g0)(1+g0)P = Psi  [mass term m psi g0 -> m Psi]', all(GA.eq(emb(M(e, g0)), emb(e)) for e in EVEN) if False else all(GA.eq(M(e, g0, U), M(e, U)) for e in EVEN))
chk('(4) chirality: (I4 psi Is3)(1+g0)P = I4 Psi I4', all(GA.eq(emb(Gam(e)), M(I4, emb(e), I4)) for e in EVEN))
chk('(4) on the whole ideal Cl(1,3)P right I4 = right Is3', all(GA.eq(M(b, P, I4), M(b, P, Is3)) for b in ALL))
chk('(4) on the other ideal Cl(1,3)(1-P) right I4 = - right Is3', all(GA.eq(M(b, GA.sub(one, P), I4), GA.neg(M(b, GA.sub(one, P), Is3))) for b in ALL))
# (5) generator class: Lam = (1 - g3 g0)/2 left projector; a massive rest solution with spin along x
B = M(g3, g0); Lam = GA.scal(Fr(1, 2), GA.sub(one, B))
psi0 = GA.add(one, M(I4, s2))            # rotor (unnormalised), commutes with g0 : rest solution psi0 e^{-Is3 m t}
chk('(5) psi0 commutes with g0 (rest solution of D psi Is3 = m psi g0)', GA.commutes(psi0, g0, SQ))
cl = M(Lam, psi0)
chk('(5) class of psi0 has both chirality parts', (not GA.is_zero(Pp(cl))) and (not GA.is_zero(Pm(cl))))
line = [cl, M(cl, Is3)]
chk('(5) its right-unit line is 2-dim and stable under right Is3', rank(line) == 2 and rank(line + [M(cl, Is3, Is3)]) == 2)
chk('(5) left I4 does NOT preserve that line (rank 3 or 4)', rank(line + [M(I4, cl), M(I4, cl, Is3)]) == 4)
psi1 = one
cl1 = M(Lam, psi1); line1 = [cl1, M(cl1, Is3)]
chk('(5) spin along the generator: class is one chirality and the line IS left-I4 stable', rank(line1 + [M(I4, cl1)]) == 2 and (GA.is_zero(Pp(cl1)) or GA.is_zero(Pm(cl1))))
# (5b) on the range of Lam (even values): L_I4 = -R on Gamma=+1 half (dim 2) and +R on Gamma=-1 half (dim 2)
rng = [M(Lam, e) for e in EVEN]
chk('(5b) range of Lam on even values has dim 4; each chirality half dim 2', rank(rng) == 4 and rank([Pp(x) for x in rng]) == 2 and rank([Pm(x) for x in rng]) == 2)
chk('(5b) L_I4 = -R_Is3 on the Gamma=+1 half, = +R_Is3 on the Gamma=-1 half',
    all(GA.eq(M(I4, Pp(x)), GA.neg(M(Pp(x), Is3))) and GA.eq(M(I4, Pm(x)), M(Pm(x), Is3)) for x in rng))
print('ALL OK' if ok else 'SOME FAILED')
