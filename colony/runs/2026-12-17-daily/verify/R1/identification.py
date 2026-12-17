"""R1: another natural identification of the free directions at l with those at p_0: the rotation in the rest
frame of a timelike t with t.l = t.p_0 (exists when t.(q + lambda_0 k) = 0).  Exact."""
import sys
sys.path.insert(0, '.')
from einstein_cross_term import *
from GA import reverse

k = vec([1, 0, 0, 1]); l = vec([1, 0, 0, -1]); m1, m2 = E[1], E[2]; kl = dot(k, l)
for (q1, q2, t) in ((F(1), F(1), vec([1, 0, F(1, 2), 0])), (F(1, 10), F(1, 10), vec([1, 0, F(1, 20), 0])), (F(2), F(1), vec([1, 0, 0, F(1, 3)])), (F(0), F(0), vec([1, 0, 0, 0]))):
    q = add(scal(q1, m1), scal(q2, m2)); lam0 = -dot(q, q) / (2 * kl)
    p0 = add(l, q, scal(lam0, k))
    if dot(t, l) != dot(t, p0):
        # solve for the e3 component c of t = e0 + c e3 so that t.(q + lam0 k) = 0 (q has no e0/e3 part)
        print("skip: t.l != t.p0", dot(t, l), dot(t, p0)); continue
    Qt = dot(t, t)
    a = sub(l, scal(dot(l, t) / Qt, t)); b = sub(p0, scal(dot(p0, t) / Qt, t))
    for c0 in (dot(a, a), -dot(a, a)):
        Rr = add({(): c0}, mul(b, a, S)); RR = mul(Rr, reverse(Rr), S)
        if set(RR) - {()}:
            continue
        nrm = RR[()]
        img = scal(1 / nrm, mul(mul(Rr, a, S), reverse(Rr), S))
        if GA.eq(img, b):
            break
    rot = lambda v: scal(1 / nrm, mul(mul(Rr, v, S), reverse(Rr), S))
    assert GA.eq(rot(t), t) and GA.eq(rot(l), p0)
    mt = [add(m, scal(-dot(m, t) / dot(l, t), l)) for m in (m1, m2)]          # pair at l orthogonal to t
    m2nd = [rot(m) for m in mt]                                                  # carried to p_0 in t's rest frame
    mp = [sub(m, scal(dot(m, q) / kl, k)) for m in (m1, m2)]                     # the entity's pair (rotor fixing k)
    A = [nplus(*m2nd), ncross(*m2nd)]; Bm = [nplus(*mp), ncross(*mp)]
    O = [[F(1, 2) * pair_map_field(A[x], [Bm[y](E[i]) for i in range(D)]) for y in range(2)] for x in range(2)]
    print("q=(%s,%s) t=%s: m''.p0 = %s; O = 1/2 <n_a'', n_b'> =" % (q1, q2, dict(t), [dot(m, p0) for m in m2nd]), O,
          " -> Einstein's map in this identification = -(k.l)^2 O")
