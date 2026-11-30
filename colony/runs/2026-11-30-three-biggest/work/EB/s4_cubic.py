"""KB3/KB4: the quadratic-curvature self-source Theta for two crossing vacuum waves, and whether it is the
first-order Einstein map of a local quadratic field."""
from common import *

def bsc(X, Y):
    return mul(X, Y, S).get((), F(0))

def theta(k1, e1, k2, e2):
    p = [k1[i] + k2[i] for i in range(4)]
    pv = vec(p)
    def P(B):
        return add(riem(e1, k1, riem(e2, k2, B)), riem(e2, k2, riem(e1, k1, B)))
    M = [[F(0)] * 4 for _ in range(4)]
    for m in range(4):
        for n in range(4):
            # matrix in the stored convention: H[m][n] = e^m-slot, e_n-coefficient -> bilinear form on (rec[m], rec[n])
            M[m][n] = bsc(wedge(pv, REC[m]), P(wedge(pv, REC[n]))) * ETA[n] * ETA[n]
    # convert bilinear form values b(e^m, e^n) to stored matrix H with h(a) = sum H[m][n](a.e_m)e_n:
    # h(e^m) = sum_n H[m][n] e_n ; b(e^m, e^n) = h(e^m).e^n = H[m][n]
    return M, p

def structures(k1, e1, k2, e2):
    s = mdot(k1, k2)
    u1 = mapvec(e1, k2); u2 = mapvec(e2, k1)
    w1 = mapvec(e1, u2)          # eps1 eps2 k1
    w2 = mapvec(e2, u1)          # eps2 eps1 k2
    A = pair(e1, e2)
    Bs = mdot(u1, u2)            # k2.eps1 eps2 k1
    C1 = mdot(k2, u1); C2 = mdot(k1, u2)
    Mm = mat_of(lambda a: add(apply(e1, apply(e2, a)), apply(e2, apply(e1, a))))
    I = idmat()
    kk = [dyad(k1), dyad(k2), outer(k1, k2)]
    out = [mscal(s * s * A, I), mscal(s * Bs, I), mscal(C1 * C2, I)]
    out += [mscal(s * A, x) for x in kk] + [mscal(Bs, x) for x in kk]
    out += [mscal(s * C2, e1), mscal(s * C1, e2), mscal(s * s, Mm)]
    out += [mscal(s, outer(w, k)) for w in (w1, w2) for k in (k1, k2)]
    out += [mscal(C2, outer(u1, k)) for k in (k1, k2)] + [mscal(C1, outer(u2, k)) for k in (k1, k2)]
    out += [mscal(s, outer(u1, u2))]
    return out

NUL = [((1, 0, 0, 1), [(0, 1, 0, 0), (0, 0, 1, 0)]),
       ((5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))]),
       ((13, 5, 12, 0), [(0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0)]),
       ((3, 2, 2, 1), [(0, F(2, 3), F(-1, 3), F(-2, 3)), (0, F(1, 3), F(-2, 3), F(2, 3))]),
       ((5, -4, 3, 0), [(0, 0, 0, 1), (0, F(3, 5), F(4, 5), 0)]),
       ((3, -1, 2, -2), [(0, F(2, 3), F(2, 3), F(1, 3)), (0, F(2, 3), F(-1, 3), F(-2, 3))])]
for k, (m1, m2) in NUL:
    assert Q(k) == 0 and mdot(k, m1) == 0 and mdot(k, m2) == 0 and mdot(m1, m2) == 0 and Q(m1) == -1 and Q(m2) == -1, k

def pol(i, a, b):
    k, (m1, m2) = NUL[i]
    ep, ex = tt_maps(m1, m2)
    return madd(mscal(a, ep), ex, b)

samples = []
coef = [(1, 0), (0, 1), (1, 2), (2, -1), (1, 1), (3, 1)]
idx = 0
for i in range(len(NUL)):
    for j in range(len(NUL)):
        if i == j:
            continue
        a, b = coef[idx % 6]; c, d = coef[(idx + 2) % 6]
        idx += 1
        samples.append((NUL[i][0], pol(i, a, b), NUL[j][0], pol(j, c, d)))
print(len(samples), "samples")
rowsA, rhs = [], []
nz = 0
for (k1, e1, k2, e2) in samples:
    Th, p = theta(k1, e1, k2, e2)
    # sanity: symmetric, conserved
    assert all(Th[m][n] == Th[n][m] for m in range(4) for n in range(4))
    assert mapvec(Th, p) == [0, 0, 0, 0]
    # vacuum check of the waves
    assert einstein(e1, k1) == [[0] * 4] * 4 and einstein(e2, k2) == [[0] * 4] * 4
    if any(x != 0 for x in flat(Th)):
        nz += 1
    st = structures(k1, e1, k2, e2)
    Est = [flat(einstein(q, p)) for q in st]
    for r in range(16):
        rowsA.append([Est[i][r] for i in range(21)])
        rhs.append(Th[r // 4][r % 4])
print("Theta nonzero on", nz, "of", len(samples))
rA = rank(rowsA)
rAb = rank([rowsA[i] + [rhs[i]] for i in range(len(rhs))])
print("rank of ansatz system:", rA, " augmented:", rAb, " => Theta is E[q] for a local q:", rA == rAb)
# trace and transverse parts of Theta: is Theta's trace zero? Ricci_2 = -c (Theta - 1/2 id tr Theta)
(k1, e1, k2, e2) = samples[0]
Th, p = theta(k1, e1, k2, e2)
print("sample 0: Q(p) =", Q(p), " tr Theta =", trace(Th), " Theta =", Th)
