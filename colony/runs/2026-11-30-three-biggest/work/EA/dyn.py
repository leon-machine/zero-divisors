"""The forced potential generates the stored first-order equations: d(int U)/dh_ij = -G_lin[h]_ij with the
lattice theorem's G (continuum): G_ii = 1/2(d_k^2 h_jj + d_j^2 h_kk) - d_j d_k h_jk, etc. = lin. Einstein tensor."""
from fractions import Fraction as F
from closure import *
from solve1 import W_PAT, W_T, NAMES
coef = dict(u1=F(3,4), u2=F(-1,2), u3=F(-1), u4=F(1), u5=F(-1,4), w1=F(1), w2=F(-2), w3=F(1), w4=F(1,2), w5=F(-1,2))
terms = []
for (nm, _), T in zip(W_PAT, W_T):
    k = nm.split()[0]
    if k in coef:
        terms += [(c * coef[k], A, al, B, be) for (c, A, al, B, be) in T]
# lapse constant: q = 0. variation dh = unit e^{p.x} in component (i,j); remaining field momentum K = -p (q=0)
def at_q0(pol):
    return Poly({e: c for e, c in pol.d.items() if e[3:] == (0, 0, 0)})
ok = True
for i in range(3):
    for j in range(i, 3):
        var = [[ZERO] * 3 for _ in range(3)]
        var[i][j] = ONE; var[j][i] = ONE
        if i == j: var[i][j] = ONE
        lf = d_quad(terms, var, None, P)
        lf = {k: at_q0(v) for k, v in lf.items() if not at_q0(v).is_zero()}
        # compare with -<dh, G_lin[h]> : G_lin[h]_ab = R_ab - 1/2 delta R, in momentum K=-p (even): 
        # R_ab = 1/2 (p_k p_a h_bk + p_k p_b h_ak - p^2 h_ab - p_a p_b tr h), R = p_a p_b h_ab - p^2 tr h
        want = {}
        pp = dot(P, P)
        def addw(a, b, c):
            kk = key("h", a, b); want[kk] = want.get(kk, ZERO) + c
        for (a, b) in ([(i, j)] if i == j else [(i, j), (j, i)]):
            for k in range(3):
                addw(b, k, P[k] * P[a] * F(-1, 2)); addw(a, k, P[k] * P[b] * F(-1, 2))
            addw(a, b, pp * F(1, 2))
            for m in range(3):
                addw(m, m, P[a] * P[b] * F(1, 2))
            if a == b:
                for m in range(3):
                    for n in range(3):
                        addw(m, n, P[m] * P[n] * F(1, 2))
                    addw(m, m, pp * F(-1, 2))
        want = {k: v for k, v in want.items() if not v.is_zero()}
        same = set(lf) == set(want) and all((lf[k] - want[k]).is_zero() for k in lf)
        ok = ok and same
        print(i, j, same)
print(ok)
i=j=0
var = [[ZERO] * 3 for _ in range(3)]; var[0][0]=ONE
lf = {k: at_q0(v) for k, v in d_quad(terms, var, None, P).items()}
for k,v in sorted(lf.items()): print(k, v.d)
