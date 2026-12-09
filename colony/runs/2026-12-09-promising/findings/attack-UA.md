# attack-UA: op.massive-dirac-unit-audit, first half (constructive)

Status: COMPLETE (9 December 2026); AMENDED IN THE FIX ROUND (see findings/fixes-UA.md): after review the
counts are (a) 11, (b) 111, (c) 0: the six (c) rows and the eternal-hole theorem are (a), each with a patch under
work/UA/patches/<id>/; the bispinor map of the new entity is psi -> psi (1 + gamma_0)(1 + sigma_3)/2. The table
below is kept as first written. Everything here is transport-absent (unit bookkeeping in Cl(1,3) and on one
generator's CAR algebra).

## Candidate list
colony/runs/2026-12-09-promising/work/candidates.txt was already written by the sibling (243 ids, sorted, LC_ALL=C);
used as is. First half = lines 1 to 122 (angle.* ... synthesis.imported-gerard-stoskopf-...), copied to
work/UA/mine.txt. The sibling starts at line 122, so the Gerard-Stoskopf Fact is in both halves (both read it (b)).
My own rebuild of the record's grep gives 235 ids before the record's named entities are added; the sibling's 243
contains them all.

## Routes (written before computing)
1. The record's own: read every I_4 hit of every candidate and sort into (a)/(b)/(c); restate (a).
2. From another subject (loops): the stored rule "on a massive Dirac line the unit is the right unit, a coefficient
   in front of the product" separates numbers of kernels from the field's values; a kernel coefficient is not the
   field's complex structure. Used as the test of (b).
3. Own: show once that the stored horizon conclusions live on the generator field (the range of the null
   projector), where the mass drops, and that there the two units are related by a fixed involution with ONE null
   vacuum; then every (a) is restated by a uniform substitution and its conclusion survives.
Choice: 1 for the sort, 3 for the restatements, 2 as the test of what counts as (b).

## Kill conditions (registered before computing) and outcome
- U1 (run): a restatement changes a stored number or verdict. NOT fired.
- UA-k1: the relation of the two units on the range of the null projector is not a fixed involution. NOT fired:
  it is the chirality Gamma, for every null direction (computed on five).
- UA-k2: a stored proof uses a spectral projection or antilinearity for I_4 on the massive one-particle space that
  right I sigma_3 does not reproduce. NOT fired in this half: the null vacuum's covariance j(1 - 2 S_j) is the
  Hilbert transform along the generator for either unit (proved); what differs is the class of gauge-invariant
  states, which the restatements now name.

## What was established
1. (proved, computed; FILED) store/claims/synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share
   (status proved, version 1; lint 0/0, checkone 5/5, mutants 0 survivors in all 5 checks, check4 0 errors, each
   under flock /tmp/gate-0.lock). Clauses: (i) on the range of every null projector Gamma = L_{I_4} R_{I sigma_3}
   splits 4 = 2 + 2; left I_4 = right I sigma_3 on Gamma = -1 and minus it on Gamma = +1; (ii) I_4 and Gamma
   carry mass m_0 to -m_0, the two plane-wave solution spaces (4 dimensions each) meet in zero for m_0 > 0, right
   I sigma_3 keeps the mass; (iii) psi -> psi (1 - gamma_0)(1 + sigma_3)/2 carries the even equation
   D psi I sigma_3 = m_0 psi gamma_0 to (R_{I_4} D + m_0) Psi = 0, the operator of the stored bispinor kernels, and
   right I sigma_3 to right I_4: the rule of 1 November and the decision of 4 December are one statement;
   (iv) the null vacuum of a generator is the same state of the real-field algebra for both units, with
   omega(B(f)B(g)) = (f, g) + I_4 (f, H g), H the Hilbert transform along u; (v) a charge-invariant symbol S is
   I_4-invariant iff it commutes with Gamma, and then reads S on one half and 1 - S on the other; otherwise the
   state has pair functions in the I_4 description. A "Consequence" paragraph (argued) says what this means for
   the chain. Premises pinned: massless-frequency-sign@1, canonical-part@1, null-vacuum-on-a-horizon-generator@1.
   The sibling's independent computation (attack-UB, item 1) agrees, with (1 + gamma_0) and the opposite mass sign
   convention in the ideal map.
2. (read, per claim) The sort below: (a) 4, (b) 112, (c) 6.
3. The pattern behind every (a) and (c): the Hadamard chain writes its BULK kernels with the right unit x -> x I_4
   on values that are not even. By clause (iii) that is correct for every mass and is exactly Hestenes' unit on the
   even field. The defect enters only where that unit is identified with left multiplication by I_4 on the even,
   compressed values of the generator field (V_Lambda), or with the single-algebra field's unit, for m_0 > 0, and
   where "gauge-invariant" is left undefined. No stored number, check or verdict depends on it.

## (a): restated, all four with right I sigma_3 (none by restriction to m = 0); every stored conclusion survives
Patches are full copies of the stored folders (every file kept, check.py and coverage.yaml byte-identical, version
+ 1, a credit entry and an amendments entry, an extraction note `unit_audit_2026_12_09` saying which restatement),
under work/UA/patches/<id>/. The three derived ones add the new entity @1 to `uses`; the checks are unchanged, so
runcheck was not rerun on them (the front matter of all four parses as YAML).
- synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes 5 -> 6
- synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface 5 -> 6
- synthesis.hadamard-scaling-limit-premise 8 -> 9 (I_4 reading kept for m_0 = 0)
- synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field 3 -> 4 (imported Fact; only the GA reading
  of the source's unit in a parenthesis changes; no `uses` added)

## (c): six results where the only open point is that "gauge-invariant" is not defined for the massive field
I_4 itself stands only on kernel numbers, logarithms and regularising shifts (or, in the bulk scaling result, as
the right unit on bispinor values, which is correct). No patch drafted; the maintainer's note, the same sentence
for all six (it is the sentence the transport-bound theorem already carries):
  "A gauge-invariant state is one invariant under the charge phase psi -> psi e^{I sigma_3 theta}, right
  multiplication by the unit that commutes with the massive Dirac operator; numbers are written in span{1, I_4} and
  act on the even values of the generator field through that unit. At m_0 = 0 left multiplication by I_4 may be
  used instead; the null vacuum is the same state for both
  (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (i), (iv))."
Conclusions survive for the same reason as in (a).

## Table (lines 1 to 122 of work/candidates.txt), sorted by id
"where" gives the first hits of the record's grep in the statement or proof (entity.md line, proof-main.tex line);
"header note" means the only hits are in the front-matter notes.

| id | kind | where I_4 acts (file and line) | verdict | patch path |
|---|---|---|---|---|
| angle.imported-theorems-deliver-their-hypotheses | b | entity.md:76: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| dark-energy.acoustic-no-go-one-way-grip | b | proof-main.tex:1: scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| dark-energy.imported-s-wave-current-algebra | b | entity.md:72, entity.md:77, proof-main.tex:1: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| families.absolute-scale-clean-negative-result | b | entity.md:80: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| families.bracket-fixed-join | b | entity.md:95, entity.md:98: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| families.chart-computation-sign-twist-bracket-form | b | entity.md:151, entity.md:152, entity.md:162: numbers of mass matrices, family vectors and their phases | no change | - |
| families.imported-dictionary-exact-join | b | entity.md:104, entity.md:109, proof-main.tex:5: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| families.rigidity-pairing-sector-one-event | b | entity.md:91, entity.md:100, entity.md:103: numbers of mass matrices, family vectors and their phases | no change | - |
| families.skeleton-rank-one-plus-ordering-shift | b | proof-main.tex:20: numbers of mass matrices, family vectors and their phases | no change | - |
| families.why-kinematic-attacks-had-fail | b | entity.md:81, entity.md:88, proof-main.tex:1: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| field-theory.composite-scalars-mean-field-level | b | entity.md:79, entity.md:86: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| field-theory.fock-space-maxwell-modes | b | entity.md:81, entity.md:88: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| field-theory.mass | b | entity.md:93, entity.md:96, entity.md:98: already says I_4 is not the massive law's complex structure and that the I_4 phase is axial (entity.md:93-104): the correct reading | no change | - |
| field-theory.second-quantisation | b | entity.md:110: null (massless) modes; (4) already states that with I_4 one chirality enters conjugated and Hestenes' unit quantises the whole Dirac field | no change | - |
| field-theory.where-each-lives | b | entity.md:126, entity.md:129, entity.md:133: centre of Cl+; says a mass term anticommutes with I_4 (entity.md:101): correct reading | no change | - |
| hawking.bose-einstein-occupancy-quantified-window-corrections | b | proof-main.tex:2: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| hawking.gibbs-states-are-kms-conversely-finite | b | entity.md:72, entity.md:79: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| hawking.imported-algebra-boundary-modes-car-algebra | b | entity.md:71: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| hawking.imported-penrose-transform | b | entity.md:47 (header note): complexification of vectors by I_5 of Cl(2,3) (header note); no field values | no change | - |
| hawking.imported-quasi-free-kms-reduces-two | b | entity.md:44, entity.md:47, entity.md:53: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| hawking.imported-quasi-free-states-car-algebra | b | entity.md:55: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| interior.complex-factorisation-location-ring | b | proof-main.tex:1: numbers (Walker-Penrose scalar, exponents) | no change | - |
| interior.complex-scale-inverse-cube-killing-spinor | b | entity.md:94, entity.md:101: numbers (Walker-Penrose scalar, exponents) | no change | - |
| interior.imported-walker-penrose-killing-spinor | b | entity.md:64, entity.md:67: numbers (Walker-Penrose scalar, exponents) | no change | - |
| lepton.imported-automorphism-group-section-hypercharge-generator | b | entity.md:79, proof-main.tex:1: slot module / gauge-group characters over span{1, I_4} | no change | - |
| mass.imported-unitary-representations-de-sitter-group | b | entity.md:82, entity.md:85: scalars of abstract representation spaces and the weights 3/2 + I_4 nu: numbers | no change | - |
| mass.weight-composite | b | entity.md:110, entity.md:113, entity.md:121: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| mass.weight-polynomial-two-series | b | entity.md:103, entity.md:109, entity.md:115: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| neutrino.leptogenesis-suppressed-alignment-reheating-premise-new | b | proof-main.tex:1: numbers of mass matrices, family vectors and their phases | no change | - |
| neutrino.rank-one-seesaw-ordering-sum-double | b | entity.md:142, proof-main.tex:1: numbers of mass matrices, family vectors and their phases | no change | - |
| one-relation.one-datum-not-two-imaginary-unit | b | entity.md:21 (header note): already names the right-acting J = I sigma_3 as the massive law's complex structure and says I_4 = -Gamma R_{I sigma_3} is not identified with it (entity.md:76): the correct reading | no change | - |
| refuted.the-mass-dictionary-coupling-to-the-frozen-point | b | entity.md:69: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| scrambling.consistency-car-construction-i-states-insensitivity | b | proof-main.tex:1: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| scrambling.imported-modes-modular-inventory | b | entity.md:100: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| singularity.euclidean-rotor-where-it-lies | b | entity.md:102, entity.md:105, entity.md:110: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| singularity.kms-uniqueness-factor | b | entity.md:108, entity.md:111: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| singularity.modular-descent | b | proof-main.tex:5: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| singularity.modular-theory-matrix-factor-proved-outright | b | entity.md:86, entity.md:93: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| singularity.q-joint-quasi-freeness-s-wave | b | entity.md:105, entity.md:122: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| singularity.r-regularity-fixed-locus | b | entity.md:148, entity.md:152, entity.md:155: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| singularity.two-kms-functionals-sign | b | entity.md:54 (header note): scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| standard-model.bidoublet-complex | b | proof-main.tex:1: slot module / gauge-group characters over span{1, I_4} | no change | - |
| standard-model.global-form-quotient-determined | b | entity.md:83, proof-main.tex:5: slot module / gauge-group characters over span{1, I_4} | no change | - |
| standard-model.imported-frozen-point-dictionary | b | entity.md:122, entity.md:131, proof-main.tex:7: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| standard-model.raw-representation-content-state-space | b | entity.md:82, proof-main.tex:1: slot module / gauge-group characters over span{1, I_4} | no change | - |
| std-algebra.complex-clifford-algebra | b | entity.md:90: abstract complex field of standard algebra (U1) | no change | - |
| std-algebra.complex-numbers | b | entity.md:69, proof-main.tex:1: abstract complex field of standard algebra (U1) | no change | - |
| std-algebra.complexification | b | entity.md:72: abstract complex field of standard algebra (U1) | no change | - |
| std-algebra.pauli-algebra | b | entity.md:87, entity.md:90, entity.md:96: abstract complex field of standard algebra (U1) | no change | - |
| std-algebra.square-roots-of-minus-one | b | entity.md:71, entity.md:77, proof-main.tex:1: abstract complex field of standard algebra (U1) | no change | - |
| synthesis.antiperiodic-array-against-the-light-ray-continuum-at-window-length-r | b | entity.md:97, proof-main.tex:1: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.attachment-conformal-energy-is-generated-by-z | b | proof-main.tex:11: gauge-invariant quasi-free states on the light rays of a null plane (generator carrier, U1); no bulk massive field values | no change | - |
| synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations | b | proof-main.tex:5: contour variable of a wave trace: numbers | no change | - |
| synthesis.boost-evolution-on-generators-is-one-unitary-group | b | entity.md:120, entity.md:121, proof-main.tex:7: generator field of the single-algebra (even, chiral, massless) field; m_0 there is a vector component. Applied to a massive field's generators, left e^{-I_4 theta/2} of (iv) is a helicity phase, not the unit (see Unexpected links) | no change | - |
| synthesis.boundary-mode-premises-finite-models | b | entity.md:91, entity.md:96, proof-main.tex:3: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes | a | proof-main.tex:9 ("on the compressed, even kernels below it is the same as the left unit"); entity.md:116-120 (W_0 x id_K on K = L2 x V_Lambda, gauge invariance undefined), m_0 >= 0 | restated with right I sigma_3 (not m = 0); conclusion survives | work/UA/patches/synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes/ |
| synthesis.cabibbo-from-one-type-quark-stages-selects-near-quarter-turn-phase | b | proof-main.tex:3: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.canonical-part-of-a-spinor-on-a-null-plane | b | entity.md:73, proof-main.tex:13, proof-main.tex:15: (iii) holds for either unit; the massive equation is written with I_4 sigma_3 = I sigma_3 (proof-main.tex:15) | no change | - |
| synthesis.channel-phase-invisible-to-axially-covariant-completions | b | entity.md:68, entity.md:70, entity.md:77: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.character-sums-over-the-twist-fibres-of-an-array-are-dirichlet-l-values | b | entity.md:67: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms | b | entity.md:97, proof-main.tex:1: right unit as coefficient, left I_4 as chirality: numbers of amplitudes | no change | - |
| synthesis.circulant-charged-leptons-excluded-with-real-neutrino-sectors | b | entity.md:69, proof-main.tex:5: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.clausius-is-window-first-law-plus-boost-charge-conservation | b | entity.md:104, entity.md:115: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.coherent-face-vector-real-slices | b | entity.md:54, entity.md:56, entity.md:61: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets | c | field equations written with I sigma_3 (entity.md:116, 122); I_4 only on numbers of the cited theorem (proof-main.tex:1); (Had) "gauge-invariant" (entity.md:120) not defined | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field | b | entity.md:104, entity.md:126, proof-main.tex:26: already defines gauge invariance by psi -> psi e^{I sigma_3 theta} (entity.md:104, proof-main.tex:34) | no change | - |
| synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature | b | entity.md:115, proof-main.tex:5: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet | b | entity.md:202, entity.md:203: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.colour-angle-registered-free-input | b | entity.md:59: the I_4 phase of det M_u det M_d: a number of mass matrices (the correct reading of I_4 for m > 0) | no change | - |
| synthesis.colour-angle-term-under-the-stored-maps-and-no-colour-anomalous-phase-of-the-rung-coupling | b | entity.md:103, entity.md:121, proof-main.tex:1: I_4 phases of the slot coefficients alpha, beta (scalar sector) and of hypercharge: slot module numbers; the axial phase moving a mass phase is the correct reading | no change | - |
| synthesis.complex-neutrino-stages-keep-the-solar-sum-rule | b | proof-main.tex:5, proof-main.tex:13: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.counted-unit-energy-at-half-offset | b | entity.md:93, proof-main.tex:3, proof-main.tex:11: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.covariant-rung-coupling-gives-the-normal-pair-tree-level-b-meson-mixing-that-excludes-the-transmutation-branch | b | proof-main.tex:1: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.crossing-transport-tipler-threshold-sharp | b | entity.md:106, proof-main.tex:7: numbers (Walker-Penrose scalar, exponents) | no change | - |
| synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon | b | entity.md:128, entity.md:136, proof-main.tex:1: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.de-sitter-entropy-pi-n-squared | b | proof-main.tex:1: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| synthesis.deposit-over-the-conformal-vacuum-is-hadamard-exactly-when-every-occupation-moment-is-finite | b | entity.md:118, proof-main.tex:3: massless Dirac field only (stated, entity.md:112): m = 0 | no change | - |
| synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit | b | proof-main.tex:39: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface | a | proof-main.tex:1 ("spinors are even multivectors ... the unit I_4 ... act on the right"), entity.md:155, m_0 >= 0 | restated with right I sigma_3; conclusion survives | work/UA/patches/synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface/ |
| synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car | c | I_4 on kernel numbers and regulator shifts only (entity.md:136, proof-main.tex:21); "gauge-invariant" (entity.md:129, 133) not defined for m_0 > 0 | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-unitarity | b | entity.md:107, proof-main.tex:7: unit as coefficient in front of the product on massive lines (rule of 1 November): numbers of amplitudes | no change | - |
| synthesis.even-slots-need-a-spectator-generator | b | entity.md:56: slot module / gauge-group characters over span{1, I_4} | no change | - |
| synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy | b | entity.md:116, proof-main.tex:1, proof-main.tex:11: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.eviction-deficit-against-page-deficit | b | entity.md:97: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.eviction-keeps-one-of-catalan-many-replica-saddles | b | entity.md:116: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.eviction-keeps-one-replica-saddle | b | entity.md:125: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.exact-quarter-turn-texture-of-the-quark-stages | b | entity.md:51, entity.md:72: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.face-mass-form-unit-plus-gram | b | entity.md:51, proof-main.tex:1: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.faces-of-one-slot-space-are-not-three-generations-under-one-gauge-group | b | entity.md:70, entity.md:73, entity.md:78: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces | c | I_4 on W_0, logarithms and shifts (entity.md:168, 181; proof-main.tex:1, 22-24); "gauge-invariant" (entity.md:168, 179) not defined for m_0 >= 0 | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.finite-range-descent-deposit-cannot-seed-cmb | b | entity.md:89: scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints | b | entity.md:115, entity.md:119, entity.md:128: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.five-dimensional-tower-kaluza-klein-channels-steepen-burst | b | proof-main.tex:1: right unit as coefficient of the fifth-direction mode e^{I_4 mu y} (proof-main.tex:1, 3); counting of levels does not use it; for a Dirac field in the even form read e^{I sigma_3 mu y} | no change | - |
| synthesis.flag-conjugate-antilinear-on-one-chirality-and-conjugation-reverses-jarlskog | b | entity.md:77: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum | b | entity.md:106, proof-main.tex:17: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.fock-slot-module-is-cpt-closed-only-over-one-doublet | b | entity.md:57, proof-main.tex:1: slot module / gauge-group characters over span{1, I_4} | no change | - |
| synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy | b | proof-main.tex:17: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.frozen-phase-spectrum-not-red | b | entity.md:80, proof-main.tex:9: de Sitter weight -3/2 +- I_4 nu, a number labelling a representation | no change | - |
| synthesis.frozen-point-geometry-reads-descent-as-vacuum | b | entity.md:116: scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit | b | entity.md:103, entity.md:106, entity.md:108: written for either unit; states the mass reversal (entity.md:98, proof-main.tex:10) | no change | - |
| synthesis.geometric-modular-conjugations-on-a-generator-give-the-null-ground-state | b | entity.md:160, entity.md:168, entity.md:175: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge | b | entity.md:129, entity.md:149, proof-main.tex:16: left e^{I_4 theta/2} named as a helicity phase "relative to the right unit" (entity.md:129, proof-main.tex:12); add the gauge-invariance sentence when next touched | no change | - |
| synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands | b | entity.md:62 (header note): scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| synthesis.hadamard-deposit-premise | c | no I_4 on field values; "gauge-invariant quasi-free state" of fermion modes incl. massive ones (entity.md:77, header) not defined | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field | c | right unit R_{I_4} on bispinor kernels (entity.md:155, proof-main.tex:3): correct for every mass, it is R_{I sigma_3} on the even field (new entity (iii)); limit kernel is massless (entity.md:167); "gauge-invariant" not defined | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.hadamard-scaling-limit-premise | a | entity.md:134 and proof-main.tex:1 ("the unit is the field theory's unit I_4, Definition single-algebra-field ... for every m_0 >= 0") | restated with right I sigma_3, I_4 kept for m_0 = 0; (HS) clauses and the local form of (N+) survive | work/UA/patches/synthesis.hadamard-scaling-limit-premise/ |
| synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole | c | I_4 on the abstract carrier and kernel numbers (entity.md:140, proof-main.tex:19); (Had) "gauge-invariant quasi-free state of psi" (entity.md:144) not defined for m_0 > 0 | conclusion survives with the gauge-invariance sentence (below); no number changes | none (note text below) |
| synthesis.half-integer-weight-array-carries-half-ln2 | b | proof-main.tex:9: scalars of an abstract matrix algebra, Hilbert space or modular parameter (U1) | no change | - |
| synthesis.higgs-sector-brst-does-not-fix-the-breaking-pattern-of-two-doublets | b | entity.md:100: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.imported-adler-bell-jackiw-axial-anomaly | b | entity.md:61: unit of the mass-term bilinear as a number, right unit on products (entity.md:61) | no change | - |
| synthesis.imported-alvarez-gaume-witten-local-anomalies | b | entity.md:70: entries of representation matrices (U1): numbers | no change | - |
| synthesis.imported-bessel-reduction-and-small-argument-hankel-forms | b | entity.md:66: scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| synthesis.imported-bochner-theorem-moment-lemma-and-whitney-even-functions | b | entity.md:70: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.imported-buchholz-florig-summers-geometric-modular-action-and-modular-stability | b | entity.md:86: scalars of an abstract Hilbert space (U1) | no change | - |
| synthesis.imported-car-algebra-is-simple-with-trivial-centre | b | entity.md:48, entity.md:52: abstract CAR algebra or Hilbert-space scalars, or modes on a generator (U1: I_4 on the horizon's continuum modes); no bulk massive Dirac field values | no change | - |
| synthesis.imported-de-sitter-invariant-hadamard-state-unique | b | entity.md:70: scalar mode functions, Fourier transforms and weights: numbers | no change | - |
| synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5 | b | entity.md:55 (header note): right unit outside the product, left I_4 the chirality | no change | - |
| synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field | a | entity.md:80 ("a factor -I_4, I_4 the field's unit on the spinor values", m_0 >= 0); header note :36 | restated with right I sigma_3; the Fact's content has no unit, unchanged | work/UA/patches/synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field/ |
| synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard | b | entity.md:118: the source's bundle scalar is read as I_5 of Cl(2,3) (U3), which commutes with every vector: not I_4 on values | no change | - |
| synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem | b | entity.md:75: numbers of kernels, amplitudes or abstract algebras; no massive Dirac field values | no change | - |
| synthesis.imported-fritzsch-texture-cabibbo-formula | b | entity.md:79, entity.md:88: numbers of mass matrices, family vectors and their phases | no change | - |
| synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields | b | entity.md:60, entity.md:69: already reads the source's unit as right I sigma_3 (entity.md:60); line 122, shared with the sibling | no change | - |

## Unexpected links
- The rule of 1 November (right unit x -> x I_4 on a massive Dirac line) and the decision of 4 December (right
  I sigma_3 on the even field) are the same map under psi -> psi (1 - gamma_0)(1 + sigma_3)/2 (new entity (iii)).
  conventions.md says "They are not identified": that sentence can now be sharpened.
- field-theory.second-quantisation (4) ("with I_4 the right-handed part enters complex-linearly and the left-handed
  part conjugated") is clause (iv)/(v) of the new entity read on massless modes: particle-hole exchange on one half.
- Lead for the horizon cluster (H): the one-particle structure of a Dirac Hadamard state of mass m_0 > 0 restricted
  to a horizon is complex for right I sigma_3. Results of the generator theory that use LEFT multiplication by I_4
  geometrically (synthesis.boost-evolution-on-generators-is-one-unitary-group (iv): B_{I_4 theta} Lambda =
  e^{-I_4 theta/2} Lambda; synthesis.massless-frequency-sign-... (i): the rotation about the generator is
  e^{-I_4 theta/2}) are, for the massive field, statements about a helicity phase of opposite sign on the two
  halves relative to the field's unit, as the eternal-hole theorem already says. The KMS and ground-state
  conclusions do not use it (dilations and translations act on u alone), but the "continued boost is the dual-plane
  rotor" reading is an I_4 (massless or left-unit) reading. Not a defect in a stored statement; worth one sentence
  when those entities are next touched.
- The hypothesis classes differ: Premise (H_E) and the collapse theorems quantify over gauge-invariant states; for
  m_0 > 0 a charge-invariant state restricted to the generators is in general NOT gauge-invariant for left I_4 on
  the classes (clause (v); the sibling's rank-4 example). True as stated for the class they name, and verbatim
  with the right unit.

## Proposed text for the open-problem record (op.massive-dirac-unit-audit), `known`, to append
(9 December 2026, the audit.) All 243 candidates of the record's grep were read (table in the run's findings). In
the first half (122 claims): four read the massive field's values with $I_{4}$ and are restated with right
multiplication by $I\sigma_{3}$, none by restriction to $m = 0$ (the flat null-plane theorem, the propagator
theorem, Theorem (HS), and the reading of the source's unit in the Dimock Fact); six leave "gauge-invariant"
undefined for the massive field and take one sentence; 112 use $I_{4}$ only on numbers of kernels, mass matrices,
the slot module, abstract algebras, regularising shifts, or at $m = 0$, and are unchanged. No stored number or
verdict changes. The relation of attack item 2 is stored:
\claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share} (the two units agree
on one half of the range of a null projector and are opposite on the other; the right unit $x \mapsto xI_{4}$ of
the bispinor kernels is $R_{I\sigma_{3}}$ on the even field; the null vacuum of a generator is the same state for
both; the classes of gauge-invariant states differ by commutation with $\Gamma$). Attack items 1, 2 and 4 are done
for this half; item 3 (the second grep) is to be rerun after the patches are applied. Status: settled if the
sibling's half is accepted too and the patches are applied.

## What the maintainer would change, exactly
1. Apply the four patches in work/UA/patches/ (replace the stored folders; versions 6, 6, 9, 4), then repin
   dependants (text and one premise edge only; no dependant's content changes). If layer 4 reports the new premise
   of the three derived entities as declared but not touched by a check, either add `premise("<new id>")` to one
   check function of each or cite the new entity in text only and drop the `uses` line; both are consistent with
   the patch.
2. Add the one-sentence note above to the six (c) entities (wording fix, no version content change beyond it):
   dirac-states-restrict-..., field-strength-cancels-..., hadamard-dirac-states-scale-..., hadamard-state-gives-
   the-late-time-..., collapse-hole-dirac-modes-..., hadamard-deposit-premise.
3. store/conventions.md, "Where the unit stands": replace "They are not identified; the store relates them only on
   massless modes" by a sentence citing the new entity (iii) (on the bispinor ideal the right unit x I_4 IS
   Hestenes' unit) and (i), (iv) (on the generator field left I_4 and right I sigma_3 differ by Gamma and share the
   null vacuum).
4. Append the text above to the record; add the new entity to its `entities`.
5. No tombstones, no status changes, no assumes edges, no imports, nothing added to references.yaml.

## Decisions for Leon
1. Accept "right I sigma_3" (not "restrict to m = 0") as the restatement for the four (a) results. Recommended:
   yes; it keeps every theorem at m_0 >= 0 and costs no conclusion.
2. Whether the three restated theorems take the new entity as a pinned premise (drafted so) or cite it in text.
   Recommended: premise, since for m_0 > 0 "the scaling limit is THE null vacuum of the generator theory" uses
   clause (iv).
3. The six (c) results: add the one sentence as a routine wording fix (recommended), or treat as restatements with
   version + 1.
4. Sharpen the conventions sentence "They are not identified" (item 3 above). Recommended: yes.
5. Whether the generator results that use left I_4 geometrically (boost-evolution (iv), the rotation about the
   generator) get a sentence for the massive field. Recommended: one sentence each when next touched; no change of
   statement.
No kill condition fired; no stored conclusion changed; no import made; no literature looked up (Hestenes and Araki
are cited from memory in the new entity's note as prior art only).
