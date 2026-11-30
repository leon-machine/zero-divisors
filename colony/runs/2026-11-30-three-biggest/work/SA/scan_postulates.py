"""Mechanical scan of every entity of status postulate: which name the descent, its deposit, a slice, a
spectrum or a state. Output: one row per postulate with hit counts over the four statement levels."""
import glob, os, re, json
ROOT = os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'store', 'claims')
PATS = {
 'descent': r'\bdescen[td]', 'deposit': r'deposit', 'slice': r'\bslice|Cauchy|collar', 'spectrum': r'spectr|perturbation|fluctuation',
 'state': r'\bstates?\b', 'initial': r'initial data', 'hubble': r'Hubble|horizon', 'wall': r'\bwall\b|degenerat',
 'occup': r'occupation|thermal|KMS|temperature', 'everyfield': r'every (field|state|action|horizon|solution)',
}
rows = []
for p in sorted(glob.glob(os.path.join(ROOT, '*', 'entity.md'))):
    s = open(p).read()
    if not re.search(r'^status: postulate\s*$', s, re.M):
        continue
    eid = re.search(r'^id: (\S+)', s, re.M).group(1)
    ver = int(re.search(r'^version: (\d+)', s, re.M).group(1))
    body = s.split('## formal', 1)[1]
    hits = {k: len(re.findall(v, body)) for k, v in PATS.items()}
    rows.append({'id': eid, 'version': ver, 'hits': hits, 'chars': len(body)})
json.dump(rows, open(os.path.join(os.path.dirname(__file__), 'postulate_scan.json'), 'w'), indent=1)
print(len(rows))
keys = list(PATS)
print('id'.ljust(70), ' '.join(k[:5].rjust(5) for k in keys))
for r in rows:
    print((r['id'] + '@%d' % r['version']).ljust(70), ' '.join(str(r['hits'][k]).rjust(5) for k in keys))
