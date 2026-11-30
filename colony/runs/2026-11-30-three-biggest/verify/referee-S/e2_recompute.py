"""Referee S: independent recomputation for the weight-zero entity (exact)."""
import sys; sys.path.insert(0,'lib')
from fractions import Fraction as F
from itertools import product
import GA
# ---------- (i),(ii) counts from the literature table (Boyle-Turok Eqs 13,16a,16b as fetched) -------
s=(F(1),F(1),F(1)); h=(F(11,2),F(3),F(-2)); v=(F(62),F(12),F(2)); z=(F(-28),F(-8),F(2))
GA.check("4h+v+3z=0", all(4*a+b+3*c==0 for a,b,c in zip(h,v,z)))
def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
GA.check("det(s,h,z) = 75 (as claimed)", abs(det3(s,h,z))==75)
GA.check("rank(h,v,z)=2, s outside", GA.rank_of_vectors([h,v,z])==2 and GA.rank_of_vectors([h,v,z,s])==3)
# brute force: for n0 in 0..20 and n' in 0..200, which (n0,n') cancel a and c with 48 Weyl, 12 vectors
sols=[(n0,n) for n0 in range(0,21) for n in range(0,201) if n0+1008-28*n==0 and n0+288-8*n==0]
GA.check("only (n0,n')=(0,36) cancels both anomaly weights for 48 Weyl + 12 vectors", sols==[(0,36)])
GA.check("n0=8: a asks 254/7, c asks 37", F(1016,28)==F(254,7) and F(296,8)==37)
GA.check("no whole n' cancels a with n0=8", all(8+1008-28*n!=0 for n in range(0,100)))
# general n0: find any integer solution of all three with n0 in 1..30, n_half,n1,n' in 0..120
found=[(n0,a,b,c) for n0 in range(1,31) for b in range(0,31) for c in range(0,121)
       for a in [None] if False]
# solve linear: given n0,n1 -> unknowns n_half,n' from first two eqs, check third
bad=[]
for n0 in range(1,31):
    for n1 in range(0,40):
        # n0 + 11/2 nh + 62 n1 - 28 np = 0 ; n0 + 3 nh + 12 n1 - 8 np = 0
        A=[[F(11,2),F(-28)],[F(3),F(-8)]]; r=[-(n0+62*n1),-(n0+12*n1)]
        d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
        nh=(r[0]*A[1][1]-A[0][1]*r[1])/d; np_=(A[0][0]*r[1]-r[0]*A[1][0])/d
        if n0-2*nh+2*n1+2*np_==0: bad.append((n0,n1,nh,np_))
GA.check("no real solution of all three with n0 in 1..30", bad==[])
# ---------- (iii) commutator identity on polynomials, own implementation ----------
eta=(1,-1,-1,-1)
def padd(p,q,c=1):
    r=dict(p)
    for k,v_ in q.items(): r[k]=r.get(k,0)+c*v_
    return {k:v_ for k,v_ in r.items() if v_}
def pd(p,b):
    r={}
    for k,c in p.items():
        if k[b]:
            kk=list(k); kk[b]-=1; r[tuple(kk)]=r.get(tuple(kk),0)+c*k[b]
    return r
def px(p,b):  # multiply by x^b (upper index)
    r={}
    for k,c in p.items():
        kk=list(k); kk[b]+=1; r[tuple(kk)]=r.get(tuple(kk),0)+c
    return r
def box(p):
    r={}
    for b in range(4): r=padd(r,pd(pd(p,b),b),eta[b])
    return r
def xdot(p):
    r={}
    for b in range(4): r=padd(r,px(pd(p,b),b))
    return r
def Q(p):
    r={}
    for b in range(4): r=padd(r,px(px(p,b),b),eta[b])
    return r
def K(p,b,D):   # 2 x_b (x.d) - Q(x) d_b + 2 D x_b, x_b = eta_b x^b, d_b = d/dx^b (= e_b . nabla)
    t1={k:2*eta[b]*c for k,c in px(xdot(p),b).items()}
    t2=Q(pd(p,b))
    t3={k:2*D*eta[b]*c for k,c in px(p,b).items()}
    return padd(padd(t1,t2,-1),t3)
def boxj(p,j):
    for _ in range(j): p=box(p)
    return p
import itertools
g={}
coef=[F(3),F(-2),F(5,7),F(1),F(-4,3),F(2,9),F(7),F(-1,5)]
mons=[m for m in itertools.product(range(4),repeat=4) if sum(m)<=7]
for i,m in enumerate(mons): g[m]=coef[i%8]+i
ok=True
for j in (1,2,3):
    for D in (F(0),F(1),F(-1,2),F(3)):
        for b in range(4):
            lhs=padd(boxj(K(g,b,D),j),K(boxj(g,j),b,D+2*j),-1)
            rhs={k:4*j*(D+j-2)*c for k,c in pd(boxj(g,j-1),b).items()}
            ok&= padd(lhs,rhs,-1)=={}
GA.check("[Box^j K^(D)] identity, j=1,2,3, four D, all b, own polynomial engine", ok)
GA.check("weight 0 (D=0): j with zero remainder are 0 and 2", [j for j in range(0,6) if j==0 or (0+j-2)==0]==[0,2])
# ---------- (vi) centraliser in Cl(2,4) as a kernel (not by the blade argument) ----------
sq=(1,-1,-1,-1,1,-1)     # e0..e3, e+, e-
blades=GA.all_blades(6)
def comm(x,y): return GA.sub(GA.mul(x,y,sq),GA.mul(y,x,sq))
gens=[GA.mul(GA.gen(a),GA.gen(b),sq) for a in range(4) for b in range(a+1,4)]
E=GA.mul(GA.gen(4),GA.gen(5),sq)
# use a non-orthogonal generic Lorentz set: boost-rotated combos to avoid blade shortcuts
gens2=[GA.add(gens[0],GA.scal(F(2),gens[3])),GA.add(gens[1],GA.scal(F(-3),gens[5])),gens[2],gens[4],gens[3],gens[5]]
rows=[]
for bl in blades:
    x={bl:F(1)}
    vec=[]
    for gg in gens2+[E]:
        vec+=GA.basis_vector_of(comm(x,gg),blades)
    rows.append(vec)
# kernel dim = 64 - rank of the 64 x (7*64) map
rk=GA.rank_of_vectors(rows)
GA.check("centraliser of Lorentz bivectors and E has dimension 4", 64-rk==4)
I4=GA.mul(GA.mul(GA.gen(0),GA.gen(1),sq),GA.mul(GA.gen(2),GA.gen(3),sq),sq)
cands=[GA.sc(1),I4,E,GA.mul(I4,E,sq)]
GA.check("1, I4, E, I4E are in it", all(all(GA.is_zero(comm(c,gg)) for gg in gens+[E]) for c in cands))
odd=[b for b in blades if (len(b)*(len(b)-1)//2)%2==1]
GA.check("reversion-odd part has dimension 36", len(odd)==36)
GA.check("of the four, exactly E and I4E are reversion-odd", [GA.eq(GA.reverse(c),GA.neg(c)) for c in cands]==[False,False,True,True])
# ---------- (viii) identity with a(eta) a rational function, via GA.RF (own route through a, not s) ----
RF=GA.RF
eta_=RF.var()
for a in (RF([F(1),F(2),F(0),F(1,3)]), RF([F(2),F(-1,2),F(3,5),F(0),F(1,7)])):
    one=RF.const(1)
    ap=a.deriv()
    sp=ap/a                      # s'
    adot=ap/a                    # da/dt = a'/a
    H=ap/(a*a)
    addot_over_a=(adot.deriv()/a)/a
    Eu=RF.const(24)*H*H*addot_over_a
    R=RF.const(6)*(addot_over_a+H*H)
    a2=a*a; a4=a2*a2
    boxR=((a2*R.deriv()).deriv())/a4
    lhs1=a4*Eu; rhs1=RF.const(8)*(sp*sp*sp).deriv()
    s2=sp.deriv(); s3=s2.deriv(); s4=s3.deriv()
    lhs2=a4*boxR; rhs2=RF.const(6)*s4-RF.const(36)*sp*sp*s2
    GA.check("a^4 E = 8 (s'^3)'", lhs1.eqrf(rhs1))
    GA.check("a^4 Box R = 6 s'''' - 36 s'^2 s''", lhs2.eqrf(rhs2))
    GA.check("a^4 (E + 2/3 Box R) = 4 s''''", (lhs1+RF.const(F(2,3))*lhs2).eqrf(RF.const(4)*s4))
# amplitude 45/w and the fitted b
w=1016
GA.check("1/(192 pi^2 b) at b=2alpha/3, alpha=w/(5760 pi^2): = 45/w", F(192)*F(2,3)/5760==F(1,45))
r_lo=F(45,1016)/F("2.13e-9"); r_hi=F(45,1008)/F("2.07e-9")
GA.check("ratio to A_s in (2.0e7, 2.2e7)", r_lo>2*10**7 and r_hi<22*10**6)
# McFadden-Skenderis count 16/(pi^2 A_s), pi^2 in (9.869, 9.870)
lo=16/(F("9.870")*F("2.13e-9")); hi=16/(F("9.869")*F("2.07e-9"))
GA.check("MS count in (7.6e8, 7.9e8)", lo>76*10**7 and hi<79*10**7)
print("failures:",GA.FAILURES)
