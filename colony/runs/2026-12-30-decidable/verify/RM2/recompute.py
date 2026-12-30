"""RM2: own route, exact. No store check code used."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=40
# --- weights from a_1 heat-kernel coefficients tr(R/6 - E-part), normalised to a minimal scalar (1/6)
sc=lambda xi:(F(1,6)-xi)/F(1,6)
weyl=-2*(F(1,6)-F(1,4))/F(1,6)*F(1,1)          # half of Dirac's -(4)(1/6-1/4), log det counted 1/2 *2: see below
vec=(4*F(1,6)-1-2*F(1,6))/F(1,6)               # vector 4/6 - 1 (Ricci trace), minus two ghosts
print('weights scalar(0),scalar(1/6),weyl,vector',sc(F(0)),sc(F(1,6)),weyl,vec)
# coupling form on 8 real coordinates (alpha=x0..3, beta=x4..7): N,m,ReQ,ImQ as symmetric matrices
def form(n,m,r,i):
    M=[[F(0)]*8 for _ in range(8)]
    for a in range(4): M[a][a]=n+m; M[a+4][a+4]=n-m
    # Q=alpha^T beta, alpha_j=x_{2j}+i x_{2j+1}
    for j in (0,2):
        for (a,b,c) in ((j,j+4,r),(j+1,j+5,-r),(j,j+5,i),(j+1,j+4,i)):
            M[a][b]+=c; M[b][a]+=c
    return M
def B(ng,al,x): 
    M=form(*x); return 16*ng*weyl+12*(al-5)+sum(1-6*M[a][a] for a in range(8))
tree=(F(0),)*4; conf=(F(1,6),F(0),F(0),F(0))
for al in (1,0): print('alpha',al,'tree',B(3,al,tree),'conf',B(3,al,conf),'odd',B(3,al,(F(1,6),F(2,7),F(3),F(-5))))
assert all(B(n,1,tree)==16*n-40 and B(n,1,conf)==16*(n-3) for n in range(1,300))
print('zeros conf',[n for n in range(1,300) if B(n,1,conf)==0],'tree',[n for n in range(1,300) if B(n,1,tree)==0], 'Landau conf',[n for n in range(1,300) if B(n,0,conf)==0])
# zero in n_g sensitivity to xi_N : n=3-(1-6xi)/2
print('n_g zero at xi=0,1/12,1/6,1/3',[3-(1-6*x)*F(1,2) for x in (F(0),F(1,12),F(1,6),F(1,3))])
# --- heating
c0=F(1519247,82944000); c1=c0-F(16,777600)
print('c1/pi^3',c1,'frac',1-c1/c0,float(c0)*31.00627668029982,float(c1)*31.00627668029982,'floor',1-float(c1/c0)**.25)
assert c1==F(4552621,248832000) and 1-c1/c0==F(5120,4557741)
# --- Euler weights: scalar 1, Weyl 11/2, vector 62  (units 1/360)
print('Euler', 48*F(11,2)+12*62, 48*F(11,2)+12*62+8, 'alpha pi^2',F(1008,5760),F(1016,5760))
