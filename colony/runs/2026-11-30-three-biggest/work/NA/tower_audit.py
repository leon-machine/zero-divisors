#!/usr/bin/env python3
"""Audit for the counting rules: every stored claim or object whose formal level singles out floors of the
tower by a residue, a period, a named floor index or a named pair count. Output tower_audit.md.
Patterns: \\bmod, \\pmod, 'residue', 'period' (Bott or otherwise), 'floor', 'Witt index', 'pair count',
'rung' with a number, and the numbers of the two rules (8, 128, 256, 2^{127}, 2^{256}) as pair or state counts.
Usage: python3 tower_audit.py <LAB>"""
import os, re, sys
LAB = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
EX = set(open(os.path.join(HERE, 'exclude.txt')).read().split())
PAT = {
 'residue': re.compile(r'\\bmod|\\pmod|residues?\b|modulo'),
 'period': re.compile(r'periodicit|period(?:ic)? (?:eight|8|four|4|two|2)|Bott'),
 'floor': re.compile(r'\bfloors?\b'),
 'witt': re.compile(r'Witt index|quantum capacity|pair count|number of pairs|pairs? of the (?:level|next)'),
 'counts': re.compile(r'2\^\{256\}|2\^\{127\}|2\^\{128\}|\b256\b|\b128\b'),
 'selects': re.compile(r'select|single[sd]? out|distinguish|privileg|minimal massive|base case|only (?:at|for) (?:the )?(?:level|floor|rung|\$[kjn])'),
}
rows = []
for kind in ('claims', 'objects'):
    base = os.path.join(LAB, 'store', kind)
    for eid in sorted(os.listdir(base)):
        p = os.path.join(base, eid, 'entity.md')
        if eid in EX or not os.path.isfile(p): continue
        t = open(p, encoding='utf-8').read()
        subj = re.search(r'^subject:\s*(\S+)', t, re.M); subj = subj.group(1) if subj else ''
        st = re.search(r'^status:\s*(\S+)', t, re.M); st = st.group(1) if st else ''
        m = re.search(r'^## formal\s*\n(.*?)(?=^## technical)', t, re.S | re.M)
        f = m.group(1) if m else ''
        hit = [k for k, r in PAT.items() if r.search(f)]
        towerish = subj in ('tower', 'clifford-structure') or eid.startswith(('tower.', 'rungs.', 'std-algebra.', 'odd-extensions.', 'one-relation.two-cap'))
        if hit and (towerish or ('residue' in hit and 'witt' in hit) or 'counts' in hit or ('floor' in hit and 'selects' in hit)):
            rows.append((subj, eid, st, hit))
with open(os.path.join(HERE, 'tower_audit.md'), 'w') as o:
    o.write('# Stored claims and objects whose formal level names floors, residues, periods or the rules\' counts\n\n')
    o.write('%d entities.\n\n' % len(rows))
    for subj, eid, st, hit in sorted(rows):
        o.write('- [%s] %s (%s): %s\n' % (subj, eid, st, ', '.join(hit)))
from collections import Counter
print(len(rows), Counter(r[0] for r in rows).most_common(12))
print(Counter(k for r in rows for k in r[3]))
