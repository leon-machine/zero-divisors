"""I1, attacker B: controls and the helicity-one and scalar cases on the same kinematics (exact)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'colony/runs/2026-12-17-daily/work/B')
import i1_einstein_cross as E
from i1_einstein_cross import K, M1, M2, R4, dot, vadd, outer, tadd, tscal, npol, disp, kinematics, frames, matrix, pair_up, ricci1, ricci2

l = [F(5, 2), F(2), F(0), F(-3, 2)]; q = [F(0), F(1), F(3), F(0)]
kl, lam, k1, p = kinematics(l, q)
ml, mp = frames(l, p)
M0, *_ = matrix(l, q)
xi = [F(2), F(-1), F(3), F(5)]

print("== linear normalisation: <n+, R1[n+]> at an off-shell momentum along e0, e3 (expect Q(p))")
pp = [F(3), F(0), F(0), F(1)]
print("  ", pair_up(M1, M2, ricci1(npol(M1, M2)[0], pp), 0), "Q(p) =", dot(pp, pp))

print("== (e) displacement of the incoming wave AND an outgoing frame outside the gauge m.k = 0")
mp2 = [vadd(mp[0], l, F(3, 7)), vadd(mp[1], l, F(-2, 5))]      # m' + c l: not orthogonal to p any more -> project
# a general transverse frame at p: m'' = m' + c p is still k-gauge up to displacement; to leave the gauge use the
# frame adapted to another null vector n: m'' = m - (m.p)/(n.p) n
n = [F(1), F(0), F(0), F(-1)]
mpn = [vadd(m, n, -dot(m, p) / dot(n, p)) for m in (M1, M2)]
assert all(dot(x, p) == 0 for x in mpn) and dot(mpn[0], mpn[1]) == 0 and dot(mpn[0], mpn[0]) == -1
Mn, *_ = matrix(l, q, out_frame=mpn)
d = [[Mn[i][j] - M0[i][j] for j in (0, 1)] for i in (0, 1)]
print("  outgoing frame adapted to n = e0 - e3: M/(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in Mn])
print("  change:", [[str(x) for x in r] for r in d], " Q(q) =", dot(q, q), " change/Q(q):", [[str(x / dot(q, q)) for x in r] for r in d])
Mne, *_ = matrix(l, q, out_frame=mpn, ins=[tadd(e, disp(l, xi)) for e in npol(*ml)])
d = [[Mne[i][j] - Mn[i][j] for j in (0, 1)] for i in (0, 1)]
print("  then eps + Delta_l[xi]: change", [[str(x) for x in r] for r in d], " change/Q(q):", [[str(x / dot(q, q)) for x in r] for r in d])
# is the n-adapted outgoing frame a rotation of the k-adapted one plus a displacement? rotation angle:
print("  overlap of frames m''.m' :", [[str(-dot(a, b)) for b in mp] for a in mpn])

print("== (f) scan of q at fixed l: is the non-identity part of the n-gauge matrix a multiple of Q(q)?")
for qq in ((0, 1, 0, 0), (0, 0, 2, 0), (0, 1, 1, 0), (0, 2, 1, 0), (0, 3, -1, 0)):
    qq = [F(x) for x in qq]
    kl2, lam2, k12, p2 = kinematics(l, qq)
    mpn2 = [vadd(m, n, -dot(m, p2) / dot(n, p2)) for m in (M1, M2)]
    Mk, *_ = matrix(l, qq)
    Mn2, *_ = matrix(l, qq, out_frame=mpn2)
    print("  q", [str(x) for x in qq[1:3]], "k-gauge/(kl)^2:", [[str(x / kl2 ** 2) for x in r] for r in Mk],
          " n-gauge/(kl)^2:", [[str(x / kl2 ** 2) for x in r] for r in Mn2],
          " n-gauge M M^T/(kl)^4:", [[str(sum(Mn2[i][a] * Mn2[j][a] for a in (0, 1)) / kl2 ** 4) for j in (0, 1)] for i in (0, 1)])

print("== (g) a wrong vertex (the term -p_s H_mn dropped in the second-order connection): must fail somewhere")
orig = E.gamma2
def bad_gamma2(H1, p1, H2, p2):
    U1, U2 = E.raise2(H1), E.raise2(H2)
    pl1, pl2 = E.low(p1), E.low(p2)
    return [[[-F(1, 2) * sum(U1[r][s] * (pl2[m] * H2[s][nn] + pl2[nn] * H2[s][m]) + U2[r][s] * (pl1[m] * H1[s][nn] + pl1[nn] * H1[s][m]) for s in R4)
              for nn in R4] for m in R4] for r in R4]
E.gamma2 = bad_gamma2
Mb, *_ = matrix(l, q)
Mb2, *_ = matrix(l, q, ins=[tadd(e, disp(l, xi)) for e in npol(*ml)])
Mb3, *_ = matrix(l, q, hs=tadd(outer(K, K), disp(k1, xi)))
print("  M/(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in Mb], " change under Delta_l:", [[str(Mb2[i][j] - Mb[i][j]) for j in (0, 1)] for i in (0, 1)],
      " change under Delta_k1:", [[str(Mb3[i][j] - Mb[i][j]) for j in (0, 1)] for i in (0, 1)])
E.gamma2 = orig

print("== (h) scalar and helicity one on the derived metric eta + f (k.)(k.) (raised: eta - f k k, unit determinant)")
# scalar: d_mu( -h^{mu nu} d_nu phi ): cross coefficient (true sign) = P.k k.l f; linear: -Q(p)
Pk = dot(p, K)
print("  scalar: cross/(kl)^2 =", Pk * kl / kl ** 2, " linear = -Q(p)   => operator -(Q(p) - f (k.l)^2)")
# Maxwell: d_mu( -(k^mu k^al F_al^nu + k^nu k^be F^mu_be) ), F_ab = l_a a_b - l_b a_a (units dropped: overall -1 kept)
def maxwell_cross(a):
    ka, kl_, Pl, Pa = dot(K, a), dot(K, l), dot(p, l), dot(p, a)
    # X^{mu nu} = -(k^mu (kl a^nu - ka l^nu) + k^nu (l^mu ka - a^mu kl)); cross^nu = -(P_mu X^{mu nu}) with the two units
    return [ (Pk * (kl_ * a[i] - ka * l[i]) + K[i] * (Pl * ka - Pa * kl_)) for i in R4]
Mx = [[-dot(mo, maxwell_cross(mi)) for mi in ml] for mo in mp]
print("  helicity one, gauge m.k = 0: <a', cross a>/(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in Mx], " (a'.a = -1 for unit spacelike)")
Mx2 = [[-dot(mo, maxwell_cross(vadd(mi, l, F(5, 3)))) for mi in ml] for mo in mp]
print("  a + c l: change", [[str(Mx2[i][j] - Mx[i][j]) for j in (0, 1)] for i in (0, 1)])
Mx3 = [[-dot(mo, maxwell_cross(mi)) for mi in ml] for mo in mpn]
print("  outgoing frame adapted to n: /(kl)^2 =", [[str(x / kl ** 2) for x in r] for r in Mx3],
      " M M^T/(kl)^4:", [[str(sum(Mx3[i][a] * Mx3[j][a] for a in (0, 1)) / kl ** 4) for j in (0, 1)] for i in (0, 1)])
