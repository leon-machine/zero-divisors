import sys
sys.path.insert(0,'lib'); import GA, tp_premise
tp_premise.configure('store')
sys.path.insert(0,'store/claims/synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms')
import check as c
from fractions import Fraction as F
for sq in (c.E4, c.M4):
    l,k,b=c.vec((2,1,0,3)),c.vec((1,2,-1,1)),c.vec((3,1,1,2))
    vd=lambda x,y: c.vd(x,y,sq)
    lk=GA.add(l,k)
    h=lambda x:(2*vd(x,b)-F(5,4)*vd(k,b))/vd(x,x)
    w=lambda x: vd(k,k)*(2*vd(x,b)+vd(k,b))/(8*vd(x,x)*vd(GA.add(x,k),GA.add(x,k)))
    null=h(lk)-h(l)+w(l)-w(GA.neg(lk))
    full=c.two_point(k,b,c.J(l),c.J(k),sq,0)[0]
    print(full,null, full-null)
    print(c.two_point(b,k,c.J(l),c.J(k),sq,0)[0], c.two_point(k,b,c.J(GA.neg(lk)),c.J(k),sq,0)[0])
    m=F(3)
    S=lambda x: GA.scal(1/(vd(x,x)-m*m),GA.add(x,GA.sc(m)))
    print(GA.mul(GA.mul(b,S(lk),sq),GA.mul(k,S(l),sq),sq).get((),F(0)), GA.mul(b,S(l),sq).get((),F(0))-GA.mul(b,S(lk),sq).get((),F(0)))
