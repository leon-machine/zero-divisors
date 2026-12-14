"""For each non-foundation postulate in holds_given, which pinned premise of the entity carries it."""
import json, os, subprocess
import yaml
ROOT = '/home/claude/zero-divisors'
_c = {}
def edges(i):
    if i in _c: return _c[i]
    p = os.path.join(ROOT, 'store/claims', i, 'entity.md'); out = []
    if os.path.exists(p):
        d = yaml.safe_load(open(p).read().split('\n---', 1)[0].lstrip('-\n')) or {}
        for der in d.get('derivations') or []:
            for k in ('uses', 'assumes'):
                out += [u.split('@')[0] for u in der.get(k) or []]
    _c[i] = out; return out
def cone(i, seen=None):
    seen = set() if seen is None else seen
    st = [i]
    while st:
        x = st.pop()
        for y in edges(x):
            if y not in seen: seen.add(y); st.append(y)
    return seen
for e in ['synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form',
          'synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density']:
    d = json.loads(subprocess.run(['python3','colony/labcli.py','get_claim',json.dumps({'id':e})],cwd=ROOT,capture_output=True,text=True).stdout)
    hg = d['derived']['holds_given']
    print('==', e)
    for pin in edges(e):
        c = cone(pin) | {pin}
        print('  ', pin, ':', len([h for h in hg if h in c]), 'of', len(hg), 'postulates;',
              'palatial' if 'field-theory.imported-statistics-no-go-palatial-algebra' in c else '')
