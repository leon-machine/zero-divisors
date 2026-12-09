import re,os
R='colony/runs/2026-12-09-promising/'
ids=[l.strip() for l in open(R+'work/UA/mine.txt')]
pat=re.compile(r'e\^\{-?\s*I_\{?4\}?\s*\\?(theta|alpha|phi|chi|varphi|vartheta)|span\}?\\?\{1,\s*I_\{?4\}?\\?\}|(?i:gauge-invariant quasi-free)|(?i:I_\{?4\}?.{0,80}(massive|\bmass\b|Dirac)|(massive|\bmass\b|Dirac).{0,80}I_\{?4\}?)')
def first(i, prefer=None):
    out=[]
    for f in ('entity.md','proof-main.tex'):
        p='store/claims/'+i+'/'+f
        if not os.path.exists(p): continue
        body=False
        for ln,l in enumerate(open(p),1):
            if f=='entity.md' and l.startswith('## formal'): body=True
            if (f!='entity.md' or body) and pat.search(l): out.append('%s:%d'%(f,ln))
    if not out:
        for f in ('entity.md','proof-main.tex'):
            p='store/claims/'+i+'/'+f
            if not os.path.exists(p): continue
            for ln,l in enumerate(open(p),1):
                if pat.search(l) or 'I_4' in l or 'I_{4}' in l: out.append('%s:%d (header note)'%(f,ln)); break
            if out: break
    return ', '.join(out[:3]) if out else 'none in text'
P='work/UA/patches/'
A={ # (a): where, verdict
'synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes':('proof-main.tex:9 ("on the compressed, even kernels below it is the same as the left unit"); entity.md:116-120 (W_0 x id_K on K = L2 x V_Lambda, gauge invariance undefined), m_0 >= 0','restated with right I sigma_3 (not m = 0); conclusion survives'),
'synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface':('proof-main.tex:1 ("spinors are even multivectors ... the unit I_4 ... act on the right"), entity.md:155, m_0 >= 0','restated with right I sigma_3; conclusion survives'),
'synthesis.hadamard-scaling-limit-premise':('entity.md:134 and proof-main.tex:1 ("the unit is the field theory\'s unit I_4, Definition single-algebra-field ... for every m_0 >= 0")','restated with right I sigma_3, I_4 kept for m_0 = 0; (HS) clauses and the local form of (N+) survive'),
'synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field':('entity.md:80 ("a factor -I_4, I_4 the field\'s unit on the spinor values", m_0 >= 0); header note :36','restated with right I sigma_3; the Fact\'s content has no unit, unchanged'),
}
C={ # (c): gauge invariance of a massive field's states undefined in the entity; I_4 itself only on kernel numbers / shifts
'synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car':'I_4 on kernel numbers and regulator shifts only (entity.md:136, proof-main.tex:21); "gauge-invariant" (entity.md:129, 133) not defined for m_0 > 0',
'synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces':'I_4 on W_0, logarithms and shifts (entity.md:168, 181; proof-main.tex:1, 22-24); "gauge-invariant" (entity.md:168, 179) not defined for m_0 >= 0',
'synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field':'right unit R_{I_4} on bispinor kernels (entity.md:155, proof-main.tex:3): correct for every mass, it is R_{I sigma_3} on the even field (new entity (iii)); limit kernel is massless (entity.md:167); "gauge-invariant" not defined',
'synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole':'I_4 on the abstract carrier and kernel numbers (entity.md:140, proof-main.tex:19); (Had) "gauge-invariant quasi-free state of psi" (entity.md:144) not defined for m_0 > 0',
'synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets':'field equations written with I sigma_3 (entity.md:116, 122); I_4 only on numbers of the cited theorem (proof-main.tex:1); (Had) "gauge-invariant" (entity.md:120) not defined',
'synthesis.hadamard-deposit-premise':'no I_4 on field values; "gauge-invariant quasi-free state" of fermion modes incl. massive ones (entity.md:77, header) not defined',
}
B_SPECIAL={
'one-relation.one-datum-not-two-imaginary-unit':'already names the right-acting J = I sigma_3 as the massive law\'s complex structure and says I_4 = -Gamma R_{I sigma_3} is not identified with it (entity.md:76): the correct reading',
'hawking.imported-penrose-transform':'complexification of vectors by I_5 of Cl(2,3) (header note); no field values',
'mass.imported-unitary-representations-de-sitter-group':'scalars of abstract representation spaces and the weights 3/2 + I_4 nu: numbers',
'synthesis.attachment-conformal-energy-is-generated-by-z':'gauge-invariant quasi-free states on the light rays of a null plane (generator carrier, U1); no bulk massive field values',
'synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations':'contour variable of a wave trace: numbers',
'synthesis.imported-alvarez-gaume-witten-local-anomalies':'entries of representation matrices (U1): numbers',
'synthesis.imported-buchholz-florig-summers-geometric-modular-action-and-modular-stability':'scalars of an abstract Hilbert space (U1)',
'synthesis.colour-angle-term-under-the-stored-maps-and-no-colour-anomalous-phase-of-the-rung-coupling':'I_4 phases of the slot coefficients alpha, beta (scalar sector) and of hypercharge: slot module numbers; the axial phase moving a mass phase is the correct reading',
'synthesis.colour-angle-registered-free-input':'the I_4 phase of det M_u det M_d: a number of mass matrices (the correct reading of I_4 for m > 0)',
'field-theory.mass':'already says I_4 is not the massive law\'s complex structure and that the I_4 phase is axial (entity.md:93-104): the correct reading',
'field-theory.second-quantisation':'null (massless) modes; (4) already states that with I_4 one chirality enters conjugated and Hestenes\' unit quantises the whole Dirac field',
'field-theory.where-each-lives':'centre of Cl+; says a mass term anticommutes with I_4 (entity.md:101): correct reading',
'synthesis.canonical-part-of-a-spinor-on-a-null-plane':'(iii) holds for either unit; the massive equation is written with I_4 sigma_3 = I sigma_3 (proof-main.tex:15)',
'synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field':'already defines gauge invariance by psi -> psi e^{I sigma_3 theta} (entity.md:104, proof-main.tex:34)',
'synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit':'written for either unit; states the mass reversal (entity.md:98, proof-main.tex:10)',
'synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge':'left e^{I_4 theta/2} named as a helicity phase "relative to the right unit" (entity.md:129, proof-main.tex:12); add the gauge-invariance sentence when next touched',
'synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields':'already reads the source\'s unit as right I sigma_3 (entity.md:60); line 122, shared with the sibling',
'synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard':'the source\'s bundle scalar is read as I_5 of Cl(2,3) (U3), which commutes with every vector: not I_4 on values',
'synthesis.boost-evolution-on-generators-is-one-unitary-group':'generator field of the single-algebra (even, chiral, massless) field; m_0 there is a vector component. Applied to a massive field\'s generators, left e^{-I_4 theta/2} of (iv) is a helicity phase, not the unit (see Unexpected links)',
'synthesis.five-dimensional-tower-kaluza-klein-channels-steepen-burst':'right unit as coefficient of the fifth-direction mode e^{I_4 mu y} (proof-main.tex:1, 3); counting of levels does not use it; for a Dirac field in the even form read e^{I sigma_3 mu y}',
'synthesis.deposit-over-the-conformal-vacuum-is-hadamard-exactly-when-every-occupation-moment-is-finite':'massless Dirac field only (stated, entity.md:112): m = 0',
'synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-unitarity':'unit as coefficient in front of the product on massive lines (rule of 1 November): numbers of amplitudes',
'synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms':'right unit as coefficient, left I_4 as chirality: numbers of amplitudes',
'synthesis.imported-adler-bell-jackiw-axial-anomaly':'unit of the mass-term bilinear as a number, right unit on products (entity.md:61)',
'synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5':'right unit outside the product, left I_4 the chirality',
}
def generic(i):
    s=open('store/claims/'+i+'/entity.md').read()
    m=re.search(r'^subject:\s*(\S+)',s,re.M); subj=m.group(1) if m else ''
    t=s+(open('store/claims/'+i+'/proof-main.tex').read() if os.path.exists('store/claims/'+i+'/proof-main.tex') else '')
    if re.search(r'-\\tfrac32|-3/2 \+- ',t) and subj in('mass','generations','dark-energy','entropy','standard-model'): return 'de Sitter weight -3/2 +- I_4 nu, a number labelling a representation'
    if subj in ('neutrinos','generations') or 'mass-matri' in t or 'mass matri' in t and subj in('standard-model','dark-matter'): return 'numbers of mass matrices, family vectors and their phases'
    if subj=='standard-model' or 'slot' in t and subj in ('dark-matter',): return 'slot module / gauge-group characters over span{1, I_4}'
    if subj=='standard-algebra': return 'abstract complex field of standard algebra (U1)'
    if subj in('descent','tower','entropy'): return 'scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1)'
    if subj=='interior': return 'numbers (Walker-Penrose scalar, exponents)'
    if subj=='thermality' or subj=='einstein' or subj=='conformal-space': return 'abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon\'s continuum modes); no bulk massive Dirac field values'
    if subj in('dark-energy',): return 'scalar mode functions, Fourier transforms and weights: numbers'
    if subj=='quantum-fields': return 'numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values'
    return 'numbers only'
rows=[];cnt={'a':0,'b':0,'c':0}
for i in ids:
    if i in A: k='a'; w,v=A[i]; pp=P+i+'/'
    elif i in C: k='c'; w=C[i]; v='conclusion survives with the gauge-invariance sentence (below); no number changes'; pp='none (note text below)'
    else:
        k='b'; r=B_SPECIAL.get(i) or generic(i); w=first(i)+': '+r; v='no change'; pp='-'
    cnt[k]+=1
    rows.append('| %s | %s | %s | %s | %s |'%(i,k,w.replace('|','/'),v,pp))
open(R+'work/UA/table.md','w').write('| id | kind | where I_4 acts (file and line) | verdict | patch path |\n|---|---|---|---|---|\n'+'\n'.join(rows)+'\n')
print(cnt, len(rows))
