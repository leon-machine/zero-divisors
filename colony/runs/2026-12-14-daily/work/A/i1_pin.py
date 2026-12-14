import sys
sys.path.insert(0, 'lib')
import tp_premise, GA, gtg
tp_premise.configure('store')
import importlib.util
spec = importlib.util.spec_from_file_location("c", "store/claims/synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density/check.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
D = 4
src = open("store/claims/synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density/check.py").read()
# library field values
ns = {}
body = src[src.index("    def hbinv(X):"):src.rindex("    sc, G = einstein(hb, R)")]
import textwrap
code = textwrap.dedent(body)
g = dict(c.__dict__)
exec(code, g)
sc, G = c.einstein(g['hb'], g['R'])
print('sc', sc, 'G00', c.vdot(c.E[0], G[0]), 'G12', c.vdot(c.E[1], G[2]), 'dens', c.density_stored(g['e'], g['R']))
# divergence terms
zero_om = [{} for _ in range(D)]
nx = c.rnd(5 + 7)
dd = [[[None] * D for _ in range(D)] for _ in range(D)]
for mu in range(D):
    for rho in range(mu, D):
        for sg in range(D):
            val = {b: nx() for b in c.BLADES2}
            dd[mu][rho][sg] = val; dd[rho][mu][sg] = val
a = 0
terms = []
for mu in range(D):
    delta = [[F(int(k == a and j == mu)) for j in range(D)] for k in range(D)]
    terms.append(2 * c.bil(c.IDM, delta, c.strength(zero_om, dd[mu], quad=False)))
print('terms a=0', terms)
nx = c.rnd(3)
bad = [[[{b: nx() for b in c.BLADES2} for _ in range(D)] for _ in range(D)] for _ in range(D)]
tot = [sum(2 * c.bil(c.IDM, [[F(int(k == a and j == mu)) for j in range(D)] for k in range(D)], c.strength(zero_om, bad[mu], quad=False)) for mu in range(D)) for a in range(D)]
print('tot', tot)
