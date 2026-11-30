# Attacker XB (adversarial, cross-route; bridge-hunter): op.einstein-from-the-field-theory

Status: sections 1 to 3 written BEFORE any computation. Results are appended below and labelled
proved / computed / argued.

## Leads for PA / FA / LA
(the first four were written before computing; the midpoint leads M1 to M4 follow them; all are in bridges.md)

- M1, for PA and LA (computed, work/XB/pole.py). On sources conserved at a null momentum k,
  (1/2) sum over the two free directions of <T1, e><e, T2> = <T1, T2> - (1/2) tr T1 tr T2 = B(T1, T2), exactly
  (36 pairs at three null momenta). So if the only states at null momentum that conserved sources exchange are
  the (TT) pair, each read through the stored response, the residue of the exchange at Q(p) = 0 is g^2 B: the
  whole first-order long-range exchange, trace part and static coupling included, with no clause about the
  source off the cone. A seventh kernel direction at null momentum (a scalar without a mass, clause (ii) of my
  entity) is exactly what adds beta tr tr. PA's blindness to a scalar second variable and LA's "Einstein's pole
  whenever a(0) = 1" are the two sides of this.
- M2, for FA (argued; answers the link FA flagged). eps(I, V, F, F) - Y(F, F) = tr(Ric0^2) is on shell
  (8 pi G)^2 tr(T0^2): a contact coupling of the trace-free stress with itself, nothing in vacuum. LA's clause
  (ii) says the same at first order for every fourth-order member: the departure from Einstein's exchange is
  regular at Q(p) = 0, so to first order in its coefficient it is a contact term between stresses. For the
  scalar direction this is exact, not perturbative: clause (iii) of my entity (a change of frame).
- M3, for FA and LA (lookup). The stored hypothesis (P) is not kept by the stored matter: the Maxwell and scalar
  densities need the frame itself (the inverse of the coframe that (P) allows), and given LA's hypothesis (L)
  their logarithms put the Weyl square into the gravitational functional with the fixed slope 37/(480 pi^2).
  So (P) with (T) can hold for the density at one scale only.
- M4, for LA and PA (computed from two entities). No value of the open datum xi_R makes the scalar direction
  of the derivative clause exact in the frame of the stored definition: at xi_R = 1/6 LA's R^2 slope
  (1 - 6 xi_R)^2/(288 pi^2) vanishes and the tree mixing c = xi_R v of my entity does not (model C form with
  mu = 2 c^2/(f0 m^2) at low momentum); at xi_R = 0 the mixing vanishes and the slope is 40 units.

- PA (pre-computation lead, from stored texts only). Hypothesis (LOC2) of the stored closure result admits no
  term coupling the gravitational momentum to matter. A rung field with curvature coupling xi_R != 0 has such a
  term in the frame of the stored definition (the term xi_R phi^2 R, split on a slice, holds the product of the
  trace of the momentum and the scalar's momentum). The store holds xi_R as an open datum, and
  synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt records xi_R = 1/6 as forced
  for the attachment's helicity-0 module. So "matter coupled without derivatives" is a premise of route 1 that the
  stored content does not grant; it needs a name.
- PA. The adopted Henneaux-Teitelboim promotion (dark-energy.imported-henneaux-teitelboim-promotion) already adds
  a gravitational canonical pair beyond (h, pi): Lambda and its conjugate time. "h-bar and Omega as the sole
  gravitational variables" is false in the store's own letter; harmless (Lambda free is the stored conclusion),
  but the statement of route 1 has to allow it.
- FA. synthesis.curvature-only-tractor-actions-are-macdowell-mansouri already classifies the admissible actions
  under: polynomial, inverse-frame-free, curvature-only, I and X algebraic. The tractor Yang-Mills form needs the
  Hodge dual, so it is outside that class, not inside it. The question for route 2 is then whether
  "inverse-frame-free" is a principle or (Q) restated; see section 2, route 2.
- LA. Where the induced quadratic coefficient B is zero or negative (stored: -36 plus scalars for the chain's
  content; zero at three separate generations under the frame cut-off) the two-derivative term is not induced with
  the right sign, so the scale below which "low energy" holds is set by a tree-level 1/G that the route has to
  posit. Positing the Einstein-Hilbert term with its coefficient is the leading part of (Q).

## 1. Orientation (direct lookups, no computation)

Read: BRIEF, POLICIES, RUN.md; the earlier report's section E, attack-EA, attack-EB, bridges; conventions; the
open-problem record; the field-equation theorem (Q), (C); the four-models entity; the closure entity ((CAN),
(CON), (DS), (LOC2), (FC)); (FS); the frozen-point entities (Weyl square on transport; symmetric slot;
curvature-only actions are MacDowell-Mansouri; inverse-frame-free gauge field; infinitely stiff); the imported
Mardones-Zanelli and Holst Fact; the Henneaux-Teitelboim promotion; the induced-gravity and Krein-quartet
results; the trace-anomaly result; the de Sitter rate result (rung field with (Min) minimal coupling as a
hypothesis); the Weyl-flat result (unimodular mechanism).

What the store already settles and I do not redo: sufficiency of (Q') and (C'); models A to D; closure at second
order; that covariance with (TT) gives no coupling; the converse of the first law; that (FS) is independent.

## 2. Routes considered (per candidate principle: counter-model or circularity)

Route 1 target (path independence with one generator).
 R1a. Scalar-tensor model through the stored rung field: first-order fields (h, phi) about (flat, phi = v) with
      curvature coupling xi. Delivers: a theory from one quadratic form (one generator), displacement invariant,
      conserved, with four constraints, whose equation in the stored frame is not (Q'), (C'). Needs: v != 0 and
      xi != 0. Fails if a local change of variables makes it Einstein's with matter responding to the same field
      (then it is a relabelling), or if a stored result forces xi = 0.
 R1b. Unimodular gravity: trace-free equation with conserved source. Delivers at most: the trace part of the
      source clause is not independent. Expected: not a counter-model (Lambda free is the stored conclusion).
 R1c. Circularity: path independence = (FC) with the structure functions given; one generator = additivity of the
      matter's generators = (CON) minus the weak vanishing. Test by lookup against the closure entity's hypotheses.
Route 2 target (frozen point selects the two-derivative term).
 R2a. Tractor Yang-Mills form on the connections preserving I: compute it in GTG variables (expected: square of
      the full curvature plus an Einstein-Hilbert and a volume term), gauge invariant under the stabiliser of I.
 R2b. The auxiliary-field device: a form polynomial in the fields with no inverse frame and an auxiliary
      bivector-valued scalar reproduces the Hodge-dual quadratic form. If the stored Maxwell and scalar matter are
      admitted this way, the same device admits the Yang-Mills form of the tractor curvature.
 R2c. Circularity: given an action principle and the stored imports (Lovelock; Mardones-Zanelli), is
      inverse-frame-free equivalent to (Q)?
Route 3 target (low-energy reading).
 R3a. A two-derivative non-Einstein model survives every low-energy limit: models A, B (stored), and R1a at m = 0.
 R3b. Circularity of the scale: G through an unfitted cut-off; the ratio of the induced curvature-squared
      coefficient to the induced 1/G; the case B <= 0.
Own route (cross-route).
 R4. One model against all three principles at once, and the premise count of each combination.

## 3. Choice and kill conditions (registered before computing)

Choice: R1a and R2b as exact models (they are the two places where a stored datum, xi_R and the stored matter
actions, itself supplies the counter-model, so nothing is invented); R1b, R1c, R2c, R3b by lookup and short
arithmetic; R4 as the synthesis. R2a only as far as FA does not do it (FA's item 1 lists it).

Kill conditions.
- X1 (RUN.md). Each principle is equivalent to (C) or (Q) given the stored premises: no premise is saved.
- XB1. The scalar-tensor model is, after a local change of variables, the stored first-order Einstein equation
  with the whole stress as source AND the other matter responding to the new field through the stored response
  (R) alone. Then it is no counter-model, only a relabelling. (Expected: the first half holds, the second fails,
  the other matter responding to the scalar as well: model A realised by a stored field.)
- XB2. A stored result forces xi_R = 0, or forbids a vacuum value of the rung field: then R1a is not consistent
  with the stored premises and the lead dies.
- XB3. Unimodular gravity with a conserved source differs from the stored conclusion (Einstein map plus a free
  constant): then it is a counter-model. Expected not to fire; if it does not, the unimodular lead yields only
  the statement that the trace part of the source clause follows from the trace-free part with conservation.
- XB4. The auxiliary-field form needs the inverse frame, or is not gauge invariant with the frozen point: then
  the stored hypothesis (P) does exclude the Yang-Mills form and route 2 bounds derivatives inside its class.
- XB5. A stored datum fixes the cut-off or 1/G in units the route can use: then the low-energy scale is not
  circular.
- XB6 (against myself). If the scalar-tensor model's departure from Einstein vanishes below the scalar's mass,
  it is not a counter-model to route 3; say so and use the massless case, which is not a stored field.


# RESULTS (appended after computing; sections 1 to 3 above are unchanged)

## Filed
`store/claims/synthesis.first-order-field-with-one-scalar-mixing-in-two-frames/` (entity.md, proof-main.tex,
check.py), version 1, status proved, subject einstein, open problem op.einstein-from-the-field-theory. One
entity; the second slot is not used. No reference appended.
Gates (lock 1) after the last edit of check.py: tp.lint 0 errors 0 warnings; tp.checkone 7 of 7 pass;
tp.mutants every function ok, no W413 (survivors 0, 0, 0, 1, 0, 0, 2 of 8; the first function was tightened
once after a W413). After that only wording of clause (vii) in entity.md was touched before the last lint.
Scratch: work/XB/st_model.py (first model), dbg.py, pole.py (M1), mutants.log.

## 4. Route 1 (path independence with one generator)

4.1 The scalar second variable (R1a). Labels as marked.
- proved (entity, clause (i)): a scalar chi mixes with the first-order field, under one quadratic form (S),
  displacement invariance (D) and at most two derivatives (L), in one way: through c chi R_p[h]. The system is
  (f0 G_p[h] + 2c (Q id - P_p) chi, z (Q - m2) chi + c R_p[h]).
- proved (iii): h = h' + (2c/f0) chi id removes the mixing: f0 G_p[h'] = T, and
  (zeta Q - z m2) chi = j + (c/f0) tr T, zeta = z + 6 c^2/f0. Exchange in the first frame:
  (B(T1, T) + beta_p tr T1 tr T)/(f0 Q), beta_p = (c^2/(f0 zeta)) Q/(Q - z m2/zeta).
- proved (iv), (v): without a mass the first frame is the stored model A with beta = -6c^2/(z f0 + 6c^2),
  between -1 and 0; with a mass it is the form of the stored model C with mu = 2c^2/(z f0 (m2 - Q)).
  (Corrected in the fix round: model A is such a field without a mass; model C exactly is the auxiliary case
  z = 0, outside (N); a propagating scalar with a mass has model C's operator form with static strength
  2c^2/(z f0 + 6c^2), below model C's 1/3. See fixes-XB.md.)
- proved (vi): in the first frame the velocities of the field's spatial trace and of chi are mixed (cross entry
  of the inverse form c/(z f0 + 6c^2)): the matter's energy holds the field's momentum. That frame is outside
  (LOC2) of the closure result and outside PA's hypothesis (R).
- proved (vii): the scalar's own part at curvature coupling 1/6 is the unique one unchanged by a change of
  scale (f0 = -v^2/6, c = v/6).
- argued: the identification f0 = 1 - xi v^2, c = xi v for a scalar of curvature coupling xi and value v
  (standard action, from memory; agrees with the stored tree term -8 pi xi_R v^2).
Outcome for P1 and XB1. P1 fires (PA's item 6 is the canonical form), but with a qualification that changes
what it means: the model IS the stored first-order equation with the stored source, in the frame h'. It is a
counter-model to (Q'), (C') only if the frame is fixed beforehand, by requiring that the other matter respond
through the stored response alone with no coupling of its trace to a scalar. XB1 fired in part (a relabelling;
the matter then responds to the scalar too). XB2 did not fire: xi_R is an open datum, (Min) is a named
hypothesis of the de Sitter rate result, and 1/6 is recorded for the attachment's helicity-zero module.
XB6 fired: with a mass the departure dies below the shell (beta_p -> 0), so the stored rung field is no
counter-model to a statement made below a scale; without a mass it is, and no stored field is massless.
Consequence (argued): (Q') and (C') are frame-relative when a scalar with a vacuum value has a curvature
coupling. One quadratic form (one generator at first order) holds in both frames, so no principle of that
kind derives the clauses for a named frame.

4.2 Unimodular gravity (R1b), by lookup. XB3 did not fire. The trace-free equation with a conserved source and
the contracted identity gives the Einstein map plus a constant, which is the stored conclusion (Lambda free;
the Weyl-flat result's unimodular mechanism; the Clausius route returns Lambda as an integration constant; the
Henneaux-Teitelboim promotion is adopted). So it is not a counter-model. What it gives (argued, stored): the
trace part of the source clause follows from the trace-free part with conservation, up to the constant; a
vacuum value of the rung potential is absorbed in that constant. The promotion's pair (Lambda, its time) is a
gravitational variable beyond (h, pi) already in the store; PA has allowed for it.

4.3 Circularity (R1c), by lookup against PA's result. Path independence is (FC) with the structure function
given; one generator is the additivity that (CON) contains; the weak vanishing is what (PI) adds (PA item 5:
(ONE) alone does not give it). So route 1 is not equivalent to (C') in the letter. It exchanges (CON) and (FC)
for (R), (ONE), (PI), and it needs two things it does not supply: the bound on derivatives, and that the pair
is the only gravitational variable (in the sense of 4.1: a frame).
Literature for 4.3: the account of Hojman, Kuchar and Teitelboim in arXiv:2010.16199 (read in summary on
30 November): variables the spatial metric and its conjugate only, the normal generator moving the metric by
twice the lapse times the extrinsic curvature, conclusion the canonical form of Einstein's theory with two
constants. That their uniqueness comes from completeness of (h, pi) together with that kinematic condition is
my reading (argued); the 1976 paper itself was not read. If it holds in the store's variables, the bound on
derivatives would follow on route 1 from completeness of (CAN) at the next order: this is the stored attack
item on the next order of closure, not done here.

## 5. Route 2 (the frozen point)
- By lookup: synthesis.curvature-only-tractor-actions-are-macdowell-mansouri already lists the admissible
  densities under (P), (T), curvature-only; the tractor Yang-Mills form is outside (P). FA has now proved the
  full list with the frame's metric (15 forms, 4 on torsion-free curvatures, two of fourth order) and that (P)
  with (T) on the density gives exactly alpha G + lambda id. So F1 fires and F2 fires in substance.
- XB4 did not fire, in the form the store already holds: a density inside (P) with a further field (the slot
  rows of the stored symmetric-slot result) gives R^2 and Ricci-square remainders, the inverse frame coming
  back through the solution of the further field's equation. So (P) bounds derivatives only with (T).
- argued (my addition, M3): the stored Maxwell and scalar densities are outside (P), so (P) with (T) cannot be
  a principle for the whole density; applied to the gravitational part alone it treats field and matter by
  different rules, and given (L) the matter's logarithms take the density out of (P).
- Circularity (R2c): given an action principle and the stored imports (Lovelock; Mardones and Zanelli), (P)
  with (T) on the density and (Q') in variational form select the same densities. X1 fires for route 2.

## 6. Route 3 (the low-energy reading)
- R3a, by the models: A and B are of degree two and untouched (LA clause (vi)); my system without a mass is a
  two-derivative model that no low-energy limit removes. The route cannot reach the source clause.
- R3b, circularity. XB5 did not fire: no stored datum fixes the cut-off. LA tested the lead and sharpened it:
  the FORM of the leading term is not posited (one conserved operator at degree two); what is posited is
  a(0) != 0, the stored hypothesis (N). Where B > 0 the induced scale of the corrections is the cut-off itself
  (LA: 5 B Lambda^2/(148 L)), so "below a scale" is "below the cut-off", which the store does not fix; where
  B <= 0 (stored: -36 plus scalars for the chain's content) nothing is induced with the right sign.
- So route 3 is not (Q') restated (models C and D meet its hypothesis); it is a weaker clause with a weaker
  conclusion. L2 in its weak form, as LA says.

## 7. Cross-route result (R4) and the premise count
One system against the three principles (argued from the proved clauses): my system at c != 0 is from one
quadratic form (route 1's principle at first order; PA's item 6 for the canonical test), it is second order
(route 2's class does not exclude it: it has a further field, so it violates (T) and nothing else), and
without a mass it survives every low-energy limit (route 3). It is not Einstein's in the frame h and is
Einstein's in the frame h'. So the three principles together do not fix the frame, and each needs (T).

What the three routes share: the clause "and of nothing else" in (Q'), which is (T) of the stored
inverse-frame-free result, completeness of (CAN) on route 1, and "no further state without a mass" on route 3.
None of the three principles touches it, and by 4.1 it is not a statement about the field alone.

Best combination (routes 1 and 3 at first order; M1). Given Premise (TT) (stored) and the stored response (R):
  (U) or (ONE) with (PI): one generator, which makes the pair's source on the cone the stress, one constant;
  (F0): the exchange between conserved sources is regular in the momentum apart from the pole of the states at
        null momentum (LA's finite order, in the form that survives the logarithms: a(0) = c(0) = 1);
  (T0): the (TT) pair are the only states at null momentum that conserved sources exchange.
Then the residue at Q(p) = 0 is g^2 B(T1, T2) (computed identity M1; the factorisation of the residue over the
states is the content of (U) and is argued), so the first-order exchange at long range is Einstein's with the
whole stress, trace part and static coupling included, the constant from (N).
Count, plainly. Present routes: Clausius 3 premises (C_loc, N+, Loc) with Jacobson's hypotheses; the imported
action with (FS) 2, with minimal coupling; the stored theorem 2 clauses (Q'), (C') with (N). The combination
above: 3 hypotheses not stored ((U) or (ONE) + (PI); (F0); (T0)) beside (TT), (R), (N), and its conclusion is
weaker (first order, long range; second order then needs the closure result with (CAN)). Route 1 alone: (CAN),
(R), (ONE), (PI), the bound on derivatives, (T): no fewer. Route 2 alone: an action principle, (P), (T),
curvature-only, parity, minimal coupling: (Q') in variational form. Route 3 alone: (F) or (Nat), with (C').
NO combination gives Einstein's equations with fewer premises than the present routes. What changes is the
kind of premise: in the combination no hypothesis names the stress as the source or counts derivatives.

## Kill conditions, outcome
- X1: fires for route 2 (equivalent to (Q') in variational form, given the stored imports). Does not fire in
  the letter for routes 1 and 3 (neither is equivalent to (C') or (Q')); in all three no premise is saved.
- XB1 fired in part; XB2 did not fire; XB3 did not fire (unimodular gravity is not a counter-model);
  XB4 did not fire (already stored: (P) needs (T)); XB5 did not fire; XB6 fired.
- P1 fires with the qualification of 4.1 (frame-relative). F1, F2, L1 (in part), L2 (weak form): as FA and LA.

## Literature
Read in summary on 30 November 2026: arXiv:2010.16199 (account of Hojman, Kuchar and Teitelboim 1976);
arXiv:1108.2911 (credits Dicke 1962 with the second form of Brans and Dicke's theory; it does not state the
coupling of matter to the scalar, which is from memory). NOT read, from memory: Brans and Dicke 1961; Dicke
1962; Callan, Coleman and Jackiw 1970; Hojman, Kuchar and Teitelboim 1976 itself; 't Hooft and Veltman 1974
(removal of curvature squares by a redefinition of the field, used in M2). Blocked URLs (permission not
answered): journals.aps.org/pr/abstract/10.1103/PhysRev.125.2163 and
inspirehep.net/api/literature/2035.

## Unexpected links
1. The stored models A and C are one field in two regimes (entity (iv), (v)); LA found the same from the
   other side (model C equals model A with beta = x/(1 - x)). The two clauses of the record are linked across
   scales and, by (iii), across frames.
2. The open datum xi_R sits in three places at once: the induced quadratic coefficient B = 8(1 - 6 xi_R)
   (stored), LA's R^2 slope (1 - 6 xi_R)^2, and the tree mixing c = xi_R v here. The first two vanish at 1/6,
   the third at 0 (M4).
3. The constant 6 c^2 in zeta = z + 6c^2/f0 is the 6 of the conformal value: at c = v/6 the scalar's own part
   has z f0 + 6 c^2 = 0, which is why hypothesis (N) excludes it (a change of scale is then a symmetry and the
   scalar is no degree of freedom). The frozen point's scale tractor is that case (stored: the almost-Einstein
   reading); not pursued.
4. M1: the split 2/3 - 1/6 of the stored static bilinear between trace-free and trace parts is the sum over
   the two free directions continued off the cone; the stored remark that the static coupling does not test
   the source clause is the statement that a trace admixture is a seventh state at null momentum.

## Proposed text for the open-problem record (op.einstein-from-the-field-theory), for the maintainer
(30 November, second run; cross-route.) The two clauses are frame-relative when a scalar with a vacuum value
has a curvature coupling (\claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}). At
first order a scalar mixes with the field in one way; a change of frame removes the mixing and gives the
stored first-order equation with the stored source, the other matter then responding to the scalar through
its trace; in the frame of the coupling the same system is the stored model A (no mass) or the form of the
stored model C (with a mass). So a principle that holds in both frames (one quadratic form does; path
independence with one generator passes a scalar coupled to the trace) cannot give the clauses for a named
frame, and each of the three routes tested on 30 November needs, and does not supply, the clause that the
pair $(\hb, \Omega)$ is the only gravitational variable. The rung field's curvature coupling $\xi_{R}$
decides whether the frame of the stored definition is the frame of the clauses at tree level; no value of it
does so with the matter's logarithms counted. No combination of the three principles gives Einstein's
equations with fewer premises than the present routes. The combination with the weakest hypotheses reaches the
first-order exchange at long range: given Premise (TT), the stored response, one generator, regularity of the
exchange apart from the pole at null momentum, and no further state at null momentum, the residue is
$\ip{T_{1}}{T_{2}} - \tfrac12\tr T_{1}\tr T_{2}$ (the sum over the two free directions on conserved sources;
computed), three hypotheses that are not stored against the two clauses. The success clause is not met.
Attack item to add: "State the two clauses invariantly: at first order, the exchange between conserved sources
has at null momentum the pole of the two free directions and no other. Derive that no further state at null
momentum is exchanged, or fix the frame by a premise on the curvature coupling of the matter's scalars."

## Decisions for Leon
1. The frame. Whether the record states (Q'), (C') for the frame of the stored definition or up to a change of
   frame by the matter's scalars. Recommendation: state them as the pole clause above (frame-independent), and
   keep the named frame as a separate premise if wanted.
2. xi_R. Whether the rung field's curvature coupling is fixed by a premise. At 0 the stored frame is the frame
   of the clauses at tree level (and LA's R^2 slope is 40 units, given (L)); at 1/6 the slope vanishes and the
   tree mixing does not. Recommendation: do not fix it for this purpose; record that the clause cannot be exact
   in the stored frame either way, which supports LA's low-energy wording.
3. Whether "the pair is the only gravitational variable; no state at null momentum beside the two free
   directions" is registered as a premise beside (TT) (PA's decision 3 is the same question). It is the one
   premise all three routes need. Recommendation: register it if any of the routes is kept.
4. Whether hypothesis (LOC2) of the stored closure result is reworded to say that it excludes a curvature
   coupling of the matter's scalars in its frame (entity clause (vi)).
5. Whether the stored models A and C cite the entity's clauses (iv), (v).
6. Literature: Brans and Dicke 1961, Dicke 1962, Callan, Coleman and Jackiw 1970 and Hojman, Kuchar and
   Teitelboim 1976 are cited from memory; to be read before acceptance, and whether any is imported.
7. Not filed, for a later run if wanted: M1 as an entity (the pole identity with hypotheses (F0), (T0) named).
   I held it back because the step from the identity to the exchange is argued, and it overlaps clause (iv) of
   the stored four-models result.
