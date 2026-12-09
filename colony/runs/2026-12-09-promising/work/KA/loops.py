# scratch (not a store check): log coefficients of one-loop pure-gauge functions by second variation,
# su(2) colour (C_A = 2), Euclidean form, order-2 jets in eps (external momenta scaled by eps), 24-cell design.
from fractions import Fraction as F
from itertools import permutations, product
N=3
class J:
    __slots__=('c',)
    def __init__(s,c): s.c=tuple(c)
    @staticmethod
    def of(x):
        return x if isinstance(x,J) else J((F(x),)+(F(0),)*(N-1))
    def __add__(s,o): o=J.of(o); return J(a+b for a,b in zip(s.c,o.c))
    __radd__=__add__
    def __neg__(s): return J(-a for a in s.c)
    def __sub__(s,o): return s+(-J.of(o))
    def __rsub__(s,o): return J.of(o)-s
    def __mul__(s,o):
        o=J.of(o); r=[F(0)]*N
        for i,a in enumerate(s.c):
            if a==0: continue
            for j,b in enumerate(o.c):
                if i+j<N: r[i+j]+=a*b
        return J(r)
    __rmul__=__mul__
    def inv(s):
        a0=s.c[0]; r=[F(1)/a0]+[F(0)]*(N-1)
        for n in range(1,N):
            r[n]=-sum(s.c[i]*r[n-i] for i in range(1,n+1))/a0
        return J(r)
EPS=J((F(0),F(1),F(0)))
def dot(u,v):
    r=J.of(0)
    for x,y in zip(u,v): r=r+J.of(x)*J.of(y)
    return r
def vadd(*vs): return tuple(sum((J.of(v[i]) for v in vs),J.of(0)) for i in range(4))
def vsc(c,v): return tuple(J.of(c)*J.of(x) for x in v)
def vsub(u,v): return vadd(u,vsc(-1,v))
E=[tuple(1 if i==j else 0 for j in range(4)) for i in range(4)]
def V(u1,k1,u2,k2,u3,k3):
    return dot(u1,u2)*dot(vsub(k1,k2),u3)+dot(u2,u3)*dot(vsub(k2,k3),u1)+dot(u3,u1)*dot(vsub(k3,k1),u2)
def eps3(a,b,c):
    if len({a,b,c})<3: return 0
    return 1 if (a,b,c) in ((0,1,2),(1,2,0),(2,0,1)) else -1
NC=3
def C4(l1,l2,l3,l4):
    # legs (colour, pol)
    (a1,u1),(a2,u2),(a3,u3),(a4,u4)=l1,l2,l3,l4
    def ff(a,b,c,d): return sum(eps3(a,b,e)*eps3(c,d,e) for e in range(NC))
    return (ff(a1,a2,a3,a4)*(dot(u1,u3)*dot(u2,u4)-dot(u1,u4)*dot(u2,u3))
           +ff(a1,a3,a2,a4)*(dot(u1,u2)*dot(u3,u4)-dot(u1,u4)*dot(u2,u3))
           +ff(a1,a4,a2,a3)*(dot(u1,u2)*dot(u3,u4)-dot(u1,u3)*dot(u2,u4)))
IDX=[(c,g) for c in range(NC) for g in range(4)]
def c3mat(B,lin):
    a,u,k=B; lout=vadd(lin,k)
    return [[eps3(a,c,d)*V(u,k,E[g],lin,E[dl],vsc(-1,lout)) for (c,g) in IDX] for (d,dl) in IDX]   # [out][in]
def k2mat(B1,B2):
    return [[C4((B1[0],B1[1]),(B2[0],B2[1]),(c,E[g]),(d,E[dl])) for (c,g) in IDX] for (d,dl) in IDX]
def m1mat(B,lin):
    a,u,k=B; lout=vadd(lin,k)
    return [[eps3(d,a,c)*dot(lout,u) for c in range(NC)] for d in range(NC)]
def mm(A,B):
    n=len(A); m=len(B[0]); r=[]
    for i in range(n):
        row=[]
        for j in range(m):
            s=J.of(0)
            for t in range(len(B)):
                x=A[i][t]; y=B[t][j]
                if isinstance(x,int) and x==0: continue
                if isinstance(y,int) and y==0: continue
                s=s+J.of(x)*J.of(y)
            row.append(s)
        r.append(row)
    return r
def tr(A): 
    s=J.of(0)
    for i in range(len(A)): s=s+J.of(A[i][i])
    return s
def G(l): return dot(l,l).inv()
DESIGN=[]
for i in range(4):
    for j in range(i+1,4):
        for si in (1,-1):
            for sj in (1,-1):
                v=[0]*4; v[i]=si; v[j]=sj; DESIGN.append(tuple(v))
def avg(fn,order):
    # average over the sphere of the eps^order coefficient, times |l|^4 (degree -4 part), l on the 24-cell (|l|^2=2)
    s=F(0)
    for l in DESIGN:
        s+=fn(l).c[order]*4
    return s/len(DESIGN)
def two_point(B1,B2,parts=('g','t','gh')):
    def fn(l):
        k=B1[2]; r=J.of(0)
        if 'g' in parts:
            r=r+F(1,2)*tr(mm(c3mat(B2,vadd(l,k)),c3mat(B1,l)))*G(l)*G(vadd(l,k))
        if 't' in parts:
            r=r+F(1,2)*tr(k2mat(B1,B2))*G(l)
        if 'gh' in parts:
            r=r+tr(mm(m1mat(B2,vadd(l,k)),m1mat(B1,l)))*G(l)*G(vadd(l,k))*(-1)   # +(1/2)Tr((G M1)^2)*2 with (-i)^2
        return r
    return avg(fn,2)
def three_point(Bs,parts=('tri','sw','gh')):
    def fn(l):
        r=J.of(0)
        for (i,j,m) in permutations(range(3)):
            l1=vadd(l,Bs[i][2]); l2=vadd(l1,Bs[j][2])
            if 'tri' in parts:
                r=r-F(1,6)*tr(mm(mm(c3mat(Bs[m],l2),c3mat(Bs[j],l1)),c3mat(Bs[i],l)))*G(l)*G(l1)*G(l2)
            if 'gh' in parts:
                r=r+F(1,3)*tr(mm(mm(m1mat(Bs[m],l2),m1mat(Bs[j],l1)),m1mat(Bs[i],l)))*G(l)*G(l1)*G(l2)
        if 'sw' in parts:
            for i in range(3):
                j,m=[x for x in range(3) if x!=i]
                l1=vadd(l,Bs[i][2])
                r=r-F(1,2)*tr(mm(k2mat(Bs[j],Bs[m]),c3mat(Bs[i],l)))*G(l)*G(l1)
        return r
    return avg(fn,1)
if __name__=="__main__":
    k=(F(1),F(2),F(-1),F(3)); ke=vsc(EPS,k); mk=vsc(-1,ke)
    u=(F(2),F(0),F(1),F(1)); w=(F(1),F(-1),F(3),F(2))
    K2=sum(x*x for x in k); ku=sum(x*y for x,y in zip(k,u)); kw=sum(x*y for x,y in zip(k,w)); uw=sum(x*y for x,y in zip(u,w))
    for parts in (('g','t'),('gh',),('g','t','gh')):
        v=two_point((0,u,ke),(0,w,mk),parts)
        # solve c1*K2*uw + c2*ku*kw with a second polarisation choice
        u2=(F(0),F(1),F(1),F(-2)); w2=(F(3),F(1),F(0),F(1))
        v2=two_point((0,u2,ke),(0,w2,mk),parts)
        a11=K2*uw; a12=ku*kw
        ku2=sum(x*y for x,y in zip(k,u2)); kw2=sum(x*y for x,y in zip(k,w2)); uw2=sum(x*y for x,y in zip(u2,w2))
        a21=K2*uw2; a22=ku2*kw2
        det=a11*a22-a12*a21
        c1=(v*a22-a12*v2)/det; c2=(a11*v2-a21*v)/det
        print(parts,"c1,c2 per C_A:",c1/2,c2/2)
    # three point
    k1=(F(1),F(2),F(-1),F(3)); k2=(F(2),F(-1),F(1),F(1)); k3=tuple(-a-b for a,b in zip(k1,k2))
    us=[(F(2),F(0),F(1),F(1)),(F(1),F(-1),F(3),F(2)),(F(0),F(1),F(1),F(-2))]
    Bs=[(0,us[0],vsc(EPS,k1)),(1,us[1],vsc(EPS,k2)),(2,us[2],vsc(EPS,k3))]
    tree=eps3(0,1,2)*V(us[0],k1,us[1],k2,us[2],k3).c[0]
    for parts in (('tri',),('sw',),('gh',),('tri','sw','gh')):
        v=three_point(Bs,parts)
        print(parts,"three-point log / tree, per C_A:",v/tree/2)
