import sys; sys.path.insert(0,'/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA, gtg
from gtg import Jet, m_add, m_mul, m_scal, m_neg, m_sub, m_val, m_d
D=4; SQ=(1,-1,-1,-1,1,-1); S4=gtg.S13
seed=[7]
def r(n=3):
    seed[0]=(seed[0]*1103515245+12345)%(2**31); return F((seed[0]>>8)%(2*n+1)-n)
def quad(v0,scale=1):
    X=[Jet.var(i,0,D,2) for i in range(D)]
    j=Jet.const(v0,D)
    for i in range(D):
        j=j+X[i]*r()*F(1,3)
        for k in range(i,D): j=j+X[i]*X[k]*r()*F(1,2)
    return j
def field():
    TH=[[quad(1 if a==m else 0) for m in range(D)] for a in range(D)]
    return gtg.Field(TH)
no={(4,):F(1,2),(5,):F(1,2)}; ni={(4,):F(1),(5,):F(-1)}
print('no.ninf', gtg.sym(no,ni,SQ), m_mul(no,no,SQ), m_mul(ni,ni,SQ))
def ident(f,rho,conn='rho'):
    # A_mu = Omega_mu - u ^ g_mu , u=ninf-rho no
    u=m_add(ni,m_scal(-rho,no))
    A=[m_add(f.Om[m],m_neg(gtg.wedge(u,f.g[m],SQ))) for m in range(D)]
    return u,A
def covd(A,mu,M): return m_add(m_d(M,mu),m_scal(F(1,2),m_mul(A[mu],M,SQ)))
def rec(f):
    HJ=f.hb_matrix_jet()
    # g^mu = sum_a HJ[mu][a] gamma^a (reciprocal)
    return [m_add(*[m_scal(HJ[m][a],GA.scal(S4[a],GA.gen(a))) for a in range(D)]) for m in range(D)]
def tri(R,i,j,k):
    return gtg.outer(gtg.wedge(R[i],R[j],SQ),R[k],SQ) if len({i,j,k})==3 else {}
def Sop(f,A,Psi,G=None):
    G=rec(f)
    out=[]
    for m in range(D):
        acc={}
        for n in range(D):
            for l in range(D):
                if len({m,n,l})==3: acc=m_add(acc,m_mul(tri(G,m,n,l),covd(A,n,Psi[l]),SQ))
        out.append(acc)
    return out,G
def spin(order=2):
    bl=[(),(0,1),(2,4),(1,2,3,5),(0,4),(3,5)]
    return {b:quad(r()) for b in bl}
f=field(); print('torsion free',f.torsion_free())
rho=F(2,3); lam=6*rho
u,A=ident(f,rho)
Rc=f.curvature()
chi=spin()
Psi=[covd(A,m,chi) for m in range(D)]
S,G=Sop(f,A,Psi)
Hi=f.hb_matrix()
for m in range(D):
    gm=m_val(G[m]); v=gtg.einstein_residual(Rc,gm,lam)
    rhs=m_mul(v,m_val(chi),SQ); lhs=m_val(S[m])
    for c in (F(1,2),F(-1,2)):
        if m_sub(lhs,m_scal(c,rhs))=={}: print(m,'S[Dchi]^mu = %s (G+L)(g^mu) chi'%c, bool(rhs))
# divergence identity
Psi=[spin() for m in range(D)]
S,G=Sop(f,A,Psi)
acc={}
for m in range(D):
    acc=m_add(acc,m_d(S[m],m),m_scal(F(1,2),m_mul(f.Om[m],S[m],SQ)))
    # connection coefficient of the density: Gamma^nu_{mu nu} S^mu handled by det
gd=[[gtg.vdot(f.g[a],f.g[b],S4) for b in range(D)] for a in range(D)]
det=None
def jdet(M):
    if len(M)==1: return M[0][0]
    s=Jet.const(0,D)
    for j in range(len(M)):
        s=s+M[0][j]*jdet([row[:j]+row[j+1:] for row in M[1:]])*(-1)**j
    return s
dTH=jdet([[f.TH[a][m] for m in range(D)] for a in range(D)])
dv=dTH.v; dg=dTH.g
acc=m_val(acc); acc=m_add(acc,*[m_scal(dg[m]/dv,m_val(S[m])) for m in range(D)])
for s in (F(1,2),F(-1,2)):
    t=m_add(acc,*[m_scal(s,m_mul(m_mul(u,m_val(f.g[m]),SQ),m_val(S[m]),SQ)) for m in range(D)])
    rhs=m_add(*[m_mul(gtg.einstein_residual(Rc,m_val(G[l]),lam),m_val(Psi[l]),SQ) for l in range(D)])
    for c in (F(1,2),F(-1,2)):
        if m_sub(t,m_scal(c,rhs))=={}: print('div with s=%s: = %s sum (G+L)(g^l)Psi_l'%(s,c))
