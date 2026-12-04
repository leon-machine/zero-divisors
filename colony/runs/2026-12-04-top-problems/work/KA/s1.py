import sys
sys.path.insert(0,'/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA
S=GA.sig(1,3)
def vec(c): return {(i,):F(c[i]) for i in range(4) if c[i]!=0}
def comp(x): return [x.get((i,),F(0)) for i in range(4)]
BIV=[(i,j) for i in range(4) for j in range(i+1,4)]
def act(B,u):  # B.u = (Bu-uB)/2
    return GA.scal(F(1,2),GA.sub(GA.mul(B,u,S),GA.mul(u,B,S)))
def stab(k):
    rows=[]
    cols=[comp(act({b:F(1)},vec(k))) for b in BIV]
    M=[[cols[j][i] for j in range(6)] for i in range(4)]
    ker=GA.field_kernel(M)
    return [ {BIV[j]:v[j] for j in range(6) if v[j]!=0} for v in ker]
def invariant_forms(gens):
    # unknown W[i][j] (16); W(B.u,w)+W(u,B.w)=0
    rows=[]
    for B in gens:
        A=[comp(act(B,vec([1 if i==m else 0 for i in range(4)]))) for m in range(4)] # A[m]=B.e_m comps
        for m in range(4):
            for n in range(4):
                row=[F(0)]*16
                for i in range(4):
                    row[i*4+n]+=A[m][i]
                    row[m*4+i]+=A[n][i]
                rows.append(row)
    return GA.field_kernel(rows)
for k in ([5,3,4,0],[5,4,0,0],[1,0,0,0]):
    st=stab(k); ker=invariant_forms(st)
    print(k, GA.dot(vec(k),vec(k),S), len(st), len(ker))
    for v in ker: print('  ',[str(x) for x in v])
allb=[{b:F(1)} for b in BIV]
print('full', len(invariant_forms(allb)))
# energy identity
k=vec([5,3,4,0])
for eps in ([0,0,0,1],[0,4,-3,0],[5,3,4,7],[10,10,5,-2]):
    e=vec(eps); assert GA.dot(k,e,S)==0
    f=GA.mul(k,e,S)
    print('f grades',set(len(b) for b in f), 'Q(eps)',GA.dot(e,e,S))
    for a in range(4):
        av=vec([1 if i==a else 0 for i in range(4)])
        T=GA.scal(F(-1,2),GA.mul(GA.mul(f,av,S),f,S))
        rhs=GA.scal(-GA.dot(e,e,S)*GA.dot(k,av,S),k)
        print(GA.eq(T,rhs),end=' ')
    I4=GA.mul(GA.mul(GA.gen(0),GA.gen(1),S),GA.mul(GA.gen(2),GA.gen(3),S),S)
    g=GA.mul(I4,f,S); print(GA.eq(GA.mul(GA.mul(g,GA.gen(0),S),g,S),GA.mul(GA.mul(f,GA.gen(0),S),f,S)), GA.is_zero(GA.mul(k,f,S)))
