import sys, os
sys.path.insert(0,'lib'); import GA, tp_premise
tp_premise.configure('store')
sys.path.insert(0,'store/claims/synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms')
import check as c
from fractions import Fraction as F
weak=c.weak_bivectors(); col,centre=c.colour_bivectors(); gens=weak+col+[centre]
ads=c.adjoint_matrices(gens); n=12
kill=[[c.mtr(ads[a],ads[b]) for b in range(n)] for a in range(n)]
kap=[[-c._ip(x,y) for y in gens] for x in gens]
print("kill weak",[kill[a][a] for a in range(3)],"kap",[kap[a][a] for a in range(3)])
vs=[GA.gen(i) for i in range(3,9)]
def vt(x,y): return sum((GA.mul(c._comm(x,c._comm(y,v)),v,c.E9).get((),F(0)) for v in vs),F(0))
for a in range(3,11):
    print(a, kill[a][a], kap[a][a], vt(gens[a],gens[a]), [kill[a][b] for b in range(3,11) if b!=a and kill[a][b]!=0][:3])
print("centre", kill[11], [kill[a][11] for a in range(n)])
