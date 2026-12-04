import sys, re
LAB="/home/claude/phys-graph"
sys.path.insert(0, LAB+"/lib")
import tp_premise; tp_premise.configure(LAB+"/store")
src=open(sys.argv[1]).read().split("\n")
out=[]
for i,l in enumerate(src):
    l2=l.split("  #")[0]; m=re.match(r"^(\s*)ok = ok and (.*)$", l2); l=l2 if m else l
    if m and l.rstrip().endswith(")") or (m and not l.rstrip().endswith(("(", ",", "and", "or"))):
        # only single-line forms
        if m and l.count("(")==l.count(")"):
            out.append(f"{m.group(1)}ok = _t({m.group(2)}, {i+1}) and ok"); continue
    out.append(l)
code="def _t(v,n):\n    if not v: print('FALSE at line',n)\n    return bool(v)\n"+"\n".join(out)
g={"__name__":"t"}
sys.path.insert(0, sys.argv[2] if len(sys.argv)>2 else ".")
exec(compile(code,"chk","exec"),g)
for n in sorted(k for k in g if k.startswith("check_")):
    try: print(n, g[n]())
    except Exception as e: import traceback; traceback.print_exc()
