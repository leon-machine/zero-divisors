# Referee RS (gate lock 1): sharpness on an atom (op.positivity-of-values, Born part)

Blind: findings/ and work/ not read. Read: REFEREE.md, BRIEF.md (referee), RUN.md (Request, Imports, filing,
language, standards), the three entities in full (entity.md, proof-main.tex, check.py), the pinned theorems
(born-weights@1 formal, positive-rationals@1, new-rung@1, records@1 formal), singularity.rate-models-kinematic-inputs-l-u@2,
Premise (Q) (singularity.q-joint-quasi-freeness-s-wave@5) one-liner, the two open-problem records.

Gates run (lock 1): `tp.checkone` 7/7, 6/6, 6/6 pass; `tp.lint` 0 errors, 0 warnings on all three. No check4 log
was available to me; I did not run check4.

Own work, in `verify/RS/`:
- `recompute.py`: independent exact recomputation in GA.py (own dagger, own partial trace by blade projection,
  partition counting for the commutant): all stated numbers reproduced (details per entity below).
- Six targeted perturbations, each caught (runcheck FAIL):
  E1a reduction step without the 1/c factor (4 checks fail); E1b (t0, t1) = (1/3, 1/4) replaced by (1/3, 0)
  (conditioning check fails); E2a coefficient 2 of w0w1 in the 7/8 element set to 1 (fails); E2b t = 2 - sqrt2
  in place of sqrt2 - 1 (fails); E3a integer weights j + 1 in K (stationary check fails); E3b Pi = n3 + n4
  without -2 n3 n4 (record check fails).

---------------------------------------------------------------------------------------------------------------

## 1. synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp: SOUND WITH FIXES

Proof checked step by step.
- (i) Compression: correct; positivity of nu genuinely unused (only reality kills the anti-self-adjoint part).
- (ii) Reduction step: c = omega(Pi)/tau(Pi) > 0; rho Pi rho = y Pi y^dagger with y = rho, atom by clause (ii)
  of born-weights@1; non-negativity of rho' by the completed square with s = Pi rho z / c is right (both cross
  terms equal tau(z^dagger rho Pi rho z)/c, and tau(s^dagger rho s) uses Pi rho Pi = c Pi). Termination: the
  annihilation rho_a Pi^(a) = 0 survives later steps, and the zero-weight case uses (Z) correctly. At most 2^m
  terms, weights in k, no square root, any ordered field: confirmed. The 14 signatures count (p + q = 1..4) is
  right.
- (iii) Recomputed: density 1 + p/3 = 2/3 omega_P0 + 1/3 omega_n = 5/9 omega_A1 + 4/9 omega_A2 with A1 the atom
  of (2 + w)P0 and A2 = (1 - e)/2, and A1 A2 != 0 (not orthogonal). Cl(1,0) uniqueness argument correct.
- (iv)(a), (b) correct (telescoping weights; R Pi R / n_R is the orbit atom with y = R).
- (iv)(c) Recomputed: record n0 has weight 1/3, conditional weights 1/4, 3/4 on n0n1, n0(1 - n1), conditional
  density not proportional to an idempotent, so sharp on no atom. The t1(1 - t1)(2t1 - 1) argument and the
  t1 = 1/2 case via (d) are right.
- (iv)(d) correct (R p_j self-adjoint in the corner, scalar part zero, square R).
- (v) Both directions and the uniqueness for a sharp state are correct (the evaluation on R_j and on A_j forces
  omega_{B_i}(A_j) = 1).

Hidden hypotheses / overclaim.
F1 (overstated, one-liner and lay; technical borderline). The one-liner ends "so sharpness of conditional states
  needs the named Hypothesis (GS)". (GS) is sufficient, not necessary for the records of a family. Counter-model,
  computed exactly (`recompute.py`, COUNTER): two modes, omega = 1/2 omega_{n0 n1} + 1/2 omega_{(1-n0)(1-n1)};
  omega is not sharp (its density is that of the projector n0n1 + (1-n0)(1-n1), not an atom), the records n0,
  1 - n0 are not atoms, and both conditional states are sharp on atoms. It also follows from the entity's own
  clause (v): any mixture of one atom below each record has sharp conditional states. (GS) is necessary only if
  the trivial record 1 is counted among the records. Replace the end of the one-liner with: "...a mixture of atoms
  below the records exists exactly when there is no interference between them; the named Hypothesis (GS),
  sharpness of the state of the whole, makes every conditional state sharp and is kept by unitaries and
  conditioning, and without it a conditional state on a record that is not an atom is in general sharp on no
  atom." Technical, "The hypothesis that makes conditional states sharp is therefore sharpness of the state of
  the whole" -> "A hypothesis that makes every conditional state sharp, on every record and every sequence of
  records, is sharpness of the state of the whole". Lay, "so in practice the needed assumption is that the state
  of the whole is sharp" -> "so the assumption named here that secures it is that the state of the whole is
  sharp". Extraction note, "the hypothesis that makes every conditional state sharp" -> add "(every record,
  including the trivial record 1)".
F2 (Reading). "Unitaries and conditioning keep (GS), so it is needed at one time only" presumes the whole evolves
  by unitaries: add "given that the whole evolves by unitaries".
F3 (convention). Here n = wv is the occupied projector and P0 = 1 - n the vacuum (v annihilates); in the
  companion synthesis.sharpness-on-an-atom-is-purity-... the same element wv is "off" (v creates). Add one
  sentence saying so, so that the two entities can be read together.

Classical content is flagged as such and cited from memory with no import: correct practice.

## 2. synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs: SOUND WITH FIXES (minor)

Proof checked.
- (i) Atoms of Cl_k(l,l) are vacuum-orbit atoms: correct (some Pi g_S P0 is nonzero since Pi is the sum of their
  hermitian squares).
- (ii) Restriction formula: the even/odd split with tau(X_- P0^A) = 0 and the factorisation (F) is right; no
  grading sign. Converse and the density criterion correct.
- (iii)(a) faithful needs m >= l (dimension count of rho A): correct. (b), (c): 2^l seeds, and over Q the
  four-square clause (ii) of positive-rationals@1 gives 4 * 2^l = 2^(l+2) terms: correct. (d) same density on B
  is a state, sharp on no atom by companion (iv)(d): correct.
- (iv)(a) Lagrange identity in two coordinates; converse with (1 + beta, alpha), (0, d): correct; for the
  occupation state 1 - beta^2 = 4t(1 - t). (b) quaternion argument (orthogonal complement of x is x times
  bivectors, N multiplicative): correct. It uses clause (i) of a theorem stated over Q over a general ordered
  field; the proof says the clause uses only field operations, which is true (it is the four-square identity).
- (iv)(c) Recomputed by my own partial trace (blade projection onto the system's generators): the atom of
  (1 + w0w1/2 + w0w2/2)P0 restricts to 1 + p0/3 (weight 1/3), the atom of
  (1 + 2w0w1 + w0w2 + w0w3 + w0w1w2w3)P0 to 1 - (3/4)p0 (weight 7/8). 1/2 not a rational square; 7 = 7 mod 8
  not a sum of three rational squares (clause (iv) of positive-rationals@1; my box search agrees).
- (v) Q(sqrt 2): t = sqrt2 - 1 in (0,1), norm t * conj(t) = -1, so conj(t) < 0 and t is no sum of squares;
  values of restrictions of sharp states on projectors are sums of squares. Correct.

Fixes.
G1 (one-liner). "in Q(sqrt 2) a state has no sharp extension" reads as "every state". -> "in Q(sqrt 2), ordered
  with sqrt 2 > 0, the occupation state of weight sqrt 2 - 1 has no sharp extension with any number of partner
  modes".
G2 (convention), as F3.
Reading: the identification of Omega_{1/2} with the (iii)(d) extension for one added mode is right (it vanishes
on A e and A f and gives a on the value omega(a)/2); labelled argued. The independence claim is correctly scoped
("on the scope of one subalgebra, not a model of the store's premises").

## 3. synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records: OVERSTATED

The mathematics is correct; three readings are stated more strongly than shown, at the one-liner, technical and
lay levels.

Proof checked.
- (i) Schur step: R'u = z - z(z^dagger u)/lambda = 0 since z^dagger u = lambda Pi_empty by (1); the subtraction
  is h(u',u') - h(u',u)^2/h(u,u) >= 0 by Cauchy-Schwarz over an ordered field; extension to all y y^dagger via
  the P_s; the s = 1 case forces R' = 0. Correct, no square root. Occupation context correct.
- (ii) Recomputed: 4/5 omega_{P_empty} + 1/5 omega_{P_{0}} = 1/2 omega_{Pi_a} + 1/2 omega_{Pi_b}; overlap 9/25;
  weight of Pi_c is 8/25.
- (iii) Pi p in the corner, in A_l fe, not a multiple of Pi; an invariant state sharp on Pi forces sigma(Pi) = Pi
  for both sign changes, hence Pi in A_l. Correct.
- (iv) Recomputed by partition counting: commutant dimensions 2, 4, 8, 18, 48, 138, 428, 1392; 1 + 7 = 3 + 5 the
  only coincidence at l = 4. In GA (not the Fock matrices): K z = 4z, O self-adjoint, omega(O) = 1,
  omega(on_j) = 1/2. Z = 114939/65536, least weight 1/114939, resonant weight 256/114939.
- (v) The identity with factor c and the conditional states (rank 2 at t = 1/2) are right; the records coupling
  matches records@1.

Overclaims, with the true weaker statement.
H1 (sharpness "is" clause (U)). One-liner: "so the Born account's sharpness hypothesis is the stored purity
  clause (U) read on a mode algebra". What is proved is that sharpness on an atom is purity (extremality) on the
  algebra in which the atom is taken. (U) is a postulate of the black-hole rate model ("the ascended description
  is globally pure ... each step unitary"), with that model's scope. Extending it to the Born account is a new
  scope, which the companion entity 1 says explicitly is a decision and "not asserted". The two entities are
  therefore inconsistent in strength. True statement for the one-liner: "a state is sharp on an atom exactly when
  it is extreme (pure), so the Born account's sharpness hypothesis is purity of the state on the algebra in which
  the atom is taken, not a consequence of (P); the store postulates purity only as clause (U) of the rate model,
  and whether (U) is to be read with that wider scope is a decision for the maintainer". Technical: replace "So
  the sharpness hypothesis is the purity clause (U) ... read on a mode algebra" in the same way. Lay: "So the Born
  account does not need a new kind of assumption; it needs that one." -> "So what the Born account needs is
  purity of the state of the whole; the series assumes purity so far only for the black-hole rate model."
  Extraction note: "fired in that form" -> "fired in a weaker form: sharpness is equivalent to purity on the
  algebra; that this is the stored (U) is a question of scope for the maintainer". Also drop or qualify "the
  actuality clause of premise (A)": premise (A) of op.outcome-selector-premises makes an actual string a datum
  beside a state typical for the uniform weight; that is not sharpness of the state. Suggested: "formally the
  same condition on values, but (A) asserts an actual string as a datum, not a state sharp on it".
H2 (resonance scope; brief point 4: not said). The entity never names Premise (Q), quasi-freeness or the window.
  (a) Window: (iv)(b)-(d) and "first resonance at four modes" hold for the modes with weights 1/2, 3/2, ...,
  (2l - 1)/2, one side of the sea level. For a window straddling the sea of the stored weights kappa(k + 1/2),
  k in Z (k = -1, 0: weights -1/2, +1/2), -1/2 + 1/2 = 0 joins the empty and the two-quantum strings at two
  modes (commutant dimension 6 > 4, computed). (iv)(a) evenness survives for every window (any sum of |s| odd
  integers). (b) The resonant pure state is stationary only: it is not quasi-free and it is not the stored joint
  state, which by the state clause of Premise (Q) (singularity.q-joint-quasi-freeness-s-wave@5, derived given the
  edge premise and the window reading) is quasi-free and KMS, a product state of the kind of (iv)(e), and so a
  mixture of occupation atoms (not uniquely at a resonance). Add to (iv): "for the modes j = 0, ..., l - 1 with
  weights j + 1/2 (one side of the sea level); for a window containing k = -1 and k = 0 the coincidence
  -1/2 + 1/2 = 0 occurs at two modes. The resonant state of (c) is stationary but not quasi-free; the stored
  joint state, quasi-free and KMS by the state clause of Premise (Q), is a product state as in (e)." Reading (3),
  "the hypotheses of the stationary route do not make a stationary state a mixture of recorded alternatives" ->
  "stationarity alone does not make a state a mixture of recorded alternatives from four modes on; the stored
  quasi-free KMS state is such a mixture, in more than one way at a resonance". One-liner: add "for the window of
  weights 1/2, ..., (2l - 1)/2, for stationary states that need not be quasi-free".
H3 (lay, false as worded). "A new rung of the tower in its only unbiased state (half on, half off) makes the whole
  state uncertain." Counterexample in the entity itself: the resonant atom of (iv)(c) has every rung on with
  weight 1/2 and is sharp; so is the thermofield atom (1 + w0w1)P0 of entity 2 at q = 1. What (iii) proves is
  about the extension invariant under both sign changes of the rung (which also carries no correlation with the
  rest). Lay -> "A new rung in the one state that treats its two values and both its generators alike makes the
  whole state uncertain; a rung that is half on and half off but correlated with the rest can belong to a sharp
  state." Reading (2), "none of them in the symmetric state" -> "none of them in the extension invariant under
  both sign changes of its generators".

Further fixes.
H4 (past cone). The pin synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight@1 brings a
  cone of 188 entities, including postulates not named as hypotheses: singularity.rate-models-kinematic-inputs-l-u
  (the very (U) of H1), C1 to C3, singularity.l-boundary-mode-locality, the window reading, the boundary-state
  regularity premise. Clause (iii) uses from that theorem only the direct sum A_l + A_l e + A_l f + A_l fe and the
  definitions of sigma_e, sigma_f, Omega_t. Prove the direct sum inline (one line: blades) and move the pin to
  lineage, or say in the extraction note that the postulates of the cone enter through that pin and are used by
  no clause. Not circular (no clause uses (U)), but (U) in the cone of an entity that names (U) is confusing.
H5 (check). Five of six checks run in lib/fock.py (matrices, transpose as adjoint, trace / 2^m as scalar part),
  an identification resting on tower.fock-module-one-qubit-per-rung, which is neither pinned nor premise()d. Add
  the pin and premise() call, or note it.
H6 (duplication). (i)(b => a) holds in every signature as a corollary of clause (ii) of entity 1 (an extreme state
  equals the first atom functional split off), so "atoms with corners of dimension two or four are not treated"
  is covered there; (iii)'s first sentence is entity 1 (iv)(d) for one added mode; (i)(c) is entity 2 (i).
  Cross-cite. Convention: here wv = off (v creates), opposite to entities 1 and 2; it is flagged here, add the
  same note there (F3).

## Overlap and consistency (brief point 5)
- (GS) vs (U): entity 1 names (GS) and does not identify it with (U); entity 3 asserts the identification
  (one-liner, technical, lay). Contradiction in strength; resolve by H1 (entity 1's wording is right).
- "A projector of l modes is no atom of l + 1": entity 1 (iv)(d) (any proper subset of modes) and entity 3 (iii)
  (one added mode): consistent, duplicate.
- Entity 2 (iii)(d) extension = entity 3's Omega_{1/2} for one added mode: consistent (both never sharp).
- Entity 1 (ii) contains entity 3 (i)'s Schur step (same subtraction, rho - rho Pi rho / c versus R - zz^dagger/lambda).
- No numerical contradictions among the three.

## Summary
- mixtures-of-sharp-states...: SOUND WITH FIXES (F1 "needs (GS)" overstated, exact counter-model; F2, F3 minor).
- restrictions-of-sharp-states...: SOUND WITH FIXES (G1 wording; G2 convention).
- sharpness-on-an-atom-is-purity...: OVERSTATED (H1 identification with (U); H2 resonance scope: window and (Q)
  not named, coincidence at two modes for a window straddling the sea; H3 lay false as worded), plus H4 cone
  through the new-rung pin, H5 Fock model unpinned, H6 duplication.
