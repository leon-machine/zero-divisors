"""QB attack on QA: independent routes. Exact arithmetic."""
from fractions import Fraction as F
import itertools, random
# (1) det(J + B) = -(b0 b1^2 + (b1 - 2 b2)^2), by the matrix determinant lemma det(B + u u^T) = det B + u^T adj(B) u
def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
def adj3(m):
    c=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows=[r for r in range(3) if r!=i]; cols=[k for k in range(3) if k!=j]
            minor=m[rows[0]][cols[0]]*m[rows[1]][cols[1]]-m[rows[0]][cols[1]]*m[rows[1]][cols[0]]
            c[j][i]=(-1)**(i+j)*minor
    return c
random.seed(7)
ok=True
for _ in range(200):
    b0,b1,b2=[F(random.randint(-9,9),random.randint(1,7)) for _ in range(3)]
    B=[[b1,0,b2],[0,-b1,-b2],[b2,-b2,b0]]
    JB=[[B[i][j]+1 for j in range(3)] for i in range(3)]
    lemma=det3(B)+sum(adj3(B)[i][j] for i in range(3) for j in range(3))
    ok = ok and det3(JB)==lemma==-(b0*b1*b1+(b1-2*b2)**2)
print("det(J+B) identity, 200 rational points, two routes:", ok)

# (2) conversion with one right-handed electron out of equilibrium: standard chemical-potential method
def nullspace(rows, n):
    m=[r[:] for r in rows]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(m)) if m[i][c]!=0),None)
        if p is None: continue
        m[r],m[p]=m[p],m[r]; pv=m[r][c]; m[r]=[x/pv for x in m[r]]
        for i in range(len(m)):
            if i!=r and m[i][c]!=0:
                fct=m[i][c]; m[i]=[a-fct*b for a,b in zip(m[i],m[r])]
        piv.append(c); r+=1
        if r==len(m): break
    free=[c for c in range(n) if c not in piv]; basis=[]
    for fc in free:
        v=[F(0)]*n; v[fc]=F(1)
        for i,pc in enumerate(piv): v[pc]=-m[i][fc]
        basis.append(v)
    return basis
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def solve2(basis, f1, f2, target):
    # express target = c f1 + k f2 on a 2-dim solution space
    a11,a12=dot(f1,basis[0]),dot(f1,basis[1]); a21,a22=dot(f2,basis[0]),dot(f2,basis[1]); t1,t2=dot(target,basis[0]),dot(target,basis[1])
    # c a11 + k a21 = t1 ; c a12 + k a22 = t2
    det=a11*a22-a12*a21
    return (t1*a22-t2*a21)/det, (a11*t2-a12*t1)/det
V=dict(q=0,u=1,d=2,l1=3,l2=4,l3=5,e1=6,e2=7,e3=8,h=9); n=10
def row(**kw):
    r=[F(0)]*n
    for k,v in kw.items(): r[V[k]]=F(v)
    return r
Bv=row(q=6,u=3,d=3)                      # B = N_f (2 q + u + d)
Lv=row(l1=2,l2=2,l3=2,e1=1,e2=1,e3=1)
BLv=[a-b for a,b in zip(Bv,Lv)]
E1=row(e1=1)
def sym(NH, flavour_mix, e1_eq):
    rows=[row(u=1,q=-1,h=-1), row(d=1,q=-1,h=1), row(e2=1,l2=-1,h=1), row(e3=1,l3=-1,h=1),
          row(q=9,l1=1,l2=1,l3=1),
          [a for a in row(q=3,u=6,d=-3,l1=-1,l2=-1,l3=-1,e1=-1,e2=-1,e3=-1,h=2*NH)]]
    if flavour_mix: rows += [row(l1=1,l2=-1), row(l2=1,l3=-1)]
    if e1_eq: rows.append(row(e1=1,l1=-1,h=1))
    return nullspace(rows,n)
for NH in (1,):
    full=sym(NH,True,True); assert len(full)==1
    c_eq=dot(Bv,full[0])/dot(BLv,full[0]); s=dot(E1,full[0])/dot(BLv,full[0])
    part=sym(NH,True,False); assert len(part)==2
    c,k=solve2(part,BLv,E1,Bv)
    print("symmetric, N_H=%d: c_eq = %s ; n_e^eq/(B-L) = %s ; B = %s (B-L) + %s n_e ; check c + k s = %s ; k/c_eq = %s = %.6f"%(NH,c_eq,s,c,k,c+k*s,k/c_eq,float(k/c_eq)))
# broken phase (Harvey-Turner): variables uL=uR=u, d = u + w, nu_i, e_i = nu_i + w (both chiralities), w; h0 = 0; Q = 0
V=dict(u=0,w=1,n1=2,n2=3,n3=4,e1R=5); n=6
def rowb(**kw):
    r=[F(0)]*n
    for k,v in kw.items(): r[V[k]]=F(v)
    return r
# species potentials: u_L=u_R=u (3 fam x 3 col), d_L=d_R=u+w, nu_iL = n_i, e_iL = n_i + w, e_iR = n_i + w (i=2,3), e_1R free
Bb=rowb(u=12,w=6)                         # 3 fam * (2u + 2d) * 3 col / 3
Lb=[a+b for a,b in zip(rowb(n1=2,n2=3,n3=3,w=1+2+2), rowb(e1R=1))]   # nu_i + e_iL + e_iR
BLb=[a-b for a,b in zip(Bb,Lb)]
E1b=rowb(e1R=1)
def broken(NH, e1_eq):
    # Q = 0: 3*3*(2/3)*2u - 3*3*(1/3)*2(u+w) - sum_i [(n_i+w) + e_iR] - bosons: W (3 pol-> weight 2*... ) use Harvey-Turner: Q = 2 N (2u) ... explicit:
    # up quarks: charge 2/3, 3 col, 3 fam, 2 chir: 2/3*3*3*2 u = 12 u ; down: -1/3*3*3*2 (u+w) = -6(u+w)
    # charged leptons: -[(n1+w)+e1R + 2(n2+w) + 2(n3+w)] ; W^-: boson, 3 polarisations ~ weight 2*... Harvey-Turner: -4 w for W, and charged Higgs -2 NH w ... phi^-: mu = w (since h0=0): boson weight 2 each
    Q=rowb(u=12-6, w=-6-1-2-2-4-2*NH, n1=-1,n2=-2,n3=-2,e1R=-1)
    rows=[Q, rowb(u=9,w=3*3*1,n1=1,n2=1,n3=1) if False else rowb(u=3*3,n1=1,n2=1,n3=1,w=3*2), rowb(n1=1,n2=-1), rowb(n2=1,n3=-1)]
    if e1_eq: rows.append(rowb(e1R=1,n1=-1,w=-1))
    return nullspace(rows,n)
full=broken(1,True); assert len(full)==1
c_eq=dot(Bb,full[0])/dot(BLb,full[0]); s=dot(E1b,full[0])/dot(BLb,full[0])
part=broken(1,False); assert len(part)==2
c,k=solve2(part,BLb,E1b,Bb)
print("broken, N_H=1: c_eq = %s ; n_e^eq/(B-L) = %s ; B = %s (B-L) + %s n_e ; k/c_eq = %s = %.6f"%(c_eq,s,c,k,k/c_eq,float(k/c_eq)))
print("targets: 7821/6734 = %.6f ; 1221/922 = %.6f"%(7821/6734, 1221/922))
