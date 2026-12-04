import sympy as sp
exec(open('first_order_sym.py').read().split("K = k1+k2+k3")[0])
n = sp.Matrix([5,3,4,0])
for (a,b) in [(1,2),(1,-3),(2,1)]:
    sub = {}
    for i in range(4):
        sub[k1[i]] = a*n[i]; sub[k2[i]] = b*n[i]; sub[k3[i]] = -(a+b)*n[i]
    r = sp.factor(sp.expand(E.subs(sub)))
    print((a,b), r)
a,b=sp.symbols('a b')
sub={}
for i in range(4):
    sub[k1[i]] = a*n[i]; sub[k2[i]] = b*n[i]; sub[k3[i]] = -(a+b)*n[i]
r = sp.expand(E.subs(sub))
nu1 = sum(n[i]*eta[i,i]*u1[i] for i in range(4)); nu2 = sum(n[i]*eta[i,i]*u2[i] for i in range(4))
print(sp.factor(sp.simplify(r/(nu1*nu2))))
print(sp.collect(sp.expand(sp.simplify(r/(nu1*nu2))), [sp.Symbol('f123'),sp.Symbol('f213'),sp.Symbol('f312'),sp.Symbol('f321')]))
