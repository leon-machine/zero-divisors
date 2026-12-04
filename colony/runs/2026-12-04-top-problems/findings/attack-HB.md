# attack-HB: Premise (Q), and the attack on HA's double limit

Cluster H, angle B (cross-pollinating and adversarial). Target: singularity.q-joint-quasi-freeness-s-wave
((Q) version 3). Sections 1 to 3 were written before computing and are unchanged; results in section 4.

## 1. Orientation (direct lookups; what the store already says)
- (Q) v3 has two clauses: (Q-qf) joint gauge-invariant quasi-free state with diagonal symbol n_k, jointly
  KMS at 2 pi/kappa; (Q-w) weights kappa(k + 1/2).
- (R)@5 is now proved given (H_E) and the window reading. (H_E) gives: the generators' state is the null
  vacuum, its exterior restriction the continuum I-state at 2 pi/kappa (r-on-the-eternal-hole (i), (ii)).
- Window theorem (ladder-wording...@1) (ii): on ladders of disjoint windows the I-state restricts to the
  quasi-free Gibbs product at effective weights. So (Q-qf) already follows from stored results given
  (H_E) + window reading; the (Q) entity still words it as an assumption. (v)(c): any discrete weights
  are met by tuned modes, the tuning using the period.
- Twist theorem (light-ray-continuum-is-the-twist-integral...@1): the continuum I-state is the direct
  integral over a twist delta of Gibbs arrays A(delta, r); the (Q) v3 array is the fibre delta = 1/2,
  r = 1, selected by hand; no fibre is a subsystem.
- q-splits@6 (iv): two free data, offset class and slope y = beta c; half-integer result: at y = 2 pi the
  partition function is at the self-dual point tau = I_4.
- Previous run (DB, DA, bridges): "(Q)'s weights are the Matsubara frequencies of 2 pi/kappa", argued,
  not filed; "no change needed to (Q); its weight clause stays an input".
So kill condition H2 is close to stored already in pieces. What is missing: (a) one statement of what
of (Q) is now a theorem and what is not, with an independence proof at the level of the hypotheses
(H_E) + (W1)-(W4) + (P) + (R)@5; (b) the precise sense in which "the half-integer offset follows from
boost weight 1/2" is a theorem (the store calls it a reading); (c) the exact datum that the weight
clause adds.

## 2. Routes
1. Window route (the problem's own). (H_E) => I-state; window theorem => (Q-qf) with effective weights.
   Delivers: (Q-qf), evenness, joint KMS, the marginals, as a theorem given the two premises. Needs:
   disjoint windows (W1). Fails for (Q-w): effective weights are fixed by the window family.
2. Euclidean route (from other subjects: state-selection.where-fermi-dirac-comes, the wick-rotated
   boost results, the two-pi rotor of cluster S). Read the weights as the frequencies of the state on
   the KMS strip: for a field of boost weight s the stationary kernel in Killing time should be
   (2 sinh(kappa tau/2))^{-2s} = sum_k C(k + 2s - 1, k) e^{-kappa(k + s) tau}; for s = 1/2 the rates are
   kappa(k + 1/2), each once. Delivers: the set of weights and the offset as a theorem about (H_E)'s
   state, with the offset equal to the boost weight. Needs: nothing beyond (H_E). Fails if: the
   coefficients are not all 1, or if the rates are relaxation rates that no real-time array carries
   in the thermal state (then the reading gives the weights but not the state).
3. Own route: the time domain. Show the (Q) array's two-point function is the image sum of the
   exterior state's over real Killing-time translates by L with a phase, so the weight clause is
   exactly two data (L, phase) = (2 pi/kappa, -1): a compactification of real Killing time, which
   (H_E) does not contain. Then a counter-model: same hypotheses, other weights.
Chosen: 1 for (Q-qf) (short, from stored theorems), then 2 and 3 together for (Q-w), because the
adversarial question is whether routes 1 and 2 can be combined into a derivation of (Q-w), and 3
measures what is missing. One entity at most unless the pieces do not fit one statement.

## 3. Kill conditions (pre-registered, before any computation)
- H2 (the run's): there is a window family satisfying (W1)-(W4) under (H_E), with (P), (R)@5 and
  (Q-qf) all holding, whose weights are not kappa(k + 1/2). Then (Q-w) is a choice; say which.
  Test: exact instance (rational e^{beta x}) with effective weights kappa(k + 1/3), and one with
  spacing other than kappa.
- HB-a (against the stored reading "the offset follows from boost weight 1/2"): the expansion of the
  weight-s stationary kernel does not have offset s with multiplicity C(k + 2s - 1, k). Exact
  power-series test.
- HB-b (against my own route 2): under the Wick rotation that turns the rates into real weights, the
  state of the array is its filled sea (occupations 0 and 1), not the Gibbs state. If so, route 2
  gives (Q-w) and loses the thermal clause, route 1 gives the thermal clause and loses (Q-w), and no
  single one of the two readings gives (Q). If instead the Wick-rotated state is Gibbs at 2 pi/kappa,
  (Q) is a theorem in that reading and H2 does not fire.
- HB-c: (Q-qf) fails if the windows are not disjoint only in its diagonal clause, not in
  quasi-freeness; if quasi-freeness itself failed on some ladder family the first clause would not be
  a theorem. Test by the definition (restriction of a quasi-free state).

## 4. Results

### 4.1 Kill conditions: what fired
- H2 FIRED. The weight clause of (Q) is a choice and not a consequence of (H_E) + window reading + (P) +
  (R)@5 + the state clause. Exactly which choice (three equivalent wordings, all proved in entity 2):
  (a) time domain: the array's function is the exterior state's function summed over real Killing-time
  translates by L with phase e^{2 pi I delta}; (Q) v3 is (L, phase) = (2 pi/kappa, -1), v2 is
  (2 pi/kappa, +1); the exterior state itself has no real recurrence (its function decays);
  (b) window reading: a choice of the family of window modes; explicit tuned families with any weights
  inside any disjoint windows satisfy every hypothesis (two-band formula p = (b-e)(1+Ta)/((b-a)(1+Te)));
  (c) frequency domain (already stored): the fibre delta = 1/2, r = 1 of the twist integral.
- HB-a did NOT fire: the weight-s stationary kernel is (2 sinh(kappa sigma/2))^{-2s} = sum_k
  C(k+2s-1,k) e^{-kappa(k+s) sigma}. Offset = boost weight, multiplicity one exactly at s = 1/2. So
  "the offset 1/2 comes from boost weight 1/2" IS a theorem, about relaxation rates in real Killing
  time (= frequencies around the imaginary period), fixed by (H_E) with no choice.
- HB-b FIRED (against the reading by which (Q) v3 justifies its offset): if those rates are read as
  real weights of an array (array real time = continuum imaginary Killing time, the flow at 2 pi/kappa
  = full Euclidean turn = -1), the state the identification assigns to the array is its FILLED SEA
  (occupations 0 and 1, zero temperature), by uniqueness of the Laplace transform; the Gibbs state is
  the alternating image sum of it. So: Euclidean reading gives the weight clause and loses the thermal
  clause; window reading gives the thermal clause and not the weight clause. Neither gives (Q).
- HB-c did not fire: quasi-freeness holds on every family of ladders (restriction of a quasi-free
  state); only the diagonal/product form needs disjoint windows.

### 4.2 Established (labels)
Entity 1: synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
(status proved; op.r-premises-external). Found while asking whether "(H_E) already contains
quasi-freeness" could be improved on. It can:
- PROVED (i): for ANY state on the generator algebra (no class assumed), boost stationarity + the
  two-point edge condition (forms (a), (c) of (H3)) gives the null vacuum. Proof: stored homogeneity
  clauses use only the two-point kernel; then a Fock state is fixed by its two-point function (classical,
  proved inline).
- PROVED (ii), (iii): the algebra at the edge is trivial (intersection of interval algebras = scalars);
  hence stationarity + normality to the null vacuum on one interval at the edge gives the null vacuum,
  on the whole generator AND on the exterior half alone (there: the I-state at 2 pi/kappa, with
  quasi-freeness, gauge invariance, evenness and KMS all conclusions).
- PROVED (iv) sharpness: on the exterior half, the mixture of quasi-free states with symbols
  m +- m(1-m) is stationary, even, gauge-invariant, has EXACTLY the thermal two-point function and is
  not quasi-free (truncated four-point d_f d_g). So the stored half-line equivalence (r-on-eternal
  (iv)(a)) needs the class or normality; and a route that reaches only the exterior two-point function
  cannot give (Q)'s quasi-free clause. Mixtures across the edge; vector states (no stationarity).
- PROVED (v): clause (H1) of (H_E) follows from (H2) + (H3) in forms (a), (c) and the normality form.
  Not covered: forms (b), (d).
- Transport-absent. Strength: a hypothesis is removed (real gain), the edge condition is as strong as
  before (no gain there).
Gates: lint 0 errors 0 warnings; checkone 5/5; mutants no W413 (one weak check found and tightened);
check4 0 errors, pass.

Entity 2: synthesis.split-of-q-under-the-edge-premise-and-the-window-reading (status proved;
op.residue-killing-weights). Hypotheses named: (H_E), window reading.
- PROVED (i) (assembly of stored clauses): the state clause of (Q) (joint quasi-free, diagonal, product,
  even, (R) per mode, jointly KMS at 2 pi/kappa at the (W4) weights) is a theorem.
- PROVED (ii): relaxation-rate theorem, offset = boost weight (see HB-a).
- PROVED (iii): rates as real weights give the sea (see HB-b).
- PROVED (iv): image-sum identity (Poisson summation; verified numerically in scratch at four
  (delta, r, z), agreement to 1e-15; work/HB/num_image_sum_scratch.py; not in the check).
- PROVED (v): independence of the weight clause, explicit tuning.
- ARGUED (Reading): wording for the residual premise; which dependants rest on which part.
Gates: lint 0/0; checkone 5/5; mutants ok (no W413); check4 0 errors, pass.
What is NOT new in entity 2 (stated in its extraction note): window product state, tuned modes exist,
fibre selected by hand, Matsubara remark, affine-law split. New: the consolidated verdict at the level
of the two premises, (ii) as a theorem with general weight, (iii), (iv) in the time domain, the formula.

### 4.3 Attack on HA (read attack-HA.md at midpoint: plan only; before filing: file unchanged, but
HA's entity synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
exists; I read its formal level, not its check)
Re-derived independently: w^2 dr_* = (1/4)(lambda^2/r^2 + m^2) dr; w_1, w_2 and 4 w_2 = L_0 as HA
states; the leak bound (iv)(b) follows from Duhamel + Cauchy-Schwarz + (iv)(a); (iv)(a) from the
conservation law with phi_- = 0 on u = u_1. The uniformity in tau is real: the rectangle's x = r_* is
bounded by x_0 for every tau. I found no error in (i)-(iv). H1 does not fire on HA's statement.
Objections (for the referee and for HA's fix round):
 1. TWO-TIME FUNCTIONS. Clause (vi) is written for correlators on ONE sheet N_{c+tau}. For each fixed
    tau the eps -> 0 limit on one sheet is already the stored scaling-limit theorem applied to that
    sheet (Hadamard form holds on all of O), and the null vacuum restricted to a half line is KMS for
    the dilations at ANY point of ANY null line. The Hawking content is in correlators between
    DIFFERENT sheets, omega(psi_{N_{c+tau_1}}(D_eps G)^* psi_{N_{c+tau_2}}(D_eps F)), since KMS for the
    Killing flow is a statement about omega(A alpha_tau(B)). They do follow from (v) (operator-norm
    replacement by psi_{N_c}(D_{eps e^{-kappa tau_j}} .) and the scaling limit on N_c at a fixed ratio
    of scales), with the same error; but the displayed inequality and the "same holds for every
    monomial" sentence should say that the tau's may differ. As written, a reader can take (vi) for a
    restatement of the stored one-sheet limit plus uniformity.
 2. (H0) IS A LABELLING. A collapse geometry has no Killing automorphism of the field algebra; "the
    Killing flow acts as the dilation" means the family of sheet fields psi_{N_{c+tau}} is identified
    by the exterior Killing field. (v) shows this identification is the dilation on N_c up to
    C(rho_0), exact only in the limit. So (H0), (H2) hold on the scaling-limit algebra only; (H_E)'s
    scope (2) should be reworded to say the carrier is that limit algebra. At finite distance the
    remainder does not decay (HA says so).
 3. HYPOTHESIS (G), including the rotation gauge, is asserted and has nothing stored to pin. It is the
    step that lets a channel estimate in the static gauge speak about the stored scaling-limit theorem
    in the regular gauge. The result is conditional on it; the title/one-liner should carry it.
 4. WINDOW MODES ARE NOT NEAR-HORIZON MODES. A mode with compact Mellin (Killing-frequency) support is
    analytic in ln|U| and has tails at all U; D_eps only translates it in ln|U|. So for a collapse hole
    the ladder wording of (R) on a window ladder holds as a limit along D_eps (late retarded time), not
    exactly on any mode at a finite position: error <= tail outside rho_0 plus C(rho_0). (R)@5's note
    on collapse holes should say "in the limit of late retarded time".
 5. QUASI-FREENESS. HA's (H1) for the limit comes from (Had) being quasi-free. Entity 1 (iv)(a) shows
    it cannot come from the exterior two-point function alone; for a non-quasi-free Hadamard-type state
    HA's argument gives the two-point limit only. Entity 1 (iii)(b) would give the class from
    stationarity + normality near the edge of the limit state, but normality of the limit state is not
    something HA's estimate provides. Open.
 6. Minor: finite sums of channels extend to all L^2 transverse profiles (no rate) by density and
    ||psi(F)|| = ||F||; HA claims less than is true.
Verdict on HA's route: sound as far as I could re-derive; the claim "the statement of (H_E) holds"
should read "holds on the scaling-limit algebra at the crossing, given (G), (S), (A), (Had)", with
objection 1 fixed in the wording.

## Unexpected links
- Cluster S: entity 1 gives (P) on the generators' modes as a conclusion of stationarity + edge
  regularity (the whole state), complementary to SA's route (evenness from stationarity alone by
  asymptotic abelianness, synthesis.univalence-of-killing-stationary-states-of-the-generator-modes).
  SA needs less and gets less; no overlap. Together: under (H0), (H2), (H3), neither (P) nor (H1) is an
  input on the generators' modes.
- The reading by which (Q) v3 justifies its offset ("a field of boost weight 1/2 changes sign under a
  full Euclidean turn") is the reading in which the array is in its sea: entity 2 (iii). The stored
  statement that the array sits at the self-dual point tau = I_4 (half-integer result) is the
  frequency-domain face of entity 2 (iv): the Gibbs array is the image sum of the exterior function
  over the real period AND of the sea function over the imaginary period; at r = 1, delta = 1/2 the
  two image lattices coincide.
- For boost weight s = 1 (currents) the rates are kappa(k+1), multiplicity k+1: the bosonic Matsubara
  set; compare the stored lambda_m = c m of the currents (q-splits (ii)).
- Entity 1's mechanism (boost contracts to the edge, edge algebra trivial) is state-independent and
  also shows: every boost-invariant vector of the vacuum representation is a multiple of the vacuum.

## Proposed text for the open-problem record
op.r-premises-external, add to "known": "Clause (H1) of (H_E) (gauge-invariant quasi-free) is not an
independent input: among all states of the generators' modes, boost stationarity with the edge condition
in its two-point forms (a), (c), or with normality to the null vacuum on an interval at the edge, gives
the null vacuum (synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
(i), (iii), (v)); on the exterior half alone the thermal two-point function does not give quasi-freeness
(clause (iv)(a)) and normality near the edge does (clause (iii)(b)). Open: the same for forms (b) and
(d) of (H3) (the stored restriction theorem behind (d) assumes the class), and whether the late-time
limit state of a collapse hole is normal near the crossing."
op.residue-killing-weights (and the note on (Q) in op.helicity-per-boundary-mode), add: "Given (H_E) and
the window reading, the state clause of (Q) is a theorem and the weight clause is independent of all the
other hypotheses (synthesis.split-of-q-under-the-edge-premise-and-the-window-reading (i), (v)). The
numbers kappa(k + 1/2) are the relaxation rates of the exterior state, offset equal to the boost weight
(clause (ii)); read as real weights they give the array's sea, not its Gibbs state (clause (iii)); the
weight clause is the choice of a recurrence of real Killing time of length 2 pi/kappa with sign -1
(clause (iv)). 'One counted unit is two arrays' therefore rests on that choice and on nothing else in
(Q). Open: a principle that selects the recurrence (L, sign) = (2 pi/kappa, -1); none of (H_E), (N+),
the window reading or the energy tests supplies it."

## What would make the target premise a theorem (the maintainer's change, exactly)
(Q) cannot become a theorem outright: its weight clause is independent (entity 2 (v)). The change that
leaves the least assumed:
1. New postulate (Leon's decision), carrying ONLY the weight clause, wording in entity 2's Reading:
   "the s-wave array is a family of window modes of the exterior continuum whose effective weights are
   kappa(k + 1/2), k in Z; equivalently its two-point function is the antiperiodic sum of the exterior
   state's over real Killing-time translates by 2 pi/kappa."
2. (Q) version 4: status postulate -> proved, one derivation with uses
   synthesis.split-of-q-under-the-edge-premise-and-the-window-reading@1 (clause (i)),
   synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1; assumes
   synthesis.premise-boundary-state-regular-at-the-edge@1,
   synthesis.premise-window-reading-of-the-atom-ladders@1 and the new postulate. The formal text keeps
   the displayed weights; the paragraph "Why this offset" is replaced by: the numbers are the exterior
   state's relaxation rates with offset the boost weight (entity 2 (ii)); carrying them as real
   weights of a thermal array is the new postulate; the Euclidean reading gives the sea (entity 2 (iii)).
   This is a change of kind for the weight clause, not of strength; for the state clause it is a real
   reduction (it was a separate assumption; it becomes a consequence).
3. (H_E) version 2: clause (H1) moved from hypothesis to consequence for forms (a), (c) and the
   normality form of (H3), citing entity 1 (v); kept as a hypothesis for forms (b), (d).
4. Circularity checked with cone: neither pinned premise of either entity has (Q), (R), (P) or (N+) in
   its past cone. The twist-integral theorem (which has (Q) in its past cone) is mentioned, not pinned.

## Decisions for Leon
1. Restate (Q) as in item 2 above (recommended), or keep it a postulate with a note. If restated, adopt
   the residual weight postulate as worded, or reword.
2. Correct (Q) v3's sentence that the offset is "adopted as a consequence of" the boost-weight reading
   (recommended: yes; that reading fixes the numbers and gives the sea, entity 2 (iii)).
3. Remove (H1) from (H_E) for forms (a), (c) and normality (recommended), per entity 1 (v).
4. Whether dependants that use the VALUES kappa(k + 1/2) (half ln 2 per array, two arrays per counted
   unit) should carry the residual postulate explicitly in their hypotheses (recommended: yes, on the
   next repin).
5. Imports to consider as Facts (used here with inline proofs or as textbook statements, cited from
   memory): uniqueness of a Fock state given its two-point function and irreducibility of the Fock
   representation (Bratteli-Robinson vol. 2, sec. 5.2); Poisson summation; Euler's integral
   int e^{-xz}/(1+e^{-bx}) dx = (pi/b)/sin(pi z/b); uniqueness of the Laplace transform.
6. For HA's entity: require the two-time wording (objection 1) and the hypothesis (G) in the
   one-liner; reword (H_E) scope (2) to the scaling-limit algebra (objection 2).
