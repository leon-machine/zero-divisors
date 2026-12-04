# scratch (floats allowed here; not evidence)
from math import *
def lnZsym(delta,r):
    B2=delta**2-delta+1/6
    s=-(2*pi/r)*B2/2
    for k in range(200):
        s+=log(1+exp(-2*pi*(k+delta)/r))+log(1+exp(-2*pi*(k+1-delta)/r))
    return s
for r in [0.5,0.8,1,1.25,2]:
    print(r, exp(lnZsym(0.5,r)))
for d in [1/3, 1/4]:
    lerch=sqrt(2*pi)/gamma(d); full=2*sin(pi*d)
    for r in [1, sqrt(2/3), sqrt(1/2), sqrt(2), sqrt(1.5)]:
        print(round(d,3), round(r,4), exp(lnZsym(d,r)), 'lerch half',lerch,'pair',full, sqrt(full))
