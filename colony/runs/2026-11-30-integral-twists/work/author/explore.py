from mpmath import mp, mpf, exp, pi, sqrt, log, nprod, cos, nsum, inf
mp.dps = 45
def X(r): return exp(-pi*r)
def f(r):
    x=X(r); return x**(-mpf(1)/24)*nprod(lambda n:1+x**(2*n-1),[1,inf])
def f1(r):
    x=X(r); return x**(-mpf(1)/24)*nprod(lambda n:1-x**(2*n-1),[1,inf])
def f2(r):
    x=X(r); return sqrt(2)*x**(mpf(1)/12)*nprod(lambda n:1+x**(2*n),[1,inf])
def Zdual(delta,r):
    x=X(r); t=2*cos(2*pi*(delta-mpf(1)/2))
    return x**(-mpf(1)/12)*nprod(lambda n:1+t*x**(2*n-1)+x**(4*n-2),[1,inf])
def Phi(delta,r):
    q=exp(-2*pi/r); B2=delta**2-delta+mpf(1)/6
    return q**(B2/2)*nprod(lambda k:(1+q**(k+delta))*(1+q**(k+1-delta)),[0,inf])
def S(delta,r):
    c=2*pi/r
    s=lambda x: log(1+exp(-x))+x/(exp(x)+1)
    return nsum(lambda k:s(c*(k+delta))+s(c*(k+1-delta)),[0,inf])
r0=sqrt(mpf(2)/3)
for d in (mpf(1)/2,mpf(1)/3,mpf(1)/4,mpf(1)/6,mpf(2)/5):
    for r in (mpf('0.6'),r0,mpf('1.3')):
        print(float(d),float(r), Phi(d,r)-Zdual(d,r))
Z=Phi(mpf(1)/3,r0)
print('Z^3', Z**3, 1+sqrt(2), Z**3-(1+sqrt(2)))
print('S', S(mpf(1)/3,r0), log(1+sqrt(2))/3, log(Z))
print('Weber form', Z - f1(3*r0)/f1(r0), Z-f2(1/(3*r0))/f2(1/r0))
A=1/sqrt(6)
F,G,H=f(A),f1(A),f2(A); Fp,Gp,Hp=f(2*A),f1(2*A),f2(2*A)
print('inversions', f(6*A)-F, f1(6*A)-H, f2(6*A)-G, f(3*A)-Fp, f1(3*A)-Hp, f2(3*A)-Gp)
print('prod', F*G*H-sqrt(2), 'dup', F*G-Gp, Fp*Hp-H, 'HG', H*Gp-sqrt(2))
print('octic', F**8-G**8-H**8)
for s in (mpf('0.3'),A,mpf('1.1')):
    print('deg3', f(s)**2*f(3*s)**2-f1(s)**2*f1(3*s)**2-f2(s)**2*f2(3*s)**2)
P=F*Fp; print('P^2', P**2, 1+sqrt(3))
c=G**4/F**4; d=Hp**4/Fp**4
print('c',c,(2-sqrt(3))*(sqrt(3)-sqrt(2)),'d',d,(1-c)/(1+c),'cd',c*d,7-4*sqrt(3))
z=Z**6; print('zeta',z,(1-c*c)/(2*c),2*d/(1-d*d),z+1/z)
print('H^6',H**6,4+2*sqrt(2))
# twist 1/6 and 0
for r in (mpf('0.4'),mpf('0.9')):
    print('Z16', Zdual(mpf(1)/6,r)*Zdual(mpf(1)/6,1/(3*r)), Zdual(mpf(1)/6,r)-f(3*r)/f(r))
    print('Z0', Zdual(mpf(0)+mpf('1e-40'),r)-f1(r)**2, Zdual(mpf(1)/2,r)-f(r)**2, Zdual(mpf(1)/4,r)-f(2*r))
print('per ln2', 3*log(2)/log(1+sqrt(2)), 'per period', log(1+sqrt(2))/sqrt(6), log(1+sqrt(2))/3)
