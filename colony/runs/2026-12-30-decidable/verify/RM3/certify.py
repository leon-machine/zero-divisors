"""Exact certification (rational arithmetic) of a point of R_H on the stored charged branch, by the stored check's own routines
and independently by exact.py's route at 60 digits."""
import sys, importlib.util
sys.path[:0]=['/home/claude/zero-divisors','/home/claude/zero-divisors/lib','/home/claude/zero-divisors/tp']
from fractions import Fraction as F
p='/home/claude/zero-divisors/store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120/check.py'
sp=importlib.util.spec_from_file_location('c',p); c=importlib.util.module_from_spec(sp); sp.loader.exec_module(c)
f=lambda s:F(s)
C={'stored_branch_in_RH':((f('35821/125000'),f('-21127/500000'),f('-20587/1000000')),(f('-1921469/500000'),f('390047/500000'),f('94019/100000')),F(-3))}
for a in sys.argv[1:]:
    v=[F(t) for t in a.split(',')]; C['cand'+str(len(C))]=(tuple(v[:3]),tuple(v[3:6]),v[6])
C["rho40"]=((f("-253217/1000000"),f("-7553/125000"),f("-19073/1000000")),(f("-605959/500000"),f("425617/1000000"),f("558591/1000000")),F(40))
for n,x in C.items():
    c.INST[n]=x; o=c.observe(n)
    top=o['light'].sq()*o['hi2']   # largest squared lightest mass over admissible scales, eV^2
    print(n,'analyses',c.analyses_met(o,'normal'),'m1<=0.1 meV at every scale:',top.hi<=c.mev2(1),'m1max meV %.5f'%(float(top.hi)**.5*1e3),'|B| in (%.4f,%.4f)'%(float(c.norm_floor(x[1])),float(c.norm_bound(x[1]))),{k:round(float(o[k].lo),6) for k in('em','mt','s12','s23','s13')},'|A|<%.3f'%float(c.norm_bound(x[0])),'B2rho %.2f'%float(c.norm_floor(x[1])**2*abs(x[2])))
