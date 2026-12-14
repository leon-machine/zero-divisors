"""RG independent recomputation, exact Fractions, own code (no store code imported)."""
from fractions import Fraction as F
import itertools

def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def T_(A): return [list(r) for r in zip(*A)]
def inv(A):
    n=len(A); M=[list(map(F,r))+[F(int(i==j)) for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[p]=M[p],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [r[n:] for r in M]
def rank(rows):
    M=[list(map(F,r)) for r in rows]; rk=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        p=next((r for r in range(rk,len(M)) if M[r][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]
        for r in range(len(M)):
            if r!=rk and M[r][c]!=0:
                f=M[r][c]/M[rk][c]; M[r]=[a-f*b for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
def mv(A,v): return [sum(a*b for a,b in zip(r,v)) for r in A]
def vdot(a,b): return sum(x*y for x,y in zip(a,b))

# ---------- 1. entity 1 (v): residue c0.zeta00^-1.c0 with ker(mu) NOT coordinate-aligned ----------
Mi=[[1,2,0,1],[0,1,3,0],[1,0,1,2],[2,1,0,1]]
Dg=[[0,0,0,0],[0,0,0,0],[0,0,2,0],[0,0,0,5]]
mu=matmul(matmul(T_(Mi),Dg),Mi)                     # symmetric, kernel = Mi^-1 span(e1,e2)
z=[[3,1,0,0],[1,2,0,1],[0,0,4,1],[0,1,1,3]]          # positive definite
f0=F(7,9); c=[F(1,2),F(-1,3),F(2),F(1,5)]
zeta=[[z[i][j]+6*c[i]*c[j]/f0 for j in range(4)] for i in range(4)]
Minv=inv(Mi); N=[[Minv[i][0],Minv[i][1]] for i in range(4)]   # basis of ker mu
assert all(x==0 for x in itertools.chain(*matmul(mu,N)))
cN=mv(T_(N),c); Z00=matmul(matmul(T_(N),zeta),N)
L=vdot(cN,mv(inv(Z00),cN))
def f(Qv):
    K=[[Qv*zeta[i][j]-mu[i][j] for j in range(4)] for i in range(4)]
    return Qv*vdot(c,mv(inv(K),c))
d1=(f(F(1,10**8))-L)*10**8; d2=(f(F(1,10**16))-L)*10**16
print("rho*f0 =",L,"; (f(Q)-L)/Q at 1e-8, 1e-16:",float(d1),float(d2))
assert abs(d1-d2)<F(1,10**6)
# positivity: rho>=0; and rho=0 iff c perp ker mu
c_perp=mv(mu,[F(1),F(2),F(-1),F(3)])           # in range(mu)
cN2=mv(T_(N),c_perp); assert cN2==[0,0]
print("c in range(mu) -> c_N =",cN2)

# ---------- 2. rank of B + rho tr tr on conserved sources at a null momentum (own basis) ----------
eta=[1,-1,-1,-1]
def pair_(A,B):  # <A,B> = sum_a A(e_a).B(e^a); matrices as A[a][b] = component of h(e_a) along e_b
    # h(e_a)=sum_b A[a][b] e_b ; e^a = eta[a] e_a ; dot e_b.e_d = eta_b delta
    return sum(eta[a]*A[a][b]*B[a][b]*eta[b] for a in range(4) for b in range(4))
def tr(A): return sum(A[a][a] for a in range(4))   # tr h = sum_a h(e_a).e^a
def apply(A,x):  # h(x) for vector x with components x^a: x = sum x^a e_a
    return [sum(x[a]*A[a][b] for a in range(4)) for b in range(4)]
k=[F(13),F(5),F(12),F(0)]
# symmetric maps: h(a)=sum S_ab ... build generic symmetric (w.r.t. metric) maps: A[a][b]*eta[b] symmetric
basis=[]
for a in range(4):
    for b in range(a,4):
        S=[[F(0)]*4 for _ in range(4)]; S[a][b]=S[b][a]=F(1)
        basis.append([[S[i][j]*eta[j] for j in range(4)] for i in range(4)])
# conserved: h(k)=0 -> solve linear constraints
rows=[[apply(Bm,k)[j] for Bm in basis] for j in range(4)]
# nullspace
def nullspace(rows,n):
    M=[list(map(F,r)) for r in rows]; piv=[]; rk=0
    for col in range(n):
        p=next((r for r in range(rk,len(M)) if M[r][col]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; pv=M[rk][col]; M[rk]=[x/pv for x in M[rk]]
        for r in range(len(M)):
            if r!=rk and M[r][col]!=0:
                fct=M[r][col]; M[r]=[a-fct*b for a,b in zip(M[r],M[rk])]
        piv.append(col); rk+=1
    free=[j for j in range(n) if j not in piv]; out=[]
    for fj in free:
        v=[F(0)]*n; v[fj]=F(1)
        for i,pc in enumerate(piv): v[pc]=-M[i][fj]
        out.append(v)
    return out
ns=nullspace(rows,10)
cons=[[[sum(v[t]*basis[t][i][j] for t in range(10)) for j in range(4)] for i in range(4)] for v in ns]
print("dim conserved sources at null k:",len(cons))
for r in (F(0),F(1,24),F(-1,5),F(3,7)):
    G=[[pair_(A,B)-F(1,2)*tr(A)*tr(B)+r*tr(A)*tr(B) for B in cons] for A in cons]
    print(" rho=",r," rank=",rank(G))

# ---------- 3. consistency of the two entities: rho (entity 1, z = I) == beta0 (entity 2) ----------
lam=F(1,2); xN,xm,x8,x9=F(1,6),F(0),F(1,5),F(-2,7)
f0b=1-(xN-xm)*lam**2
cH,cA,ch=-lam*x8,-lam*x9,-lam*(xN-xm)
c0sq=cH**2+cA**2
beta0=c0sq/(f0b+6*c0sq)
# entity-1 route: n=3 scalars (H',A',h), z=I, mu=diag(0,0,m_h^2), ker = first two
cc=[cH,cA,ch]; zt=[[F(int(i==j))+6*cc[i]*cc[j]/f0b for j in range(3)] for i in range(3)]
Z00=[[zt[i][j] for j in range(2)] for i in range(2)]
rho1=vdot(cc[:2],mv(inv(Z00),cc[:2]))/f0b
print("f0 =",f0b,"c =",cc,"c0^2 =",c0sq,"beta0 =",beta0,"rho(entity1) =",rho1)
assert rho1==beta0==F(894,33539)

# ---------- 4. pure D-term Hessian at the family point, own analytic route ----------
# complex coords alpha1,alpha2,beta1,beta2; real basis (a1r,a1i,a2r,a2i,b1r,b1i,b2r,b2i)
sig=[ [[0,1],[1,0]], [[0,complex(0,-1)],[complex(0,1),0]], [[1,0],[0,-1]] ]
def herm_form(Mc, conjb=False):
    """real symmetric 8x8 S with x^T S x = z^dag Mc z for z in C^2 (as 4 real coords), embedded on alpha or beta"""
    # z = (x0 + i x1, x2 + i x3) in order (r1,i1,r2,i2)
    S=[[F(0)]*4 for _ in range(4)]
    for p in range(2):
        for q in range(2):
            m=Mc[p][q]; m=complex(m)
            if conjb: m=m.conjugate()
            mr,mi=F(int(m.real)),F(int(m.imag))
            # conj(z_p) m z_q, real part: (xp - i yp)(mr + i mi)(xq + i yq)
            xp,yp,xq,yq=2*p,2*p+1,2*q,2*q+1
            for (u,v,cf) in ((xp,xq,mr),(yp,yq,mr),(xp,yq,-mi),(yp,xq,mi)):
                S[u][v]+=cf/2; S[v][u]+=cf/2
    return S
def embed(Sa,Sb):
    M=[[F(0)]*8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            M[i][j]=Sa[i][j]; M[i+4][j+4]=Sb[i][j]
    return M
Z4=[[F(0)]*4 for _ in range(4)]
# moment maps mu_a = 1/4 (alpha^dag s alpha - beta^dag s* beta), mu_Y = 1/4(|alpha|^2-|beta|^2)
Mmu=[]
for s in sig:
    Sa=herm_form(s); Sb=herm_form(s,conjb=True)
    Mmu.append(embed([[x/4 for x in r] for r in Sa],[[-x/4 for x in r] for r in Sb]))
I2=[[1,0],[0,1]]
MY=embed([[x/4 for x in r] for r in herm_form(I2)],[[-x/4 for x in r] for r in herm_form(I2)])
for g,gp,lm in ((F(2,3),F(1,2),F(2)),(F(1,2),F(1,3),F(1))):
    zeta_=-(g*g+gp*gp)*lm*lm/(4*gp*gp)
    v=[0,0,0,0,-lm,0,0,0]; v=[F(x) for x in v]
    val=lambda M:vdot(v,mv(M,v)); grad=lambda M:[2*x for x in mv(M,v)]
    mus=[val(M) for M in Mmu]; muY=val(MY)
    gradV=[g*g*sum(mus[a]*grad(Mmu[a])[i] for a in range(3))+gp*gp*(muY-zeta_)*grad(MY)[i] for i in range(8)]
    H=[[g*g*sum(grad(Mmu[a])[i]*grad(Mmu[a])[j]+mus[a]*2*Mmu[a][i][j] for a in range(3))
        +gp*gp*(grad(MY)[i]*grad(MY)[j]+(muY-zeta_)*2*MY[i][j]) for j in range(8)] for i in range(8)]
    print("g,g',lam=",g,gp,lm," grad V =",gradV==[0]*8," Hessian rank",rank(H),
          " rows a1r,a1i zero:",H[0]==[0]*8 and H[1]==[0]*8,
          " H[b1r][b1r] =",H[4][4],"=(g^2+g'^2)lam^2/4:",H[4][4]==(g*g+gp*gp)*lm*lm/4,
          " H[a2r][a2r] =",H[2][2],"=g^2 lam^2/4:",H[2][2]==g*g*lm*lm/4)
