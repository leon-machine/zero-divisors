import sys
sys.path.insert(0,'lib'); sys.path.insert(0,'tp'); sys.path.insert(0,'.')
import importlib.util, types
# stub premise
m=types.ModuleType('tp_premise'); m.premise=lambda x: None; sys.modules['tp_premise']=m
spec=importlib.util.spec_from_file_location('chk', sys.argv[1]); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
import fock, GA
from itertools import product
# 1
d=4
y1 = {0: F(1), 3: F(2)}; y2 = {1: F(1), 2: F(1), 0: F(1)}; y3 = {2: F(3), 3: F(-1)}
D = fock.madd(fock.msc(F(1, 2), c.proj(y1)), fock.msc(F(1, 3), c.proj(y2)), fock.msc(F(1, 6), c.proj(y3)))
print(fock.trace(D), c.rank(D,d), c.signature(D,d))
u=c.vac(); z=fock.apply(D,u); lam=fock.braket(u,z); s=fock.braket(z,z)/lam
rest=fock.msub(D, fock.msc(F(1)/lam, fock.ket_bra(z,z)))
print(lam, s, c.signature(rest,d), fock.trace(rest), fock.is_zero(fock.apply(rest,u)))
Dz=c.proj(y2); z2=fock.apply(Dz,u); print(fock.braket(u,z2))
P0=c.proj(c.vac()); off=fock.mm(*[fock.msub(fock.eye(d), fock.num(j,2)) for j in range(2)]); print(fock.meq(P0,off))
