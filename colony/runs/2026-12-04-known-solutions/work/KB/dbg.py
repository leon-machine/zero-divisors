import sys, os
LAB="/home/claude/phys-graph"
sys.path.insert(0, LAB+"/lib")
import tp_premise; tp_premise.configure(LAB+"/store")
D=LAB+"/store/claims/synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops"
sys.path.insert(0,D)
import importlib.util
spec=importlib.util.spec_from_file_location("c",D+"/check.py"); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as Fr
import GA
q,k,m=c.P_OFF,c.K,Fr(2)
qk=c.vadd(q,k)
print(GA.eq(c.mul(c.prop(qk,m),c.vec(k),c.prop(q,m)),GA.sub(c.prop(q,m),c.prop(qk,m))))
print(GA.eq(c.mul(c.inv_prop(q,m),c.prop(q,m)),c.ONE))
print(c.mul(c.inv_prop(q,m),c.prop(q,m)))
print(c.dot(q,q), c.dot(qk,qk))
