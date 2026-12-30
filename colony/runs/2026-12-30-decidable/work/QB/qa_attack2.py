from fractions import Fraction as F
src=open("qa_attack.py").read(); exec("def nullspace"+src.split("def nullspace")[1].split("V=dict(q=0")[0])
def solveN(basis, fs, target):
    # target = sum_j c_j f_j on span(basis); solve by gaussian elimination
    k=len(basis); A=[[dot(f,b) for f in fs]+[dot(target,b)] for b in basis]
    for c in range(k):
        p=next(i for i in range(c,k) if A[i][c]!=0); A[c],A[p]=A[p],A[c]; pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for i in range(k):
            if i!=c and A[i][c]!=0:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [A[i][k] for i in range(k)]
V=dict(q=0,u=1,d=2,l1=3,l2=4,l3=5,e1=6,e2=7,e3=8,h=9); n=10
def row(**kw):
    r=[F(0)]*n
    for k,v in kw.items(): r[V[k]]=F(v)
    return r
Bv=row(q=6,u=3,d=3)
D=[[a/3-b for a,b in zip(Bv,row(**{'l%d'%i:2,'e%d'%i:1}))] for i in (1,2,3)]
E1=row(e1=1)
rows=[row(u=1,q=-1,h=-1), row(d=1,q=-1,h=1), row(e2=1,l2=-1,h=1), row(e3=1,l3=-1,h=1), row(q=9,l1=1,l2=1,l3=1),
      row(q=3,u=6,d=-3,l1=-1,l2=-1,l3=-1,e1=-1,e2=-1,e3=-1,h=2)]
part=nullspace(rows,n); print(len(part))
co=solveN(part, D+[E1], Bv); print("symmetric, flavours separate: B = sum c_i Delta_i + k n_e:", co)
full=nullspace(rows+[row(e1=1,l1=-1,h=1)],n); cf=solveN(full, D, Bv); print(" full eq:", cf, "sum/3 =", sum(cf)/3)
# flavour-symmetric deposit Delta_i = (B-L)/3: c = sum c_i /3
c=sum(co[:3])/3; k=co[3]
# n_e^eq for flavour-symmetric Delta: solve in full eq
se=solveN(full, D, E1); s=sum(se)/3
print(" c' =",c," k =",k," s =",s," c_eq =",c+k*s," k/c_eq =",k/(c+k*s), float(k/(c+k*s)))
# broken phase, flavours separate
V=dict(u=0,w=1,n1=2,n2=3,n3=4,e1R=5); n=6
def rowb(**kw):
    r=[F(0)]*n
    for k,v in kw.items(): r[V[k]]=F(v)
    return r
Bb=rowb(u=12,w=6)
L1=rowb(n1=2,w=1,e1R=1); L2=rowb(n2=3,w=2); L3=rowb(n3=3,w=2)
Db=[[a/3-b for a,b in zip(Bb,L)] for L in (L1,L2,L3)]
E1b=rowb(e1R=1)
for wW in (4,):
    Q=rowb(u=6, w=-6-1-2-2-wW-2, n1=-1,n2=-2,n3=-2,e1R=-1)
    sph=rowb(u=9,n1=1,n2=1,n3=1,w=6)
    part=nullspace([Q,sph],n); co=solveN(part, Db+[E1b], Bb)
    full=nullspace([Q,sph,rowb(e1R=1,n1=-1,w=-1)],n); cf=solveN(full, Db, Bb); se=solveN(full, Db, E1b)
    c=sum(co[:3])/3; k=co[3]; s=sum(se)/3
    print("broken, flavours separate: coeffs", co, " c_eq =", sum(cf)/3, " k/c_eq =", k/(c+k*s), float(k/(c+k*s)), " target 1221/922 =", 1221/922)
