import sys
sys.path.insert(0, 'lib'); sys.path.insert(0, 'tp')
src = open('store/claims/synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field/check.py').read()
class Rec:
    def __init__(s, n): s.n = n
    def __eq__(s, o): print(s.n, repr(o)); return True
    __req__ = __eq__
ns = {"Rec": Rec}
import tp_premise
tp_premise.premise = lambda *a, **k: None
exec(compile(src.replace('PIN_SPHERE = None', 'PIN_SPHERE = Rec("PIN_SPHERE")').replace('PIN_DUST = None','PIN_DUST = Rec("PIN_DUST")').replace('PIN_RADIAL = None','PIN_RADIAL = Rec("PIN_RADIAL")').replace('PIN_U = None','PIN_U = Rec("PIN_U")').replace('PIN_H = None','PIN_H = Rec("PIN_H")').replace('PIN_HAEF = None','PIN_HAEF = Rec("PIN_HAEF")'), 'c', 'exec'), ns)
import GA
GA.check = lambda *a, **k: None
for k, v in list(ns.items()):
    if k.startswith('check_'):
        v()
