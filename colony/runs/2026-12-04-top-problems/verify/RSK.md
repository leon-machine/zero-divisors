# Referee RSK: statistics and the Krein form (run 2026-12-04-top-problems)

Blind review: findings/ and work/ not read. Read: BRIEF, RUN.md, REFEREE.md, the five entities (entity.md,
proof-main.tex, check.py), their pinned premises and the premises they examine ((P), (Q), (H_E), the window
reading, (KF), the slot-module results). No store edits. Scratch: verify/RSK/ (perturbed copies u1..u4, s1..s4,
k1..k5, g1..g4, r1..r4; perturb.sh; recompute.py; cone-*.json).

## Summary

| entity | verdict |
|---|---|
| synthesis.univalence-of-killing-stationary-states-of-the-generator-modes | SOUND WITH FIXES |
| synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics | SOUND WITH FIXES (one is a graph defect: "Holds given nothing" is false in the graph) |
| synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy | SOUND WITH FIXES |
| synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order | SOUND WITH FIXES (title, Reading (3), technical summary and lay are stronger than clause (iv); formal clauses are right) |
| synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops | SOUND WITH FIXES |

No entity is WRONG. No proof step failed. Every number I recomputed agrees. The fixes are about scope words,
one false "Holds given nothing", and three copies of one homotopy.

Gates (lock 0), all five: `tp.lint` 0 errors 0 warnings; every check function passes; `colony/check4.py`
"0 error(s), 0 other finding(s); check result: pass" (I ran check4 myself; no orchestrator check4 log for these
entities exists in the run folder, only baseline-layers1235.log, which does not mention them).

Past cones (labcli cone, past):
- univalence: 28 entities; postulates only the four foundation ones (continuum-completion, minimal
  non-commutativity, superposition, the bit), through the two pins. (P), (Q), (H_E), the window reading are NOT
  in the cone. One imported Fact: singularity.imported-univalence-superselection-rule (through
  univalence-even-extension-split@3; not used by any step, and the entity says so).
- slot statistics: 200 entities, 18 postulates, among them standard-model.slot-module-hypothesis (the premise
  examined), singularity.p-univalence, singularity.q-joint-quasi-freeness-s-wave, (H_E), the window reading,
  singularity.l-boundary-mode-locality, n-plus, the dark-matter postulates. See fix S1.
- free Krein form: 2 entities (field-theory.fock-space-maxwell-modes@5 proved,
  synthesis.imported-maxwell-stress-spacetime-algebra@2 imported). No postulate. (KF) not in the cone.
- ghost quanta: empty (uses: []). rank condition: empty (uses: []). (KF) not in either cone.

Pinned versions all match the stored versions (univalence-from-even-stationary-dynamics 5, even-extension-split
3, tower Fact 6, even-slots 3, cpt-closure 1, weyl-components 3, wedge-reflections 5, anomaly Fact 1,
maxwell-modes 5, maxwell stress 2), and the clauses cited say what is used: (1), (3), (4) of
univalence-from-even-stationary-dynamics; (i), (v) of the even-extension split; (1), (2), (3), (4) of
cpt-closure; (2) and (1) of maxwell-modes; T(a) = -1/2 F a F of the stress Fact.

## 1. synthesis.univalence-of-killing-stationary-states-of-the-generator-modes: SOUND WITH FIXES

Proof, step by step. (A) odd elements over orthogonal subspaces anticommute: right. (i) supports
{a<=|u|<=b} and e^{kappa t}{...} meet in measure zero for |t| >= tau: right, including t = tau exactly. (ii)
{X*, X} integrand vanishes off the band |s - t| < tau of area 2 tau T - tau^2 (needs T >= tau, stated);
Cauchy-Schwarz chain |omega(X)|^2 <= omega(X*X + XX*) <= ||{X*,X}||: right; constants 2 and (self-adjoint) 1
right; 2||A|| sqrt(tau/T) in the one-liner right. (iii)(a) one boost delta suffices through the multiple
m delta: right; density of the local odd elements: right. (iii)(b): right. (iv) restriction of an even state:
right. (v) S^2 = N, density, N^(-1/2) maximal: right. (vi) rotor arithmetic right. (vii) [X,Y] = 2 X_- Y_-
and the trace factorisation: right.

Referee questions.
- "Is evenness of boost-invariant states free of quasi-freeness and regularity?" Yes. The proof uses the
  anticommutation relations, unitarity of the weight-1/2 dilation and density of functions supported away
  from u = 0 and infinity; no two-point function, no gauge invariance, no condition at the edge. What it does
  use, and (iv) names: the state is a state of the C*-algebra of the whole generator (or the exterior half),
  and the Killing flow is the Bogoliubov automorphism of the dilation, trivial on K ((H0)), with invariance
  (H2). The hypotheses match (H0), (H2) of synthesis.premise-boundary-state-regular-at-the-edge@1 and (W1),
  (W3) of synthesis.premise-window-reading-of-the-atom-ladders@1 as stored.
- "Does (vi)(c) silently need the weight clause of (Q)?" It is stated conditionally ("on an array whose
  weights are all odd multiples of kappa/2") and is not used in (iv), so nothing is circular. But the
  condition IS the weight clause of (Q) and the text does not say so, and it reads as if the Killing flow
  passed through alpha. It does not: on the carrier beta_{2 pi/kappa} is the dilation by e^{2 pi}, not alpha;
  only the array's phase flow alpha_t is alpha at that time. Fix U1.
- "Is the scope exact everywhere, title included?" Title, formal, technical, one-liner: yes (stationary
  states, time means, late-time limits; two named hypotheses). Lay: no, fix U2.

Fixes (exact).
- U1, formal (vi)(c). Replace "and, on an array whose weights are all odd multiples of $\kappa/2$, the phase
  flow at Killing time $2\pi/\kappa$ (Theorem ...(3))" by "and, on an array whose weights are all odd
  multiples of $\kappa/2$ (the weight clause of Premise \claimref{singularity.q-joint-quasi-freeness-s-wave},
  a premise, not derived here), the array's phase flow $\alpha_{t}$ at $t = 2\pi/\kappa$ (Theorem ...(3));
  this is not the carrier's Killing flow, $\beta_{2\pi/\kappa}$ being the dilation by $e^{2\pi}$ and not
  $\alpha$." Same qualifier in the proof of (vi)(c). In the extraction note, decision (5): add "the sentence
  is then true of the array's phase flow under the weight clause, not of beta_t; the weight clause stays a
  premise".
- U2, lay. First paragraph, after "This result proves the assumption for the states that matter most ...
  of any state at all." add: "It does so given two things the series already assumes: that the far-away time
  acts on the horizon's modes as the stretch described below, and that the modes of the series' 'atom' are
  read as modes on the horizon (a reading the series adopts, not a theorem)." And change "nothing is assumed
  about the state except that it is stationary" to "nothing further is assumed about the state".
- U3, technical, first paragraph: "With the stored window reading" -> "With the stored window reading (a
  postulate)".
- U4 (small). Formal (v): "(b) is the case of the cyclic shift" is fine; in (v) lead sentence "the largest
  common value any state gives the $\mu_{n}$" is proved in the proof; no change. Formal (iii)(a): say "for one
  $\delta \neq 0$ (hence for its multiples)". Optional.
- U5, extraction note, "Near entries": add that the same run's proposal
  synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states lists evenness among
  its conclusions under stationarity plus an edge condition; by clause (iii)(a) here evenness needs no edge
  condition. Not a contradiction; the two should cite each other (maintainer's call at close-out).

Check: 5/5 pass. Perturbations (all caught): u1 translates by one mode instead of two (check (ii) fails); u2
density coefficient 1/(root+1) (check (iii) fails); u3 dilation weight 2^n instead of 3^n (check (i) fails);
u4 overlapping localisations in (vii) (check (v) fails). Own route: Jordan-Wigner 16x16 matrices for N = 4:
(sum mu_n)^2 = 4, rho^2 = 2 rho, tr(rho mu_n)/16 = 1/2 = N^(-1/2): agrees. The inequalities of (ii) are in
the proof only, as the entity says; I re-derived them by hand.

Overclaiming: none in title or one-liner. Literature: Bratteli-Robinson Example 5.2.21 is flagged "from
memory"; the flag must stay (I did not look it up either). Novelty statement is fair. Transport-absent, said.

## 2. synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics: SOUND WITH FIXES

Proof. (i) bivectors of the base commute with vectors orthogonal to the base; I_4 commutes with the six
Lorentz bivectors: right. (ii) weights of v_k g are those of g: right. (iii) the count 32 + 32 = 64 and
P_F^2 = +1: right. (iv) u = +-sigma_s^n sigma_p^k and the multiplicities (16|0,16|0), (8|8,8|8) twice,
(16|0,0|16): right (recounted by hand: V_+ has 8 states with n even and 8 with n = 1). (v) the two anomaly
sums p - q and (2p - b)/3 + c: right; counts 4, 0, 4 recomputed by my own enumeration (and they are unchanged
if the cubic colour condition is added, which the stored Fact's four conditions leave out).

Referee questions.
- "Is 'no operator has half-integer weight' stated for the store's construction only?" The kill condition in
  the extraction note is correctly scoped ("under the adjoint action no element of any Clifford algebra").
  The formal clause (ii), the technical level and the one-liner are not: "an operator, wherever it lies, has
  integer weights, and half-integer weights occur only for values" and "the turn by $2\pi$ acts trivially on
  every operator" are false as general statements. A field's mode operators a(f) are operators, and a
  rotation implemented by an automorphism rho with rho_{2 pi} = alpha changes their sign: that is exactly
  hypothesis (Rot) of the univalence entity, clause (vi)(b), filed in the same run. As written the two
  entities contradict each other in words. What is proved is: under conjugation by the base's rotors (the
  only action the store gives the slot operators) every weight is an integer. Fix S2.
- "Does the construction-independent clause (iv) follow?" Yes, given (W) and given that u is homogeneous on
  the ten operators; both are in the statement. It is close to a tautology (an operator that maps labels of
  spinor fields to labels of spinor fields commutes with the univalence), and that is all it should be read
  as. "and cannot" in the Consequence is right only with "(under (W))"; fix S3.
- "Does the past cone contain the premise it examines?" Yes: standard-model.slot-module-hypothesis is in the
  cone, with (P), (Q), (H_E), the window reading and others, through
  synthesis.slot-module-light-ray-arrays-are-weyl-components@3; and (P), (L), (N+) also through
  synthesis.wedge-reflections-...@5. The extraction note says "Holds given nothing". False in the graph.
  Fix S1.

Fixes (exact).
- S1 (required). Preferred: unpin both. No proof step uses a conclusion of either: weyl-components is cited
  only for how it reads the space (hypothesis (W), which the statement names), wedge-reflections for
  R_{2 pi} = -1 (proved inline in (ii)) and as the stored statement the Consequence is about. So: remove
  `synthesis.slot-module-light-ray-arrays-are-weyl-components@3` and
  `synthesis.wedge-reflections-compose-...@5` from `derivations[0].uses`; add both to `lineage.motivated_by`;
  in check.py delete `premise(WEYL_ID)` (check_univalence_assignments_on_the_composite_space) and
  `premise(WEDGE_ID)` (check_spectator_slot_operators_have_the_weights_of_a_vector) and the two constants;
  keep the \claimref mentions (the free-Krein entity shows lint accepts a \claimref to an unpinned entity).
  The cone then holds only the four foundation postulates (through the tower Fact, even-slots and
  cpt-closure), and the note should say "Holds given the foundation postulates only (through the tower)".
  Alternative, if the fixer keeps the pins: replace "Holds given nothing." by "Past cone: through the pins
  on the Weyl-component result and the wedge-reflection result the graph's cone contains
  standard-model.slot-module-hypothesis (the premise examined), (P), (Q), (H_E), the window reading,
  boundary-mode locality and (N+). None is used in clauses (i) to (v); the first is cited for the reading
  (W), the second for the statement the Consequence refers to." A `proved` negative result on the
  slot-module hypothesis whose derived holds_given lists that hypothesis reads as circular; unpinning is
  cleaner.
- S2 (required), three places.
  Formal (ii), last sentence -> "In general the rotor of the turn by $2\pi$ is $J^{2} = -1$, so its adjoint
  action is the identity on every element of every algebra containing the base: an operator on which the
  rotors act by conjugation has integer weights. Half-integer weights occur for values, and for operators
  only where the rotation is implemented by an automorphism that is not conjugation by the base's rotor (the
  mode operators of a field whose values are rotated from one side); the store gives the slot operators no
  such action."
  Technical, "half-integer weight is a property of values in a one-sided ideal, never of an operator" ->
  "... never of an operator acted on by conjugation".
  One-liner, "the turn by $2\pi$ acts trivially on every operator" -> "the adjoint action of the turn by
  $2\pi$ is trivial".
- S3. Consequence, first sentence: "does not give the slot statistics, and cannot:" -> "does not give the
  slot statistics, and under the reading (W) cannot:". Lay: after "In fact no operation that turns one
  spin-half particle type into another can have spin one half" add "(as long as the slots are labels of
  particle types, which is how the series reads them)".
- S4 (small). (v): say that "anomaly-free" means the four conditions of the stored Fact; a remark that the
  count is unchanged with the cubic colour condition would close a question a reader will ask.

Check: 5/5 pass. Perturbations (all caught): s1 hypercharge (3n - k)/6 (check (v) fails); s2 the turn bivector
replaced by gamma_0 gamma_1 (check (ii) fails); s3 particle half defined by n even (check (iv) fails); s4
floor signature (6,4) (checks (i), (iii), (iv) fail). Own route: anomaly enumeration rewritten from the
statement (4, 0, 4).

Duplication: (v) for b odd is clause (2) of synthesis.cpt-closure-forces-slot-module-and-chirality, cited as
such; clause (iii)'s grading statement overlaps even-slots (ii), (iii), cited. Not a duplicate. The lay and
title do not overclaim after S2, S3. Transport-absent stated ("the tower supplies the floor").

## 3. synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy: SOUND WITH FIXES

Proof. (i) f a f = 2 Q(eps)(a.k) k: right; N independent of the representative: right. (ii) the invariance
equations under n_i = k^t_i and r = t_1^t_2 give W = alpha g + beta k(x)k, symmetric: right (no invariant
area form on the transverse plane survives the null rotations). (iii) alpha = -1 and the shear: right. (iv)
dim G >= 2, the unique null basis, Q_1 u = -(k.u)c: right. (v) R_1 with Q_1R_1 + R_1Q_1 = P_q: right on all
four quartet vectors; kernel/image split and positivity: right. (vi): right.

Referee questions.
- "Is 'forced' forced given (C), (E), (G), and is that in the title and one-liner?" Yes to both: the title
  names covariance, gauge exactness and photon energy; the one-liner names (C), (E), (G); each clause carries
  its hypotheses. "What it does not give" says plainly that (G) is a requirement on the description and that
  oddness of G is part of (G). Good.
- "Consistent with the ghost-quanta entity, which says the pair is not forced for free fields?" Yes. This
  entity says the same thing in "What it does not give" (the subsidiary condition alone gives the same
  quotient). The two differ only in emphasis, and the lay level here hides it; fix K1.
- Numbers: two-quanta Gram diag(2, 25, 1250) and signature (3, 0, 4): confirmed by my own Fock-space code
  (sectors 4 | 11 | 4, (p, q) = (7, 4) at ghost number zero, rank 4, so (3, 0) on cohomology with radical 4).
  N = 1, 25 confirmed by (E^2 + B^2)/2 = N (k.gamma_0)^2 from field components, not by f a f. Invariant
  forms: dimension 2, own matrices.

Fixes (exact).
- K1, lay (required). "This result shows that, for free fields, the second description is not an assumption
  at all." -> "This result shows that, for free fields, the form of the second description is not a separate
  assumption: once one asks for a description of that kind, its details are fixed." And after "there must be
  exactly two ghost modes, paired with each other in one way" add: "(That there are ghost modes at all is
  part of what is asked for: a free field can also be described without them. What is fixed is their number
  and their pairing.)"
- K2, formal (iv), heading and last sentence. "(Clause (K2) is forced; ...)" -> "(The ghost pair of clause
  (K2) is forced up to isomorphism; ...)", and add at the end: "That the pair is carried by tower modes, as
  (K2) words it, is a choice of carrier and is not derived; likewise the polynomial carrier of (K1)." The
  stored (KF)@3 words (K1), (K2) on the palatial representation and tower floors; the theorem fixes the
  triple (space, form, charge) up to a unique isomorphism, not the carrier.
- K3, Reading: "the last sentence of (iii) is its statement for one quantum" -> "the last sentence of (iii)
  is the corresponding one-quantum statement (it is not Strocchi's theorem, which concerns local fields)".
  Technical: "this is Strocchi's theorem for one quantum" -> "this is the one-quantum counterpart of
  Strocchi's theorem". Add "cited from the stored Fact, not looked up" if the attacker did not look it up.
- K4, cross-reference (maintainer's call at close-out, since it links two proposals): "That the modes of $G$
  are odd is part of (G), not derived" can add "given the pair, nilpotency of the Fock-space charge forces
  odd ghost quanta (the ghost-quanta entity, clause (ii))".
- K5 (small), hypothesis (E): say that it fixes the normalisation of one-quantum states by the coefficient of
  $(k\cdot a)k$ in the stress (the Reading already says positivity alone gives alpha < 0).

Check: 6/6 pass. Perturbations (all caught): k1 ghost form without the exchange twist; k2 even ghost modes;
k5 homotopy sign (each fails check (v)); k3 polarisation not orthogonal to k (checks (i), (iii), (v) fail);
k4 non-null k (five checks fail). Weak spot, not an error: check (iv) tests nilpotency on chosen families of
charges (images of the first odd mode on lines t k and a few vectors), the general statement being in the
proof.

Overclaiming: title and one-liner fine. "for the free field it adds no state and no assumption about nature"
(Reading) is fair given the theorem. Decisions (1), (2) for the maintainer (restating (K1), (K2) and the free
part of (K4) as a definition with this theorem; dropping assumes edges) are reasonable only with K2 above:
what becomes a theorem is the abstract triple, given (C), (E), (G); (G) itself is then the stated convention.
Standard physics, said so. Transport-absent, said.

## 4. synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order: SOUND WITH FIXES

Proof. (i) ker L = S(k-perp), radical |k> S(k-perp), quotient S(T(k)): right. Homotopy paragraph: right (same
as in entity 3). (ii) D^2(|u> cbar) = 2 (Q_1u)(Q_1 cbar) = -2 (k.u) c |k> for even ghosts: right. (iii)(a),
(b): right; the completeness relation in the basis k_1, k_2, e_1, e_2 is right and gives
M.M = transverse sum - 2 alpha beta. (iv): tau_1(k_1, w), tau_2(k_1, w), sigma(k_1, w) recomputed by hand and
by my own code: M_S(k_1, .) = 0 = M_S(., k_2); M_A(k_1, w) = -alpha-hat (k_2.w), M_A(u, k_2) =
-alpha-hat (k_1.u). Instance: alpha-hat = 11/50, M_A.M_A = 354409/992250, transverse sum 645898/2480625,
difference 121/1250 = 2 alpha-hat^2, M_S.M_S = 5338/3969 = its transverse sum: all confirmed independently.
lambda = 0 and lambda = +1 do not close: confirmed.

Referee question: "Does hypothesis (T) appear wherever (iv) is used?" No.
- Formal (iv): yes. One-liner: yes ("under the standard rules"). Technical, fourth paragraph: yes.
- Reading (3): no. Technical, last paragraph ("is forced from second order in a non-abelian coupling"): no.
  Lay: no. Title: no (allowed, since the one-liner names it, but see T1).
And "forced" is stronger than clause (iv) in three ways: (a) it is one channel (two quanta off one scalar
line) at tree level; (b) it is relative to the covariant form with the subsidiary condition L (a
non-covariant gauge has no ghosts; the entity's own "not settled" list says so); (c) that the vector must be
closed for the free charge is the cohomological presentation, whose interacting charge is not constructed.
The true statement, which the formal clause already makes: under (T), the commutator part of the tree tensor
leaves the subsidiary subspace by alpha-hat = P.k_2/q^2 and is closed for the stored free charge exactly with
ghost components alpha-hat, -alpha-hat; its Krein norm is then the transverse sum.

Fixes (exact).
- T1, title (required). 'Ghost quanta are unnecessary for free gauge fields and forced with odd parity at
  second order' runs two things together: odd parity is forced by nilpotency of the free charge (clause (ii),
  order zero), the pair is needed at second order (clause (iv)). Proposed (87 characters):
  'Ghost quanta: unneeded for free gauge fields, odd by nilpotency, needed at second order'.
- T2, Reading (3) (required). "At second order in a non-abelian coupling the pair is forced: the
  two-quantum vector made by a matter line leaves the subsidiary subspace ..." -> "At second order in a
  non-abelian coupling, in the covariant description with the form of (K1), the subsidiary condition no
  longer suffices: under Hypothesis (T) the two-quantum tree vector made by a scalar line leaves the
  subsidiary subspace, by an amount fixed by the Lie bracket, and lies in the kernel of the free charge only
  with a ghost-pair component; with it, its norm is the transverse sum, so the refutation condition (a) of
  the premise does not fire in this channel at tree level."
- T3, technical, last paragraph. "is forced from second order in a non-abelian coupling" -> "is needed from
  second order in a non-abelian coupling (shown in one tree channel, under the named tree rules, for the
  covariant form)".
- T4, lay. "Two gluons produced together come out partly in the unwanted states" -> "Two gluons produced
  together (computed here with the standard textbook rules, which the series has not derived for this kind
  of matter) come out partly in the unwanted states"; and "The books balance only if" -> "In this
  bookkeeping the books balance only if".
- T5, formal (ii). "Give the ghost quanta a parity" -> "Give the two ghost quanta a common parity" (a mixed
  assignment makes $Q_{1}$ inhomogeneous and the pairing $\langle c, \bar c\rangle_{K}$ ungraded; say so in
  one clause). The conclusion "exactly when the ghost quanta anticommute" is for the derivation extending
  the stored $Q_{1}$; keep "the charge" tied to that.
- T6, duplication (required at close-out, either way). The paragraph "The cohomology of the free charge" is
  word for word the paragraph "The free charges satisfy (H0)" of the rank-condition entity and proves again
  clause (v) of the free-Krein entity (same R_1, same N_q). Three copies of one homotopy in one pull request,
  plus the stored one. If the free-Krein entity is accepted (its cone holds no postulate), pin it here
  (clause (v), and (vi) for several momenta and colours) and delete the paragraph; premise-freeness is kept.
  Clause (i) also overlaps one sentence of that entity's "What it does not give"; (i) is the fuller
  statement and should be the one cited there.
- T7 (small). Extraction decisions (4) here and (3) of the rank-condition entity ask for the same change
  ("nonzero null momentum" in two stored results); keep one.

Check: 4/4 pass. Perturbations (all caught): g1 sign of the cubic-coupling term (lambda -> +1 in effect); g2
sign of the contact term (each fails check (iv)); g3 transverse vector not orthogonal to k (checks (i),
(iii), (iv) fail); g4 k_2 changed so that momentum conservation fails (checks (iii), (iv) fail).

Literature: Gupta, Bleuler, Feynman 1963, DeWitt 1967, Faddeev-Popov, Kugo-Ojima all flagged "from memory".
Keep the flags. "No novelty is claimed": right. The "argued" items in the Reading (ghost components are the
Faddeev-Popov tree amplitudes; the one-loop count) are labelled argued and used nowhere. Transport-absent,
said.

## 5. synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops: SOUND WITH FIXES

Proof. (i) W = QV^{-1} isotropic, ker Q in V^0 = W-perp (uses the nondegenerate pairing of V^1 with V^{-1},
stated), hyperbolic completion, signature (p - r, q - r): right (Witt, as credited). (ii) rank maximal off
the zeros of a polynomial: right. (iii)(a) to (e): each step checked; (H0) is used at ghost number 1 for the
lifts, at -1 for no torsion, at all n != 0 for (a): right. (iv)(a) nilpotent and self-adjoint for every A:
right; (iv)(b): right.

Referee question: "Is (iii) a theorem or a reduction, and labelled so?" It is a theorem with a hypothesis that
carries the whole difficulty: a nilpotent, Krein-self-adjoint formal series Q(g) with Q_0 the free charge is
assumed to exist. So for (K4) it is a reduction of positivity to existence of the charge. The clause is
labelled "proved" (right, as a conditional statement), and the Reading, technical and lay levels all say that
existence is what remains ("That existence is not shown here"; "the real question ... is whether such an
operator exists"). Labelled correctly. Two places are a shade too strong; fixes R1, R2.

Numbers, own code: two colours, two quanta, (p, q) = (25, 15); g = 0, 1/2, 2: r = 15, signature on ker
(10, 0, 15); g = +-1: r = 9, (16, 6, 9); zero momentum: r = 0, (25, 15, 0). One quantum (6, 2), r = 2 or 1,
by hand. All agree. The model (iv)(a) is itself a formal deformation satisfying (iii) and fails at g = +-1:
a clean illustration that (iii) says nothing at a finite coupling; the entity says this.

Fixes (exact).
- R1, title. 'Positive physical space as a rank condition: stable under deformation, lost at rank drops':
  "deformation" must be "formal deformation" (clause (ii) gives stability only off a finite set, and (iv)(a)
  is a deformation that loses positivity). Proposed (80 characters): 'Positive physical space as a rank
  condition: formally stable, lost at rank drops'.
- R2, Reading. "Refutation condition (a) of the premise can then be met in perturbation theory only through a
  failure of nilpotency or of self-adjointness." -> "Within the setting of (iii) (formal series in the
  coupling, a coupling-independent form, the algebraic Fock space of finitely many modes of nonzero null
  momentum) refutation condition (a) can then be met only through a failure of nilpotency or of
  self-adjointness; outside it (a finite coupling, infinitely many modes, modes of zero momentum, where
  (iv)(b) shows the free hypothesis already fails) nothing is claimed." Decision (1) in the extraction note
  should carry the same qualifier, or the premise's text will be weakened further than the theorem allows.
- R3, formal (iii), first line: add "the form does not depend on $g$" (it is used in (e) and is implicit in
  "self-adjoint for the form").
- R4, duplication: as T6. The paragraph "The free charges satisfy (H0)" is the third copy; pin the free-Krein
  entity's clause (v) (and (vi)) if it is accepted. The sentence "for them [the massive charges] (H0) is
  quoted, not proved again" quotes a stored result that assumes (KF) while that result is not pinned; since
  the clause is "stated for the gluon charges", delete the sentence or say "not claimed here".
- R5 (small), lay: "the physical states stay positive at every step" -> "... at every step of the
  approximation (this is a statement about the series of approximations, not about its sum)".

Check: 3/3 pass. Perturbations (all caught): r1 non-null k (all three fail); r2 ghost-matrix coefficient
doubled on one side, breaking self-adjointness (checks (i) and deformation fail); r3 ghost form without the
exchange twist (all fail); r4 ghost numbers swapped (all fail). Note: the family [[1, g], [g, 1]] is
symmetric, so the check cannot tell A from its transpose; the proof covers any real A.

Literature: Witt, Duetsch-Fredenhagen CMP 203 (1999), Kugo-Ojima, Gribov flagged "from memory"; keep. The
Gribov-horizon remark is labelled "argued analogy only". Standard, said. Transport-absent, said.

## Cross-entity findings

1. Words that contradict: slot entity (ii) ("an operator, wherever it lies, has integer weights") against
   univalence entity (vi)(b) with (Rot) (mode operators change sign under the turn by 2 pi). Resolved by S2.
   After S2 the two say the same thing: conjugation by R_{2 pi} = -1 is trivial; a sign on operators needs an
   automorphism that is not that conjugation.
2. Free-Krein title ("ghost pair forced") against ghost-quanta (i) ("free gauge fields need no ghost"): no
   contradiction in the formal texts (free-Krein's "What it does not give" states the same fact); the lay
   levels pull apart until K1.
3. One homotopy, three proofs (free-Krein (v), ghost-quanta, rank-condition), all to keep (KF) out of the
   cone because the stored quartet result assumes (KF). Pin the free-Krein entity from the other two (T6, R4).
4. None of the three Krein entities pins a result that assumes (KF). The slot entity does have the premise it
   examines in its cone (S1). The univalence entity does not have (P) in its cone.
5. Against the store: univalence (i) to (iii) extend, and do not duplicate,
   synthesis.univalence-from-even-stationary-dynamics (finite modes) and
   synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space (elements, not states), as the entity
   says. Rank-condition (i) and ghost-quanta (i), (iii) restate what the stored quartet result computes at
   null momentum, in general form; credited.
6. Outside my assignment, for the orchestrator: two other new entities of this run touch entity 1.
   synthesis.split-of-q-under-the-edge-premise-and-the-window-reading says (one-liner) that the weight clause
   of (Q) is independent and that the recurrence 2 pi/kappa with sign -1 is a choice; that agrees with U1 and
   is a reason to make U1. synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
   lists evenness as a conclusion under stationarity plus an edge condition; by entity 1 (iii)(a) evenness
   follows from stationarity alone (U5). I read only their one-liners.

## What I did not do

No full-store check, no mutants run (check4 includes its own mutation layer and passed). I did not look up
any literature; every "from memory" flag in the entities stands. I did not test the continuous-time bound of
univalence (ii) numerically (it is an inequality in the proof; re-derived by hand).
