"""Second-pass E: flip the sign of the matter's energy-energy bracket {E[N], E[M]} = P[N dM - M dN] in a copy
of the fixed check and run every check function; also run the unmutated copy as a control."""
import importlib.util, os, sys
LAB = "/home/claude/leon-machine/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "check_E2_v1fix.py")).read()
old = 'return {("P", k): Q[k] - P[k] for k in SP}'
new = 'return {("P", k): P[k] - Q[k] for k in SP}'
assert src.count(old) == 1
for label, text in (("control", src), ("EE sign flipped", src.replace(old, new))):
    path = os.path.join(HERE, "_mut.py")
    open(path, "w").write(text)
    spec = importlib.util.spec_from_file_location("mut_" + label.replace(" ", "_"), path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    for fn in sorted(n for n in dir(mod) if n.startswith("check_")):
        n0 = len(GA.FAILURES)
        try:
            r = getattr(mod, fn)()
            failed = (r is False) or len(GA.FAILURES) > n0
        except Exception as e:
            failed = True
        if failed or label == "control":
            print(label, fn, "FAIL" if failed else "pass")
    os.remove(path)
