import re,os
LAB='/home/claude/zero-divisors'
ids=open(f'{LAB}/colony/runs/2026-12-09-promising/work/UB/mine.txt').read().split()
V={ # verdict texts
'abs':'numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values',
'mm':'entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged',
'mod':'complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged',
'gen':'unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged',
'genm':'unit of the generator carrier and kernel W_0; the restriction of massive bulk states is only cited from (HS) / the flat restriction theorem (first half): follows their restatement, no change here',
'ker':'right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged',
'm0':'massless field only (m = 0); unchanged',
'sc':'numbers of scalar-field modes or of scalar mode functions; unchanged',
'grav':'numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged',
'ok':'already states the right unit I sigma_3 for the massive field; compliant',
'none':'"gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value',
'geo':'I_4 as a geometric element (pseudoscalar, duality), not as a unit of a massive field',
}
K={}
def put(cat,*names):
    for n in names: K[n]=cat
put('abs','imported-haar-moments-of-random-pure-state','imported-hurwitz-zeta-values-and-dirichlet-l-functions-as-hurwitz-sums','imported-kuckert-modular-pct-spin-statistics-and-borchers-theorem','imported-loewner-theorem-and-yafaev-hankel-sign-criterion','imported-mehler-formula-hermite-rank-and-power-law-spectra','imported-theta-function-identities','injection-freshness-is-pair-purity','positive-conformal-energy-gives-positive-null-translations','positive-energy-selects-rule-2-sign','plane-grading-records-residue-sign','window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter','mode-split-of-the-clifford-algebra-and-its-klein-twist-to-the-tensor-product','joint-clifford-clause-is-a-klein-convention-on-the-composite-space','joint-clifford-clause-is-an-instance-of-the-signed-direction-postulates','smallness-monomials-exact-hierarchy-casimir','kerr-ring-count-misses-area-law','wedge-reflections-compose-to-the-two-pi-rotor-so-geometric-modular-conjugations-give-interacting-spin-statistics')
put('mm','imported-jarlskog-commutator-identity','imported-left-right-bidoublet-two-yukawa-couplings','majorana-scale-free-on-pati-salam-route','phase-of-the-quark-mass-determinant-on-the-covariant-completion','residual-s2-decouples-first-family-from-ckm-and-pmns','second-doublet-of-one-family-coupling-gives-no-quark-mixing','series-family-structures-give-no-lopsided-second-stage','stored-fits-are-models-of-not-u','theta23-at-s3-s2-direction','two-loop-running-cannot-fix-majorana-coupling','pati-salam-chain-defects-cannot-source-spectrum')
put('mod','koide-channel-phase-is-no-symmetry-angle','light-cone-koide-is-quarter-turn','light-pair-split-needs-broken-source-stabiliser','majorana-element-is-null-blade-no-frozen-point-condition','majorana-scale-not-carried-by-rung-frame-boost','neutral-singlet-bit-decided-by-gauge-algebra-leaving-u5','operator-join-positive-energy-no-finite-energy-zero-modes','operator-join-seed-has-no-diagonal-matrix-elements','pair-singlet-mass-form-is-floor-plus-face-density','real-structure-breaks-source-stabiliser-to-z2','rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics','self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts','standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split','light-ray-gauge-currents-of-a-generation-do-not-see-its-anomaly-cancellation','car-limit-even-charge','structure-tower-c-norms')
put('gen','imported-modular-conjugation-of-the-chiral-fermi-field-is-the-twisted-reflection','ladder-wording-of-r-on-window-modes-of-the-continuum-i-state','light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages','local-normality-at-the-edge-gives-the-null-ground-state','modular-data-on-a-generator-fix-neither-the-translation-lift-nor-the-sign-of-i','no-exact-ladder-for-r-inside-the-continuum-mode-space','normality-on-the-closed-generator-gives-the-vacuum-folium-not-the-ground-state','null-ordering-of-counted-units-is-zeta-symmetric','null-vacuum-on-a-horizon-generator','null-vacuum-singularity-under-reparametrisation-and-dilation','positive-null-energy-gives-r-premises','premise-window-reading-of-the-atom-ladders','scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels','split-of-q-under-the-edge-premise-and-the-window-reading','stationary-generator-states-and-the-edge-scaling','stationary-horizon-state-is-its-own-edge-scaling-limit','stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states','thermality-of-every-future-half-generator-fixes-the-period-and-the-null-ground-state','univalence-of-killing-stationary-states-of-the-generator-modes')
put('genm','microlocal-condition-on-a-generator-gives-the-local-null-ground-state','n-plus-null-ground-state','one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants')
put('ker','imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport','imported-one-loop-integrals-and-pauli-villars-regulators','one-loop-qed-in-the-spacetime-algebra','one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field','restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel','triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation','two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient')
put('m0','interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-number','locality-of-the-attached-free-fields-fixes-their-statistics','massless-frequency-sign-relative-to-i4-is-not-the-chirality','one-loop-running-coefficients-from-spacetime-algebra-spin-traces','weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian')
put('sc','kasner-approach-coupled-modes-reach-measured-tilt-only-by-a-fitted-curvature-coupling','kasner-approach-gives-horizon-exit-and-index-three','kasner-exit-needs-a-contracting-metric-stage-and-a-wall-matching','kasner-hidden-scale-coupled-scalars-stay-blue','sudden-descent-feature-not-tilt','tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point','tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density','imported-nielsen-olesen-string-tension')
put('grav','lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction','linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum','null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators','one-doublet-field-is-pure-gauge-on-the-null-lift-locus-so-two-doublets-need-the-exact-constraint','premise-canonical-pair-on-the-two-null-directions','quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta','rung-field-charged-pair-decouples-from-fermions-under-conjugate-reading','rung-field-coupling-to-its-conjugate-is-the-second-family-matrix','rung-field-d-term-action-and-tree-masses-on-the-lift-locus','rung-field-is-odd-in-the-tower-and-its-modes-carry-no-even-doublet','rung-field-level-needed-off-balance-and-not-right-invariant','rung-field-on-the-lift-locus','rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch','rung-unit-is-frame-boost','source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models')
put('ok','imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields','wall-conjugation-invariance-on-a-radiation-type-descent-floors-the-dirac-deposit-and-selects-none','slot-module-light-ray-arrays-are-weyl-components')
put('none','imported-powers-stormer-takesaki-disjointness','infinite-strings-tail-classes-and-reading-rules-linear-and-not','q-splits-maximum-entropy-affine-weights','quasi-free-deposit-has-white-energy-noise-unless-pure-and-stationary','quasi-free-deposit-is-vacuum-plus-shot-noise','r-loc-independent-sets-matter-coupling','records-of-unbounded-length-on-the-tower-interference-factor-and-limit','residue-common-weight-particle-hole','sparse-fermion-deposit-reaches-the-amplitude-on-a-flat-slice-only-with-super-planckian-quanta','state-selection-r-and-le-against-t05','tower-charge-sector-label-temperature-not')
put('geo','weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation')
A={
'imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex':('entity.md:33 (outside_ga, scalars of the cone-data space of a Dirac field of mass m >= 0)','I_4 as the complex structure of the data space of a massive field; wording restated (field unit: right I sigma_3, I_4 at m = 0); clauses are real norms and real-linear maps, conclusion survives'),
'imported-physical-colour-angle-and-its-shift-under-quark-rephasing':('entity.md:91 (clause (ii), phases e^{+-I_4 alpha/2} on the chiral halves of a massive quark field)','I_4 as a phase on the field values; read with the pseudoscalar it is the charge rotation (computed, unit_hunt (3)); restated as opposite phases of the right unit = one I_4 rotation of the even-form field; imported conclusion survives'),
'massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard':('entity.md:127 and proof-main.tex:1 (unit I of the mode equation called the restriction of I_4, M = m a > 0)','I_4 as the complex structure of the massive mode equation: false for M != 0 (left I_4 anticommutes with the mass part, computed); restated with right I sigma_3, Pauli triple over it checked; every clause and number survives (|beta|^2 = M_1^2/(16 k^4), jump law)'),
'premise-boundary-state-regular-at-the-edge':('entity.md:89 (carrier unit I_4) with clauses (2) and (d) at entity.md:92, 98 (Dirac field, any mass)','I_4 in the definition of gauge invariance of a restricted massive state; DRAFT restatement for Leon (a premise): carrier unit = restricted right I sigma_3; assertion unchanged'),
'r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge':('entity.md:105 (carrier unit I_4) with hypothesis (d) at entity.md:109 (Dirac field of any mass)','I_4 in the definition of gauge invariance of the restricted massive state; restated (carrier unit = restricted right I sigma_3; left I_4 is -+ it on the two chirality halves, checked); clauses (i) to (iv) use only a unit commuting with translations and boost: survive'),
}
pat=re.compile(r'I_\{?4\}?|gauge-invariant quasi-free')
def loc(i):
    for fn in ('entity.md','proof-main.tex'):
        p=f'{LAB}/store/claims/{i}/{fn}'
        if not os.path.exists(p): continue
        lines=open(p).read().split('\n')
        body=0
        if fn=='entity.md':
            for n,l in enumerate(lines,1):
                if l.startswith('## formal'): body=n; break
        hits=[n for n,l in enumerate(lines,1) if n>body and pat.search(l)]
        if hits: return f'{fn}:{hits[0]}' + (f' (+{len(hits)-1} lines)' if len(hits)>1 else '')
    for n,l in enumerate(open(f'{LAB}/store/claims/{i}/entity.md'),1):
        if pat.search(l): return f'entity.md:{n} (front matter only)'
    return '-'
C={'spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard':('entity.md:95 and proof-main.tex:1 (unit: right multiplication by I_4 on spinor values, masses m >= 0); proof-main.tex:9 (blocks cite the two-level system with unit I)','unclear which form: right I_4 on values of the whole algebra equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2 and minus it on the other ideal (computed, unit_hunt (4)); the entity does not say which values it takes. Clauses (i), (ii) are massless or use only a right unit commuting with left multiplications and survive either way; clause (iii) for massive blocks inherits the restated unit of the instantaneous-vacuum theorem. No patch drafted: needs one sentence fixing the ideal (maintainer)')}
rows=[]; cnt={'a':0,'b':0,'c':0}
for i in ids:
    short=i.split('.',1)[1]
    if short in A:
        w,v=A[short]; rows.append(f'| {i} | a | {w} | {v} | work/UB/patches/{i}/ |'); cnt['a']+=1
    elif short in C:
        w,v=C[short]; rows.append(f'| {i} | c | {w} | {v} | - |'); cnt['c']+=1
    else:
        c=K[short]; rows.append(f'| {i} | b | {loc(i)} | {V[c]} | - |'); cnt['b']+=1
assert len(rows)==122
open(f'{LAB}/colony/runs/2026-12-09-promising/work/UB/table.md','w').write('| id | kind | where I_4 acts | verdict | patch |\n|---|---|---|---|---|\n'+'\n'.join(rows)+'\n')
print(cnt)
