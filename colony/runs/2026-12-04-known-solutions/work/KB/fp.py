import sys; sys.path.insert(0,'/home/claude/phys-graph/lib'); import tp_premise; tp_premise.configure('/home/claude/phys-graph/store')
src=open('/home/claude/phys-graph/store/claims/synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field/check.py').read()
g={}; exec(src,g)
import re
# recompute fingerprints by replicating loops
fingerprint=g['fingerprint']; vadd=g['vadd']; lam_r=g['lam_r']; sigma_r=g['sigma_r']; Fr=g['Fr']
P0,H0,L0=g['P0'],g['H0'],g['L0']
cases = [(P0, H0, L0), ((5, 4, 0, 0), (0, -4, 0, -4), (1, 2, -1, 1)), ((2, 1, 1, 0), (1, 0, 0, 2), (3, -1, 2, 5))]
fp=Fr(0)
for p,h,l in cases:
    ph=vadd(p,h)
    for xi in (1,3): fp+=fingerprint(lam_r(ph,p,h,l,xi))+fingerprint(sigma_r(p,l,xi))
print("FP_WT", fp)
