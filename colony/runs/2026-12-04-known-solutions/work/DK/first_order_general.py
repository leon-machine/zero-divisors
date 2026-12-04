# scratch: general cubic ansatz; which couplings make s0 L1 a divergence on shell (AAc and cbar-c-c sectors)
import sympy as sp, itertools as it
from sympy.combinatorics import Permutation
eta = sp.diag(1,-1,-1,-1)
def V(n): return sp.Matrix(sp.symbols(n+'0:4'))
def d(a,b): return (a.T*eta*b)[0]
k1,k2,k3,u1,u2 = V('k'),V('l'),V('q'),V('u'),V('w')
syms={}
def S(name,a,b,c):
    key=(name,a,b,c)
    if key not in syms: syms[key]=sp.Symbol('%s%d%d%d'%key)
    return syms[key]
def reduce_null(r):
    for kk in (k1,k2,k3):
        r = sp.expand(r.subs(kk[0]**2, kk[1]**2+kk[2]**2+kk[3]**2))
    return r
# --- AAc sector: legs g1,g2 gluons (colour 1,2), ghost colour 3
def LA(legs):  # legs list of (col,k,u) all treated as A
    tot=0
    for (la,lb,lc) in it.permutations(legs):
        tot += S('f',la[0],lb[0],lc[0])*d(lb[2],la[1])*d(la[2],lc[2])      # f_abc ((A^b.d)A^a).A^c
        tot += S('e',la[0],lb[0],lc[0])*d(la[2],lb[2])*d(lc[1],lc[2])      # e_abc (A^a.A^b)(d.A^c)
    return tot
g1=(1,k1,u1); g2=(2,k2,u2)
E = LA([g1,g2,(3,k3,k3)])          # s0 A = d c  on each slot
for (gj,gi) in [(g1,g2),(g2,g1)]:   # s0 cbar = -(d.A)
    val = -d(gj[1],gj[2])
    E += S('h',gj[0],gi[0],3)*val*d(gj[1],gi[2])          # h_abc (d cbar^a . A^b) c^c
    E += S('j',gj[0],gi[0],3)*val*d(gi[1],gi[2])          # j_abc cbar^a (d.A^b) c^c
K=k1+k2+k3
basis=[]
for kk in (k1,k2,k3): basis += [u1*d(u2,kk), u2*d(u1,kk), kk*d(u1,u2)]
cs=sp.symbols('c0:9')
T=sum((c*b for c,b in zip(cs,basis)), sp.zeros(4,1))
r=reduce_null(sp.expand(E-d(K,T)))
eqs=sp.Poly(r,*(list(k1)+list(k2)+list(k3)+list(u1)+list(u2))).coeffs()
unk=list(cs)+sorted(syms.values(),key=str)
solA=sp.solve(eqs,unk,dict=True)
print('AAc:',solA)
# --- cbar c c sector: legs antighost (1,k1), ghost (2,k2), ghost (3,k3); Grassmann order theta1 theta2 theta3
E2=0
ghosts=[(2,k2),(3,k3)]
for (gb,gc) in [(ghosts[0],ghosts[1]),(ghosts[1],ghosts[0])]:
    # h_abc (d cbar^a . A^b) c^c with s0 A^b = d c^b : word cbar^a c^b c^c -> theta1 theta_b theta_c
    sg = 1 if (gb[0],gc[0])==(2,3) else -1
    E2 += sg*S('h',1,gb[0],gc[0])*d(k1,gb[1])
    # j_abc cbar^a (d.A^b) c^c -> cbar (box c^b) c^c = 0 on shell
cs2=sp.symbols('b0:3')
T2=cs2[0]*k1+cs2[1]*k2+cs2[2]*k3
r2=reduce_null(sp.expand(E2-d(K,T2)))
eqs2=sp.Poly(r2,*(list(k1)+list(k2)+list(k3))).coeffs()
print('cbar c c:',sp.solve(eqs2,list(cs2)+[S('h',1,2,3),S('h',1,3,2)],dict=True))
