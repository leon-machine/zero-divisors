import sys
sys.path.insert(0,'lib'); sys.path.insert(0,'colony')
import importlib.util, GA
try:
    import tp_premise
except Exception as e:
    import types; m=types.ModuleType('tp_premise'); m.premise=lambda *a,**k:None; sys.modules['tp_premise']=m
spec=importlib.util.spec_from_file_location('c',sys.argv[1]); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
F=c.F
lims=[]
for lam,xs,mh2,mH2,mA2 in c.MODELS:
    f0,cs,mus=c.rung_constants(lam,xs,mh2,mH2,mA2)
    c0=sum(x*x for x,mu in zip(cs,mus) if mu==0)
    print(f0,cs,mus,c0,c0/(f0+6*c0))
    var=c.variables(3)
    for p in c.MOMENTA[:2]+[k for k,_ in c.NULLS]:
        imgs=[c.system(H,x,p,f0,cs,mus) for H,x in var]
        print(' ',p,c.Q(p),13-GA.mat_rank([c.flat(X[0])+X[1] for X in imgs]))
k=(1,0,0,1); T=c.dyad((0,1,0,0)); T1=c.madd(c.dyad((0,0,1,0)),c.dyad((0,1,0,0)),2)
print(c.mapvec(T,k),c.mapvec(T1,k),c.trace(T),c.trace(T1),c.bilinear(T1,T))
