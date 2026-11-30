#!/usr/bin/env python3
"""Second pass of the audit: sentence-level co-occurrence.

From audit.py's classes, list every sentence of a formal level (and, separately, of the other levels and
proofs) in which a cosmological scale (LAMBDA, H, N or COUNT class) occurs together with a gravitational or
quantum scale (G or MP class), or with an explicit equality or inequality sign between scale symbols. These
are the candidate relations: the only stored sentences that could tie N = M_P/H to anything.
Output: relations_candidates.md (grouped by status), relations_candidates.json.
Usage: python3 relations_extract.py <LAB>
"""
import json, os, re, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
LAB = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.path.insert(0, HERE)
from symbols import CLASSES
# entities created by the run itself are not part of the audited set (one id per line in exclude.txt)
_ex = os.path.join(HERE, 'exclude.txt')
EXCLUDE = set(open(_ex).read().split()) if os.path.exists(_ex) else set()
COMP = {k: [re.compile(p) for p in v] for k, v in CLASSES.items()}
COSMO = ('LAMBDA', 'H', 'N', 'COUNT'); GRAV = ('G', 'MP')

def split_entity(text):
    fm, body = '', text
    if text.startswith('---'):
        end = text.find('\n---', 3); fm, body = text[3:end], text[end + 4:]
    levels, cur = {}, None
    for line in body.split('\n'):
        m = re.match(r'^## (formal|technical|lay|one-liner)\s*$', line)
        if m: cur = m.group(1); levels[cur] = []
        elif cur: levels[cur].append(line)
    return fm, {k: '\n'.join(v) for k, v in levels.items()}

def sentences(t):
    t = re.sub(r'\s+', ' ', t)
    # split at a full stop or semicolon followed by a space and a capital, a backslash or a parenthesis
    return [s.strip() for s in re.split(r'(?<=[.;])\s+(?=[A-Z\\(\[`])', t) if s.strip()]

def cls(s):
    return {k for k, ps in COMP.items() if any(p.search(s) for p in ps)}

out = []
for kind in ['claims', 'objects', 'notes', 'predictions', 'quantities', 'questions']:
    base = os.path.join(LAB, 'store', kind)
    for eid in sorted(os.listdir(base)):
        p = os.path.join(base, eid, 'entity.md')
        if not os.path.isfile(p) or eid in EXCLUDE: continue
        fm, levels = split_entity(open(p, encoding='utf-8').read())
        st = re.search(r'^status:\s*(\S+)', fm, re.M); st = st.group(1) if st else ''
        ver = re.search(r'^version:\s*(\S+)', fm, re.M); ver = ver.group(1) if ver else ''
        texts = {'formal': levels.get('formal', '')}
        for f in sorted(os.listdir(os.path.dirname(p))):
            if f.startswith('proof') and f.endswith('.tex'):
                pt = open(os.path.join(os.path.dirname(p), f), encoding='utf-8').read()
                _, pl = split_entity(pt)
                texts[f] = '\n'.join(pl.values()) if pl else pt
        for where, t in texts.items():
            for s in sentences(t):
                c = cls(s)
                if (c & set(COSMO)) and (c & set(GRAV) or 'N' in c or 'COUNT' in c and c & {'LAMBDA', 'H'}):
                    out.append(dict(id=eid, kind=kind, status=st, version=ver, where=where,
                                    classes=sorted(c), sentence=s))
json.dump(out, open(os.path.join(HERE, 'relations_candidates.json'), 'w'), indent=1, ensure_ascii=False)
ids = {}
for r in out: ids.setdefault((r['status'], r['id']), []).append(r)
with open(os.path.join(HERE, 'relations_candidates.md'), 'w') as f:
    f.write('# Candidate relations: sentences with a cosmological scale and a gravitational scale or N\n\n')
    f.write('%d sentences in %d entities.\n\n' % (len(out), len(ids)))
    for (st, eid), rs in sorted(ids.items()):
        f.write('## %s [%s v%s]\n' % (eid, st, rs[0]['version']))
        for r in rs:
            f.write('- (%s; %s) %s\n' % (r['where'], ','.join(r['classes']), r['sentence'][:700]))
        f.write('\n')
from collections import Counter
print(len(out), 'sentences;', len(ids), 'entities')
print(Counter(st for (st, _) in ids))
print('formal only:', len({r['id'] for r in out if r['where'] == 'formal'}))
