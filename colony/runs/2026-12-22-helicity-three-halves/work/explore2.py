import sys; sys.path.insert(0,'/home/claude/zero-divisors/lib'); sys.path.insert(0,'.')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from explore1 import *
def cub(v0,o=3,nz=1):
    X=[Jet.var(i,0,D,o) for i in range(D)]
    j=Jet.const(v0,D)
    for i in range(D):
        j=j+X[i]*r()*F(1,3)
        for k in range(i,D):
            j=j+X[i]*X[k]*r()*F(1,2)
            if o>=3:
                for l in range(k,D): j=j+X[i]*X[k]*X[l]*r()*F(1,2)
    return j
def field3(sparse=None):
    TH=[[cub(1 if a==m else 0) for m in range(D)] for a in range(D)]
    return gtg.Field(TH)
f=field3()
Rj=f.curvature_jet()
def sch_jets(f,Rj):
    ric=[gtg.ricci(Rj,GA.gen(a)) for a in range(D)]
    s=gtg.ricci_scalar(Rj)
    return [m_scal(F(1,2),m_sub(ric[a],m_scal(s*F(1,6),GA.gen(a)))) for a in range(D)],ric,s
P,ric,s=sch_jets(f,Rj)
# Sch(g_mu)
Pm=[m_add(*[m_scal(f.TH[a][m],P[a]) for a in range(D)]) for m in range(D)]
AT=[m_add(f.Om[m],m_neg(gtg.wedge(ni,f.g[m],SQ)),gtg.wedge(no,Pm[m],SQ)) for m in range(D)]
chi=spin()
Psi=[covd(AT,m,chi) for m in range(D)]
S,G=Sop(f,AT,Psi)
# Cotton: C_{nl}=D_n P_l - D_l P_n
C=[[m_val(m_sub(m_add(m_d(Pm[l],n),gtg.comm(f.Om[n],Pm[l],SQ)),m_add(m_d(Pm[n],l),gtg.comm(f.Om[l],Pm[n],SQ)))) for l in range(D)] for n in range(D)]
print('cotton nonzero',any(C[n][l] for n in range(D) for l in range(D)))
Gv=[m_val(x) for x in G]
for m in range(D):
    B=m_add(*[m_scal(gtg.vdot(Gv[m],C[n][l]),gtg.wedge(Gv[n],Gv[l],SQ)) for n in range(D) for l in range(D) if n!=l])
    rhs=m_mul(m_mul(no,B,SQ),m_val(chi),SQ)
    for c in (F(1,4),F(-1,4),F(1,2),F(-1,2)):
        if m_sub(m_val(S[m]),m_scal(c,rhs))=={}: print(m,'tractor: S = %s no B^mu chi'%c,bool(rhs))
# compensator consequence
rho=F(-1,2); lam=6*rho
u,A=ident(f,rho)
Gs=[m_add(ric[a],m_scal(-s*F(1,2)+lam,GA.gen(a))) for a in range(D)]
HJ=f.hb_matrix_jet(); 
Gm=rec(f)
tau=[m_add(*[m_scal(HJ[m][a]*S4[a],Gs[a]) for a in range(D)]) for m in range(D)]   # (G+L)(g^mu) jets
eta=spin(); v=[m_mul(tau[m],eta,SQ) for m in range(D)]
dTH=jdet([[f.TH[a][m] for m in range(D)] for a in range(D)]); dv,dg=dTH.v,dTH.g
lhs=m_add(*[m_val(m_add(m_d(v[m],m),m_scal(F(1,2),m_mul(f.Om[m],v[m],SQ)),m_scal(F(1,2),m_mul(m_mul(u,f.g[m],SQ),v[m],SQ)))) for m in range(D)],*[m_scal(dg[m]/dv,m_val(v[m])) for m in range(D)])
rhs=m_add(*[m_mul(m_val(tau[m]),m_val(covd(A,m,eta)),SQ) for m in range(D)])
print('Dhat(tau eta) = tau(g^mu) D_mu eta :',m_sub(lhs,rhs)=={},bool(rhs))
