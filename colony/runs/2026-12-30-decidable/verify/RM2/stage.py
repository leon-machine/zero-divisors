"""end of stage, my own ODE and root (floats, sizes only)"""
import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
MP=2.435323e18; As=2.1e-9; g=116.; cap=7.3e8
def M(N): return MP*math.sqrt(24*math.pi**2*As/ N**2 *1.0)   # placeholder normalisation, fixed below
# store: M/Gamma(8 scalars)=N^2/(pi As), Gamma=M^3/(24 pi MP^2) => M^2=24 pi MP^2 pi As/N^2
def Gam(N,s): return s*M(N)**3/(192*math.pi*MP**2)
def Tr(N,s): return (90*MP**2*Gam(N,s)**2/(math.pi**2*g))**.25
# late rho_r a^4 constant c_R: Gamma=1, MP=1, a=K t^(2/3) early, K=1
def f(t,y):
    ro,rr,a=y; H=math.sqrt((ro+rr)/3); return [-3*H*ro-ro,-4*H*rr+ro,a*H]
t0=1e-7; s=solve_ivp(f,(t0,60),[4/3/t0**2,4/5/t0*1.0,t0**(2/3)],method='LSODA',rtol=1e-11,atol=1e-30)
cR=s.y[1][-1]*s.y[2][-1]**4; print('c_R',cR)
c=-1.1435; GeVm=1.97326980e-16; Mpc=3.0856776e22
k=.05/Mpc*GeVm; T0=2.7255*8.617333e-14
def eq(N,s):
    m=M(N); H=m*math.sqrt(N/3)
    r=(H/k)**4*math.pi**2/30*(43/11)**(4/3)/g**(1/3)*T0**4*Gam(N,s)**(2/3)/(cR*MP**2*m**(8/3))
    return 4*(N+math.log(N/3)/12+c)-math.log(r)
for s_ in (8.,.007,.029):
    N=brentq(eq,40,70,args=(s_,)); T=Tr(N,s_)
    print('s',s_,'N0 %.3f M %.3e Gamma %.3e Tr %.3e Tr/cap %.3f ns %.5f sig %.2f'%(N,M(N),Gam(N,s_),T,T/cap,1-2/N,(0.9649-1+2/N)/.0042))
# margin delta in xi with scalar channel alone meeting cap: s=8(1-6xi)^2
h=lambda d:Tr(brentq(eq,40,70,args=(8*36*d*d,)),8*36*d*d)-cap
print('delta',brentq(h,.005,.1))
v=246.22; print('v^2/6MP^2',v*v/6/MP**2,'tree 1/G / Mpl^2',-4*math.pi/3*v*v/(MP**2*8*math.pi))
