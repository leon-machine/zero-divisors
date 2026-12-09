# attack-UB: op.massive-dirac-unit-audit, second half and the adversarial hunt

Status: complete; see "Status: complete" below for results. The sections up to the kill condition were written before computing.

## Candidate list and split
`work/candidates.txt` (243 ids, sorted with LC_ALL=C) was written by UB from the record's grep over every
claim's entity.md and proof-main.tex: e^{I_4 theta} (also alpha, phi, varphi, chi), span{1, I_4},
"gauge-invariant quasi-free", and I_4 within 80 characters of mass / massive / Dirac on one line. The record's
24 named entities are all in it. UA: lines 1 to 121. UB: lines 122 to 243 (122 ids, from
synthesis.imported-gerard-stoskopf-... onward).

## Routes (written before computing)
1. The record's own: read each claim where I_4 stands; kind (a) only if I_4 multiplies the values of a Dirac
   field with m > 0 as its phase, its complex structure or in the definition of gauge invariance.
2. From another subject (QED loops): the conventions already separate "the unit as a coefficient in front"
   from left multiplication; a result whose I_4 only multiplies numbers of kernels is unaffected whatever
   the field. Use this as the test for kind (b).
3. Own, adversarial: a conclusion can only FAIL if it uses a property on which left I_4 and right I sigma_3
   differ: (i) commutation with the mass term (I_4 anticommutes with e_0 on the right, I sigma_3 commutes),
   (ii) commutation with left boosts / null projectors (both commute with even left factors; I_4 anticommutes
   with odd left factors), (iii) the sign of the frequency (positive-frequency subspace defined with which
   unit), (iv) the count of real dimensions of an eigenspace. Hunt stored conclusions resting on (i), (iii)
   or (iv) with m > 0 and recompute them exactly in GA.py.
Choice: 1 for the table, 3 for the hunt.

Kill condition (U1, pre-registered): a restatement changes a stored number or verdict. Then the corrected
result is filed and flagged. Converse kill for the hunt: if for every high-risk result the unit enters only
through numbers of mass matrices, the slot module, kernels or m = 0, no counter-example exists in that set
and nothing is filed.

## Status: complete (9 December 2026)

## What was established
All of it is transport-absent (unit bookkeeping in Cl(1,3)); labels as given.

1. (computed, exact, `work/UB/unit_hunt.py`, 33 assertions, all pass) In Cl(1,3), on even values:
   - L_{I_4} = -Gamma R_{I sigma_3}, Gamma psi = I_4 psi I sigma_3 (the stored massless relation, here on all
     even values); on the range of the null projector (1 - g3 g0)/2 each chirality half has real dimension 2,
     left I_4 = -right I sigma_3 on Gamma = +1 and +right I sigma_3 on Gamma = -1 (the record's review remark).
   - Mode operator of the even form, phi' = (M A0 + B_k) phi: right I sigma_3 commutes with both parts; left I_4
     anticommutes with the mass part A0. Over the right unit, (g0 . g0, -g0 kappa ., their product over the
     unit) is a Pauli triple; with left I_4 in place of the unit the third member commutes with the mass part.
   - Opposite I_4 phases on the two chirality halves are ONE right-unit phase (the charge rotation); opposite
     right-unit phases on the halves are ONE I_4 phase (the chiral rotation). g0 e^{I_4 b} = e^{-I_4 b} g0: the
     phase of a mass term in the even form is an I_4 phase, as the record says.
   - Bispinor form: Psi = psi (1 + g0) P, P = (1 + s3)/2, is injective on even psi, sends psi I sigma_3 to
     Psi I_4, psi g0 to Psi, and I_4 psi I sigma_3 to I_4 Psi I_4. On the whole left ideal Cl(1,3) P right I_4
     equals right I sigma_3; on Cl(1,3)(1 - P) it is minus it. So the conventions' "right unit x -> x I_4 on a
     massive Dirac line" IS Hestenes' unit on that ideal. The conventions sentence "They are not identified"
     can be sharpened (decision 3).
   - A rest solution with spin transverse to the generator (psi0 = 1 + I sigma_2) has a class with both
     chirality parts; its line over the right unit is not stable under left I_4 (rank 4). With spin along the
     generator the class is one chirality and the two units give the same line.
2. (argued, standard) The null vacuum on a generator is the ground state of the translations, a property that
   names no unit; for every fibre unit c commuting with the translations its kernel is
   (c/2 pi)(u - v + c 0)^{-1} x id_K with the field read as c-linear (switching c to -c on a subspace exchanges
   a and a* there and the symbol chi_(-inf,0)(P_c) is carried to itself). Hence every stored generator-carrier
   theorem holds with the restricted right unit in place of I_4; only the CLASS "gauge-invariant" differs.
3. Kill condition U1 did NOT fire: no restatement changes a stored number or verdict.

## The adversarial hunt (whole list): no stored conclusion fails with the right unit
Tested, with what decides each:
- Masses and mixing (series-family-structures, theta23, residual-s2, complex-neutrino-stages,
  circulant-charged-leptons, pair-singlet-mass-form, phase-of-the-quark-mass-determinant; also the Jarlskog,
  bidoublet, Majorana-scale and stored-fits results): I_4 multiplies entries of family and mass matrices, their
  eigenvector phases, or the slot module. In the even form the phase of a mass term IS an I_4 phase (computed),
  and the store reads one generation as left-handed Weyl fields in V_+, so one sign convention covers all
  fields; J changes sign under a global conjugation only, and no stored result fixes an absolute sign of J
  (grep). Conclusions unchanged.
- Matter flag (flag-conjugate-antilinear-on-one-chirality): I_4 on family-matrix scalars and the slot module
  only (as the record says). field-theory.mass v5 and field-theory.second-quantisation v6 (first half) already
  state that I_4 is not the massive law's complex structure and that with I_4 one chirality is conjugated:
  consistent with the decision, nothing fails.
- Descent spectrum (kasner-approach x2, weight-zero-scalars, kasner-exit, kasner-hidden-scale, sudden-descent,
  tree-level-curvature-couplings): scalar mode functions and Wronskians, or I_4 as a geometric element. Unchanged.
- The Dirac deposit chain: massive-dirac-instantaneous-vacuum called the unit of the two-level system "the
  restriction of I_4 to the even subalgebra". That identification is FALSE for M != 0 (left I_4 anticommutes with
  the mass part; exact). The conclusions use only a central unit of square -1 and the Pauli triple exists over
  the right unit (exact), so M_1^2/(16 k^4), the sigma_2 gap, the jump law and the verdict "not Hadamard" all
  stand. wall-conjugation (v1) already writes the mode operator with right I sigma_3. This is a wrong
  identification with a surviving conclusion, not a counter-example.
- The horizon chain (second half): the carrier is given the unit I_4 while hypothesis (d) of the eternal-hole
  theorem and of Premise (H_E) feeds it restricted states of a Dirac field "of any mass". A state invariant
  under right-unit phases need not be invariant under left-I_4 phases on the classes once it correlates the two
  chirality halves, which a massive one-particle excitation does (exact, item (5)). No stored clause asserts
  the contrary in words; the stored theorems are true for the class they name, and hold verbatim with the
  restricted right unit. Restatement, not a counter-example. The vacuum itself is unaffected: the mass term is
  killed between two null projectors (k m k = 0), so the leading kernel is chirality-diagonal.
- The colour-angle Fact, clause (ii): "opposite phases e^{+-I_4 alpha/2} on the chiral halves" read with the
  pseudoscalar on the even-form field is the charge rotation, a symmetry (exact, item (3)). Wording only; the
  imported conclusion (the shift of theta) is unchanged.
Verdict: the success clause is met, if at all, in its first form (restatements), not by a counter-example.
Nothing filed in store/claims/ by UB. The relation of attack item 2 is UA's
(work/UA/synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, seen as a draft
midway); UB's computations (1), (4), (5) agree with it and add the ideal identity (4), offered to UA / the
maintainer as a clause rather than as a second entity.

## Table (second half, lines 122 to 243 of work/candidates.txt; 122 ids)
Counts after the fix round: (a) 6, (b) 116, (c) 0 (before it: 5, 116, 1; the spin-product row moved from (c) to
(a) on the referee's reading of the criterion). Line 122 (the Gerard-Stoskopf Fact) is in both halves, so the two
tables together have 244 rows for 243 distinct ids; both read it as compliant. The nine entities filed in this
run after the grep were read by the bridge-hunter: no further (a). Paths are relative to the claim's folder; "+n lines" counts further lines with I_4 or
"gauge-invariant quasi-free". Patch paths are relative to colony/runs/2026-12-09-promising/.

| id | kind | where I_4 acts | verdict | patch |
|---|---|---|---|---|
| synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields | b | entity.md:60 (+1 lines) | already states the right unit I sigma_3 for the massive field; compliant | - |
| synthesis.imported-haar-moments-of-random-pure-state | b | entity.md:71 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport | b | entity.md:158 (+1 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex | a | entity.md:33 (outside_ga, scalars of the cone-data space of a Dirac field of mass m >= 0) | I_4 as the complex structure of the data space of a massive field; wording restated (field unit: right I sigma_3, I_4 at m = 0); clauses are real norms and real-linear maps, conclusion survives | work/UB/patches/synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex/ |
| synthesis.imported-hurwitz-zeta-values-and-dirichlet-l-functions-as-hurwitz-sums | b | entity.md:47 (+1 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.imported-jarlskog-commutator-identity | b | entity.md:63 (+3 lines) | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.imported-kuckert-modular-pct-spin-statistics-and-borchers-theorem | b | entity.md:80 (+3 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.imported-left-right-bidoublet-two-yukawa-couplings | b | entity.md:80 (+3 lines) | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.imported-loewner-theorem-and-yafaev-hankel-sign-criterion | b | entity.md:67 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.imported-mehler-formula-hermite-rank-and-power-law-spectra | b | entity.md:85 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.imported-modular-conjugation-of-the-chiral-fermi-field-is-the-twisted-reflection | b | entity.md:72 (+2 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.imported-nielsen-olesen-string-tension | b | entity.md:55 | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.imported-one-loop-integrals-and-pauli-villars-regulators | b | entity.md:77 (+3 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing | a | entity.md:91 (clause (ii), phases e^{+-I_4 alpha/2} on the chiral halves of a massive quark field) | I_4 as a phase on the field values; read with the pseudoscalar it is the charge rotation (computed, unit_hunt (3)); restated as opposite phases of the right unit = one I_4 rotation of the even-form field; imported conclusion survives | work/UB/patches/synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing/ |
| synthesis.imported-powers-stormer-takesaki-disjointness | b | entity.md:82 (+2 lines) | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.imported-theta-function-identities | b | entity.md:71 (+3 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not | b | proof-main.tex:5 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.injection-freshness-is-pair-purity | b | entity.md:72 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-number | b | entity.md:125 (+1 lines) | massless field only (m = 0); unchanged | - |
| synthesis.joint-clifford-clause-is-a-klein-convention-on-the-composite-space | b | entity.md:61 (+2 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.joint-clifford-clause-is-an-instance-of-the-signed-direction-postulates | b | proof-main.tex:5 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.kasner-approach-coupled-modes-reach-measured-tilt-only-by-a-fitted-curvature-coupling | b | proof-main.tex:11 | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.kasner-approach-gives-horizon-exit-and-index-three | b | proof-main.tex:1 (+1 lines) | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.kasner-exit-needs-a-contracting-metric-stage-and-a-wall-matching | b | proof-main.tex:13 | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.kasner-hidden-scale-coupled-scalars-stay-blue | b | proof-main.tex:3 (+1 lines) | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.kerr-ring-count-misses-area-law | b | entity.md:121 (+1 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.koide-channel-phase-is-no-symmetry-angle | b | proof-main.tex:11 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state | b | entity.md:94 (+5 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction | b | entity.md:138 (+2 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.light-cone-koide-is-quarter-turn | b | entity.md:59 (+6 lines) | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.light-pair-split-needs-broken-source-stabiliser | b | entity.md:68 (+1 lines) | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages | b | entity.md:92 (+3 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.light-ray-gauge-currents-of-a-generation-do-not-see-its-anomaly-cancellation | b | entity.md:94 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum | b | entity.md:123 (+3 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.local-normality-at-the-edge-gives-the-null-ground-state | b | entity.md:125 (+4 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.locality-of-the-attached-free-fields-fixes-their-statistics | b | entity.md:99 | massless field only (m = 0); unchanged | - |
| synthesis.majorana-element-is-null-blade-no-frozen-point-condition | b | entity.md:83 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.majorana-scale-free-on-pati-salam-route | b | entity.md:99 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.majorana-scale-not-carried-by-rung-frame-boost | b | proof-main.tex:3 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard | a | entity.md:127 and proof-main.tex:1 (unit I of the mode equation called the restriction of I_4, M = m a > 0) | I_4 as the complex structure of the massive mode equation: false for M != 0 (left I_4 anticommutes with the mass part, computed); restated with right I sigma_3, Pauli triple over it checked; every clause and number survives (|beta|^2 = M_1^2/(16 k^4), jump law) | work/UB/patches/synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard/ |
| synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality | b | entity.md:70 (+7 lines) | massless field only (m = 0); unchanged | - |
| synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state | b | entity.md:142 (+2 lines) | unit of the generator carrier and kernel W_0; the restriction of massive bulk states is only cited from (HS) / the flat restriction theorem (first half): follows their restatement, no change here | - |
| synthesis.mode-split-of-the-clifford-algebra-and-its-klein-twist-to-the-tensor-product | b | entity.md:101 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.modular-data-on-a-generator-fix-neither-the-translation-lift-nor-the-sign-of-i | b | entity.md:120 (+7 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.n-plus-null-ground-state | b | entity.md:113 (+7 lines) | unit of the generator carrier and kernel W_0; the restriction of massive bulk states is only cited from (HS) / the flat restriction theorem (first half): follows their restatement, no change here | - |
| synthesis.neutral-singlet-bit-decided-by-gauge-algebra-leaving-u5 | b | entity.md:100 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space | b | entity.md:100 (+3 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.normality-on-the-closed-generator-gives-the-vacuum-folium-not-the-ground-state | b | entity.md:121 (+2 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.null-ordering-of-counted-units-is-zeta-symmetric | b | proof-main.tex:3 | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators | b | entity.md:165 (+4 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.null-vacuum-on-a-horizon-generator | b | entity.md:67 (+4 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation | b | entity.md:57 (+2 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.one-doublet-field-is-pure-gauge-on-the-null-lift-locus-so-two-doublets-need-the-exact-constraint | b | entity.md:86 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.one-loop-qed-in-the-spacetime-algebra | b | entity.md:120 (+7 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces | b | entity.md:103 (+2 lines) | massless field only (m = 0); unchanged | - |
| synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field | b | entity.md:140 (+2 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants | b | entity.md:162 (+2 lines) | right unit as a coefficient on loop numerators; I_4 and q I_4 are left multiplications (pseudoscalar differences), the Fourier rule d -> I_4 q on components; the Hadamard sentence is a citation only; unchanged | - |
| synthesis.operator-join-positive-energy-no-finite-energy-zero-modes | b | entity.md:90 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.operator-join-seed-has-no-diagonal-matrix-elements | b | proof-main.tex:7 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.pair-singlet-mass-form-is-floor-plus-face-density | b | entity.md:88 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.pati-salam-chain-defects-cannot-source-spectrum | b | entity.md:92 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.phase-of-the-quark-mass-determinant-on-the-covariant-completion | b | entity.md:72 (+3 lines) | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.plane-grading-records-residue-sign | b | entity.md:84 (+2 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.positive-conformal-energy-gives-positive-null-translations | b | entity.md:97 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.positive-energy-selects-rule-2-sign | b | entity.md:67 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.positive-null-energy-gives-r-premises | b | entity.md:166 (+4 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.premise-boundary-state-regular-at-the-edge | a | entity.md:89 (carrier unit I_4) with clauses (2) and (d) at entity.md:92, 98 (Dirac field, any mass) | I_4 in the definition of gauge invariance of a restricted massive state; DRAFT restatement for Leon (a premise): carrier unit = restricted right I sigma_3; assertion unchanged | work/UB/patches/synthesis.premise-boundary-state-regular-at-the-edge/ |
| synthesis.premise-canonical-pair-on-the-two-null-directions | b | entity.md:68 (+2 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.premise-window-reading-of-the-atom-ladders | b | entity.md:51 (+5 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.q-splits-maximum-entropy-affine-weights | b | entity.md:109 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta | b | entity.md:115 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.quasi-free-deposit-has-white-energy-noise-unless-pure-and-stationary | b | entity.md:87 (+1 lines) | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.quasi-free-deposit-is-vacuum-plus-shot-noise | b | entity.md:142 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.r-loc-independent-sets-matter-coupling | b | entity.md:98 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge | a | entity.md:105 (carrier unit I_4) with hypothesis (d) at entity.md:109 (Dirac field of any mass) | I_4 in the definition of gauge invariance of the restricted massive state; restated (carrier unit = restricted right I sigma_3; left I_4 is -+ it on the two chirality halves, checked); clauses (i) to (iv) use only a unit commuting with translations and boost: survive | work/UB/patches/synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge/ |
| synthesis.real-structure-breaks-source-stabiliser-to-z2 | b | entity.md:91 (+6 lines) | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit | b | entity.md:96 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.residual-s2-decouples-first-family-from-ckm-and-pmns | b | proof-main.tex:3 (+1 lines) | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.residue-common-weight-particle-hole | b | entity.md:77 (+1 lines) | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel | b | entity.md:143 (+3 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics | b | entity.md:88 (+1 lines) | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.rung-field-charged-pair-decouples-from-fermions-under-conjugate-reading | b | proof-main.tex:1 (+2 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-coupling-to-its-conjugate-is-the-second-family-matrix | b | entity.md:122 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus | b | entity.md:104 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-is-odd-in-the-tower-and-its-modes-carry-no-even-doublet | b | entity.md:85 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-level-needed-off-balance-and-not-right-invariant | b | entity.md:99 (+1 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-on-the-lift-locus | b | entity.md:84 | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch | b | entity.md:136 (+4 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.rung-unit-is-frame-boost | b | entity.md:54 (+1 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels | b | entity.md:104 (+4 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.second-doublet-of-one-family-coupling-gives-no-quark-mixing | b | proof-main.tex:1 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts | b | entity.md:112 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.series-family-structures-give-no-lopsided-second-stage | b | entity.md:80 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.slot-module-light-ray-arrays-are-weyl-components | b | entity.md:102 | already states the right unit I sigma_3 for the massive field; compliant | - |
| synthesis.smallness-monomials-exact-hierarchy-casimir | b | entity.md:58 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models | b | entity.md:148 (+1 lines) | numbers of gauge, rung or gravitational modes (no Dirac field values); unchanged | - |
| synthesis.sparse-fermion-deposit-reaches-the-amplitude-on-a-flat-slice-only-with-super-planckian-quanta | b | entity.md:76 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard | a | entity.md:95 and proof-main.tex:1 (right unit psi -> psi I_4 on spinor values, masses m >= 0, ideal not named; "gauge-invariant" undefined for m > 0) | restated in the fix round (referee: kind (a) by the criterion "I_4 in the definition of gauge invariance"): one sentence fixes the values to the ideal Cl(1,3)(1 + e_3 e_0)/2, where the right unit I_4 is right I sigma_3 on the even form; no clause changes | work/UB/patches/synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard/ |
| synthesis.split-of-q-under-the-edge-premise-and-the-window-reading | b | entity.md:91 (+6 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split | b | proof-main.tex:7 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| synthesis.state-selection-r-and-le-against-t05 | b | proof-main.tex:5 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.stationary-generator-states-and-the-edge-scaling | b | entity.md:66 (+5 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit | b | entity.md:116 (+5 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states | b | entity.md:85 (+3 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.stored-fits-are-models-of-not-u | b | entity.md:63 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.sudden-descent-feature-not-tilt | b | entity.md:69 (+1 lines) | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.thermality-of-every-future-half-generator-fixes-the-period-and-the-null-ground-state | b | entity.md:95 (+1 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.theta23-at-s3-s2-direction | b | proof-main.tex:5 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.tower-charge-sector-label-temperature-not | b | proof-main.tex:7 | "gauge-invariant quasi-free" on abstract fermion modes only; I_4 does not act on any massive field value | - |
| synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point | b | entity.md:119 | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density | b | entity.md:82 (+4 lines) | numbers of scalar-field modes or of scalar mode functions; unchanged | - |
| synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation | b | entity.md:104 (+7 lines) | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient | b | entity.md:131 | right unit as a coefficient on non-even bispinor values or loop numerators (the conventions rule, left unchanged by the decision; equals right I sigma_3 on the ideal Cl(1,3)(1+s3)/2); unchanged | - |
| synthesis.two-loop-running-cannot-fix-majorana-coupling | b | proof-main.tex:1 | entries and phases of mass or family matrices (the phase of a mass term is an I_4 phase in the even form); unchanged | - |
| synthesis.univalence-of-killing-stationary-states-of-the-generator-modes | b | entity.md:102 (+1 lines) | unit of the abstract generator carrier (continuum mode space, U1) and its kernels; holds for any unit commuting with the translations; unchanged | - |
| synthesis.wall-conjugation-invariance-on-a-radiation-type-descent-floors-the-dirac-deposit-and-selects-none | b | entity.md:103 | already states the right unit I sigma_3 for the massive field; compliant | - |
| synthesis.wedge-reflections-compose-to-the-two-pi-rotor-so-geometric-modular-conjugations-give-interacting-spin-statistics | b | entity.md:112 (+4 lines) | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| synthesis.weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation | b | entity.md:142 (+1 lines) | I_4 as a geometric element (pseudoscalar, duality), not as a unit of a massive field | - |
| synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian | b | entity.md:135 (+2 lines) | massless field only (m = 0); unchanged | - |
| synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter | b | entity.md:115 | numbers of an abstract Hilbert space or of scalar complex analysis; no Dirac field values | - |
| tower.car-limit-even-charge | b | entity.md:73 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |
| tower.structure-tower-c-norms | b | entity.md:125 | complex structure of the slot or Fock module on the tower floors, a separate factor; unchanged | - |

Patches (full folders, every stored file kept, version + 1, credit and amendments added, extraction note
`unit_audit_2026_12_09`); changed checks run with colony/runcheck.py under flock /tmp/gate-1.lock, all PASS:
- work/UB/patches/synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard/ (5 -> 6;
  formal, proof Setting, new check_sector_unit_is_the_right_unit_of_the_even_form, coverage.yaml entry)
- work/UB/patches/synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge/
  (1 -> 2; formal parenthesis, proof paragraph "The unit", new check_carrier_unit_of_a_massive_field_is_the_right_unit)
- work/UB/patches/synthesis.premise-boundary-state-regular-at-the-edge/ (3 -> 4; DRAFT, a premise: Leon decides)
- work/UB/patches/synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing/ (1 -> 2; clause (ii))
- work/UB/patches/synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex/
  (2 -> 3; the outside_ga sentence)
Not run on the patches: tp.lint, checkone, mutants, check4 (they are not in the store; the maintainer applies
and gates them). Scripts that built them: work/UB/patch1.py, patch234.py, patch5.py, patchlib.py.

## Unexpected links
- The conventions' right unit x -> x I_4 for a massive Dirac line and Hestenes' right I sigma_3 are the same map
  on the left ideal Cl(1,3)(1 + s3)/2 through Psi = psi (1 + g0)(1 + s3)/2, and opposite on the complementary
  ideal. This explains why the loop results and the parametrix results (R_{I_4} on bispinor kernels) need no
  change, and why field-theory.second-quantisation (iv) finds one chirality conjugated under I_4.
- Bridge to cluster H: the one-particle complex structure of a Dirac Hadamard state on the eternal hole (HA, HB)
  is this unit question when m > 0. Any new H entity that puts a stationary Hadamard Dirac state on the carrier
  should name the carrier's unit as the restricted right unit, or restrict to m = 0.
- "Gauge-invariant" on the carrier and chirality: even at m = 0 a state invariant under right-unit phases that
  correlates the two chiralities is not invariant under I_4 phases; at m = 0 the two are different, equally
  legitimate, classes. The stored carrier theorems quantify over the class of their stated unit.

## Proposed text for the open-problem record (op.massive-dirac-unit-audit, to append under `known`)
(9 December 2026, the second half of the widened list sorted.) The record's grep, with "gauge-invariant
quasi-free" and $I_{4}$ near mass, massive or Dirac added, finds 243 claims. Of the second half (122, from the
G\'erard-Stoskopf Fact on), 116 use $I_{4}$ only on numbers of mass and family matrices, on the slot module, on
scalar or gauge modes, on kernels and regularising shifts, on the abstract generator carrier or at $m = 0$, and
are unaffected; five read a massive field's values with $I_{4}$ and are restated, with every conclusion
unchanged: the unit of the two-level mode equation of
\claimref{synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard} (it is right
multiplication by $I\sigma_{3}$; left $I_{4}$ anticommutes with the mass part), the carrier's unit under
hypothesis (d) of \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}
and of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge}, the axial rotation in clause (ii)
of \claimref{synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing}, and the scalars of the
cone-data space in \claimref{synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex};
one is unclear
(\claimref{synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard},
which does not say on which ideal its right unit acts). The named results on masses and mixing, the matter flag
and the descent spectrum were recomputed for the question: none changes, and no stored conclusion was found to
fail with the right unit. On the left ideal $\Cl(1,3)\tfrac12(1 + \sigma_{3})$ the conventions' right unit
$x \mapsto xI_{4}$ of a massive Dirac line equals right multiplication by $I\sigma_{3}$, through
$\Psi = \psi(1 + \gamma_{0})\tfrac12(1 + \sigma_{3})$ (computed).

## What the maintainer would change, exactly
1. Apply the five patches above (the premise one only after decision 1); run lint, checkone and check4 on the two
   with changed checks.
2. In the two patched entities that cite the scratch script as evidence (the two imported Facts), repoint the
   amendments' evidence to UA's null-projector entity once it is accepted, if it carries the same identities.
3. spin-product-state: add one sentence fixing the values to the ideal Cl(1,3)(1 + s3)/2 (or to the even form
   with right I sigma_3); no clause changes.
4. store/conventions.md, "Where the unit stands": after "They are not identified; the store relates them only on
   massless modes", add the ideal identity (decision 3).
5. Repin dependants of the patched entities after checking content (the instantaneous-vacuum theorem is used by
   the wall-conjugation, spin-product and deposit results; none uses the replaced phrase).
6. op.massive-dirac-unit-audit: append the text above; together with UA's half decide whether the record closes.

## Decisions for Leon
1. Premise (H_E) (synthesis.premise-boundary-state-regular-at-the-edge): adopt the drafted parenthesis naming
   the carrier's unit as the restricted right I sigma_3 when the carrier is the restriction of a massive Dirac
   field. Recommendation: adopt; what the premise asserts is unchanged.
2. Whether (N_+) (synthesis.n-plus-null-ground-state, a premise) should carry the same sentence. It only cites
   the restriction of massive states through (HS); recommendation: a dated scope note, after UA's restatement of
   (HS), no version change of the assertion.
3. Conventions: record that on the ideal Cl(1,3)(1 + s3)/2 the right unit x -> x I_4 of a massive Dirac line is
   Hestenes' unit (through Psi = psi (1 + g0)(1 + s3)/2), in place of "They are not identified".
   Recommendation: yes; it is an exact identity and removes most of the audit's doubt about bispinor kernels.
4. Two imported Facts are patched in wording (colour angle, Haefner-Nicolas). Patching imports is the
   maintainer's; recommendation: accept both, no imported statement changes.
5. Whether the ideal identity should be a clause of UA's relation entity or stay in the conventions only.
