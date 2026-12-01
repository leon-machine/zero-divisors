# Attack FA (constructive), route 2: does the frozen point select the two-derivative term?

Target: op.einstein-from-the-field-theory, the DERIVATIVE BOUND clause (Q').
Status of this file: opened before any computation; kept current. Labels: proved / computed / argued.

## Orientation (direct lookups, done)
Already stored, not to be redone:
- synthesis.curvature-only-tractor-actions-are-macdowell-mansouri@3: admissible = (P) polynomial, wedge only,
  no inverse frame; (C) curvature only; (G) invariant. With the connection reduced by I and the pair (I, V):
  three forms K, H, M; parity selects M. Dropping (C) adds Einstein-Hilbert, Holst, volume (six in all).
  So INSIDE (P) the store already has the full list, and every member has a frame equation affine in the
  curvature. What it does not have: the forms outside (P), that is with the Hodge dual of the frame.
- synthesis.inverse-frame-free-tractor-gauge-field-preserves-a-frozen-point: (T), (G), (S) and (P) or (O)
  force the connection A_rho; this is reading (R1) of (FS). (P) there is a hypothesis on the CONNECTION.
- synthesis.frozen-point-integrand-gives-einstein-only-with-the-symmetric-slot-frozen: (P) without (T)
  admits rows with R^2 and Ricci-squared remainders (the slot as a field of its own).
- synthesis.frozen-point-reduces-the-connection-only-when-infinitely-stiff: finite stiffness adds a Weyl square.
- 5D Chern-Simons reading and BF reading: relocate or rewrite the action, fix no coupling.
- The four models (model C: a fourth-order term, first order, about the flat field) and the field-equation
  theorem with (Q), (C), re-split as (Q'), (C').

## Routes considered
1. (The run's own.) Classify the gauge-invariant quadratic forms of the reduced field strength when the
   frame's metric (Hodge dual) is allowed on the form indices; reduce each to GTG variables on torsion-free
   fields; decide by the fourth-order symbol which give fourth-order equations; then ask which stored
   hypothesis removes them. Delivers a complete list at quadratic order. Needs only the stored engine.
   Fails to be new if the list is the stored three (then the frozen point does bound derivatives).
2. (From another subject.) Take the 5D Chern-Simons reading as the selection principle: only densities that
   are reductions of a metric-free five-dimensional form. Delivers M and Chern-Weil only. Needs "metric-free
   in five dimensions" as a premise, which is (P) one dimension up; the stored result says the reduction
   relocates the action. Likely circular; treated as a sub-question of route 1.
3. (Own.) Infinite stiffness / unitarity: ask whether the extra forms carry ghosts and use positivity as
   the selector. Delivers at most "excluded given a positivity premise", which the store does not hold as a
   premise for the gravitational field; and it needs a spectrum computation about the de Sitter field. Not
   chosen: it would import a premise, and model C already shows a positive-energy fourth-order scalar mode.

Choice: route 1, with route 2 as a sub-question. Reason: it settles F1 by exact finite computation on the
stored engine and locates exactly which stored hypothesis does the excluding, which is what F2 asks.

## Kill conditions, registered before computing (in addition to F1, F2 of RUN.md)
- FA-1 (fires F1). The space of symmetric bilinear forms on the values of the reduced field strength
  (Lorentz block and translation block, with form indices identified with W by the soldering), invariant
  under the stabiliser of I and V, is larger than the wedge-only span, AND at least one form outside that
  span, restricted to torsion-free curvatures, has a nonzero fourth-order symbol on first-order curvatures.
  Then the frozen point with its gauge group does not bound derivatives.
- FA-2 (the constructive outcome; would refute the expectation). Every invariant form restricted to
  torsion-free curvatures has vanishing fourth-order symbol. Then the frozen point does bound derivatives.
- FA-3 (fires F2). The frame equations on torsion-free fields of the densities allowed by (P) with (T)
  are exactly the expressions alpha G + lambda id of the field-equation theorem. Then (P) with (T), applied
  to the action, is (Q') in variational form and saves no premise.
- FA-4 (coefficient fixing, item 3 of the route). The tractor Yang-Mills form is odd under the combined
  parity of the stored classification, or fails invariance under the whole stabiliser of I acting on (A, V).
  Then a stored hypothesis does exclude it. Expected not to fire.
Expected counts, written before computing (representation theory by hand, to be checked by exact rank):
Lorentz block 36 = 10 + 6 + 1 + 1 + 9 + 9, invariant forms 2 + 2 + 3 + 3 = 10; translation block
24 = 16 + 4 + 4, invariant forms 2 + 3 = 5; no cross forms; total 15. On torsion-free curvatures (20):
4 forms (Weyl square, its dual pairing, trace-free Ricci square, scalar square). Wedge-only: K, H, M.

## Results
Entity filed: synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric
(status proved, one entity; gates: tp.lint 0 errors 0 warnings; tp.checkone 9 of 9 pass; tp.mutants all nine
functions ok, no W413 after one check was rewritten with pinned values; check4 0 errors, 0 findings).
Scratch: work/FA/explore1.py, explore2.py, explore3.py. Engine: the stored classification's check.py
functions, copied, plus a sparse eliminator and a tensor-product action.

Setting: connections preserving I (the field space of (FS)), gauge V constant, field strength referred to
the frame: a point of U = Lambda^2(I-perp) (x) Lambda^2 W, dimension 60 = 36 (Lorentz block) + 24
(translation block). A quadratic density with the frame's metric is B(F, F) det(h)^-1, B a Lorentz-invariant
symmetric form on U.

1. PROVED (exact elimination; counts as predicted before computing). Invariant forms: 10 + 5 + 0 mixed = 15.
   Combined parity: 9 even (6 + 3), 6 odd (4 + 2). Linear functionals: 2 (Einstein-Hilbert, Holst). The
   wedge-only (stored hypothesis (P)) forms K, H, M span 3 of the 15, and 2 of the 10 on the Lorentz block.
   So the frame's metric adds 12 quadratic densities.
2. PROVED. On torsion-free curvatures (20 dimensions): exactly 4 forms: Y (Yang-Mills), tr(Ric0^2), S^2, and
   the odd wedge-only Hw (Pontryagin type). Identity: eps(I, V, F, F) = Y(F, F) + tr(Ric0^2), all lower-order
   terms included. Both densities are the same three squares:
     Y(F,F)  = Y(Weyl, Weyl) - (1/2) tr(Ric0^2) - (R - 4 Lambda)^2 / 24
     MM(F,F) = Y(Weyl, Weyl) + (1/2) tr(Ric0^2) - (R - 4 Lambda)^2 / 24
   (Y is negative on the positive combinations in this sign convention; only the relative signs matter.)
   The tractor Yang-Mills density has NO independent Einstein-Hilbert coefficient: its linear and constant
   terms are those of (R - 4 Lambda)^2, with the frozen point's Lambda.
3. PROVED. Fourth-order symbols (form on the first-order curvature of a plane wave): the symbol map on the
   four forms has rank 2, kernel exactly span(MM, Hw). tr(Ric0^2) acts on the transverse trace-free modes
   ((1/4) Q(k)^2 tr h^2), S^2 on the trace. All symbols vanish on the two free directions at null momentum.
4. PROVED. Any invariant form outside span(MM, Hw) on torsion-free curvatures has a frame equation that is
   not affine in the curvature (fourth-order part = twice the symbol). Every Einstein field with the frozen
   constant is a stationary point of all four. COMPUTED: the first-order fourth-order term of S^2/2 is the
   stored model C term (Q(k) id - P_k) R_k[h].
5. PROVED. Inside the wedge-only class the frame map on torsion-free curvatures is affine (rank 10 linear
   part, constant proportional to Lambda; K and H inert); the class's frame equations are exactly
   alpha G + lambda id. Parity and invariance under the whole stabiliser of I remove none of the
   fourth-order forms (they are even and invariant).
6. ARGUED (Reading). No stored structure fixes the two extra coefficients: Chern-Simons reduction gives MM
   only because the parent is wedge-only ((P) one dimension up); the BF form gives Y as readily with a
   metric breaking term; finite stiffness adds the Weyl square, which is the point
   (Y + MM)/2 + (R - 4 Lambda)^2/24 of this family; the stored slot-lattice rows with the trace or trace-free
   slot varied leave S^2 and Ricci-square remainders, the same two directions.

## Kill conditions
- F1 FIRED (as expected), by FA-1: two even fourth-order densities, gauge invariant with the frozen point,
  consistent with (FS). The frozen point does not bound derivatives.
- FA-2 did not fire.
- F2 FIRED in substance, by FA-3: what does bound derivatives is the stored hypothesis (P) with (T) applied to
  the density; on torsion-free fields without matter its frame equations are exactly alpha G + lambda id, so
  it is (Q') in variational form. Strictly, (P) with (T) is a hypothesis on the action and (Q') one on the
  equation; neither is derived, and adopting the first adopts the second. No premise saved.
- FA-4 did not fire: Y is even and invariant under the stabiliser of I acting on (A, V).

## Not done / limits
- Quadratic order in F only. Cubic and higher forms, and densities with derivatives of F, not listed.
- Reductions are on torsion-free fields. With Omega varied on its own, the Omega-equation of Y has the
  derivative of F and torsion propagates: standard, not computed.
- The five forms of the translation block are counted, not reduced.
- The mass spectrum about the de Sitter field is not computed (Stelle 1978 cited from memory, not read).
- Literature: Stelle-West 1980 abstract read (OSTI); Wise gr-qc/0611154 abstract read; Gover-Somberg-Soucek
  math/0606401 abstract read. MacDowell-Mansouri 1977 and Stelle 1978 not read (from memory; the first used
  only through the stored imported Fact).

## Unexpected links
- The series' action and the Yang-Mills action of the same connection differ by exactly the trace-free
  Ricci square, on torsion-free fields, to all orders in Lambda. Since Ric0 = -8 pi G T0 on shell (stored
  trace-free result, clause (iv)), the difference is, on shell, the square of the trace-free stress: the
  channel of the whole-stress clause. Not pursued; flagged for the bridge-hunter.
- The two fourth-order directions here are the two remainders of the stored slot lattice (trace varied:
  scalar square; trace-free part varied: Ricci square), and the stored finite-stiffness family lies on one
  line of the same plane. Three stored results are one two-parameter family read three ways.
- At null momentum the fourth-order symbols vanish on the two free directions, so Premise (TT) cannot see
  them: the same statement as the stored model C's ("the kernel at null momentum is unchanged").
- For XB (lead R2b/R2c): clause (v) is stated with (T) explicitly, so an auxiliary-field model inside (P)
  without (T) does not contradict it; the stored slot rows already are such models. I filed nothing on the
  auxiliary-field device.

## Proposed text for the open-problem record
(Route through the frozen point; 30 November 2026.) The frozen point does not bound the derivatives of the
field equation. On the connections preserving it, with the frame's metric allowed on the form indices, the
invariant quadratic forms of the field strength number fifteen, four on torsion-free curvatures; two of
these (the square of the trace-free Ricci map and the square of $\mathcal{R} - 4\Lambda$) give fourth-order
frame equations, are even under parity, are invariant under the stabiliser of the frozen point, and keep
Einstein's vacuum fields with the frozen constant as stationary points; no stored structure fixes their
coefficients (\claimref{synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric}).
What removes them is the hypothesis of no inverse frame, with no further field, applied to the density;
inside it the frame equation is $\alpha\,\mathcal{G} + \lambda\,\id$, so that hypothesis is the derivative
clause in variational form and saves no premise. The clause stays stated, not derived, on this route.

## Decisions for Leon
1. Accept the classification entity (one, proved, transport-absent). No assumes edge to (FS) was created
   (maintainer-only); it states its field space in the formal statement. Add one or not?
2. Whether to record "(P) with (T), applied to the density" in the open problem as the form the derivative
   clause takes on the action route. Recommendation: record it as a named hypothesis, explicitly as
   equivalent in effect to (Q') on torsion-free fields, not as a postulate and not as progress.
3. Whether to import Stelle 1978 as a Fact (massive spin-two and scalar modes of curvature-squared actions)
   so that the Reading's mode statement is not from memory. Recommendation: yes, in the maintainer pass,
   after reading it; add reference key Stelle1978.
4. Optional follow-up, not started: the on-shell reading of the identity MM = Y + tr(Ric0^2) (first link
   above), and the spectrum of the family about the de Sitter field with exact symbols on that background.
