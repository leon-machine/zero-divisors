import json, subprocess, sys
seen = {}
qs = sys.argv[1:]
for q in qs:
    out = subprocess.run(["python3", "colony/labcli.py", "search_claims", json.dumps({"query": q, "limit": 8})], capture_output=True, text=True).stdout
    try:
        res = json.loads(out)
    except Exception as e:
        print("ERR", q, out[:200]); continue
    print("##", q)
    for r in res:
        new = r["id"] not in seen
        seen[r["id"]] = 1
        print(("  * " if new else "  . ") + r["id"] + " [" + r.get("status", "") + "]" + ((" :: " + r.get("one_liner", "")[:230]) if new else ""))
