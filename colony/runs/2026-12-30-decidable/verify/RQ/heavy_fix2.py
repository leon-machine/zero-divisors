from heavy_fix import ev,p0,np,F,obs,norm
from scipy.optimize import minimize
import sys
W={'IC19NO':(.430,.596,.02023,.02376),'IC24NO':(.435,.585,.02030,.02388)}
rng=np.random.default_rng(1)
for w,(a,b,c,d) in W.items():
    lo=np.array([.004832,.05942,.276,a+.0005,c+5e-5,.0290]);hi=np.array([.004838,.05958,.344,b-.0005,d-5e-5,.0312])
    for nb in (.995,1.3):
        best=None
        for k in range(40):
            st=p0*(1+.15*rng.normal(size=7)*(k>0))
            cons=[{'type':'ineq','fun':lambda q:(ev(q)[0]-lo)/(hi-lo)},{'type':'ineq','fun':lambda q:(hi-ev(q)[0])/(hi-lo)},{'type':'ineq','fun':lambda q:10*(nb-ev(q)[2])}]
            try: r=minimize(lambda q:-ev(q)[1]/10,st,constraints=cons,method='SLSQP',options=dict(maxiter=400))
            except Exception: continue
            v=ev(r.x)
            if np.all(v[0]>lo-1e-7) and np.all(v[0]<hi+1e-7) and v[2]<nb+1e-6 and (best is None or v[1]>best[0]): best=(v[1],r.x,v)
        if best is None: print(w,nb,'none'); continue
        q=[F(round(z*10**7),10**7) for z in best[1]]; o=obs(q[:3],q[3:6],q[6])
        print(w,nb,[str(z) for z in q],'norms',norm(q[:3]),norm(q[3:6])); print('   ',{k:tuple(round(x,7) for x in v) if isinstance(v,tuple) else v for k,v in o.items()})
