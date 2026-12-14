"""Past cones of the four entities (cone tool, limit 5000) and a shortest path to the three watched ids."""
import json, subprocess, sys, os, re
from collections import deque
import yaml
ROOT = '/home/claude/zero-divisors'
ENTS = [
 'synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form',
 'synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density',
 'synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra',
 'synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block',
]
WATCH = ['synthesis.premise-canonical-pair-on-the-two-null-directions',
         'synthesis.premise-positivity-of-values',
         'field-theory.imported-statistics-no-go-palatial-algebra']
_cache = {}
def edges(i):
    if i in _cache: return _cache[i]
    p = os.path.join(ROOT, 'store/claims', i, 'entity.md')
    out = []
    if os.path.exists(p):
        t = open(p).read().split('\n---', 1)[0].lstrip('-\n')
        d = yaml.safe_load(t) or {}
        for der in d.get('derivations') or []:
            for k in ('uses', 'assumes'):
                for u in der.get(k) or []:
                    out.append((k, u.split('@')[0], u))
    _cache[i] = out
    return out
for e in ENTS:
    r = subprocess.run(['python3', 'colony/labcli.py', 'cone', json.dumps({'id': e, 'limit': 5000})],
                       cwd=ROOT, capture_output=True, text=True)
    cone = json.loads(r.stdout)
    ids = {c['id']: c for c in cone}
    post = sorted(i for i, c in ids.items() if c['status'] == 'postulate')
    imp = sorted(i for i, c in ids.items() if c['status'] == 'imported')
    print('==', e, 'cone size', len(ids))
    print('  postulates:', post)
    print('  imported:', len(imp))
    for w in WATCH:
        if w in ids:
            # BFS for a path
            prev = {e: None}; dq = deque([e]); found = None
            while dq:
                x = dq.popleft()
                if x == w: found = x; break
                for k, y, pin in edges(x):
                    if y not in prev:
                        prev[y] = (x, k, pin); dq.append(y)
            path = []
            x = found
            while x and prev.get(x):
                px, k, pin = prev[x]; path.append(f'{px} -{k}-> {pin}'); x = px
            print('  IN CONE:', w); [print('     ', s) for s in reversed(path)]
        else:
            print('  not in cone:', w)
