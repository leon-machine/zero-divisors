import shutil, os, re
LAB='/home/claude/zero-divisors'
PD=LAB+'/colony/runs/2026-12-09-promising/work/UB/patches'
def start(i):
    d=f'{PD}/{i}'
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(f'{LAB}/store/claims/{i}', d)
    return d
def rep(path, old, new, count=1):
    t=open(path).read()
    n=t.count(old)
    assert n==count, (path, old[:60], n)
    open(path,'w').write(t.replace(old,new))
def bump(d, credit_role, kind, defect, evidence, note_key, note):
    p=d+'/entity.md'; t=open(p).read()
    m=re.search(r'^version: (\d+)$', t, re.M); v=int(m.group(1))+1
    t=t[:m.start()]+f'version: {v}'+t[m.end():]
    q=lambda s: "'"+s.replace("'","''")+"'"
    cred=f"- name: Claude Fable 5.2\n  role: {q(credit_role)}\n  version: {v}\n  source: run 2026-12-09-promising\n"
    am=f"- version: {v}\n  kind: {kind}\n  defect: {q(defect)}\n  evidence: {q(evidence)}\n"
    # credit block: insert at its end (the next top-level key after 'credit:')
    m=re.search(r'^credit:\n((?:[- ] .*\n|  .*\n)+)', t, re.M); assert m
    t=t[:m.end()]+cred+t[m.end():]
    m=re.search(r'^amendments:\n', t, re.M)
    if m: t=t[:m.end()]+am+t[m.end():]
    else:
        m=re.search(r'^credit:\n((?:[- ] .*\n|  .*\n)+)', t, re.M); t=t[:m.end()]+'amendments:\n'+am+t[m.end():]
    ex=f"  {note_key}:\n    by: run 2026-12-09-promising\n    date: '2026-12-09'\n    note: {q(note)}\n"
    m=re.search(r'^extraction:\n', t, re.M)
    if m: t=t[:m.end()]+ex+t[m.end():]
    else:
        fm_end=t.index('\n---\n',4); t=t[:fm_end+1]+'extraction:\n'+ex+t[fm_end+1:]
    open(p,'w').write(t); return v
