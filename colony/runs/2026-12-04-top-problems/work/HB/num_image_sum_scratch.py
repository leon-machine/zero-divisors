import cmath, math
kappa=1.3; beta=2*math.pi/kappa
def g(s): return (kappa/(2*math.pi))/(2*cmath.sinh(kappa*s/2))
def arr(delta,r,z):
    c=kappa/r; tot=0
    for k in range(-400,400):
        w=c*(k+delta)
        e=-beta*w
        tot+= cmath.exp(-w*z)/(1+cmath.exp(e)) if e<700 else 0
    return tot
def img(delta,r,z):
    L=r*beta; tot=0
    for m in range(-60,61):
        tot+= cmath.exp(2j*math.pi*m*delta)*g(1j*z-m*L)
    return 1j*L*tot
for (d,r) in [(0.5,1),(1/3,1),(0.5,2),(0.2,0.7)]:
    z=0.37*beta+0.9j
    print(d,r,arr(d,r,z),img(d,r,z))
# relaxation expansion
s=0.4+0.3j
print(g(s), kappa/(2*math.pi)*sum(cmath.exp(-kappa*(k+0.5)*s) for k in range(200)))
# continuum integral
import numpy as np
x=np.linspace(-80,80,2000001); z=0.37*beta+0.9j
f=np.exp(-x*z)/(1+np.exp(-beta*x)); print(np.trapz(f,x), 2j*math.pi*g(1j*z))
