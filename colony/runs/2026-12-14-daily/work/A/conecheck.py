import json, subprocess, sys
WATCH = ['synthesis.premise-canonical-pair-on-the-two-null-directions', 'field-theory.imported-statistics-no-go-palatial-algebra',
         'synthesis.premise-positivity-of-values', 'synthesis.field-space-premise-parallel-frozen-point']
for pid in sys.argv[1:]:
    out = subprocess.run(['python3', 'colony/labcli.py', 'cone', json.dumps({'id': pid, 'direction': 'past', 'limit': 5000})], capture_output=True, text=True).stdout
    d = json.loads(out)
    ids = [e['id'] for e in d]
    post = [e['id'] for e in d if e.get('status') == 'postulate']
    print(pid, 'n', len(ids), {w.split('.')[-1][:28]: (w in ids) for w in WATCH}, 'postulates', len(post))
    print('   ', post)
