import sys
sys.path.insert(0,'/home/claude/phys-graph/lib')
import tp_premise; tp_premise.configure('/home/claude/phys-graph/store')
from check import *
S=Setup(POINTS[0],3)
P=S.legendre(F(6),F(2),F(-3))
a,b,c=S.generic(COEF[0]),S.generic(COEF[1]),S.generic(COEF[2])
h=metric_change(S,displacement(S,even_displacement(S,P,a,b,c)))
f,fp,r=val(S.f),val(S.fp),S.r0
dH0=-(fp*val(b)/f+2*val(a.d(0)));dH1=-(f*val(a.d(1))-val(b.d(0))/f);dH2=-fp*val(b)/f+2*val(b.d(1))
dj0=f*val(a)-r*r*val(c.d(0));dj1=-val(b)/f-r*r*val(c.d(1));dK=2*val(b)/r;dG=2*val(c)
want=even_metric(S,P,dH0,dH1,dH2,dj0,dj1,dK,dG)
for m in range(4):
  print([str(x) for x in h[m]],[str(x) for x in want[m]])
print(dH0,dH1,dH2,dj0,dj1,dK,dG)
# vi
h0,h1,h2=[S.generic(COEF[n+1]) for n in range(3)]
print(val(h0-h2.d(0)), val(h1-h2.d(1)+2*h2/S.r), val(h2))
# i
th=Jet.var(2,F(0),4,3); ph=Jet.var(3,F(0),4,3)
xi=[S.generic(COEF[n])*(1+(n+1)*th+2*th*th-ph+(n-1)*ph*th)+(n+2)*ph*ph for n in range(4)]
TH1=displacement(S,xi)
print(sum(1 for a in range(4) for mu in range(4) if val(TH1[a][mu])))
ric=lin_ricci(S.fld,TH1)
print([{k:str(val(v)) for k,v in x.items()} for x in ric])
print(S.TH[0][0].order, S.fld.TH[0][0].order, TH1[0][0].order)
print("----")
for i,pt in enumerate(POINTS):
  for L in SEPARATION:
    S=Setup(pt,3);P=S.legendre(L,F(2),F(-3))
    a,b,c=S.generic(COEF[i]),S.generic(COEF[i+1]),S.generic(COEF[i+2])
    f,fp,r=val(S.f),val(S.fp),S.r0
    print(i,L,[str(x) for x in (-(fp*val(b)/f+2*val(a.d(0))),-(f*val(a.d(1))-val(b.d(0))/f),-fp*val(b)/f+2*val(b.d(1)),f*val(a)-r*r*val(c.d(0)),-val(b)/f-r*r*val(c.d(1)))])
    h0,h1,h2=[S.generic(COEF[(i+n+1)%7]) for n in range(3)]
    print('   odd',val(h0-h2.d(0)), val(h1-h2.d(1)+2*h2/S.r), val(h2))
    xi=[S.generic(COEF[(i+n)%7])*(1+(n+1)*th+2*th*th-ph+(n-1)*ph*th)+(n+2)*ph*ph for n in range(4)]
    T=displacement(S,xi); print('   nz',[(a_,m) for a_ in range(4) for m in range(4) if not val(T[a_][m])])
