# Attack FA (cluster F, angle A constructive): op.curvature-coupling-across-subjects

Target: the last exit of the success clause, "a derivation of the curvature coupling of the rung field's
doublets beyond tree level": the one-loop logarithmic running of the four invariant curvature couplings of the
linear rung field, as a linear system for the departure from the conformal point.

Status of this file: routes, choice and kill conditions were written before any script was run (hand
estimates only preceded them, and are marked as expectations, not results).

## 1. Orientation (direct lookups)

- The record (9 December entry): the rung field has four invariant curvature couplings,
  F = 2(xi_N N + xi_m m + xi_8 Re Q + xi_9 Im Q); the tree reading is all four zero; "the one-loop form, a
  multiple of the departure from the conformal value, is cited from memory and not derived"; "the running of
  xi_8 + I_4 xi_9 through the same family form that makes the odd quartics run is argued, not computed".
- synthesis.curvature-couplings-of-the-linear-rung-field-...@1: clause (i) four couplings (proved).
- synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings@1: hypothesis (L),
  the stored one-loop formula 16 pi^2 beta_V = (1/2)[tr V''^2 + 3 tr M_V^4 - 2 tr (M_F M_F^dag)^2]
  + phi.gamma.grad V, gamma = Y_2 + 3 sum g_A^2 t_A t_A, gauge lines in LANDAU gauge; Y_2(phi, phi) =
  12 S N + 24 Re(z conj Q) with both family couplings. Its check.py has the exact machinery (the eight real
  components from the GA product, the generators from rung bivectors, the family mass matrix).
- Stored spectra on the Einstein static field: the attachment's helicity-s module has energies k with
  multiplicity k^2 - s^2 (synthesis.attachment-modules-give-sakharov-weights-...@4); at gauge parameter one the
  time component, the exact part and the ghost pair all have squared frequency (l+1)^2 - 1
  (synthesis.krein-quartet-drops-...@3, clause (i)). Stored weights: 1 - 6 xi per real scalar, 1 per Weyl field,
  -4 per vector at gauge parameter one.
- Stored extension rule on the flat field (the store's scheme for logarithms):
  synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-...@5, clause (ii): s^-2 = -(1/4) lap(L/s),
  lap(1/s) = -4 pi^2 delta; the extension Fact synthesis.imported-epstein-glaser-...@2.
- What the store does NOT hold (searched: heat kernel, scaling degree, Hadamard, anomalous dimension,
  conformal coupling): no a_2 coefficient with the square of the potential term; no scalar Hadamard coefficient
  v_0 = (1/2)(m^2 + (xi - 1/6)R); no scalar self-energy at gauge parameter one (the stored gamma is Landau);
  the coincidence value of the Dirac parametrix's V is named as "a hypothesis that is not stored" in
  synthesis.vacuum-polarisation-kernel-on-a-gravitational-field-...@2.
- The stored ceiling: 6e14 GeV (the descent ceiling used in the heating results). Weak scale to ceiling is
  about 29.5 units of ln(mu).

## 2. Routes

R1 (the problem's own: constant fields on the Einstein static field, gauge parameter one).
  For a constant value phi of the rung field on the Einstein static field of unit radius (R = 6) the quadratic
  fluctuation operators have explicit spectra built on the stored ones: a helicity-s family at squared
  frequency k^2 + mu, multiplicity k^2 - s^2. The logarithm of a regulated zero-point sum is the 1/k
  coefficient of multiplicity times frequency, an exact rational function of mu: -(mu^2 + 4 s^2 mu)/8 per
  state. Scalars: mu = eigenvalues of V'' + R(xihat - 1/6). Weyl fields: mu = eigenvalues of M_F M_F^dag.
  Vectors at gauge parameter one: transverse part mu = M_V^2 with s = 1; the time component, exact part and
  the scalars mix through g A.d(q).(t phi), and the mode determinant has to be computed (expected: a
  polynomial in p^2 = omega^2 + k^2 - 1 whose power sums are tr S and tr S^2 - 2 tr(G S)).
  Delivers: the logarithmic term of the static energy to first order in R, i.e. the potential-like part of
  the running of U = V + (1/2) R F. Needs in addition: the logarithm of the kinetic term (field
  renormalisation) at gauge parameter one, from the flat field by the stored extension rule.
  Fails if: the mixed determinant is not a polynomial in p^2 (curvature entering the mixing); or kinetic and
  curvature logarithms do not combine into the conformal combination (then KF2 fires).
R2 (from another subject: the scaling-degree route, quantum-fields).
  The Wick square of a scalar scales with a logarithm whose coefficient is the coincidence value of the
  Hadamard coefficient, (1/(8 pi^2))(m^2 + (xi - 1/6) R); inserted in the quartic vertex this is the scalar
  loop of the running. Delivers the scalar loop on any field (not only the Einstein static one).
  Needs: the first Hadamard transport equation for the scalar (derivable from the stored Van Vleck data) and,
  for fermion and gauge loops, the same for the Dirac and vector parametrices, which the store names as not
  stored. Fails for the fermion and gauge loops: KF1 would fire with two missing rules.
R3 (own: the spurion route).
  If at X = 0 the logarithmic terms are invariant under local rescaling of the displacement gauge field, the
  conformal point is fixed, and R X enters every loop only through the operator V'' + R Xhat, exactly as a
  mass matrix would; then L is the running of a mass matrix, read off (L) by adding a quadratic form to V.
  Delivers L in a few lines from (L) alone. Needs: rescaling invariance of the logarithmic terms with
  gauge-fixed vectors (the gauge fixing breaks it), which is not stored: a hypothesis, not a derivation.
  Use: as a cross-check on R1 (R1 must reproduce the mass-matrix running of (L)).

Choice: R1, with R3 as a cross-check and R2 named as the general-field form of the scalar loop. Reasons: R1
uses only stored spectra plus one new mode determinant, is exact (rational coefficients), is at the stored
gauge convention (parameter one), and computes the gauge and fermion loops instead of assuming their
conformal form; R2 lacks two stored rules; R3 assumes what is to be derived.

## 3. Kill conditions (registered before computing)

KF1 (run's): the store lacks a loop rule the computation needs. Candidates named now: (a) the reading of the
  logarithmic term as local and covariant, so that on constant fields it is beta_V + (1/2) R beta_F + c R^2
  and one static field fixes beta_F (the stored Hollands-Wald Fact covers a real scalar only); (b) the massive
  spectra k^2 + mu (stored spectra are massless); (c) the scalar self-energy at gauge parameter one. Each one
  that cannot be derived in the entity becomes a named hypothesis.
KF2 (run's): the conformal point is not fixed at one loop: the R-linear logarithm at Xhat = 0 does not vanish
  after the field renormalisation. First-class result if it fires.
KF3 (mine): the flat limit of R1 at gauge parameter one, with the kinetic logarithm computed at gauge
  parameter one, does not reproduce the stored formula (L) (whose gamma is Landau). Then the mode computation
  or the gauge treatment is wrong and nothing on the gauge loop is filed.
KF4 (mine): the map X -> beta_X does not close on the four invariants N, m, Re Q, Im Q.
KF5 (mine, for the window): the hypothesis of the sign statement (see below) fails at the stored weak-scale
  values; then the window question is reported undecided, not answered by a numerical integration alone.
KF6 (mine): the stored closure result's Y_2 normalisation does not equal tr M_F M_F^dag on the family
  (then the fermion term's conformal combination is not what the stored gamma uses).

Expectations written before running (hand estimates, to be confirmed or refuted):
  E1: 16 pi^2 dF/dt (phi) = 2 tr(V''(phi) Xhat) + 2 phi.(Y_2 + 3 sum g^2 t t).Xhat.phi, Xhat = xihat - 1/6.
  E2: at the D-term point the scalar and gauge loops are diagonal on (N, m, Q):
      -(3 g^2 + g'^2), (-3 g^2 + g'^2), -(6 g^2 + 2 g'^2); the family couplings add 12 S to each and
      the mixing 24 z between N and Q.
  E3: with both family couplings, from the tree reading, 16 pi^2 d(xi_8 + I_4 xi_9)/dt = -4 z (up to the
      sign convention of Im Q): the couplings to Re Q, Im Q do not stay zero.
  E4: X_N keeps its sign from weak scale to ceiling (mixing 24 |z| T about 0.07, T = 29.5/(16 pi^2)).

## 4. Work log (all scripts in work/FA/; exact rationals unless marked)

- L_general.py: the map X -> 16 pi^2 beta_X closes on (N, m, Re Q, Im Q) for each of the ten quartics, g^2, g'^2
  and the family couplings (KF4 did not fire); it is symmetric; E1, E2 confirmed. Closed form recorded in the
  entity, clause (v). It is the two-doublet mass-matrix running (48 k1 = 6 lambda_1 etc.; R3 cross-check).
- cross_checks.py: KF6 did not fire (phi.Y2.phi = tr M_F M_F^dag exactly). KF3 did not fire: at gauge
  parameter one the static logarithm's flat part, (1/2)[tr V''^2 + 3 tr M_V^4 - 2 tr(G V'') - 2 tr(MM^dag)^2],
  plus phi.(Y2 + 2 sum g^2 tt).grad V equals the stored (L) exactly (with 1 or 3 in place of 2 it does not).
- modes.py: the 16 x 16 block of time component, exact part and scalars at gauge parameter one has determinant
  det(p^2 + M_V^2) det(p^4 + p^2 S + G S)/p^8 (exact, three (omega, kappa); lowest harmonic too). The static
  logarithm assembled from the spectra satisfies
  (1/2) B + phi.gamma_1.grad U = beta_V(L) + (R/2)[2 tr(V'' Xhat) + 2 phi.gamma_0.Xhat.phi] + (R^2/2) tr Xhat^2
  exactly at generic couplings: KF2 did not fire. The gauge loop's static logarithm at Xhat = 0 is
  +(R/3) tr M_V^2 and its kinetic logarithm -(R/3) tr M_V^2: conformal only when both are computed.
- Midway read of attack-FB.md: FB tests the same point by the stored heat-kernel Fact
  (synthesis.imported-heat-kernel-coefficients-and-background-field-gauge), which I had missed in orientation;
  pinned now for the locality of the logarithm and cross-checked for scalar and Weyl loops. FB's A2 (the
  Landau-gauge gamma against a gauge-parameter-one direct term) is exactly KF3 and is answered by the identity
  above; FB's A4 (kinetic form mixing) is answered in clause (v): Xhat is the curvature form less one sixth of
  the kinetic form, and in (L) the symmetric gamma keeps the kinetic form unit; FB's A3 (zero is not stable) is
  confirmed and stated in clause (vi).
- fit_beta.py, flow.py, flow2.py (floats; not evidence): one-loop flow from m_t = 173 GeV to 6e14 GeV with the
  stored inputs; Theta = 0.0100 at the ceiling; X_N in [-0.180, -0.149] (tree reading at m_t) or
  [-0.202, -1/6] (tree reading at the ceiling); KF5 did not fire. Side observation: k1 = k2 < 0 above 6.6 TeV.
- Prior art looked up: Markkanen, arXiv:1707.03415, eq. (3.5) (one-doublet form); agrees with the one-doublet
  limit of L.
- Second read of attack-FB.md (its section 4): FB's independent routes (the Weyl loop from the stored
  heat-kernel Fact with a varying mass, ratio 1/6; the gauge loop in a background gauge that removes the
  first-derivative mixing, ratio 1/6; the first column of L by the Laplacian of the quartic) agree with clauses
  (iv), (v), (vi). FB files nothing on this problem and asks four scope fixes, all applied in the entity:
  F1 clause (viii) names its branch (quartics at the D-term point at m_t; k1 = k2 < 0 above 6.6 TeV; the
  transmutation branch does not reach the ceiling perturbatively) and says the criterion (vii) carries the
  conclusion; F2 the Reading says the tilt fit's stage is before the descent and rests on the retired (P1);
  F3 "fixed at one loop" throughout, and (Z) is about logarithms only; F4 the link to the first-order field
  carries the qualification of FB's A4.
- Gates on the entity: tp.lint 0 errors 0 warnings; tp.checkone 7 of 7 pass; tp.mutants ok on every function
  (survivors are sample inputs); colony/check4.py 0 errors, 0 other findings.

## 5. What was established (labelled)

Entity filed: `synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point`
(store/claims/<id>/entity.md, proof-main.tex, check.py; status proved, hypotheses named; one entity only).

Hypotheses named in the statement (none a new premise): (L) the stored flat one-loop formula; (A) the
gauge-fixed action at gauge parameter one; (Z) the logarithm is a local covariant term read on the Einstein
static field from the regulated zero-point sum (locality for Laplace-type operators is the stored heat-kernel
Fact, pinned). The Krein premise enters as in the pinned results; no assumes edge.

| clause | content | label |
|---|---|---|
| (i) | a helicity family at k^2 + mu, multiplicity k^2 - s^2, has zero-point logarithm -(mu^2 + 4 s^2 mu)/16 per state; its L^2 term gives the stored weights 1 - 6 xi, 1, -4 | proved |
| (ii) | modes at a constant value, gauge parameter one: block determinant det(p^2 + M_V^2) det(p^4 + p^2 S + G S)/p^8 and its power sums | proved given (A) |
| (iii) | static logarithm B, with its term linear in the curvature scalar | proved given (A), (Z) |
| (iv) | kinetic logarithm at gauge parameter one is Y_2 + 2 sum g^2 t t; identity (1/2)B + phi.gamma_1.grad U = beta_V(L) + (R/2) beta_F + (R^2/2) tr X^2; gauge and Weyl loops conformal only when static and kinetic terms are both taken | proved (Weyl part of gamma_1 given (L)) |
| (v) | dX/dt = L X, L symmetric, closed form; conformal point fixed at one loop | proved given (L), (A), (Z) |
| (vi) | D-term point: diagonal -(3g^2+g'^2), -3g^2+g'^2, -(6g^2+2g'^2), plus 12 S and the mixing 24 z; tree reading not preserved; xi_8 + I4 xi_9 runs with -4z; plane xi_8 = xi_9 = 0 invariant iff k4 = k6 = -z1, k5 = k7 = -z2 | proved given (v) |
| (vii) | sign criterion: Theta < 1 implies X_N < 0 and |u| <= Theta |X_N|; unconditional if D <= a | proved |
| (viii) | along the stored one-loop flow from 173 GeV to 6e14 GeV: Theta = 0.010; xi_N within [-0.035, 0.018] for the tree reading imposed at either end; the tilt window is not reached | computed (floating point, not certified) |
| Reading | the tree reading holds at one scale only; B = -48 X_N stays in [7.1, 9.7]; the doublets are not the tilt's scalar at one loop | argued |

Answers to the three questions of RUN.md:
1. Is the conformal point fixed at one loop on the stored content? Yes (proved given (L), (A), (Z)), for scalar,
   Weyl and gauge loops together at gauge parameter one. KF2 did not fire.
2. Can xi_N reach [1.5225, 1.5481] between the weak scale and the ceiling from the tree reading? No. The sign
   of the departure is preserved (criterion proved; its quantity 0.010 against the bound 1 is computed), so
   xi_N < 1/6 throughout; the computed values stay within 0.035 of zero.
3. Do xi_8, xi_9 stay zero if they start zero? Not on the stored content with both family couplings: from the
   tree reading their slope is -4 conj(y) ytilde /(16 pi^2) (proved given (v)); they reach about 1e-3 at the
   ceiling (computed). They do stay zero with one family coupling on the branch k4 = .. = k7 = 0, and at the
   conformal point.

Kill conditions: KF1 fired in part (three rules named: (A), (Z), and the use of (L) for the Weyl kinetic
term; the massive spectra and the kinetic coefficient at gauge parameter one were derived, not assumed).
KF2, KF3, KF4, KF5, KF6 did not fire.

Success clause of op.curvature-coupling-across-subjects: met by its last exit ("a derivation of the curvature
coupling of the rung field's doublets beyond tree level"), at one loop and under the named hypotheses. The
other exit (identify the tilt's scalar or show no stored field can be it) is not met; this result only removes
the doublets as a candidate at one loop.

Next step (not done): a certified enclosure of clause (viii) by the interval method of the stored running
result; the running of y (the smaller family coupling) from the general Yukawa formula; two loops.

## Unexpected links

- einstein / op.einstein-from-the-field-theory: the stored counter-model (the normal pair as a gravitational
  scalar) is absent when xi_8 = xi_9 = 0. That plane is not invariant under the one-loop flow when both family
  couplings are present (slope -4z from the tree reading), which turns the record's "a tuning, not a symmetry
  statement" into a computed coefficient. At the conformal point the plane is kept (X = 0 is fixed at one
  loop), so "conformal doublets" is the one reading of the four couplings that is stable at one loop.
  Qualification (FB's A4, accepted): this is a statement about the four numbers in the components in which
  the kinetic form is the unit one; with both family couplings the stored vacuum moves at one loop (closure
  result (iv)(a)), and which directions then mix with the first-order field at the conformal point is not
  decided here. The entity's Reading carries this qualification.
- einstein / induced coefficient: B = 8(1 - 6 xi_N) = -48 X_N at gauge parameter one. The stored value B = 8
  is the value at the scale of the tree reading; the sign of B is the sign of -X_N and is preserved by the
  criterion of clause (vii). At the conformal point B = 0 is stable at one loop (the stored cancellation at
  three generations would then be a property of the content too, which Leon's decision of 9 November set
  aside in favour of the tree reading: the two stored readings differ in whether they are stable under the
  running).
- quantum-fields / stored (L): the stored formula's gauge terms are in Landau gauge while the stored
  convention for induced coefficients is gauge parameter one. The identity of clause (iv) shows the two are
  consistent for the running of V: kinetic 2 plus the mixing term 1 equals the Landau 3. This is an
  independent exact confirmation of the gauge terms of (L) on the rung field.
- quantum-fields / rung quartics: along the one-loop flow from the D-term point at m_t with the covariant
  completion (both doublets at top strength), k1 = k2 < 0 above about 6.6 TeV (computed, floats). The stored
  D-term branch therefore has a one-loop instability scale of a few TeV for the quartic along alpha or beta
  alone; not examined further here, and not in any stored result that I found.
- dark-energy / tilt: the tilt window needs the departure X_N = +1.36, positive and 8 times the tree reading's
  size; a scalar with xi near 1.5 would have B-weight 1 - 6 xi near -8 per component.

## Proposed text for the open-problem record (op.curvature-coupling-across-subjects)

`known`, appended:
"(30 December 2026.) The doublets' coupling beyond tree level, at one loop. Under the stored flat one-loop
formula, the gauge-fixed action at gauge parameter one and the zero-point reading of the logarithm on the
Einstein static field, the departure $X = (\xi_{N} - \tfrac16, \xi_{m}, \xi_{8}, \xi_{9})$ of the four
couplings from the conformal point obeys $16\pi^{2}\,dX/d\ln\mu = \mathbf{L}X$ with a symmetric matrix linear
in the quartics, $g^{2}$, $g'^{2}$ and the family couplings, the running of a two-doublet mass matrix
(\claimref{synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point}).
The conformal point is fixed at one loop for the scalar, Weyl and gauge loops together; the gauge and Weyl loops
are conformal only when the logarithm of the kinetic term (coefficient $2$ at gauge parameter one, against the
Landau $3$ of the stored formula) is taken with the static one (proved under the named hypotheses). The tree
reading, all four zero, is not preserved: it holds at one scale, and with both family couplings
$\xi_{8} + I_{4}\xi_{9}$ runs from it with $-4\bar{y}\tilde{y}$ (proved given the system). The sign of the
departure of $\xi_{N}$ is kept under a stated criterion, met at the stored inputs with a margin of a hundred;
between $173$ GeV and $6 \times 10^{14}$ GeV, on the branch with the quartics at the D-term point at $m_{t}$,
$\xi_{N}$ stays within $0.035$ of zero and does not reach the tilt window (computed, not certified); on the
transmutation branch nothing is concluded above a few TeV."

`attack`, third item, appended:
"Done at one loop (30 December 2026): the one-loop form is derived, as a linear system for the four couplings,
and the running of $\xi_{8} + I_{4}\xi_{9}$ through the family form is computed
(\claimref{synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point}).
What remains of the item: the scale at which the tree reading is imposed (a decision), a certified enclosure of
the flow, and two loops."

`success`: the last exit is met at one loop; the problem stays open on its first exit (identify the scalar of
the tilt fit among the series' fields, or show that no stored field can be it). Suggested status: still
`reformulated`, with the statement's last sentence changed to "What remains: identify the scalar of the tilt
fit among the series' fields, or show that no stored field can be it; and the scale at which the doublets'
tree reading holds."

## What the maintainer would change, exactly

1. store/open_problems.yaml, op.curvature-coupling-across-subjects: append the two texts above to `known` and
   to the third `attack` item; add the new entity id to `entities`; change the last sentence of `statement` as
   above.
2. synthesis.curvature-couplings-of-the-linear-rung-field-...@1, extraction note: where it says the vanishing
   of the couplings to Re Q and Im Q "would be a tuning and not a symmetry statement", add a pointer to the
   new entity's clause (vi) (slope -4z). No change of statement or status.
3. synthesis.attachment-modules-give-sakharov-weights-...@4, Scope paragraph, and
   synthesis.krein-quartet-...@3 (iv): the value B = 8 is "at the scale of the tree reading"; a wording note,
   if Leon takes decision 1 below.
4. synthesis.one-loop-closure-...@1: optional note that its formula (L), in Landau gauge, is reproduced at
   gauge parameter one by the new entity's clause (iv).
5. No new postulate, no assumes edge, no imported entity, no reference added to store/references.yaml.

## Decisions for Leon

1. The tree reading "all four couplings zero" (decision of 9 November, restated 9 December) is not preserved
   by the one-loop running. At which scale is it imposed: the weak scale, the ceiling, or is it replaced by the
   conformal point, which is the only reading stable at one loop? Recommendation: keep zero as the stored
   reading and record that it is a statement at one scale, left open, since nothing stored selects the scale;
   note that the conformal reading would restore B = 0 on the content and remove the normal pair's mixing.
2. Record hypotheses (A) and (Z) as conventions of the description (beside the gauge-parameter convention of
   4 December), or leave them as hypotheses of this one result? Recommendation: leave them as hypotheses.
3. Import Markkanen's equation (3.5) (arXiv:1707.03415; looked up this session through a fetched copy of the
   text) as a Fact for the one-doublet comparison, or leave it as prior art in the note? Recommendation: leave
   as prior art; the entity does not depend on it.
4. The general statement (Buchbinder, Odintsov, Shapiro 1992) is cited from memory as prior art only.
5. Side observation for a later run, not filed: on the stored one-loop flow from the D-term point with the
   covariant completion, k1 = k2 turn negative above about 6.6 TeV (floats, uncertified).
6. Clause (viii) is a floating-point integration; a certified version is possible with the stored interval
   method but was not done.
7. (Fix round.) The store computes this entity's ledger as "essential" because the computed ledger follows the
   pins (the rung field's defining results are essential); the argument is transport-absent and the text now
   says both. Declare a ledger class on it and on the stored closure result, or leave the computed one? See
   fixes-FA.md.

Fix round: see findings/fixes-FA.md (all nine referee fixes applied; the tilt conclusion is computed and holds on
one branch only; a second route by the stored heat-kernel Fact added; check has 8 functions).
