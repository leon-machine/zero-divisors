"""K1 (momentum side) and K3: plane waves of the helicity-two equation, the map N_k -> line, the stabiliser."""
from core import *

W = weyl_space()
C = contraction_space()
print("dim of I4-linear symmetric trace-free maps:", len(W))
print("dim of symmetric maps with d_a W(a^b) = 0:", len(C), " same space:", rank([flat(x) for x in W + C]) == len(W) == len(C))


def planewave_dim(k):
    kv = vec(k)
    rows = []
    for j in range(6):
        acc = {}
        for a, Wa in enumerate(W):
            out = m(kv, apply_map(Wa, BIV[j]))
            for bl, v in out.items():
                acc.setdefault(bl, [F(0)] * len(W))
                acc[bl][a] += v
        rows.extend(acc.values())
    return len(W) - rank(rows), kernel(rows, len(W))


def comb(coeffs):
    M = [[F(0)] * 6 for _ in range(6)]
    for c, Wa in zip(coeffs, W):
        for i in range(6):
            for j in range(6):
                M[i][j] += c * Wa[i][j]
    return M


def riem(H, k):
    """matrix of R_k[h](B) = -1/2 k ^ h(B . k) on BIV, h given by the 4x4 matrix H: h(a) = sum H[m][n](a.e_m)e_n."""
    kv = vec(k)
    cols = []
    for j in range(6):
        v = Bdotv(BIV[j], kv)
        hv = {}
        for mm in range(4):
            am = vdot(v, E[mm])
            for n in range(4):
                if am != 0 and H[mm][n] != 0:
                    hv = add(hv, scal(am * H[mm][n], E[n]))
        cols.append(bcomp(scal(F(-1, 2), wedge(kv, hv))))
    return [[cols[j][i] for j in range(6)] for i in range(6)]


def outer(x, y):
    return [[F(x[a]) * F(y[b]) + F(y[a]) * F(x[b]) for b in range(4)] for a in range(4)]


def madd(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(len(A))] for i in range(len(A))]


def msc(c, A):
    return [[c * x for x in r] for r in A]


def nplus(m1, m2):
    return madd(msc(F(1, 2), outer(m1, m1)), msc(F(1, 2), outer(m2, m2)), -1)


def ncross(m1, m2):
    return outer(m1, m2)


def lower(x):
    return [ETA[i] * F(x[i]) for i in range(4)]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


JM = JMAT
NULLS = [((3, 2, 2, 1), [(0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3))]),
         ((1, 0, 0, 1), [(0, 1, 0, 0), (0, 0, 1, 0)]),
         ((-5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))]),
         ((5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))])]
mdot = lambda x, y: sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))
for k, (m1, m2) in NULLS:
    assert mdot(k, k) == 0 and mdot(k, m1) == 0 and mdot(k, m2) == 0 and mdot(m1, m2) == 0 and mdot(m1, m1) == -1 and mdot(m2, m2) == -1, (k, m1, m2)
    d, ker = planewave_dim(k)
    # the outer maps take lower-index components: h(a) = (a.m1) m1 ... ; outer uses H[m][n](a.e_m)e_n so pass components
    Rp, Rc = riem(nplus(m1, m2), k), riem(ncross(m1, m2), k)
    span = rank([flat(Rp), flat(Rc)])
    inker = rank([flat(comb(v)) for v in ker] + [flat(Rp), flat(Rc)])
    # f1 = k m1 ; closed form -1/2 (f1, B)_C f1
    kv, f1, f2 = vec(k), m(vec(k), vec(m1)), m(vec(k), vec(m2))
    sig = [s for s in (1, -1) if GA.eq(f2, scal(s, m(I4, f1)))]
    closed = []
    for j in range(6):
        re, im = cpair(f1, BIV[j])
        closed.append(bcomp(scal(F(-1, 2), add(scal(re, f1), scal(im, m(I4, f1))))))
    closedM = [[closed[j][i] for j in range(6)] for i in range(6)]
    IRp = mmul(JM, Rp)
    print("k", k, "plane-wave dim", d, "rank{R[n+],R[nx]}", span, "in solution space", inker == d,
          "closed form", closedM == Rp, "sigma", sig, "R[nx] = sigma I R[n+]", Rc == msc(sig[0], IRp))
for k in [(2, 0, 0, 0), (3, 1, 0, 2), (1, 2, 0, 0), (0, 1, 1, 3)]:
    print("non-null k", k, "plane-wave dim", planewave_dim(k)[0])
