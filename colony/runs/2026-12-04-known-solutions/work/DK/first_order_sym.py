# scratch: find T^mu for s0 L1 = div on shell, AAc sector, plane-wave evaluation. sympy, exact.
import sympy as sp, itertools as it
from sympy.combinatorics import Permutation
eta = sp.diag(1,-1,-1,-1)
def V(n): return sp.Matrix(sp.symbols(n+'0:4'))
def d(a,b): return (a.T*eta*b)[0]
k1,k2,k3,u1,u2 = V('k'),V('l'),V('q'),V('u'),V('w')
# colour: legs carry labels 1,2,3; f as general symbol function
fs = {}
def f(a,b,c):
    key=(a,b,c)
    if key not in fs: fs[key]=sp.Symbol('f%d%d%d'%key)
    return fs[key]
anti = {}
for p in it.permutations((1,2,3)):
    sgn = Permutation([x-1 for x in p]).signature()
    anti[sp.Symbol('f%d%d%d'%p)] = sgn*sp.Symbol('F')
# legs: (colour, k, pol)
def LA3(legs):
    # - f_abc ((A^b . d) A^a) . A^c ; slots a,b,c ; A^a carries derivative
    tot = 0
    for (la,lb,lc) in it.permutations(legs):
        tot += -f(la[0],lb[0],lc[0]) * d(lb[2],la[1]) * d(la[2],lc[2])
    return tot
g1=(1,k1,u1); g2=(2,k2,u2); gh=(3,k3,k3)
E_A = LA3([g1,g2,gh])
# ghost cubic: f_abc (d cbar^a).A^b c^c ; s0 cbar = -(d.A): cbar slot gets gluon j with value -(k_j.u_j), derivative k_j
E_gh = 0
for (gj,gi) in [(g1,g2),(g2,g1)]:
    E_gh += f(gj[0],gi[0],3) * (-(d(gj[1],gj[2]))) * d(gj[1],gi[2])
E = sp.expand(E_A+E_gh)
K = k1+k2+k3
basis=[]
for j,kk in enumerate([k1,k2,k3]):
    basis += [u1*d(u2,kk), u2*d(u1,kk), kk*d(u1,u2)]
cs = sp.symbols('c0:%d'%len(basis))
T = sum((c*b for c,b in zip(cs,basis)), sp.zeros(4,1))
for mode in ['anti','general']:
    Ex = E.subs(anti) if mode=='anti' else E
    # reduce mod Q(k_i)=0 : substitute k?0 = ... can't easily; use: k0^2 -> k1^2+k2^2+k3^2 via polynomial reduction
    expr = sp.expand(Ex - d(K,T))
    rel = [d(k1,k1),d(k2,k2),d(k3,k3)]
    r = expr
    for kk in (k1,k2,k3):
        r = sp.expand(r.subs(kk[0]**2, kk[1]**2+kk[2]**2+kk[3]**2))
    # coefficients of monomials in all vars (excluding cs and F,f)
    vars_ = list(k1)+list(k2)+list(k3)+list(u1)+list(u2)
    poly = sp.Poly(r, *vars_)
    eqs = poly.coeffs()
    unknowns = list(cs) + ([] if mode=='anti' else sorted(fs.values(), key=str))
    sol = sp.solve(eqs, unknowns, dict=True)
    print(mode, sol if sol else 'NO SOLUTION')
