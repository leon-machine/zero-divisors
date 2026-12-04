exec(open("dbg.py").read().split("q,k,m")[0])
M=c.M; P=c.P_ON; K=c.K; kv=c.vec(K); proj=c.shell(P,M)
for cc in [K, c.C_GEN]:
  cv=c.vec(cc)
  for h in [(0,0,1,0),P,(1,0,0,0),(0,1,0,0),(0,0,0,1),c.P_OFF]:
    sk=c.prop(c.vadd(P,K,-1),M); y,yt=c.mul(sk,cv),c.mul(cv,sk); hv=c.vec(h)
    dz=c.mul(proj,GA.add(c.mul(hv,y),c.mul(yt,hv)),proj)
    exact=c.mul(proj,GA.neg(GA.add(c.mul(kv,sk,hv,sk,cv),c.mul(cv,sk,hv,sk,kv))),proj)
    print(cc,h, GA.eq(dz,exact), dz)
