# Report, run 2026-12-09-three-gaps

Request (Leon, 9 December 2026), after asking which of three gaps the graph resolves (Einstein's equations with
matter from the field theory; the Standard Model's dynamics; the Born rule and measurement): "ok do those", meaning
the three next steps named: (E) the electroweak one-loop identity with the two doublets and the Higgs sector;
(G) derive that the pair (h-bar, Omega) is the only gravitational variable; (S) derive or refute sharpness on an atom
for physical states.

Method: six attackers on Claude Fable 5.2 (constructive and adversarial per cluster), one bridge pass (Fable 5.2),
three blind referees on Claude Opus 5.5 and one blind second pass on the entity restated after OVERSTATED, one fix
round, one maintainer agent (Opus 5.5) under Leon's decisions D1 to D4. Seven new entities, all transport-absent. No
open problem is settled; two kill conditions fired.

## E. Electroweak dynamics and the Higgs sector
- synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge (proved
  under (R), (Sh), (Y)): the one-loop identity in 1PI form at the tree point, for any gauge algebra, real scalar
  multiplet, invariant potential and stationary point, with the tadpole term and the whole scalar matrix; computed
  exactly for the stored two doublets with the pure D-term (every two-line and constant coefficient vanishes; fails
  without ghost loops); chiral Dirac loops close alone given an equivariant Yukawa map, the axial defect cancelling as
  8 - 8 - 8 + 8. The bosonic part is machine-checked at two exact parameter instances. The pure D-term has a flat
  valley (the normal pair) with a nonzero tadpole along it, so the tree point is not the one-loop stationary point.
- synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings (given (L), the stored
  running formula, gauge terms under the Krein premise): kill condition E2 fired. The D-term action is not closed under
  scalar and gauge loops: 16 pi^2 R' = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 for the combination that vanishes on every
  D-term potential, so the relation behind m_h = M_Z is not preserved and k10 / W'' are forced counterterms (D3). The
  family coupling is not fixed by the stored gauge structure (four invariant numbers, two after the covariant
  completion; the phase of z physical only relative to k8, k9, Re Q or Q = -H^2). With both couplings the odd quartics
  run and the stored vacuum alpha = 0 gets a one-loop slope along the normal pair. Readings (argued): m_h near 125 GeV
  if the D-term relation holds near 1.3 TeV (fitting risk); Q(c) = -H^2 is not radiatively stable with both couplings.

## G. The pair as the only gravitational variable
- Not derived. synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole: a second field
  with the law of Omega or h-bar is the pair plus a covariant field, so the gauge principle sorts a further variable
  and excludes none; for n scalars the null-momentum residue is (B + rho tr tr)/f0, of rank 2 iff rho = 0, and with
  positive energy iff the mixing vector lies in the range of the mass matrix; symmetry directions never carry the
  mixing; on the listed maps under (S), (D), (L) no vector, bivector, connection difference or spinor mixes. The clause
  does not exclude models B and D of the stored four; argued (Reading): on the stored content only the rung field
  mixes.
- synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field: the
  linear rung field has four invariant curvature couplings, not the one xi_R the store carries; two of them mix the
  normal pair, massless at tree level in the pure D-term, with the first-order field (stored model A from a stored
  field, tree level, first order, given (M)); so the clause is independent of the premises checked.
- Bridge (argued from two entities): the normal pair's mass is the combination R of the closure entity, which scalar
  and gauge loops make run; so the clause holds at one loop on the stored content except at one tuned scale.
- D1: restated in the record as "the rung field's curvature-coupling vector lies in the range of its mass matrix";
  "no further field" and "no further state at null momentum" split; no premise adopted.

## S. Sharpness on an atom (Born rule)
- synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp: every state under (P) is a
  mixture of at most 2^m atom functionals with weights in the field (no square root), not unique; Born weights of any
  state are mixtures of squared-norm ratios; the conditional state on a record is sharp on an atom if the record is an
  atom or the state was sharp, not in general (exact model); (GS) suffices for sharp conditional states.
- synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs: restriction formula; over Q every state
  of l modes has a sharp extension with l + 2 partner modes; one mode needs 1, 2 or 3 partners by squares and sums of
  three squares; in Q(sqrt 2) a state of weight sqrt 2 - 1 has no sharp extension.
- synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records (OVERSTATED, restated,
  second pass SOUND WITH FIXES; accepted by Leon, D4): sharp on an atom is pure on that algebra; faithful and thermal
  states are sharp on no projector but 1; no state invariant under both sign changes of a new rung is sharp; the
  recording limit does not force sharpness; the resonance in the one-sided window at four modes (two in the
  straddling window).
- Kill condition S1 fired: sharp conditional states need purity of system plus records, which no stored premise
  supplies. Bridge: under the window reading the ladder state is a Gibbs product, sharp on no projector.
- D2: the stored Born account (one-relation.measure-indifference-borns-rule-located v5, the record chain v10) now
  states the weights for every state as mixtures of sharp states.

## Decisions (Leon, 9 December): DECISIONS.md D1 to D4.

## Open items
1. Higgs: whether to register the D-term relation at a matching scale (m_h then a prediction needing the full
   running); the vacuum condition Q(c) = -H^2 against its one-loop slope.
2. Gravity: decide (Ms), the mass of the normal pair, beyond leading log (finite parts, pole mass); the classification
   of degree-three mixings of the rotation gauge field, which (L) excludes by assumption; models B and D.
3. Born: the success clause of op.positivity-of-values is now stronger than the weights need (maintainer's
   suggestion; success texts are Leon's); l modes with fewer than l + 2 partners over Q.

## Gates
Seven new entities: lint 0/0, checkone and check4 pass, mutants run (no weak function). Maintainer-changed entities:
lint and check4 clean. Repin: 2 edges. Layers 1-3: see final-check-l123.log. Layer 4 store-wide left to CI. About
2.9M subagent tokens (attackers 1.8M, bridge 0.2M, referees 0.8M, maintainer 0.3M).
