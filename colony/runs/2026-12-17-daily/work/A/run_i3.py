import sys, importlib.util
sys.path.insert(0, 'lib')
import tp_premise
tp_premise.configure('store')
spec = importlib.util.spec_from_file_location('c', 'store/claims/synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma/check.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
for n in dir(c):
    if n.startswith('check_'):
        try:
            print(n, getattr(c, n)())
        except Exception as e:
            import traceback; traceback.print_exc()
k = c.kappa(); print(k[0][0], k[0][1], [sum(k[a][b]**2 for b in range(3)) for a in range(3)])
from fractions import Fraction as F
pi_lo, pi_hi = F(333,106), F(355,113)
v=F(24622,100); mp=F(1220890)*10**13; g=F(427,4); ev=F(1,10**9)
def tw2(pi,m): return 4*pi**9*g*v**8/(405*mp**2*m**4)
import math
print(math.sqrt(tw2(pi_lo, F(60,1000)*ev)), math.sqrt(tw2(pi_hi, F(50,1000)*ev)), math.sqrt(tw2(pi_lo, F(60,1000)*ev))/7.3e8)
kap = c.kappa(); MU=c.MU; iso=c.iso
lep = [(a, cc) for a in range(3) for cc in range(2)]
total=F(0); ga=gb=F(0)
for i,(fa,ca) in enumerate(lep):
    for (fb,cb) in lep[i:]:
        s_in = F(1,2) if (fa,ca)==(fb,cb) else F(1)
        for b in range(2):
            for d in range(b,2):
                s_out = F(1,2) if b==d else F(1)
                rate = s_in*s_out*(kap[fa][fb]*iso(ca,b,cb,d))**2*F(1,16)
                ga += rate; total += rate*(-4)*(MU[fa]+MU[fb])
for (fa,ca) in lep:
    for b in range(2):
        for (fb,cb) in lep:
            for d in range(2):
                rate=(kap[fa][fb]*iso(ca,b,cb,d))**2*F(1,32); gb+=rate; total+=rate*(-4)*MU[fa]
kk=[sum(kap[a][b]**2 for b in range(3)) for a in range(3)]; tr=sum(kk)
print('ga/tr',ga/tr,'gb/tr',gb/tr,'total',total,'want',-3*sum(kk[a]*MU[a] for a in range(3)))
