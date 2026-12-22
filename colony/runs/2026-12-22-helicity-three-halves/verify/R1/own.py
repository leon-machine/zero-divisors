"""R1 own route, exact Fractions, no GA/gtg: own truncated Taylor series, own bitmask Clifford algebra,
Christoffel symbols and the coordinate Ricci tensor (Omega from Christoffel, curvature from the metric)."""
from fractions import Fraction as F
R=range(4)
SQ=[1,-1,-1,-1,1,-1]; ET=[1,-1,-1,-1]
class J:                                     # truncated Taylor series about 0 in 4 labels, order n
    __slots__=('c','n')
    def __init__(s,c,n): s.c={e:v for e,v in c.items() if v and sum(e)<=n}; s.n=n
    def __add__(s,o):
        o=lift(o); c=dict(s.c)
        for e,v in o.c.items(): c[e]=c.get(e,0)+v
        return J(c,min(s.n,o.n))
    __radd__=__add__
    def __neg__(s): return J({e:-v for e,v in s.c.items()},s.n)
    def __sub__(s,o): return s+(-lift(o))
    def __mul__(s,o):
        o=lift(o); n=min(s.n,o.n); c={}
        for a,p in s.c.items():
            for b,q in o.c.items():
                e=tuple(i+j for i,j in zip(a,b))
                if sum(e)<=n: c[e]=c.get(e,0)+p*q
        return J(c,n)
    __rmul__=__mul__
    def d(s,i):
        assert s.n>=1
        return J({tuple(v-(k==i) for k,v in enumerate(e)):v0*e[i] for e,v0 in s.c.items() if e[i]},s.n-1)
    def v(s): return s.c.get((0,0,0,0),F(0))
    def inv(s):
        a=s.v(); h=(s-a)*(F(-1)/a); r=J({(0,0,0,0):F(1)},s.n); p=r
        for _ in range(s.n): p=p*h; r=r+p
        return r*(1/a)
    def __bool__(s): return bool(s.c)
def lift(o): return o if isinstance(o,J) else J({(0,0,0,0):F(o)},99)
def bm(a,b):
    s=1; c=a>>1; n=0
    while c: n+=bin(c&b).count('1'); c>>=1
    if n&1: s=-1
    for i in range(6):
        if a&b>>i&1 if False else (a&b)>>i&1: s*=SQ[i]
    return a^b,s
def cl(d): return {k:v for k,v in d.items() if v}
def add(*Ms):
    r={}
    for M in Ms:
        for k,v in M.items(): r[k]=(r[k]+v) if k in r else v
    return cl(r)
def sc(c,M): return cl({k:v*c for k,v in M.items()})
def mul(*Ms):
    A=Ms[0]
    for B in Ms[1:]:
        r={}
        for a,p in A.items():
            for b,q in B.items():
                k,s=bm(a,b); t=p*q*s; r[k]=(r[k]+t) if k in r else t
        A=cl(r)
    return A
def sub(A,B): return add(A,sc(-1,B))
def com(A,B): return sc(F(1,2),sub(mul(A,B),mul(B,A)))
def gr(M,g): return {k:v for k,v in M.items() if bin(k).count('1')==g}
def tri(a,b,c): return gr(mul(a,b,c),3)
def wd(a,b): return gr(mul(a,b),2)
nO={16:F(1,2),32:F(1,2)}; nI={16:F(1),32:F(-1)}
def dM(M,m): return cl({k:v.d(m) for k,v in M.items() if isinstance(v,J)})
def at(M): return cl({k:(v.v() if isinstance(v,J) else v) for k,v in M.items()})
class Rng:
    def __init__(s,x): s.x=x
    def __call__(s,n=3): s.x=(s.x*48271)%2147483647; return F(s.x%(2*n+1)-n)
def rp(r,v,n,den=2):
    from itertools import product
    return J({e:(F(v) if sum(e)==0 else r()/den) for e in product(range(n+1),repeat=4) if sum(e)<=n},n)
def matinv(T):                               # jets, Gauss-Jordan
    A=[list(T[i])+[lift(1 if i==j else 0) for j in R] for i in R]
    for i in R:
        p=next(k for k in range(i,4) if A[k][i].v()!=0); A[i],A[p]=A[p],A[i]
        q=A[i][i].inv(); A[i]=[a*q for a in A[i]]
        for k in R:
            if k!=i: f=A[k][i]; A[k]=[a-b*f for a,b in zip(A[k],A[i])]
    return [row[4:] for row in A]
def det(M):
    if len(M)==1: return M[0][0]
    s=lift(0)
    for j in range(len(M)): s=s+M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]])*(-1)**j
    return s
def SUM(it):
    s=lift(0)
    for a in it: s=s+a
    return s
class Fld:
    def __init__(s,T):
        Ti=matinv(T); s.g=g=[[SUM(T[a][m]*T[a][n]*ET[a] for a in R) for n in R] for m in R]
        s.gi=gi=[[SUM(Ti[m][a]*Ti[n][a]*ET[a] for a in R) for n in R] for m in R]; s.det=det(T)
        dg=[[[g[l][m].d(n) for n in R] for m in R] for l in R]
        s.G=G=[[[SUM(gi[k][l]*(dg[l][m][n]+dg[l][n][m]-dg[m][n][l]) for l in R)*F(1,2) for n in R] for m in R] for k in R]
        s.lo=[{1<<a:T[a][m] for a in R} for m in R]; s.up=[{1<<a:Ti[m][a]*ET[a] for a in R} for m in R]
        s.Om=[add(*[sc(F(1,2),wd(sub(add(*[sc(G[k][m][n],s.lo[k]) for k in R]),dM(s.lo[n],m)),s.up[n])) for n in R]) for m in R]
        s.Ric=[[SUM(G[r][a][b].d(r)-G[r][a][r].d(b)+SUM(G[r][r][l]*G[l][a][b]-G[r][b][l]*G[l][a][r] for l in R) for r in R) for b in R] for a in R]
        s.S=SUM(gi[a][b]*s.Ric[a][b] for a in R for b in R)   # coordinate scalar; store scalar is -S
        s.ric=[add(*[sc(SUM(gi[m][a]*s.Ric[a][b] for a in R)*F(-1),s.up[b]) for b in R]) for m in R]  # store calR(g^m)
        s.ein=[add(s.ric[m],sc(s.S*F(1,2),s.up[m])) for m in R]
        s.riclo=[add(*[sc(s.Ric[m][b]*F(-1),s.up[b]) for b in R]) for m in R]
        s.sch=[sc(F(1,2),add(s.riclo[m],sc(s.S*F(1,6),s.lo[m]))) for m in R]
    def D(s,A,m,M): return add(dM(M,m),sc(F(1,2),mul(A[m],M)))
    def A(s,rho):
        u=sub(nI,sc(rho,nO)); return [sub(s.Om[m],mul(u,s.lo[m])) for m in R]
    def AT(s): return [add(s.Om[m],sc(-1,mul(nI,s.lo[m])),mul(nO,s.sch[m])) for m in R]
    def Sop(s,A,P,x=F(1),z=F(0)):
        out=[]
        for m in R:
            acc={}
            for n in R:
                for l in R:
                    if n==l: continue
                    gg=wd(s.up[n],s.up[l]); full=mul(s.up[m],gg)
                    E=add(sc(x,gr(full,3)),sc(z,gr(full,1)))
                    if E: acc=add(acc,mul(E,s.D(A,n,P[l])))
            out.append(acc)
        return out
    def hat(s,rho,S):
        u=sub(nI,sc(rho,nO)); acc={}
        for m in R:
            acc=add(acc,at(dM(S[m],m)),sc(-s.det.d(m).v()/s.det.v()*(-1),at(S[m])),sc(F(1,2),at(mul(add(s.Om[m],mul(u,s.lo[m])),S[m]))))
        return acc
def field(seed,n): 
    r=Rng(seed); return Fld([[rp(r,(1 if a==m else 0)+(F(1,3) if (a,m) in((0,1),(2,3)) else 0),n) for m in R] for a in R]),r
EV=[b for b in range(64) if bin(b).count('1')%2==0]
def spin(r,n): return {b:rp(r,r(),n) for b in EV[::3]}
