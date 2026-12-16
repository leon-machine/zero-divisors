#!/usr/bin/env python3
"""show.py <id> [levels...]: print chosen levels of an entity from build/graph.json (default: one_liner formal)."""
import json, sys
g = json.load(open('build/graph.json'))
ids = [a for a in sys.argv[1:] if '.' in a]
lv = [a for a in sys.argv[1:] if '.' not in a] or ['one_liner','formal']
by = {n['id']: n for n in g['nodes']}
for i in ids:
    n = by.get(i)
    if not n: print('MISSING', i); continue
    print('#####', i, '| v', n['version'], '|', n['status'], '|', n['title'])
    for k in lv:
        print('--', k); print(n.get(k))
