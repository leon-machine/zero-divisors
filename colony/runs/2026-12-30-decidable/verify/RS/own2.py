# second pass: new numbers by an own route
from fractions import Fraction as F
import own as o   # own.py's exact matrices and rules
print("==== second pass")
ce=lambda q:-((-q.numerator)//q.denominator)
for e in(F(3,5),F(4,5),F(-3,5)):
  b2=[];worst=[];eq=False
  for n in range(1,6):
    N=2**n;c={}
    for k in range(N):
      for l in range(N): d=o.seq('A',F(k,N),F(l,N),e,False);c[d]=c.get(d,0)+1
    b2.append(c.get((1,1),0)+c.get((-1,1),0))
    df=[abs(F(c.get((a,b),0),N*N)-(1+a*b*e)/4) for a in(1,-1) for b in(1,-1)]
    worst.append(max(df)<F(1,2*N)); eq|=0 in df
    if n==4: print(e,"n=4",c)
  print(e,"second event + :",b2,"within 1/2N",worst,"ever equal",eq)
print("order freqs",F(ce(16*F(9,25))*16,256),F((16-ce(16*F(16,25)))*16,256),"errors",F(3,8)-F(9,25),F(9,25)-F(5,16))
# labelled one-reading rule: measure of each outcome from the matrices' joint weights
for (i,j),e in o.E.items():
  w=[o.val(o.mm(o.sc(F(1,2),o.ad(o.I4,o.sc(a,o.A[i]))),o.sc(F(1,2),o.ad(o.I4,o.sc(b,o.B[j]))))) for a in(1,-1) for b in(1,-1)]
  cut=[F(0),(1+e)/4,F(1,2),(3-e)/4,F(1)]; print("labelled",i+1,j+1,[str(x) for x in w],w==[q-p for p,q in zip(cut,cut[1:])])
