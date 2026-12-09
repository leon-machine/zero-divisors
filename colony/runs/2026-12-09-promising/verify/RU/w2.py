import sys; sys.path.insert(0,'lib')
from fractions import Fraction as F
import GA
from GA import mul, add, sub, neg, scal, sc, gen
S=GA.sig(1,3); g=[gen(i) for i in range(4)]
def P(*xs):
    r=sc(1)
    for x in xs: r=mul(r,x,S)
    return r
I4=P(*g); s3=P(g[3],g[0]); Is3=P(I4,s3)
q=scal(F(1,2),add(sc(1),s3)); w2=P(add(sc(1),g[0]),q)
GA.check("Is3 w2 = w2 I4", GA.eq(P(Is3,w2),P(w2,I4)))
GA.check("g0 w2 = w2", GA.eq(P(g[0],w2),w2))
# rest-frame positive-frequency Hestenes solution psi0=1, p=m g0: chi0 = w2 satisfies (p - m) chi0 = 0
m=3; p=scal(m,g[0])
GA.check("(p - m) w2 = 0 (standard sign)", P(sub(p,sc(m)),w2)=={})
