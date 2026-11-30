# Sorting of the 74 stored postulates (run 2026-11-30-three-biggest, attacker NA; written for NA and SA)

Source: every entity with `status: postulate` under store/claims at d8e9b50 (listed mechanically by
work/NA/audit.py; audit_postulates.tsv has the symbol classes per postulate).

Columns.
- sort: V = names a value or a relation among values of numbers of the laws or of the record (a number, a bound,
  an equality of two couplings or scales); S = names a state or a class of states, or a fact about the deposited
  matter or the history; K = neither (structure, identification, definition, symmetry, rule of dynamics).
  Two letters where both apply.
- what: what it names, in a phrase, and what it says about Lambda, H, G, M_P, N or a horizon count if any.
- system: for S, whose state. "deposit" marks the postulates that say something about the descent's deposit.
- depth: F = formal level read in full; C = one-liner read and every symbol-class context at formal level read
  (audit_hits.json); O = one-liner read, no symbol class matched at formal level (regular expressions of
  symbols.py). Depth O is a sorting by the one-liner and should be treated as such.
- scale: the symbol classes matched at formal level (LAMBDA, H, G, MP, N, COUNT), '-' if none.

The sorting is a judgement by reading (argued), not a computation; the list and the symbol classes are mechanical.

| id | sort | what | system | depth | scale |
|---|---|---|---|---|---|
| dark-matter.d-democracy-total-mass | S | relation among the towers' deposited masses on the de Sitter sphere; no value named; the one dark-matter postulate that names the de Sitter radius (no G) | deposit | F | LAMBDA |
| dark-matter.e-equal-mass-per-unit-ball | S | relation: equal mass per ball of one length d; fixes neither d nor any mass | deposit | F | LAMBDA |
| dark-matter.hyp-u-equal-rank-one-eigenvalues | V | relation among values (rank-one eigenvalues coincide at the ceiling); names no number | - | O | - |
| dark-matter.odd-towers-populated | S | the deposit put matter in each odd tower (inferred from the fitted 5.364) | deposit | O | - |
| dark-matter.p1-single-frozen-point | K | one event, one metric, one flag; (P1c) the number N is common to the towers: an equality, no value | - | F | LAMBDA |
| dark-matter.p2-indifference | K | equates sector labels along the reversal orbit, explicitly not thermal states | - | O | - |
| dark-matter.p3-nearest-dimension-representatives | K | representation rule for towers | - | O | - |
| dark-matter.p5-boundary-modes-hold-entropy-not | K | what hole modes return; the quoted mass M_Pl^2/8 pi m_p is derived, contains no Lambda | - | F | COUNT,MP |
| dark-matter.premise-cpt-covariance | K | symmetry of structures, actions and parameters | - | O | - |
| dark-matter.premise-flag-as-datum | K | sorts the flag sign as configuration data of a solution; names no value of it | - | O | - |
| dark-matter.r1-equal-mass-per-quantum | V | relation among values (equal quantum masses); no number | - | O | - |
| dark-matter.r2-one-quantum-per-unit-ball | S | relation on the deposited density with one common radius; no number | deposit | O | - |
| dark-matter.r3-one-cell-per-unshared-direction | K | sourcing rule in the length d of E | - | O | LAMBDA |
| dark-matter.single-ideal-at-residues-zero-and-four | K | structural clause (chosen knowing the fit needs it) | - | O | - |
| dark-tower-matter.h1-momentum | K | definition of momentum of a constituent | - | O | - |
| dark-tower-matter.h2-identification | K | identification of gauge algebra | - | O | - |
| dark-tower-matter.hypothesis-s-slot-statistics | K | statistics of slots | - | O | - |
| dark-tower-matter.u-transposition-rule | K | definition kept as premise | - | O | - |
| families.hyp-face-identification | K | identification of generations with faces | - | O | - |
| families.slot-covariance-of-mass-law | K | symmetry of the mass law (not of the state); Lambda appears as 'exactly at Lambda = 0, bracket part at any Lambda' | - | F | LAMBDA |
| hawking.joint-j3-s-wave-reduction | K | identification of channels with boundary modes | - | C | - |
| hawking.premise-i-interface-identification | S | occupancies carried from near-horizon to asymptotic channels (transport of a state) | - | O | - |
| lepton.hyp-c-constituent | K | definition of constituent state space | - | O | - |
| neutrino.h-second-stage-hierarchical | V | m1/m2 <~ 0.01 | - | O | - |
| neutrino.m-framework-realises-majorana-term-scale | V | M nonzero and M >> v (an inequality between two scales; no Lambda, no G) | - | F | - |
| neutrino.r-descent-reheats-below-lower-heavy | V,S | T_desc <= alpha: a bound on the descent's reheating temperature (a value of the deposit's state); no Lambda, no G | deposit: bounds its temperature | F | - |
| neutrino.real-breaking-assumption | V | relative CP phases vanish | - | O | - |
| one-relation.recorded-sectors-superselected-premise | K | superselection in the recording limit | - | O | - |
| one-relation.recording-irreversible-stated-so-it-can | K | records are never unwritten | - | O | - |
| one-relation.supervenience-stated-so-it-can-be | K | identification | - | O | - |
| rungs.hyp-r-rung-reading | K | identification of state space with a spinor module | - | O | - |
| scrambling.indifference-structural-premise-series | K | methodological | - | O | - |
| scrambling.intrinsic-clock-ic-flagged-premise | K | the counted epoch is set by the modes' own dynamics; Schwarzschild calibration; Lambda only in a note on its failure on Schwarzschild-de Sitter for every Lambda > 0 | - | C | COUNT,LAMBDA |
| sheaf.tameness | K | definition | - | O | - |
| simulations.c-odd-towers-collisionless | V | model specification with numbers (phase-shift bounds) | - | O | - |
| simulations.s1-one-species-per-tower | K | model specification | - | O | - |
| simulations.s2-sheet-fluid | V | model specification (gamma = 2) | - | O | - |
| simulations.s3-mirror-cluster | V | model specification with numbers (temperature-ratio window, 7e4 K) | - | O | - |
| simulations.s4-our-matter | V | model specification (gamma = 5/3, 2 per cent) | - | O | - |
| simulations.s5-halos | V,S | model specification (equilibrium Hernquist halos) | - | O | - |
| singularity.c1-curvature-cutoff | V | the mode space sits where the curvature reaches the Planck value (G only; Schwarzschild calibration); Lambda only in a note, for every Lambda > 0 | - | C | COUNT,LAMBDA,MP |
| singularity.c2-cell-density | V | nu modes per Planck cell, nu = 1/(16 pi ln 2) needed by the area law (G only) | - | C | COUNT,LAMBDA,MP |
| singularity.c3-counted-epoch | V | counted span of order one Schwarzschild time | - | O | - |
| singularity.l-boundary-mode-locality | K | the dynamics commutes with the descent on finite windows | - | O | - |
| singularity.p-univalence | S | class of states: even under the grading | all boundary-mode states | O | - |
| singularity.q-joint-quasi-freeness-s-wave | S,V | names the state (quasi-free, weights kappa(k + 1/2)) | hole boundary modes | C | COUNT |
| singularity.r-regularity-fixed-locus | S | KMS marginals at period 2 pi/kappa | hole boundary modes | O | - |
| singularity.rate-models-kinematic-inputs-l-u | S | global purity, thermofield injection | rate model | C | COUNT |
| standard-model.no-spectator-slots | K | structural | - | O | - |
| standard-model.premise-ew-equal-weight | V | (M_nu)_33 = 0, i.e. 4 w_u f_33 = m_t: a relation among couplings | - | O | - |
| standard-model.slot-module-hypothesis | K | structural (its Lambda is the exterior algebra) | - | O | - |
| synthesis.c-loc-local-horizon-premise | S,K | (Loc) entropy density eta independent of field strength and matter, eta = 1/(4G) (G only; the Euler coefficient -3/(4 Lambda) is excluded for every Lambda); (R_loc) joint KMS at rapidity period 2 pi | local horizon modes | C | COUNT,G,LAMBDA,MP |
| synthesis.colour-angle-registered-free-input | V | registers theta-bar as free; record bound 2e-10; says it is not a function of N, xi G, epsilon | - | C | G |
| synthesis.common-ceiling-coupling-premise | V | equates ceilings and couplings of two towers (relation; its Lambda_2, Lambda_6 are confinement scales); 'equates no state' | - | O | - |
| synthesis.continuum-completion-premise | K | F4 | - | O | - |
| synthesis.down-type-126-weight-registered-free-input | V | registers a weight as free; record value | - | C | G |
| synthesis.field-space-premise-parallel-frozen-point | K | (FS) a parallel tractor with Q(I) = 2 rho constant, Lambda := 6 rho; 'does not fix rho (the registered input N does)' | - | C | G,LAMBDA |
| synthesis.hadamard-deposit-premise | S | class of states of the deposit: Hadamard on a Cauchy collar; 'not which state, not the spectrum'; its Lambda is a two-point function | deposit: class only, occupation profile free | C | LAMBDA |
| synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields | K | inner product of gauge fields | - | O | - |
| synthesis.majorana-scale-free-input | V | registers the Majorana scale as an input, valued by the observed m_3, 'not a function of N, v/H or the gauge data' | - | F | G,H,LAMBDA,MP,N |
| synthesis.matter-asymmetry-registered-free-input | V | registers epsilon (B - L per mode, Q = epsilon N) as initial data; record numbers; 'not a function of N or xi G' | deposit: its B - L | C | G,H,LAMBDA,MP,N |
| synthesis.n-plus-null-ground-state | S | ground state for the affine null translations on a horizon's generators; stated for the model's own Lambda > 0 | horizon generators (not the deposit) | C | COUNT,LAMBDA |
| synthesis.number-n-registered-free-input | V | registers N as free; record value 1e61 | - | F | G,H,LAMBDA,MP,N |
| synthesis.pre-descent-contracting-kasner-stage-premise | S | a contracting Kasner stage exists before the descent; 'exponents, duration, matter and state not fixed' | pre-descent stage | C | H |
| synthesis.pre-descent-state-carried-into-descended-phase-premise | S | a rule carries the pre-descent state across; 'its form, and so which spectrum is inherited, is not fixed' | deposit: inherited part, form free | C | H |
| synthesis.premise-canonical-pair-on-the-two-null-directions | K | (TT) the two free directions carry a canonical pair; 'no state selected' | - | O | - |
| synthesis.premise-minimal-non-commutativity | K | F2 | - | O | - |
| synthesis.premise-positivity-of-values | S | values are given by a positive state (a class) | all | O | - |
| synthesis.premise-superposition-over-the-integers | K | F3 | - | O | - |
| synthesis.premise-the-bit | K | F1 | - | O | - |
| synthesis.r-lambda-regularity-cosmological-horizon | S | each horizon mode KMS at the period 2 pi/kappa_Lambda of the model's own de Sitter field | cosmological horizon modes | F | COUNT,H,LAMBDA |
| synthesis.rung-unit-second-free-number | V | registers the level xi G as a constant of the laws, 'not a function of N'; record value v/H ~ 1e44 | - | F | G,H,LAMBDA,MP,N |
| synthesis.tube-point-clause-invariant-under-boost-commuting-symmetries | S | a state's tube point is fixed by the rotations commuting with the boost; in the de Sitter field rho^2 = 12/Lambda ('ties the scale to Lambda and supplies no unit independent of it') | horizon states | F | G,LAMBDA |
| synthesis.window-reading-array-killing-energy | K | reading of an array and of its Killing energy | - | C | COUNT |

## Counts
V (value or relation among values): 23; S (state, class of states, deposit or history): 19; K (neither): 36 (a postulate with two letters is counted twice).
Depth: F 12, C 16, O 46.

## For problem N (the number N)
- Postulates whose formal text matches a cosmological class (LAMBDA, H, N, or COUNT with a horizon): 26 have some
  class; of these the ones that contain the cosmological constant or the Hubble rate as a scale are
  p1-single-frozen-point (common N, an equality), slot-covariance (Lambda = 0 against any Lambda), intrinsic-clock,
  c1, c2 (notes: for every Lambda > 0), c-loc (the excluded Euler coefficient -3/(4 Lambda)), field-space premise
  (Lambda := 6 rho, 'does not fix rho'), n-plus and r-lambda (stated for the model's own Lambda), D and E (the de Sitter
  radius as one possible unit of length, no G), tube-point clause
  (rho^2 = 12/Lambda), the two pre-descent premises (the words 'Hubble length' of the pre-descent stage), and the
  four registers (N, rung unit, Majorana scale, matter asymmetry).
- No postulate states a relation between Lambda (or H) and G (or M_P), a value of N other than the record value
  quoted by the register of N itself, or a whole-number condition on a horizon count.
- Postulates that tie a scale to Lambda without G: the tube-point clause (rho^2 = 12/Lambda), (R_Lambda) (period
  2 pi/kappa_Lambda), (FS) (Q(I) = Lambda/3), D (mass on the de Sitter sphere). Each is homogeneous under
  Lambda -> s^2 Lambda with lengths scaled by 1/s.
- Postulates that name a scale without Lambda: c1, c2 (Planck units), neutrino.m (M >> v), neutrino.r
  (T_desc <= alpha), p5 (derived mass), the Majorana register.

## For problem S (the primordial spectrum)
- Postulates that say something about the descent's deposit: dark-matter.d-democracy-total-mass, dark-matter.e-equal-mass-per-unit-ball, dark-matter.odd-towers-populated, dark-matter.r2-one-quantum-per-unit-ball, neutrino.r-descent-reheats-below-lower-heavy, synthesis.hadamard-deposit-premise, synthesis.matter-asymmetry-registered-free-input, synthesis.n-plus-null-ground-state, synthesis.pre-descent-state-carried-into-descended-phase-premise.
- Of these, by their own text: (HD) fixes a class (Hadamard) and says 'not which state, not the spectrum'; (P2)
  says the form of the rule, 'and so which spectrum is inherited, is not fixed'; (P1 of the Kasner stage) says
  'exponents, duration, matter and state not fixed'; neutrino.r bounds the reheating temperature from above;
  (Pop), E, R2, D concern the towers' masses and densities (mean values of the deposit, not its fluctuations);
  the matter-asymmetry register fixes B - L per mode from the record. None names the two-point function of the
  deposit on a band, an amplitude or an index (by one-liner for depth O entries; the formal texts of (HD), E, D,
  neutrino.r were read in full or at every symbol context).
- State postulates about horizons, not the deposit: (P), (Q), (R), (R_Lambda), (N+), (R_loc), tube-point clause,
  rate-model inputs, premise (I).
