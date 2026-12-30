import sys
src=open('verify/RM3/counter2.py').read(); exec(src[:src.index("N=lambda")])
wide.W[:]=[(a+.05*(b-a),b-.05*(b-a)) for a,b in [(.00483,.00484),(.0594,.0596),(.275,.345),(.430,.596),(.02023,.02376),(.073/2.55,.077/2.45)]]
rng=np.random.default_rng(2); l66=np.log(66.)
def drive(nm,x,sgn,caps,tgt=.09):
    P=[x]
    for cap in caps:
        new=[]
        for x in P:
            for amp in (0,.005,.02,.05,.1):
                try: y,ok=go(x+amp*rng.normal(size=7),1,cap,lambda x:sgn*x[6],lambda x:np.array([tgt-light(1)(x),sgn*(x[6]-l66)]))
                except Exception: continue
                if ok: new.append(y)
        if not new: print(nm,cap,'none',flush=True); continue
        new.sort(key=lambda y:sgn*y[6]); P=new[:5]; rep(nm+' cap %s'%cap,P[0],1)
        if abs(P[0][6]-l66)<1e-4: return
a=np.r_[-.253217,-.060424,-.019073,-1.211918,.425617,.558591,np.log(40.)]
e=np.r_[-.14286,.36429,.25185,-1.36139,.58168,1.16026,np.log(224.98)]
drive('up from 40',a,-1,(1.65,2,3,4,6)); drive('down from 225',e,1,(2.7,2.85,3.0,3.2,3.6,4.5,6,8))
