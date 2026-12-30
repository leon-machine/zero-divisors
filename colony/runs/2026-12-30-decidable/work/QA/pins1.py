import sys, time
sys.path.insert(0, '/home/claude/zero-divisors/lib'); sys.path.insert(0, '.')
import check as C
from fractions import Fraction as F
for name in C.INST:
    t = time.time()
    o = C.observe(name, inverted=(name == 'inverted'))
    l2 = o['light'].sq()
    lo = l2.lo*o['lo2'].lo; hi = l2.hi*o['hi2'].hi       # lightest mass squared, eV^2, over all admissible scales
    tot = o['total'].sq(); tlo = tot.lo*o['lo2'].lo; thi = tot.hi*o['hi2'].hi
    print(name, 'windows', C.in_windows(o), 'signs', o['signs'], o['esigns'], '%.2fs'%(time.time()-t))
    print('   millionths em', C.millionths(o['em']), 'mt', C.millionths(o['mt']), 's12', C.millionths(o['s12']), 's23', C.millionths(o['s23']), 's13', C.millionths(o['s13']))
    print('   D21/D31 millionths', C.millionths(o['D21'].over(o['D31'])), ' light meV in [%.6f, %.6f]'%(float(lo)**.5*1e3, float(hi)**.5*1e3), ' total meV in [%.4f, %.4f]'%(float(tlo)**.5*1e3, float(thi)**.5*1e3))
    print('   light^2 in 1e-12 eV^2: floor lo %d, ceil hi %d'%((lo*10**12).__floor__(), (hi*10**12).__ceil__()), ' total^2 in 1e-8 eV^2: floor lo %d ceil hi %d'%((tlo*10**8).__floor__(), (thi*10**8).__ceil__()))
    b = C.INST[name][1]
    print('   D =', C.discriminant(b), float(C.discriminant(b)), ' norm bound %.6f'%float(C.norm_bound(b)), ' norm bound A %.6f'%float(C.norm_bound(C.INST[name][0])))
