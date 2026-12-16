#!/usr/bin/env python3
"""Batch lab queries: q.py '<tool> <json>' ... ; prints compact results."""
import json, os, sys
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, LAB); os.chdir(LAB)
from tp.mcp_server import Lab
lab = Lab("store")
def brief(r, n=300):
    s = json.dumps(r, default=str, ensure_ascii=False)
    return s[:n]
for arg in sys.argv[1:]:
    name, _, raw = arg.partition(" ")
    args = json.loads(raw or "{}")
    n = args.pop("_n", 300)
    res = getattr(lab, name)(**args)
    print("###", name, raw[:120])
    if isinstance(res, dict) and "results" in res: res = res["results"]
    if isinstance(res, list):
        for r in res:
            if isinstance(r, dict):
                keys = [k for k in ("id","version","status","effective_status","title","where","snippet","text","match") if k in r]
                print(" -", " | ".join(str(r[k])[:n] for k in keys) if keys else brief(r, n))
            else:
                print(" -", brief(r, n))
    else:
        print(brief(res, 6000))
