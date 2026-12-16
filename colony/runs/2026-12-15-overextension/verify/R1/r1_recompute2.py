import sys; sys.path.insert(0,'/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import product, combinations
import GA
def G(x,y): return sum(a*b for a,b in zip(x,y))-sum(x)*sum(y)
def e2(x): return sum(x[i]*x[j] for i,j in combinations(range(len(x)),2))
# identity on a box d=4
ok=all(G(x,x)==-2*e2(x) for x in product(range(-3,4),repeat=4)); print('G=-2e2 d=4 box',ok)
# reflection compatibility, d=4, all roots in box
d=4; sq=[1]*d
def blade(S): return {tuple(sorted(S)):F(1)} if S else {():F(1)}
def S(x): return tuple(i for i in range(d) if x[i]%2)
bad=0; nroots=0
for r in product(range(-2,3),repeat=d):
    Qr=-e2(r)
    if Qr not in (1,-1): continue
    nroots+=1
    eR=blade(S(r)); one=GA.sc(1)
    assert GA.eq(GA.mul(eR,eR,sq),GA.sc(-1))
    L=GA.add(one,eR); Rr=GA.sub(one,eR)
    for x in product(range(-1,3),repeat=d):
        sx=tuple(a - F(G(x,r),Qr)*b for a,b in zip(x,r))
        assert all(v.denominator==1 for v in sx)
        lhs=blade(S(tuple(int(v) for v in sx)))
        rhs=GA.scal(F(1,2),GA.mul(GA.mul(L,blade(S(x)),sq),Rr,sq))
        if not (GA.eq(lhs,rhs) or GA.eq(lhs,GA.neg(rhs))): bad+=1
print('d=4 roots',nroots,'failures',bad)
# blade forms on F2^3 for Cl(p,q): q(S)=C(|S|,2)+#neg in S
def bform(neg):
    return {Sv: (bin(sum(1<<i for i in range(3) if Sv[i])).count('1')*(bin(sum(1<<i for i in range(3) if Sv[i])).count('1')-1)//2 + sum(Sv[i] for i in neg))%2 for Sv in product((0,1),repeat=3)}
def gauss(f): return sum((-1)**v for v in f.values())
def radinfo(f):
    def b(x,y): 
        s=tuple((a+c)%2 for a,c in zip(x,y)); return (f[s]-f[x]-f[y])%2
    rad=[x for x in f if all(b(x,y)==0 for y in f)]
    return len(rad), [f[x] for x in rad if any(x)]
for name,neg in [('Cl30',[]),('Cl12',[1,2]),('Cl21',[2]),('Cl03',[0,1,2])]:
    f=bform(neg); print(name,'gauss',gauss(f),'rad',radinfo(f))
# DeWitt form mod 2 on L/2L
fD={x:(-e2(x))%2 for x in product((0,1),repeat=3)}
print('DeWitt mod2: gauss',gauss(fD),'rad',radinfo(fD), 'equal to Cl30 form', fD==bform([]))
# count forms equivalent: 64 forms sum_{i<=j} c_ij x_i x_j, GL3(F2) action
import itertools
mats=[M for M in product((0,1),repeat=9) if (lambda m:( m[0]*(m[4]*m[8]+m[5]*m[7])+m[1]*(m[3]*m[8]+m[5]*m[6])+m[2]*(m[3]*m[7]+m[4]*m[6]))%2)(M)==1]
vecs=list(product((0,1),repeat=3))
def apply(M,x): return tuple(sum(M[3*i+j]*x[j] for j in range(3))%2 for i in range(3))
pairs=[(i,j) for i in range(3) for j in range(i,3)]
forms=[]
for c in product((0,1),repeat=6):
    forms.append(tuple(sum(cc*x[i]*x[j] for cc,(i,j) in zip(c,pairs))%2 for x in vecs))
fq=tuple(fD[x] for x in vecs)
orbit={tuple(fq[vecs.index(apply(M,x))] for x in vecs) for M in mats}
print('GL3F2 size',len(mats),'orbit of q',len(orbit))
# index of Cl_Z(2,1) of frame inside A_L (computed in coordinates of Cl(S) w.r.t. frame e,ep,em)
sq3=[1,1,-1]
e={(0,):F(1)}; ep={(1,):F(1)}; em={(2,):F(1)}
v=GA.scal(F(1,2),GA.sub(em,ep)); w=GA.scal(F(-1,2),GA.add(ep,em))  # v=t2,w=-t3 : e+=-(v+w), e-=v-w
print('v^2,w^2,vw+wv', GA.mul(v,v,sq3), GA.mul(w,w,sq3), GA.add(GA.mul(v,w,sq3),GA.mul(w,v,sq3)))
blades=[(),(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
def coords(x): return [x.get(b,F(0)) for b in blades]
AL=[GA.mul(a,b,sq3) for a in (GA.sc(1),e) for b in (GA.sc(1),v,w,GA.mul(v,w,sq3))]
CZ=[GA.mul(GA.mul(a,b,sq3),c,sq3) for a in (GA.sc(1),e) for b in (GA.sc(1),ep) for c in (GA.sc(1),em)]
# express CZ in AL basis; index = |det|
import copy
def solve(A,bv):
    n=len(A); M=[[A[j][i] for j in range(n)]+[bv[i]] for i in range(n)]
    for c in range(n):
        r=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[r]=M[r],M[c]
        M[c]=[x/M[c][c] for x in M[c]]
        for r in range(n):
            if r!=c: M[r]=[x-M[r][c]*y for x,y in zip(M[r],M[c])]
    return [M[i][n] for i in range(n)]
ALc=[coords(x) for x in AL]
T=[solve(ALc,coords(x)) for x in CZ]
print('CZ in AL coords integral', all(t.denominator==1 for row in T for t in row))
def det(M):
    M=[row[:] for row in M]; n=len(M); dd=F(1)
    for c in range(n):
        r=next((r for r in range(c,n) if M[r][c]!=0),None)
        if r is None: return 0
        if r!=c: M[c],M[r]=M[r],M[c]; dd=-dd
        dd*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return dd
print('index of Cl_Z(2,1) of frame in A_L', abs(det(T)))
