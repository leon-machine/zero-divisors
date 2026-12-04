import sys, types
sys.path.insert(0, '/home/claude/phys-graph/lib')
sys.modules['tp_premise'] = types.SimpleNamespace(premise=lambda x: None)
import importlib.util
spec = importlib.util.spec_from_file_location('c2', sys.argv[1])
m = importlib.util.module_from_spec(spec)
src = open(sys.argv[1]).read()
src = src.replace("ok = ok and len(unk) == 152", "print(len(unk), len(closed), len(sols), moved, lifts, rk); ok = ok and len(unk) == 152")
src = src.replace("DIM_DEFORMATIONS", "0").replace("MOVED", "0")
m.__dict__['__name__'] = '__main__'; exec(compile(src, 'c2', 'exec'), m.__dict__)
