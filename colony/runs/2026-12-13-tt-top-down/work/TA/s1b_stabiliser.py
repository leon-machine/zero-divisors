"""K3: the stabiliser of k on N_k and on the line of curvatures."""
from core import *
from s1_momentum import riem, nplus, ncross, outer, madd, msc, mmul, NULLS, mdot, JM

def rot_vec(R, a):
    return grade(m(R, a, GA.reverse(R)), 1)

def act_map_h(R, H):
    """(R.h)(a) = R h(R~ a R) R~ as a 4x4 matrix."""
    Rt = GA.reverse(R)
    out = [[F(0)] * 4 for _ in range(4)]
    for mm in range(4):
        # (R.h)(e^mm-dual): we need matrix H' with h'(a) = sum H'[m][n](a.e_m)e_n; take a = reciprocal e^m
        a = grade(m(Rt, REC[mm], R), 1)
        ha = {}
        for p in range(4):
            ap = vdot(a, E[p])
            for n in range(4):
                if ap != 0 and H[p][n] != 0:
                    ha = add(ha, scal(ap * H[p][n], E[n]))
        img = rot_vec(R, ha)
        for n in range(4):
            out[mm][n] = vdot(img, REC[n])
    return out

def act_map_W(R, M):
    """(R.W)(B) = R W(R~ B R) R~ as a 6x6 matrix."""
    Rt = GA.reverse(R)
    cols = []
    for j in range(6):
        cols.append(bcomp(grade(m(R, apply_map(M, grade(m(Rt, BIV[j], R), 2)), Rt), 2)))
    return [[cols[j][i] for j in range(6)] for i in range(6)]

def disp_rank(k, extra):
    D = [outer(k, [1 if i == j else 0 for i in range(4)]) for j in range(4)]
    fl = lambda H: [H[i][j] for i in range(4) for j in range(4)]
    return rank([fl(d) for d in D]), rank([fl(d) for d in D] + [fl(extra)])

c, s = F(3, 5), F(4, 5)          # rotation angle theta: cos, sin
ch, sh = F(2, 5), F(1, 5)        # placeholder
# half-angle rational: cos(t/2), sin(t/2) = 2/sqrt5... not rational; use theta with half angle (4/5, 3/5): cos t = 7/25, sin t = 24/25
ca, sa = F(4, 5), F(3, 5)
ct, st = ca * ca - sa * sa, 2 * ca * sa
c2, s2 = ct * ct - st * st, 2 * ct * st
print("theta: cos, sin =", ct, st, " 2 theta:", c2, s2)
for k, (m1, m2) in NULLS:
    kv, M1, M2 = vec(k), vec(m1), vec(m2)
    B12 = m(M1, M2)
    cands = [add(GA.sc(ca), scal(sg * sa, B12)) for sg in (1, -1)]
    R = [Rc for Rc in cands if GA.eq(rot_vec(Rc, M1), add(scal(ct, M1), scal(st, M2)))][0]
    assert GA.eq(m(R, GA.reverse(R)), GA.sc(1)) and GA.eq(rot_vec(R, kv), kv)
    np_, nx_ = nplus(m1, m2), ncross(m1, m2)
    # on N_k: rotation by twice the angle
    ok_N = act_map_h(R, np_) == madd(msc(c2, np_), msc(s2, nx_)) and act_map_h(R, nx_) == madd(msc(-s2, np_), msc(c2, nx_))
    Rp, Rx = riem(np_, k), riem(nx_, k)
    # equivariance: R_k[R.h] = R.(R_k[h])
    ok_eq = riem(act_map_h(R, np_), k) == act_map_W(R, Rp) and riem(act_map_h(R, nx_), k) == act_map_W(R, Rx)
    f1, f2 = m(kv, M1), m(kv, M2)
    sig = [sg for sg in (1, -1) if GA.eq(f2, scal(sg, m(I4, f1)))][0]
    # on the line: multiplication by cos 2t + sigma sin 2t I4
    ok_L = act_map_W(R, Rp) == madd(msc(c2, Rp), msc(sig * s2, mmul(JM, Rp)))
    # null rotations 1 + k v / 2, v in span{m1, m2}
    ok_null = True
    for v in (m1, m2, tuple(2 * F(a) - 3 * F(b) for a, b in zip(m1, m2))):
        V = vec(v)
        Rv = add(GA.sc(1), scal(F(1, 2), m(kv, V)))
        ok_null = ok_null and GA.eq(m(Rv, GA.reverse(Rv)), GA.sc(1)) and GA.eq(rot_vec(Rv, kv), kv)
        for n_, Rn in ((np_, Rp), (nx_, Rx)):
            moved = act_map_h(Rv, n_)
            diff = madd(moved, n_, -1)
            r0, r1 = disp_rank(k, diff)
            ok_null = ok_null and r0 == 4 and r1 == 4 and any(x != 0 for row in diff for x in row)
            ok_null = ok_null and act_map_W(Rv, Rn) == Rn and riem(moved, k) == Rn
    print("k", k, "sigma", sig, "N_k rotates by 2 theta:", ok_N, "equivariant:", ok_eq, "line phase exp(2 sigma I theta):", ok_L, "null rotations trivial on line, displacement on N_k:", ok_null)
