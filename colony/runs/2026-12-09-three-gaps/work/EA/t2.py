import time, sys
from fractions import Fraction as F
t=time.time()
from eng import *
from model import build
md = build(F(3,5),F(4,5),1,2)
vv=5; MW=F(9,25)*vv/4; MZ=F(vv,4)
lp = Loop(md,[F(0),MW,MZ],[F(0),MW,MZ])
import cProfile, pstats, signal
pr = cProfile.Profile()
def stop(sig, frm):
    pr.disable()
    pstats.Stats(pr).sort_stats('tottime').print_stats(8)
    sys.stdout.flush()
    raise SystemExit
signal.signal(signal.SIGALRM, stop)
signal.alarm(100)
pr.enable()
X=lp.ext(0,1); Y=lp.ext(0,-1)
nb = lp.boson_two_point(X, Y)
print('b2p', time.time()-t, flush=True)
ng = lp.ghost_two_point(X, Y)
print('gh', time.time()-t, flush=True)
tb = lp.tadpole()
print('tad', time.time()-t, flush=True)
pr.disable()
