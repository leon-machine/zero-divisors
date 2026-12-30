"""RQ's own route: characteristic polynomial, sign-change bisection, Lagrange projectors in rational intervals."""
from fractions import Fraction as F
def texture(a): 
    a0,a1,a2=a; return [[1+a1,F(1),1+a2],[F(1),1-a1,1-a2],[1+a2,1-a2,1+a0]]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def light(b,rho):
    B=texture(b); B0=[[B[i][j]-1 for j in range(3)] for i in range(3)]
    q=[sum(r) for r in B]; Pi=[[F(int(i==j))-F(1,3) for j in range(3)] for i in range(3)]
    X=mul(mul(B0,Pi),B0)
    return [[X[i][j]+q[i]*q[j]/(3*rho) for j in range(3)] for i in range(3)]
def cp(M):
    t=M[0][0]+M[1][1]+M[2][2]; M2=mul(M,M); t2=sum(M2[i][i] for i in range(3))
    M3=mul(M2,M); t3=sum(M3[i][i] for i in range(3))
    e1=t; e2=(e1*t-t2)/2; e3=(e2*t-e1*t2+t3)/3
    return e1,e2,e3
def roots(M,w=F(1,10**40)):
    e1,e2,e3=cp(M); p=lambda x: x**3-e1*x*x+e2*x-e3
    R=1+max(sum(map(abs,r)) for r in M)
    # critical points of p, bracketed by bisection of p'
    dp=lambda x:3*x*x-2*e1*x+e2
    mid=e1/3
    def bis(f,lo,hi):
        s=f(lo)
        if f(hi)==0: return hi,hi
        assert s==0 or (s>0)!=(f(hi)>0)
        if s==0: return lo,lo
        while hi-lo>w:
            m=(lo+hi)/2; m=F((m*10**45).__floor__(),10**45) if hi-lo>F(1,10**44) else m
            v=f(m)
            if v==0: return m,m
            if (v>0)==(s>0): lo=m
            else: hi=m
        return lo,hi
    c1=bis(dp,-R,mid)[0]; c2=bis(dp,mid,R)[1]
    return [bis(p,-R,c1),bis(p,c1,c2),bis(p,c2,R)]
def iadd(a,b): return (a[0]+b[0],a[1]+b[1])
def isub(a,b): return (a[0]-b[1],a[1]-b[0])
def imul(a,b):
    p=[x*y for x in a for y in b]; return (min(p),max(p))
def idiv(a,b): assert b[0]>0 or b[1]<0; return imul(a,(1/b[1],1/b[0]))
def proj(M,l,i):
    j,k=[x for x in range(3) if x!=i]
    I=lambda a,b:F(int(a==b))
    A=[[isub((M[a][b],)*2,imul(l[j],(I(a,b),)*2)) for b in range(3)] for a in range(3)]
    C=[[isub((M[a][b],)*2,imul(l[k],(I(a,b),)*2)) for b in range(3)] for a in range(3)]
    d=imul(isub(l[i],l[j]),isub(l[i],l[k]))
    out=[]
    for a in range(3):
        r=[]
        for b in range(3):
            s=(F(0),F(0))
            for c in range(3): s=iadd(s,imul(A[a][c],C[c][b]))
            r.append(idiv(s,d))
        out.append(r)
    return out
def ab(x): return x if x[0]>=0 else ((-x[1],-x[0]) if x[1]<=0 else (F(0),max(-x[0],x[1])))
def obs(a,b,rho,inv=False):
    Me,N=texture(a),light(b,rho); le,ln=roots(Me),roots(N)
    oe=sorted(range(3),key=lambda i:ab(le[i])[1]); on=sorted(range(3),key=lambda i:ab(ln[i])[1])
    if inv: on=[on[1],on[2],on[0]]
    Pe=[proj(Me,le,i) for i in oe]; Pn=[proj(N,ln,i) for i in on]
    U=[[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            s=(F(0),F(0))
            for x in range(3):
                for y in range(3): s=iadd(s,imul(Pe[i][x][y],Pn[j][x][y]))
            U[i][j]=s
    one=(F(1),F(1)); c=isub(one,U[0][2])
    m=[ab(ln[i]) for i in on]; me=[ab(le[i]) for i in oe]
    sq=lambda z:(z[0]**2,z[1]**2)
    d21=isub(sq(m[1]),sq(m[0])); d31=isub(sq(m[1]),sq(m[2])) if inv else isub(sq(m[2]),sq(m[0]))
    lo=max(F(73,10**6)/d21[0],F(245,10**5)/d31[0]); hi=min(F(77,10**6)/d21[1],F(255,10**5)/d31[1])
    r=lambda z:(float(z[0]),float(z[1]-z[0]))
    L=m[2] if inv else m[0]; S=sum(float(x[0]) for x in m)
    return dict(em=r(idiv(me[0],me[1])),mt=r(idiv(me[1],me[2])),s12=r(idiv(U[0][1],c)),s23=r(idiv(U[1][2],c)),s13=r(U[0][2]),
      scale=lo<hi, light_meV=(1e3*float(L[0])*float(lo)**.5,1e3*float(L[1])*float(hi)**.5), sum_meV=(1e3*S*float(lo)**.5,1e3*S*float(hi)**.5), ratio=float(d21[0]/d31[0]))
def norm(b):
    B=texture(b); return max(max(map(abs,map(float,x))) for x in roots([[B[i][j]-1 for j in range(3)] for i in range(3)]))
if __name__=='__main__':
    import sys; sys.path.insert(0,'/home/claude/zero-divisors/store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120'); sys.path.insert(0,'/home/claude/zero-divisors/lib'); sys.path.insert(0,'/home/claude/zero-divisors')
    import types; 
    try: import tp_premise
    except ImportError: m=types.ModuleType('tp_premise'); m.premise=lambda x:None; sys.modules['tp_premise']=m
    import importlib.util as iu
    sp=iu.spec_from_file_location('c','/home/claude/zero-divisors/store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120/check.py'); c=iu.module_from_spec(sp); sp.loader.exec_module(c)
    for n,(a,b,rho) in c.INST.items():
        o=obs(a,b,rho,n=='inverted'); print(n,'|A|,|B|=%.4f %.4f'%(norm(a),norm(b)),'|B|^2|rho|=%.3g b0^2|rho|=%.3g'%(norm(b)**2*abs(float(rho)),float(b[0]**2*abs(rho)))); 
        for k,v in o.items(): print('   ',k,v)
        # Lemma-order prediction for m1/m2 from the light-plane compression [[2k/3, x],[x,0]] of B
        k=float(b[0])*2/3; x=float(2*b[2]-b[1])  # sign/normalisation fixed below
        import math
        ho=(1/math.sqrt(2),-1/math.sqrt(2),0); he=(1/math.sqrt(6),1/math.sqrt(6),-2/math.sqrt(6))
        B=[[float(z)-1 for z in r] for r in texture(b)]
        q=lambda u,v:sum(u[i]*B[i][j]*v[j] for i in range(3) for j in range(3))
        k,x,z=q(he,he),q(he,ho),q(ho,ho); 
        disc=math.sqrt(k*k+4*x*x); s1,s2=(abs(k)+disc)/2,(disc-abs(k))/2
        print('    lemma-order m1/m2 = %.3f (x/k=%.2f, oo=%.1e)'%((s2/s1)**2,x/k if k else 0,z))
