#!/usr/bin/env python3
"""Mechanical audit for problem N (run 2026-11-30-three-biggest, attacker NA).

Reads store/{claims,objects,notes,predictions,quantities,questions}/*/entity.md and every proof*.tex beside
them, directly (no index, no search by meaning). For each entity it records, per text level (formal,
technical, lay, one-liner) and per proof file, which of the symbol classes below occur, by regular
expressions on the LaTeX source, and the matched contexts.

Symbol classes (each a list of regular expressions; a class hits if any expression matches):
  LAMBDA   the cosmological constant: \\Lambda not used as the exterior algebra or as a confinement scale
  H        the Hubble or de Sitter rate
  G        Newton's constant
  MP       the Planck mass, Planck units
  N        the number N = M_P/H and its values
  COUNT    the horizon entropy or horizon count
Outputs (beside this script):
  audit_hits.json        every entity with at least one hit: id, kind, status, subject, classes per level,
                         contexts
  audit_postulates.tsv   all entities of status postulate: id, classes hit at formal level, classes anywhere
  audit_list.md          the audited set as a readable list (the set the result's scope names)
  audit_summary.txt      counts
Usage: python3 audit.py <LAB>
"""
import json, os, re, sys, hashlib

LAB = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.dirname(os.path.abspath(__file__))
KINDS = ['claims', 'objects', 'notes', 'predictions', 'quantities', 'questions']

sys.path.insert(0, OUT)
from symbols import CLASSES
# entities created by the run itself are not part of the audited set (one id per line in exclude.txt)
_ex = os.path.join(OUT, 'exclude.txt')
EXCLUDE = set(open(_ex).read().split()) if os.path.exists(_ex) else set()
COMPILED = {k: [re.compile(p) for p in v] for k, v in CLASSES.items()}

def split_entity(text):
    """front matter (str), levels {name: text}."""
    fm, body = '', text
    if text.startswith('---'):
        end = text.find('\n---', 3)
        fm, body = text[3:end], text[end + 4:]
    levels, cur = {}, None
    for line in body.split('\n'):
        m = re.match(r'^## (formal|technical|lay|one-liner)\s*$', line)
        if m:
            cur = m.group(1); levels[cur] = []
        elif cur:
            levels[cur].append(line)
    return fm, {k: '\n'.join(v) for k, v in levels.items()}

def fm_field(fm, key):
    m = re.search(r'^%s:\s*(.*)$' % re.escape(key), fm, re.M)
    return m.group(1).strip().strip("'\"") if m else ''

def hits(text):
    out = {}
    for cls, pats in COMPILED.items():
        ctx = []
        for p in pats:
            for m in p.finditer(text):
                a, b = max(0, m.start() - 70), min(len(text), m.end() + 70)
                ctx.append(text[a:b].replace('\n', ' '))
                if len(ctx) >= 6:
                    break
            if len(ctx) >= 6:
                break
        if ctx:
            out[cls] = ctx
    return out

records, postulates, allpost = [], [], []
n_entities = 0
digest = hashlib.sha256()
for kind in KINDS:
    base = os.path.join(LAB, 'store', kind)
    for eid in sorted(os.listdir(base)):
        d = os.path.join(base, eid)
        p = os.path.join(d, 'entity.md')
        if not os.path.isfile(p) or eid in EXCLUDE:
            continue
        n_entities += 1
        text = open(p, encoding='utf-8').read()
        digest.update(text.encode())
        fm, levels = split_entity(text)
        status = fm_field(fm, 'status'); subject = fm_field(fm, 'subject'); title = fm_field(fm, 'title')
        tags = fm_field(fm, 'tags'); version = fm_field(fm, 'version')
        per = {}
        for lv, t in levels.items():
            h = hits(t)
            if h:
                per[lv] = h
        if 'the-number-n' in tags:
            per.setdefault('tags', {})['N'] = ['tag the-number-n']
        for f in sorted(os.listdir(d)):
            if f.startswith('proof') and f.endswith('.tex'):
                pt = open(os.path.join(d, f), encoding='utf-8').read()
                digest.update(pt.encode())
                _, plev = split_entity(pt)
                h = hits('\n'.join(plev.values()) if plev else pt)
                if h:
                    per[f] = h
        rec = dict(id=eid, kind=kind, status=status, subject=subject, title=title, version=version,
                   classes_formal=sorted(per.get('formal', {}).keys()),
                   classes_any=sorted({c for lv in per.values() for c in lv}),
                   hits=per)
        if status == 'postulate':
            allpost.append(rec)
        if per:
            records.append(rec)

json.dump(records, open(os.path.join(OUT, 'audit_hits.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(OUT, 'audit_postulates.tsv'), 'w') as f:
    f.write('id\tversion\tsubject\tclasses_formal\tclasses_any\n')
    for r in allpost:
        f.write('%s\t%s\t%s\t%s\t%s\n' % (r['id'], r['version'], r['subject'], ','.join(r['classes_formal']) or '-',
                                      ','.join(r['classes_any']) or '-'))
COSMO = {'LAMBDA', 'H', 'N', 'COUNT'}
def tier(r):
    cf = set(r['classes_formal']); ca = set(r['classes_any'])
    if cf & COSMO and cf & {'G', 'MP', 'N', 'COUNT'}:
        return 1          # a cosmological symbol and a gravitational or count symbol in the formal statement
    if cf:
        return 2          # some symbol in the formal statement
    return 3              # only in technical, lay, one-liner or proof text
with open(os.path.join(OUT, 'audit_list.md'), 'w') as f:
    f.write('# Audited set: every stored entity whose text matches a symbol class\n\n')
    f.write('Generated by audit.py; sha256 of the texts read: %s\n\n' % digest.hexdigest())
    for t, name in ((1, 'Tier 1: a cosmological symbol (LAMBDA, H, N, COUNT) together with G, MP, N or COUNT at formal level'),
                    (2, 'Tier 2: some symbol class at formal level, not tier 1'),
                    (3, 'Tier 3: symbol classes only outside the formal level (technical, lay, one-liner, proofs)')):
        rs = [r for r in records if tier(r) == t]
        f.write('## %s (%d)\n\n' % (name, len(rs)))
        for r in rs:
            f.write('- %s [%s %s v%s; %s] formal: %s; anywhere: %s\n' % (
                r['id'], r['kind'][:-1], r['status'], r['version'], r['subject'],
                ','.join(r['classes_formal']) or '-', ','.join(r['classes_any'])))
        f.write('\n')
summary = []
summary.append('entities read: %d' % n_entities)
summary.append('entities with a hit: %d' % len(records))
for t in (1, 2, 3):
    summary.append('tier %d: %d' % (t, sum(1 for r in records if tier(r) == t)))
summary.append('postulates: %d; with a hit at formal level: %d; with a hit anywhere: %d' % (
    len(allpost), sum(1 for r in allpost if r['classes_formal']), sum(1 for r in allpost if r['classes_any'])))
from collections import Counter
c = Counter((r['kind'], r['status']) for r in records if tier(r) == 1)
summary.append('tier 1 by kind and status: %s' % dict(c))
summary.append('sha256: %s' % digest.hexdigest())
open(os.path.join(OUT, 'audit_summary.txt'), 'w').write('\n'.join(summary) + '\n')
print('\n'.join(summary))
