#!/usr/bin/env python3
"""Third pass: the formulas. For every entity, every math segment ($...$, \\[...\\], equation environments) of
its formal level that contains a relation sign and a symbol of one of the classes, when the entity's formal
level has a cosmological class (LAMBDA, H, N, COUNT) at all. Output formulas.md / formulas.json.
Usage: python3 formulas_extract.py <LAB> [--all-levels]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from symbols import CLASSES
LAB = sys.argv[1]
# entities created by the run itself are not part of the audited set (one id per line in exclude.txt)
_ex = os.path.join(HERE, 'exclude.txt')
EXCLUDE = set(open(_ex).read().split()) if os.path.exists(_ex) else set()
COMP = {k: [re.compile(p) for p in v] for k, v in CLASSES.items()}
REL = re.compile(r'=|\\approx|\\le|\\ge|<|>|\\sim|\\propto|\\lesssim|\\gtrsim|\\ll|\\gg|\\neq|\\to|\\mapsto')
MATH = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$|\\\[(.+?)\\\]|\\begin\{(?:equation|align)\*?\}(.+?)\\end\{(?:equation|align)\*?\}', re.S)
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
def cls(s): return {k for k, ps in COMP.items() if any(p.search(s) for p in ps)}
out = {}
for kind in ['claims', 'objects', 'notes', 'predictions', 'quantities', 'questions']:
    base = os.path.join(LAB, 'store', kind)
    for eid in sorted(os.listdir(base)):
        p = os.path.join(base, eid, 'entity.md')
        if not os.path.isfile(p) or eid in EXCLUDE: continue
        fm, levels = split_entity(open(p, encoding='utf-8').read())
        st = re.search(r'^status:\s*(\S+)', fm, re.M); st = st.group(1) if st else ''
        t = levels.get('formal', '')
        if not (cls(t) & {'LAMBDA', 'H', 'N', 'COUNT'}): continue
        fs = []
        for m in MATH.finditer(t):
            seg = next(g for g in m.groups() if g is not None)
            seg = re.sub(r'\s+', ' ', seg).strip()
            c = cls('$' + seg + '$')
            if REL.search(seg) and c and seg not in fs:
                fs.append(seg)
        if fs: out[eid] = dict(kind=kind, status=st, formulas=fs)
json.dump(out, open(os.path.join(HERE, 'formulas.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(HERE, 'formulas.md'), 'w') as f:
    f.write('# Formulas with a scale symbol and a relation sign, formal level, entities with a cosmological class\n\n')
    for eid, r in sorted(out.items(), key=lambda kv: (kv[1]['status'], kv[0])):
        f.write('## %s [%s]\n' % (eid, r['status']))
        for s in r['formulas']: f.write('- $%s$\n' % s[:400])
        f.write('\n')
print(len(out), 'entities;', sum(len(r['formulas']) for r in out.values()), 'formulas')
