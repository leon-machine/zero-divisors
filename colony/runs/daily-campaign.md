# Daily campaign, 13 December 2026 to 2 January 2027

Leon, 13 December 2026: "For the next three weeks set up a daily task to tackle outstanding problems and new
ideas in the physics graph. Tackle 3 ideas at a time. Look for promising routes, cross-pollinations, and
consider ideas from outside the graph. Work towards resolving the biggest, most impactful ideas long term. The
usual validation should occur and pull requests created."

This file is the campaign's memory. Each day's run reads it first and updates it last. Runs are
colony/runs/YYYY-MM-DD-daily, one pull request per day, titled "Daily run YYYY-MM-DD: ...".

## Long-term threads, ranked by impact (ranking of 14 December, kept on 15 and 16 December; revise when the picture changes)

1. Einstein's equations from the field theory (op.einstein-from-the-field-theory, op.derive-loc-and-r-loc)
   and the gravitational field at null momentum (op.gravitational-field-at-null-momentum, Premise (TT)).
   Why first: it is the series' central claim, that the gravitational and quantum sides are two charts of one
   algebra. Every tested route still needs the whole-stress clause (C'), the bound on derivatives (Q'), and a
   bosonic step for the two free directions ((TT), reduced on 13 December to hypothesis (AF)).
   On 16 December the one-particle mathematics between the storey and (AF) was closed ((H1), (H2), (H4) proved,
   (H3) fixed relative to conventions): on the storey side what is left is the existence of states, which is
   the premise itself, so the Einstein half of this thread now has the more reachable steps.
2. Positivity of values and the Born rule (op.positivity-of-values, op.outcome-selector-premises).
   Why second: the measurement account rests on Premise (P), which is assumed. The open fork is which
   projectors can label a record.
3. The interacting Standard Model as quantum fields (op.qft-non-abelian-gauge-fields,
   op.qft-loops-and-renormalisation, op.qft-bosons-and-the-rung-field). Why third: the dynamics exists at one
   loop under named hypotheses; the interacting charge, two loops and the Higgs sector's one-loop closure are
   open, and each has sharp exact tests.
4. The number N (op.the-number-n). Free on the audited scope; two numbers where the premise has one.
5. The state of the descent and the primordial spectrum (op.descent-state-and-spectrum,
   op.deposit-state-is-hadamard). No mechanism stored; several negative results; the negative settlement by
   two models is the reachable target.
6. The matter asymmetry (op.matter-asymmetry-origin). Conditional inheritance of B - L is stored; washout and
   completeness are open.
7. The 207 (op.non-gaussian-completion). Needs a selection rule for a non-Gaussian frozen vacuum; no
   reachable daily step found yet.

## Day 1, 14 December 2026 (run 2026-12-14-daily)

Ideas taken.
- I1 (thread 1, idea from outside the graph): Deser's self-coupling iteration carried out in Gauge Theory
  Gravity.
- I2 (thread 2, step on an open problem): the flag-sector form of the record hypothesis at three modes and at
  four.
- I3 (thread 1, cross-pollination): whether the commutator on the conformal spinors is forced by covariance
  and positivity.

Achieved (four new entities, all proved, all transport-absent, all SOUND WITH FIXES by the blind referee,
fixes applied).
- I1: synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density. In the frame
  map e = h-bar^{-1} the gravitational density is a polynomial (degree two in e, at most two in Omega); the
  parts of degree one to four obey d/de_0 L_n = d/df L_{n+1}; the iteration stops after two steps; the frame
  derivative of the density is -det(e) times the contracted Einstein map.
- I2: synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra and
  synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block. At three modes every
  rational ray and frame of a block comes from a flag, so additive flag-sector frequencies are linear. At four
  modes flag sectors span 70 of 72 dimensions and miss e1e2e3e4 and f1f2f3f4.
- I3: synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form. Invariant real forms
  on the conformal spinors are the symmetric part S (signature (4,4)) and the antisymmetric part A of the
  reversion form; a covariant number bracket is the Clifford algebra of S or the commutator algebra of A; a
  positive star form with the whole conformal algebra acting unitarily excludes the first; for the second the
  conformal energy is a sum of squares, |E| >= 1, with the sign of the bracket's constant.

What failed, and why.
- I1 saves no premise. The iteration is Taylor's theorem for any function of background plus field, so it
  needs the hypothesis that they enter through their sum (BG), a choice of stress among those differing by
  identically conserved terms, the bound on derivatives, and matter through the frame map. The registered test
  K1.2 could not fail as worded (the stored stress is defined as the quadratic part of the Einstein map). The
  iteration does not exclude the stored models A, C, D; model D's self-source is the field derivative of a
  cubic curvature density (found, not stored).
- I2 does not derive (P). Dependence of a frequency on the projector alone, across flags, is of the strength
  of the conclusion, and the recording premise grants neither weights nor every rational flag. At four modes
  flag-sector weights do not fix the state: a state and a non-positive functional share all of them.
- I3 does not derive the palatial relation. "A number-valued bracket of one sign" (NB) and "states positive
  for a star commuting with the conformal algebra" (ST) are hypotheses. With the adjoint of a split the
  anticommutator has positive modules; trilinear relations of every order have positive covariant modules.
  (ST) moves the positive norm of (AF) to the storey; it does not remove it. It reaches (AF) only with (SQ),
  the identification of the free part of the gravitational field with the Fock space over the helicity-two
  modules, which is not built.

Kill conditions: K1.1 not fired; K1.2 not fired (could not as worded); K1.3 fired (reduced); K1.4 fired.
K2.1, K2.2 not fired (K2.2 sharpened: coarse sectors need context-independent weights too); K2.3 applied
(relocation); K2.4 second prong fired, first prong not. K3.1 not fired under (NB2), (NB3), (ST), fired outside
them; K3.2 fired; K3.3 reduced, (TT) in no cone; K3.4 not fired.

## Day 2, 15 December 2026 (run 2026-12-15-daily)

Ideas taken.
- I1 (thread 1, step on an open problem, continues day 1's I3): hypothesis (SQ), the free first-order
  curvature against the helicity-two modules of the storey.
- I2 (thread 1, idea from outside the graph): the bound on derivatives from the requirement of no signal
  outside the light cone (the published causality argument on cubic curvature terms, against model D).
- I3 (thread 2, cross-pollination, continues day 1's I2): independence of positivity of values by two models at
  four modes, tested against composition and the premises of other subjects.

Achieved (three new entities, all proved, all transport-absent, all SOUND WITH FIXES by the blind referee,
fixes applied).
- I1: synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point. The
  fifteen conformal generators act on the stored free equation with weight 3; the polynomial solutions carry no
  invariant form for the real algebra; the maps C_t = T_t K_2 T_{-t/2}, t = +-I_4, carry them to rational
  solutions regular everywhere on which H = (P_e0 - K_e0)/2 is t(3 + n) with the stored counts; the invariant
  form is definite on levels 0 and 1 with one free real constant per sign. The one-particle part of (SQ) is
  reduced to (H1) no proper submodule of the storey's modules, (H2) generation, (H3) the units, (H4) positivity
  on all levels. (H5), the existence of states, is untouched.
- I2: synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only (title:
  "Rotation-covariant delay maps on the profile of a plane-fronted field"). A displacement adds any affine
  function to the profile; a covariant linear map from profiles to maps of the two free directions is the
  profile's value plus fourth derivatives, nothing between. Hypothesis (DL): the delay is such a map.
- I3: synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection.
  The functionals with |c| > 1 keep the trace's flag-sector weights under any number of copies and under maps
  that respect the split; one even unitary then a flag record gives (1 +- c)/16; with I_4 a scalar, a product
  of two mode parities gives (1 - c)/4.

What failed, and why.
- I1 does not construct (SQ). The identification needs an element outside the real conformal group (C_t is
  antilinear for I_4); invariance does not fix the sign of the form; a positive form with positive energy on
  both helicities needs units of opposite sign (the photon's assignment, a hypothesis here). The campaign's
  wording of the step was wrong in two places: the counts (n+1)(n+5) are those of one space over span{1, I_4},
  not per helicity, and the compact generator is P - K.
- I2 does not exclude model D and does not derive (Q'). Claim (b) of the run plan (Einstein's delay is
  non-negative against the background cone) is false as worded: the sign is not invariant under displacements
  that grow at large distance. (DL) is a hypothesis for every theory. Model D's coefficient exists only as an
  on-shell amplitude in working notes (work/A/i2_modelD_delay.py: a trace-free map of the fourth power of the
  transverse momentum, not zero), unrefereed; the passage to a delay and Einstein's term in the same
  normalisation are missing. The first wording of the verdict ("excluded under named hypotheses") overstated
  what was filed and was corrected by the referee. The paper of Camanho and others was read only in part,
  through summaries; its four-dimensional section was not reached.
- I3 is not an independence proof. The registered criterion (a list of premises by id and version, each checked
  on both models) was not met: the premise survey was a reading of one-liners. The model is separated from a
  state by a flag record after one even unitary that is not a product of vectors of the split, and nothing
  stored says whether such a map occurs between a system and its record.

Kill conditions: K1.1 not fired; K1.2 not fired as a refutation, fired for the form first asked; K1.3 fired
(second and third prongs); K1.4 reduced; K1.5 not fired (helicity one half not run). K2.1 not fired for the
on-shell term, not established as a delay; K2.2 fired; K2.3 not fired for a closed model (argued), conditional
otherwise; K2.4 not fired given (DL), no independent computation; K2.5 not derived. K3.1 not fired as a sign
condition, fired in an unforeseen form (linear readings give c = 0); K3.2 not fired (proved, all copies); K3.3
not met; K3.4 fired twice.

## Day 3, 16 December 2026 (run 2026-12-16-daily; stacked on the day 2 pull request #90, open)

Ideas taken.
- I1 (thread 1, step on an open problem, continues day 2's I1): hypothesis (H1) and the sign in (H3) for the
  storey's helicity-two modules.
- I2 (thread 3, step on an open problem, the first on this thread): the Dirac line's one-loop logarithms at
  gauge parameter one and the third form of the Slavnov-Taylor relation.
- I3 (threads 2 and 3, cross-pollination with an outside idea as prior art, continues day 2's I3): the stored
  interactions against the non-positive functionals of four modes.

Achieved (four new entities, all proved, all SOUND WITH FIXES by two blind referees, fixes applied).
- I1: synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-
  curvature (title: "Storey helicity modules match tube-point spaces: (SQ) reduced to (H5) and three open
  items"). (H1) by Euler's identity (the sum of raising times lowering elements is the product of the two
  number elements; no form used), a uniqueness lemma, (H2) at every degree (so the count (n+1)(n+5) holds for
  every n), (H4) at every level, and (H3) relative to stated conventions: storey charge +2 is the tube-point
  space of -I_4, charge -2 that of +I_4; the positive-energy unit -I_7 goes to +I_4 and -I_4 on the spaces of
  +I_4 and -I_4. Transport-convenient.
- I2: synthesis.dirac-line-one-loop-logarithms-at-gauge-parameter-one-and-the-contracted-vertex-identity.
  Given the loop rules extended to a Dirac line (Hypothesis (RD)): F_2 = C_F, mass term 4 C_F, FV = (C_F -
  C/2) + (3/2) C, so FV - F_2 = C = GhV - Gh_2 = V_3 - G_2; the vertex contracted with its momentum as an
  exact identity of integrands with the mass. Transport-absent.
- I3: synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes (the model
  coupling of a record that the stored theorem writes by hand is a rational rotation of grade four, carries a
  flag atom to a pattern and its complement with weight (1 +- c)/16, and with the rotors of the split
  generates all 56 antisymmetric even elements; with I_4 a quarter-period phase flow does the same; bilinear
  maps keep a bound of 1/32) and synthesis.stored-contact-term-with-the-unit-against-the-unseen-form-at-four-
  modes (with I_4 the exchange part of the stored contact term is the stored scattering amplitude; rational
  rotations give a negative weight on an atom of the standard flag; Lie closure 127 with the split bivectors,
  26 of 36 with the phase flows alone).

What failed, and why.
- I1 builds no explicit map from states to fields: the match is through the uniqueness lemma. K1.4 fired: the
  stored mode functions of the attachment do not fix the sign in (H3), and the sign is decided only relative
  to conventions; with the stored orientation the storey's charge is minus the field's helicity (a decision
  for Leon). Three items stay open beside (H5): completeness of the two spaces, the ratio of the two constants,
  the match with the form of (AF). The entity inherits (J3), (Q) and (KF) in its conditions through pins,
  unused.
- I2 derives no loop rule: (RD) is a hypothesis, its functional form argued. The last two terms of the
  contracted identity are not identified with one-loop functions of a ghost and a Dirac line, so no full
  identity is claimed. Gauge parameter one only. The Dirac triangle 4/3 T was not recomputed by either side.
- I3 derives nothing. Both results reduce positivity on four modes to hypotheses that are not stored: (W) the
  weight of a record after a map u is the functional on u E u^dagger, with (M) the model coupling occurs before
  records, or (D) the contact term acts before records. For the record coupling the value read is interference
  across the record, which the recording premise calls inaccessible in the recording limit, so (M) concerns
  records of finite length. The step from the ranks to positivity on the even subalgebra is argued. The
  contact term generates a map only with the unit I_4. The day's question as first posed (search the gauge
  couplings of thread 3 for a quartic one) was answered from thread 2's own entities and from the contact term.
- Process: the constructive attacker read no paper in session; its findings file held only its plan until the
  end, so the adversarial attacker could not check its results midway.

Kill conditions: K1.1 not fired; K1.2 met; K1.3 not fired ((TT) in no cone); K1.4 fired; K1.5 not fired (the
test finds the submodules of four reducible controls); K1.6 met after the referee's title. K2.1 not fired
(three routes); K2.2 not fired (the agreement at C = 0 is built into (RD); the values 1 and 4 are the
comparison); K2.3 applied, no dependence; K2.4 not fired (the Dirac triangle not recomputed); K2.5 met. K3.1
not fired for the record coupling and the contact term, fired for maps commuting with the unseen element;
K3.2 not fired as worded; K3.3 met as "reduced"; K3.4 fired for bilinear maps with the unit and for the contact
term with the phase flows alone, not fired with the split bivectors; K3.5 not fired.

## Next steps per thread

Thread 1, Einstein (first in line for day 4; untouched on day 3).
- Einstein's cross term (plane-fronted component times a wave of the two free directions) in the normalisation
  of colony/runs/2026-12-15-daily/work/A/i2_modelD_delay.py. By the stored classification with (DL) it must be
  a multiple of the identity: a direct test of (DL) in the one theory where the answer is known, and the
  "proves too much" test (K2.4 of day 2) that was not run.
- The eikonal step in geometric algebra: from the on-shell term to a delay, with the term in the derivative of
  the front handled. With it and the item above, file model D's coefficient.
- The characteristics of model D's equations linearised on a plane-fronted field.
- A class statement in place of one model: within (DL), does every conserved self-source with a length have a
  nonzero fourth-derivative coefficient?
- Read the four-dimensional section of Camanho and others (not reached on day 2).
- From day 1, still open: whether (BG) follows from gauge covariance of the stored definition; uniqueness of
  the self-source within the derivative bound; the density with the pseudoscalar part of the curvature
  contraction.
Thread 1, the storey and (TT).
- The explicit map on the five lowest states (state to field), checked against the first raising element. It
  gives the constant of the stored two-point function on the tube-point spaces.
- The ratio of the two constants of the form: is it fixed by a stored map that exchanges the helicities? One
  exact computation with the reciprocal or the reflection of e_-.
- The match with the form of hypothesis (AF) across momenta.
- Completeness of the two spaces among the solutions of finite invariant norm: needs a topology; probably an
  import after reading (Gross 1964; Jakobsen and Vergne 1977, both from memory).
- A small companion: (H1) fails for a bracket of order two (the free module has 8 singular vectors at level
  one for helicity two; in work/B of day 3).
- (H5), the existence of states, is where this half now stands; it is Premise (TT)'s content at first order.
  The candidate source is the storey premise of day 1 (decision 1 of day 1; decision 1 of day 3).
- From day 1, still open: the trilinear scope statement (Green's ansatz of order p on the conformal spinors).
Thread 2, the Born rule.
- (W) carries the four-mode question now. Look for a stored statement of how values are carried by a map that
  does not presuppose (P); finish the survey of the measurement entities (three were read by title only).
- Does any stored result say that an interaction of the field theory acts between a system and its record
  ((D))? Derive the model record coupling from the stored contact term or the pair-hopping term, or keep it a
  named hypothesis.
- The value of the unseen form on the stored final state of system and record against the stored interference
  element (both 24/25 at the stored 3/5, 4/5): general alpha, beta; then six modes with two record pairs.
- The exact cone of functionals non-negative on all images of flag atoms under bilinear maps with the unit
  (the dual of the cone over the quadric of four modes).
- Odd elements and five modes. The premise table of day 2's K3.3 stays gated on decision 3 of day 2.
Thread 3, the interacting Standard Model.
- The three-quantum vertex with one contracted leg at the level of the integrand, by the pattern of the Dirac
  identity of day 3 (the open item of the 9 December result).
- The kernel of a ghost and a Dirac line, to turn the contracted Dirac identity into the full one.
- The Dirac vertex at a general gauge parameter: the self-energy is xi C_F (working notes of day 3); expected
  for the difference C(3 + xi)/4 (from memory), a sharp test off gauge parameter one.
- The Dirac triangle 4/3 T by the second-variation route (the one stored number neither side recomputed).

## Backlog of candidate ideas (one line of reason each)

- Thread 3: two-loop vacuum polarisation by extension of distributions, sharp test beta_1 = 4 (record item;
  exact arithmetic; scheme independent).
- Thread 3: the one-loop mass of the normal pair with finite parts (decides the restated gravitational-variable
  clause beyond the leading logarithm; shared by threads 1 and 3).
- Thread 3: one-loop Slavnov-Taylor identities with one contracted leg and for vertices, at gauge parameter one
  (the open item of the 9 December result; exact sums over the 24 roots of D_4). Day 3 did the Dirac vertex at
  the level of the integrand; the three-quantum vertex and the broken phase remain.
- Thread 3: the current algebra of the gauge factors along a generator beyond the band (Sugawara parts are
  stored; the interacting charge is the open item).
- Threads 2 and 3, cross-pollination found on day 2, taken on day 3: a quartic coupling among fermion modes
  separates the non-positive functionals of four modes from states. The stored contact term and the stored
  model coupling of a record both supply one; what is not stored is that either acts before a record.
- Threads 1 and 3, found on day 3: the orientation bit is the sign between the storey's charge and the field's
  helicity; the stored frequency-sign result says its identification with the handedness of the doublets is
  assumed. The day 3 dictionary computes that identification at helicity one and two: a possible step on that
  "assumed, not shown".
- Thread 2, found on day 3: the unseen form of four modes is the stored quadric of four modes
  (note.one-relation.where-exhaustiveness-first-fails-4-quadric) read with the adjoint; "flag records do not
  see it" and "entanglement as mismatch of Witt decompositions stops being exhaustive at four modes" are one
  fact. Worth one stored sentence once Leon agrees the pointer.
- Threads 1 and 2, found on day 3: in both the storey result and the four-mode results a bilinear algebra
  leaves something invariant and one statement about a quartic or exchange term decides irreducibility.
- Threads 1 and 2, cross-pollination found on day 2: the unseen element f1f2f3f4 turns the reversion into the
  adjoint of the split; day 1 found the same pair of forms on the conformal spinors. "Which premise supplies
  the split" and "is f1f2f3f4 a record label" are one question at four modes.
- Thread 1, found on day 2: "why weight 3". The stored equation is exactly the condition that makes the
  invariant form semi-definite at level one (the module sits at the unitarity bound); a one-line test that
  could be stored with the every-helicity theorem.
- Thread 1, found on day 2: a polarisation-dependent delay is an exchange of the two helicities (weight four
  under transverse rotations). "No exchange of helicities at first order in a plane-fronted field" as a
  candidate for the bound on derivatives (decision 9 of day 2).
- Thread 2, found on day 2: the stationary states at the window resonance 1 + 7 = 3 + 5 of four modes against
  the line of functionals 1 + c f1f2f3f4 (not computed).
- Thread 5, outside idea: the spectrum as a response (holographic cosmology, McFadden and Skenderis; Afshordi
  and others 2017). A quick flag to check first: the stored stress two-point count 296 against what the
  published fits need. Ends at once if the count is far too small.
- Thread 5: negative settlement by two deposits that satisfy every stored premise and differ in band data
  (record item of 24 November; partly done on 30 November).
- Thread 4: re-read hawking.helicity-lift-joints-itemised against version 5 of (J3) (a dependency the record
  flags; routine but blocks the mode-space side of the six claims on N).
- Thread 4, cross-pollination: on the Clausius route a vacuum value of the rung potential shifts the source
  by a multiple of the identity and is absorbed in the integration constant; make the argued remark of
  30 November a reviewed result with the phase-transition caveat (only differences of vacuum values gravitate).
  Partly stored already (synthesis.einstein-route-makes-n-initial-data); small.
- Thread 6: washout of B - L through the Majorana element with and without Premise (R) (record item (b)).
- Thread 1: the modular flow of the matter field theory as the source of (N+) and (Loc) (record item; no
  daily step identified yet).
- Thread 1, cross-pollination noted on day 1: I1 and I3 of day 1 have one shape. In both, the nonlinear or
  quantum structure follows only after a statement that two things enter through one object (background plus
  field; one bracket on the conformal spinors). Ask whether the field-space premise (FS) can be stated so that
  it covers both.
- Thread 7: no step identified; revisit after op.pair-sector-current.

## Decisions waiting for Leon

From day 3 (pull request #91, "Daily run 2026-12-16"; answer in a comment there):
1. Thread 1: put the storey premise of day 1 forward as the candidate source of the existence of states now,
   or after the two exact computations (ratio of the constants, match with the form of (AF))? Recommendation:
   after the two computations.
2. Conventions: record that under the stored orientation the storey's charge is minus the helicity of the
   attached field and that -I_7 is the storey's unit of positive energy (this carries decision 6 of day 2), or
   reverse the orientation of the attachment. Recommendation: record it.
3. A marked note in hawking.helicity-lift-joints-itemised and hawking.homogeneity-ordering-shift, which call
   the storey's charge "the helicity" with no orientation named. Recommendation: yes.
4. Name Hypothesis (RD) beside (R) in the record of op.qft-non-abelian-gauge-fields. Recommendation: yes.
5. Name hypotheses (W), (M) and (D) in the record of op.positivity-of-values, none adopted. Recommendation: yes.
6. Day 2's decision 4 ((QF), only maps sending flags to flags before a record): it cannot hold together with
   the stored model coupling of a record, nor with (D). Recommendation changed to: do not adopt it.
7. Day 2's decision 3 (the reading of the recording premise): read as vanishing interference in the recording
   limit, (M) holds for records of finite length only. Recommendation unchanged, with that consequence recorded.
8. Day 2's decision 5 in a sharper form: can a record be read in a rational flag after the phase flow of two
   mode numbers for a quarter period, with the unit I_4? Recommendation: decide it in this form.
9. The record coupling: a named premise about records, or to be derived from a stored interaction?
   Recommendation: a named hypothesis now; its derivation from the contact term a recorded item.
10. Ask for a self-contained storey side in the day 3 storey result, which would remove (J3) and (Q) from its
    conditions? Recommendation: yes, in a later pass.
11. Wording-only pointers in six stored entities (listed in the day's report). Recommendation: yes.
12. Tooling, for colony/BRIEF.md: check the past cone of every candidate pin by id at limit 5000 before
    pinning. Recommendation: add.

From day 2 (pull request "Daily run 2026-12-15"; answer in a comment there):
1. The cone of the requirement of no signal outside the light cone, beyond first order: the cone of matter,
   the fastest characteristic cone, or open. Recommendation: say that the background's cone is not meant beyond
   first order, and choose the cone of matter.
2. Einstein record: name (DL) as the next thing to prove and reword the attack item of 30 November.
   Recommendation: yes.
3. The reading of the recording premise (labels only, or vanishing interference between recorded atoms).
   Recommendation: vanishing interference; no independence statement on the four-mode family then.
4. Name hypothesis (QF) (only maps sending flags to flags between a system and its record), neither adopted nor
   rejected. Recommendation: yes, and test it against the stored interacting couplings.
5. Can a record label a mode made of two generators of one sign with the unit I_4 (or J of rule U2)?
   Recommendation: decide before more work on five modes.
6. Conventions: the unit of a one-particle space of positive energy is +I_4 on positive helicity and -I_4 on
   negative helicity; the duality rotation by I_4 is the storey's helicity generator, not its unit.
   Recommendation: yes.
7. A stored statement of (H1) once proved with a check. Recommendation: yes.
8. Import Mack 1977 for (H4), after reading. Recommendation: only if the Gram formula is not proved in the
   series' terms first.
9. "No exchange of the two helicities at first order in a plane-fronted field" as a named candidate for (Q').
   Recommendation: one more day's test first.
10. Wording-only pointers in five stored entities (listed in the day's report). Recommendation: yes.
11. Tooling: a layer-4 cache file per Python version. Recommendation: yes, through an issue.

From day 1 (pull request #86, merged without comments; still open):
1. Storey premise. Adopt "the algebra generated by the conformal spinors is a star algebra with a number
   bracket of one sign, with states positive for a star that commutes with the conformal algebra"? It would
   make the imported palatial relation a consequence and carry the positive norm of every attached field.
   Recommendation: not yet; after day 2 the field side of (SQ) is explicit and (H1), (H2), (H4) are finite or
   standard, so complete (H1) and the explicit map first.
2. Record "order one" ((NB1), a number-valued bracket) as a named hypothesis in the note of
   field-theory.twistor-attachment. Recommendation: yes.
3. Conventions: one sentence, the sign of the bracket's constant c is the relative sign of I_7 and right
   multiplication by I_6 and is the sign of the conformal energy; the stored attachment has c > 0.
   Recommendation: yes.
4. Einstein record: mark the attack item of 24 November (self-coupling) as closed with outcome "reduced", and
   name (BG) beside (Q') and (C'). Recommendation: yes; (BG) named separately, since it and (FS) are not shown
   to imply one another.
5. Add to the stored four-models result the sentence that model D's self-source is -2 times the field
   derivative of (1/3) Tr(R[h]^3), with the 256-sample check (a new sentence in a clause; version raised).
   Recommendation: yes.
6. Born record: word the record hypothesis as (FF) (frequencies on flag sectors, a function of the projector
   alone, additive within each flag); do not extend the recording premise to say every rational flag is the
   flag of a measurement; keep the flag-sector form as a statement of what records can see, not as a
   replacement for (P). Recommendation: as stated.
7. Import the lemma on two quadratic forms (Finsler 1937, non-strict form), after reading the source, so that
   "a non-negative flag-sector weight of four modes is the restriction of a state" becomes a clause.
   Recommendation: import after reading; until then it stays argued.
8. A stored companion on trilinear relations (order p) once its check on the conformal spinors is written.
   Recommendation: yes; planned for a coming day unless you say no.
9. Pointers in four stored entities (wording only): field-theory.twistor-attachment,
   synthesis.attachment-conformal-energy-is-generated-by-z, synthesis.second-order-stress-of-the-first-order-
   gravitational-field, synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on.
   Recommendation: yes.
10. Tooling note for the brief: a circularity check with the cone tool is made by id at limit 5000; restated
    Facts carry the status proved. Recommendation: add to colony/BRIEF.md.

Still open from run 2026-12-13-tt-top-down (pull request #83, merged without comments): its decisions 1 to 6
((TT)'s wording; one postulate covering the photon and this mode; an energy hypothesis; two imports; relabel
clause (vi) as proved; restate the statistics theorem for every degree). Day 1's decision 1 is a candidate
for its decision 2. The decisions of the three runs outside the campaign (pull requests #87 and #88, merged
without comments; #89, open on 15 December) are in their reports.

## Notes for later runs

- The layer-4 cache in the repository is keyed to another Python version than the workspace's (3.13), so a
  full `tp check` reruns every check: about two hours on two CPUs, longer with agents running. Its log stays
  empty until it ends. Do not start it before the attack round (the advice of day 1, withdrawn: see the next
  note).
- The workspace can restart in the middle of a run (it did on day 2, after about 108 minutes of a whole-store
  check, and nothing of that check was kept because the layer-4 cache is written only at the end). Files in the
  clone survive a restart; processes do not. So: commit and push the branch as soon as the fix round is over;
  and run the whole-store check through colony/runs/2026-12-15-daily/work/resumable_check.py with TP_L4_CACHE
  set to a file outside the repository (python3 <that file> check --store store --keep-going --author leon).
  It saves the cache every 40 entities, changes no toolkit file, and a rerun after a restart replays what is
  saved. One whole-store check of the final tree is enough when no existing entity changes: compare its
  warnings with the last run's final-check.log instead of running a baseline first. On day 2 it took 107
  minutes with nothing else running. All commands share 8 GB of memory: do not run a whole-store check while
  two attackers are also running gates.
- WebFetch refuses constructed arxiv.org/abs URLs; ar5iv links returned by WebSearch work. The fetch tool
  summarises about 100000 characters per call, so a long paper is read in parts and paraphrased, not quoted.
  A referee agent's fetch can be refused; do not make a referee's point depend on opening a paper.
- The cone tool truncates at its default limit and must be read by id, not by status. It returns a list.
- A pin used only for notation brings its whole past cone: make the setting self-contained and put the entity
  in lineage.motivated_by (done on both days after the referee asked).
- State a registered claim about a sign only against a stated reference: day 2's claim (b) of I2 was false as
  worded.
- Pull request #89 (not a daily run) was open on 15 December and rebuilds site/ and the lock too: whichever is
  merged second needs main merged in and the site and lock rebuilt.
- Day 3 started the whole-store check in the first minutes, through the wrapper of day 2 with TP_L4_CACHE in
  /home/claude/l4cache (outside the clone), and let it run under the attack round, the referees and the fix
  round. It is slow under that load but the close-out then needs only an incremental check of the new
  entities. One scratch computation of an attacker was killed for lack of memory (about 6 GB) during the attack
  round; the check survived. Tell attackers to keep scratch computations under 2 GB.
- Tell the constructive attacker to write results into its findings file as they are reached, not at the end:
  on day 3 the adversarial attacker read that file twice and found only the plan.
- Two referees in parallel (two entities each) took 18 minutes for four entities and recomputed more than one
  referee did on three.
- An id that states a result is checked against what the entity proves: on day 3 one id asserted an argued
  statement and was changed in the fix round (a new entity's id can still change; after a merge it cannot).
- W215 (a proof that never cites a pinned premise) shows only in the store-wide layers 1 to 3, not in lint on
  one entity: run `python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon` (20 seconds)
  right after the fix round.
- On GitHub the required `check` passes in about six minutes. The `guard` workflow has ended in a startup
  failure on every pull request since at least 14 December (it runs from main's copy of the workflow, so no
  pull request causes it and none can fix it); reported to Leon on day 3. Do not spend time on it in a run.
- Day 3's pull request (#91) is stacked on day 2's (#90). If #90 is merged before the next run, branch from
  main only if #91 is merged or closed too; otherwise branch from the head of #91.
- Never run the unit tests with TP_L4_CACHE set: they overwrite that file with the entries of a test store (it
  happened on 17 December while main was being merged into the day 2 and day 3 branches; the cache was
  restored from a copy). Keep a copy of the cache after each whole-store check, and set TP_L4_CACHE on the
  check and build commands only.
- 17 December: pull request #89 was merged, so main was merged into the day 2 branch (#90) and that into the
  day 3 branch (#91); site and lock rebuilt on each. The next daily run branches from the head of the most
  recent open daily pull request as before.
