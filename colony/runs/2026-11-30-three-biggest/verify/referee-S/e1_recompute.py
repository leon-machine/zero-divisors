"""Referee S: independent recomputation for the band-data entity (exact, Fractions).
Route: Frobenius recurrence for Psi'' + 4Psi'/x + Psi = 0 (not sin/cos), then the stored projection
zeta_inf = -[R (cos x + x sin x) + delta_c cos x / 4], with cos, sin built by their own recurrences."""
import sys; sys.path.insert(0,'lib')
from fractions import Fraction as F
import GA
N=30
# regular solution: Psi = sum c_n x^n, n even: c_{n+2}(n+2)(n+5) = -c_n
c={0:F(1)}
for n in range(0,N,2): c[n+2]=-c[n]/((n+2)*(n+5))
def mul(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            if a+b<=N: r[a+b]=r.get(a+b,0)+x*y
    return {k:v for k,v in r.items() if v}
def add(*ps):
    r={}
    for p in ps:
        for k,v in p.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def sc(p,s,sh=0): return {k+sh:v*s for k,v in p.items()}
def der(p): return {k-1:k*v for k,v in p.items() if k}
cos={0:F(1)}; sin={1:F(1)}
for n in range(0,N,2): cos[n+2]=-cos[n]/((n+1)*(n+2))
for n in range(1,N,2): sin[n+2]=-sin[n]/((n+1)*(n+2))
R=add(sc(c,F(3,2)),sc(der(c),F(1,2),1))
dc=sc(c,-2,2)
proj=add(mul(R,add(cos,sc(sin,1,1))),sc(mul(dc,cos),F(1,4)))
proj={k:v for k,v in proj.items() if k<=N-4}
ok1=proj=={0:F(3,2)}
GA.check("own recurrence: projection of the regular solution is 3/2 (zeta_inf = -3/2 A0)",ok1)
# comoving contrast / zeta_inf = dc * (-2/3)
r=sc(dc,F(-2,3))
GA.check("comoving contrast over zeta_inf = 4/3 x^2 - 2/15 x^4", (r[2],r[4])==(F(4,3),F(-2,15)))
GA.check("comoving curvature psi/A0 = 3/2 - x^2/4", (R[0],R[2])==(F(3,2),F(-1,4)))
# variant (psi,0,0): stored projection directly -> zeta = -psi(cos+x sin); on flat slice xi: zeta=-psi
for psi in (F(1,7),F(-3,5)):
    w1=F(4,3); xi=psi  # H xi = psi in units H=1
    d2=0-3*w1*xi; p2=psi-xi
    GA.check("variant on flat slice: zeta = -psi2 + d2/4 = -psi", -p2+d2/4==-psi)
# causal bound: X^3 <= 16 s2/(3 pi A_s) ; with A_s=21/10^10 and pi>355/113 (upper bound for pi gives lower X bound)
for s2,lo,hi in ((F(1),931,947),(F(1,10**6),9,10),(F(4,10**8),3,4)):
    v_hi=16*s2/(3*F(314,100)*F(20,10**10))
    GA.check(f"X bound for s2={s2}: below {hi}", hi**3>v_hi)
# Bogoliubov: max occupation over the two members on [1/4,4]
def b2(t): return ((t-1/t)/2)**2
m=max(b2(t) for t in (F(8),F(12),F(1,2),F(3,4)))  # t at k/k*=1/4,4 for both members
GA.check("max occupation 20449/576 at t=12", m==F(20449,576))
# energy share with shell top k2 = c*k*, y=k*/(a_d T_d)<2e-26
for cfac,exp_ok in ((4,True),(5,True),(8,False)):
    share=36*(cfac*F(2,10**26))**4
    GA.check(f"energy share below 1e-98 with k2={cfac}k*: {exp_ok}", (share<F(1,10**98))==exp_ok)
# aH minimum after radiation era: f^3 = 27/4 OL Om^2
Om,OL=F(315,1000),F(685,1000)
GA.check("min (aH/a0H0) in (0.878,0.879)", F(878,1000)**6<F(27,4)*OL*Om**2<F(879,1000)**6)
# lowest edge of B: 2^-8 k*/a0H0 vs 0.878
kap=F("0.05")*F("299792.458")/F("67.4")
GA.check("lowest edge of B is below min aH: never inside the Hubble length after the descent", kap/256<F(878,1000))
print("failures:",GA.FAILURES)
