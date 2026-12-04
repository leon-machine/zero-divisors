# Referee RH: the boundary state (run 2026-12-04-top-problems)

Blind review. Not read: `findings/`, `work/`. Read: the three entities (entity.md, proof-main.tex, check.py),
their pinned premises at the pinned versions, (H_E), the window reading, (Q) version 3, the stored split of
(Q), the twist-integral theorem clause (i). No check4 log for these entities was found in the run folder, so
none was read. Scratch: `verify/RH/` (perturbed copies `e1a..e3d`, own scripts in `own/`).

| Entity | Verdict |
|---|---|
| synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets | SOUND WITH FIXES |
| synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states | SOUND (two optional wording fixes) |
| synthesis.split-of-q-under-the-edge-premise-and-the-window-reading | SOUND WITH FIXES (mathematics sound; one interpretive claim OVERSTATED, weaker statement given) |

Gates run by me: `tp.checkone` on each, 5/5 pass on all three. Past cones (labcli `cone`, past):
E1 107 entities, E2 13, E3 80. None contains (H_E), (R), (Q), (P), (N+), the window reading, the Hadamard
deposit premise or J3. E2's cone is free of postulates (7 proved, 6 imported). E1 and E3 contain the four
foundation postulates (continuum completion, minimal non-commutativity, superposition over the integers, the
bit) through pinned results; both entities say "transport-absent", which is true of the argument and not of
the graph (see fixes). `synthesis.hadamard-scaling-limit-premise` is in E1's and E3's cone; despite its id it
is status proved (version 8).

---

## 1. Collapse hole: Dirac modes carried between ingoing sheets. SOUND WITH FIXES

### Proof steps checked
- (i) Pair in null labels against the stored pair of the scope theorem (version 1, clause (ii)):
  multiplying by gamma_0 on the left and -I sigma_3 on the right gives
  d_v Phi_+ = (1/2) Theta(Phi_-) z, d_u Phi_- = -(1/2) Theta(Phi_+) z~ with z = lam W - m sqrt(f) I sigma_3.
  Correct. Norm factor w and the conservation law correct; the off-channel law (*) correct.
- (iii) Recomputed by hand and in `own/exact_own.py`: w^2 dr_* = (lam^2/r^2 + m0^2) dr/4 (because
  w^2 = f (lam^2/r^2 + m0^2)/4 and dr_* = dr/f); w_1 = (lam^2/4)(1/2M - 1/r) + (m0^2/4)(r - 2M);
  w_1/f = lam^2/(8M) + m0^2 r/4; w_2 = (lam^2/8M)(r - 2M) + (m0^2/8)(r^2 - 4M^2);
  4 w_2(2M rho_0) = lam^2(rho_0 - 1) + 2M^2 m0^2(rho_0^2 - 1) = L_0. Pinned 41/32 and 4305/2048 reproduced;
  own instance M = 1, lam = 3, m0 = 1/2, rho_0 = 3/2: L_0 = 41/8, C^2 = 2337/128.
- (iv) (a) flux identity (E); (b) |phi_-|^2 <= 2 w_1 |X|^2 (Cauchy-Schwarz, du' = -2 dr_*); leak <= 4 w_2 = L_0;
  (c) deviation <= sqrt2 * 2 w_2 = L_0/sqrt2 (through int 4 w_1 w_1' = 2 w_1^2); (d) Green's identity and
  C^2 = L_0 + L_0^2/2. All constants verified by hand. Independence of v_2 - v_1 and u_1 holds because the
  rectangle is cut off at u = u_F.
- Own float simulation of the massless pair (`own/leak_sim.py`, not evidence): leak/|X|^2 = 0.023 (L_0 = 0.05),
  0.082 (0.2), 0.267 (0.8), 0.46 to 0.65 (4.5); deviation below L_0/sqrt2 in every case; the leak saturates
  between Killing-time length 10 and 40 and does not decay. Consistent with (iv) and with the Reading (a).
- (v) duality step and the flux inequality through Gamma: sound given (A). The stored Step 2 is for a piece in a
  convex neighbourhood; the entity re-runs it for the compact achronal Gamma and says so.
- (vi) |omega(b*a) - omega(b'*a')| <= ||b - b'|| ||a|| + ||b'|| ||a - a'||, then clause (ii) of the collapse
  theorem at scale eps e^{-kappa tau} <= eps. Sound. sup over tau works because sup over (0, eps] of a
  quantity that tends to 0 tends to 0. c_F = O(eps^{1/2}) correct.
- Pinned premises say what is needed at the pinned versions (scope @1 (ii), channels @2 (2), collapse @1 (ii)
  and (iii-a), restriction @4 (i) and Step 2, quasi-free Fact @2).

### Perturbations (all caught)
e1a sign of the second equation flipped: pair, conservation and control fail. e1b lam^2/(8M) -> lam^2/(4M) in
w_2: fails. e1c 2M^2 -> 4M^2 in L_0: fails. e1d projector gamma_0 k -> k gamma_0: fails. e1e lattice couplings
made independent of the row: bound and saturation fail. The check is not vacuous on what it covers. What it
does not cover (correctly stated in the entity): the analytic estimates (iv)(b) to (d) live in the proof text;
the lattice instance is an illustration of the mechanism, not of the constants.

### Referee's points
1. Leak integral and L_0: correct (above).
2. Hypotheses (G), (S), (A), (Had): all four are in the formal statement and in the one-liner. Title carries no
   hypothesis, which the run rule allows since the one-liner does.
3. Two-sheet correlators: NOT stated. Clause (vi) is for both fields on the same sheet N_{c+tau}. The
   Killing-time (KMS) correlators, fields on N_{c+tau_1} and N_{c+tau_2}, are only implied by the sentence
   "on those modes the Killing flow acts as that dilation group, by (v)". They do follow, in two lines. Fix 1.
4. Carrier of (H0): the entity does not define a scaling-limit algebra and (H0) holds exactly on no mode.
   What is proved is sup_{tau >= 0} || psi_{N_{c+tau}}(D_eps F) - psi_{N_c}(D_{e^{-kappa tau}} D_eps F) || <= c_F(eps)
   -> 0. The "What it gives" paragraph says "the Killing flow acts on them as the carrier's boost ((H0), by
   (v))", which reads as exact. Also the Killing flow is not an automorphism of the field algebra of a
   collapse hole; it exists only as the translation of sheets inside the region of (S), for tau >= 0. Fix 2.
5. Non-decay at fixed distance: said, three times (extraction note (1), "What is not claimed" (1),
   Reading (a)) and in the lay level. Good.

### Fixes (exact)
1. Add to clause (vi), after the displayed limit: "The same holds for fields on two sheets: for
   tau_2 >= tau_1 >= 0 and a_i = e^{-kappa tau_i},
   | omega( psi_{N_{c+tau_1}}(D_eps G)^* psi_{N_{c+tau_2}}(D_eps F) ) - omega_0( psi(D_{a_1}G)^* psi(D_{a_2}F) ) |
   <= | omega( psi_{N_c}(D_{eps a_1}G)^* psi_{N_c}(D_{eps a_2}F) ) - omega_0( psi(D_{a_1}G)^* psi(D_{a_2}F) ) |
   + c_G(eps)||F|| + c_F(eps)||G||, by (v) applied on each sheet (D_eps F_j is supported within eps U_0 on both).
   The first term tends to 0 with eps by clause (ii) of the collapse theorem, uniformly in tau_1, tau_2 for
   product profiles f (x) chi with f bounded of compact support and chi of class C^4 (the bound
   eps a_1 C ||g||_1 ||D_{a_2/a_1} f||_1 <= eps C ||g||_1 ||f||_1), and for general profiles uniformly on
   compact sets of tau_2 - tau_1. So the limit of the two-time functions is t -> omega_0(psi(G)^* beta_{-t} psi(F))
   on the exterior half, which satisfies the KMS relation at 2 pi/kappa (clause (iii-a) of the collapse
   theorem)." Add one line to the proof of (vi). Label the uniformity as stated.
2. In "What it gives for Premise (H_E)" replace "the Killing flow acts on them as the carrier's boost ((H0), by
   (v))" by: "the Killing flow, which on a collapse hole exists only as the translation of the sheets
   N_c -> N_{c+tau}, tau >= 0, inside the region of (S), agrees with the carrier's boost on a mode at scale eps
   to within c_F(eps) in operator norm, uniformly in tau ((H0) in the scaling limit, by (v); exact on no
   mode)". In the one-liner replace "(H_E) for collapse holes on those modes" by "(H_E) for collapse holes in
   the scaling limit, for finitely many channels". Same phrase in decision (1) of the note.
3. Clause (vi), "at the rate eps e^{-kappa tau} for product profiles with bounded factors": the pinned clause
   (ii) needs f, g bounded of compact support and transverse factors of class C^4. Write that.
4. Proof, "The same law without a channel": "bounded with bounded first derivatives off the poles of the polar
   frame" is more than is true for spinor harmonics in the polar frame (the angular derivatives can grow like
   1/sin(theta)) and more than is needed. Write "bounded, with bounded d_v Phi_+ and d_u Phi_-; then the sphere
   term equals a bounded function, the vector field S_a is bounded, and its flux through small circles about
   the poles tends to zero".
5. "Transport-absent" stands for the argument. Add "(the pinned results bring the four foundation postulates
   into the past cone; none is used in the argument)".

No hidden hypothesis found beyond these. (G) is doing real work (the static gauge is singular at the horizon and
the stored scaling-limit theorem is in a gauge regular there); it is named as a hypothesis everywhere it is
used and listed as a decision. Literature (Fredenhagen and Haag; Bachelot, Nicolas, Melnyk; Dimock and Kay) is
flagged as cited from memory and no novelty is claimed beyond the series' variables and constants. Not a
duplicate of the collapse theorem (one sheet, per-ray model) or of the scope theorem (no-go and argued limit).

---

## 2. Stationary states regular at the edge: the null vacuum among all states. SOUND

### Proof steps checked
- Lemma A ("a Fock state is fixed by its two-point function"): applied only where it is true, to a state
  whose two-point symbol is the PROJECTION S. The proof (lowering elements annihilate by Cauchy-Schwarz, normal
  ordering) is correct and needs only omega(a*(f)a(f)) = <f, S f>; the anomalous two-point function is not
  needed. The statement is false for a non-projection symbol, and the entity itself proves that in (iv)(a).
  No misuse.
- (i): stationarity gives homogeneity of degree -1 of W_omega for any state; the two pinned kernel clauses
  (stationary-generator @2 (ii), bounded; local-normality @4 (v), square integrable) are statements about
  kernels and do not use the class. Correct.
- (ii) triviality at the edge: even part commutes, odd part anticommutes with a(f) for f vanishing near 0;
  such f are dense (also for the half intervals); irreducibility; X_- Gamma central forces X_- = 0. Correct.
- (iii)(a), (b): contraction into the edge, weak compactness, sigma-weak continuity of the density matrix,
  density of the union of dilated algebras. Correct. Only s >= 0 is used for the contraction, t of both signs
  for the density step; both are in the hypothesis.
- The remark "this holds in particular if the restrictions are quasi-equivalent" is true (a density matrix on
  the cyclic subspace of the interval algebra is one on H_0); no separating-vector argument is needed.
- (iv)(a): m +- m(1 - m) are symbols; the mixture has symbol m; truncated four-point d_f d_g. (iv)(b): the
  mixture formula lam(1 - lam)((x_1 - x_2)(y_1 - y_2) - |z_1 - z_2|^2) verified; value -lam(1 - lam)|W_0(f,g)|^2.
  (iv)(c) correct. (v) is a corollary of (i) and (iii)(a); forms (b) and (d) are correctly excluded.

### Own recomputation (`own/exact_own.py`, Jordan-Wigner 4x4 matrices in Fractions, not the entity's Cl(n,n) route)
Mixture of product states at occupations n +- n(1 - n): two-point values exactly thermal, no pairing, no odd
values, truncated four-point = d_f d_g; at n_f = 1/3, n_g = 1/6 it is 5/162. Across the edge at c = 3/5,
s = 4/5: x = 9/25, y = 16/25, |z| = 12/25, truncated four-point -lam(1 - lam) z^2 (-36/625 at lam = 1/2).
Dyadic weight ln(9/8) = ln(3^2/(2*4)).

### Perturbations (all caught)
e2a mixture weights 1/3, 2/3: fails (two-point function no longer thermal). e2b sign of one perturbation
flipped: fails. e2c the projection parameter t = c/4 instead of 1/c: fails. e2d one generator removed from the
graded-commutant count: fails.

### Overclaiming, circularity, novelty
Title and one-liner are accurate ("among all states" is all states of the CAR algebra). The cone is
premise-free in the graph as well as in the argument. Both ingredients are classical and the entity says so
(Lemma A "classical, proved here"; the Reading calls (iii) "the standard argument that a dilation-invariant
locally normal state is the vacuum"). It states its cost plainly: the edge condition is as strong as before,
only the class clause is saved. It is not (H1) restated: no clause on the class is assumed.

### Optional fixes
1. Technical level, first paragraph: add "(both steps are classical)" so the level that is read alone carries
   the label that the formal Reading carries.
2. Decision (1) recommends removing (H1) from (H_E). Keep the caveat next to it that form (d) of (H3), the one
   the collapse route uses, is not covered: for collapse holes quasi-freeness still comes from (Had), not from
   this result. The entity says this in (v); say it in the decision too.

Relation to the others: no overlap with entity 1 (which assumes a quasi-free state through (Had)); consistent
with it through (iv)(a), which warns that an exterior two-point function alone does not give quasi-freeness.
Entity 3 cites this result in its Reading (see below).

---

## 3. The split of (Q) under the edge premise and the window reading. SOUND WITH FIXES

### Proof steps checked
- (i) assembly: restriction of a gauge-invariant quasi-free state to CAR of a closed subspace is quasi-free with
  the compressed symbol; disjoint windows give a diagonal symbol; the rest is window theorem @1 (ii). Correct.
- (ii) kernel in Killing time, geometric series, oddness, sign under the full turn, Laplace uniqueness, the
  weight-s expansion with binomial multiplicities and multiplier e^{-2 pi I_4 s}. Correct.
- (iii) the "if and only if": correct (two-sided Laplace uniqueness; the Gibbs series converges exactly on
  0 < Re z < beta).
- (iv) Poisson step and Euler integral re-derived by hand: Phi(z) = (pi/beta)/sin(pi z/beta) = 2 pi I_4 g(I_4 z),
  sum = I_4 L sum_m e^{2 pi I_4 m delta} g(I_4 z - mL), L = r beta. Correct. Own numerical test
  (`own/poisson_b.py`, double precision, not evidence): agreement to 1e-16 at six (delta, r, kappa, z)
  including delta = 0, 1/3, 3/4, 1/5 and r = 2, 1/2, 3; controls with phase +1 or L doubled miss by 0.11 and 0.83.
- (v) tuning formula re-derived by solving the linear equation directly: a = 2, e = 4, b = 500, T = 1 gives
  p = 248/415 and occupation 1/5. Correct. Independence is model-theoretic and holds relative to the listed
  hypotheses: (W1) only asks for some disjoint windows and window modes.
- Pinned premises at the pinned versions say what is used (eternal-hole theorem @1 (i), (ii); window theorem
  @1 (ii), (v)(c); null vacuum @1 (ii), (iii)).

### Perturbations (all caught)
e3a offset of the rates moved from one half to one: fails. e3b alternating sign of the images removed: fails.
e3c tuning formula (1 + Ta) -> (1 + Tb): fails. e3d Gibbs series moved to integer weights: fails.

### Findings
A. OVERSTATED, one interpretive claim. Clause (iii) proves: IF the array's function sum_k (1 - n_k) e^{-omega_k z}
   equals the exterior function (2 pi/kappa) g(z) for all Re z > 0 (all real times of the array), THEN the state
   is the filled sea. The last sentence of (iii), item (3) of the extraction note, the Reading ("the one reading
   in which the numbers are forced does not give the thermal occupations") and decision (b) attribute this
   identification to (Q) version 3 ("the reading by which version 3 of (Q) justifies its offset") and ask that
   the v3 sentence be "corrected". (Q) version 3 does not make that identification. It identifies one value
   only, the array's flow at one period with the Euclidean sign -1, and it already says "The reading is a
   decision, not a derivation: the Euclidean-period sign holds in a KMS state of the array at either offset, so
   identifying the array's real-time recurrence at one period with it is part of the reading". The one-period
   sign is a property of the weights, holds in every state of the array at offset one half, and is compatible
   with the Gibbs state. So (iii) does not show the v3 sentence wrong.
   True weaker statement, to be written at every place listed: "An identification of the array's real-time
   function with the exterior function at imaginary Killing separation for ALL times forces the filled sea.
   (Q) version 3 identifies only the value at one period (the sign -1), which is compatible with the Gibbs
   state and which v3 already records as a decision. So the v3 reading cannot be strengthened from one period to
   all times; within it the weight clause remains a choice." Decision (b) becomes: "optionally add to (Q) a
   pointer that the one-period identification cannot be extended to all times (clause (iii))", not a correction.
   "The one reading in which the numbers are forced" is a uniqueness claim that is not proved: write "this
   reading".
B. Clause (iv)'s conclusion "(L, e^{2 pi I_4 delta}) = (2 pi/kappa, -1), version 2 is (2 pi/kappa, +1)" is the
   stored statement of the split of (Q) (version 6, clause (iv): two offset classes, flow at time 2 pi/c the
   identity or the parity automorphism, and the slope y = beta c = 2 pi "at which the recurrence time of the
   array's flow equals the KMS period") written in Killing time, and of the (Q) v3 sentence quoted above. The
   image-sum identity is the Poisson dual of the stored twist-integral clause (i). The note lists the
   twist-integral theorem and the stored split as "already stored and not claimed" but says the split's clause
   (iv) "leaves the offset class and the slope free", and does not say that (iv)'s conclusion restates it.
   Fix: in clause (iv) add "(the two free data of the stored split of (Q), clause (iv), in Killing-time form;
   the identity is new here, the datum is not)".
C. Clause (v) is, apart from the two-band formula, the stored window theorem (v)(c) with the stored
   twist-integral clause (i) ("tuned ... for every delta and r ... select none"). Its heading says "proved";
   make it "proved, an assembly of stored clauses with an explicit two-band formula", as (i) is labelled. Add:
   "Independence is relative to the hypotheses listed. With the stored requirements that the currents be normal
   modes of the flow and that the particle-hole map commute with it (the split of (Q), clauses (ii), (iv)) the
   freedom is the offset class in {0, 1/2} and the slope."
D. Referee's point 3: clause (i) still says "Quasi-freeness is inherited from clause (H1) of (H_E)". That is
   accurate for (H_E) as stored, and the Reading's last sentence points to entity 2 for (H1) being a
   consequence. Consistent, but split across two places and resting on an unpinned draft entity of the same
   run. Fix: append to clause (i): "((H1) itself follows from (H2) and (H3) in forms (a), (c) and in the
   normality form, by the result filed alongside; not for form (d).)" and accept entity 2 before entity 3, or
   drop the sentence if entity 2 is not accepted (the claimref would dangle).
E. The check's function for (iii)/(iv) pins the image sum over translates z -> z + m beta of the array's own sea
   function (the elementary geometric expansion of the Fermi factor), at delta = 1/2, r = 1 only. Clause (iv)
   states images of the exterior function in the perpendicular direction (real Killing time, length L = r beta,
   phase e^{2 pi I_4 m delta}) for all (delta, r). The two coincide at delta = 1/2, r = 1 (the self-dual point),
   so the check passes, but it does not test the general statement, the length L or the phase. The general
   identity rests on Poisson summation and Euler's integral, both classical and cited from memory (decision (c)
   lists them). Fix: head (iv) "proved given the classical Poisson summation formula and Euler's integral (cited
   from memory, not stored)"; say in the proof which form the check pins; add one exact instance at another
   twist to the check (the elementary form at delta = 1/3 holds exactly with tails, `own/exact_own.py`).
F. "(ii) ... fixed by (H_E) with no choice": true, and it is the textbook thermal two-point function of a free
   chiral Fermi field of weight one half. The entity says "thermal field theory of a free chiral Fermi field on a
   half-line" under transport-absent; adequate.
G. No `outside_ga` is declared although (ii) to (iv) are complex analysis in span{1, I_4} (Laplace transform,
   Poisson summation, a meromorphic g). If lint did not ask for it, nothing to do; otherwise declare
   `outside_ga: {kind: complex-analysis, why: Laplace and Poisson transforms of the exterior kernel}`.
H. "Transport-absent" as in entity 1: the cone contains the four foundation postulates through the pinned
   window theorem; say so in one parenthesis.

Title and one-liner are accurate once A is applied (the one-liner does not contain the overstated claim).
Status proved is right for (i) to (v) with the headings amended as in C and E; the Reading is labelled argued.
The kill condition H2 fired and is reported as fired, which is correct.

---

## Across the three
- No contradiction. Entity 1 assumes quasi-freeness (Had) and reaches (H_E) only in the scaling limit; entity 2
  removes the class clause for forms (a), (c) and normality, not for the Hadamard form (d) that entity 1's route
  uses; entity 3 takes (H_E) as a hypothesis. After fix D the three say the same thing about (H1).
- Entity 1 with entity 2: entity 2's (iii)(b) would give the thermal state for a boost-stationary state normal
  near the edge without the class. It does not apply to entity 1's limit, which is a scaling limit and not a
  stationary state on fixed modes. Neither entity claims that it does.
- Duplication with the store: entity 3 clauses (i), (v) and the conclusion of (iv) are assemblies or
  restatements (B, C). Entities 1 and 2 are not duplicates of stored results.

## Scratch
`verify/RH/e1a..e1e, e2a..e2d, e3a..e3d/check.py` (perturbed copies), `verify/RH/own/exact_own.py` (exact, passes),
`verify/RH/own/leak_sim.py` and `verify/RH/own/poisson_b.py` (float, supplementary only).
