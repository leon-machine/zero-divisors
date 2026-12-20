from math import log, pi, sqrt
from scipy.optimize import brentq
Mbar=2.435e18; As=2.1e-9; g=116; gs0=43/11
T0=2.7255*8.617333262e-14  # GeV
kst=0.05*1.973269804e-16/3.0856775814913673e22  # GeV
def Z(N0,n=8,c=-1.1435,cR=1.1063,A=As):
    M=Mbar*sqrt(24*pi**2*A)/N0; Hk=M*sqrt(N0/3); G=n*M**3/(192*pi*Mbar**2)
    lhs=4*(N0+log(N0/3)/12+c)
    rhs=log((Hk/kst)**4*pi**2/30*gs0**(4/3)/g**(1/3)*T0**4*G**(2/3)/(cR*Mbar**2*M**(8/3)))
    return lhs-rhs
for n in (8,4,0.008*1,0.029,0.007):
    print(n, brentq(lambda x:Z(x,n),40,70))
N=brentq(lambda x:Z(x),40,70)
M=Mbar*sqrt(24*pi**2*As)/N; G=8*M**3/(192*pi*Mbar**2); T=(90*Mbar**2*G**2/(pi**2*g))**0.25
print('N0',N,'M',M,'Gamma',G,'Tr',T,'Tr/cap',T/7.3e8, 'ns',1-2/N, 'T0/k',T0/kst)
