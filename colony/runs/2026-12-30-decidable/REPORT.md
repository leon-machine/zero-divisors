# Run 2026-12-30-decidable: report

Request (Leon, 30 December 2026): "Take a look at the open problems in the physics graph - look for angles of
attack and try to solve them."

## What was chosen, and why
All 41 open problems and the December run history were read first. Since 30 November about fifteen runs had gone
at the frontier problems (Einstein's equations from the field theory, the number N, the primordial spectrum,
positivity of values, Premise (TT), three consolidating principles) and settled none. This run left those alone
and took the items in the records that are decidable: a definite mathematical question, a computation queued on
28 December and never run, or a premise whose derivation, refutation or independence can be shown by a proof or
a pair of models. Four clusters, eight attackers (Claude Fable 5.2), four blind referees (Claude Opus; two
passes each), one fix round and three short wording rounds, one maintainer agent for the records.

## Outcome in one paragraph
Thirteen new entities (twelve derived, one imported). One success clause is met as written
(op.wall-class-invariant, second exit) and one is met at one loop under named hypotheses
(op.curvature-coupling-across-subjects, last exit). The eigenbundle class is settled in every codimension
except one named residue. Two of the three derivations queued on 28 December are done in part; the third
(Hafner's theorem for Premise (I)) is negative: the theorem does not match the stored collapse model. The
outcome selector's premises are decided only relative to premises that are conditions on the state; that
problem stays open, narrowed to one question of wording. Nothing here uses the transport principle in its
proof: every result is transport-absent as an argument (classical mathematics or standard field theory applied
to the series' objects). No status was changed; those are decisions (below).

## Results by problem (final referee verdicts)

### op.eigenbundle-class-of-degenerations
- synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace. SOUND (second pass).
  Proved: with one more anticommuting generator the rotor (1 + x e_{m+1})/sqrt2 is a global frame, so the class
  vanishes on every module for m = 0, 4, 6, 7 mod 8 and on even multiples of the least module for m = 2, 3 mod
  8; for m = 1 mod 4 the trace over the module of the top power of the Maurer-Cartan form of the clutching map
  u -> u e_1 is a homotopy invariant (continuous homotopies included), additive, nonzero (24 at m = 5, 40320 at
  m = 9), so the class has infinite order, the two least modules have opposite classes, and no multiple of a
  least module is repaired. Uses Stokes' theorem as unstored standard calculus (said in the statement). Left
  open: that the class is nonzero for m = 2, 3 mod 8 from m = 10 (classical periodicity, not imported). The
  mathematics is classical (Atiyah-Bott-Shapiro; the Chern character); what is new is a proof inside the store.
  The orchestrator's lead; it held in all three parts.
- synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension. OVERSTATED at first
  review (one clause), SOUND WITH FIXES at the second, fixes applied. Proved: the two-sided count is at most the
  one-sided count (by three homotopies, not by definition); equal in five named cases, hence on every wall of
  dimension at most five and on the stored walls listed. Not decided: whether they ever differ (needs dimension
  at least six).
- Untouched: the class relative to the whole base.

### op.wall-class-invariant
- synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form. SOUND (second pass). Two tame walls
  on L(4,1) x S^2 (dimension five) with the same dying line, the same ring data in the sense of the success
  clause and the same side (4,2) have rung counts 2 and 3. They differ only in the negative eigenbundle of the
  form induced on the wall (trivial, against the stored codimension-three eigenbundle of the position vector).
  k = 2 proved given the stored Stiefel import; k = 3 proved given the new Euler-class import, stored background
  (G) and the Kunneth formula; the obstruction class (2 in Z_4) recomputed by the referee on another cell
  structure. The referee's verdict: the second exit of the success clause is met as written, so the first exit
  cannot be met as posed. Not shown: that ring data together with that eigenbundle determine k.
- synthesis.imported-euler-class-of-oriented-vector-bundles (Milnor and Stasheff, Section 9 and Theorem 12.5).
  SOUND. Both the author and the referee read the source through a machine summary of a scanned copy; the
  entity says so. An import is the maintainer's decision.

### op.curvature-coupling-across-subjects
- synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point.
  SOUND WITH FIXES, wording applied. Proved given three named hypotheses ((L) the stored flat one-loop formula,
  (A) the gauge-fixed action at gauge parameter one, (Z) the one-loop logarithm read as a local term): the
  departure X from the conformal point obeys 16 pi^2 dX/dt = L X with exact rational coefficients; the
  conformal point is fixed at one loop, for gauge and fermion loops only when the kinetic and curvature terms
  are both taken; the couplings to Re Q and Im Q are generated when both family couplings are present. The
  one-doublet limit agrees with the literature (arXiv:1707.03415 (3.5), arXiv:1407.3141 (7), both looked up).
  Computed only, on the branch with the quartics at the D-term point at m_t: the coupling to N stays within
  [-0.035, 0.018] from the weak scale to the ceiling and never reaches the tilt window. Consequences: the
  stored tree reading "all four zero" is a statement at one scale; B = 8 likewise. Last exit of the success
  clause met at one loop, as a running, conditional on (L), (A), (Z).

### op.helicity-per-boundary-mode
- synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness. SOUND.
- synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness. SOUND (second pass).
  (SH) and the harmonic part of (C1) are now derived in the store from the stored density of polynomials and
  the stored Hodge split; textbook results, presented as such. J3 version 5 still assumes its one premise (the
  field channels are the harmonic combinations of boundary-mode densities), (M), the spin-2 horizon flux, the
  summed gauge displacement, and a covariance clause (no dependence on m, no mixing of degrees or parities),
  argued. Success clause not met.

### op.r-premises-external (items 9 and 10 of 28 December)
- Item 10, negative: Hafner's theorem (arXiv:math/0612501) does not match the stored collapse model. Two
  hypotheses fail: the star's surface is a timelike boundary with a reflecting condition and the field lives
  outside it (the stored model is a smooth field with no boundary); and it treats one initial state on a
  different algebra (the stored class is all Hadamard states). Nothing imported. Premise (I) stays a postulate.
  Read through a summarising fetch, chapters 1 to 5, not the proof; labelled argued in the record.
- synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons. SOUND WITH
  FIXES, applied. Proved: the edge condition on the past horizon gives the null vacuum there with the outgoing
  modes thermal at 8 pi M; the Painleve-Gullstrand field on all r > 0 is an instance of the stored collapse
  setting, so one Hadamard hypothesis covers both branches in the scaling form; future-horizon thermal
  occupancy, no late ingoing quanta and flux Gamma n exclude each other in pairs (the stored eternal branch
  with Premise (I)(b) gives Gamma n/(1 - Gamma)); with two horizons the four conditions need
  Gamma (n_c - n_b) = 0 (necessary, not sufficient). Readings on the field are under a hypothesis (Sc) of
  asymptotic completeness that the store does not hold.

### op.second-order-breaking (item "Premise (H) as a choice of point")
- synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120. OVERSTATED at first review (a certified
  point lay outside the stored normal-ordering ranges; an interval was claimed from points), SOUND WITH FIXES at
  the second, applied. Proved: m1 m2 m3 = d^6 D^2/(alpha^2 |M3|) with D = b0 b1^2 + (b1 - 2 b2)^2; the lightest
  mass vanishes exactly when D = 0; ten certified rational points (lightest mass exactly zero; at most 0.1 meV
  at five further points on both signs of M3/alpha; 25.9 meV and 47.6 meV at two points). Inverted ordering is
  excluded on the stored ranges (a real mixing matrix against the stored three-sigma phase range). Computed
  only (float sampling): the region's boundary. The unstored figures of 24 December are all undercut (smallest
  breaking 0.057 against 0.25). Without (H) the mass sum is a lower bound, not a value. The item stays open for
  a certified region.

### op.matter-asymmetry-origin (item (l))
- synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term. SOUND WITH FIXES, applied.
  Proved: the full-equilibrium state is stationary under every subset of decoupled pairings; the baryon-number
  formulas in both phases; the slopes 7821/6734 and 1221/922 hold for separately conserved lepton flavours,
  869/994 and 407/406 for equilibrated flavours (both attackers and the referee agree). Under a named
  hypothesis (C), not stored: the charge term of the doublet potential. Argued only: an unbroken phase needs a
  temperature ratio above 1.78 to 1.83e-3, any conversion above 1.3 to 1.5e-3 (the unstored 1.7e-3 was a
  first-order term used outside its range). The stored gravitational floor (1.23e-3) lies just below both.

### op.outcome-selector-premises
- synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs. OVERSTATED at
  first review, SOUND WITH FIXES at the second, applied.
- synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them. SOUND.
- synthesis.outcome-selector-on-two-spacelike-records-order-dependence-and-exchange-covariance (folder id
  ...-order-dependence-and-the-datum-it-needs). OVERSTATED at first review, SOUND WITH FIXES at the second,
  applied.
  What stands. (A): a string, an allocation, a rule and an order added beside the symmetric state of the later
  rungs change no stored value, and the same state carries structures with no string: a conservative-extension
  statement, relative to premises that are conditions on the state. The indifference premise lies outside it
  and on its stored wording excludes an undetermined assignment; so (A) is undecided until that wording is
  ruled on. (B): not forced (a second exact rule; among rules linear in the rung tests the stored one is unique
  up to 2^n n! signed permutations); the event-by-event reading is excluded under (P) by Bell's theorem, prior
  art, and (B) as worded is not refuted. (C): order of rungs within an event is not needed for convergent
  weights; for two commuting records at spacelike separation on one state the declared pair depends on the
  order of events on strings of weight 21/50 and 12/25 (own rungs) or 1/5, 1/10, 4/5 (shared sequence) at the
  stored state and settings, no Lorentz-invariant order exists, and a rule covariant under exchange of the
  parties cannot read one shared sequence. The problem stays open.

## Kill conditions
Fired: KQ3 (Hafner's hypotheses do not match); KF1 in part (three loop rules named as hypotheses); KS2 ((A)
turns on the wording of the indifference premise); KQ1 in part (the certified points undercut every unstored
minimum of 24 December); KQ2 (the mirror threshold needs inputs the store does not hold). Not fired: KW1 to KW4,
KF2, KF3, KS1.

## Cross-links (findings/bridges.md)
The bundle that separates the two walls is the codimension-three eigenbundle of the position vector: the rung
count depends on an eigenbundle class of the wall form, the object of the other wall problem. The plane on which
the stored counter-model of op.einstein-from-the-field-theory is absent is not kept by the one-loop flow.
Clause (G) of the indifference premise is the typicality clause of selector premise (A). An untested lead: for
m = 0 mod 4 the pseudoscalar repairs the zero divisor with no doubling, the residues of the stored
single-ideal premise.

## Decisions for Leon
1. op.wall-class-invariant: record the second exit as met and restate the problem with a datum of the negative
   eigenbundle of the induced form added to the ring data (recommended), or keep the statement and set the
   status to settled.
2. Accept the Euler-class import (read through a machine summary of a scan by author and referee), or have the
   book checked first.
3. op.curvature-coupling-across-subjects: settle it by its last exit (met at one loop under three named
   hypotheses) or keep it open for the value at a reference scale; and say at which scale the tree reading
   "all four zero" is imposed (recommended: keep zero, recorded as a one-scale statement).
4. Stokes' theorem as standard calculus inside a proved entity (recommended: accept), or store it as a Fact.
5. The indifference premise: does its parenthesis "(assignments, orderings)" cover data of a solution (then
   (A) and the order of events are excluded by a postulate) or only constructions (then they are data to be
   admitted one by one)? Both selector attackers recommend keeping the no-collapse stance and admitting none.
6. Premise (I): stop listing Hafner's theorem as the candidate import (recommended); restate branch (1) of
   (H_E) on the outgoing sector (recommended, after the one unproved case).
7. Premise (H): keep it with a pointer to the certified points (recommended), or restate it as a region once
   one is certified; which normal-ordering analysis is the reference.
8. The mirror slopes' lepton-flavour convention (recommended: separate flavours); what the series says about a
   mirror below the premise's scope (recommended: no claim).
9. Maintainer edits proposed and not made (text in the findings files): the 28 December note on
   neutrino.h-second-stage-hierarchical; "1.7e-3" in the mirror-deposit premise; the supporting text of J3 and
   of the horizon-channels result on (SH) and (C1); the statements and success clauses that now lag behind the
   records.

## Process notes
- A full six-layer baseline did not finish on the shared machine during the attack round; the baseline and the
  final comparison are layers 1 to 3 (0 errors, 0 warnings on main), and the evidence layer was run centrally,
  entity by entity, on all thirteen (gates/check4-final-*.log). The pull request's own check runs the rest.
- Referees ran on Claude Opus (the session offers one Opus model; Opus 5.5 by name was not selectable).
- Ledger: 8 problems, 13 entities, 12 derived; first review 6 sound or sound with fixes, 4 overstated and
  restated (two-sided count, neutrino, two selector entities), none wrong; all sound or sound with wording
  fixes at the second pass. About 5.1 million subagent tokens (attackers 3.45M, referees 1.28M, maintainer
  0.35M).

## Addendum: Leon's decisions of 30 December 2026, applied

The nine decisions above were put to Leon as twelve questions and applied in one maintainer pass (three agents,
then two blind referees on the two substantive parts, then a fix round). Work records: maintainer-M2.md,
maintainer-M3.md, maintainer-M4.md; referee reports verify/RM2.md, verify/RM3.md.

Decisions taken.
- op.wall-class-invariant: settled (moved to the settled file). The Euler-class import was then read from the
  book's own pages (pp. 95-103, 140, 141, 146, 147 of the scan) and matches Properties 9.2, 9.3, 9.5, 9.6, 9.7
  and Theorem 12.5; one stray sign in the source wording corrected. The Kunneth formula is still read only
  through a summary; the settled paragraph says so.
- op.curvature-coupling-across-subjects: settled by its last exit, at one loop, under (L), (A), (Z).
- The stored reading of the rung doublets' four curvature couplings is now the conformal point (1/6, 0, 0, 0),
  adopted by decision, replacing the tree reading of 9 November and the decision of 20 December to leave the
  tension unresolved. Chosen against the recommendation.
- The indifference premise's parenthesis covers data of a solution: the selector's string, allocation and
  order of events are excluded by it. op.outcome-selector-premises settled on that reading: by a postulate and
  a ruling on its wording, not by a proof.
- Premise (I): Haefner's theorem no longer listed as the candidate import (version 3). (H_E): the missing case
  queued; no restatement.
- Stokes' theorem and like standard calculus may be used in a proved result when the statement names it
  (one sentence in the conventions).
- Premise (H) restated as a region, labelled computed (version 2). Chosen against the recommendation.
- Mirror: separately conserved lepton flavours is the convention; below the premise's scope no claim; the
  stored 1.7e-3 replaced by the argued ranges (premise version 2).

What the two decisions taken against the recommendation did.
- Conformal reading. Recomputed exactly and confirmed by the referee: the induced coefficient B on the stored
  content goes from 8 to 0 (gauge parameter one; -4 to -12 in Landau gauge), and as a function of the
  generation number from 16 n_g - 40 to 16 (n_g - 3). The zero at three generations is arithmetic on a reading
  adopted by decision, in one gauge and cut-off; it is not a prediction, and the stored sentence "the zero of B
  misses every integer" is withdrawn. The matching of the cut-off to Newton's constant has no ground at B = 0
  (the content gives 1/G_ind < 0 at this order): two results that used it are restated (d-term-level-free
  version 2, "where B is positive"; bound-on-derivatives version 2, giving both readings: at 1/6 the bound is
  0 and model C is excluded at every finite mass). The clash of the curvature-squared stage with Premise (R)
  holds for the tree value only; at the new reading the reheating temperature is 0.27 to 0.62 of the cap, on a
  rate bracket that is not derived. The counter-model of op.einstein-from-the-field-theory is absent at the
  new reading, by decision and at one loop only. Heating coefficient 0.5679 to 0.5673; no dark-matter floor
  moves at stated precision. Nine entities gained a version; about fifteen carry dated notes.
- Premise (H) as a region. The first restatement was WRONG at review: the region has no limit on the norm of
  the breaking, the sampling stopped at norm one, and the text dropped that limit. Two exact counterexamples
  inside the region are now stored as certified points: one on the stored charged-lepton branch (+0.2866,
  M3/alpha = -3, norm 4.27), one at M3/alpha = 66 (norm 1.32). So (H) as defined does NOT commit to the
  negative charged-lepton branch and does not exclude M3/alpha = 66; both hold only at norm at most one and
  only as computed. The mass-sum prediction and its kill condition are unchanged (the sum is within 0.1007 meV
  of the floor; normal ordering is now part of (H)). One casualty restated (the Georgi-Jarlskog audit, version
  2).

Still for Leon.
1. Put "norm of the breaking at most one" into the definition of (H) (then the exclusions hold as computed and
   five certified points stay inside), or leave it unbounded (then (H) says nothing against the stored branch
   or 66).
2. The zero of B at three generations: leave as a coincidence of the adopted reading (recommended), or
   register it as a test.
3. Whether the mirror's stored heating coefficient should be the value at the new reading (two entities and
   ten dependants would gain a version; no floor changes at stated precision).
4. The title of the no-120 result, which without "at the lemma's order" reads as contradicting (H).
5. The vote result's formal level still calls the selector "the open problem" (an outdated pointer, version
   kept).

Checks after the pass: layers 1, 2, 3, 5, 6: 0 errors, 8 warnings, the same 8 as on main; evidence gate clean on
the three entities whose checks changed; unit tests 468 OK; build 2603 entities, 0 errors.
