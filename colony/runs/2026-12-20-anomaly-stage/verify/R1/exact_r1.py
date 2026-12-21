import sys; sys.path.insert(0,'/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import series
from tp_premise import quantity
N=8
def mul(x,y): return [sum(x[i]*y[k-i] for i in range(k+1)) for k in range(N)]
def add(*xs): return [sum(c) for c in zip(*xs)]
def sc(s,x): return [s*c for c in x]
def d(x): return [x[k+1]*(k+1) for k in range(N-1)]+[F(0)]
def inv(x):
    y=[1/x[0]]
    for k in range(1,N): y.append(-sum(x[i]*y[k-i] for i in range(1,k+1))/x[0])
    return y
def const(c): return [F(c)]+[F(0)]*(N-1)
Hs=[F(3,2),F(-2,7),F(5,3),F(1,11),F(-4,5),F(2,9),F(1,3),F(-1,6)]
a=[F(5,4)]
for k in range(N-1): a.append(sum(a[j]*Hs[k-j] for j in range(k+1))/(k+1))
Mb2,M2,al,C=F(3),F(7,5),F(2,13),F(4,9)
b=-Mb2/M2
H=Hs; Hd=d(H); Hdd=d(Hd)
R=sc(6,add(Hd,sc(2,mul(H,H)))); Rd=d(R)
br=add(mul(H,Rd),sc(F(-1,12),mul(R,R)),mul(mul(H,H),R))
a4i=inv(mul(mul(a,a),mul(a,a)))
rho=add(sc(C,a4i),sc(6*al,mul(mul(H,H),mul(H,H))),sc(b,br))
ok=lambda x,o: all(c==0 for c in x[:o])
print('bracket', ok(add(br,sc(-1,add(sc(6,mul(H,Hdd)),sc(18,mul(mul(H,H),Hd)),sc(-3,mul(Hd,Hd))))),5))
eq=add(sc(3*Mb2,mul(H,H)),sc(-1,rho))
ss=add(sc(2,mul(H,Hdd)),sc(6,mul(mul(H,H),Hd)),sc(-1,mul(Hd,Hd)),sc(M2,mul(H,H)),sc(-2*al*M2/Mb2,mul(mul(H,H),mul(H,H))),sc(-M2*C/(3*Mb2),a4i))
print('starstar', ok(add(sc(M2/(3*Mb2),eq),sc(-1,ss)),5))
# u-identity holds where ss=0: ss/(2H) = Hdd - [rhs - 3Hu + ...]; check  ss/(2H) == (u' + 3Hu) - RHS
u=add(Hd,const(M2/6)); Hi=inv(H)
RHS=add(sc(F(1,2),mul(mul(Hd,Hd),Hi)),sc(al*M2/Mb2,mul(H,mul(H,H))),sc(M2*C/(6*Mb2),mul(a4i,Hi)))
print('u-eq', ok(add(mul(ss,sc(F(1,2),Hi)),sc(-1,add(d(u),sc(3,mul(H,u)),sc(-1,RHS)))),5))
E=sc(24,mul(mul(H,H),add(Hd,mul(H,H)))); box=add(d(Rd),sc(3,mul(H,Rd)))
Phi=eq
print('trace', ok(add(d(Phi),sc(4,mul(H,Phi)),sc(-1,mul(H,add(sc(Mb2,R),sc(-al,E),sc(-b,box))))),4))
def udot(u,Hh,al=0,rho=0):
    Hd=u-F(1,6); return -3*Hh*u+Hd*Hd/(2*Hh)+al*Hh**3+rho/(6*Hh)
print('udot eps=1/200 H=1', udot(F(1,200),F(1)), ' u=0,H=4', udot(F(0),F(4))==F(1,288))
lo,hi=series.log_bounds(F(2097,97)); print('efold upper in', float(60+F(9,100)*lo), float(60+F(9,100)*hi))
bpi2=F(54**2)/(24*F(21,10**10)); print('|b|pi^2==405/7e9', bpi2==F(405,7)*10**9)
plo,phi=series.pi_bounds(); print('|b| at 54 in', float(bpi2/phi**2), float(bpi2/plo**2))
Mbar=F(2435,1000)*10**18; As=F(21,10**10); cap=F(73,10)*10**8
coef=F(90*24**3,192**2)*F(64,116); print('coef',coef)
for N0 in (F(538,10),F(5395,100)):
    for p in (plo,phi):
        x=coef*p**2*As**3/N0**6*Mbar**4
        print(float(N0), 'Tr~%.4e'%(float(x)**0.25), '9.4cap<Tr<9.9cap', (F(94,10)*cap)**4<x<(F(99,10)*cap)**4, 'Tr>4.5*2cap', x>(F(45,10)*2*cap)**4)
