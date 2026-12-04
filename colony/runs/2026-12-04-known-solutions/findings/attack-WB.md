# attack-WB: cluster W (op.residue-killing-weights, op.counted-mode-energy), cross-pollinating and adversarial

Status: DONE (routes and kill conditions written before computing; results below).

## Orientation (direct lookups, done)
- (Q) v4: only the weight clause is premised (the array's phase flow at Killing time 2pi/kappa acts as the
  grading). synthesis.split-of-q-under-the-edge-premise-and-the-window-reading already proves: (ii) the numbers
  kappa(k+1/2) are the relaxation rates of the exterior state, equivalently its frequencies around the
  imaginary-time circle; (iii) read as real weights for all times they give the filled sea, not the Gibbs
  state; (iv) the weight clause is the recurrence (2pi/kappa, -1) of REAL Killing time.
- The counting dependants (direct users of synthesis.half-integer-weight-array-carries-half-ln2,
  synthesis.residue-from-mode-entropy, synthesis.quarter-from-temperature, counted-unit-energy,
  window-reading) use two different things: (a) the total S = A/4, (b) the Gibbs entropy (1/2) ln 2 of an
  array whose REAL Killing weights are kappa(k+1/2), plus the hypothesis that counted modes carry A/4
  ("entropy matching", EM; the store's "area-law hypothesis" is S = A/4 together with EM).
- Standard results already stored as Facts: synthesis.imported-wald-noether-charge-entropy (v3),
  synthesis.imported-gibbons-hawking-entropy (de Sitter only), synthesis.imported-hurwitz-zeta-values...
  (cited from memory), synthesis.imported-theta-function-identities. No Fact for the Schwarzschild
  Euclidean action (Gibbons-Hawking 1977) or for Matsubara frequencies.

## Routes
R1 (the problem's own, WA's target, attacked here). The standard object carrying kappa(k+1/2): the Fourier
   dual of imaginary Killing time for a KMS state of a fermion (Matsubara). Delivers: a theorem for that
   object. Needs: nothing beyond KMS. Fails as a derivation of the weight clause if the Matsubara set is the
   same for every weight law.
R2 (from another subject: the store's zeta/theta number theory). Regularised products over the tower: the
   Euclidean determinant of one mode. Delivers: the (Z, E, S) of the standard object carrying the tower, to
   compare with the array's. Needs the stored Hurwitz Fact. Fails if the comparison holds only at one point.
R3 (my own). The Gibbons-Hawking on-shell variation (kappa moves with beta) applied to the store's arrays,
   against the Gibbs (off-shell) entropy; and the repointing audit: which dependants use only the total
   A/4 (repointable to the imported Wald Fact) and which use the per-array Gibbs entropy or EM (not carried
   by any standard result).
Choice: R1 as the adversarial core (it decides W1), R2 and R3 as the tests of "the counted quarter follows
from the standard entropy". One derived entity at most, only if it reaches the standard of a stored result.

## Kill conditions, registered BEFORE computing
- W1 (the run's): the standard object carrying the weights is not the one the dependants use. Sharp form
  registered here: W1 FIRES if the set of Matsubara frequencies of the Gibbs state at beta = 2pi/kappa is
  the same for every array A(delta, r) (and for (Q) v2), so that it cannot distinguish the weight clause.
  W1 does NOT fire if some standard statement forces the REAL Killing spectrum of a thermally occupied
  subsystem to be kappa(Z + 1/2).
- W2 (mine, on the count): "one counted unit is two arrays follows from the standard A/4" is dead if the
  standard derivations (Wald, Gibbons-Hawking) contain no statement relating A to a number of matter modes,
  i.e. if two models with different arrays per unit satisfy the imported Fact equally.
- W3 (mine, on R2): the agreement "Euclidean tower of one zero-weight mode = two arrays" is a coincidence
  of number if it fails at any other temperature or at the other two passing twists (1/3, 1/4).
- W4 (mine, repointing): repointing loses something if any dependant needs the hypotheses of
  synthesis.quarter-from-temperature in a form the Wald Fact does not give (scope: bifurcate Killing
  horizon, asymptotic charges, Einstein Lagrangian), or needs EM.

(results follow below as they are established)

## Continuation (second WB session, Claude Opus 5.5; the first session stopped before computing)
Orientation added (direct lookups):
- The dependants of synthesis.quarter-from-temperature (v3) are 11: c-loc-entropy-clause-curvature-independent-density,
  counted-unit-energy-at-half-offset, hawking-page-test-on-schwarzschild-anti-de-sitter, residue-from-mode-entropy,
  sds-clausius-fixes-area-constant, black-hole-data-do-not-fix-field-equations, c-loc-is-a-second-placement-of-the-count,
  central-label-carries-mass-at-zero-weight, clausius-route-newton-constant-is-residue, hole-mass-is-ground-energy-label,
  r-loc-independent-sets-matter-coupling.
- Already stored and relevant to repointing: synthesis.euler-term-horizon-entropy-shift v5 (under Wald entropy the
  Euler term of the series' MacDowell-Mansouri action shifts every horizon entropy by -3 pi chi/(2 Lambda G));
  synthesis.hawking-page-test... v? (c) (Hawking-Page reproduced under (Z), lost under Wald's constant);
  synthesis.black-hole-data-do-not-fix-field-equations (every R + f(Ric) gives A/4G on Schwarzschild under Wald);
  singularity.euclidean-section-period v6 (smooth Euclidean tip iff period 2 pi/kappa);
  synthesis.imported-sakharov-induced-gravity-coefficients v2 (induced 1/G from N_0 + N_{1/2} - 4 N_1).
Choice for the one entity: R3's repointing audit as a theorem with the matter blindness of the Noether-charge entropy
(W2 and W4 decided by proof). R1 (the Matsubara object) is WA's core; WB attacks it in this file and files nothing on it.
Literature checked this session (prior art, not imported): Gibbons-Hawking 1977, PRD 15, 2752 (abstract via scilit:
entropy from the Euclidean action equals a quarter of the horizon area for Kerr-Newman and de Sitter; a star without
horizon has no gravitational entropy); Jacobson 1994, gr-qc/9404039 (abstract: BH entropy depends on the matter content
through the renormalised G; if gravity is wholly induced, BH entropy is entirely entanglement entropy); Susskind-Uglum
1994, hep-th/9401070, PRD 50, 2700 (abstract: the near-horizon scalar entropy per area diverges quadratically and acts as
a correction to the gravitational coupling). The section number of the Schwarzschild evaluation in Gibbons-Hawking was
not confirmed, so it is not imported.

## Results (all exact checks pass; gates clean)
Filed: store/claims/synthesis.area-law-repointed-to-the-noether-charge-entropy (v1, status proved, transport-absent).
Pins: imported-wald-noether-charge-entropy@3, quarter-from-temperature@3, euler-term-horizon-entropy-shift@5,
the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping@1, central-label-carries-mass-at-zero-weight@2.
Gates (lock 1): tp.lint 0 errors 0 warnings; tp.checkone 5/5 pass; tp.mutants all five functions ok (no W413 after
pinning the label tables); check4 0 errors, pass.
- (i) PROVED given Wald (b),(c): on a vacuum field the Noether-charge entropy of any L = (R - 2Lambda + alpha E4)/16piG
  + f(Ric, degree >= 2) + L_m (degree >= 2 in matter fields) is that of the gravitational part; on Schwarzschild
  S_W = A/4G + 4 pi alpha/G, independent of matter and of every boundary-mode datum. Curvature-coupled scalar:
  density (1/4G)(1 - 8 pi G xi phi^2). Spinor caveat (WA's): a Lorentz-Lie term of the Noether charge is bilinear in
  the fields and vanishes on vacuum (ARGUED remark, from the Iyer-Wald structure, cited from memory).
- (ii) PROVED given Wald + (T): S = S_W + c along the family; (a) differential uses (dS = dA/4) transfer for every L of
  the class; (b) S = S_W with (Z) iff alpha = 0 (the series' MacDowell-Mansouri action has alpha = -3/(4 Lambda) at
  Lambda != 0, stored shift); (c) Wald supplies no temperature: at period lambda 2pi/kappa, S - S_W is not constant
  unless lambda = 1, so (P), (R) stay in every repointed cone.
- (iii) PROVED: count-unit independence. Holes with ubar = 1 and ubar = 2 arrays per unit share A, kappa, T, S, S_W;
  under (EM) residues 1/(2 ln 2) and 1/(4 ln 2). W2 FIRED (as registered: the standard derivation relates the area
  to no number of matter modes).
- (iv) PROVED: the central label's 4 pi mu^2 = m ln 2 is S_W(mu) = m ln 2, i.e. (EM) at the label's energy; Smarr
  2 T S_W = M + alpha/(G^2 M). So for op.counted-mode-energy the label's function is the Noether-charge entropy written
  backwards GIVEN (EM); what is open there is (EM), not the function.
- Reading ARGUED: the Gibbons-Hawking Euclidean entropy shares (i) at tree level; matter enters at one loop as the
  species correction to 1/G (Susskind-Uglum; Jacobson; stored Sakharov Fact); in the induced-gravity reading the
  matter entanglement entropy is the whole A/4G_ind for every species content and cutoff, so even the standard form of
  (EM) fixes no count unit.
- W4 FIRED in part: the value uses (with (Z)) transfer only at alpha = 0, and the temperature is not supplied. The
  repointing is without loss only for differential uses.
- W1 (Matsubara set blind to (delta, r)): decided by WA's entity, clause (ii); fired as registered. W3 (R2's
  coincidence): not pursued separately; WA's (iv) covers the Euclidean determinant.

### Repointing audit of the 11 dependants of quarter-from-temperature (read from their statements; argued)
- Differential only (transfer without loss): coefficient clauses of sds-clausius-fixes-area-constant and
  hawking-page-test (their (Z)/normalisation clauses are value uses); black-hole-data-do-not-fix-field-equations
  already uses Wald as (W) in clause (ii) and is unaffected; clausius-route-newton-constant-is-residue and
  r-loc-independent-sets-matter-coupling use the temperature/calibration route, which keeps (T).
- Value with (Z) (transfer only at alpha = 0): hole-mass-is-ground-energy-label (Z = e^{-A/4}),
  central-label-carries-mass-at-zero-weight, counted-unit-energy-at-half-offset, residue-from-mode-entropy,
  c-loc-entropy-clause-curvature-independent-density (eta = 1/4 calibration; note its hypothesis explicitly excludes
  Wald-type higher-curvature entropies).
- Entropy matching (no standard counterpart; cannot be repointed): residue-from-mode-entropy, counted-unit-energy
  (N = A/(4 ln 2) units), central-label, c-loc-is-a-second-placement-of-the-count ((S_tot)).

## Attack on WA (synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy)
Read in full before filing. Verdict suggestions for the referee:
1. (i), (ii): correct (Fourier coefficient 2/(omega - I_4 nu_n) on the 2-beta circle; checked by hand: with
   e^{I nu beta} = -1 the one-period integral gives 1/(omega - I nu), doubled on the 2-beta circle). W1 fires as WA
   registered. Sound.
2. (iii): the equivalence (a) <=> (b) is the sentence of the split of (Q)'s Reading ("holds exactly when every weight
   lies in kappa(Z + 1/2)"), now proved; the affine clause is the stored datum of q-splits-maximum-entropy-affine-
   weights (iv). Modest addition; not new content. OVERSTATEMENT RISK in the one-liner and Reading: "it is a
   definition (the self-dual array) and not a consequence". The weight clause is a premise about which physical modes
   are counted; calling it a definition moves the content into the choice of counted array without discharging it.
   Suggested wording: "an identification of the counted array (the self-dual array), a premise and not a consequence".
3. (iv)(b): D(omega) is DEFINED as D(0) prod(1 + omega^2/nu^2); that it equals the zeta-regularised determinant of
   (nu_n^2 + omega^2) needs the absence of a multiplicative anomaly (true here: the correction terms decay like n^-2;
   cited from memory). WA should say so or keep the definition explicit.
4. Reading, "the Euclidean carrier of one copy ... is one mode": the Euclidean determinant does not distinguish one
   zero-weight mode from a unit of two arrays. Per array, Z_sym(A(1/2,1)) = theta_3(i)/eta(i) = 2 pi/(Gamma(1/4)
   Gamma(3/4)) = 2 sin(pi/4) = sqrt 2 (classical values, from memory; consistent with the stored half-ln2 result),
   so a unit of two arrays also has Z = 2, E = 0, S = ln 2, which is stored (counted-unit-energy-at-half-offset (ii):
   they differ only in the energy fluctuation). WA's Reading says "supplies both readings and chooses neither", which
   is correct; the lay text's "one mode with zero energy carries exactly one bit ... while a set of modes with the
   ladder as real energies carries half a bit" is fine, but no clause may be read as preferring the one-mode reading.
5. Reading, "The count, Wald's entropy" (argued in WA): proved in my entity, clause (i) and (iii), including the
   spinor caveat WA raises (resolved on the vacuum field: bilinear terms vanish; argued). Suggest WA replace its
   paragraph with a pointer to synthesis.area-law-repointed-to-the-noether-charge-entropy to avoid two statements of
   one fact at different strengths.
No duplicate between the two entities' proved clauses.

## Unexpected links
- Cluster H (corrected after the bridge report, L1, L2): (T)'s temperature is the one input repointing cannot remove. The source is HA's eternal-hole entity (KMS at beta = 8 pi M given (Had-K) and (Stat)) or, on the smooth Vaidya collapse family, HA's gauge-covariance entity with HB's all-channel entity given (Had); NOT the Kay-Wald Fact, which is for the linear scalar field (the boundary modes are Dirac) and a no-go on Schwarzschild-de Sitter. The state hypotheses replace (H_E) and the window premise in the cone; they are hypotheses, not 'no premise'. Value uses still need (Z) and alpha = 0, entropy-matching uses still need (EM). Eternal route possibly vacuous (existence of a Dirac state with (Had-K) and (Stat) is open).
- The series' own action (MacDowell-Mansouri) has alpha != 0: repointing the value uses to Wald conflicts with (Z)
  (stored Euler-shift and Hawking-Page results). The store must choose: keep (Z) as a premise-level normalisation or
  drop the Euler term from the entropy (Jacobson-Myers ambiguity). This is a decision, not new.
- Asymptotic quasinormal modes: Motl (2002) gives Schwarzschild asymptotic QNM damping Im omega = kappa(n + 1/2)
  (cited from memory, NOT verified this session); with the split of (Q)'s clause (ii) (relaxation rates
  kappa(k + 1/2)) and BTZ/2D CFT retarded poles at -I 2 pi T(h + n) (Birmingham-Sachs-Solodukhin 2002, from memory),
  the relaxation-rate reading of the numbers is the standard QNM reading at boost weight 1/2. A lead, not tested.

## Proposed text for the open-problem record
op.residue-killing-weights, append: "(4 December 2026, the standard solutions.) The standard objects that carry
kappa(k + 1/2) are the Matsubara frequencies of a KMS state at the Hawking temperature, the same for every array
whatever its real weights (\claimref{synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-
real-time-copy}), so they do not supply the weight clause. The standard entropy does not supply the count unit: the
Noether-charge entropy on a vacuum field is blind to the matter content, and holes whose boundary contents differ only
in the number of arrays per registered unit have the same Wald data while their residues under entropy matching are
1/(2 ln 2) and 1/(4 ln 2) (\claimref{synthesis.area-law-repointed-to-the-noether-charge-entropy}(iii)). The count unit
is still not derived."
op.counted-mode-energy, append: "(4 December 2026.) Given Wald's entropy with vanishing Euler coupling, the label
function 4 pi mu(m)^2 = m ln 2 is the Noether-charge entropy at the label's energy set equal to the counted entropy,
S_W(mu(m)) = m ln 2, and the model's M = 2TS is the Smarr relation of the Fact, which holds only at vanishing Euler
coupling (\claimref{synthesis.area-law-repointed-to-the-noether-charge-entropy}(iv)). So the label's function follows
from the Lagrangian given entropy matching; what remains open is entropy matching itself, which no standard derivation
supplies."

## What would make the target premise a theorem (the maintainer's change, exactly)
Nothing in this result makes the count unit a theorem; it proves the standard entropy cannot. For the area law itself:
repoint the differential uses (coefficient clauses) from synthesis.quarter-from-temperature to
synthesis.imported-wald-noether-charge-entropy (a) via this result's clause (ii)(a); keep quarter-from-temperature for
value uses unless Leon adopts alpha = 0 for the entropy functional; entropy-matching uses stay on (EM) as an explicit
named hypothesis (it is already named "the area-law hypothesis" in the dependants).

## Decisions for Leon
1. Accept synthesis.area-law-repointed-to-the-noether-charge-entropy (proved, transport-absent; no new import).
2. Record in op.residue-killing-weights that the count unit is independent of the Noether-charge entropy (text above).
3. Record in op.counted-mode-energy that the label's function is Wald's entropy written backwards given (EM) (text
   above), so the open item there is (EM).
4. The Euler coupling: for value uses of the area law, either keep (Z) as the normalisation (current practice) or adopt
   alpha = 0 in the entropy functional (then Wald supplies the value too). Recommendation: keep (Z); the series'
   action has alpha != 0 and the stored Hawking-Page and Schwarzschild-de Sitter results already prefer (Z).
5. Optional imports (none made): Gibbons-Hawking 1977 (abstract read at scilit; section of the Schwarzschild
   evaluation not confirmed), Jacobson 1994 gr-qc/9404039 and Susskind-Uglum 1994 hep-th/9401070 (abstracts read on
   arXiv), if the Reading's one-loop/induced-gravity paragraph is to become a theorem.
6. Cited from memory, not imported: the Iyer-Wald structure of the Noether charge for spinor fields (spinor remark);
   Motl 2002 asymptotic QNMs and Birmingham-Sachs-Solodukhin 2002 (unexpected link only).
