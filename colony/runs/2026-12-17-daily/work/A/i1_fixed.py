import sys, importlib.util, itertools
sys.path.insert(0, 'lib')
spec = importlib.util.spec_from_file_location('c', 'store/claims/synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order/check.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
H = c.H
T = [c.madd(c.outer_map(m, c.K), c.outer_map(c.K, m)) for m in (c.M1, c.M2)]
fixed = list(c.INS) + T + [c.P_K]
names = ['n+', 'nx', 'T1', 'T2', 'Pk']
pts = [(0,0,0)] + [tuple(s*(1 if i==j else 0) for j in range(3)) for i in range(3) for s in (1,-1)] + [(1,1,0),(1,0,1),(0,1,1)]
vals = {}
for (q1,q2,lam) in pts:
    l, q, k1, p, kl, outs = c.kinematics(1, q1, q2, F(lam))
    Hs = c.mscal(-H, c.P_K)
    for b, ei in enumerate(c.INS):
        C = c.cross(Hs, k1, c.mscal(-H, ei), l)
        for a, fx in enumerate(fixed):
            vals[(a,b,(q1,q2,lam))] = c.pairm(fx, C)
# fit quadratic: const, lin, quad
for a in range(5):
    for b in range(2):
        v = lambda pt: vals[(a,b,pt)]
        c0 = v((0,0,0))
        lin = []; sq = []
        for i in range(3):
            e = tuple(1 if j==i else 0 for j in range(3)); me = tuple(-x for x in e)
            lin.append((v(e)-v(me))/2); sq.append((v(e)+v(me))/2 - c0)
        mix = {}
        for (i,j),pt in (((0,1),(1,1,0)),((0,2),(1,0,1)),((1,2),(0,1,1))):
            mix[(i,j)] = v(pt) - c0 - lin[i]-lin[j]-sq[i]-sq[j]
        print(names[a], 'in', b, 'const', c0, 'lin(q1,q2,lam)', [str(x) for x in lin], 'sq', [str(x) for x in sq], 'mix', {k:str(x) for k,x in mix.items()})
