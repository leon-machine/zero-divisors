"""RF: own numerical flow, field-level beta_V (numpy), no code shared with the entity."""
import numpy as np
from math import log, pi, exp
s=np.eye(8)
# phi=(Re a4,Im a4,Re a5,Im a5,Re b4,Im b4,Re b5,Im b5); Q=sum alpha_i beta_i
Ah=np.diag([1.]*4+[0]*4); Bh=np.diag([0.]*4+[1]*4)
R=np.zeros((8,8)); J=np.zeros((8,8))
for i in (0,2):
    R[i,4+i]=R[4+i,i]=.5; R[i+1,5+i]=R[5+i,i+1]=-.5
    J[i,5+i]=J[5+i,i]=.5; J[i+1,4+i]=J[4+i,i+1]=.5
forms=[Ah,Bh,R,J]
mon=[[(0,0,1)],[(1,1,1)],[(0,1,1)],[(0,2,1)],[(0,3,1)],[(1,2,1)],[(1,3,1)],[(2,2,1),(3,3,-1)],[(2,3,2)],[(2,2,1),(3,3,1)]]
# generators on complex doublets: alpha -> i/2 sigma alpha, beta -> conj(i/2 sigma) beta ; Y = +-i/2
sg=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
def real(M):
    out=np.zeros((4,4))
    for a in range(2):
        for b in range(2):
            z=M[a,b]; out[2*a:2*a+2,2*b:2*b+2]=[[z.real,-z.imag],[z.imag,z.real]]
    return out
T=[]
for m in [.5j*x for x in sg]+[.5j*np.eye(2)]:
    t=np.zeros((8,8)); t[:4,:4]=real(m); t[4:,4:]=real(m.conj()); T.append(t)
for t in T:
    for f in (R,J,Ah,Bh): assert abs(f@t-t@f).max()<1e-14
def V2grad(k,p):
    q=[f@p for f in forms]; B=[p@x for x in q]
    H=np.zeros((8,8)); g=np.zeros(8); inv=[]
    for kk,terms in zip(k,mon):
        v=0
        for i,j,c in terms:
            v+=c*B[i]*B[j]
            H+=kk*c*(2*forms[i]*B[j]+2*forms[j]*B[i]+4*np.outer(q[i],q[j])+4*np.outer(q[j],q[i]))
            g+=kk*c*(2*q[i]*B[j]+2*q[j]*B[i])
        inv.append(v)
    return H,g,inv
def MF(p,y,yt):
    al=np.array([p[0]+1j*p[1],p[2]+1j*p[3]]); be=np.array([p[4]+1j*p[5],p[6]+1j*p[7]])
    u=al*y+be.conj()*yt; d=be*y+al.conj()*yt
    M=np.array([[u[1],-d[0]],[-u[0],-d[1]]])   # q_i (u^c,d^c), one colour
    return M
rng=np.random.default_rng(1); P=rng.normal(size=(24,8))
A=np.array([V2grad(np.zeros(10),p)[2] for p in P]); Ainv=np.linalg.pinv(A)
def Y2(y,yt):
    M=[MF(s[a],y,yt) for a in range(8)]
    return np.array([[6*np.trace(M[a].conj().T@M[b]).real for b in range(8)] for a in range(8)])
def beta_k(k,g,gp,y,yt):
    gc=[g,g,g,gp]; G0=Y2(y,yt)+3*sum(c*c*t@t for c,t in zip(gc,T)); r=[]
    for p in P:
        H,gr,_=V2grad(k,p); n=np.array([c*t@p for c,t in zip(gc,T)]); MV=n@n.T
        W=MF(p,y,yt); W=W@W.conj().T
        r.append(.5*(np.trace(H@H)+3*np.trace(MV@MV)-2*6*np.trace(W@W).real)+p@G0@gr)
    return Ainv@np.array(r)
hat=[.5*(Ah+Bh),.5*(Ah-Bh),R,J]
B4=np.array([[2*p@h@p for h in hat] for p in P]); B4i=np.linalg.pinv(B4)
def Lmat(k,g,gp,y,yt):
    gc=[g,g,g,gp]; G0=Y2(y,yt)+3*sum(c*c*t@t for c,t in zip(gc,T)); L=np.zeros((4,4))
    HH=[V2grad(k,p)[0] for p in P]
    for j,h in enumerate(hat):
        X=2*h; L[:,j]=B4i@np.array([2*np.trace(H@X)+2*p@G0@X@p for H,p in zip(HH,P)])
    return L
def dpt(g,gp): a,b=g*g,gp*gp; return np.array([(a+b)/32,(a+b)/32,(a-b)/16,0,0,0,0,0,0,-a/8])
def closed(k,g,gp,y,yt):
    S=y*y+yt*yt; z=y*yt; d0=12*S-4.5*g*g-1.5*gp*gp
    k1,k2,k3,k4,k5,k6,k7,k8,k9,k10=k
    return d0*np.eye(4)+np.array([[24*(k1+k2)+16*k3+8*k10,24*(k1-k2),12*(k4+k6)+24*z,12*(k5+k7)],[24*(k1-k2),24*(k1+k2)-16*k3-8*k10,12*(k4-k6),12*(k5-k7)],[12*(k4+k6)+24*z,12*(k4-k6),8*k3+16*k10+24*k8,24*k9],[12*(k5+k7),12*(k5-k7),24*k9,8*k3+16*k10-24*k8]])
kr=rng.normal(size=10); print('closed L vs field:',abs(Lmat(kr,.6,.3,.7,-.4)-closed(kr,.6,.3,.7,-.4)).max())
if __name__=='__main__':
    c=1/(16*pi**2); tmax=log(6e14/173); n=600; h=tmax/n; ratio=(2.75/246)/.662
    def f(u):
        g,gp,g3,yt=u[:4]; k=u[4:14]; y=ratio*yt
        dk=beta_k(k,g,gp,y,yt); L=closed(k,g,gp,y,yt)
        return c*np.concatenate([[-3*g**3,7*gp**3,-7*g3**3,yt*(10*yt**2-8*g3**2-2.25*g*g-17/12*gp*gp)],dk,(L@u[14:].reshape(4,4)).ravel()])
    u=np.concatenate([[.648,.358,1.164,.662],dpt(.648,.358),np.eye(4).ravel()]); tr=[(0,u)]
    for i in range(n):
        a=f(u);b=f(u+h/2*a);d=f(u+h/2*b);e=f(u+h*d); u=u+h/6*(a+2*b+2*d+e); tr.append(((i+1)*h,u))
    X0=np.array([-1/6,0,0,0]); Uf=tr[-1][1][14:].reshape(4,4); Xb=np.linalg.solve(Uf,X0)
    up=np.array([v[14:].reshape(4,4)@X0 for _,v in tr]); dn=np.array([v[14:].reshape(4,4)@Xb for _,v in tr])
    ts=np.array([t for t,_ in tr])
    print('up X_N min,max,end',up[:,0].min(),173*exp(ts[up[:,0].argmin()]),up[:,0].max(),up[-1],'X8 ext',up[:,2].min())
    print('down X_N min,max',dn[:,0].min(),dn[:,0].max(),'at mt',dn[0])
    k=np.array([v[4:14] for _,v in tr]); neg=np.argmax(k[:,0]<0); print('k1<0 above',173*exp(ts[neg]),'max 8k1,4k3,4k10',abs(8*k[:,0]).max(),abs(4*k[:,2]).max(),abs(4*k[:,9]).max(),'k4-7',abs(k[:,3:7]).max(),'k1-k2',abs(k[:,0]-k[:,1]).max())
    for sgn,name in ((1,'up'),(-1,'down')):
        seq=tr if sgn==1 else tr[::-1]; Th=0; m=0; dl=[]; bs=[]
        for (_,v) in seq:
            L=closed(v[4:14],v[0],v[1],ratio*v[3],v[3]); D=L[1:,1:]-L[0,0]*np.eye(3); de=np.linalg.eigvalsh(sgn*D).max(); b=np.linalg.norm(L[0,1:]); dl.append(de);bs.append(b)
            Th+=h*c*(max(de,0)*Th+b); m=max(m,Th)
        print(name,'Theta',m,'delta',min(dl),max(dl),'b max',max(bs))
    # generic bound: every tree-scale choice
    print('X_N ratio extremes over all scales of imposition:', min((v[14]/w[14]) for _,v in tr for _,w in tr[::20]), max((v[14]/w[14]) for _,v in tr for _,w in tr[::20]))
