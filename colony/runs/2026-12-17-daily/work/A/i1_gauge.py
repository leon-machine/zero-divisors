"""I1: gauge tests (K1.2), conservation on shell, controls (K1.5)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'colony/runs/2026-12-17-daily/work/A')
sys.path.insert(0, 'lib')
from i1_einstein_cross import *

def setup(omega, q1, q2, lam_shift=0):
    k = [F(1), F(0), F(0), F(1)]
    l = [F(omega), F(0), F(0), F(-omega)]
    q = [F(0), F(q1), F(q2), F(0)]
    kl = vdot(k, l)
    lam = -vdot(q, q) / (2 * kl) + lam_shift
    k1 = [q[i] + lam * k[i] for i in range(D)]
    p = [l[i] + k1[i] for i in range(D)]
    m1, m2 = [F(0), F(1), F(0), F(0)], [F(0), F(0), F(1), F(0)]
    kp = vdot(k, p)
    m1p = [m1[i] - vdot(m1, p) / kp * k[i] for i in range(D)]
    m2p = [m2[i] - vdot(m2, p) / kp * k[i] for i in range(D)]
    return k, l, q, k1, p, tt_maps(m1, m2), tt_maps(m1p, m2p), kl

def mat(outs, ins, k1, l, Hs, wave_of):
    return [[pairm(eo, G2_cross(Hs, k1, wave_of(ei), l)) for ei in ins] for eo in outs]

def antis(B):
    """beta_B(a) = a.B for B = sum B[(i,j)] e_i e_j : matrix"""
    out = [[F(0)] * D for _ in range(D)]
    for (i, j), c in B.items():
        # a.(e_i ^ e_j) = (a.e_i) e_j - (a.e_j) e_i
        for a in range(D):
            if a == i:
                out[j][a] += c * ETA[i]
            if a == j:
                out[i][a] -= c * ETA[j]
    return out

