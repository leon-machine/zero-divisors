import sys
from fractions import Fraction as F
from eng import *
from model import build
g, gp, v1, v2 = F(3,5), F(4,5), F(1), F(2)
if len(sys.argv) > 1:
    g, gp, v1, v2 = [F(x) for x in sys.argv[1:5]]
md = build(g, gp, v1, v2)
vv = v1*v1+v2*v2
MW, MZ = g*g*vv/4, (g*g+gp*gp)*vv/4
eigs = sorted(set([F(0), MW, MZ]))
lp = Loop(md, eigs, eigs)
def ext_dir(n, sign):
    p = vscal(sign, KV)
    legs = [('A', a, vscal(n[a], p), p) for a in range(4) if n[a]]
    Zv = [-sum(n[a]*md.W[a][i] for a in range(4)) for i in range(8)]
    legs.append(('h', Zv, p))
    return legs
def fmt(nf):
    def pol(q): return ' + '.join('%s S^%d' % (c, s) for s, c in sorted(q.items()))
    out = []
    for k, q in sorted(nf.B.items()): out.append('B(%s,%s): %s' % (k[0], k[1], pol(q)))
    for k, q in sorted(nf.A.items()): out.append('A(%s): %s' % (k, pol(q)))
    for k, q in nf.C.items(): out.append('C: %s' % pol(q))
    return '; '.join(out) if out else '0'
dirs = {'W': [0,1,0,0], 'Z': [g,0,0,gp], 'ph': [gp,0,0,-g]}
tb, tg = lp.tadpole()
print('MW2', MW, 'MZ2', MZ)
for name, pair in [('WW', ('W','W')), ('ZZ', ('Z','Z')), ('Zph', ('Z','ph')), ('phph', ('ph','ph'))]:
    X, Y = ext_dir(dirs[pair[0]], 1), ext_dir(dirs[pair[1]], -1)
    print('=====', name)
    tot = NF()
    for kx, ky, lab in [('A','A','AA'), ('A','h','Ah'), ('h','A','hA'), ('h','h','hh')]:
        nb = lp.boson_two_point(X, Y, kx, ky); ngh = lp.ghost_two_point(X, Y, kx, ky)
        print(lab, 'bos:', fmt(nb)); print(lab, 'gho:', fmt(ngh))
        tot.add(nb); tot.add(ngh)
    print('TOTAL 1PI:', fmt(tot))
    # tadpole term T . theta_a theta_b v
    na, nb_ = dirs[pair[0]], dirs[pair[1]]
    Xv = [F(0)]*8
    for a in range(4):
        for b in range(4):
            if na[a] and nb_[b]:
                w = md.th(a, md.W[b])
                Xv = [x + na[a]*nb_[b]*y for x, y in zip(Xv, w)]
    tt = NF()
    for i in range(8):
        tt.add(tb[i], Xv[i]); tt.add(tg[i], Xv[i])
    print('T.X:', fmt(tt))
    tot.add(tt)
    print('SUM zero:', tot.is_zero())
# tadpole along directions
import math
for lab, Zv in [('v', md.v), ('flat H', [v2,0,0,0,v1,0,0,0]), ('M_Z mode', [v1,0,0,0,-v2,0,0,0])]:
    tt = NF()
    for i in range(8):
        tt.add(tb[i], Zv[i]); tt.add(tg[i], Zv[i])
    print('T(%s):' % lab, fmt(tt))
print('other T components zero:', all(tb[i].is_zero() and tg[i].is_zero() for i in (1,2,3,5,6,7)))
