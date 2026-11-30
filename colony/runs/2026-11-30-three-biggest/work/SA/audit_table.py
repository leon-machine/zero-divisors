"""Mechanical completeness of the audit table: the ids and versions in check.py's POSTULATES equal the set of
entities of status postulate in the store at this commit; and every postulate whose statement levels match a word
for the descent, its deposit, a slice or initial data is either in class D or listed in EXPLAINED below."""
import glob, importlib.util, json, os, re, sys
LAB = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(LAB, 'lib'))
ID = 'synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them'
spec = importlib.util.spec_from_file_location('chk', os.path.join(LAB, 'store', 'claims', ID, 'check.py'))
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
store = {}
for p in glob.glob(os.path.join(LAB, 'store', 'claims', '*', 'entity.md')):
    s = open(p).read()
    if re.search(r'^status: postulate\s*$', s, re.M):
        store[re.search(r'^id: (\S+)', s, re.M).group(1)] = int(re.search(r'^version: (\d+)', s, re.M).group(1))
table = {k: v[0] for k, v in chk.POSTULATES.items()}
print('store postulates:', len(store), ' table:', len(table), ' equal with versions:', store == table)
scan = json.load(open(os.path.join(os.path.dirname(__file__), 'postulate_scan.json')))
EXPLAINED = {
 'dark-matter.p3-nearest-dimension-representatives': 'says the rule is independent of the descent',
 'neutrino.real-breaking-assumption': 'names the breaking, not a state on the collar',
 'one-relation.recording-irreversible-stated-so-it-can': 'the descent named is the algebraic conditional expectation',
 'singularity.l-boundary-mode-locality': 'the descent named is the conditional expectation of a window of hole modes',
 'singularity.q-joint-quasi-freeness-s-wave': 'descended form of a hole array',
 'singularity.rate-models-kinematic-inputs-l-u': 'modular descent of the rate model',
 'synthesis.common-ceiling-coupling-premise': 'equates parameters of the deposited dynamics; "equates no state and no deposited energy"',
 'synthesis.number-n-registered-free-input': 'N is initial data of the descent; names one number, no field state',
 'synthesis.rung-unit-second-free-number': 'v/H is initial data; names one number',
 'synthesis.majorana-scale-free-input': 'an input of the laws beside the initial data',
 'dark-matter.r3-one-cell-per-unshared-direction': 'slice here is a cell of a direction (sourcing rule)',
 'singularity.c1-curvature-cutoff': 'cross-section of a hole',
 'singularity.c2-cell-density': 'cells of the stretched singularity',
}
bad = []
for r in scan:
    h = r['hits']
    named = h['descent'] + h['deposit'] + h['slice'] + h['initial']
    cls = chk.POSTULATES[r['id']][1]
    if named and cls != 'D' and r['id'] not in EXPLAINED:
        bad.append((r['id'], cls, h))
print('postulates naming the descent, deposit, a slice or initial data outside class D and unexplained:', bad)
by = {}
for k, (v, c) in chk.POSTULATES.items():
    by.setdefault(c, []).append('%s@%d' % (k, v))
for c in 'ABCMOHD':
    print(c, len(by[c]))
json.dump(by, open(os.path.join(os.path.dirname(__file__), 'audit_classes.json'), 'w'), indent=1)
