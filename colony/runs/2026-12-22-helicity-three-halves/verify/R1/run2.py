from own import *
OD=[b for b in range(64) if bin(b).count('1')%2==1]
def rank(rows):
    rows=[dict(r) for r in rows if r]; rk=0; piv={}
    for r in rows:
        while r:
            k=min(r)
            if k in piv:
                p=piv[k]; c=r[k]
                for j,v in p.items():
                    w=r.get(j,0)-c*v
                    if w: r[j]=w
                    else: r.pop(j,None)
            else:
                c=r[k]; piv[k]={j:v/c for j,v in r.items()}; rk+=1; break
    return rk
up=[{1<<a:F(1)} if a==0 else {1<<a:F(-1)} for a in R]; lo=[{1<<a:F(1)} for a in R]
# reciprocal frame: g^mu = ET g_mu
u=nI
def Sflat(P,dP,uon=1):   # P[l], dP[n][l]
    out=[]
    for m in R:
        acc={}
        for n in R:
            for l in R:
                if len({m,n,l})==3: acc=add(acc,mul(tri(up[m],up[n],up[l]),dP[n][l]))
        for l in R:
            if l!=m and uon: acc=add(acc,sc(-1,mul(u,up[m],up[l],P[l])))
        out.append(acc)
    return out
# (a) rho=0, flat: is Psi=d chi (not D chi) a solution?  chi linear: chi = x^l c_l; at x=0 P_l=c_l, dP=0
c=[{0:F(1)},{3:F(2)},{17:F(1)},{5:F(1)}]
z=[[{} for _ in R] for _ in R]
print('S[d chi] at rho=0 on the flat field:',Sflat(c,z))
# (b) exponential modes exp(k.x), rho=0: dim ker S(k) - dim(gauge) per copy of S^+ (8 real); 32 = 4 copies
def modes(kl,uon):
    rows=[];g=[]
    kn=[F(v) for v in kl]
    for l in R:
        for b in EV:
            P=[{b:F(1)} if j==l else {} for j in R]
            o=Sflat(P,[[sc(kn[n],P[j]) for j in R] for n in R],uon)
            rows.append({(m,q):v for m in R for q,v in o[m].items()})
    for b in EV:
        x={b:F(1)}
        g.append({(m,q):v for m in R for q,v in (add(sc(kn[m],x),sc(F(-uon,2),mul(u,lo[m],x)))).items()})
    return F(4*32-rank(rows)-rank(g),4)
for k in((1,0,0,1),(5,3,4,0),(1,0,0,0),(2,1,0,0)): print('k',k,'modes with u term',modes(k,1),' without',modes(k,0))
# (c) the full space of covariant first-order operators: coefficients in K = span{1,I4,E,I4E}, E=n0^ninf
I4=mul(*lo); E=wd(nO,nI); K=[{0:F(1)},I4,E,mul(I4,E)]
r=Rng(909)
def symm():
    t=[[F(0)]*4 for _ in R]
    for i in R:
        for j in range(i,4): t[i][j]=t[j][i]=r()
    return [add(*[sc(t[i][j],up[j]) for j in R]) for i in R]
Rm=[[{} for _ in R] for _ in R]
A_,B_,C_=symm(),symm(),symm()
L=[[add(wd(A_[i],lo[j]),wd(lo[i],A_[j]),wd(B_[i],C_[j]),wd(C_[i],B_[j])) if i!=j else {} for j in R] for i in R]
Lr=[add(*[gr(mul(up[n],L[n][m]),1) for n in R]) for m in R]; Ls=sum(mul(up[m],Lr[m]).get(0,0) for m in R)
def obs(X,Z,m):
    acc={}
    for n in R:
        for l in R:
            if n!=l:
                f=mul(lo[m],wd(up[n],up[l])); acc=add(acc,mul(X,gr(f,3),L[n][l]),mul(Z,gr(f,1),L[n][l]))
    return sc(F(1,4),acc)
ok=True
for t in range(4):
    X=add(*[sc(r(),k) for k in K]); Z=add(*[sc(r(),k) for k in K])
    for m in R:
        # -1/2 (Z-X)L(a) - 1/4 X tr L a   (L=-E, tr L=-t)
        ok&= obs(X,Z,m)==add(sc(F(-1,2),mul(sub(Z,X),Lr[m])),sc(F(-1,4)*Ls,mul(X,lo[m])))
print('(iii) with coefficients in span{1,I4,n0^ninf,I4 n0^ninf}:',ok,'trace',Ls)
# trilinear covariants: dimension of elements commuting with so(1,3) in V x L2 -> odd part of Cl(2,4)
# (d) counterexample to the last sentence of (vi) for tau != G+Lambda: flat, rho=0, tau=id, eta=0, Psi=D chi
x={0:F(1)}
print('g^mu Psi_mu for Psi=D(1) at flat rho=0 (claimed zero):',add(*[mul(up[m],sc(F(-1,2),mul(u,lo[m],x))) for m in R]))
