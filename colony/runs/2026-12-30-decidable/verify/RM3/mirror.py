"""Slopes of the mirror conversion by my own route: Lagrange multipliers with SM chemical potentials, exact."""
from sympy import *
# unbroken: mu for q,u,d (flavour-universal), l_i,e_i,H. n = g*mu (fermion chi 1 per dof, boson 2)
def solve_phase(broken, sep=True, eqe=False):
    # y: n_eR(first gen) free, its pairing off. returns n_B/n_{B-L}(slope normalised)
    q=symbols('q'); l=symbols('l0:3'); e=symbols('e0:3'); h=symbols('h'); W=symbols('W')
    a,ye=symbols('a ye'); D=symbols('d0:3')
    if not broken:
        u=q+h; d=q-h
        nB=3*(2*q+u+d)            # x (1/3 *3 colours) *Nf
        nL=[2*l[i]+e[i] for i in range(3)]
        Y=3*3*(2*q*Rational(1,6)+u*Rational(2,3)-d*Rational(1,3))+sum(-l[i]*2*Rational(1,2)-e[i] for i in range(3))+2*2*h*Rational(1,2)
        eqs=[3*3*q+sum(l),Y]
        react=[Eq(e[i],l[i]-h) for i in range(3)]
        unk=[q,h,*l,*e]
    else:
        # mu_W-: d=u+W ; e_iL = nu_i + W; Higgs condensate: uL=uR, dL=dR, eL=eR mu_0=0
        u=q; d=q+W
        nB=3*(2*u+2*d); nL=[l[i]+(l[i]+W)+e[i] for i in range(3)]
        Q=3*3*(2*u*Rational(2,3)-2*d*Rational(1,3))-sum((l[i]+W)+e[i] for i in range(3))-2*3*W  # W-: 3 dof boson factor 2
        eqs=[3*(u+2*d)+sum(l),Q]
        react=[Eq(e[i],l[i]+W) for i in range(3)]
        unk=[q,W,*l,*e]
    def sol(free_e, val=None, Dv=None):
        E=list(eqs)
        R=[r for i,r in enumerate(react) if not(free_e and i==0)]
        if free_e: E.append(e[0]-val)
        if sep: E+= [nB/3-nL[i]-Dv[i] for i in range(3)]
        else: E+= [nB-sum(nL)-1, l[0]-l[1], l[1]-l[2]]
        s=solve(E+R,unk,dict=True)[0]; return s
    Dv=[Rational(1,3)]*3
    s0=sol(False,Dv=Dv); n0=s0[e[0]]; B0=nB.subs(s0)
    s1=sol(True,n0+1,Dv); B1=nB.subs(s1)
    Dv2=[Rational(1,2),Rational(1,5),Rational(3,10)]; t0=sol(False,Dv=Dv2); t1=sol(True,t0[e[0]]+1,Dv2)
    return B0,n0,(B1-B0)/B0,((nB.subs(t1)-nB.subs(t0))/B0)
for b in (False,True):
    for s in (True,False): print('broken' if b else 'unbroken','separate' if s else 'equilibrated',solve_phase(b,s))
