#!/usr/bin/env python3
"""R1 own recomputation for E1 clause (iv) and (v).

Tube-point fields C_t p = T_t K_2 T_{-t/2} p evaluated at a rational point. Coordinates live in the
commutative ring Q[j,k]/(j^2+1,k^2+1) with first-order infinitesimals eps_0..eps_3 (for the derivatives).
j is the number of the inner substitution T_{-t/2} and is turned into left multiplication by I4 before
the sandwich by x (where the definition has numbers multiplying values); k is the number of the outer
substitution T_t and is turned into I4 at the end. Then nabla F = 0 and H F = t (n+3) F are tested.
Also: the level-one Gram signature of clause (v) from its stated formula, with my own h0.
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r1_e1_recompute as B
GA = B.GA

class R:
    """sum over (pj, pk, d) of coefficient; pj,pk in {0,1}; d in {-1 (value), 0..3 (eps_d)}"""
    __slots__ = ('c',)
    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v != 0}
    @staticmethod
    def num(x): return R({(0, 0, -1): Fr(x)})
    def __add__(self, o):
        o = o if isinstance(o, R) else R.num(o)
        d = dict(self.c)
        for k, v in o.c.items(): d[k] = d.get(k, 0) + v
        return R(d)
    __radd__ = __add__
    def __neg__(self): return R({k: -v for k, v in self.c.items()})
    def __sub__(self, o): return self + (-(o if isinstance(o, R) else R.num(o)))
    def __mul__(self, o):
        if not isinstance(o, R): o = R.num(o)
        d = {}
        for (a1, b1, d1), v1 in self.c.items():
            for (a2, b2, d2), v2 in o.c.items():
                if d1 >= 0 and d2 >= 0: continue
                s = 1
                a = a1 + a2; b = b1 + b2
                if a == 2: a = 0; s = -s
                if b == 2: b = 0; s = -s
                dd = d1 if d1 >= 0 else d2
                k = (a, b, dd); d[k] = d.get(k, 0) + s * v1 * v2
        return R(d)
    __rmul__ = __mul__
    def __ne__(self, o): return bool((self - o).c) if isinstance(o, R) else bool((self - R.num(o)).c)
    def __eq__(self, o): return not self.__ne__(o)
    def inv(self):
        # only needed for elements free of j (Q[k] + eps): (u + e)^{-1} = u^{-1} - u^{-2} e
        assert all(a == 0 for (a, b, d) in self.c), 'inverse with j not needed'
        re = self.c.get((0, 0, -1), Fr(0)); im = self.c.get((0, 1, -1), Fr(0))
        n = re * re + im * im
        uinv = R({(0, 0, -1): re / n, (0, 1, -1): -im / n})
        eps = R({k: v for k, v in self.c.items() if k[2] >= 0})
        return uinv - uinv * uinv * eps
    def part(self, pj=None, pk=None, d=None):
        return R({(a if pj is None else 0, b if pk is None else 0, dd if d is None else -1): v
                  for (a, b, dd), v in self.c.items()
                  if (pj is None or a == pj) and (pk is None or b == pk) and (d is None or dd == d)})

def gmR(X, Y):
    out = {}
    for b1, c1 in X.items():
        for b2, c2 in Y.items():
            s, b = GA.blade_mul(b1, b2, B.SQ)
            if s != 0:
                out[b] = out.get(b, R()) + c1 * c2 * s
    return {b: c for b, c in out.items() if c != 0}
def addR(*Xs):
    out = {}
    for X in Xs:
        for b, c in X.items(): out[b] = out.get(b, R()) + c
    return {b: c for b, c in out.items() if c != 0}
def scalR(r, X): return {b: r * c for b, c in X.items() if r * c != 0}
def liftR(X): return {b: R.num(c) for b, c in X.items()}
I4R = liftR(B.I4)
def realify(X, which):
    """replace the unit j (which=0) or k (which=1) by left multiplication with I4."""
    p0 = {b: c.part(pj=0) if which == 0 else c.part(pk=0) for b, c in X.items()}
    p1 = {b: c.part(pj=1) if which == 0 else c.part(pk=1) for b, c in X.items()}
    p0 = {b: c for b, c in p0.items() if c != 0}; p1 = {b: c for b, c in p1.items() if c != 0}
    return addR(p0, gmR(I4R, p1))
def apply_linR(vals, C):
    out = {}
    for i, b in enumerate(B.BIV):
        if b in C: out = addR(out, scalR(C[b], liftR(vals[i])))
    return out
def apply_mapR(Fvals, C):
    """Fvals: list of 6 R-valued bivectors (images of basis bivectors); C: R-valued bivector."""
    out = {}
    for i, b in enumerate(B.BIV):
        if b in C: out = addR(out, scalR(C[b], Fvals[i]))
    return out

ETA = B.ETA
def coords(xr, s):
    """coordinates of x - s k e0 with infinitesimals: x^mu = xr^mu + eps_mu."""
    X = [R({(0, 0, -1): Fr(xr[m]), (0, 0, m): Fr(1)}) for m in range(4)]
    X[0] = X[0] - R({(0, 1, -1): Fr(s)})  # T_t, t = s I4 -> substitute x^0 -> x^0 - s k
    return X
def vecR(X): return {(m,): X[m] for m in range(4) if X[m] != 0}
def QR(X): return sum((X[m] * X[m] * ETA[m] for m in range(4)), R())

def level0_field(W0vals, xr, s):
    X = coords(xr, s); xv = vecR(X); Q = QR(X); Qi5 = Q.inv()
    Qi5 = Qi5 * Qi5 * Qi5 * Qi5 * Qi5
    out = []
    for C in B.BB:
        xCx = gmR(gmR(xv, liftR(C)), xv)
        val = gmR(gmR(xv, apply_linR(W0vals, xCx)), xv)
        out.append(realify(scalR(Qi5, val), 1))
    return out

def level1_field(a, W0vals, xr, s):
    """p = K_a W0 (a degree-1 solution); C_t p = T_t K_2 T_{-t/2} p."""
    X = coords(xr, s); xv = vecR(X); Q = QR(X); Qi = Q.inv()
    Qi5 = Qi * Qi * Qi * Qi * Qi
    # y = coordinates of x^{-1} shifted: p(y) with y^0 -> y^0 + s j / 2  (T_{-t/2}: x^0 -> x^0 - (-t/2))
    Y = [X[m] * Qi for m in range(4)]
    Y[0] = Y[0] + R({(1, 0, -1): Fr(s, 2)})
    ay = sum((Y[m] * a[m] * ETA[m] for m in range(4)), R())
    yv = vecR(Y)
    ywa = {b: c for b, c in gmR(yv, liftR(B.vec(a))).items() if len(b) == 2}
    # p(y)(C') = 6 (a.y) W0(C') - 2 [ (y^a) x W0(C') - W0((y^a) x C') ]
    def crossR(A, Bm): return {b: c * Fr(1, 2) for b, c in addR(gmR(A, Bm), scalR(R.num(-1), gmR(Bm, A))).items()}
    pvals = []
    for C in B.BB:
        W0C = liftR(W0vals[B.BB.index(C)])
        t1 = scalR(ay * 6, W0C)
        t2 = crossR(ywa, W0C)
        t3 = apply_linR(W0vals, {}) if False else apply_mapR([liftR(v) for v in W0vals], crossR(ywa, liftR(C)))
        val = addR(t1, scalR(R.num(-2), t2), scalR(R.num(2), t3))
        pvals.append(realify(val, 0))
    out = []
    for C in B.BB:
        xCx = gmR(gmR(xv, liftR(C)), xv)
        val = gmR(gmR(xv, apply_mapR(pvals, xCx)), xv)
        out.append(realify(scalR(Qi5, val), 1))
    return out

def d_part(F, m): return [{b: c.part(d=m) for b, c in v.items() if c.part(d=m) != 0} for v in F]
def v_part(F): return [{b: c.part(d=-1) for b, c in v.items() if c.part(d=-1) != 0} for v in F]
def to_fr(X):
    out = {}
    for b, c in X.items():
        assert set(c.c) <= {(0, 0, -1)}, c.c
        out[b] = c.c.get((0, 0, -1), Fr(0))
    return {b: v for b, v in out.items() if v != 0}

def tests(F, xr, s, energy):
    V = [to_fr(v) for v in v_part(F)]
    Dm = [[to_fr(v) for v in d_part(F, m)] for m in range(4)]
    # nabla F(C) = sum e^mu d_mu F(C)
    nab = [GA.add(*[B.gm(GA.scal(ETA[m], B.E[m]), Dm[m][ci]) for m in range(4)]) for ci in range(6)]
    solves = all(n == {} for n in nab)
    # H = (P0 - K0)/2 ; P0 = -d0 ; K0 = -Q d0 + 2 x0 (x.grad + 3) - 2 rho(x ^ e0)
    Qr = sum(ETA[m] * xr[m] * xr[m] for m in range(4))
    xgradF = [GA.add(*[GA.scal(xr[m], Dm[m][ci]) for m in range(4)]) for ci in range(6)]
    xw = B.wedge(xr, [1, 0, 0, 0])
    rhoF = [GA.sub(B.cross(xw, V[ci]), B.apply_lin(V, B.cross(xw, B.BB[ci]))) for ci in range(6)]
    HF = []
    for ci in range(6):
        P0 = GA.scal(-1, Dm[0][ci])
        K0 = GA.add(GA.scal(-Qr, Dm[0][ci]), GA.scal(2 * xr[0], GA.add(xgradF[ci], GA.scal(3, V[ci]))), GA.scal(-2, rhoF[ci]))
        HF.append(GA.scal(Fr(1, 2), GA.sub(P0, K0)))
    eig = all(GA.eq(HF[ci], GA.scal(s * energy, B.gm(B.I4, V[ci]))) for ci in range(6))
    eig_wrong = all(GA.eq(HF[ci], GA.scal(-s * energy, B.gm(B.I4, V[ci]))) for ci in range(6))
    nonzero = any(v != {} for v in V)
    return solves, eig, eig_wrong, nonzero

def gram_signature():
    """clause (v): real part of -(1/4) conj h0(v, [P_a, K_bbar] w) on the 40 generators (a, v), c = 1."""
    basis = B.shW_basis()
    frame = [[1 if i == m else 0 for i in range(4)] for m in range(4)]
    def h0(Vv, Wv):
        # sum_ij conj(hp(sig_i, V(sig_j))) hp(sig_i, W(sig_j)); values on sig_j: sig_j = e_j e0 = -(basis (0,j))
        tot = {}
        for j in range(3):
            Vs = B.apply_lin(Vv, B.SIG[j]); Ws = B.apply_lin(Wv, B.SIG[j])
            for i in range(3):
                a = B.hp(B.SIG[i], Vs); b = B.hp(B.SIG[i], Ws)
                abar = {k: (v if len(k) == 0 else -v) for k, v in a.items()}
                tot = GA.add(tot, B.gm(abar, b))
        return tot
    def bar(a): return [a[0], -a[1], -a[2], -a[3]]
    def PK(a, b, Wv):
        bb = bar(b)
        Bv = B.wedge(bb, a)
        rho = [GA.sub(B.cross(Bv, Wv[ci]), B.apply_lin(Wv, B.cross(Bv, B.BB[ci]))) for ci in range(6)]
        return [GA.add(GA.scal(-6 * B.vdot(a, bb), Wv[ci]), GA.scal(-2, rho[ci])) for ci in range(6)]
    gens = [(a, v) for a in frame for v in basis]
    G = []
    for (a, v) in gens:
        row = []
        for (b, w) in gens:
            val = h0(v, PK(a, b, w))
            # <C K v, C K w> = -(1/4) <C v, C P_a K_bbar w> = -(1/4) c conj h0(v, P_a K_bbar w); real part
            row.append(Fr(-1, 4) * val.get((), Fr(0)))
        G.append(row)
    sym = all(G[i][j] == G[j][i] for i in range(40) for j in range(40))
    return sym, GA.congruence_signature(G)

if __name__ == '__main__':
    basis = B.shW_basis()
    ok = True
    for xr in ([Fr(1, 2), Fr(1, 3), Fr(-2, 5), Fr(3, 7)], [Fr(0), Fr(1), Fr(2), Fr(-1)]):
        for s in (1, -1):
            F = level0_field(basis[3], xr, s)
            r = tests(F, xr, s, 3)
            print('level 0, x =', [str(c) for c in xr], 't = %+d I4:' % s, 'solves, H = t*3, H = -t*3, nonzero:', r)
            ok &= r[0] and r[1] and not r[2] and r[3]
            F = level1_field([0, 1, 2, 0], basis[6], xr, s)
            r = tests(F, xr, s, 4)
            print('level 1, x =', [str(c) for c in xr], 't = %+d I4:' % s, 'solves, H = t*4, H = -t*4, nonzero:', r)
            ok &= r[0] and r[1] and not r[2] and r[3]
    sym, sg = gram_signature()
    print('level-one Gram (c = 1): symmetric', sym, 'signature', sg)
    print('ALL OK' if ok else 'SOMETHING FAILED')
