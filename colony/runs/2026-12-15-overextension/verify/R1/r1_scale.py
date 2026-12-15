# Is the dictionary of clause (iv) tied to the normalisation Q = -C of the form, or to the frame?
# Take Q'' = 4Q = 2G (square of a vector), frame n0 = t2/2, ninf = t3, e = -a1/2.
import sys; sys.path.insert(0,'/home/claude/zero-divisors/lib')
from fractions import Fraction as F
def G(x,y): return sum(a*b for a,b in zip(x,y))-sum(x)*sum(y)
lam=4
def Qd(x,y): return F(lam,2)*G(x,y)          # dot product for square lam*Q, Q = G/2: x.y = lam*G/2
t2=(0,1,0); t3=(0,0,1); a1=(1,-1,-1)
n0=tuple(F(c,2) for c in t2); ninf=t3; e=tuple(F(-c,2) for c in a1)
print('n0^2',Qd(n0,n0),'ninf^2',Qd(ninf,ninf),'n0.ninf',Qd(n0,ninf),'e^2',Qd(e,e),'e.n0',Qd(e,n0),'e.ninf',Qd(e,ninf))
def N(u): return (-u,1+u,u*(1+u))
def X(u): 
    x=tuple(u*c for c in e); return tuple(a+b+F(1,2)*Qd(x,x)*c for a,b,c in zip(n0,x,ninf))
u=F(17,5)
print('X(ue) = N(u)/2:', X(u)==tuple(F(c,2) for c in N(u)))
ep=tuple(-(a-F(1,2)*b) for a,b in zip(n0,ninf))
print('e+ =',ep,' Q(e+)=',Qd(ep,ep), ' proportional to c32=(0,-1,1)')
def refl(v,r): c=2*Qd(v,r)/Qd(r,r); return tuple(a-c*b for a,b in zip(v,r))
img=refl(X(u),ep); tgt=X(1/u); k=img[1]/tgt[1]
print('iota X(u) ~ X(1/u):', all(a==k*b for a,b in zip(img,tgt)))
# epoch step: translation by e in this frame (R = 1 + ninf(-e/2)) acts as u -> u - 1: check via reflections in e and c21-direction b = e - ninf/2
b=tuple(x-F(1,2)*y for x,y in zip(e,ninf))
img=refl(refl(X(u),e),b); tgt=X(u-1); k=img[1]/tgt[1]
print('b =',b,'(prop. to c21=(-1,1,0))  refl_b refl_e X(u) ~ X(u-1):', all(a==k*b2 for a,b2 in zip(img,tgt)))
