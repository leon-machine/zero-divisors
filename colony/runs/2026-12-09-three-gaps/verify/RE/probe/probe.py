import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
import e2check as c
F = c.F
# 1. family-point spectrum of the pure D-term (check 4 uses projectors without verifying it)
mdf = c.build(c.GW, c.GY, 0, c.VF)
mwf, mzf = c.GW**2 * c.VF**2 / 4, (c.GW**2 + c.GY**2) * c.VF**2 / 4
print('family point grad zero:', all(x == 0 for x in mdf.grad))
print('family Ms2 multiplicities (0, MW2, MZ2):', [c.multiplicity(mdf.Ms2, x) for x in (F(0), mwf, mzf)])
print('family M2 multiplicities:', [c.multiplicity(mdf.M2, x) for x in (F(0), mwf, mzf)])
# 2. which vectors are null for Ms2 at the valley point (1, 2)
md = c.build(c.GW, c.GY, c.V1, c.V2)
def Ms(v): return [sum(md.Ms2[i][j]*v[j] for j in range(8)) for i in range(8)]
flat = [c.V2,0,0,0,c.V1,0,0,0]
J = c.block2(c.JR)
fj = [sum(J[i][j]*flat[j] for j in range(8)) for i in range(8)]
print('valley dir null for Ms2:', all(x == 0 for x in Ms(flat)))
print('J-partner (J = right e12 on both doublets):', [str(x) for x in fj], 'null for Ms2:', all(x == 0 for x in Ms(fj)))
alt = fj[:4] + [-x for x in fj[4:]]
print('J on phi1, -J on phi2:', [str(x) for x in alt], 'null for Ms2:', all(x == 0 for x in Ms(alt)))
print('Goldstone W_Z dir (Y):', [str(x) for x in md.W[3]])
# 3. independent tadpole along v from the formula by hand: vector part 3*m2*mult, scalar 1/2 tr(P V'''(v))
