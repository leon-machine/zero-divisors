exec(open("dbg.py").read().split("q,k,m")[0])
from GA import RF
q,k,m=c.P_OFF,c.K,Fr(2)
qk=c.vadd(q,k)
print("120:", c.scalar(c.mul(c.prop(qk,m),c.vec(k),c.prop(q,m))), Fr(2,11)-Fr(2,23))
n=(1,0,0,0)
for kk_ in [c.K,(3,1,0,2),(2,-5,1,1)]:
    co=c.coulomb_line(n,kk_); print("174:", sum(co(e,e) for e in [(0,1,0,0),(0,0,1,0),(0,0,0,1)]), Fr(2)/c.dot(kk_,kk_))
print("182:", c.c_coulomb(n,c.K), c.dot(c.K,c.K), c.dot(c.K,n))
# 230
M=c.M; P_ON=c.P_ON; K=c.K; kv=c.vec(K)
h=(0,0,1,0); proj=c.shell(P_ON,M)
sk=c.prop(c.vadd(P_ON,K,-1),M); y,yt=c.mul(sk,kv),c.mul(kv,sk)
dz=c.mul(proj,GA.add(c.mul(c.vec(h),y),c.mul(yt,c.vec(h))),proj)
print("dz", dz)
for eps in [Fr(1,1000),Fr(1,10**6)]:
    ph=c.vadd(P_ON,c.vscal(eps,h)); skh=c.prop(c.vadd(ph,K,-1),M)
    ch_h=GA.scal(2,c.mul(kv,skh,kv)); ch_0=GA.scal(2,c.mul(kv,sk,kv))
    quo=GA.scal(Fr(1)/eps,c.mul(proj,GA.sub(ch_h,ch_0),proj))
    print("resid", {b:float(v) for b,v in GA.sub(quo,dz).items()})
# 271
left,right=c.shell(c.P2_ON,M),c.shell(P_ON,M)
v0=c.mul(left,c.GU[0],right); print("271", c.scalar(c.mul(left,right)), c.scalar(v0))
l,a=(2,1,-1,3),(1,3,0,-2); m2=Fr(2); lk=c.vadd(l,K)
print("288", 4*c.scalar(c.mul(c.vec(a),c.prop(l,m2),c.vec(K),c.prop(lk,m2))), 4*(c.dot(a,l)/(c.dot(l,l)-4)-c.dot(a,lk)/(c.dot(lk,lk)-4)))
