"""Referee E, independent recomputation for
synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order.

Own route: no polynomial symbols. Every order-one part of a bracket is a local functional linear in one field
(h, pi, E, P, S) and bilinear in two test functions; I evaluate it on plane waves N = e^{p.x}, M (or xi) = e^{q.x}
with random rational momenta p, q and random rational amplitudes xi0, eta0, the field component carrying
e^{k.x}, k = -p - q, and read off each field component. Rows over enough samples give the rank of the symbol
system (exactly: a polynomial identity fails at a random rational point unless it holds, and rank saturates).
Units g = gamma = 1. Equations as in the entity: (FC) with unknown structure constants; the P-coefficient of
{C0,C0} (alpha beta = -g) set aside; the P-part of {C,C} divided by beta.

Run: python3 closure_E2.py [base|extended|normal]
"""
from fractions import Fraction as F
import random
import sys

R3 = range(3)
rng = random.Random(20261130)


def rq():
    return F(rng.randint(-9, 9), rng.randint(1, 5))


def eps(i, j, k):
    return ((i - j) * (j - k) * (k - i)) // 2


def dot(a, b):
    return sum(a[i] * b[i] for i in R3)


def tr(A):
    return sum(A[i][i] for i in R3)


def frob(A, B):
    return sum(A[i][j] * B[i][j] for i in R3 for j in R3)


def symbasis():
    out = []
    for i in R3:
        for j in range(i, 3):
            M = [[F(0)] * 3 for _ in R3]
            M[i][j] = F(1)
            M[j][i] = F(1)
            out.append(M)
    return out


SB = symbasis()

# ---------------------------------------------------------------- quadratic densities: f(A, kA, B, kB)
# first slot type, second slot type, function. W scalars, V vector (index a).
W = {
 "pp": ("pi", "pi", lambda A, ka, B, kb: frob(A, B)),
 "trp2": ("pi", "pi", lambda A, ka, B, kb: tr(A) * tr(B)),
 "ph": ("pi", "h", lambda A, ka, B, kb: frob(A, B)),
 "trp_tau": ("pi", "h", lambda A, ka, B, kb: tr(A) * tr(B)),
 "p_eps_dh": ("pi", "h", lambda A, ka, B, kb: sum(A[i][j] * eps(i, k, l) * kb[k] * B[l][j]
                                                for i in R3 for j in R3 for k in R3 for l in R3)),
 "dp_eps_h": ("pi", "h", lambda A, ka, B, kb: sum(ka[k] * A[i][j] * eps(i, k, l) * B[l][j]
                                                for i in R3 for j in R3 for k in R3 for l in R3)),
 "hh": ("h", "h", lambda A, ka, B, kb: frob(A, B)),
 "tau2": ("h", "h", lambda A, ka, B, kb: tr(A) * tr(B)),
 "h_eps_dh": ("h", "h", lambda A, ka, B, kb: sum(A[i][j] * eps(i, k, l) * kb[k] * B[l][j]
                                               for i in R3 for j in R3 for k in R3 for l in R3)),
 "dkh_dkh": ("h", "h", lambda A, ka, B, kb: dot(ka, kb) * frob(A, B)),
 "dkhij_dihkj": ("h", "h", lambda A, ka, B, kb: sum(ka[k] * A[i][j] * kb[i] * B[k][j] for i in R3 for j in R3 for k in R3)),
 "divh_divh": ("h", "h", lambda A, ka, B, kb: sum(ka[i] * A[i][j] * kb[k] * B[k][j] for i in R3 for j in R3 for k in R3)),
 "divh_dtau": ("h", "h", lambda A, ka, B, kb: sum(ka[i] * A[i][j] * kb[j] for i in R3 for j in R3) * tr(B)),
 "dtau_dtau": ("h", "h", lambda A, ka, B, kb: dot(ka, kb) * tr(A) * tr(B)),
 "h_lap_h": ("h", "h", lambda A, ka, B, kb: frob(A, B) * dot(kb, kb)),
 "h_ddh": ("h", "h", lambda A, ka, B, kb: sum(A[i][j] * kb[i] * kb[k] * B[k][j] for i in R3 for j in R3 for k in R3)),
 "h_dd_tau": ("h", "h", lambda A, ka, B, kb: sum(A[i][j] * kb[i] * kb[j] for i in R3 for j in R3) * tr(B)),
 "tau_ddh": ("h", "h", lambda A, ka, B, kb: tr(A) * sum(kb[i] * kb[j] * B[i][j] for i in R3 for j in R3)),
 "tau_lap_tau": ("h", "h", lambda A, ka, B, kb: tr(A) * tr(B) * dot(kb, kb)),
}


def vterm(fn):
    return fn


V = {  # first slot pi (A, ka), second h (B, kb); returns a 3-vector
 "p_dah": lambda A, ka, B, kb: [kb[a] * frob(A, B) for a in R3],
 "p_djh": lambda A, ka, B, kb: [sum(A[j][k] * kb[j] * B[k][a] for j in R3 for k in R3) for a in R3],
 "pa_divh": lambda A, ka, B, kb: [sum(A[a][j] * kb[k] * B[j][k] for j in R3 for k in R3) for a in R3],
 "pa_dtau": lambda A, ka, B, kb: [sum(A[a][j] * kb[j] for j in R3) * tr(B) for a in R3],
 "trp_dtau": lambda A, ka, B, kb: [tr(A) * kb[a] * tr(B) for a in R3],
 "trp_divh": lambda A, ka, B, kb: [tr(A) * sum(kb[j] * B[a][j] for j in R3) for a in R3],
 "dap_h": lambda A, ka, B, kb: [ka[a] * frob(A, B) for a in R3],
 "djp_h": lambda A, ka, B, kb: [sum(A[j][k] * ka[j] * B[k][a] for j in R3 for k in R3) for a in R3],
 "dkpa_h": lambda A, ka, B, kb: [sum(A[a][j] * ka[k] * B[j][k] for j in R3 for k in R3) for a in R3],
 "djpa_tau": lambda A, ka, B, kb: [sum(A[a][j] * ka[j] for j in R3) * tr(B) for a in R3],
 "datrp_tau": lambda A, ka, B, kb: [tr(A) * ka[a] * tr(B) for a in R3],
 "djtrp_h": lambda A, ka, B, kb: [tr(A) * sum(ka[j] * B[a][j] for j in R3) for a in R3],
 "eps_ph": lambda A, ka, B, kb: [sum(eps(a, j, k) * A[j][l] * B[l][k] for j in R3 for k in R3 for l in R3) for a in R3],
}

# extensions (not in the entity's ansatz): parity-odd h-h vector densities with two derivatives
V_HH = {
 "e_h_laph": lambda A, ka, B, kb: [sum(eps(a, b, c) * A[b][d] * B[c][d] for b in R3 for c in R3 for d in R3) * dot(kb, kb) for a in R3],
 "e_dh_dh": lambda A, ka, B, kb: [sum(eps(a, b, c) * ka[k] * A[b][d] * kb[k] * B[c][d] for b in R3 for c in R3 for d in R3 for k in R3) for a in R3],
 "e_h_ddh": lambda A, ka, B, kb: [sum(eps(a, b, c) * A[b][d] * kb[d] * kb[k] * B[c][k] for b in R3 for c in R3 for d in R3 for k in R3) for a in R3],
 "e_dbh_divh": lambda A, ka, B, kb: [sum(eps(a, b, c) * ka[b] * A[c][d] * kb[k] * B[d][k] for b in R3 for c in R3 for d in R3 for k in R3) for a in R3],
}

FIELDS = [("h", i) for i in range(6)] + [("pi", i) for i in range(6)] + [("E", 0)] + [("P", a) for a in R3] + \
         [("S", i) for i in range(6)]
NF = len(FIELDS)


def zero_lf():
    return [F(0)] * NF


def lf_from(fn):
    """fn(field_type, amplitude) -> scalar; returns the linear functional as a row over FIELDS."""
    out = zero_lf()
    for n, (t, i) in enumerate(FIELDS):
        if t in ("h", "pi", "S"):
            out[n] = fn(t, SB[i])
        elif t == "E":
            out[n] = fn(t, F(1))
        else:
            v = [F(0)] * 3
            v[i] = F(1)
            out[n] = fn(t, v)
    return out


def d_quad_scalar(term, delta_t, delta, kd, kphi):
    """derivative of a scalar quadratic density (smeared with a test function) along a field change delta of type
    delta_t with momentum kd: linear functional in the remaining field (momentum kphi)."""
    t1, t2, f = term

    def fn(t, amp):
        s = F(0)
        if t1 == delta_t and t2 == t:
            s += f(delta, kd, amp, kphi)
        if t2 == delta_t and t1 == t:
            s += f(amp, kphi, delta, kd)
        return s
    return lf_from(fn)


def d_quad_vector(f, xi0, delta_t, delta, kd, kphi, t1="pi", t2="h"):
    def fn(t, amp):
        s = F(0)
        if t1 == delta_t and t2 == t:
            s += dot(xi0, f(delta, kd, amp, kphi))
        if t2 == delta_t and t1 == t:
            s += dot(xi0, f(amp, kphi, delta, kd))
        return s
    return lf_from(fn)


def flow_R(p):
    """flow of R[N], N = e^{p.x}: delta pi = -(p_i p_j - delta_ij p^2)."""
    p2 = dot(p, p)
    return "pi", [[-(p[i] * p[j] - (p2 if i == j else 0)) for j in R3] for i in R3]


def flow_D(q, xi0):
    """flow of (D pi)[xi], xi = xi0 e^{q.x}: delta h = -(q_i xi0_j + q_j xi0_i)."""
    return "h", [[-(q[i] * xi0[j] + q[j] * xi0[i]) for j in R3] for i in R3]


def lf_R(f0, r):
    """R[f], f = f0 e^{r.x}: on h amplitude B: f0 (r_i r_j B_ij - r^2 tr B)."""
    return lf_from(lambda t, amp: f0 * (sum(r[i] * r[j] * amp[i][j] for i in R3 for j in R3) - dot(r, r) * tr(amp))
                   if t == "h" else F(0))


def lf_D(w0, r):
    """(D pi)[w], w = w0 e^{r.x}: -2 r_j w0_a A_aj."""
    return lf_from(lambda t, amp: -2 * sum(r[j] * w0[a] * amp[a][j] for a in R3 for j in R3) if t == "pi" else F(0))


def lf_E(f0):
    return lf_from(lambda t, amp: f0 * amp if t == "E" else F(0))


def lf_P(w0):
    return lf_from(lambda t, amp: dot(w0, amp) if t == "P" else F(0))


def lf_S(Th):
    return lf_from(lambda t, amp: frob(Th, amp) if t == "S" else F(0))


def add(*terms):
    out = zero_lf()
    for c, lf in terms:
        for n in range(NF):
            out[n] += c * lf[n]
    return out


# couplings: matter density functions of (h amplitude) -> functional in matter field
def coupling_d_along_h(kind, delta, test0, xi0=None):
    """derivative along delta h of a coupling (h x density) smeared with a scalar test fn (amplitude test0) or a
    vector test field (xi0). Density momentum is fixed by conservation, no derivatives involved."""
    if kind == "c1":   # <h, S>
        return lf_from(lambda t, amp: test0 * frob(delta, amp) if t == "S" else F(0))
    if kind == "c2":   # tau S_kk
        return lf_from(lambda t, amp: test0 * tr(delta) * tr(amp) if t == "S" else F(0))
    if kind == "c3":   # tau E
        return lf_from(lambda t, amp: test0 * tr(delta) * amp if t == "E" else F(0))
    if kind == "d1":   # xi^a h_ab P_b
        return lf_from(lambda t, amp: sum(xi0[a] * delta[a][b] * amp[b] for a in R3 for b in R3) if t == "P" else F(0))
    if kind == "d2":   # xi^a tau P_a
        return lf_from(lambda t, amp: tr(delta) * dot(xi0, amp) if t == "P" else F(0))
    raise KeyError(kind)


# pi-matter couplings (extension): derivative along delta pi
def coupling_d_along_pi(kind, delta, test0, xi0=None):
    if kind == "e1":   # C0: pi_ab S_ab
        return lf_from(lambda t, amp: test0 * frob(delta, amp) if t == "S" else F(0))
    if kind == "e2":   # C0: trpi S_kk
        return lf_from(lambda t, amp: test0 * tr(delta) * tr(amp) if t == "S" else F(0))
    if kind == "e3":   # C0: trpi E
        return lf_from(lambda t, amp: test0 * tr(delta) * amp if t == "E" else F(0))
    if kind == "f1":   # C_a: pi_ab P_b
        return lf_from(lambda t, amp: sum(xi0[a] * delta[a][b] * amp[b] for a in R3 for b in R3) if t == "P" else F(0))
    if kind == "f2":   # C_a: trpi P_a
        return lf_from(lambda t, amp: tr(delta) * dot(xi0, amp) if t == "P" else F(0))
    if kind == "f3":   # C_a: eps_abc pi_bd S_dc
        return lf_from(lambda t, amp: sum(xi0[a] * eps(a, b, c) * delta[b][d] * amp[d][c]
                                          for a in R3 for b in R3 for c in R3 for d in R3) if t == "S" else F(0))
    raise KeyError(kind)


C0_COUPL_H = ["c1", "c2", "c3"]
CA_COUPL_H = ["d1", "d2"]
C0_COUPL_PI = ["e1", "e2", "e3"]
CA_COUPL_PI = ["f1", "f2", "f3"]


def unknowns(extended):
    names = list(W) + list(V) + ["c1", "c2", "c3", "d1", "d2", "beta", "alpha", "a", "b", "ca", "cb", "cc"]
    if extended:
        names += list(V_HH) + C0_COUPL_PI + CA_COUPL_PI
    return names


def residual_rows(u, p, q, xi0, eta0, extended):
    """the three brackets' order-one residuals (LHS - RHS) for coefficient dict u, as functionals; returns list."""
    g = F(1)
    beta = u.get("beta", 0)
    neg = [-x for x in p]
    k_pq = [-(p[i] + q[i]) for i in R3]
    out = []
    # ---------- {C0[N], C0[M]}, N = e^{p.x}, M = e^{q.x}
    tR_q, dR_q = flow_R(q)
    tR_p, dR_p = flow_R(p)
    lhs = zero_lf()
    for name, term in W.items():
        c = u.get(name, 0)
        if c:
            lhs = add((F(1), lhs), (c, d_quad_scalar(term, tR_q, dR_q, q, k_pq)),
                      (-c, d_quad_scalar(term, tR_p, dR_p, p, k_pq)))
    if extended:
        for kind in C0_COUPL_PI:
            c = u.get(kind, 0)
            if c:
                lhs = add((F(1), lhs), (-g * c, coupling_d_along_pi(kind, dR_q, F(1))),
                          (g * c, coupling_d_along_pi(kind, dR_p, F(1))))
    v0 = [q[i] - p[i] for i in R3]
    rhs = add((u.get("alpha", 0), lf_D(v0, [p[i] + q[i] for i in R3])))
    r = add((F(1), lhs), (F(-1), rhs))
    for n, (t, i) in enumerate(FIELDS):
        if t == "P":
            r[n] = F(0)    # alpha beta = -g, set aside
    out.append(r)
    # ---------- {C0[N], C[xi]}, N = e^{p.x}, xi = xi0 e^{q.x}
    tD, dD = flow_D(q, xi0)
    lhs = zero_lf()
    for name, term in W.items():
        c = u.get(name, 0)
        if c:
            lhs = add((F(1), lhs), (c, d_quad_scalar(term, tD, dD, q, k_pq)))
    vt = dict(V)
    if extended:
        vt.update(V_HH)
    for name, f in vt.items():
        c = u.get(name, 0)
        if c:
            t1, t2 = ("h", "h") if name in V_HH else ("pi", "h")
            lhs = add((F(1), lhs), (-c, d_quad_vector(f, xi0, tR_p, dR_p, p, k_pq, t1, t2)))
    # matter: g^2 beta {E[N], P[xi]} = g^2 beta (-E[xi.dN] + S[N d_a xi^b])
    Th = [[q[a] * xi0[b] for b in R3] for a in R3]
    Th = [[(Th[a][b] + Th[b][a]) / 2 for b in R3] for a in R3]
    lhs = add((F(1), lhs), (g * g * beta, lf_E(-dot(xi0, p))), (g * g * beta, lf_S(Th)))
    for kind in C0_COUPL_H:
        c = u.get(kind, 0)
        if c:
            lhs = add((F(1), lhs), (-g * c, coupling_d_along_h(kind, dD, F(1))))
    if extended:
        for kind in CA_COUPL_PI:   # {C0[N], coupl_a[xi]} = - d coupl_a[xi] along flow(R[N])
            c = u.get(kind, 0)
            if c:
                lhs = add((F(1), lhs), (g * c, coupling_d_along_pi(kind, dR_p, None, xi0)))
    f0a, f0b = dot(xi0, p), dot(xi0, q)
    rr = [p[i] + q[i] for i in R3]
    rhs = add((u.get("a", 0) * f0a + u.get("b", 0) * f0b, lf_R(F(1), rr)),
              (-g * (u.get("a", 0) * f0a + u.get("b", 0) * f0b), lf_E(F(1))))
    out.append(add((F(1), lhs), (F(-1), rhs)))
    # ---------- {C[xi], C[eta]}, xi = xi0 e^{p.x}, eta = eta0 e^{q.x}
    tDp, dDp = flow_D(p, xi0)
    tDq, dDq = flow_D(q, eta0)
    lhs = zero_lf()
    for name, f in vt.items():
        c = u.get(name, 0)
        if c:
            t1, t2 = ("h", "h") if name in V_HH else ("pi", "h")
            lhs = add((F(1), lhs), (c, d_quad_vector(f, xi0, tDq, dDq, q, k_pq, t1, t2)),
                      (-c, d_quad_vector(f, eta0, tDp, dDp, p, k_pq, t1, t2)))
    # matter, divided by beta: beta P[[xi, eta]] + (d-couplings without beta)
    br = [dot(xi0, q) * eta0[a] - dot(eta0, p) * xi0[a] for a in R3]
    lhs = add((F(1), lhs), (g * g * beta, lf_P(br)))
    for kind in CA_COUPL_H:
        c = u.get(kind, 0)
        if c:
            lhs = add((F(1), lhs), (-g * c, coupling_d_along_h(kind, dDq, None, xi0)),
                      (g * c, coupling_d_along_h(kind, dDp, None, eta0)))
    ca, cb, cc = u.get("ca", 0), u.get("cb", 0), u.get("cc", 0)
    w0 = [ca * (dot(xi0, q) * eta0[k] - dot(eta0, p) * xi0[k]) + cb * dot(xi0, eta0) * (q[k] - p[k])
          + cc * (xi0[k] * dot(q, eta0) - eta0[k] * dot(p, xi0)) for k in R3]
    # RHS C[w] = D pi[w] - g beta P[w]; the P part divided by beta: -g P[w]
    rhs = add((F(1), lf_D(w0, rr)), (-g, lf_P(w0)))
    out.append(add((F(1), lhs), (F(-1), rhs)))
    return out


def system(names, nsamples, extended):
    samples = [([rq() for _ in R3], [rq() for _ in R3], [rq() for _ in R3], [rq() for _ in R3])
               for _ in range(nsamples)]
    cols = []
    for nm in names:
        col = []
        for (p, q, xi0, eta0) in samples:
            for lf in residual_rows({nm: F(1)}, p, q, xi0, eta0, extended):
                col.extend(lf)
        cols.append(col)
    rows = [[cols[j][i] for j in range(len(names))] for i in range(len(cols[0]))]
    return rows, samples


def rref(rows):
    rows = [list(r) for r in rows if any(r)]
    piv = []
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        pv = rows[rk][c]
        rows[rk] = [x / pv for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                fct = rows[i][c]
                rows[i] = [x - fct * y for x, y in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    return rows[:rk], piv


def nullspace(rows, n):
    R, piv = rref(rows)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [F(0)] * n
        v[f] = F(1)
        for i, c in enumerate(piv):
            v[c] = -R[i][f]
        basis.append(v)
    return basis, piv


def show(v, names):
    return {names[i]: v[i] for i in range(len(names)) if v[i]}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "base"
    ext = mode == "extended"
    names = unknowns(ext)
    rows, _ = system(names, 10 if not ext else 12, ext)
    ns, piv = nullspace(rows, len(names))
    print("unknowns", len(names), "rank", len(piv), "null dimension", len(ns))
    for v in ns:
        print("  ", show(v, names))
