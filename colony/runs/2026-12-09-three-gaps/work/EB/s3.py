# zero-momentum corner of the broken-phase identity for the logarithmic parts, with both family couplings
import sys, types, importlib.util
sys.path.insert(0,'lib'); sys.path.insert(0,'tp'); sys.path.insert(0,'.')
from fractions import Fraction as F
import GA
sys.modules['tp_premise']=types.SimpleNamespace(premise=lambda x:None)
spec=importlib.util.spec_from_file_location('ck','store/claims/synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings/check.py')
ck=importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
QI=GA.QI
QR,QIm,gens=ck.setting()
g,gp=F(2,3),F(1,2)
y,yt=QI(F(1,2),F(1,3)),QI(F(2,3),F(-1,5))
for ys in [(y,yt,y,yt),(ck.Z,yt,ck.Z,yt)]:
    kd=ck.d_point(g,gp); b=ck.running(kd,g,gp,ys)
    P=ck.build(b,QR,QIm)            # beta_V as a quartic polynomial
    lam=ck.tensor(P)
    v=[F(0)]*8; v[4]=F(-3)
    H,grad=ck.derivs(lam,v)
    def ap(t,x): return [sum(t[i][j]*x[j] for j in range(8)) for i in range(8)]
    full=[];tad=[]
    for a in range(4):
        for c in range(4):
            Wa,Wc=ap(gens[a],v),ap(gens[c],v)
            hh=sum(Wa[i]*H[i][j]*Wc[j] for i in range(8) for j in range(8))
            tt=sum(ap(gens[a],ap(gens[c],v))[i]*grad[i] for i in range(8))
            full.append(hh+tt); tad.append(tt)
    print('identity residuals all zero:',set(full)=={0},' tadpole parts:',sorted(set(map(str,tad))))
    print('grad of beta_V at v:',[str(x) for x in grad])
    # Goldstone - alpha mixing
    mix=[[str(sum(ap(gens[a],v)[i]*H[i][j] for i in range(8))) for j in range(4)] for a in range(4)]
    print('Goldstone-alpha entries of the Hessian:',mix)
