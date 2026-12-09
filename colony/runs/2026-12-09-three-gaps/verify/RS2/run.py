import sys, importlib.util
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import tp_premise
tp_premise.configure("/home/claude/zero-divisors/store")
spec = importlib.util.spec_from_file_location("chk", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in sorted(k for k in dir(m) if k.startswith("check_")):
    try: r = getattr(m, n)()
    except Exception as ex: r = f"EXC {ex!r}"
    print("PASS" if r is True else "FAIL", n, "" if r in (True, False) else r)
