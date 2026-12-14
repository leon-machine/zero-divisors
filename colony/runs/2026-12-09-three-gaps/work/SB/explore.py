import sys
sys.path.insert(0,'lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA, fock

def tau(X, m): return fock.trace(X) / F(2 ** m)
def proj(v):   # atom of a Fock vector: |v><v| / <v|v>
    n = fock.braket(v, v)
    return fock.msc(F(1) / n, fock.ket_bra(v, v))
def val(R, X): return fock.trace(fock.mm(R, X)) if R and X else F(0)   # R is a density (trace 1)
def rank(M, d):
    return GA.mat_rank(fock.to_dense(M, d))

# --- A. one mode
m=1
vac={0:F(1)}; one={1:F(1)}
rho=fock.madd(fock.msc(F(4,5),proj(vac)),fock.msc(F(1,5),proj(one)))
u={0:F(2),1:F(1)}; u2={0:F(2),1:F(-1)}
rho2=fock.madd(fock.msc(F(1,2),proj(u)),fock.msc(F(1,2),proj(u2)))
print('A two decompositions equal', fock.meq(rho,rho2))

# --- C. resonances
def energies(l): 
    out={}
    for s in range(2**l):
        e=sum(2*j+1 for j in range(l) if s>>j&1)
        out.setdefault(e,[]).append(s)
    return out
for l in range(1,9):
    E=energies(l)
    comm=sum(len(v)**2 for v in E.values())
    coinc=[(e,v) for e,v in E.items() if len(v)>1]
    print('l',l,'levels',len(E),'commutant dim',comm,'diag',2**l,'n coincident levels',len(coinc), coinc[:2] if l<=5 else '')
l=4
K=fock.madd(*[fock.msc(F(2*j+1,2),fock.num(j,l)) for j in range(l)])
psi=fock.vadd(fock.cre_on(0,fock.cre_on(3,{0:F(1)})), fock.cre_on(1,fock.cre_on(2,{0:F(1)})))
print(psi)
R=proj(psi)
print('stationary', fock.is_zero(fock.comm(K,R)), 'even', fock.is_even_op(R,l))
# record criterion for occupation records E_s
blk=fock.madd(*[fock.mm(proj({s:F(1)}),R,proj({s:F(1)})) for s in range(16)])
print('adapted?', fock.meq(blk,R))
O=fock.madd(fock.ket_bra({9:F(1)},{6:F(1)}),fock.ket_bra({6:F(1)},{9:F(1)}))
print('interference value', val(R,O), val(blk,O))
# commutant of K at l=3,4 by direct linear algebra
for l in (3,4):
    K=fock.madd(*[fock.msc(F(2*j+1,2),fock.num(j,l)) for j in range(l)])
    d=2**l; cnt=0
    for i in range(d):
        for j in range(d):
            Eij={(i,j):F(1)}
            if fock.is_zero(fock.comm(K,Eij)): cnt+=1
    print('commutant dim direct',l,cnt)
# gibbs at l=4 with q=1/2: weights on mode j: q^(2j+1)/(1+q^(2j+1))
q=F(1,2); l=4
G=None
dens={}
for s in range(16):
    w=F(1)
    for j in range(l):
        a=q**(2*j+1)
        w*= (a/(1+a)) if s>>j&1 else (1/(1+a))
    dens[(s,s)]=w
print('gibbs trace',fock.trace(dens),'weights 6,9',dens[(6,6)],dens[(9,9)], 'min',min(dens.values()))
psm=fock.vadd({9:F(1)},{6:F(-1)})
alt=dict(dens); 
alt=fock.madd(fock.msub(dens, fock.msc(dens[(6,6)],fock.madd(proj({6:F(1)}),proj({9:F(1)})))), fock.msc(dens[(6,6)],fock.madd(proj(psi),proj(psm))))
print('gibbs alt decomposition equal', fock.meq(alt,dens))
