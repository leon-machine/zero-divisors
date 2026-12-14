import sys, time
exec(open(sys.argv[0].replace('s2.py','s1.py')).read().split("for g,gp in")[0])
exec("def yuk"+open(sys.argv[0].replace('s2.py','s1.py')).read().split("def yuk")[1].split("# invariance")[0])
def y2mat(ys):
    Ys=[yuk(st.E[a],*ys) for a in range(8)]
    return [[sum((Ys[a][i][j].conj()*Ys[b][i][j]+Ys[b][i][j].conj()*Ys[a][i][j] for i in range(12) for j in range(12)),QI(0)).re/2 for b in range(8)] for a in range(8)]
def betaV(lam,phi,gc,ys,Y2):
    V2,V3,grad=st.derivs(lam,phi)
    trH2=sum(V2[e][f]*V2[e][f] for e in range(8) for f in range(8))
    tphi=[[sum(t[i][j]*phi[j] for j in range(8)) for i in range(8)] for t in gens]
    MV=[[gc[A]*gc[B]*sum(tphi[A][i]*tphi[B][i] for i in range(8)) for B in range(4)] for A in range(4)]
    trMV4=sum(MV[A][B]*MV[B][A] for A in range(4) for B in range(4))
    M=yuk(phi,*ys); MM=st.cmm(M,st.dag(M)); trF=st.ctr(st.cmm(MM,MM))
    G=[[sum(3*gc[A]**2*sum(gens[A][i][m]*gens[A][m][j] for m in range(8)) for A in range(4)) for j in range(8)] for i in range(8)]
    gam=sum(phi[a]*(Y2[a][b]+G[a][b])*grad[b] for a in range(8) for b in range(8))
    return (trH2+3*trMV4-2*trF.re)/2+gam
import random
random.seed(5)
pts=[[F(random.randint(-4,4),random.randint(1,3)) for _ in range(8)] for _ in range(14)]
def solve(A,b):
    n=len(A[0]); M=[r[:]+[x] for r,x in zip(A,b)]
    piv=[];row=0
    for c in range(n):
        p=next((i for i in range(row,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row]
        M[row]=[x/M[row][c] for x in M[row]]
        for i in range(len(M)):
            if i!=row and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[row])]
        piv.append(c); row+=1
    assert len(piv)==n, piv
    resid=[M[i][n] for i in range(row,len(M))]
    return [M[i][n] for i in range(n)],resid
def fit(k,g,gp,ys):
    V=st.build(k,QR,QIm); lam=st.tensor(V)
    gc=(g,g,g,gp); Y2=y2mat(ys)
    A=[st.invariants(p,QR,QIm) for p in pts]; b=[betaV(lam,p,gc,ys,Y2) for p in pts]
    return solve(A,b)
def dpoint(g,gp):
    s,t=g*g,gp*gp
    return [(s+t)/32,(s+t)/32,(s-t)/16,0,0,0,0,0,0,-s/8]
g,gp=F(1),F(1,2)
Z=QI(0)
t0=time.time()
# consistency with stored: ytilde-only: yt=y2 (on conj beta, up), y1 (on conj alpha, down)
k=[F(1,3),F(1,5),F(-1,7),0,0,0,0,F(1,11),F(1,13),F(2,9)]
sol,res=fit(k,g,gp,(Z,QI(F(2,3)),Z,QI(F(1,2))))
print(sol==st.beta1(k,g,gp,F(1,2),F(2,3)),res, time.time()-t0)
# D point, covariant y, ytilde
for y,yt in [(QI(F(1,2)),QI(F(2,3))),(QI(F(1,2),F(1,3)),QI(F(2,3),F(-1,5))),(QI(F(1)),QI(F(0))),(QI(0),QI(1)),(QI(1),QI(1)),(QI(1),QI(0,1)),(QI(2),QI(1)),(QI(1),QI(2))]:
    sol,res=fit(dpoint(g,gp),g,gp,(y,yt,y,yt))
    b0=st.beta1(dpoint(g,gp),g,gp,F(0),F(0))
    print(y,yt,[str(a-b) for a,b in zip(sol,b0)],set(res))
