# attack-HB (run 2026-12-09-promising): cluster H, angle B

Targets: (1) the de Sitter scope of univalence (P): what of synthesis.premise-univalence-outside-the-edge-premise
clause (a) becomes a theorem on the static patch; (2) attack HA's eternal-hole existence route.
Sections 1 to 3 written before any computation.

## 1. Orientation (direct lookups)
- singularity.p-univalence v3 / synthesis.univalence-of-killing-stationary-states-of-the-generator-modes v1 (iii):
  every state of CAR(L^2(R_+, du) x K) invariant under the dilation beta_t is even; holds "on the generators of any
  horizon with an edge on which the Killing flow acts as a dilation". The scoped premise's clause (a) says it "would
  become a theorem under an analogue of (H0), (H2) and of the window reading for the cosmological horizon's
  generators, none of which is stored".
- The store already has the de Sitter field on ONE flat chart as a pure dilation, hb(a) = sigma a,
  sigma = 1 - Lambda Q(x)/12 (mass.de-sitter-scale-frozen-point; synthesis.de-sitter-horizon-translation-is-conformal-
  null-rotation (i), (ii)): the cosmological horizon of one static patch is the background null plane N_n, each
  generator x_perp + s n for all real s lies in the chart, the Killing flow is the background boost n^m, the physical
  affine parameter is lambda = s/sigma(x_perp). So unlike the Schwarzschild case no new gauge is needed.
- synthesis.weyl-flat-fields-need-no-scaling-limit-premise... (iii): the conformal vacuum of the massless Dirac field
  restricted to a null generator is the null vacuum in the physical affine parameter exactly on de Sitter and flat
  fields. So a candidate stationary Hadamard state EXISTS in the store for m = 0 (this is what the eternal hole lacks).
- synthesis.imported-de-sitter-invariant-hadamard-state-unique (Allen 1985): scalar only. No Dirac Bunch-Davies Fact.
- Kay-Wald Fact (synthesis.imported-kay-wald-uniqueness-and-no-go v1): stated "for the linear scalar field"; clause
  (b) itself says the Kerr argument "may not extend to Dirac fields".
- Record mismatch: RUN.md lists op.positivity-of-values for this target. That record is about the OTHER (P)
  (positivity of values, synthesis.premise-positivity-of-values); it mentions univalence only in its parity item. The
  record that carries the univalence scope is op.r-premises-external (its 4 December paragraph and entity list name
  the scoped premise). I file under op.r-premises-external and say so under Decisions.

## 2. Routes
1. The problem's own (stationary route on the dilation gauge). In hb = sigma: (H0_Lambda) the static flow of a patch
   is the background boost at rapidity H t with its rotor; on N_n it should act on the generator field as
   beta_t(psi(lambda, y)) = e^{Ht/2} psi(e^{Ht} lambda, y), kappa = H, trivially on transverse labels. Then the stored
   univalence theorem (iii) gives evenness of every flow-invariant state and of every time mean, with no Hadamard
   or KMS input; with (Had) near the edge the stored abstract theorem gives the null vacuum and the KMS state at
   2 pi/H (continuum form of (R_Lambda)); existence by the conformal vacuum at m = 0. Delivers: clause (a) of the
   scoped premise reduced to the window reading for this horizon plus stationarity of the series' state. Needs: flux
   trace isometric on N_n for the de Sitter field (stored for flat null planes; conformal transfer at m = 0; m > 0 to
   be examined). Fails if a generator leaves the chart, the flow moves transverse labels, or sigma varies on a generator.
2. Cross-subject (KMS uniqueness). The Bunch-Davies state is KMS on the patch; the grading commutes with the flow, so
   omega.alpha is KMS at the same period; uniqueness of the KMS state (singularity.kms-uniqueness-factor) gives
   omega.alpha = omega. Delivers evenness only for the thermal state and needs strictly more than route 1.
3. Own, adversarial (the finite object). The scoped premise's clause (a) is about finitely many tower copies of the
   completed pair with free |J| and free omega_j. On that object alone stationarity under the phase flow gives
   evenness only if no signed odd sum of the omega_j vanishes (stored (v)(c)). So ask: does anything stored on the
   de Sitter side fix the windows (|J|, omega_j, the reading of ladders on the generators)? If not, the residue is
   exactly a window reading for the cosmological horizon, and kill condition H2 fires in that restricted form.
   Also test the observer and tube-point data: is (H0_Lambda) the same for every patch and independent of rho?
Chosen: route 1 for the theorem, route 3 to state the residue exactly; route 2 only as a remark.
Reason: route 1 uses the least (stationarity alone for (P)) and reuses two stored theorems word for word.

## 3. Kill conditions (registered before computing)
- H2 (the run's): the static patch needs a datum (choice of observer, tube-point scale rho, a pre-ascent state) the
  stored premises leave free. Tests: (a) kappa and the dilation law independent of the patch and of rho; (b) the
  existence state invariant under the flows of ALL patches; (c) whether the ladders of the cosmological boundary
  modes can be placed on the generators without a new reading.
- HB1: (H0_Lambda) fails: sigma is not constant on generators, or the flow acts on transverse labels or on the
  fibre other than by the weight e^{Ht/2}.
- HB2: at m = 0 the conformal vacuum on a generator of N_n is not the null vacuum in lambda with the labels the
  flow fixes (a Schwarzian or a label-dependent factor survives). Then existence is not supplied by the store.
- HB3: the carrier state omega_N is not defined for m > 0 (flux trace on N_n only a contraction); then the massive
  case is stated for m = 0 only, or conditionally.
- HB4 (attack on HA): the Kay-Wald Fact as stored covers the Dirac field, or a published proof that the spin
  one-half Hartle-Hawking-Israel state exists and is Hadamard is found; either would make HA's construction prior art.

## 4. Results (labelled)

### 4.1 Filed
synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state (v1, status
proved; extraction.open_problem op.r-premises-external; transport-absent). Gates: lint 0 errors 0 warnings; checkone
5/5; mutants ok on all five functions (no W413); check4 0 errors, pass. No imports filed. No second entity.
Setting: the stored de Sitter field hb(a) = sigma a on D = {sigma > 0}, horizon N = background null plane through
the origin, lambda = s/sigma(y), free Dirac field of mass m_0 >= 0, class generator field psi_N.
- (i) PROVED: D is globally hyperbolic with Cauchy surface x.e_0 = 0 (three-line argument with the two spacelike
  sheets of Q(x) = 4/H^2); the wedge and every generator of N for all s lie in D; sigma is Lorentz invariant.
- (ii) PROVED, COMPUTED: the static flow is the background boost with a CONSTANT rotor; Killing norm H rho/sigma <= 1,
  equal to 1 only on the free-fall orbit H rho = 2 (acceleration rho^-2 (1 - H^2 rho^2/4) x recomputed here, so the
  tube-point theorem, whose cone holds an indifference premise, is not pinned). kappa = H; no other scale.
- (iii) PROVED, COMPUTED: (H0) for the cosmological horizon with no premise: alpha_t psi_N(lambda, y) =
  e^{Ht/2} psi_N(e^{Ht} lambda, y), exactly on every mode. HB1 NOT FIRED.
- (iv) PROVED: the flux trace on N is isometric (edge CAR from the stored scaling-limit theorem, carried by the flow;
  compact transverse supports since the edge is a plane here), so every state of the field induces a carrier state.
  HB3 NOT FIRED.
- (v) PROVED, for EVERY state (no class, no Hadamard, any mass): invariance under one alpha_delta gives evenness on the
  generators; time means of any state are even at rate 2 ||A|| sqrt(tau/T), tau = H^-1 ln(b/a).
- (vi) PROVED given (Had-Lambda) and (Stat): omega_N is the null vacuum; exterior half KMS at 2 pi/H, unique; the
  continuum content of (R_Lambda) on window ladders of the continuum.
- (vii) PROVED: at m_0 = 0 a state with both hypotheses exists inside the store, the conformal vacuum (D psi =
  sigma^{5/2} grad chi; Hadamard by the stored Weyl-flat theorem; invariant because the flat kernel is rotor covariant;
  restriction to N computed directly to be the null vacuum in lambda). HB2 NOT FIRED. For m_0 > 0 existence is prior
  art (spinor Bunch-Davies), looked up but not imported (see Decisions 4).
- (viii) PROVED given the named reading (W_Lambda); mirror sentence ARGUED: what is left of the scoped premise.

### 4.2 The scoped premise, exactly what is left
synthesis.premise-univalence-outside-the-edge-premise v1 has clauses (a) cosmological horizon (mirror included) and
(b) a state at one time / a finite mode algebra taken alone (the pre-ascent and descent-lift cases).
After this result:
- (a) is no stronger than: (W_Lambda) the boundary modes (v_j, v_j^*) of the cosmological horizon are read as ladders
  a(f_j), a^*(f_j) of orthonormal vectors of L^2(R_+, d lambda) x K in the restricted state omega_N [analogue of (W1),
  (W3) of the window reading], TOGETHER WITH either invariance of the field's state under the static flow for one
  delta != 0, or omega_N being a limit point of static-time means. Nothing about quasi-freeness, Hadamard form,
  temperature or period is needed for evenness. For the mirror tower the same, if its modes are read on a Dirac field
  on the same gravitational field (argued).
- (b) is untouched and cannot be reached by this route (stored sharpness: on N modes the permutation-invariant state
  with Majorana values N^{-1/2}). It stays the even-extension normal form. So the premise shrinks to (b) plus a
  READING for (a); the reading is a new postulate if adopted (Leon's decision), of the same kind as
  synthesis.premise-window-reading-of-the-atom-ladders.

### 4.3 Kill condition H2 (the run's): verdict
- Choice of observer: NOT a free datum. (H0) and kappa = H are the same for every static patch (Lorentz rotors are
  symmetries of the field on this chart; the other patches by de Sitter symmetry, beyond one chart). At m_0 = 0 the
  existence state is invariant under the flows of all patches through the origin at once.
- Tube-point scale rho: NOT a free datum. It enters only as the orbit that normalises Killing time (unit norm,
  maximal norm, free fall: all three single out H rho = 2), fixed by the field.
- Pre-ascent state: does not enter.
- FIRED in one restricted form: the finite boundary-mode object (|J|, omega_j free in its definition) is tied to the
  generators only by a window reading that is not stored for this horizon. That is the residue (W_Lambda). It is the
  same kind of datum the hole case already carries as an adopted premise, so this is parity with the hole, not a new
  obstruction.

### 4.4 Record mismatch
RUN.md attaches op.positivity-of-values to target (1). That record concerns positivity of values (the other (P)).
Nothing here bears on it beyond what its parity item already says; I did not work on it and filed under
op.r-premises-external. No kill condition of that record was tested.

## 5. Attack on HA (read attack-HA.md at midpoint: plan only; read HA's drafted entity
synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons at formal
level before finishing; I did not read its check)
Questions set by the run:
1. Does the stored Kay-Wald Fact cover the Dirac field? NO. synthesis.imported-kay-wald-uniqueness-and-no-go v1 is
   stated "for the linear scalar field"; its clause (b) itself says the Kerr argument "may not extend to Dirac
   fields". Kay's review (arXiv:2308.14517, read through a summarising fetch on 9 December, first 100000 characters)
   presents Kay-Wald, Sanders and Gerard for the Klein-Gordon field and reports for Dirac only a
   Hartle-Hawking-Israel-like state on Kerr whose Hadamard property "seems to still be unknown". So no stored or
   verified result gives uniqueness or existence for Dirac on Kruskal. What the store has for Dirac is its own
   theorem: uniqueness of the RESTRICTION to the horizon N (Kruskal theorem (v)), which is weaker than uniqueness on
   the field algebra (data on N, or on N and N' together, do not span the exterior one-particle space orthogonally;
   this is Kay and Wald's "large subalgebra" caveat in the store's terms). HB4 NOT FIRED.
2. Is the spin one-half Hartle-Hawking-Israel state known to be Hadamard? Not found. Looked up 9 December: Gerard,
   arXiv:1806.07645 (abstract: Klein-Gordon only, stationary bifurcate horizons); Sanders arXiv:1310.5537 and
   Gerard-Wrochna arXiv:1608.06739 (titles and the earlier run's reading: scalar); two further searches for a Dirac
   version returned none. Agrees with HA: the residue is one microlocal statement (HA's (HHI-D)).
3. Is the store's (Stat) the stationarity of that state? YES. (Stat) is invariance under alpha_t psi(x) =
   U_t~(x) psi(f_t(x)), the spinor lift of the Killing flow by the boost rotor, a genuine one-parameter group (no
   sign ambiguity: the group is non-compact); the double-wedge state is invariant under exactly this group, in all
   four regions. The fibre weight continued to the full Euclidean period is -1, the antiperiodicity a Fermi field
   needs; no mismatch.
Objections to HA's entity (for the referee and the fix round):
 a. COMPLETENESS OF THE FAMILY (computed, work/HB/phase_family.py). The sign epsilon = +-1 is not the whole freedom.
    C = [[c, -z I s W], [conj(z) I W s, 1 - W c W]] is a self-adjoint projection commuting with u_t for EVERY unit
    number z of span{1, I} (and for z a unitary function of h_+): all are pure, gauge-invariant, quasi-free,
    Killing-stationary and KMS at beta on both wedges; z changes by a gauge rotation of ONE wedge. On the horizon the
    fibre symbol is [[c, z I s], [-conj(z) I s, 1 - c]], equal to the null vacuum's only at z = 1 (checked exactly at
    five rational points of the circle and three values of e^{-pi w}). So clause (vi) should read "for every such z
    other than 1 (in particular epsilon = -1) the state is not Hadamard at S", and "a double-wedge state with (Had-K)
    exists iff omega_* has it" is true for the larger family too; as written a reader may take two signs for the
    full list. In particular the bare geometric lift (z I = +-1, the reflection without the unit) is excluded: the
    factor I in the cross block is forced, and it must be the unit of the one-particle space (right I sigma_3 for
    m_0 > 0), not left I_4, which acts with opposite signs on the two helicity halves of the fibre (stored Kruskal
    theorem (iii), parenthesis). HA's entity has the right factor; it should say that it is forced.
 b. WHAT (v) BUYS. Clause (v) shows the carrier clauses of (H_E) are met by a bulk state. It does not make clause
    (v) of the Kruskal theorem non-vacuous (that needs (Had-K)); HA says so. (H_E) v3's sentence "if none exists,
    this case of the premise is vacuous" should be replaced, not deleted: the carrier-level conclusion is realised;
    the Hadamard hypothesis is realised if and only if (HHI-D).
 c. A TEST BED FOR (HHI-D). On the de Sitter field at m_0 = 0 the statement corresponding to (HHI-D) is TRUE by my
    clause (vii): a Killing-stationary Hadamard Dirac state across the edge exists (the conformal vacuum), and its
    restriction to the horizon is the null vacuum. If HA's formulas (same W = sigma-lift of the reflection through
    the edge, same cross block -I s W) are run on the dilation gauge they must reproduce the conformal vacuum on N;
    by the flat Bisognano-Wichmann theorem for the Dirac field (cited from memory, not stored) the flat vacuum is
    the double-wedge state of a flat wedge. This checks the sign and the unit factor on a case where the Hadamard
    property is known; it does not prove (HHI-D) on Kruskal (argued, not computed).
 d. No error found in (i) to (iv) at formal level: W = sigma psi(rho x) keeps the mass sign and the flux through
    T = 0 (recomputed: -sigma e_t sigma = e_t); the two fibre signs (-1 on N, +1 on N') compensate the exchange of
    future and past halves, so one epsilon serves both horizons (recomputed for N: (sigma)k = k, k sigma = -k).
Verdict suggested: SOUND WITH FIXES (a, b wording).

## Unexpected links
- The de Sitter field is the one stored field with a bifurcate horizon on which a stationary Hadamard Dirac state is
  PROVED to exist inside the store (m_0 = 0). It is the positive control for the eternal-hole residue (HHI-D).
- (R_Lambda): its continuum content is now a theorem given (Had-Lambda) and (Stat), by the same abstract theorem
  that serves the hole; the stored note derives it from (N+) instead. With a window reading (R_Lambda) could be
  restated exactly as (R) version 5 was.
- Unit audit (bridge lead in RUN.md): on this horizon every map used (rotor, displacement, conformal factor) is a
  left multiplication or a real factor, so the result holds with either unit; gauge invariance is for the right
  unit I sigma_3 when m_0 > 0. The one place where the unit matters is HA's cross block (objection a).
- The rotation by 2 pi of the static patch's own rotation group acts on the field as -1, the grading: so a state
  invariant under the (spin-lifted) rotations of the patch is even exactly. This is the stored clause (vi)(b),(d) of
  the univalence theorem with (Rot) realised on the field; as that clause says, it is (P) in other words, not a
  derivation. Not filed.

## Proposed text for the open-problem record (op.r-premises-external; add to "known")
"(9 December 2026, the cosmological horizon.) In the dilation gauge of the de Sitter field the static flow of a
patch acts on the generator field of its horizon as the carrier's boost with kappa = H, exactly and with no premise,
and every state of the Dirac field induces a state of the carrier; so every state invariant under the static flow,
and every static-time mean, is even on the generators, and a state that is also gauge-invariant, quasi-free and of
Hadamard form near the edge is the null vacuum there, KMS at 2 pi/H on the exterior half
(\claimref{synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state}).
At mass zero such a state exists (the conformal vacuum); for positive mass existence is prior art, not imported.
Clause (a) of the scoped univalence premise (\claimref{synthesis.premise-univalence-outside-the-edge-premise}) is
thereby reduced to a window reading for the cosmological horizon, which is not stored, with flow invariance of the
state; clause (b) is unchanged. Open: whether that reading is adopted; (R$_{\Lambda}$) as a theorem given it; the
positive-mass state as an import; fields other than Dirac; the Schwarzschild-de Sitter field."
op.positivity-of-values: no change proposed.

## What the maintainer would change, exactly
1. synthesis.premise-univalence-outside-the-edge-premise v2: clause (a) reworded to "(W_Lambda) and flow invariance
   (or a static-time mean)" with a claimref to the new entity; the sentence "none of which is stored" replaced by
   "(H0) and (H2) are supplied by [new entity] (iii), (v); the reading is not stored"; clause (b) and the refutation
   condition for (b) unchanged; the three dependants under (a) keep their assumes edge (nothing they hold given
   changes until a reading is adopted).
2. If Leon adopts a window reading for the cosmological horizon (new postulate, with a unit clause for I-hat against
   the carrier's unit and the orientation clause): clause (a) leaves the scoped premise; the two de Sitter
   temperature results and clause (iv) of residue-from-mode-entropy move from the scoped premise to uses [new
   entity] + assumes the reading (+ (Had-Lambda), (Stat) as the cosmological case of (H_E), if (R_Lambda) is
   restated too).
3. synthesis.r-lambda-regularity-cosmological-horizon: add to its continuum note that the content follows from
   (Had-Lambda) and (Stat) by [new entity] (vi), without (N+).
4. synthesis.premise-boundary-state-regular-at-the-edge: optional third scope item "(the cosmological horizon)"
   pointing to [new entity] (vi), (vii), and, with HA's entity, the reworded vacuity sentence (objection b).

## Decisions for Leon
1. Accept the de Sitter entity as filed (recommended).
2. Reword clause (a) of the scoped univalence premise to the residue of 4.2 (recommended), and decide whether to
   adopt a window reading for the cosmological horizon as a premise (recommended only together with a restatement
   of (R_Lambda); otherwise leave clause (a) as reworded).
3. The open-problem link in RUN.md: target (1) belongs to op.r-premises-external, not op.positivity-of-values
   (two different premises both called (P)); confirm.
4. Import, after reading the source in full: the spinor Bunch-Davies state for m_0 > 0 (Dappiaggi, Finster, Murro,
   Radici, arXiv:1902.09144, Lemma 2.6, Theorem 2.7, Proposition 4.5, looked up through a summarising fetch; its
   Hadamard property is taken there from Allen and Lutken 1986, which I cite from memory). Not imported now because
   the Hadamard statement is not a numbered theorem of the paper read. Until then clause (vi) is conditional for
   m_0 > 0; clause (v) (univalence) is not.
5. For HA's entity: state the full phase family and that the factor I is forced (objection a); reword (H_E)'s
   vacuity sentence (objection b).
Cited from memory in this file: Gibbons-Hawking 1977; Bisognano-Wichmann for the Dirac field; Allen-Lutken 1986;
the classical theorem on asymptotically abelian graded systems (Bratteli-Robinson vol. 2).
