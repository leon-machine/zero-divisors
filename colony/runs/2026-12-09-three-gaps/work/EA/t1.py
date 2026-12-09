import time
from fractions import Fraction as F
t=time.time()
from eng import *
from model import build
md = build(F(3,5),F(4,5),1,2)
vv=5; MW=F(9,25)*vv/4; MZ=F(vv,4)
lp = Loop(md,[F(0),MW,MZ],[F(0),MW,MZ])
X=lp.ext(0,1); Y=lp.ext(0,-1)
LK=vadd(LV,KV)
A1=lp.K1(X, LV, vscal(-1, LK), None)
A2=lp.K1(Y, vscal(-1,LV), LK, None)
print('K1', time.time()-t, flush=True)
print('nonzero A1', sum(1 for r in A1 for x in r if x), 'max terms', max(len(x) for r in A1 for x in r))
n=len(lp.states)
m=MW
met=lp.metric(m)
print('metric', time.time()-t, 'nnz', sum(1 for r in met for x in r if x), flush=True)
Rm = [[psum(pscal(met[I][Ip], A2[Ip][Jp]) for Ip in range(n) if met[I][Ip]) for Jp in range(n)] for I in range(n)]
print('Rm', time.time()-t, flush=True)
q=MZ
metq=lp.metric(q)
num={}
for I in range(n):
    for J in range(n):
        if not A1[I][J]: continue
        r = psum(pscal(metq[J][Jp], Rm[I][Jp]) for Jp in range(n) if metq[J][Jp])
        if r: num = padd(num, pmul(A1[I][J], r))
print('num', time.time()-t, len(num), num, flush=True)
print(to_inv(num))
print('inv', time.time()-t, flush=True)
