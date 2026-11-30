"""Does the closure solution (ADM gauge of the trivial freedoms) equal the 0-mu components of the stored
Einstein map through second order?  Exact, through the engine of the stored second-order stress check."""
import sys, os, importlib.util
from fractions import Fraction as F
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
import gtg
spec = importlib.util.spec_from_file_location(
    "st", os.path.join(LAB, "store/claims/synthesis.second-order-stress-of-the-first-order-gravitational-field/check.py"))
st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
D = 4
jz = st.jz


def field(seed, order=2):
    t, x, y, z = st.labels(order)
    X = [t, x, y, z]
    mons = [X[0], X[1], X[2], X[3], t * t, t * x, t * y, t * z, x * x, x * y, x * z, y * y, y * z, z * z,
            t * t * x, t * x * y, x * y * z, t * z * z, x * x * y, t * t * t, y * y * z, t * t * z * F(1, 3)]
    H = [[jz() for _ in range(D)] for _ in range(D)]
    n = seed
    for i in range(1, 4):
        for j in range(i, 4):
            f = gtg.Jet.const(F(((n * 7 + 3) % 11) - 5, 13), D)
            for m, mon in enumerate(mons):
                n = (n * 31 + 17) % 101
                c = F((n % 13) - 6, 5 + (n % 7))
                f = f + mon * c
            H[i][j] = f
            H[j][i] = f
    return H


def adm_side(H1, Wpot, order=2):
    HJ = [[gtg.Jet.const(1 if m == a else 0, D) + H1[m][a] * st.EPS1 for a in range(D)] for m in range(D)]
    TH = gtg.mat_inv(HJ)
    sp = (1, 2, 3)
    gam = {(i, j): sum((TH[k][i] * TH[k][j] for k in sp), jz()) for i in sp for j in sp}
    h = {(i, j): gam[(i, j)] - (1 if i == j else 0) for i in sp for j in sp}
    Kd = {(i, j): gam[(i, j)].d(0) * F(1, 2) for i in sp for j in sp}
    gi = gtg.mat_inv([[gam[(i, j)] for j in sp] for i in sp])
    gu = {(i, j): gi[i - 1][j - 1] for i in sp for j in sp}
    T3 = [[TH[i][j] for j in sp] for i in sp]
    det = (T3[0][0] * (T3[1][1] * T3[2][2] - T3[1][2] * T3[2][1]) - T3[0][1] * (T3[1][0] * T3[2][2] - T3[1][2] * T3[2][0])
           + T3[0][2] * (T3[1][0] * T3[2][1] - T3[1][1] * T3[2][0]))
    trK = sum((gu[(k, l)] * Kd[(k, l)] for k in sp for l in sp), jz())
    pi = {}
    for i in sp:
        for j in sp:
            Ku = sum((gu[(i, k)] * gu[(j, l)] * Kd[(k, l)] for k in sp for l in sp), jz())
            pi[(i, j)] = det * (Ku - gu[(i, j)] * trK)
    trh = sum((h[(i, i)] for i in sp), jz())
    trp = sum((pi[(i, i)] for i in sp), jz())
    Rlin = sum((h[(i, j)].d(i).d(j) for i in sp for j in sp), jz()) - sum((trh.d(i).d(i) for i in sp), jz())
    kin = sum((pi[(i, j)] * pi[(i, j)] for i in sp for j in sp), jz()) - trp * trp * F(1, 2)
    u1 = sum((h[(i, j)].d(k) * h[(i, j)].d(k) for i in sp for j in sp for k in sp), jz())
    u2 = sum((h[(i, j)].d(k) * h[(k, j)].d(i) for i in sp for j in sp for k in sp), jz())
    u3 = sum((h[(i, j)].d(i) * h[(k, j)].d(k) for i in sp for j in sp for k in sp), jz())
    u4 = sum((h[(i, j)].d(i) * trh.d(j) for i in sp for j in sp), jz())
    u5 = sum((trh.d(k) * trh.d(k) for k in sp), jz())
    w1 = sum((h[(i, j)] * h[(i, j)].d(k).d(k) for i in sp for j in sp for k in sp), jz())
    w2 = sum((h[(i, j)] * h[(k, j)].d(i).d(k) for i in sp for j in sp for k in sp), jz())
    w3 = sum((h[(i, j)] * trh.d(i).d(j) for i in sp for j in sp), jz())
    w4 = trh * sum((h[(i, j)].d(i).d(j) for i in sp for j in sp), jz())
    w5 = trh * sum((trh.d(k).d(k) for k in sp), jz())
    U = [u1, u2, u3, u4, u5, w1, w2, w3, w4, w5]
    C0 = Rlin - kin + sum((c * u for c, u in zip(Wpot, U)), jz())
    Ca = []
    for a in sp:
        v = sum((pi[(a, j)].d(j) for j in sp), jz()) * 2
        v = v - sum((pi[(j, k)] * h[(j, k)].d(a) for j in sp for k in sp), jz())
        v = v + sum((pi[(j, k)] * h[(k, a)].d(j) for j in sp for k in sp), jz()) * 2
        v = v + sum((h[(a, j)] * pi[(j, k)].d(k) for j in sp for k in sp), jz()) * 2
        Ca.append(v)
    return C0, Ca, det, TH


WPOT = [F(3, 4), F(-1, 2), F(-1), F(1), F(-1, 4), F(1), F(-2), F(1), F(1, 2), F(-1, 2)]

for seed in (1, 2, 3):
    H1 = field(seed)
    G1, G2, fld = st.einstein_orders(H1)
    C0, Ca, det, TH = adm_side(H1, WPOT)
    # full G00 through eps^2 as Eps number at the point
    for j in (1, 2):
        lhs = st.part(C0, j).v
        # -2 sqrt(gamma) G00: orders
        d0, d1 = st.part(det, 0).v, st.part(det, 1).v
        g1, g2 = G1[0][0].v, G2[0][0].v
        rhs = -2 * (d0 * g1) if j == 1 else -2 * (d0 * g2 + d1 * g1)
        print("seed", seed, "C0 order", j, lhs == rhs, lhs, rhs)
    for ai, a in enumerate((1, 2, 3)):
        for j in (1, 2):
            lhs = st.part(Ca[ai], j).v
            # sqrt(gamma) * sum_k TH[k][a] * (e_k . G(e_0)) ; e_k.G(e_0) = ETA_k * G[k][0]
            def comp(order):
                tot = F(0)
                for k in (1, 2, 3):
                    for o1 in range(0, order + 1):
                        gk = (G1[k][0].v if order - o1 == 1 else (G2[k][0].v if order - o1 == 2 else 0))
                        # det*TH to order o1
                        dt = (det * TH[k][a])
                        tot += st.part(dt, o1).v * gk * (-1)
                return tot
            rhs = comp(j)
            print("   seed", seed, "C_%d order" % a, j, lhs, rhs, (lhs / rhs if rhs else None))
