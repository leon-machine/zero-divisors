import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA
ORD = 6
def series(M, c, L):
    q = c*c
    N = [q, -2*M, F(1), F(0), -L/3] + [F(0)]*(ORD)
    N = N[:ORD+1]
    Nn = [x/q for x in N]
    isq = [x/c for x in GA.ps_pow_rat(Nn, F(-1,2), ORD)]      # N^{-1/2}
    sq = [x*c for x in GA.ps_pow_rat(Nn, F(1,2), ORD)]        # N^{1/2}
    # s = int_0^r r' N^{-1/2} dr' = r^2 * sum isq[k] r^k/(k+2)
    s_over_r2 = [isq[k]/(k+2) for k in range(ORD+1)]
    # H_t = (-q + M r - L r^4/3)/(r^2 sqrt N);  H_th = sqrt N / r^2
    num = [-q, M, F(0), F(0), -L/3] + [F(0)]*ORD
    sHt = GA.ps_mul(GA.ps_mul(s_over_r2, num[:ORD+1], ORD), isq, ORD)
    sHth = GA.ps_mul(s_over_r2, sq, ORD)
    return sHt, sHth, s_over_r2
for (M, c, L) in [(F(1), F(1,2), F(0)), (F(5,4), F(3,2), F(3,7)), (F(0), F(1), F(0)), (F(0), F(2,3), F(3))]:
    sHt, sHth, s2 = series(M, c, L)
    q = c*c
    print(M, q, L, sHt[:4], sHth[:4], 'pred', -M/(3*q), -M/(6*q), 's/r^2', s2[:3], 1/(2*c))
