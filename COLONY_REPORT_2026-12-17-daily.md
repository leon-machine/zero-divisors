# Report, run 2026-12-17-daily

Day 4 of the daily campaign Leon asked for on 13 December 2026 (three ideas a day until 2 January 2027; the
campaign log is colony/runs/daily-campaign.md). Branched from main: the pull requests of days 1 to 3 (#86, #90,
#91) are merged. None carries a comment of Leon's that answers a decision, so no decision is applied here.
Method: three ideas and eighteen kill conditions registered before computation (RUN.md, commit 2941400c); one
constructive and one adversarial attacker (Claude Fable 5.2), in two halves; two blind referees in parallel
(Claude Opus 5.5); one fix round; gates rerun centrally.

## What was achieved, plainly
Three routes were tested. Each ended in a theorem; none removes a premise, and one is a negative result.

On Einstein's equations, the test that hypothesis (DL) could have failed was run and it passed. The store
classifies what a wave of the two free directions can suffer when it crosses a plane-fronted field, under the
hypothesis (DL) that the effect is a local, covariant map of the profile. Einstein's own answer had never been
put through the computation that was used on the store's test model with a curvature-squared self-source
(model D). Now both are done in one normalisation. Einstein's cross term is minus the square of k.l times the
identity of the two directions, for every transverse momentum and front function, when the polarisations are
identified by the null rotation that fixes k. Model D adds a trace-free part with an exact coefficient. The
step from that algebraic term to the wave just behind a thin front is proved at first order: the wave changes
by the first order of a translation along k, by (X/2) f(b) in Einstein's theory and by
(X/2)(f(b) + (l^4/2) D^4 f(b)) in model D, opposite for the two polarisations and falling as the fourth power
of the impact parameter. Model D is not excluded and the bound on derivatives (Q') is not derived.

On the matter asymmetry, one of the three unstored hypotheses of the inheritance theorem now has a number
derived in the series' terms. The rate at which the exchange of a virtual heavy neutral singlet changes lepton
number is computed from the stored seesaw in the spacetime algebra, for a thermal plasma with classical
statistics. It is slower than the expansion below a temperature between 1.48 and 2.14 x 10^13 GeV. Below the
stored cap on the reheating temperature (7.3 x 10^8 GeV), B - L changes by less than one part in 19999. This is
standard physics, in agreement with the published rate, and it is conditional: the smallness follows from the
stored cap, not from Premise (R) alone, and hypothesis (W) is not struck.

On the storey and Premise (TT), one of the two computations that decision 1 of day 3 waits for is done, and
its outcome is negative. The invariant forms on the two helicity spaces of the free first-order curvature each
carry one free constant. No map that commutes with the conformal generators relates the two spaces. The maps
that exchange them are reflections, and the two constants are equal exactly when a reflection is taken as an
isometry, which is a hypothesis. So the storey premise of day 1 would not fix the ratio by itself.

Three new entities, all proved (conditional theorems), all SOUND WITH FIXES with the fixes applied. No open
problem is settled, no status changes, no existing entity changes.

What failed. The other computation for the storey, the match of the invariant form with the form of
hypothesis (AF), was not run; it is reduced on paper to one exact comparison at level one. No explicit map
from the storey's states to fields was written. The constructive attacker stopped the first half after a third
of its time with one entity and had to be restarted for the second idea; it never reached the third, which
the adversarial attacker took over. The first draft of the washout result stated a damping rate per flavour
that is false (only the equation for the total is true in that form); the referee caught it and the check now
tests the equations per flavour. In the Einstein result, reading the first-order translation as a delay of the
front is argued, not proved; gauge invariance of Einstein's term is computed on samples only; whether the
fourth-derivative term can be resolved is not decided; model C could not serve as a control because it is
stored at first order only. In the washout result, quantum statistics are not bounded (a margin of ten is
shown to be harmless), and singlets on the mass shell are not treated.

## The three ideas

### I1. Einstein's cross term on a plane-fronted field and the step to the wave behind the front (step on an open problem, with a published argument as prior art; op.einstein-from-the-field-theory)
Entity: `synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order` (title: "A
wave of the two free directions across a plane-fronted field, at first order"). Status proved, with Hypothesis
(NS) named. No pinned premise (the setting is self-contained on the stored definition of the gauge fields); no
postulate in its past cone. Ledger: transport-absent. Referee: SOUND WITH FIXES, fixes applied.
- Proved: pairing the second-order equation with the outgoing free directions gives a scalar equation; the
  constrained components do not enter.
- Proved (a degree bound and exact points): Einstein's cross term, paired with the outgoing free directions,
  is -(k.l)^2 times the identity for every transverse momentum and every front variable, with the free
  directions identified by the rotor that fixes k. With another identification the same map is that multiple
  of a rotation (the referee's exact instance, entries 7/25 and 24/25, is in the check).
- Proved (exact grid): model D's term is -(1/4)(k.l)^2 times a trace-free map of the fourth power of the
  transverse momentum, plus a multiple of the identity that vanishes on the cone.
- Gauge: proved for model D's term; computed on samples for Einstein's term on the cone. Off the cone the
  plane-fronted leg changes the pairing by a multiple of Q(p).
- Proved: the retarded solution splits into a pole part, whose amplitude is the pairing on the cone, and a part
  on the front. Just behind a thin front with a harmonic profile the wave changes by the first order of a
  translation along k by (X/2)(f(b) + (l^4/2) D^4 f(b)), X the integral of the front function. For the
  logarithmic profile the two polarisations get opposite terms of size 12 X |kappa| l^4/|b|^4.
- Hypothesis (NS): the bilinear part of the matter's stress is left out. Proved in the entity for null dust
  along k: that part pairs to zero with the outgoing directions (the referee's lemma). Other sources are not
  examined.
- Argued, not proved: that the first-order translation is a delay of the front. Not decided: whether the
  fourth-derivative term is resolvable for a short wave behind a thin front.
- Verdict for the route: the stored classification under (DL) passes its test in Einstein's theory
  (alpha = X/2 and nothing else); model D has gamma = X l^4/4. Model D is not excluded: the requirement of no
  signal outside the light cone names no cone beyond first order. (Q') is not derived.
- Second, independent computation (adversarial attacker, not filed): the same value at nine points, three of
  them oblique, from the contracted curvature of the derived metric, with no use of the stored second-order
  map; a scalar and a wave of helicity one have the common operator and nothing else.
- Kill conditions: K1.1 not fired (two routes and the referee's own). K1.2 not fired on the cone; off the cone
  the dependence is stated. K1.3 not fired. K1.4 not fired. K1.5 partly met: model D and legs off the free
  directions return maps that are not the identity; helicity one and a scalar were run by the adversarial
  attacker only; model C was not run (no stored second order). K1.6 met after the referee's one-liner.

### I3. Hypothesis (W): heavy-singlet exchange against the expansion rate (an idea from outside the graph, the first step on the matter asymmetry; op.matter-asymmetry-origin)
Entity: `synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma` (title:
"Change of B - L by heavy-singlet exchange at low energy in a thermal plasma"). Status proved, under named
hypotheses. One pin: the stored seesaw theorem, version 4, clause (3); through it the result holds given that
theorem's Premise (M). Ledger: transport-absent. Referee: SOUND WITH FIXES, fixes applied.
- Proved (tree level): between two vertices of one chirality the heavy line keeps only its scalar part, so at
  energies far below the heavy masses the exchange is one contact term with coefficient -2m/v^2, m the stored
  light block and v = 246.22 GeV in the store's convention.
- Proved: the squared amplitudes of the two classes of processes (two lepton doublets to two conjugate rung
  doublets; a lepton doublet and a rung doublet to their conjugates) and the cross-sections 3|m_ab|^2/(2 pi v^4)
  per class.
- Proved, classical statistics: dL/dt = -sum_a Gamma_a L_a for the total, Gamma_a = 3 (m m~)_aa T^3/(pi^3 v^4);
  per flavour, dL_a/dt = -(3T^3/(2 pi^3 v^4)) sum_b |m_ab|^2 (L_a + L_b). A single flavour is not damped at
  Gamma_a (the referee's correction).
- Proved, with the radiation expansion law as a named hypothesis: the rate is T/T_W of the expansion rate,
  T_W^2 = 4 pi^9 g_* v^8/(405 M_P^2 mbar^4), 1.48 x 10^13 < T_W < 2.14 x 10^13 GeV for the stated masses (exact
  rational enclosure).
- Proved: after a reheating below 7.3 x 10^8 GeV and far below the lightest heavy mass, with the asymmetry in
  the lepton doublets, B - L changes by under 1/19999; under 1/1999 if the true rate is ten times larger.
- Conditions: a thermal plasma, classical statistics, the expansion law, low energy, the masses, no potential
  for the rung doublet. The smallness follows from the stored cap (under Premise (R), Premise (EW) and a
  representative untuned fit), not from (R) alone: on the stored tuned rows (R) allows reheating within a
  factor of about 5 to 24 of T_W. Neither (R) nor the cap supplies the margin below the lightest heavy mass.
- Not claimed: that (W) is struck, that B - L is inherited, anything about singlets on the mass shell beyond
  one argued remark, quantum statistics, non-thermal injection, hypotheses (T) and (Gr).
- Comparison (prior art, not a premise): Buchmuller, Di Bari and Plumacher, equations (130) and (131), read in
  session by the adversarial attacker and again by the referee; same form, with the paper's v_0 = 174 GeV.
- Kill conditions: K3.1 not fired (margin above 20000 against the registered ten). K3.2 handled as registered
  (the expansion law is a named hypothesis; conventions of v and of the Planck mass stated). K3.3 fired as
  registered: classical statistics only. K3.4 not fired. K3.5 met. K3.6 met, no `outside_ga`.

### I2. The two constants of the invariant form on the helicity spaces (step on an open problem; op.gravitational-field-at-null-momentum)
Entity: `synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature`
(title: "Reflections and the reciprocal on the tube-point spaces of the free first-order curvature"). Status
proved. One pin: the stored tube-point theorem, version 1 (its cone brings the imported palatial relation and
postulates of other subjects, none used; Premise (TT) is not in it). Ledger: transport-absent. Referee: SOUND
WITH FIXES, fixes applied.
- Proved: the reflection of all four directions (linear for I_4) and the reflection of space (antilinear)
  permute the fifteen generators with signs and exchange the two tube-point spaces level by level, at every
  level.
- Proved on levels 0 and 1: each reflection carries the invariant form with constant c on one space to the
  form with the same constant on the other.
- Proved on levels 0 to 2: the reciprocal keeps each space; it conjugates every invariant form and puts no
  condition on the constants.
- Proved: no nonzero real-linear map commuting with the fifteen generators relates the two spaces.
- So the two constants are equal exactly when a reflection is taken as an isometry, a hypothesis that is not
  stored. The stored locality theorem fixes the modulus of the ratio for a quantum field of the two-part form,
  which is a different hypothesis (of the kind (AF) makes).
- Not done: the match of the invariant form with the form of (AF) (claim (c) of the run plan), reduced on
  paper to one exact comparison at level one; the explicit map on the lowest states (claim (a)).
- Kill conditions: K2.1 fired, with a proof. K2.2 and K2.3 not tested. K2.4 not fired. K2.5 not fired (every
  clause holds at helicity one, where the stored Maxwell operator has one normalisation for both parts).
  K2.6 met.

## Referee
Two blind referees on Claude Opus 5.5, in parallel, neither having seen the findings or the working folders:
R1 on E1, R2 on E2 and E3. Reports: verify/R1.md, verify/R2.md, with their scripts.
- E1, SOUND WITH FIXES. The referee rebuilt the Einstein map from the stored definition with its own solution
  of the torsion equation, reproduced clause (vii) of the stored second-order theorem, and found -144 times the
  identity at k.l = 12 in a configuration unlike the check's. Eight fixes: a missing derivation of one entry
  of D^4 of the logarithm; the label "computed on samples" for the gauge statement; the identification modulo
  k at every level, with an exact counter-instance for another identification; the lay level (no sign claim,
  the delay argued, (NS) named); the one-liner; |kappa|; the limits; and a two-line lemma that (NS) costs
  nothing for null dust.
- E2, SOUND WITH FIXES. Every coefficient recomputed by the referee's own routes. Six fixes, the first
  substantive: the per-flavour damping rate in the one-liner and technical level was false, and the check did
  not notice a perturbation of it. The others: the margin below the lightest heavy mass named as a condition;
  an example that said B = 0; the rung doublet's potential; a factor in the note; an attribution.
- E3, SOUND WITH FIXES. All proofs checked; clause (ii) holds at every level. Three fixes: a shorter one-liner;
  the level restrictions repeated in the lay level and the Reading; "no stored result supplies it" qualified
  by the stored locality theorem.
All fixes were applied in one fix round; nothing was rebutted. One sharpening by computation: the referee's
perturbation of E2 is invisible even per flavour when the weights are symmetric, so the check now also runs
non-symmetric weights, and the perturbed copy fails.

## Decisions for Leon
None of these is applied. Answer in a comment on the pull request; the next run applies what is decided.
1. Einstein record: reword the attack item of 30 November ("It needs the field beyond second order, which no
   stored model has") to say that the first-order translation is computed and that what is needed now is the
   step from a translation to a signal, and the cone. Recommendation: yes.
2. Hypothesis (DL) in the stored delay-maps result: add that the polarisation of the outgoing wave is compared
   with the incoming one through the null rotation about k. Recommendation: yes; the classification is
   unchanged, and without the clause "a multiple of the identity" depends on the frames.
3. Day 2's decision 9, now with exact content: name "no exchange of the two helicities at first order in a
   plane-fronted field" (gamma = 0 in the stored classification, polarisations identified modulo k) as a
   candidate for (Q'). Recommendation: name it as a candidate; it is a hypothesis of the strength of what it
   excludes.
4. Day 2's decision 1 (the cone beyond first order) is still needed before any statement that model D
   violates the requirement of no signal outside the light cone. Recommendation unchanged: the cone of matter.
5. Hypothesis (W) of the stored inheritance theorem: split it into the exchange of virtual singlets (which
   the new result bounds under the stored cap and a margin below the lightest heavy mass) and singlets on the
   mass shell (open). Recommendation: yes, in that wording; do not strike (W).
6. Premise (R): with equality allowed it does not keep the degenerate heavy pair out of the plasma (argued:
   the stored masses give a washout strength of about 8 or more for the pair), and it gives no margin for the
   low-energy condition. Restate it with a margin (for instance a descent temperature below a fifteenth of the
   lower heavy scale), or record the gap. Recommendation: record the gap now; restate after the pair's
   coupling is computed.
7. Import the expansion law of a radiation plasma (with the non-reduced Planck mass) and the equilibrium mass
   as stored Facts or quantities: several stored entities use them without a common source. Recommendation:
   yes.
8. The storey and the ratio of the two constants: is "a reflection of a spacetime direction is an isometry of
   the one-particle form" to be a named hypothesis, or is locality (already inside (AF)) the intended source of
   the ratio? Recommendation: locality; name the reflection as the alternative.
9. Decision 1 of day 3 (put the storey premise forward as the source of the existence of states "after the two
   computations"): one is done and says the storey premise does not fix the ratio by itself. Recommendation:
   wait for the level-one match with the form of (AF); if deciding now, word the premise as supplying states on
   each helicity module, with "reflection invariance or locality" named as the second ingredient.
10. A self-contained version of the new storey-side entity (no pin of the tube-point theorem), together with
    decision 10 of day 3; and its extension to every level by pinning the day 3 storey theorem (the referee's
    route). Recommendation: yes, in one later pass.
11. Wording-only pointers in stored entities: the delay-maps result and clause (viii) of the four-models result
    (to the new Einstein entity); the inheritance theorem's note and the one-liner of the stored leptogenesis
    result, whose "by Premise (R) against washout" covers singlets on the mass shell only (to the new washout
    entity); clause (vii)(c) of the day 3 storey result ("in modulus; the sign goes with the bracket", and a
    pointer); a note on quantity.fermi-scale that published rates use v/sqrt2. Recommendation: yes.

Still open: the twelve decisions of day 3 (#91), the eleven of day 2 (#90), the ten of day 1 (#86), the six of
#83, and those of #87, #88 and #89.

## Next steps per thread
- Einstein: the general proof of gauge invariance of Einstein's cross term; second order in the plane-fronted
  field (does the translation exponentiate; is the plane-fronted field still a solution of model D); the
  inequality under which the fourth-derivative term is resolved, with the published criterion; model C's
  second-order completion as a control; a class statement (is gamma never zero for a conserved self-source
  with a length); helicity one in the store's own Maxwell coupling.
- The storey and (TT): the level-one comparison of the invariant form with a form of constant weights, then
  helicity one against the stored Maxwell modes; the reflection against the storey's exchange of the two kinds
  of oscillator variables through the day 3 dictionary (if they correspond, the storey's one Fock form fixes
  the ratio with no appeal to locality); the explicit map on the five lowest states.
- The matter asymmetry: singlets on the mass shell as a theorem (the pair's coupling on the stored matrices, a
  bound with a stated margin); a rational bound on the correction from quantum statistics; the rung doublet's
  potential and the redistribution among species; which lepton directions the pair washes against the
  direction of the datum.
- Interacting Standard Model and the Born rule: untouched today; their next steps stand in the campaign log.

## Gates
- Final central gates on the three entities after the fix round (gates/final-*.log): lint 0 errors (one timing
  notice, L409, on a check of E3 that ran in 3.2 s under load against a guide of 3 s; 0 warnings in the first
  round on the same file); checkone 6/6, 5/5, 5/5; mutants: no function flagged weak; check4 0 errors and 0
  findings on each; store-wide layers 1 to 3: 0 errors, 0 warnings.
- Past cones at limit 5000, read by id (the referees): Premise (TT) in none. E1: empty. E2: the cone of the
  stored seesaw theorem, of which the result needs that theorem's Premise (M) and nothing else. E3: the cone of
  the stored tube-point theorem, which brings the imported palatial relation and postulates of other subjects;
  no step uses them.
- Whole store, all six layers, in this workspace. Baseline on the tree the run started from (main at 84b8ac16;
  baseline-check.log): 0 errors, 15 warnings; layer 4 ran all 2572 entities from scratch, because the
  repository's layer-4 cache is keyed to another Python version. Final tree (final-check.log): 0 errors, 15
  warnings, the same as the baseline and none on a new entity; layer 4 ran the 3 new entities and replayed the
  2572 others from the baseline's cache, which is kept outside the repository. The baseline ran for two hours
  and forty minutes beside the attack round, the review and the fix round.
- No existing entity changed, so nothing to repin (I305: 0 dependants). Build: 2575 entities, 9398 edges, 0
  errors; layout, site and lock rerun; unit tests 468, OK (unittests.log).
- Routine maintainer work: one dated paragraph in `known` of each of the three open-problem records (facts
  only; statement, status, attack and success untouched).
- About 1.6M subagent tokens (attackers 0.33M and 0.31M in the first half, more in the second half and the fix
  round, not reported separately; referees 0.22M and 0.26M).

## Literature (prior art only, never a premise)
- Camanho, Edelstein, Maldacena and Zhiboedov, "Causality constraints on corrections to the graviton
  three-point coupling", arXiv:1407.5597. Read in session by the adversarial attacker through a summarising
  reader (sections 2.1 to 2.4 in part, 3.1 to 3.5, 4.1 to 4.5): in four dimensions the phase shift has the
  common logarithmic term and a term in the inverse fourth power of the impact parameter that flips helicity;
  hypotheses: tree level, weak coupling, a window for the impact parameter, many crossings. In the store's
  terms the paper's coefficient is four times the fourth power of model D's length (the attacker's dictionary,
  not reviewed). The entity cites the paper from memory only.
- de Rham, Tolley and Zhang, arXiv:2112.05054, read in part by the same attacker: an advance counts only if it
  exceeds the inverse frequency inside the regime of validity. Not used.
- Buchmuller, Di Bari and Plumacher, "Leptogenesis for pedestrians", arXiv:hep-ph/0401240, equations (130) and
  (131): read in session by the adversarial attacker and by the referee. A comparison only.
Nothing is imported.
