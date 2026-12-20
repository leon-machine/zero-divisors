# R2 own route, exact Fractions: (11/4)^(4/3) by bisection on cubes; X1, X2 via ln bounds from series
from fractions import Fraction as F
def cbrt_bracket(x, n=60):
    lo, hi = F(0), F(10)
    for _ in range(n):
        m = (lo+hi)/2
        if m**3 <= x: lo = m
        else: hi = m
    return lo, hi
lo, hi = cbrt_bracket(F(11,4)**4)
Dlo, Dhi = F(8,7)*lo + F(3044,1000), F(8,7)*hi + F(3044,1000)
print("DeltaNeff in", float(Dlo), float(Dhi), F(7447,1000) < Dlo and Dhi < F(7448,1000))
print("ratio 0.3/D in", float(F(3,10)/Dhi), float(F(3,10)/Dlo), "sqrt <0.2008:", F(3,10)/Dlo < F(2008,10000)**2)
print("cap factor", float(Dlo/F(3,10)), float(Dhi/F(3,10)))
# pi bounds (Machin series truncated with remainder) -- use simple known rational bracket
pil, pih = F(314159265,10**8), F(314159266,10**8)
def ln_bounds(x, terms=200):
    # ln x for x>0 via ln x = k ln2 + ln(y), y in [1,2); ln y = 2 atanh((y-1)/(y+1)); atanh series positive terms, remainder bounded by geometric
    k=0
    while x >= 2: x/=2; k+=1
    while x < 1: x*=2; k-=1
    def atanh_b(z, t):
        s=F(0); p=z
        for j in range(t):
            s += p/(2*j+1); p*=z*z
        rem = p/(2*t+1)/(1-z*z)
        return s, s+rem
    l2 = atanh_b(F(1,3), terms); ly = atanh_b((x-1)/(x+1), terms)
    a = (2*l2[0], 2*l2[1]); b = (2*ly[0], 2*ly[1])
    return (k*a[0]+b[0], k*a[1]+b[1]) if k>=0 else (k*a[1]+b[0], k*a[0]+b[1])
M = F(2435,1000)*10**18; Hd = F(15,10)*10**14; He = F(10)**13; g=116; gd=48; YB=F(87,10**12)
def X1_4(pi,T): return F(gd)/(6*pi**2)*(4*M**2*Hd**2)**3 / (YB*F(2,45)*pi**2*g*T**3)**4
def X2_4(pi,T): return F(gd)/(6*pi**2)*(4*M**2*Hd**2)**3 * T**4/(4*M**2*He**2*YB)**4
for name,f,T in (("X1",X1_4,F(10)**8),("X2",X2_4,F(10)**10)):
    a = ln_bounds(f(pih,T))[0]/4; b = ln_bounds(f(pil,T))[1]/4
    print(name, "ln in", float(a), float(b))
# with (B-L)/s lower end 2.45e-10 instead of Y_B
YB = F(79,28)*F(87,10**12)
a = ln_bounds(X1_4(pih,F(10)**8))[0]/4; b=ln_bounds(X2_4(pih,F(10)**10))[0]/4
print("with B-L/s: lnX1, lnX2 >=", float(a), float(b))
# consistency with E2: H at pivot exit and end, M=3.19e13, N0=53.87
Mm=F(319,100)*10**13
print("H_k^2 = N0 M^2/3 -> H_k^2 <= (1.5e14)^2 ?", F(5387,100)*Mm**2/3 <= Hd**2, float(F(5387,100)*Mm**2/3/10**28))
print("M^2/6 = He^2 at eps=1; (M^2/6) >= 1e26 ?", Mm**2/6 >= He**2)
