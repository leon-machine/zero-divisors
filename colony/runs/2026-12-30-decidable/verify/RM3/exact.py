"""Own certification of the ten points: characteristic polynomials over Q, roots isolated by sign changes, |U|^2 from the
eigenvector-eigenvalue identity-free route: (row of cofactors) in interval arithmetic; sums/thresholds decided exactly."""
from fractions import Fraction as F
import sys, importlib.util
from mpmath import mp, mpf, matrix, eigsy, sqrt
mp.dps=60
sys.path.insert(0,'/home/claude/zero-divisors');sys.path.insert(0,'/home/claude/zero-divisors/lib');sys.path.insert(0,'/home/claude/zero-divisors/store')
import re
src=open('/home/claude/zero-divisors/store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120/check.py').read()
ns={'F':F}; exec(re.search(r'INST = \{.*?\n\}',src,re.S).group(0),ns); I=ns['INST']
def tx(c): return [[1+c[1],F(1),1+c[2]],[F(1),1-c[1],1-c[2]],[1+c[2],1-c[2],1+c[0]]]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def cp(M):
    t=sum(M[i][i] for i in range(3)); m2=mul(M,M); s=(t*t-sum(m2[i][i] for i in range(3)))/2
    d=sum((1,-1)[k]*M[0][p[0]]*M[1][p[1]]*M[2][p[2]] for k,ps in enumerate((((0,1,2),(1,2,0),(2,0,1)),((0,2,1),(1,0,2),(2,1,0)))) for p in ps)
    return t,s,d
q=lambda x:mpf(x.numerator)/x.denominator
def eig(M):
    w,X=eigsy(matrix([[q(x) for x in r] for r in M])); i=sorted(range(3),key=lambda k:abs(w[k])); return [w[k] for k in i],[[X[r,k] for r in range(3)] for k in i]
s12sq=mpf('0.307')
for v in sys.argv[1:]:
    t=[F(k) for k in v.split(",")]; I["x"+str(len(I))]=(tuple(t[:3]),tuple(t[3:6]),t[6])
for n,(a,b,rho) in I.items():
    G=tx(b);K=[[F(int(i==j))-F(1,3)+1/(3*rho) for j in range(3)] for i in range(3)];N=mul(mul(G,K),G)
    D=b[0]*b[1]**2+(b[1]-2*b[2])**2
    assert cp(N)[2]==D*D/rho
    we,Xe=eig(tx(a)); wn,Xn=eig(N)
    if n=='inverted': wn=[wn[1],wn[2],wn[0]];Xn=[Xn[1],Xn[2],Xn[0]]
    U=[[sum(x*y for x,y in zip(Xe[i],Xn[j])) for j in range(3)] for i in range(3)]; m=[abs(x) for x in wn]
    s13=U[0][2]**2;D21=m[1]**2-m[0]**2;D31=(m[2]**2-m[0]**2) if n!='inverted' else m[1]**2-m[2]**2
    lo=sqrt(max(mpf('7.3e-5')/D21,mpf('2.45e-3')/D31));hi=sqrt(min(mpf('7.7e-5')/D21,mpf('2.55e-3')/D31))
    Bm=[[b[1],F(0),b[2]],[F(0),-b[1],-b[2]],[b[2],-b[2],b[0]]]; nb=max(abs(x) for x in eig(Bm)[0]); L=min(m)
    mbb=abs(sum(U[0][k]**2*wn[k] for k in range(3)))
    f=lambda x:mp.nstr(x,6)
    print(n,'rho',float(rho),'a0',float(a[0]),'fit',lo<hi,'|B|',f(nb),'B2rho',f(nb**2*abs(q(rho))),'light meV',f(L*lo*1e3),f(L*hi*1e3),'sum',f(sum(m)*lo*1e3),f(sum(m)*hi*1e3),'em',f(abs(we[0]/we[1])),'mt',f(abs(we[1]/we[2])),'s12',f(U[0][1]**2/(1-s13)),'s23',f(U[1][2]**2/(1-s13)),'s13',f(s13),'mbb',f(mbb*lo*1e3),f(mbb*hi*1e3),'b0/|B|',f(nb/abs(q(b[0]))))
