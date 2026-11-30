"""Closure of the constraints at the first nontrivial order: the linear system for the ansatz (LOC2).

Units g = 1 (coupling of the energy density in C_0 = R_lin + W - (E + ...)), gamma = 1 (so every unknown
coefficient of a term containing h or pi beyond the first-order ones is gamma * coefficient).
"""
import sys
from fractions import Fraction as F
from closure import (Poly, ZERO, ONE, P, Q, K, dot, key, build, d_quad, grad_R, grad_D, bracket_quad_lin,
                     lf_add, lf_scal, nullspace)

H, PI = "h", "pi"
W_PAT = [
    ("k1 pi_ij pi_ij", ((PI, "ij", ""), (PI, "ij", ""), None)),
    ("k2 pi pi", ((PI, None, ""), (PI, None, ""), None)),
    ("x1 pi_ij h_ij", ((PI, "ij", ""), (H, "ij", ""), None)),
    ("x2 pi h", ((PI, None, ""), (H, None, ""), None)),
    ("x3 pi_ij e_ikl d_k h_lj", ((PI, "ij", ""), (H, "lj", "k"), "ikl")),
    ("x4 d_k pi_ij e_ikl h_lj", ((PI, "ij", "k"), (H, "lj", ""), "ikl")),
    ("m1 h_ij h_ij", ((H, "ij", ""), (H, "ij", ""), None)),
    ("m2 h h", ((H, None, ""), (H, None, ""), None)),
    ("m3 h_ij e_ikl d_k h_lj", ((H, "ij", ""), (H, "lj", "k"), "ikl")),
    ("u1 d_k h_ij d_k h_ij", ((H, "ij", "k"), (H, "ij", "k"), None)),
    ("u2 d_k h_ij d_i h_kj", ((H, "ij", "k"), (H, "kj", "i"), None)),
    ("u3 d_i h_ij d_k h_kj", ((H, "ij", "i"), (H, "kj", "k"), None)),
    ("u4 d_i h_ij d_j h", ((H, "ij", "i"), (H, None, "j"), None)),
    ("u5 d_k h d_k h", ((H, None, "k"), (H, None, "k"), None)),
    ("w1 h_ij lap h_ij", ((H, "ij", ""), (H, "ij", "kk"), None)),
    ("w2 h_ij d_i d_k h_kj", ((H, "ij", ""), (H, "kj", "ik"), None)),
    ("w3 h_ij d_i d_j h", ((H, "ij", ""), (H, None, "ij"), None)),
    ("w4 h d_i d_j h_ij", ((H, None, ""), (H, "ij", "ij"), None)),
    ("w5 h lap h", ((H, None, ""), (H, None, "kk"), None)),
]
V_PAT = [
    ("v1 pi_jk d_a h_jk", ((PI, "jk", ""), (H, "jk", "a"), None)),
    ("v2 pi_jk d_j h_ka", ((PI, "jk", ""), (H, "ka", "j"), None)),
    ("v3 pi_aj d_k h_jk", ((PI, "aj", ""), (H, "jk", "k"), None)),
    ("v4 pi_aj d_j h", ((PI, "aj", ""), (H, None, "j"), None)),
    ("v5 pi d_a h", ((PI, None, ""), (H, None, "a"), None)),
    ("v6 pi d_j h_aj", ((PI, None, ""), (H, "aj", "j"), None)),
    ("y1 h_jk d_a pi_jk", ((H, "jk", ""), (PI, "jk", "a"), None)),
    ("y2 h_jk d_j pi_ka", ((H, "jk", ""), (PI, "ka", "j"), None)),
    ("y3 h_aj d_k pi_jk", ((H, "aj", ""), (PI, "jk", "k"), None)),
    ("y4 h_aj d_j pi", ((H, "aj", ""), (PI, None, "j"), None)),
    ("y5 h d_a pi", ((H, None, ""), (PI, None, "a"), None)),
    ("y6 h d_j pi_aj", ((H, None, ""), (PI, "aj", "j"), None)),
    ("z1 e_ajk pi_jl h_lk", ((PI, "jl", ""), (H, "lk", ""), "ajk")),
]
EXTRA = ["c1 h_ij S_ij", "c2 h S_kk", "c3 h E", "d1 h_ij P_j", "d2 h P_i", "alpha", "beta", "a", "b",
         "ca", "cb", "cc"]
NAMES = [n for n, _ in W_PAT] + [n for n, _ in V_PAT] + EXTRA
IDX = {n.split()[0]: i for i, n in enumerate(NAMES)}
NW, NVV = len(W_PAT), len(V_PAT)

W_T = [build(p) for _, p in W_PAT]
V_T = [[build(p, {"a": a}) for _, p in V_PAT] for a in range(3)]


def neg(lf):
    return lf_scal(-1, lf)


def add_eq(rows, contribs):
    """contribs: list of (unknown index, linear functional).  Sum over unknowns x_u * lf_u = 0, as polynomial
    identities per field component."""
    acc = {}
    for u, lf in contribs:
        for comp, pol in lf.items():
            for mon, c in pol.d.items():
                acc.setdefault((comp, mon), {})
                acc[(comp, mon)][u] = acc[(comp, mon)].get(u, 0) + c
    for row in acc.values():
        row = {u: c for u, c in row.items() if c != 0}
        if row:
            rows.append(row)


def lf_D(w):
    """(2 d_j pi_ij)[w], w_i Polys (coefficient of the test product): on pi_ij: 2 w_i K_j."""
    out = {}
    for i in range(3):
        for j in range(3):
            kk = key(PI, i, j)
            out[kk] = out.get(kk, ZERO) + w[i] * K[j] * 2
    return {k: v for k, v in out.items() if not v.is_zero()}


def lf_R(f):
    out = {}
    KK = dot(K, K)
    for i in range(3):
        for j in range(3):
            kk = key(H, i, j)
            out[kk] = out.get(kk, ZERO) + f * (K[i] * K[j] - (KK if i == j else ZERO))
    return {k: v for k, v in out.items() if not v.is_zero()}


def system(include=None):
    rows = []
    # ---- {C_0[N], C_0[M]} = alpha C_i[N dM - M dN], gravitational part (the matter part is alpha*beta = -1)
    contribs = []
    gRp, gRq = grad_R(P), grad_R(Q)
    for n in range(NW):
        lf = lf_add(neg(bracket_quad_lin(W_T[n], gRp, P)), bracket_quad_lin(W_T[n], gRq, Q))
        contribs.append((n, lf))
    v = [Q[i] - P[i] for i in range(3)]
    contribs.append((IDX["alpha"], neg(lf_D(v))))
    add_eq(rows, contribs)
    # ---- {C_0[N], C_a[xi]} = C_0[a xi.dN + b N div xi]
    for a in range(3):
        contribs = []
        gD = grad_D(Q, a)
        for n in range(NVV):
            contribs.append((NW + n, neg(bracket_quad_lin(V_T[a][n], gRp, P))))
        for n in range(NW):
            contribs.append((n, bracket_quad_lin(W_T[n], gD, Q)))
        # beta {E[N], P[xi]} = beta(-E[xi.dN] + S_ij[N d_i xi_j])
        lf = {("E",): -P[a]}
        for i in range(3):
            kk = key("S", i, a)
            lf[kk] = lf.get(kk, ZERO) + Q[i]
        contribs.append((IDX["beta"], lf))
        # -{c hT[N], D_a[xi]}: dh_ij = -(q_j d_ia + q_i d_ja)
        lf = {}
        for i in range(3):
            for j in range(3):
                dh = ZERO
                if i == a:
                    dh = dh - Q[j]
                if j == a:
                    dh = dh - Q[i]
                kk = key("S", i, j)
                lf[kk] = lf.get(kk, ZERO) + dh
        contribs.append((IDX["c1"], neg(lf)))
        lf = {}
        for k in range(3):
            lf[key("S", k, k)] = Q[a] * (-2)
        contribs.append((IDX["c2"], neg(lf)))
        contribs.append((IDX["c3"], neg({("E",): Q[a] * (-2)})))
        # rhs
        contribs.append((IDX["a"], neg(lf_add(lf_R(P[a]), {("E",): -P[a]}))))
        contribs.append((IDX["b"], neg(lf_add(lf_R(Q[a]), {("E",): -Q[a]}))))
        add_eq(rows, contribs)
    # ---- {C_a[xi], C_b[eta]} = C_k[w]; matter part divided by beta
    for a in range(3):
        for b in range(3):
            contribs = []
            gDp, gDq = grad_D(P, a), grad_D(Q, b)
            for n in range(NVV):
                lf = lf_add(neg(bracket_quad_lin(V_T[b][n], gDp, P)), bracket_quad_lin(V_T[a][n], gDq, Q))
                contribs.append((NW + n, lf))
            wa = [(Q[a] if k == b else ZERO) - (P[b] if k == a else ZERO) for k in range(3)]
            wb = [(Q[k] - P[k]) if a == b else ZERO for k in range(3)]
            wc = [(Q[b] if k == a else ZERO) - (P[a] if k == b else ZERO) for k in range(3)]
            for nm, w in (("ca", wa), ("cb", wb), ("cc", wc)):
                contribs.append((IDX[nm], neg(lf_D(w))))
            add_eq(rows, contribs)
            # matter part / beta:  beta [xi,eta] - ({D_a, d hP[eta]} + {d hP[xi], D_b}) = -w
            contribs = []
            contribs.append((IDX["beta"], {("P", k): wa[k] for k in range(3) if not wa[k].is_zero()}))
            # {d hP[xi], D_b[eta]}: d1: on P_j: dh_aj = -(q_j d_ab + q_a d_jb); d2: on P_a: -2 q_b
            lf1 = {}
            for j in range(3):
                dh = ZERO
                if a == b:
                    dh = dh - Q[j]
                if j == b:
                    dh = dh - Q[a]
                if not dh.is_zero():
                    lf1[("P", j)] = dh
            lf2 = {("P", a): Q[b] * (-2)}
            # {D_a[xi], d hP[eta]} = -{d hP[eta], D_a[xi]}: d1: on P_j: -(p_j d_ba + p_b d_ja); d2: on P_b: -2p_a
            lf1b = {}
            for j in range(3):
                dh = ZERO
                if a == b:
                    dh = dh - P[j]
                if j == a:
                    dh = dh - P[b]
                if not dh.is_zero():
                    lf1b[("P", j)] = dh
            lf2b = {("P", b): P[a] * (-2)}
            contribs.append((IDX["d1"], neg(lf_add(lf1, neg(lf1b)))))
            contribs.append((IDX["d2"], neg(lf_add(lf2, neg(lf2b)))))
            for nm, w in (("ca", wa), ("cb", wb), ("cc", wc)):
                contribs.append((IDX[nm], {("P", k): w[k] for k in range(3) if not w[k].is_zero()}))
            add_eq(rows, contribs)
    return rows


if __name__ == "__main__":
    rows = system()
    basis, piv = nullspace(rows, len(NAMES))
    print("unknowns", len(NAMES), "equations", len(rows), "rank", len(piv), "null dim", len(basis))
    for v in basis:
        print("--")
        for n, c in zip(NAMES, v):
            if c != 0:
                print("   %-28s %s" % (n, c))
