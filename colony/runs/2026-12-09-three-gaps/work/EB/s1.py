import sys, importlib.util, itertools
sys.path.insert(0,'lib'); sys.path.insert(0,'tp'); sys.path.insert(0,'.')
from fractions import Fraction as F
import GA
QI=GA.QI
spec=importlib.util.spec_from_file_location('st','store/claims/synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch/check.py')
import types
# stub premise
sys.modules['tp_premise']=types.SimpleNamespace(premise=lambda x:None)
st=importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
QR,QIm,gens=st.setting()
def dpoint(g,gp):
    s,t=g*g,gp*gp
    return [(s+t)/32,(s+t)/32,(s-t)/16,0,0,0,0,0,0,-s/8]
for g,gp in [(F(1),F(0)),(F(0),F(1)),(F(1),F(1)),(F(2),F(3))]:
    b=st.beta1(dpoint(g,gp),g,gp,F(0),F(0))
    print(g,gp,[str(x) for x in b], 'R',b[0]+b[1]+b[2]+b[9])
# general Yukawa
def yuk(phi,ya,yt,yb,y1):
    al=[QI(phi[0],phi[1]),QI(phi[2],phi[3])]; be=[QI(phi[4],phi[5]),QI(phi[6],phi[7])]
    p=[al[i]*ya+be[i].conj()*yt for i in range(2)]
    r=[be[i]*yb+al[i].conj()*y1 for i in range(2)]
    M=[[QI(0)]*12 for _ in range(12)]
    FI=st.FI
    for c in range(3):
        terms=[(("q",0,c),("u",c),p[1]),(("q",1,c),("u",c),-p[0]),(("q",0,c),("d",c),-r[0]),(("q",1,c),("d",c),-r[1])]
        for f1,f2,co in terms:
            M[FI[f1]][FI[f2]]=M[FI[f1]][FI[f2]]+co; M[FI[f2]][FI[f1]]=M[FI[f2]][FI[f1]]+co
    return M
# invariance under gauge gens
fg=st.fermion_gens()
ys=(QI(F(1,2),F(1,3)),QI(F(2,3),F(-1,5)),QI(F(1,4),F(1)),QI(F(-1,3),F(1,7)))
phi=st.PHIS[0]
for n,name in enumerate(("T1","T2","T3","Y")):
    tphi=[sum(gens[n][i][j]*phi[j] for j in range(8)) for i in range(8)]
    # M is real-linear in phi
    Mt=yuk(tphi,*ys); tau=fg[name]
    tT=[[tau[j][i] for j in range(12)] for i in range(12)]
    M=yuk(phi,*ys)
    X=st.cmm(tT,M); Y=st.cmm(M,tau)
    ok=all((Mt[i][j]+X[i][j]+Y[i][j])==QI(0) for i in range(12) for j in range(12))
    ok2=all((Mt[i][j]-X[i][j]-Y[i][j])==QI(0) for i in range(12) for j in range(12))
    print(name,ok,ok2)
