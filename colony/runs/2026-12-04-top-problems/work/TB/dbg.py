import sys
sys.path.insert(0,'lib'); sys.path.insert(0,'store/claims/synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order')
import tp_premise; tp_premise.configure('store')
from check import *
m=F(1); s=F(1,3); r=s*s; beta=m/s; f=1-m*m/r
hbT=lambda b: GA.sub(b, GA.scal(beta*GA.dot(b,E[1],S13),E[0]))
for sg in (1,-1):
    fr=[DR, GA.add(DT, GA.scal(sg*beta/f, DR))]
    print(sg,[[GA.dot(hbT(a),hbT(b),S13) for b in fr] for a in fr], [[-f,0],[0,1/f]])
print(gram(m*m/(2*r),[DR,dtS(m*m/2,F(0),F(0),r)]))
M,Q2,L=CHARGED[0]
h2=twoH(M,Q2,L,r);H=h2/2
print(gram(H,[DT,DR]), [[1+h2,-h2],[-h2,-1+h2]])
