import sys, importlib.util
sys.path.insert(0, 'lib'); sys.path.insert(0, 'tp'); sys.path.insert(0, '.')
from fractions import Fraction as F
import GA
spec = importlib.util.spec_from_file_location('fm', 'store/claims/synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models/check.py')
try:
    fm = importlib.util.module_from_spec(spec); spec.loader.exec_module(fm)
except Exception as e:
    print('import fail', e); raise
D=4; ETA=fm.ETA
Q=fm.Q; mdot=fm.mdot; madd=fm.madd; mscal=fm.mscal; dyad=fm.dyad; outer=fm.outer; idmat=fm.idmat
trace=fm.trace; pair=fm.pair; mapvec=fm.mapvec; flat=fm.flat; rank=fm.rank
G=fm.einstein_closed
def Rsc(H,p): return Q(p)*trace(H)-mdot(p,mapvec(H,p))
def Smap(H,p): return mscal(Rsc(H,p), madd(mscal(Q(p),idmat()),dyad(p),-1))
# check Rsc against engine
H0=[[F(x) for x in r] for r in fm.GENERIC]; H0=madd(H0,[list(r) for r in zip(*H0)])
p0=(3,1,0,2)
print('scalar curv engine vs closed', fm.scalar_curv(H0,p0), Rsc(H0,p0), 'einstein eq', fm.einstein(H0,p0)==G(H0,p0))
# 1. classification at degree 2n
def structures(H,p,n):
    q=Q(p); hp=mapvec(H,p); tau=trace(H); php=mdot(p,hp)
    out=[mscal(q**n,H), mscal(q**(n-1),outer(p,hp)), mscal(q**n*tau,idmat()), mscal(q**(n-1)*tau,dyad(p)), mscal(q**(n-1)*php,idmat())]
    if n>=2: out.append(mscal(q**(n-2)*php,dyad(p)))
    return out
PS=[(3,1,0,2),(0,1,2,2),(1,2,0,1),(2,1,1,-1),(5,3,0,4),(1,0,0,0),(1,1,1,1)]
SB=fm.sym_basis()
def classify(n):
    rows=[]
    for p in PS:
        # displacement invariance
        for j in range(4):
            xi=fm.unit(j)
            Hd=outer(p,xi)
            st=structures(Hd,p,n)
            for m in range(4):
                for k in range(4):
                    rows.append([s[m][k] for s in st])
        # conserved values
        for Hb in SB:
            st=structures(Hb,p,n)
            vals=[mapvec(s,p) for s in st]
            for m in range(4): rows.append([v[m] for v in vals])
    ncol=len(rows[0])
    return ncol, ncol-rank(rows)
for n in (1,2,3,4):
    print('degree',2*n,'structures, solutions', classify(n))
# without conservation: displacement only
def classify_d(n, cons):
    rows=[]
    for p in PS:
        for j in range(4):
            Hd=outer(p,fm.unit(j)); st=structures(Hd,p,n)
            for m in range(4):
                for k in range(4): rows.append([s[m][k] for s in st])
    ncol=len(rows[0]); return ncol-rank(rows)
print('displacement-invariant only:', [classify_d(n,0) for n in (1,2,3)])
# 2. exchange of member a G + b S
def Pi(p): return madd(idmat(),dyad(p),-1/Q(p))
def solve_field(Ssrc,p,a,b):
    q=Q(p); trS=trace(Ssrc)
    tf=madd(Ssrc,Pi(p),-trS/3)
    # ansatz h = 2/(a q) tf + lam trS Pi ; find lam
    h1=mscal(2/(a*q),tf)
    op=lambda H: madd(mscal(a,G(H,p)),Smap(H,p),b)
    r1=madd(Ssrc,op(h1),-1)   # residual, should be multiple of Pi
    oPi=op(Pi(p))
    # find lam: lam*trS*oPi = r1
    lam=None
    for m in range(4):
        for k in range(4):
            if oPi[m][k]!=0: lam=r1[m][k]/oPi[m][k]; break
        if lam is not None: break
    h=madd(h1,Pi(p),lam)
    assert op(h)==Ssrc
    return h
T1=fm.conserved_part(H0,p0)
H1=[[F(x) for x in r] for r in fm.GENERIC2]
for p in [(3,1,0,2),(0,1,2,2),(2,1,1,-1)]:
    Ta=fm.conserved_part(H0,p); Tb=fm.conserved_part(H1,p); q=Q(p)
    for (nu,mu) in [(F(0),F(1,13)),(F(1,7),F(0)),(F(1,7),F(1,21)),(F(-2,5),F(3,11))]:
        a=1+nu*q; b=mu
        h=solve_field(Tb,p,a,b)
        ex=F(1,2)*pair(Ta,h)
        pred=((pair(Ta,Tb)-F(1,3)*trace(Ta)*trace(Tb))/a - F(1,6)*trace(Ta)*trace(Tb)/(a-3*b*q))/q
        print(p,nu,mu,ex==pred, 'trace of op factor check')
# 3. curvature squares at first order
S13=fm.S
def biv_basis():
    out=[]
    for m in range(4):
        for n in range(m+1,4):
            out.append((fm.wedge(fm.E[m],fm.E[n]), fm.wedge(fm.REC[n],fm.REC[m])))  # B, reciprocal with B.rec=1?
    return out
BB=biv_basis()
for B,Br in BB[:1]:
    print('norm', fm.bsc(B,Br))
def quad_forms(Ha,Hb,p):
    """bilinear forms: K=4 Tr(R_a R_b), Ric.Ric, R R"""
    K=F(0)
    for B,Br in BB:
        K+=fm.bsc(Br, fm.riem(Ha,p,fm.riem(Hb,p,B)))
    K*=4
    Ra=fm.ricci_mat(Ha,p); Rb=fm.ricci_mat(Hb,p)
    return K, pair(Ra,Rb), trace(Ra)*trace(Rb)
p=(3,1,0,2)
Hs=[H0, madd(H1,[list(r) for r in zip(*H1)])]
for Ha in Hs:
    K,r2,s2=quad_forms(Ha,Ha,p)
    print('K,Ric2,R2',K,r2,s2,'Euler',K-4*r2+s2)
# gradient of W^2 = K - 2Ric2 + R2/3 and of R2, Ric2
def grad(form, H, p):
    # d/dh of form(h,h) = 2 form(h, delta); grad matrix g with <delta,g>=2 form(H,delta)
    g=[[F(0)]*4 for _ in range(4)]
    for m in range(4):
        for n in range(4):
            dl=[[F(0)]*4 for _ in range(4)]
            dl[m][n]+=F(1,2); dl[n][m]+=F(1,2)
            val=2*form(H,dl,p)
            g[m][n]=val*ETA[m]*ETA[n]
    return g
fW=lambda A,B,p: (lambda t: t[0]-2*t[1]+t[2]/3)(quad_forms(A,B,p))
fR=lambda A,B,p: quad_forms(A,B,p)[2]
fE=lambda A,B,p: (lambda t: t[0]-4*t[1]+t[2])(quad_forms(A,B,p))
for p in [(3,1,0,2),(0,1,2,2)]:
  for Ha in Hs:
    gW=grad(fW,Ha,p); gR=grad(fR,Ha,p); gE=grad(fE,Ha,p)
    QG=mscal(Q(p),G(Ha,p)); Sm=Smap(Ha,p)
    # solve gW = x QG + y S
    rows=[[QG[m][n],Sm[m][n],gW[m][n]] for m in range(4) for n in range(4)]
    print('rank [QG,S]',rank([r[:2] for r in rows]),'aug',rank(rows), 'gE zero', all(x==0 for r in gE for x in r), 'gR==2S', gR==mscal(2,Sm))
    # find x,y by least: use two entries
    import itertools
    for (i,j) in itertools.combinations(range(16),2):
        a1,b1,c1=rows[i]; a2,b2,c2=rows[j]
        det=a1*b2-a2*b1
        if det!=0:
            x=(c1*b2-c2*b1)/det; y=(a1*c2-a2*c1)/det; print('gW = x QG + y S:',x,y); break
    print('trace gW', trace(gW))
