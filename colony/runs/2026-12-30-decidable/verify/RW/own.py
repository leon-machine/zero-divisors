"""Referee RW: independent recomputation (exact integers/Fractions, no store code)."""
from fractions import Fraction as F
from itertools import permutations, product
# ---- A. cohomology of L(4,1) x S^2 with a 2-sphere cell structure of two 0-,1-,2-cells (not the entity's) ----
def mat(r,c): return [[0]*c for _ in range(r)]
def mm(a,b): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def snf(A):
    A=[r[:] for r in A]; d=[]
    m=len(A); n=len(A[0]) if m else 0; t=0
    while t<min(m,n):
        nz=[(abs(A[i][j]),i,j) for i in range(t,m) for j in range(t,n) if A[i][j]]
        if not nz: break
        _,i,j=min(nz); A[t],A[i]=A[i],A[t]
        for r in A: r[t],r[j]=r[j],r[t]
        clean=True
        for i in range(t+1,m):
            f=A[i][t]//A[t][t]; A[i]=[x-f*y for x,y in zip(A[i],A[t])]; clean&=A[i][t]==0
        for j in range(t+1,n):
            f=A[t][j]//A[t][t]
            for r in A: r[j]-=f*r[t]
            clean&=A[t][j]==0
        if clean:
            bad=[(i,j) for i in range(t+1,m) for j in range(t+1,n) if A[i][j]%A[t][t]]
            if bad: A[t]=[x+y for x,y in zip(A[t],A[bad[0][0]])]
            else: d.append(abs(A[t][t])); t+=1
    return d
dl={0:[[0]],1:[[4]],2:[[0]]}               # coboundaries of L(4,1): eps_k -> eps_{k+1}
ds={0:[[-1,1],[1,-1]],1:[[1,1],[1,1]]}     # S^2 cochains: delta v -> arcs, delta arcs -> discs (2+2+2 cells)
# arcs a0: v0->v1, a1: v1->v0; both discs bounded by a0+a1
ds[0]=[[-1,1],[1,-1]]
nl={k:1 for k in range(4)}; ns={0:2,1:2,2:2}
idx={n:[(i,j,s) for i in range(4) for j in range(3) if i+j==n for s in range(2)] for n in range(7)}
def delta(n):
    R=mat(len(idx[n+1]),len(idx[n])); pos={c:r for r,c in enumerate(idx[n+1])}
    for col,(i,j,s) in enumerate(idx[n]):
        if i<3 and dl[i][0][0]: R[pos[(i+1,j,s)]][col]+=dl[i][0][0]
        if j<2:
            for s2 in range(2): 
                if ds[j][s2][s]: R[pos[(i,j+1,s2)]][col]+=(-1)**i*ds[j][s2][s]
    return R
D={n:delta(n) for n in range(5)}
for n in range(4): assert all(x==0 for r in mm(D[n+1],D[n]) for x in r)
H={}
for n in range(6):
    r_out=len(snf(D[n])) if n<5 else 0; inv=snf(D[n-1]) if n>0 else []
    H[n]=(len(idx[n])-r_out-len(inv),[x for x in inv if x>1])
print("H^n(Sigma;Z) (free rank, torsion):",H)
assert H[4]==(0,[4])
def in_image(vec,n):   # is vec in im D[n-1] over Z?
    A=D[n-1]; a=snf(A); b=snf([r+[v] for r,v in zip(A,vec)])
    pa=pb=1
    for x in a: pa*=x
    for x in b: pb*=x
    return len(a)==len(b) and pa==pb
def cup_yh(c_l,c):     # (c_l eps_2) x (c on the southern disc, 0 on the northern)
    return [c_l*c if (i,j,s)==(2,2,1) else 0 for (i,j,s) in idx[4]]
for c in range(-3,5):
    print("  Euler number",c,": e(N) u e(2L) zero?",in_image(cup_yh(2,c),4))
    assert in_image(cup_yh(2,c),4)==(c%2==0)
assert not in_image(cup_yh(2,1),4) and in_image(cup_yh(4,1),4)
# ---- B. the same class as an integral Bockstein of the STABLE class w_2(N) x ----
# lift x (eps_1) x w_2 (disc) to Z, apply delta, halve
lift=[1 if (i,j,s)==(1,2,1) else 0 for (i,j,s) in idx[3]]
b=[sum(r[k]*lift[k] for k in range(len(lift))) for r in D[3]]
assert all(v%2==0 for v in b); half=[v//2 for v in b]
diff=[u-v for u,v in zip(half,cup_yh(2,1))]
assert in_image(diff,4) and not in_image(half,4)
print("beta(w_2(N) x) = e(N) u e(L+L) in H^4: True, nonzero")
# ---- C. quaternion model of m = 5: gamma(u) = left multiplication by a unit quaternion on H = P_+ ----
def qm(p,q):
    a,b,c,d=p;e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
U=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
L=lambda q:[[qm(q,U[j])[i] for j in range(4)] for i in range(4)]
# At u=1 the values of gamma^{-1}d gamma on the frame i,j,k are L_i,L_j,L_k
def sgn(s): return (-1)**sum(s[i]>s[j] for i in range(len(s)) for j in range(i))
Om=mat(4,4)
for s in permutations(range(3)):
    P=mm(mm(L(U[1+s[0]]),L(U[1+s[1]])),L(U[1+s[2]])); Om=[[x+sgn(s)*y for x,y in zip(r,q)] for r,q in zip(Om,P)]
tr=sum(Om[i][i] for i in range(4)); print("m=5: tr Omega on H =",tr,"(entity: +-24)"); assert abs(tr)==24
# w = 24 * 2 pi^2 = 48 pi^2; complex trace half: 24 pi^2, the standard normalisation of degree one on SU(2)
# ---- D. Cl(m,0) by Kronecker products of real symmetric matrices; frame R = 1 + g E for m = 4 and 6, 7
def kron(a,b): return [[x*y for x in r for y in s] for r in a for s in b]
I2=[[1,0],[0,1]];X=[[0,1],[1,0]];Z=[[1,0],[0,-1]];J=[[0,-1],[1,0]]
def K(*f):
    o=[[1]]
    for g in f:o=kron(o,g)
    return o
# 3 anticommuting antisymmetric 4x4: A_i = L_i ; right multiplications B_i commute with them
A=[L(U[i]) for i in (1,2,3)]
R_=lambda q:[[qm(U[j],q)[i] for j in range(4)] for i in range(4)]
Bq=[R_(U[i]) for i in (1,2,3)]
def alg_ok(E):
    d=len(E[0]);I=[[int(i==j) for j in range(d)] for i in range(d)]
    for i,a in enumerate(E):
        assert a==[list(r) for r in zip(*a)] and mm(a,a)==I
        for c in E[:i]:
            s=[[x+y for x,y in zip(r,q)] for r,q in zip(mm(a,c),mm(c,a))]; assert not any(map(any,s))
    return d
I4=[[int(i==j) for j in range(4)] for i in range(4)]
E5=[kron(J,a) for a in A]+[kron(X,I4),kron(Z,I4)]     # Cl(5,0) on R^8
assert alg_ok(E5)==8
# Cl(6..8,0) on R^16 from octonion-type product
def octo():
    # 7 anticommuting antisymmetric maps of R^8
    return [K(J,I2,X),K(J,I2,Z),K(I2,X,J),K(I2,Z,J),K(X,J,I2),K(Z,J,I2),K(J,J,J)]
O7=octo()
E8=[kron(J,a) for a in O7]+[kron(X,K(I2,I2,I2))]; E9=E8+[kron(Z,K(I2,I2,I2))]
assert alg_ok(E9)==16
def unitpt(seed,n):
    s=[F(x) for x in seed[:n-1]];q=sum(x*x for x in s);return [2*x/(q+1) for x in s]+[(q-1)/(q+1)]
def lin(c,E):
    d=len(E[0]);o=mat(d,d)
    for x,e in zip(c,E): o=[[u+x*v for u,v in zip(r,q)] for r,q in zip(o,e)]
    return o
for m,E in ((4,E5),(6,E9),(7,E9),(8,E9)):
    d=len(E[0]);I=[[int(i==j) for j in range(d)] for i in range(d)]
    for seed in ([1,2,-1,3,F(1,2),1,-2],[0]*7,[F(2,3),-1,4,0,1,1,5]):
        g=lin(unitpt(seed,m),E[:m]);e=E[m];ge=mm(g,e)
        R=[[I[i][j]+ge[i][j] for j in range(d)] for i in range(d)]
        assert mm(R,e)==mm(g,R) and mm([list(r) for r in zip(*R)],R)==[[2*x for x in r] for r in I]
    print("m =",m,": frame from one more generator verified on R^%d"%d)
# pseudoscalar traces m=5: +-8 ; m=4 pseudoscalar symmetric square one
def prod(E):
    o=E[0]
    for e in E[1:]:o=mm(o,e)
    return o
I5=prod(E5);print("tr I (m=5) =",sum(I5[i][i] for i in range(8)))
# ---- E. a stored-count wall outside clause (4)/(5) of the two-sided entity: (RP^3)^3, type (4,6) ----
def ht(n,N):  # height of x1+..+xN on (RP^n)^N
    poly={(0,)*N:1};j=0
    while poly:
        new={}
        for mon in poly:
            for i in range(N):
                e=list(mon);e[i]+=1
                if e[i]<=n: new[tuple(e)]=new.get(tuple(e),0)^1
        poly={k:v for k,v in new.items() if v};j+=1
    return j
def sig(M):
    M=[list(map(F,r)) for r in M];n=len(M);p=q=z=0
    act=list(range(n))
    while act:
        i=next((i for i in act if M[i][i]!=0),None)
        if i is None:
            pr=next(((i,j) for i in act for j in act if M[i][j]!=0),None)
            if pr is None: z+=len(act);break
            i,j=pr
            for k in range(n):M[i][k]+=M[j][k]
            for k in range(n):M[k][i]+=M[k][j]
        piv=M[i][i];p+=piv>0;q+=piv<0;act.remove(i)
        for a in act:
            f=M[a][i]/piv
            for k in range(n):M[a][k]-=f*M[i][k]
        for a in act:M[i][a]=F(0)
    return p,q,z
print("height on (RP^3)^3:",ht(3,3)); assert ht(3,3)==4
def wall(us,t):
    l=(1,0,0,0)
    for u in us:l=qm(l,u)
    n=F(sum(x*x for x in l))
    G=[[F(0)]*10 for _ in range(10)]
    for i in range(4):
        for j in range(4):G[i][j]=(i==j)-(1-t)*l[i]*l[j]/n
    for i in range(4,10):G[i][i]=F(-1)
    return G
us=[(1,2,0,-1),(3,1,1,1),(0,1,-2,5)]
for t,s in ((F(1,2),(4,6,0)),(F(0),(3,6,1)),(F(-1,2),(3,7,0))):
    assert sig(wall(us,t))==s
    for flips in product((1,-1),repeat=3):
        assert wall([tuple(f*x for x in u) for f,u in zip(flips,us)],t)==wall(us,t)
d,p,q,k=9,4,6,4
print("wall (RP^3)^3, d=9, type (4,6), k1=4: cases k<=2, 2k>d, p=1, q=0:",[k<=2,2*k>d,p==1,q==0])
# ---- F. three stored walls: k_2 from the isomorphism alone ----
# cylinder: x!=0 -> k2>=2; k1=2. torus: x!=0 -> k2>=2; k1=2. RP^n: x^n!=0 -> k2>=n+1=k1. L(4,1) definite: k2=2 would
# make 2L trivial, e(2L)=2y in Z_4 nonzero -> k2>=3=k1.
print("RP^n heights:",[ht(n,1) for n in range(1,7)]); assert 2%4!=0
print("ALL OK")
