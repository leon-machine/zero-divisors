# Referee RG (blind), run 2026-12-09-three-gaps, op.einstein-from-the-field-theory

Read: REFEREE.md, BRIEF.md (referee), RUN.md (Request, G, Imports, filing, language, standards), the two
entities (entity.md, proof-main.tex, check.py), the pinned two-frame and four-models entities' statements, the
linear-field clause (2). Not read: findings/, work/. No orchestrator check4 log was present in the run folder,
so none was read. Scratch: verify/RG/ (recompute.py, perturbed copies e1p1, e1p2, e2p1, e2p2, e2p3).

Pins: all five (E1) and five (E2) pins are at the current version and proved; the clauses cited say what is used
(two-frame (i), (iii), (iv), (v); four-models model A and C; D-term (1), (3), (4); linear-field (2): "For the pure
D-term the normal pair is massless").

Stored checks: `tp.checkone` 6/6 pass for each entity.

---------------------------------------------------------------------------------------------------------------

## E1 synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole

Verdict: SOUND WITH FIXES. Clauses (i) to (vi) are correct as stated; (viii) has one wrong sentence; (M) is
never defined; the "listed maps only" scope is missing from the technical and lay levels.

### Proof steps
- Preliminaries, (S)+(D) give conserved mixings: correct (adjoint of a block vanishing on displacements).
- (i): the covariance computation and the injectivity of B -> (B x e_mu) are right; the hb_2 = hb_1 o m law
  is right; at first order m = id + q + b. Correct.
- (ii) vector: my own count of linear maps of degree <= 2 agrees ((p.A) id and Delta_p[A] at degree 1; none at
  degree 0 or 2, since an odd number of slots can not be closed even with I_4). Bivector: degree 2 only, the two
  listed. K: degree 1 only (7 slots at degree 0 or 2 are odd). Spinor: the rotor -1 argument is general and
  proved. Completeness of these lists is correctly labelled argued in the formal statement and the note.
- (iii): solved the seven coefficients myself; the plane E_p[q], tr q C_p and 2 G_p[q] = E_p[q] - tr q C_p hold.
- (iv): frame change, R_p[id] = 3 Q(p), G_p[id] = -C_p: verified by hand.
- (v): the exchange: I re-derived h' = 2(T - id tr T/2)/(f0 Q) solves f0 G_p[h'] = T for conserved T, and
  the block inverse (Schur complement of D(Q)) gives exactly the displayed W(Q) and the four-term expression; the
  value at Q = 0 is c0.zeta00^(-1)c0. Rank of B + rho tr tr: 2, 2, 4 rho on eps_+, eps_x, delta; the null
  directions pair to zero. Correct. Positivity: f0 > 0, z > 0 gives zeta > 0, rho >= 0, = 0 iff c in range mu.
- (vi): the derivative of invariance argument is correct (needs grad V(v) = 0, stated).

### Independent recomputation (exact, own code, verify/RG/recompute.py)
- rho with ker(mu) NOT aligned to coordinates (mu = M^T diag(0,0,2,5) M, z positive definite, generic c,
  f0 = 7/9): c^T N (N^T zeta N)^(-1) N^T c = 9639/84458, and (Q c.K(Q)^(-1)c - that)/Q is the same constant at
  Q = 1e-8 and 1e-16 (regular at Q = 0 with that value). c in range(mu) gives zero projection. Agrees.
- Own basis of the 10 symmetric maps, conserved at k = (13, 5, 12, 0): dimension 6; rank of B + rho tr tr is
  2 at rho = 0 and 3 at rho = 1/24, -1/5, 3/7. Agrees.

### Perturbations (copies under verify/RG/)
- e1p1: zeta = z + 5 c c/f0 (frame coefficient 6 -> 5): (iv) and (v) FAIL. Caught.
- e1p2: sign of one Im(alpha^T beta) entry flipped (a non-invariant "invariant"): (vi) FAIL. Caught.

### Findings and exact fixes
1. (viii), last sentence, is wrong for model C (and for A on the gauge-law reading). Model C has no state at
   null momentum (four-models check "fourth order term adds a massive mode and leaves the null kernel"; two-frame
   (v): its scalar is massive or auxiliary), so the pole reading does not exclude it; and by (i) itself a scalar is
   not a field with a gauge law, so the gauge-law reading excludes neither A nor C. Replace the last sentence of
   (viii) by: "So the statement that the pair is the only gravitational variable excludes model A in its pole
   reading (no further state between conserved sources at null momentum), and on the gauge-law reading excludes
   none of the four, by (i). Model C has no state at null momentum; it is excluded here only by hypothesis (L) in
   its fourth-order form, or in its auxiliary form by the stored content having no scalar without a kinetic term
   (z positive definite). B fails (S); D is of second order." Technical: "both are excluded on the stored content
   under the hypotheses" -> "A is excluded by the pole criterion under (Inv) and (Ms); C by (L) or by the content
   having no auxiliary scalar". Lay: "Two of the four known ways ... are closed by this on the series' content"
   -> "One of the four known ways is closed by the test above, a second by the assumption that the series' fields
   all have ordinary equations of motion; the other two are not touched."
2. (M) is used in (vii), the proof and the Reading but never defined, and the companion entity uses (M) for a
   different hypothesis. Add to the hypotheses paragraph: "(Ms) Every direction of the rung field outside the
   gauge orbit along which c has a component has a nonzero mass (holds for the neutral mode and the charged pair
   with their stored masses; fails for the normal pair in the pure D-term case)." and rename (M) -> (Ms)
   throughout.
3. One-liner states the (vii) conclusion without its label or hypotheses. Replace "so on the stored content the
   pole clause holds at first order when the rung field's mixing lies in the range of its mass matrix" by "so on
   the stored content (argued: the identification of its fields and tree masses with the system), under (Inv),
   the pole clause holds at first order exactly when the rung field's mixing lies in the range of its mass
   matrix".
4. Listed-maps scope at every level. Technical, "Among the maps the product forms:" -> "Among the maps listed
   (that the lists are complete is argued from the first fundamental theorem of invariant theory, cited from
   memory):". Lay, "Only two kinds can" -> "Of the forms of blending checked, only two kinds can (that the check
   covers every form is argued, not proved)". Reading, "By (ii) and (iii) the covariant fields that can enter" ->
   "By (ii) and (iii), among the listed maps, the covariant fields that can enter". The field kinds themselves are
   also a list (scalar, vector, bivector, K, spinor, symmetric map; trivector and pseudoscalar reduce to vector and
   scalar under rotors); higher-rank tensors are not treated. That is enough for the stored content, which is what
   (vii) needs, but the title "Which fields can mix" should be read with that scope.
5. (vi) instance: the "charge-preserving point" is alpha = (3, 0), beta = (2, 0) (Q = 6), not the stored family
   point (alpha = 0, on the cone). At the stored family point, with V a function of I1, I2 alone, neither the I3
   nor the I4' coupling lies in the range of mu (grad I1 = 0 there). Name the point in (vi) and add that sentence,
   so the reader does not carry "for I3, not for I4'" to the stored vacuum (it would contradict the companion's
   (ii)).
6. (vii), argued step: the formula of (v) is for scalars alone; with the gauge vectors the absorbed directions
   also mix with the vectors. They drop out of c.K^(-1)c because c is orthogonal to them and, with the canonical
   kinetic term z = id, zeta has no entries between them and the rest. Say so ("with z the identity") in the
   argued step.
7. Status: an entity marked proved carries an argued clause (vii) inside the formal list. Decision for Leon:
   move (vii) into the Reading, or keep it labelled and fix the one-liner as in 3.

Point (5) of the brief: no claim that the clause is derived; the entity says plainly it is not, and the "weakest
principle" paragraph says (S), (L) and the content are the clause restated on their parts. Not overstated.

---------------------------------------------------------------------------------------------------------------

## E2 synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field

Verdict: SOUND WITH FIXES. Clauses (i) to (vi) are correct under (M), (V). The independence reading ("the stored
premises do not imply the clause") and the lay text are stronger than shown.

### Proof steps
- (i): own analytic route. Real quadratic forms on C^4 = z^dag A z + Re(z^T B z) (16 + 20 = 36). Invariance under
  alpha -> X alpha, beta -> conj(X) beta: the U(1) centre kills A12, B11, B22; Schur gives A11, A22 scalar and
  B12 = b id (X^T B12 X^(-T) = B12). So |alpha|^2, |beta|^2 and complex b: dimension 4 = N, m, Re Q, Im Q.
  Agrees with the stored check (144 conditions on 36 unknowns).
- (ii): gradient by hand: d|beta|^2 = -2 lam d beta_1r, dQ = -lam d alpha_1. Correct; c_i = (1/2) dF.
- (iii): own Hessian of V_D from the moment maps mu_a = (alpha^dag s_a alpha - beta^dag s_a* beta)/4,
  mu_Y = (|alpha|^2 - |beta|^2)/4: critical exactly at (g^2 + g'^2) lam^2 + 4 g'^2 zeta = 0; the alpha_1 rows
  vanish because the alpha_1 terms of mu_3 and mu_Y cancel at that level (a D-flat direction); rank 3,
  H[b1r] = (g^2 + g'^2) lam^2/4, H[a2r] = g^2 lam^2/4. Exact at (2/3, 1/2, 2) and (1/2, 1/3, 1). Agrees.
- (iv) to (vi): correct; (v) by Sherman-Morrison equals E1's (v) with z = id; (vi) algebra re-derived.

### Recomputation and consistency with E1 (brief point (4))
Model 1 (lam = 1/2, xi = (1/6, 0, 1/5, -2/7)): f0 = 23/24, c = (-1/10, 1/7, -1/12), c0^2 = 149/4900,
beta0 = 894/33539; E1's rho computed independently from zeta = id + 6 c c/f0 compressed to the massless pair:
894/33539. In general rho = c0.(id + 6 c0 c0/f0)^(-1) c0/f0 = c0^2/(f0 + 6 c0^2) = beta0. No contradiction.
Overlap: E2 (iv), (v) are E1 (iv), (v) with z = id and mu diagonal; E2 (vi) is E1 (v)'s residue. E2 should cite
E1 for them (or E1 cite E2 as its instance); both filed is duplication, not conflict.

### Perturbations
- e2p1: coefficient of Re Q doubled in the coupling: (ii) and (vi) FAIL. Caught.
- e2p2: vacuum level 4 g'^2 -> 3 g'^2: (iii) FAIL (family point not critical). Caught.
- e2p3: 6 -> 5 in the exchange's u: (v) FAIL. Caught.

### Hypothesis (M) at every level (brief point (3))
Formal: named and defined. One-liner: "Under the first-order model (M)". Technical: own paragraph. Note: says
the identification is from memory. Lay: NOT named. Fix, lay, after "has two components that could do it." add:
"This uses the standard form of how such a field couples to gravity at the simplest level, recalled and taken as
the model's definition, not derived in the series."

### Findings and exact fixes
1. Independence overstated (brief point (5)). Note: "The point is logical: the stored premises do not imply the
   clause" and Reading: "is not implied by the stored premises". Shown: under (M) and (V), at tree level and first
   order, the model meets Premise (TT) and the pinned first-order results. Not shown: that it meets every stored
   premise (74 postulates; not checked), and the pure D-term it uses is excluded by a stored result against
   measured masses. Replace in both places by: "Under (M) and (V), at tree level and first order, the model meets
   Premise (TT) and the stored first-order results pinned here, so these do not imply the clause; that no other
   stored premise excludes it is argued, not checked."
2. Reading, "What would make the clause a theorem on the stored content is one of:" -> "What would make the pole
   form of the clause hold at first order for the rung field, under (M), (V) and the hypotheses (S), (D), (L) of
   the classification of mixing fields, is one of:". Technical, "So the clause, on the stored content, is decided
   by three data the store leaves open" -> "So, at first order and in its pole form, the clause for the rung field
   is decided by three data the store leaves open".
3. Lay: "This result shows something sharper: no invention is needed." -> "This result shows something sharper:
   no new field is needed, only two coupling numbers that the series has not fixed." "names exactly what has to
   be settled inside the series before 'gravity is one field' can be a theorem" -> "names what has to be settled
   about this one field, at the simplest level, before that step can hold for it".
4. Notation: c_0 is both the family point and, in (vi), the root of the massless mixing sum (c_0^2 =
   sum_{mu_i = 0} c_i^2); rename the latter (e.g. sigma_0^2). zeta is the D-term level here and the kinetic matrix
   in E1; (M) means different things in E1 and E2 (see E1 fix 2).
5. Brief point (3) "xi_8, xi_9 mixing of the normal pair": recomputed, correct; the 1e-32 size ((v/M_P)^2 with
   the reduced Planck mass) is right in order.

---------------------------------------------------------------------------------------------------------------

## Decisions for Leon (from this referee)
- E1 status: keep "proved" with the argued clause (vii) in the formal list, or move (vii) to the Reading.
- E1 and E2 overlap on the n-scalar exchange: cite one from the other (rho = beta0 exactly).
- The stored single coupling xi_R (a multiple of N) is a restriction to xi_m = xi_8 = xi_9 = 0, not a premise
  (no postulate holds it); E2's decision (1) on restating it as four numbers stands.
