import sys, importlib.util, cProfile, pstats, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import tp_premise
tp_premise.configure("/home/claude/zero-divisors/store")
spec = importlib.util.spec_from_file_location("chk", "/home/claude/zero-divisors/store/claims/synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes/check.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for name in [n for n in dir(m) if n.startswith("check_")]:
    t = time.time(); getattr(m, name)(); print("%.2f s" % (time.time() - t), name)
