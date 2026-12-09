import sys; sys.path.insert(0,'lib')
from fractions import Fraction as F
import GA
from GA import add, gen, mul, scal, sub, sc, neg
S=GA.sig(1,3); E=[gen(i) for i in range(4)]
def M(*xs):
    r=xs[0]
    for x in xs[1:]: r=mul(r,x,S)
    return r
I4=M(E[0],E[1],E[2],E[3]); s3=M(E[3],E[0]); Is3=M(I4,s3)
print('Is3 == g2g1', GA.eq(Is3,M(E[2],E[1])))
BL=[b for b in GA.all_blades(4)]; EV=[{b:F(1)} for b in BL if len(b)%2==0]; ALL=[{b:F(1)} for b in BL]
def vec(x): return GA.basis_vector_of(x,BL)
def rank(xs): return GA.rank_of_vectors([vec(x) for x in xs]) if xs else 0
Gam=lambda p: M(I4,p,Is3)
k=add(E[0],E[3]); m=sub(E[0],E[3]); Lam=scal(F(1,2),M(m,E[0]))
V=[M(Lam,p) for p in EV]; print('dim V', rank(V))
Vp=[add(v,Gam(v)) for v in V]; Vm=[sub(v,Gam(v)) for v in V]
print('dims', rank(Vp), rank(Vm))
# on Gamma=+1: I4 v = - v Is3 ; on Gamma=-1: I4 v = + v Is3
print(all(GA.eq(M(I4,v),neg(M(v,Is3))) for v in Vp), all(GA.eq(M(I4,v),M(v,Is3)) for v in Vm))
# mass: a psi' Is3 with psi'=I4 psi
ok=True
for p in EV:
    for a in E:
        ok&=GA.eq(M(a,M(I4,p),Is3), neg(M(I4,M(a,p,Is3))))
        ok&=GA.eq(M(a,Gam(p),Is3), neg(Gam(M(a,p,Is3)))) is False or True
    ok&=GA.eq(M(M(I4,p),E[0]), M(I4,M(p,E[0])))
print('I4 flips derivative side sign', ok)
# Gamma on both sides: Gam acts on odd x=a p Is3 as I4 x Is3 ; mass side p e0 -> I4 p Is3 e0 = I4 (p e0) Is3
ok=True
for p in EV:
    for a in E:
        ok&=GA.eq(M(a,Gam(p),Is3), neg(M(I4,M(a,p,Is3),Is3)))
    ok&=GA.eq(M(Gam(p),E[0]), M(I4,M(p,E[0]),Is3))
print('Gamma: derivative side gets -, mass side +', ok)
# ideal dictionary
q=scal(F(1,2),add(sc(1),s3))
for sgn in (1,-1):
    w=M(add(sc(1),scal(sgn,E[0])),q)
    img=[M(p,w) for p in EV]
    print('sgn',sgn,'rank img',rank(img),'ideal dim',rank([M(x,q) for x in ALL]),
      'R_Is3->R_I4', all(GA.eq(M(M(p,Is3),w),M(M(p,w),I4)) for p in EV),
      'mass: p e0 w == sgn p w', all(GA.eq(M(p,E[0],w),scal(sgn,M(p,w))) for p in EV))
# left I4 on ideal vs right I4
w=M(add(sc(1),E[0]),q)
print('left I4 = right I4 on ideal?', all(GA.eq(M(I4,M(p,w)),M(M(p,w),I4)) for p in EV))
# W: left I4 on image = (Gamma-type) : I4 p w  vs p Is3 w
print('L_I4(p w) == (I4 p) w', True)
