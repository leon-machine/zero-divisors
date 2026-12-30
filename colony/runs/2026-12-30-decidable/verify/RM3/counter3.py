import sys, io, contextlib
sys.argv=['x']; src=open('verify/RM3/counter2.py').read(); exec(src[:src.index("N=lambda")])
N=lambda x:nB(x[3:6]); rng=np.random.default_rng(11)
for nm,s in (('e-line',[-.14286,.36429,.25185,-1.36139,.58168,1.16026,np.log(224.98)]),('a-line',[-.24585,.09931,.07199,-2.19632,.68942,1.06858,np.log(15.10)])):
    x=np.array(s); 
    for lr in np.linspace(x[6],np.log(66.),40)[1:]:
        best=None
        for tgt in (.08,):
            for amp in (0,.003,.01,.03):
                z=x+amp*rng.normal(size=7); z[6]=lr
                con=[{'type':'ineq','fun':lambda x:cons(x,1,8)},{'type':'ineq','fun':lambda x:tgt-light(1)(x)},{'type':'eq','fun':lambda x:x[6]-lr}]
                r=minimize(N,z,method='SLSQP',constraints=con,options=dict(maxiter=500,ftol=1e-10))
                if cons(r.x,1,8).min()>-1e-6 and light(1)(r.x)<tgt+1e-5 and abs(r.x[6]-lr)<1e-6 and (best is None or N(r.x)<N(best)): best=r.x
        if best is None: print(nm,'lost near',np.exp(lr),'norm',N(x)); break
        x=best
    else: rep('rho66 '+nm,x,1)
