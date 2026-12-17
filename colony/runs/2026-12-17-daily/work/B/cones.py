import json, os, sys
LAB = "/home/claude/zero-divisors"; sys.path.insert(0, LAB); os.chdir(LAB)
from tp.mcp_server import Lab
lab = Lab("store")
TT = "synthesis.premise-canonical-pair-on-the-two-null-directions"
def cone(i):
    res = lab.cone(i, "past", limit=5000)
    ids = [r["id"] for r in res]
    post = [r["id"] for r in res if r.get("status") == "postulate" or r.get("effective_status") == "postulate"]
    imp = [r["id"] for r in res if r.get("status") == "imported"]
    return ids, post, imp
for i in sys.argv[1:]:
    ids, post, imp = cone(i)
    print("###", i, "past cone size", len(ids), "| TT in cone:", TT in ids)
    print("   postulates:", post)
    print("   imported:", imp[:40])
    for key in ("palatial", "positive", "krein", "premise"):
        print("   ids with '%s':" % key, [x for x in ids if key in x][:20])
