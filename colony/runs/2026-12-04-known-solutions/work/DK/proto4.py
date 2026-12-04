import sys; sys.path.insert(0,'/home/claude/phys-graph/lib')
from fractions import Fraction as F
import itertools as it
import GA
SQ=GA.sig(1,3)
def vec(c): return GA.add(*[GA.scal(F(c[m]),GA.gen(m)) for m in range(4)])
def dot(u,w): return GA.dot(u,w,SQ)
def V(ka,ua,kb,ub):
    return GA.add(GA.scal(dot(ua,ub),GA.sub(ka,kb)), GA.scal(dot(ua,GA.add(ka,GA.scal(2,kb))),ub), GA.scal(-dot(ub,GA.add(GA.scal(2,ka),kb)),ua))
def eps(a,b,c):
    if len({a,b,c})<3: return 0
    return 1 if (a,b,c) in [(0,1,2),(1,2,0),(2,0,1)] else -1
def colour(f,a,n):
    cs=sum(f(a[0],a[1],e)*f(a[2],a[3],e) for e in range(n))
    ct=sum(f(a[0],a[2],e)*f(a[1],a[3],e) for e in range(n))
    cu=sum(f(a[0],a[3],e)*f(a[1],a[2],e) for e in range(n))
    return cs,ct,cu
def amp(k,u,c,mu):
    cs,ct,cu=c
    d=lambda i,j: dot(u[i],u[j])
    ex=lambda i,j,l,n: dot(V(k[i],u[i],k[j],u[j]),V(k[l],u[l],k[n],u[n]))/(2*dot(k[i],k[j]))
    A = cs*ex(0,1,2,3)+ct*ex(0,2,1,3)+cu*ex(0,3,1,2)
    A += mu*(cs*(d(0,2)*d(1,3)-d(0,3)*d(1,2)) + ct*(d(0,1)*d(2,3)-d(0,3)*d(1,2)) + cu*(d(0,1)*d(2,3)-d(0,2)*d(1,3)))
    return A
k=[vec([5,3,4,0]),vec([5,-3,-4,0]),vec([-5,3,0,4]),vec([-5,-3,0,-4])]
assert all(dot(x,x)==0 for x in k)
# transverse planes: orth to k_j and kbar_j ; kbar_j = time-reversed spatial
def tplane(kv):
    c=[kv.get((m,),F(0)) for m in range(4)]
    s=c[1:]
    # two spatial vectors orthogonal to s
    import itertools
    cand=[[0]+list(x) for x in ([s[1],-s[0],0],[s[2],0,-s[0]],[0,s[2],-s[1]])]
    out=[]
    for cc in cand:
        v=vec(cc)
        if v and GA.rank_of_vectors(out+[v])==len(out)+1: out.append(v)
        if len(out)==2: break
    return out
T=[[vec([0,0,0,1]),vec([0,4,-3,0])]]*2+[[vec([0,0,1,0]),vec([0,4,0,-3])]]*2
for x,pl in zip(k,T):
    for e in pl: assert dot(x,e)==0 and e.get((0,),F(0))==0
for f,name,n in [(eps,'su2',3)]:
    for mu in (1,2):
        bad=0; tot=0
        for a in it.product(range(n),repeat=4):
            c=colour(f,a,n)
            for e2,e3,e4 in it.product(T[1],T[2],T[3]):
                val=amp(k,[k[0],e2,e3,e4],c,mu)
                tot+=1; bad+= (val!=0)
        print(name,mu,'nonzero',bad,'of',tot)
# non-Jacobi: independent colour factors
for c in [(1,0,0),(0,1,0),(0,0,1),(1,1,0)]:
    vals=[amp(k,[k[0],e2,e3,e4],c,1) for e2,e3,e4 in it.product(T[1],T[2],T[3])]
    print(c, vals[:4])
