"""Own search beyond the sampled norm: fit (penalty least squares) with a pinned near the stored branch or rho pinned at 66."""
import numpy as np, sys
from scipy.optimize import least_squares
J=np.ones((3,3));E=np.diag([0,0,1.]);O1=np.diag([1.,-1,0]);O2=np.array([[0,0,1.],[0,0,-1],[1,-1,0]]);PI=np.eye(3)-J/3
def eig(M):
    w,X=np.linalg.eigh(M);i=np.argsort(abs(w));return w[i],X[:,i]
def obs(a,b,rho):
    we,Xe=eig(J+a[0]*E+a[1]*O1+a[2]*O2); G=J+b[0]*E+b[1]*O1+b[2]*O2
    wn,Xn=eig(G@(PI+J/(3*rho))@G); U=(Xe.T@Xn)**2; m=abs(wn); s13=U[0,2]
    D21=m[1]**2-m[0]**2;D31=m[2]**2-m[0]**2
    sc=np.sqrt(2.5e-3/D31)*1e3
    return abs(we[0]/we[1]),abs(we[1]/we[2]),U[0,1]/(1-s13),U[1,2]/(1-s13),s13,D21/D31,m[0]*sc
W=[(.00483,.00484),(.0594,.0596),(.275,.345),(.435,.585),(.0203,.02376),(.073/2.55,.077/2.45)]
W=[(a+.02*(b-a),b-.02*(b-a)) for a,b in W]
def nB(b): return abs(np.linalg.eigvalsh(b[0]*E+b[1]*O1+b[2]*O2)).max()
def run(mode,cap,n,seed,target):
    rng=np.random.default_rng(seed);res=[]
    for t in range(n):
        sg=1 if mode=='rho66' else rng.choice([-1,1])
        a=(np.array([.2862,*rng.uniform(-.1,.1,2)]) if mode=='branch' else rng.uniform(-1,1,3)); b=rng.uniform(-cap,cap,3)*.8
        lr=np.log(66.) if mode=='rho66' else rng.uniform(0,9)
        x0=np.r_[a,b,lr]
        def f(x):
            rho=sg*np.exp(np.log(66.) if mode=='rho66' else x[6]); o=obs(x[:3],x[3:6],rho); r=[]
            for v,(l,h) in zip(o,W): 
                w=(h-l); r.append((max(0,l-v)-max(0,v-h))/w*(1 if w>1e-4 else .3))
            r.append(max(0,o[6]-target)*2); r.append(max(0,nB(x[3:6])-cap)*10)
            r.append(max(0,abs(np.linalg.eigvalsh(x[0]*E+x[1]*O1+x[2]*O2)).max()-1)*10)
            if mode=='branch': r.append((max(0,.27-x[0])+max(0,x[0]-.30))*50)
            r.append((x[6]-lr)*0)
            return r
        try: s=least_squares(f,x0,method='trf',x_scale=[.1]*6+[1],max_nfev=300)
        except Exception: continue
        if s.cost<1e-12:
            x=s.x; rho=sg*np.exp(np.log(66.) if mode=='rho66' else x[6]); res.append((nB(x[3:6]),rho,x[:6].copy(),obs(x[:3],x[3:6],rho)))
    res.sort(key=lambda z:z[0]); print(mode,'cap',cap,'target',target,'found',len(res),'of',n)
    for z in res[:4]: print('  norm %.4f rho %.4f'%z[:2],z[2].round(5),np.round(z[3],5),flush=True)
if __name__=='__main__':
    m,c,n,s,t=sys.argv[1:]; run(m,float(c),int(n),int(s),float(t))
