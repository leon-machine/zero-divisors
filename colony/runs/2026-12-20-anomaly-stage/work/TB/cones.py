#!/usr/bin/env python3
"""Future cones (limit 5000) of the postulates and conjectures the stage bears on. Prints sizes and members."""
import json, subprocess, sys
ids = sys.argv[1:] or [
 "standard-model.dating-descent",
 "synthesis.pre-descent-contracting-kasner-stage-premise",
 "synthesis.pre-descent-state-carried-into-descended-phase-premise",
 "synthesis.hadamard-deposit-premise",
 "synthesis.field-space-premise-parallel-frozen-point",
 "dark-matter.p1-single-frozen-point",
 "dark-matter.p2-indifference",
 "synthesis.common-ceiling-coupling-premise",
 "synthesis.c-loc-local-horizon-premise",
 "synthesis.premise-canonical-pair-on-the-two-null-directions",
 "neutrino.r-descent-reheats-below-lower-heavy",
 "synthesis.rung-unit-second-free-number",
 "synthesis.number-n-registered-free-input",
 "pred.no-dark-radiation",
 "pred.dark-energy-w-minus-one",
 "dark-matter.mirror-tower-copy-one",
 "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall",
]
out = {}
for i in ids:
    r = subprocess.run(["python3", "colony/labcli.py", "cone", json.dumps({"id": i, "direction": "future", "limit": 5000})], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
    except Exception as e:
        print(i, "ERROR", r.stdout[:200], r.stderr[:200]); continue
    members = [x["id"] for x in d] if isinstance(d, list) else d
    out[i] = members
    n = len(members) if isinstance(members, list) else -1
    preds = [m for m in members if m.startswith("pred.")] if isinstance(members, list) else []
    print(f"{i}: future cone {n}; predictions in it: {preds}")
json.dump(out, open("/home/claude/scratch/TB/cones.json", "w"), indent=1)
