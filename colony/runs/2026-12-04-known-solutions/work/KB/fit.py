import sys; sys.path.insert(0,'/home/claude/phys-graph/lib')
exec(open("/home/claude/phys-graph/store/claims/synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field/check.py").read().replace("from tp_premise import premise","premise=lambda x:None"))
m=Fr(1)
p=(Fr(5,4),Fr(3,4),0,0); pp=(Fr(13,12),0,Fr(5,12),0)
q=vadd(pp,p,-1)
def fit(x,y,z):
    k=vadd(vscal(-y,q),vscal(z,p)); kp=vadd(vscal(1-y,q),vscal(z,p))
    L,R=shell(pp,m),shell(p,m)
    rows=[];rhs=[]
    res=None
    for mu in range(4):
        N=GA.add(*[mul(GU[n],GA.add(vec(kp),GA.sc(m)),GU[mu],GA.add(vec(k),GA.sc(m)),G[n]) for n in range(4)])
        M_=mul(L,N,R)
        b1=mul(L,GU[mu],R); b2=mul(L,GA.sc(vadd(p,pp)[mu]),R); b3=mul(L,GA.sc(q[mu]),R)
        for bl in set(M_)|set(b1)|set(b2)|set(b3):
            rows.append([b1.get(bl,Fr(0)),b2.get(bl,Fr(0)),b3.get(bl,Fr(0))]); rhs.append(M_.get(bl,Fr(0)))
    # solve via normal equations exactly
    A=[[sum(r[i]*r[j] for r in rows) for j in range(3)] for i in range(3)]
    bb=[sum(r[i]*v for r,v in zip(rows,rhs)) for i in range(3)]
    sol=GA.field_solve(A,bb) if hasattr(GA,'field_solve') else None
    return sol, rows, rhs
for (x,y,z) in [(Fr(1,2),Fr(1,3),Fr(1,6)),(Fr(1,5),Fr(1,5),Fr(3,5))]:
    sol,rows,rhs=fit(x,y,z)
    print(x,y,z,sol, 2*m*z*(1-z), -2*m*(z-2)*(x-y))
    print(all(sum(r[i]*sol[i] for i in range(3))==v for r,v in zip(rows,rhs)))
