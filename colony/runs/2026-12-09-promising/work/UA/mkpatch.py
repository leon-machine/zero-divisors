import os, re, shutil, sys
NEW='synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share'
OUT='colony/runs/2026-12-09-promising/work/UA/patches/'
def rep(t,a,b,count=1):
    assert t.count(a)>=1, 'missing: '+a[:70]
    assert count is None or t.count(a)==count, ('count %d: '%t.count(a))+a[:70]
    return t.replace(a,b)
def start(i):
    src='store/claims/'+i; dst=OUT+i
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__'))
    return dst
def header(e, role, defect, kind='restatement', add_use=True):
    m=re.search(r'^version: (\d+)$',e,re.M); v=int(m.group(1)); nv=v+1
    e=e.replace(m.group(0),'version: %d'%nv,1)
    cred="- name: Claude Fable 5.2\n  role: '%s'\n  version: %d\n  source: run 2026-12-09-promising\n"%(role.replace("'","''"),nv)
    am="- version: %d\n  kind: %s\n  defect: '%s'\n  evidence: %s::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it\n"%(nv,kind,defect.replace("'","''"),NEW)
    fm_end=e.index('\n---\n',4)
    fm=e[:fm_end]; body=e[fm_end:]
    i=fm.index('\nreview:')
    if '\namendments:\n' in fm:
        j=fm.index('\namendments:\n'); assert j<i
        fm=fm[:j+1]+cred+fm[j+1:i+1]+am+fm[i+1:]
    else:
        fm=fm[:i+1]+cred+'amendments:\n'+am+fm[i+1:]
    if add_use:
        k=fm.index('\n  proof: proof-main.tex')
        fm=fm[:k]+'\n  - %s@1'%NEW+fm[k:]
    k=fm.index('\nextraction:\n')+len('\nextraction:\n')
    note=("  unit_audit_2026_12_09:\n    by: run 2026-12-09-promising\n    date: '2026-12-09'\n    note: '%s'\n")
    return fm,body,nv,note,k
NOTE_COMMON=("Audit of op.massive-dirac-unit-audit (Leon's decision of 4 December 2026). Kind (a): the stored text gave the unit I_4 to the values of the Dirac field of mass m_0 >= 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0): %s The stored conclusion survives unchanged, because every map used is a left multiplication or acts on the affine parameter, and the null vacuum of a generator is the same state for both units (" + NEW + ", clauses (i), (iii), (iv)). No number or verdict changes; check.py gains one premise() call for the new pin.")
