"""R2 own code for the mirror entity.  GA.py / gtg.py only for the Clifford product and jets."""
import sys; sys.path.insert(0,"/home/claude/zero-divisors/lib")
from fractions import Fraction as F
import random, itertools, GA, gtg
from gtg import Jet
random.seed(3)
SQ=(1,-1,-1,-1,1,-1); SR=tuple(-x for x in SQ); H=F(1,2)
r=lambda:F(random.randint(-6,6),random.randint(1,4))
no={(4,):H,(5,):H}; ni={(4,):F(1),(5,):F(-1)}
S=GA.scal; A=GA.add; N=GA.neg
br=lambda a,b,sq:S(H,GA.sub(GA.mul(a,b,sq),GA.mul(b,a,sq)))
def wedge(*x):
    o=GA.sc(1)
    for y in x:o=GA.mul(o,y,(0,)*6)
    return o
def conn(Om,g,n0,ninf,rho): return GA.sub(Om,wedge(A(ninf,S(-rho,n0)),g))
def Iof(n0,ninf,rho): return A(ninf,S(rho,n0))
rho=F(3,5)
# connection as a one-form with first derivatives: random values A_m, dA[m][n]=d_m A_n of the pair (Om,g)
Om=[{(i,j):r() for i in range(4) for j in range(i+1,4)} for m in range(4)]
g=[{(i,):r() for i in range(4)} for m in range(4)]
dOm=[[{(i,j):r() for i in range(4) for j in range(i+1,4)} for n in range(4)] for m in range(4)]
dg=[[{(i,):r() for i in range(4)} for n in range(4)] for m in range(4)]
def field_strength(sgO,sgg,n0,ninf,rh,sq):
    a=[conn(S(sgO,Om[m]),S(sgg,g[m]),n0,ninf,rh) for m in range(4)]
    d=lambda m,n:conn(S(sgO,dOm[m][n]),S(sgg,dg[m][n]),n0,ninf,rh)
    return a,{(m,n):A(d(m,n),N(d(n,m)),br(a[m],a[n],sq)) for m in range(4) for n in range(m+1,4)}
def eps(I,V,Fs,vol):
    t=F(0)
    for a,b,s in (((0,1),(2,3),1),((0,2),(1,3),-1),((0,3),(1,2),1)):
        t+=s*wedge(I,V,Fs[a],Fs[b]).get(tuple(range(6)),F(0))
    return t/vol
towers={"this":(1,1,no,ni,rho,SQ),"R1":(-1,1,no,N(ni),-rho,SR),"R2":(-1,-1,N(no),ni,-rho,SR),
        "R2 of the stored Remark (frame NOT reversed)":(-1,1,N(no),ni,-rho,SR)}
base=None
for nm,(so,sg,n0,nn,rh,sq) in towers.items():
    a,Fs=field_strength(so,sg,n0,nn,rh,sq); I=Iof(n0,nn,rh); V=A(n0,S(-1/(2*rh),I)); QI=GA.dot(I,I,sq)
    fr=1
    # own orientation element: e0..e3 own frame (sign sg), e4'=n0'+ninf'/2, e5'=n0'-ninf'/2
    own=wedge(*[S(sg,GA.gen(i)) for i in range(4)],A(n0,S(H,nn)),A(n0,S(-H,nn)))[tuple(range(6))]
    val=eps(I,V,Fs,1)/QI
    if base is None: base=(a,Fs,val)
    same_der=all(GA.eq(br(a[m],GA.gen(i),sq),br(base[0][m],GA.gen(i),SQ)) for m in range(4) for i in range(6))
    mF=all(GA.eq(Fs[k],N(base[1][k])) for k in Fs)
    print(nm,"| same derivative:",same_der,"| F'=-F:",mF,"| functional/this, fixed element:",val/base[2],"| own element e0'..e5' :",own,"| Q(I)",QI)
# R2 = -R1 on R^6: the readings differ by Ad(I6)
I6=GA.gen(0)
for i in range(1,6): I6=GA.mul(I6,GA.gen(i),SR)
inv=S(1/GA.mul(I6,I6,SR)[()],I6)
Ad=lambda x:GA.mul(GA.mul(I6,x,SR),inv,SR)
print("Ad(I6) maps R1 labels to R2 labels:",GA.eq(Ad(no),N(no)),GA.eq(Ad(N(ni)),ni),GA.eq(Ad(g[0]),N(g[0])),"and fixes bivectors:",GA.eq(Ad(Om[0]),Om[0]))
# (iii) curvature by own route: ordinary metric tensors, g and -g, from the jet of a metric; store sign cal R = - Ric
n=4
g0=[[F(SQ[i]) if i==j else F(0) for j in range(4)] for i in range(4)]
for i in range(4):
    for j in range(i,4):
        x=F(random.randint(-2,2),7); g0[i][j]+=x
        if i!=j:g0[j][i]+=x
def symm(): 
    m=[[F(0)]*4 for _ in range(4)]
    for i in range(4):
        for j in range(i,4): m[i][j]=m[j][i]=r()
    return m
d1=[symm() for _ in range(4)]; d2=[[None]*4 for _ in range(4)]
for a_ in range(4):
    for b_ in range(a_,4): d2[a_][b_]=d2[b_][a_]=symm()
def inv4(m):
    M=[row[:]+[F(int(i==j)) for j in range(4)] for i,row in enumerate(m)]
    for c in range(4):
        p=next(i for i in range(c,4) if M[i][c]); M[c],M[p]=M[p],M[c]; q=M[c][c]; M[c]=[x/q for x in M[c]]
        for i in range(4):
            if i!=c and M[i][c]: M[i]=[x-M[i][c]*y for x,y in zip(M[i],M[c])]
    return [row[4:] for row in M]
R4=range(4)
def ricci(s):
    G=[[s*x for x in w] for w in g0]; D1=[[[s*x for x in w] for w in m] for m in d1]; D2=[[[[s*x for x in w] for w in m] for m in k] for k in d2]
    U=inv4(G); dU=[[[-sum(U[a][p]*D1[c][p][q]*U[q][b] for p in R4 for q in R4) for b in R4] for a in R4] for c in R4]
    low=lambda p,m,q:H*(D1[m][p][q]+D1[q][p][m]-D1[p][m][q])
    dlow=lambda c,p,m,q:H*(D2[c][m][p][q]+D2[c][q][p][m]-D2[c][p][m][q])
    Ga=[[[sum(U[a][p]*low(p,m,q) for p in R4) for q in R4] for m in R4] for a in R4]
    dG=lambda c,a,m,q:sum(dU[c][a][p]*low(p,m,q)+U[a][p]*dlow(c,p,m,q) for p in R4)
    Ric=[[sum(dG(a,a,m,q)-dG(q,a,m,a)+sum(Ga[a][a][p]*Ga[p][m][q]-Ga[a][q][p]*Ga[p][m][a] for p in R4) for a in R4) for q in R4] for m in R4]
    sca=sum(U[i][j]*Ric[i][j] for i in R4 for j in R4)
    return Ric,sca,[[Ric[i][j]-H*sca*G[i][j] for j in R4] for i in R4]
x,y=ricci(1),ricci(-1)
print("metric route: Ricci form same",x[0]==y[0],"; scalar flips",x[1]==-y[1]!=0,"; Einstein form same",x[2]==y[2])
# sign of the display in proof (iii): g_mu.(g^k . B_kn) vs g^k.(B_kn x g_mu)
B={(k):{(i,j):r() for i in range(4) for j in range(i+1,4)} for k in range(4)}
S4=SQ[:4]; e=[GA.gen(i) for i in range(4)]; er=[S(F(1,S4[i]),e[i]) for i in range(4)]
con=lambda v,b:br(v,b,S4)
lhs=[sum(GA.dot(e[m],con(er[k],B[k]),S4) for k in range(4)) for m in range(4)]
rhs=[sum(GA.dot(er[k],br(B[k],e[m],S4),S4) for k in range(4)) for m in range(4)]
print("proof display: lhs = -rhs ?",lhs==[-t for t in rhs]," lhs = +rhs ?",lhs==rhs)
