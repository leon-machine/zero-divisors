from fractions import Fraction as F
ETA=[F(-1),F(1),F(1),F(1)]
def Z(): return [[F(0)]*6 for _ in range(6)]
def E(X):
    M=Z()
    for a in range(4):
        M[0][1+a]=F(X[a]); M[1+a][5]=-ETA[a]*X[a]
    return M
def N(v):
    M=Z()
    for b in range(4):
        M[1+b][0]=F(v[b]); M[5][1+b]=-F(v[b])*ETA[b]
    return M
def add(A,B): return [[A[i][j]+B[i][j] for j in range(6)] for i in range(6)]
def vm(v,A): return [sum(v[k]*A[k][j] for k in range(6)) for j in range(6)]
import itertools
for X in [(5,3,4,0),(13,5,12,0),(3,1,2,2),(1,1,0,0),(9,1,4,8)]:
    Q=sum(ETA[a]*X[a]**2 for a in range(4))
    for P in [(1,2,3,4),(F(-7,3),5,0,F(1,2)),(0,0,0,1)]:
        A=add(E(X),N(P))
        e0=[F(1)]+[F(0)]*5
        r=vm(vm(e0,A),A)
        PX=sum(F(P[a])*X[a] for a in range(4))
        print(X,Q,P, r[0]==PX, r[1:5]==[0]*4, r[5]==-Q)
