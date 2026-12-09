# attack-GB (cluster G, angle B: cross-pollinating and adversarial)

Target: the clause "the pair (h-bar, Omega) is the only gravitational variable", equivalently "conserved sources
exchange no state at null momentum besides the two free directions of (TT)" (op.einstein-from-the-field-theory).
Task: an exact counter-model built from the series' own objects, or a proof that those objects admit none.

## Orientation (direct lookups)
- Stored models A (scalar admixture) and C, and the two-frame result
  (synthesis.first-order-field-with-one-scalar-mixing-in-two-frames): a scalar chi mixing with h through
  c C_p chi is the one way; without a mass it is model A. Those entities take the scalar as an added field,
  "at the cost of a second field". Nobody has asked whether a STORED field is such a scalar.
- The stored rung field (synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus;
  synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum): recorded as the elementary LINEAR
  field, eight real components. Its clause (2): "For the pure D-term the normal pair is massless" (two neutral
  real scalars, the directions of alpha_1, the only directions that change Q at first order). Its masses in
  general are 2W' + 4N*(k10 +- r), free data.
- The store treats the curvature coupling as one number xi_R per real scalar (a multiple of N). But the
  U(2)-invariant quadratics on the rung summand are four: |alpha|^2, |beta|^2, Re Q, Im Q (stored clause (1) of
  the D-term result). So the invariant curvature couplings form a four-parameter family, and Re Q, Im Q are
  LINEAR in the normal pair at the family point.

## Routes
R1 (cross-subject, chosen). The linear rung field's normal pair as the second gravitational variable: a
   curvature coupling on Re Q, Im Q mixes the normal pair with the first-order field; in the pure D-term it is
   massless, so it is exchanged at null momentum between conserved sources. Delivers: an exact independence
   model with no object outside the store. Needs: the curvature coupling as a quadratic invariant (the same
   hypothesis as the stored xi_R), the pure D-term or a zero of a free mass datum. Fails if: the gradient of
   every invariant quadratic vanishes on the massless directions, or the massless directions are gauge.
R2 (the problem's own: tractor algebra / conformal-scale mode). Unfreeze the frozen point I (a scale mode
   sigma), or add the dilation gauge field of Cl(2,4). Delivers at best what the stored clause (vii) of the
   two-frame result already says: at the conformal value the scale mode is in the kernel (pure gauge), so it
   adds no variable; away from it, it is a scalar with a curvature coupling, the stored model A with an added
   field. Not chosen: nothing new, and the dilation gauge field is not a stored object (G2 would fire: the
   stored tractor gauge field has no dilation part).
R3 (my own: the second connection is already in the pair). In GTG Omega is an independent gauge field (24
   components at first order). "The pair is the only variable" therefore does NOT imply "no state besides the
   two free directions": with a quadratic term in the field strength (the stored fifteen invariants of the
   frozen-point result include torsion squares) the rotation gauge field propagates states of its own that
   couple to spin. This is an attack on the stated equivalence and on any derivation from the gauge principle
   alone. Not chosen for filing: the spectrum of quadratic Poincare gauge theory is a long computation
   (Sezgin and van Nieuwenhuizen 1980, Hayashi and Shirafuji 1980: from memory, not read); kept as an argued
   objection for GA.

## Choice and kill conditions (registered BEFORE computing)
Choice: R1.
K1 (= G2): the counter-model needs an object not among the series' objects. Fires if making the normal pair mix
   needs anything beyond the stored linear rung field, its stored U(2) invariants and a curvature coupling of
   the kind the store already uses (xi_R).
K2: the mixing vanishes: the gradient at the family point of every U(2)-invariant quadratic is zero on the
   massless directions of the pure D-term (then the series' rung field admits no massless admixture and I
   report "none admitted" for this object).
K3: the massless normal pair is a gauge direction or is removed by the stored vacuum condition (then no state).
K4: with the mixing, the exchange at null momentum between conserved sources is still B(T1,T2) (no trace term).
Label planned: transport-absent.

## Status
Computed (exact; check.py of the entity below, six functions pass):
- K2 did NOT fire. The U(2)-invariant real quadratics on the rung summand are exactly four (36 unknowns, 144
  conditions, kernel 4): N, m, Re Q, Im Q. For F = 2(xN N + xm m + x8 Re Q + x9 Im Q) the gradient at the family
  point alpha = 0, beta = (-lam, 0) is -2 lam (x8, x9, 0, 0, xN - xm, 0, 0, 0): the normal pair mixes through
  x8, x9, the neutral rung unit through xN - xm, and gauge (Goldstone) and charged directions do not mix.
- K3 did NOT fire. Pure D-term at the stored vacuum level: Hessian rank 3, the two normal-pair directions in
  its kernel and off the gauge orbit (rank 3 + 2 = 5).
- K4 did NOT fire. With n scalars the exchange between conserved sources is (B + beta_p tr tr)/(f0 Q(p)),
  beta_p = Q S/(f0 + 6 Q S), S = sum c_i^2/(Q - mu_i). At null momentum beta_p -> beta0 = c0^2/(f0 + 6 c0^2),
  c0^2 = lam^2 (x8^2 + x9^2) for the pure D-term. Null kernel 6 + (number of massless scalars).
- K1 (= G2) did NOT fire: the only objects used are the stored linear rung field, its stored invariants and
  D-term, and a curvature coupling of the kind the store already carries (xi_R), read as a general invariant.
- What removes the counter-model (each a statement the store does not hold): (a) the constrained field (the
  cone Q = 0 or the lift locus) has no normal pair: on it Re Q, Im Q are constants; (b) x8 = x9 = 0, for
  instance by invariance of the curvature coupling under a phase of alpha alone (a symmetry of the D-term,
  broken by the stored k8, k9 terms); (c) a mass for both normal directions (free data 2W' + 4N*(k10 +- r);
  not protected by a symmetry in the pure D-term, so a loop mass is expected: argued, not computed).
- NOTE FOR GA (sibling): this fires your G1c on the linear field with the pure D-term unless x8 = x9 = 0, and
  confirms your G1b does not fire (gauge directions do not mix). I file the counter-model; the spin selection
  and the positive statement on the content are yours.

Candour: the massless normal pair with Yukawa couplings is excluded by observation, and the pure D-term is
excluded at tree level by the stored result itself (m_h = M_Z). The model is logical, like models A to D: it
shows that the stored premises do not imply the clause, without leaving the series' objects.

## Filed
synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field
(status proved under named hypotheses (M), (V); transport-absent). Gates: tp.lint 0 errors 0 warnings;
tp.checkone 6 of 6; tp.mutants no W413; check4 0 errors.
Labels: (i) to (iii) proved (rung invariants, exact); (iv) to (vi) proved under (M) (the first-order system of a
scalar multiplet with a curvature coupling, which the stored two-frame Reading argues from the standard action,
from memory); the Reading (independence of the clause on the stored content) argued; the loop mass of the
normal pair argued, not computed. No import. Nothing else filed (one strong entity).

## Kill conditions
G2 did NOT fire: the counter-model uses only stored objects (linear rung field, D-term, an invariant curvature
coupling). K2, K3, K4 did not fire. What did come out on the other side: for the CONSTRAINED rung field the
series' objects admit no such state at null momentum (the one mixing scalar has a mass), so the answer depends
on a choice the store has recorded (the linear field) and on three open data.

## The other two routes (argued only, not filed)
- R2, conformal-scale mode: the stored two-frame clause (vii) already shows a scale mode at the conformal value
  is in the kernel (gauge): it adds no variable. Away from that value it is a scalar with a curvature coupling,
  covered by the filed entity once the scalar is a stored one. A dilation gauge field of Cl(2,4) is NOT a stored
  object (the stored tractor gauge field has no dilation part): on that candidate G2 fires, object named.
- R3, attack on GA and on the record's word "equivalently": "the pair is the only gravitational variable" does
  not imply "no state at null momentum besides the two free directions". Omega is an independent gauge field;
  with any of the stored quadratic invariants of the field strength that contain torsion (the fifteen of the
  frozen-point result) it carries states of its own, coupled to spin. So the gauge principle (only h-bar and
  Omega) bounds the list of fields and not the list of states; the step from one to the other is the bound on
  derivatives (Q') again. Conversely my filed model has a third state with no third gauge field. The two
  formulations in the record are therefore different clauses: "no further field" and "no further state".
  Spectrum of quadratic Poincare gauge theory: Sezgin and van Nieuwenhuizen 1980, Hayashi and Shirafuji 1980,
  from memory, not read; no computation done here.
- On GA's route R2 (spin selection on the stored content): my clause (ii) agrees that gauge (Goldstone)
  directions do not mix (GA's G1b should not fire) and shows GA's G1c fires on the linear field with the pure
  D-term unless xi_8 = xi_9 = 0. A positive theorem on the content needs one of the three statements below.

## Bridge-hunter leads
Lead "Goldstone and scalar sector (E) against the scalar admixture model (G)": tested, this is the filed
entity. Goldstone directions do not mix; the normal pair does. For cluster E: the one-loop mass of the normal
pair in the pure D-term (EB's effective potential) decides whether the third state survives loops; if EB finds
the D-term not closed under renormalisation (E2), the k8, k9, k10 terms are generated and with them a mass.
No further lead was relayed to me.

## Unexpected links
- The open datum xi_R is four numbers for the rung field, not one; the stored induced-gravity weights
  1 - 6 xi_R use xi_N only. Couplings to Re Q, Im Q do not change the trace of the coupling matrix on the eight
  components (Re Q and Im Q are harmonic), so the quadratic Sakharov weight is unchanged by them (argued).
- The same alpha-phase symmetry that would forbid xi_8, xi_9 is broken by the stored potential terms k8, k9
  and kept by k10: the clause in G is tied to a symmetry question of the scalar sector in E.
- Linear against constrained rung field: a third place where that choice is observable in principle.

## Proposed text for the open-problem record (op.einstein-from-the-field-theory, under `known`)
(9 December.) The clause that the pair is the only gravitational variable is not implied by the stored content.
The linear rung field has four invariant curvature couplings (to N, m, Re Q, Im Q), of which the store had
carried one; the couplings to Re Q and Im Q mix the normal pair with the first-order field, and for the pure
D-term, where the normal pair has no mass, conserved sources exchange at null momentum
(B + beta_0 tr tr)/f_0 with beta_0 = lambda^2(xi_8^2 + xi_9^2)/(f_0 + 6 lambda^2(xi_8^2 + xi_9^2)): the stored
model A from a stored field (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-
pair-mixed-with-the-first-order-field}; tree level, first order, under its hypothesis (M)). For the constrained
rung field no such state exists. The clause on the stored content is therefore decided by: linear or
constrained field; xi_8 = xi_9 = 0; masses of the normal pair. "No further gauge field" and "no further state
at null momentum" are different clauses (the rotation gauge field can carry states of its own under a
quadratic term in the field strength: argued).
Attack item to add: compute the one-loop mass of the normal pair in the pure D-term (shared with
op.qft-bosons-and-the-rung-field); decide whether a symmetry of the rung field (the phase of alpha alone)
is a premise.

## What the maintainer would change, exactly
1. Add the entity to the problem's `entities` list and the paragraph above to `known`.
2. Reword the attack item of 30 November (second run): replace "equivalently that conserved sources exchange no
   state" by "and, separately, that conserved sources exchange no state".
3. In the notes that call xi_R "the doublets' curvature coupling, an open datum": say it is four numbers for
   the linear rung field.
4. No status change, no assumes edge, no postulate.

## Decisions for Leon
D1. Linear or constrained rung field for the purposes of the gravitational clause (constrained: the clause
    holds at null momentum on the stored content at first order; linear: it needs a premise).
D2. Whether to adopt "the curvature coupling of the rung field is a function of N and m alone" (xi_8 = xi_9 =
    0), for instance as invariance under the phase of alpha alone, or leave the two couplings open data.
D3. Whether the record splits the clause into "no further field" and "no further state" (recommended).
D4. Hypothesis (M) stays local to the entity (recommended); its identification rests on the standard action,
    from memory (Brans and Dicke 1961; multi-scalar curvature couplings as in two-doublet Higgs inflation),
    nothing imported.
D5. Whether the one-loop mass of the normal pair is put to the next run (it decides whether the model survives
    beyond tree level).
