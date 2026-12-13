import json, subprocess, sys, collections
ids = """synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints
field-theory.fock-space-maxwell-modes
synthesis.locality-of-the-attached-free-fields-fixes-their-statistics
field-theory.twistor-attachment
synthesis.attachment-conformal-energy-is-generated-by-z
hawking.imported-penrose-transform
field-theory.imported-statistics-no-go-palatial-algebra
field-theory.imported-standard-field-theory
synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem
synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel
synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
one-relation.two-presentations
hawking.helicity-lift-joints-itemised""".split()
TT = "synthesis.premise-canonical-pair-on-the-two-null-directions"
for i in ids:
    out = subprocess.run(["python3","colony/labcli.py","cone",json.dumps({"id":i,"direction":"past","limit":5000})],capture_output=True,text=True).stdout
    try:
        res = json.loads(out)
    except Exception as e:
        print(i, "ERR", out[:300]); continue
    if isinstance(res, dict):
        res = res.get("cone") or res.get("claims") or res.get("results") or res
    st = collections.Counter(r.get("status") for r in res)
    print("==", i, "size", len(res), dict(st))
    print("   TT in cone:", any(r["id"]==TT for r in res))
    for r in res:
        if r.get("status") in ("postulate","conjectured","premise","assumed") or r.get("kind") not in ("claim",):
            print("   ", r.get("status"), r.get("kind"), r["id"])
