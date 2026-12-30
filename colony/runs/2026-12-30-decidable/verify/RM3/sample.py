import numpy as np, glob
fs=['gs_NO_uni_1.npy','gs_NO_uni_11.npy','gs_NO_log_12.npy']
import os
fs=[f for f in fs if os.path.exists('work/QA/'+f)]
a=np.vstack([np.load('work/QA/'+f) for f in fs]); print(fs,a.shape)
# cols a0 a1 a2 b0 b1 b2 rho light msum CB s12 s23 s13
s23,s13=a[:,11],a[:,12]
A=((s23>=.430)&(s23<=.596)&(s13>=.02023)&(s13<=.02376)); B=((s23>=.435)&(s23<=.585)&(s13>=.02030)&(s13<=.02388))
s=a[A|B]; print('single analysis',s.shape)
def nrm(b):
    M=np.zeros((len(b),3,3)); M[:,0,0]=b[:,1];M[:,1,1]=-b[:,1];M[:,2,2]=b[:,0];M[:,0,2]=M[:,2,0]=b[:,2];M[:,1,2]=M[:,2,1]=-b[:,2]
    return np.abs(np.linalg.eigvalsh(M)).max(1)
n=nrm(s[:,3:6]); L=s[:,7]; print('light unit range',L.min(),L.max())
r=L<=0.1 if L.max()>1 else L<=1e-4
R=s[r]; nR=n[r]; print('in region',len(R),'min n^2|rho|',(nR**2*abs(R[:,6])).min(),'a0',R[:,0].min(),R[:,0].max(),'0<a0:',(R[:,0]>0).sum())
print('branches',np.unique(R[:,9],return_counts=True)); print('a0 by branch all',[(c,s[s[:,9]==c,0].min(),s[s[:,9]==c,0].max(),(s[:,9]==c).sum(),L[s[:,9]==c].min(),(s[s[:,9]==c,6]>0).sum()) for c in np.unique(s[:,9])])
neg=R[:,6]<0
print('neg rho max/min',R[neg,6].max(),R[neg,6].min(),'pos min',R[~neg,6].min() if (~neg).any() else None)
print('min norm neg',nR[neg].min(),R[neg,6][nR[neg].argmin()], 'b0>0 min|rho|',abs(R[R[:,3]>0,6]).min())
for m in (1e2,1e3,1e4): 
  q=(s[:,6]>0)&(s[:,6]<=m); print('rho<=',m,'min light',L[q].min())
sb=(s[:,9]==[c for c in np.unique(s[:,9]) if s[s[:,9]==c,0].min()>.2][0]); i=np.where(sb)[0][np.argsort(L[sb])[:6]]
print('stored br lowest: light,norm,rho,b',[(round(L[k],3),round(n[k],3),round(s[k,6],2),s[k,3:6].round(3)) for k in i])
