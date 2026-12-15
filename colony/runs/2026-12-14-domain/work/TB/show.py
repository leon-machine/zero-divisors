import sys, re, os
def show(i, maxf=5000, note=True):
    p = f'store/claims/{i}/entity.md'
    if not os.path.exists(p):
        print('MISSING', i); return
    t = open(p).read()
    fm, body = t.split('\n---\n',1)
    def g(k):
        m = re.search(rf'^{k}: (.*)$', fm, re.M); return m.group(1) if m else ''
    print('='*100); print(i, '| v', g('version'), '|', g('status'), '|', g('subject'))
    print('TITLE:', g('title'))
    uses = re.findall(r'^  - (\S+@\d+)$', fm, re.M)
    m = re.search(r'^  assumes:\n((?:  - .*\n)+)', fm, re.M)
    print('USES:', ', '.join(uses))
    if m: print('ASSUMES:', m.group(1).replace('\n',' '))
    op = re.search(r'open_problem: (.*)', fm)
    if op: print('OP:', op.group(1))
    if note:
        m = re.search(r'^  note: >-\n((?:    .*\n)+)', fm, re.M)
        if m: print('NOTE:', ' '.join(x.strip() for x in m.group(1).split('\n'))[:2500])
    secs = re.split(r'^## ', body, flags=re.M)
    for s in secs:
        if s.startswith('formal'):
            print('FORMAL:', s[7:][:maxf])
        if s.startswith('one-liner'):
            print('ONE:', s[10:].strip())
if __name__ == '__main__':
    maxf = int(os.environ.get('MAXF', '5000'))
    for i in sys.argv[1:]:
        show(i, maxf, os.environ.get('NOTE','1')=='1')
