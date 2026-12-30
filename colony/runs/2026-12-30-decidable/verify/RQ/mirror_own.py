"""RQ's own route: chemical potentials of the physical multiplets (no charge basis, no Gram matrix)."""
from sympy import *
D1,D2,D3,ne,mH,mW,x,m=symbols('D1 D2 D3 n_e mu_H mu_W x m')
def solve_phase(phase,flav,eout):
    # potentials: uL,dL per component, equal for all families; leptons per family
    uL,dL,uR,dR=symbols('uL dL uR dR'); nL=symbols('nL1:4'); eL=symbols('eL1:4'); eR=symbols('eR1:4')
    h0,hp=symbols('h0 hp')  # doublet components (hp charged +, h0 neutral)
    eqs=[uL-dL-mW, hp-h0-mW]+[nL[i]-eL[i]-mW for i in range(3)]
    eqs+=[uR-uL-h0, dR-dL+h0]+[eR[i]-eL[i]+h0 for i in range(3) if not(i==0 and eout)]
    eqs+=[3*(uL+2*dL)*1*3/3*1 + sum(nL)] if False else [3*3*(uL+dL)+sum(nL[i]+eL[i] for i in range(3))]  # sphaleron
    # densities in units T^2/6: fermion dof weight 1 per helicity state, complex boson 2
    B=Rational(1,3)*3*3*(uL+dL+uR+dR)
    L=[nL[i]+eL[i]+eR[i] for i in range(3)]
    Q=3*3*(Rational(2,3)*(uL+uR)-Rational(1,3)*(dL+dR))-sum(eL[i]+eR[i] for i in range(3))
    T3=Rational(1,2)*(3*3*(uL-dL)+sum(nL[i]-eL[i] for i in range(3)))
    if phase=='sym':
        eqs+=[Q+2*hp+4*mW, T3+Rational(1,2)*2*(hp-h0)+4*mW]
    elif phase=='br':
        eqs+=[h0, Q+2*hp+4*mW]   # charged Goldstone = third W polarisation, potential mu_W
    else: # condensate x
        eqs+=[Q+2*hp+4*mW, T3+(hp-h0)+4*mW-Rational(1,2)*6*x*h0]
    if flav=='sep': eqs+=[B/3-L[0]-D1,B/3-L[1]-D2,B/3-L[2]-D3]
    else:
        eqs+=[B-sum(L)-D1, eL[0]-eL[1], eL[1]-eL[2]]
    if eout: eqs+=[eR[0]-ne]
    v=[uL,dL,uR,dR,h0,hp,mW,*nL,*eL,*eR]
    s=solve(eqs,v,dict=True); assert len(s)==1
    s=s[0]; return expand(simplify(B.subs(s))),expand(simplify(eR[0].subs(s)))
for ph in('sym','br'):
    for fl in('sep','eq'):
        b,_=solve_phase(ph,fl,True); b0,e0=solve_phase(ph,fl,False)
        c=b0.coeff(D1); k=b.coeff(ne); print(ph,fl,'nB=',b,'| full:',b0,'| ne_eq',e0,'| slope',k/c)
b,e=solve_phase('x','eq',False); print('condensate ratio',factor(simplify(b/D1)))
# susceptibility via free energy: mu_{B-L}= potential
X=symbols('X')
print(factor(Rational(1,12)*((121+33*x)/(869+333*x)-Rational(121,869))), 'claimed', factor(-Rational(88,79)*x/(869+333*x)))
import math
for n in(2.45e-10,2.68e-10):
  for g,l in((.38,.13),(.40,.13)):
    K=6*n*2*math.pi**2/45*107; Nc=79/4*math.sqrt(g); out=[(K/Nc)**(1/3)]
    for vT in(1.2,1.5):
        y=vT**2; N=math.sqrt(79/88/869*.5*(g+l*y)*(869+333*y)**2); out.append((K/N)**(1/3))
        N1=math.sqrt(6241/16*(g+l*y)); out.append((K/N1)**(1/3))
    print(n,g,['%.3e'%z for z in out],'muBL/T',11/79*Nc)
