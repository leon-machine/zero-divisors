import time
from fractions import Fraction as F
t=time.time()
from eng import *
from model import build
md = build(F(3,5),F(4,5),1,2)
print('build', time.time()-t, flush=True)
vv=5; MW=F(9,25)*vv/4; MZ=F(vv,4)
lp = Loop(md,[F(0),MW,MZ],[F(0),MW,MZ])
print('loop', time.time()-t, flush=True)
X=lp.ext(0,1)
A1=lp.K1(X, LV, vscal(-1, vadd(LV,KV)), None)
print('K1', time.time()-t, flush=True)
Y=lp.ext(0,-1)
import cProfile, pstats
cProfile.run('nb = lp.boson_two_point(X, Y)', '/tmp/ea.prof')
print('b2p', time.time()-t, flush=True)
pstats.Stats('/tmp/ea.prof').sort_stats('cumtime').print_stats(12)
