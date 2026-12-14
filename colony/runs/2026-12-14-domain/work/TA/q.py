import sys, os, json
LAB = '/home/claude/zero-divisors'
sys.path.insert(0, LAB); os.chdir(LAB)
from tp.mcp_server import Lab
lab = Lab("store")
for i in sys.argv[1:]:
    try:
        d = lab.get_claim(id=i)
    except Exception as ex:
        print(i, 'ERR', ex); continue
    fm, dv = d['front_matter'], d['derived']
    print(i, '@', fm.get('version'), '|', fm.get('status'), '| eff', dv.get('effective_status'), '| ledger', dv.get('ledger'), '| holds_given', dv.get('holds_given'))
