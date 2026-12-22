from own import *
import time
t0=time.time()
def eq(A,B): return at(A)==at(B)
for seed,rho in((11,F(3,5)),(23,F(-7,4)),(5,F(0))):
    f,r=field(seed,2); lam=6*rho
    print('torsion-free',all(not at(sub(add(dM(f.lo[n],m),com(f.Om[m],f.lo[n])),add(dM(f.lo[m],n),com(f.Om[n],f.lo[m])))) for m in R for n in R))
    chi=spin(r,2); A=f.A(rho); Dc=[f.D(A,m,chi) for m in R]
    for x,z in((F(1),F(0)),(F(2),F(7)),(F(1),F(1)),(F(1),F(-1)),(F(0),F(1))):
        S=f.Sop(A,Dc,x,z); st=f.S*F(-1)
        ok=all(eq(S[m],add(sc((z-x)/2,mul(sub(f.ric[m],sc(lam,f.up[m])),chi)),sc((st-4*lam)*(x/4),mul(f.up[m],chi)))) for m in R)
        if (x,z)==(1,0): print('(i)',all(eq(S[m],sc(F(-1,2),mul(add(f.ein[m],sc(lam,f.up[m])),chi))) for m in R), bool(at(S[0])))
        print('(iii)',x,z,ok)
    Psi=[spin(r,2) for _ in R]; S=f.Sop(A,Psi)
    rhs=sc(F(-1,2),add(*[mul(add(f.ein[l],sc(lam,f.up[l])),Psi[l]) for l in R]))
    print('(ii)',at(f.hat(rho,S))==at(rhs),bool(at(rhs)),time.time()-t0)
# (v),(vi): third-order fields
f,r=field(77,3); chi=spin(r,2)
AT=f.AT(); S=f.Sop(AT,[f.D(AT,m,chi) for m in R])
Ds=[[add(dM(f.sch[l],n),com(f.Om[n],f.sch[l])) for l in R] for n in R]
C=[[sub(Ds[n][l],Ds[l][n]) for l in R] for n in R]
ok=True
for m in R:
    B=add(*[mul(gr(mul(f.up[m],C[n][l]),0),wd(f.up[n],f.up[l])) for n in R for l in R if n!=l])
    ok&=eq(S[m],sc(F(-1,4),mul(nO,B,chi))); 
print('(v)',ok,bool(at(S[0])),time.time()-t0)
rho=F(2,7);lam=6*rho; tau=[add(f.ein[m],sc(lam,f.up[m])) for m in R]; eta=spin(r,2); A=f.A(rho)
print('(vi) div tau.eta',f.hat(rho,[mul(tau[m],eta) for m in R])==at(add(*[mul(tau[m],f.D(A,m,eta)) for m in R])))
# general tau, not G+Lambda: conserved tau' = tau + c*id : the divergence of the equation is (G+Lam)Psi = tau' D eta, not tau'(D eta - Psi)
