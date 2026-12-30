import sys
src=open('verify/RM3/counter2.py').read(); exec(src[:src.index("N=lambda")])
from fractions import Fraction as F
N=lambda x:nB(x[3:6]); rng=np.random.default_rng(int(sys.argv[1]))
x=np.array([-.24585,.09931,.07199,-2.19632,.68942,1.06858,np.log(15.10)]); tgt=.08
P=[x]
for rho in (16,18,20,23,26,30,35,40,45,50,55,60,66,80,100,150,200,400,700,990):
    lr=np.log(rho); new=[]
    for x in P:
        for amp in (0,.005,.02,.05):
            z=x+amp*rng.normal(size=7); z[6]=lr
            con=[{'type':'ineq','fun':lambda x:cons(x,1,8)},{'type':'ineq','fun':lambda x:tgt-light(1)(x)},{'type':'eq','fun':lambda x:x[6]-lr}]
            try: r=minimize(N,z,method='SLSQP',constraints=con,options=dict(maxiter=400,ftol=1e-9))
            except Exception: continue
            if cons(r.x,1,8).min()>-1e-6 and light(1)(r.x)<tgt+1e-5 and abs(r.x[6]-lr)<1e-6: new.append(r.x)
    if not new: print(rho,'lost',flush=True); continue
    new.sort(key=N); P=new[:4]+[new[-1]]; rep('least norm',new[0],1)
