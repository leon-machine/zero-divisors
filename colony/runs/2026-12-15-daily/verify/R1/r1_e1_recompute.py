#!/usr/bin/env python3
"""R1 own recomputation for E1 (conformal action on the free first-order curvature).

Own route: polynomial fields as dicts, shW built from complex-symmetric trace-free 3x3
matrices in the sigma basis (complex = span{1, I4} inside Cl(1,3)); tube-point fields
evaluated at a rational point with coordinates in a commutative ring Q[j,k] + first-order
infinitesimals (j: inner unit of T_{-t/2}, k: outer unit of T_t; each turned into left
multiplication by I4 at the stage where the definition places it). Exact (Fractions).
"""
import sys, os
from fractions import Fraction as Fr
from itertools import product
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../lib'))
import GA

SQ = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
I4 = GA.mul(GA.mul(E[0], E[1], SQ), GA.mul(E[2], E[3], SQ), SQ)
ETA = [1, -1, -1, -1]
def gm(a, b): return GA.mul(a, b, SQ)
def cross(A, B): return GA.scal(Fr(1, 2), GA.sub(gm(A, B), gm(B, A)))
def grade(X, g): return {b: c for b, c in X.items() if len(b) == g}
def vec(a): return GA.add(*[GA.scal(a[m], E[m]) for m in range(4) if a[m] != 0]) if any(a) else {}
def vdot(a, b): return sum(ETA[m] * a[m] * b[m] for m in range(4))
def wedge(a, b): return grade(gm(vec(a), vec(b)), 2)

SIG = [gm(E[j], E[0]) for j in (1, 2, 3)]
def hp(A, B):
    P = gm(A, B); return GA.add(grade(P, 0), grade(P, 4))
BIV = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BB = [{b: Fr(1)} for b in BIV]

# ---------- shW: W(C) = sum_j hp(sig_j, C) * sum_i M_ij sig_i, M complex symmetric trace-free
def make_W(M):  # M[i][j] = (re, im)
    cols = []
    for j in range(3):
        col = {}
        for i in range(3):
            re, im = M[i][j]
            col = GA.add(col, GA.scal(re, SIG[i]), GA.scal(im, gm(I4, SIG[i])))
        cols.append(col)
    def W(C):
        out = {}
        for j in range(3):
            out = GA.add(out, gm(hp(SIG[j], C), cols[j]))
        return out
    return [W(C) for C in BB]  # values on the 6 basis bivectors

def shW_basis():
    mats = []
    sym = [((0, 0), (1, 1), -1), ((0, 0), (2, 2), -1), ((0, 1), (1, 0), 1), ((0, 2), (2, 0), 1), ((1, 2), (2, 1), 1)]
    for (p, q, s) in sym:
        for part in (0, 1):
            M = [[(Fr(0), Fr(0))] * 3 for _ in range(3)]
            def setv(ij, v):
                t = [Fr(0), Fr(0)]; t[part] = Fr(v); M[ij[0]][ij[1]] = tuple(t)
            setv(p, 1); setv(q, s)
            mats.append(make_W(M))
    return mats

def apply_lin(vals, C):
    """vals: images of the 6 basis bivectors (real-linear map); C a bivector with Fraction coefficients."""
    out = {}
    for i, b in enumerate(BIV):
        if b in C: out = GA.add(out, GA.scal(C[b], vals[i]))
    return out

# ---------- polynomial fields: dict (Cidx, blade, mono) -> Fr
def padd(*Fs):
    out = {}
    for F in Fs:
        for k, v in F.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}
def pscal(c, F): return {k: c * v for k, v in F.items() if c * v != 0}
def const_field(vals): return padd({(ci, b, (0, 0, 0, 0)): c for ci in range(6) for b, c in vals[ci].items()})
def dmu(F, m):
    out = {}
    for (ci, b, mo), v in F.items():
        if mo[m]:
            mo2 = list(mo); mo2[m] -= 1
            k = (ci, b, tuple(mo2)); out[k] = out.get(k, 0) + v * mo[m]
    return {k: v for k, v in out.items() if v != 0}
def xmul(F, m, c=1):
    out = {}
    for (ci, b, mo), v in F.items():
        mo2 = list(mo); mo2[m] += 1
        k = (ci, b, tuple(mo2)); out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v != 0}
def adir(F, a): return padd(*[pscal(Fr(a[m]), dmu(F, m)) for m in range(4) if a[m]])  # a^mu d_mu = a . grad
def xgrad(F): return padd(*[xmul(dmu(F, m), m) for m in range(4)])
def adotx(F, a): return padd(*[xmul(F, m, ETA[m] * a[m]) for m in range(4) if a[m]])
def Qx(F): return padd(*[xmul(xmul(F, m), m, ETA[m]) for m in range(4)])
def leftmul_val(F, A, side):
    """value map C -> A x F(C) (side='val') or F(C) -> F(A x C) (side='arg'), A constant bivector."""
    out = {}
    if side == 'val':
        for (ci, b, mo), v in F.items():
            for b2, c2 in cross(A, {b: Fr(1)}).items():
                k = (ci, b2, mo); out[k] = out.get(k, 0) + v * c2
    else:
        for ci in range(6):
            AC = cross(A, BB[ci])
            for (cj, b, mo), v in F.items():
                if BIV[cj] in AC:
                    k = (ci, b, mo); out[k] = out.get(k, 0) + v * AC[BIV[cj]]
    return {k: v for k, v in out.items() if v != 0}
def rho_const(Bv, F): return padd(leftmul_val(F, Bv, 'val'), pscal(-1, leftmul_val(F, Bv, 'arg')))
def rho_xwedge(F, a):
    # rho(x ^ a) F = sum_mu x^mu rho(e_mu ^ a) F
    out = {}
    for m in range(4):
        em = [0] * 4; em[m] = 1
        out = padd(out, xmul(rho_const(wedge(em, a), F), m))
    return out
def P(a, F): return pscal(-1, adir(F, a))
def D(F, w=3): return padd(xgrad(F), pscal(w, F))
def K(a, F, w=3):
    return padd(pscal(-1, Qx(adir(F, a))), pscal(2, adotx(D(F, w), a)), pscal(-2, rho_xwedge(F, a)))
def Mrot(Bv, F):
    # M_B = -rho(B) + (B . x) . grad ; (B . x) = sum_mu x^mu (B . e_mu)
    out = pscal(-1, rho_const(Bv, F))
    for m in range(4):
        em = [0] * 4; em[m] = 1
        Bx = grade(gm(Bv, E[m]), 1)  # B . e_m for a bivector B is the grade-1 part of B e_m
        bvec = [Bx.get((n,), Fr(0)) for n in range(4)]
        out = padd(out, xmul(adir(F, bvec), m))
    return out
def grad_field(F):
    """nabla F(C) = sum_mu e^mu d_mu F(C) as dict (ci, blade, mono)."""
    out = {}
    for m in range(4):
        Fm = dmu(F, m)
        for (ci, b, mo), v in Fm.items():
            prod = gm(GA.scal(ETA[m], E[m]), {b: Fr(1)})
            for b2, c2 in prod.items():
                k = (ci, b2, mo); out[k] = out.get(k, 0) + v * c2
    return {k: v for k, v in out.items() if v != 0}

def rank(fields):
    keys = sorted({k for F in fields for k in F})
    idx = {k: i for i, k in enumerate(keys)}
    rows = [[F.get(k, Fr(0)) for k in keys] for F in fields]
    return GA.rank_of_vectors(rows) if rows else 0

def dim_solutions(n, basis10):
    # dimension of degree-n polynomial solutions with values in shW: unknowns monomial x basis10
    monos = [mo for mo in product(range(n + 1), repeat=4) if sum(mo) == n]
    gens = []
    for mo in monos:
        for Wv in basis10:
            F = {}
            for ci in range(6):
                for b, c in Wv[ci].items(): F[(ci, b, mo)] = c
            gens.append(F)
    # kernel dimension of grad on the span = #gens - rank(images)  (gens are independent)
    imgs = [grad_field(F) for F in gens]
    return len(gens) - rank(imgs)

def main():
    ok = True
    basis = shW_basis()
    cf = [const_field(v) for v in basis]
    print('rank of shW basis (real):', rank(cf))
    frame = [[1 if i == m else 0 for i in range(4)] for m in range(4)]
    # degree-1 fields K_a v
    L1 = [K(a, F) for a in frame for F in cf]
    sol1 = all(grad_field(F) == {} for F in L1)
    r1 = rank(L1)
    d1 = dim_solutions(1, basis)
    print('K_a v solve (F):', sol1, ' rank K(Pol0) =', r1, ' dim Pol1 by elimination =', d1)
    # pick an independent subset of L1
    basisL1 = []
    for F in L1:
        if rank(basisL1 + [F]) > len(basisL1): basisL1.append(F)
    L2 = [K(a, F) for a in frame for F in basisL1]
    sol2 = all(grad_field(F) == {} for F in L2)
    r2 = rank(L2)
    d2 = dim_solutions(2, basis)
    print('K_a p solve (F):', sol2, ' rank K(Pol1) =', r2, ' dim Pol2 by elimination =', d2)
    ok &= sol1 and sol2 and (r1, d1, r2, d2) == (24, 24, 42, 42)
    # [K_a, P_b] = 2 (a.b) D - 2 M_{a^b} on an own degree-2 solution p = K_{e0+e2} K_{e1} W
    a = [1, 0, 2, 0]; b = [0, 1, 0, -3]; c = [1, 1, 0, 0]
    p = K(c, K([0, 1, 0, 0], cf[3]))
    p = padd(p, K([0, 0, 1, 1], cf[6]))
    assert grad_field(p) == {}
    lhs = padd(K(a, P(b, p)), pscal(-1, P(b, K(a, p))))
    rhs = padd(pscal(2 * vdot(a, b), D(p)), pscal(-2, Mrot(wedge(a, b), p)))
    alt = padd(pscal(2 * vdot(a, b), D(p)), pscal(+2, Mrot(wedge(a, b), p)))
    print('[K_a,P_b] p == 2(a.b)Dp - 2 M_{a^b} p :', lhs == rhs, ' (opposite sign of M term holds:', lhs == alt, ')')
    ok &= lhs == rhs and lhs != alt
    # [D,K_a] = K_a and [K_a,K_b]=0 on p
    ok &= padd(D(K(a, p)), pscal(-1, K(a, D(p)))) == K(a, p)
    ok &= padd(K(a, K(b, p)), pscal(-1, K(b, K(a, p)))) == {}
    print('[D,K_a]=K_a and [K_a,K_b]=0 on p:', ok)
    return ok

if __name__ == '__main__':
    r = main()
    print('ALL OK' if r else 'SOMETHING FAILED')
