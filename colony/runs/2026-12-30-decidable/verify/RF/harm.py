"""RF: exact recomputation with sympy, no store code."""
import sympy as sp
x=sp.symbols('x1:4'); th,ph=sp.symbols('theta phi',positive=True)
# spinors: 1 - x^grad = 1 + sigma.L ; count kernel of (1+sigma.L -/+ (k+1)) on harmonic 2-spinors, degree d
I=sp.I; s=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-I],[I,0]]),sp.Matrix([[1,0],[0,-1]])]
def Lz(n,f): i,j=[(1,2),(2,0),(0,1)][n]; return -I*(x[i]*sp.diff(f,x[j])-x[j]*sp.diff(f,x[i]))
def mon(d): return [x[0]**a*x[1]**b*x[2]**(d-a-b) for a in range(d+1) for b in range(d+1-a)]
def vec(f,m): p=sp.Poly(sp.expand(f),*x); return [p.coeff_monomial(q) for q in m]
def harm(d):
    m=mon(d); l=[sum(sp.diff(q,v,2) for v in x) for q in m]
    if d<2: return m
    M=sp.Matrix([vec(q,mon(d-2)) for q in l]).T
    return [sum(c*q for c,q in zip(v,m)) for v in M.nullspace()]
for d in range(4):
    H=harm(d); m=mon(d); B=sp.Matrix([vec(h,m) for h in H]).T; n=len(H); K=sp.zeros(2*n)
    G=(B.T*B).inv()*B.T
    Ls=[sp.Matrix([list(G*sp.Matrix(vec(Lz(a,h),m))) for h in H]).T for a in range(3)]
    K=sp.eye(2*n)+sum((sp.kronecker_product(s[a],Ls[a]) for a in range(3)),sp.zeros(2*n))
    print('degree',d,'complex eigenvalues of 1+sigma.L',{k:v for k,v in K.eigenvals().items()})
print('expected: +(d+1) x 2(d+1), -d x 2d  (times 4 real per column pair: 8(k+1) per sign after the involution)')
# tensors in polar components: Z=2Hess-Lap g ; norm ratio for three Y, and divergence
S,C=sp.sin(th),sp.cos(th); pol={x[0]:S*sp.cos(ph),x[1]:S*sp.sin(ph),x[2]:C}
I2=lambda f: sp.integrate(sp.integrate(sp.expand(sp.expand_trig(sp.simplify(f*S))),(ph,0,2*sp.pi)),(th,0,sp.pi))
for l,Y in ((2,x[0]*x[1]),(3,x[2]*(x[0]**2-x[1]**2)),(4,x[0]*x[1]*(x[0]**2-x[1]**2))):
    y=Y.subs(pol); a=sp.diff(y,th); b=sp.diff(y,ph)/S
    Zt=sp.diff(y,th,2)-C/S*a-sp.diff(y,ph,2)/S**2; Zx=2*(sp.diff(b,th))  # hat components: Ztt=-Zpp, Ztp
    r=sp.simplify(I2(2*Zt**2+2*Zx**2)/I2(y**2)); dt=sp.diff(Zt,th)+2*C/S*Zt+sp.diff(Zx,ph)/S; dp=sp.diff(Zx,th)+2*C/S*Zx-sp.diff(Zt,ph)/S
    k=(l-1)*(l+2); print('l',l,'norm ratio',r,'expected',2*(l-1)*l*(l+1)*(l+2),'div ok',sp.simplify(dt+k*a)==0,sp.simplify(dp+k*b)==0)
