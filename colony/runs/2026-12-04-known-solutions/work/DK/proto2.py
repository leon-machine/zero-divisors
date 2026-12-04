import sys; sys.path.insert(0,'/home/claude/phys-graph/lib')
from fractions import Fraction as F
import itertools as it
import GA
SQ=GA.sig(1,3); ETA=[1,-1,-1,-1]
def vec(c): return GA.add(*[GA.scal(F(c[m]),GA.gen(m)) for m in range(4)])
def dot(u,w): return GA.dot(u,w,SQ)
def mul(*xs):
    r=xs[0]
    for x in xs[1:]: r=GA.mul(r,x,SQ)
    return r
E=[GA.gen(m) for m in range(4)]; RE=[GA.scal(ETA[m],E[m]) for m in range(4)]
# Dirac line, annihilation channel (stored instance)
p=vec([5,1,2,2]); pp=vec([-5,1,2,2]); m=4
k1=vec([5,3,4,0]); k2=vec([5,-3,-4,0])
q2=2*dot(k1,k2)
def proj(G): return mul(GA.add(pp,GA.sc(m)),G,GA.add(p,GA.sc(m)))
def G1(u,w): return GA.scal(F(1)/(-2*dot(p,k1)), mul(w,GA.add(GA.sub(p,k1),GA.sc(m)),u))
def G2(u,w): return GA.scal(F(1)/(-2*dot(p,k2)), mul(u,GA.add(GA.sub(p,k2),GA.sc(m)),w))
def Vv(u,w): return GA.add(GA.scal(dot(u,w),GA.sub(k1,k2)), GA.scal(dot(u,GA.add(k1,GA.scal(2,k2))),w), GA.scal(-dot(w,GA.add(GA.scal(2,k1),k2)),u))
def GS(u,w,nu=0): return GA.add(GA.scal(F(1,2),GA.add(G1(u,w),G2(u,w))), GA.sc(-nu*dot(u,w)))
def GA_(u,w,lam): return GA.add(GA.scal(F(1,2),GA.sub(G2(u,w),G1(u,w))), GA.scal(F(lam)/q2,Vv(u,w)))
print('sym closed:', all(proj(GS(k1,w))=={} and proj(GS(w,k2))=={} for w in E))
print('seagull nu=1:', [proj(GS(k1,w,1)) for w in E][:1])
for lam in (-1,0,1):
    al = proj(GA.scal(F(1)/q2,k2)); be=GA.neg(al)
    ok1 = all(GA.eq(proj(GA_(k1,w,lam)), GA.scal(-dot(k2,w),al)) for w in E)
    ok2 = all(GA.eq(proj(GA_(w,k2,lam)), GA.scal(dot(k1,w),be)) for w in E)
    print(lam, ok1, ok2)
# norm identity per blade functional
al = proj(GA.scal(F(1)/q2,k2)); be=GA.neg(al)
e1=E[3]; e2=GA.scal(F(1,5),vec([0,4,-3,0]))
blades=GA.all_blades(4)
def comp(x,b): return x.get(b,F(0))
Mfull={(mu,nu):proj(GA_(E[mu],E[nu],-1)) for mu in range(4) for nu in range(4)}
ok=True; tot=F(0); tot_all=F(0)
for b in blades:
    MM=sum(ETA[mu]*ETA[nu]*comp(Mfull[(mu,nu)],b)**2 for mu in range(4) for nu in range(4))
    tr=sum(comp(proj(GA_(x,y,-1)),b)**2 for x in (e1,e2) for y in (e1,e2))
    lhs=MM+2*comp(al,b)*comp(be,b)
    ok = ok and lhs==tr
    tot+=tr; tot_all+=MM
print('norm identity per blade:', ok, 'transverse total', tot, 'all-pol total', tot_all)
