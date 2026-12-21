#!/usr/bin/env python3
"""Print levels of entities: lv.py id[:levels] ...  (levels comma list, default one-liner,formal)"""
import json, os, sys
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, LAB); os.chdir(LAB)
from tp.mcp_server import Lab
lab = Lab("store")
for a in sys.argv[1:]:
    i, _, lv = a.partition(":")
    lv = lv.split(",") if lv else ["one-liner", "formal"]
    r = lab.get_claim(i)
    fm = r.get("front_matter", {})
    print("#####", i, "v%s" % fm.get("version"), fm.get("status"), "|", fm.get("title"))
    d = fm.get("derivations", [])
    for x in d: print("   uses:", x.get("uses"), "assumes:", x.get("assumes"))
    for l in lv:
        if l == "note": print("[note]", fm.get("extraction", {}).get("note")); continue
        if l == "derived": print("[derived]", json.dumps(r.get("derived"), default=str)[:1500]); continue
        print("[%s]" % l, r.get("levels", {}).get(l)); print()
