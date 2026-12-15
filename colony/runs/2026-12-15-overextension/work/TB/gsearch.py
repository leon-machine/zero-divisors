#!/usr/bin/env python3
"""Search build/graph.json nodes (id, title, one_liner, formal, technical, lay) for a regex.
usage: gsearch.py <regex> [--snip N] [--max M]"""
import json, re, sys
pat = re.compile(sys.argv[1], re.I)
snip = 0; mx = 60
if '--snip' in sys.argv: snip = int(sys.argv[sys.argv.index('--snip')+1])
if '--max' in sys.argv: mx = int(sys.argv[sys.argv.index('--max')+1])
g = json.load(open('build/graph.json'))
hits = []
for n in g['nodes']:
    text = ' '.join(str(n.get(k) or '') for k in ('id','title','one_liner','formal','technical','lay'))
    ms = list(pat.finditer(text))
    if ms:
        hits.append((n['id'], n.get('status'), len(ms), text, ms[0]))
print(f"{len(hits)} entities match /{sys.argv[1]}/")
for i,(id_,st,c,text,m) in enumerate(hits[:mx]):
    line = f"  {id_} [{st}] x{c}"
    if snip:
        a=max(0,m.start()-snip); b=min(len(text),m.end()+snip)
        line += "\n      ..." + text[a:b].replace('\n',' ') + "..."
    print(line)
