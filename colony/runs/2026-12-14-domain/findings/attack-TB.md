# attack-TB (adversarial, run 2026-12-14-domain)

Status of this file: written before any computation (section 0 to 2), then kept current.

## 0. What I read (before computing)

BRIEF.md, POLICIES.md, RUN.md (all); conventions.md sections "The model", "Notation", "The imaginary units",
"Gravity: Gauge Theory Gravity". Entities read at their stored version (entity.md, statements and notes):
positive-structure-is-twistor-form-at-imaginary-time@5, twistor-form-states-only-off-the-real-slice@2,
wick-rotated-boost-selects-observer-tube-point@2, de-sitter-field-fixes-the-observer-tube-point@6,
tube-point-clause-invariant-under-boost-commuting-symmetries@3 (postulate),
tube-point-clause-on-black-hole-fields-empty-...@1, attachment-conformal-energy-is-generated-by-z@5,
positive-conformal-energy-gives-positive-null-translations@7, positive-energy-selects-rule-2-sign@4,
imported-invariant-cone-classification@1, de-sitter-horizon-translation-is-conformal-null-rotation@4,
z-adapted-witt-flags-energy-sign-follows-the-flag-bit@1, geometric-modular-conjugations-on-a-generator-...@5,
splits-adapted-to-the-null-pairs-...@1, clifford-conjugation-is-the-twistor-adjoint-...@3,
positive-structure-and-natural-scale-actions-...@4, attachment-transport-is-flat-only-where-weyl-vanishes@3,
incidence-vacua-thermofield-real-capacity@6, phase-flow-is-time-rotor-flow-kms-continuation@4,
positive-null-energy-gives-r-premises@9, edge-premise-and-univalence-on-the-de-sitter-static-patch-...@1,
de-sitter-static-boost-frozen-point@6, singularity.euclidean-section-period@6, and the premises
(P)@3, (N+)@12, (R_Lambda)@5, (H_E)@4, (HD)@5, flag-as-datum@4, univalence-outside-the-edge@2,
window-reading@1, (KF)@6, and the (AF) reduction result@1. Open-problem records op.which-capacity,
op.positivity-of-values, op.r-premises-external (more below as read). Reports: 2026-12-03-r-theorem,
2026-12-04-top-problems, 2026-12-09-promising (with its DECISIONS.md).

## 1. Routes considered (adversarial side)

R1 (the run's own): take the premise "the state is the vacuum of a tube point" at face value and test each of
(A) to (E) against the store for prior statement (K5), then attack what is left by counter-model.
R2 (from another subject, the theory of quasi-free states / positivity of values): the adjoint of (P) on a
mode algebra Cl(l,l) or Cl(2,4) is fixed by a split V = V+ + V-; count the splits (the symmetric space
O(p,q)/O(p)xO(q)) against the tube (the positive two-planes of R^{2,4}, or the positive definite Hermitian
structures compatible with the twistor form), and against the adapted splits of the stored splits result.
Dimension count first, then an exact rational split that is no tube point's.
R3 (my own): attack through the units. The premises of the Request live on different carriers with different
units (I_4 on the continuum carrier, J on the atom, I_7 on the conformal spinor module, I_6 as right unit,
right I sigma_3 for massive Dirac). A sign datum is "the orientation of unit U relative to time"; the
conventions forbid identifying units, and state that I_7 acts as +- right I_6 "related with a sign". So the bits
of (C) can only be one bit modulo conventions that the store records as choices. Find two of the listed signs
that take all four combinations in an exact example (the stored flags result (iv) already does this for
(s_0, family) across the eight flags; check whether the remaining listed signs are functions of these).
R4 (thermal side): the dependants of (R_Lambda). A conformal-vacuum derivation reaches massless conformally
covariant fields on the continuum. List dependants by what they use: finite ladders (windows), massive
fields, mirror tower, boundary-mode counts. Counter-model on one mode: a state invariant under the central
rotation's flow (a "vacuum" for a compact generator on finitely many modes) that is not KMS at 2 pi/kappa for
the boost; and a KMS state at 2 pi/kappa on a ladder that is not a vacuum of any Z.

Choice: R1 for item 1 (lookup only), R2 and R3 for items 4 (exact GA.py models), R4 for item 3, with R1's
lookups deciding item 2. Reason: the run's lesson is that the pieces are stored; the adversarial value is in
(a) an exact account of what is stored, (b) a dimension-and-counter-model answer to "is the split freedom the
tube", (c) a table of which signs are independent.

## 2. Kill conditions and how each is tested (registered before computing)

K5: for each clause a list of stored ids and clause numbers. Fires for a clause if every statement in it is
found in a stored formal level. Test: lookups only. A "new in the store" claim names the search that found
nothing.

K6: count, over the state postulates of the Request, those for which the premise gives a theorem on some
field with nonzero Weyl curvature. Prediction registered now: zero, because (i) the stored attachment result
(iii) says no conjugate of Z is parallel through a point with W != 0, (ii) the stored black-hole result says
the clause is met by no observer. What could falsify my prediction: a stored result that turns a pointwise
tube point (a local positive-frequency choice in a normal neighbourhood) into the Hadamard condition. I will
look at the scaling-limit results for exactly that direction of implication.

K4: (a) cone of (R_Lambda) at limit 5000, future and past; classify dependants by use; (b) counter-models.
Registered expectation: a vacuum of the conformal energy Z restricted to a wedge is KMS for the boost at 2 pi
only on the continuum of a conformally covariant field (Hislop-Longo type, from memory); on a finite window
with a phase flow (the wording of (R_Lambda)) no Z-vacuum statement exists at all, because Z does not act on a
finite ladder. The exact counter-models to try: (1) in the eight-dimensional module, the vacuum of the tube
point with a wedge boost K: is the restriction to the ascent/boost-qubit pair KMS at beta = 2 pi for the phase
flow? The stored result says thermofield double at beta = 0 (occupation 1/2) at the observer's own tube point,
which already is "vacuum of the tube point, not KMS at 2 pi/kappa on that mode" unless omega_j = 0. (2) a
one-mode Gibbs state at beta omega = 2 pi omega/kappa is not a vector state of the mode, so it is not a vacuum
of any split of that mode alone. Kill for my counter-model: if the finite-mode statement of (R_Lambda) is
never used by a dependant in a way that distinguishes it from the continuum statement.

K2: dimension count. Tube: 8 real dimensions (x, y) in Cl(2,4). Splits of R^{2,4} into (2)+(4): the
Grassmannian of positive two-planes, O(2,4)/(O(2)xO(4)), dimension 8. Prediction: these agree in Cl(2,4)
(classical, from memory), so K2 does not fire for the vector split of R^{2,4}. But (P) as stored is posed on
mode algebras Cl_k(l,l), and the stored splits result gives l(l+1)/2 for adapted splits and all splits of
R^{l,l} are l^2 dimensional; a tower floor Cl(N, N+2) has N(N+2) dimensional split space. The tube is
8-dimensional whatever N. So for N > 2 the split freedom is strictly larger than any tube: registered
prediction, K2 fires on tower floors and on mode algebras with l >= 3 (l^2 > 8) and the answer in Cl(2,4)
depends on which object carries (P) there. Exact counter-model to build: a rational split of Cl(3,3) or of a
floor Cl(3,5) whose adjoint is not that of any (2)+(rest) "tube" split; and in Cl(2,4) itself check whether
every (2,4) split is a tube point (expected yes) and whether the adapted splits of a Witt decomposition
(dimension 3*4/2 = 6 if l = 3 modes in Cl(3,3); in Cl(2,4) the Witt index is 2, so 2 modes plus a definite
kernel, 3 parameters) are a proper subset of the tube.
What would falsify my prediction: (P) being posed in the store only on Cl(2,4).

K3: exhibit two listed signs taking all four combinations. Candidate: the stored flags result (iv) (s_0 and
family independent across the eight). Then test the others: the component of the tube (sign of y^0), the sign
eta, the orientation of I_4 relative to time in (N+), the I_6 against I_4 sign, the Rule 2 sign. Registered
expectation: the Rule 2 sign is not an orientation bit at all (it is the choice nu^2 = +1 against -1, decided
by a theorem given an import), and "I_6 relative to I_4" is fixed per chiral half by I_6 = I_4 E (a
convention on E's orientation), independent of the tube component. So at least three independent signs.

(F): table built after the above.

## For TA

(placed here early; added to as the work proceeds)

1. The stored theorem positive-structure-is-twistor-form-at-imaginary-time (iii) already states the bijection
   tube point <-> positive Hermitian structure compatible with Sigma, and positive-structure-and-natural-
   scale-actions (i) already states "the symmetry of the positive structure is the centraliser of the bivector
   of its positive plane" with the positive plane span(Re X, Im X). What in your clause (A) is not one of
   these two sentences? Name the search that found nothing for each item you call new.
2. (P) is stored on mode algebras Cl_k(l,l) over an ordered field, relative to the split that defines the
   modes. In Cl(2,4) the positive Hermitian structure "every generator unitary" is the adjoint of the vector
   split (e_1, e_+ | e_2, e_3, e_4, e_-). Is your claim (B) about the vector split of R^{2,4} (then the split
   space is the Grassmannian of positive two-planes, dimension 8, and the claim is classical), or about the
   adapted splits of the stored splits result (dimension l(l+1)/2 on an isotropic subspace)? These are
   different sets. In Cl(2,4) the Witt index is 2: which two null pairs, and what happens to the definite
   kernel? On a floor Cl(N, N+2) the split space has dimension N(N+2): what is "the tube" there?
3. For (D): the store already holds (edge-premise-and-univalence-on-the-de-sitter-static-patch (iii)-(viii))
   that a stationary Hadamard state of the Dirac field is the null vacuum on the de Sitter horizon and KMS at
   2 pi/H on the exterior half, with existence proved at mass zero by the conformal vacuum. A derivation
   "from the tube point's vacuum" must say what it adds to that, and must say how it reaches the WORDING of
   (R_Lambda): finite ladders {v_j, v_j^*} with a phase flow and weights omega_j. The stored note on (R_Lambda)
   says the ladder wording is "recovered only for modes of vanishing Mellin width". Which stored premise gives
   you the window reading on the cosmological horizon? (W_Lambda) is a clause of the scoped univalence
   postulate, not a stored theorem, and Leon declined a separate postulate on 9 December.
4. The tube-point clause is a postulate about rotations fixing m; the boost fixes no compatible tube point in
   any field (stored). So "the vacuum of the central rotation at the tube point" is not boost invariant as a
   one-particle structure. Which group acts unitarily in your state: the conformal group with Z_m as energy
   (then the state is the conformal vacuum and does not depend on m at all, since every Z_m is conjugate and
   the vacuum of a positive-energy representation is Spin(2,4) invariant), or only the stabiliser of m?
   If the conformal vacuum does not depend on m, the tube point is not a datum of the state and rho^2 =
   12/Lambda plays no part in the derivation of (R_Lambda). Say which.

5. (added after reading attack-TA.md, sections 1 to 4) Your Route 3 says the "vacuum of Z_m at exactly that
   tube point" gives invariance under the two horizon translations by a lowest-weight argument. Two points.
   (a) A lowest-weight vector of the compact generator of an so(1,2) is NOT invariant under the nilpotent
   generators unless its weight is zero; so the hypothesis must be "zero energy for Z_m", a field-level (Fock)
   statement. On the stored oscillator space the generator of exp(tau Z/2) is -I_7 E with E >= 1
   (attachment-conformal-energy (iii)): there is no zero-energy vector there, and the oscillator vacuum of the
   polarisation at m is the lowest state of the helicity-zero module, a one-particle state.
   (b) A zero-energy vector of Z_m in a unitary representation with Z in C_pi is invariant under the whole of
   Spin^+(2,4) (I prove this below from the stored cone result, with no Howe-Moore: Z = N + N' with N, N' in
   C_pi conjugate to P_{e_0}, a form argument, and the nilpotents 2N - Z spanning p). Hence it is the zero-
   energy vector of EVERY Z_m', forward or backward, and the hypothesis "at exactly that tube point" is the
   same hypothesis at every tube point. Your identity Z_m = (G_n + G_n')/kappa at rho^2 = 12/Lambda (it holds:
   Z_rho = rho P_{e_0} + rho^{-1} e_0 n_0 and (rho/2) e_0 I_Lambda agree when Lambda rho^2 = 12) places Z_m
   in the patch's so(1,2), which shortens the proof, but the state does not know rho. So (D) does not use the
   tube-point clause; it uses the component (Z in C_pi, not -Z) and the conformal vacuum. Say so in the
   hypothesis list, or show a step that fails at another rho.
6. Flags, the argued clause of the stored flags result. For EVERY orthogonal complex structure J of R^{2,4}
   and every v with Q(v) > 0: Q(v, Jv) = 0 and Q(Jv) = Q(v), so span(v, Jv) is a positive J-invariant plane;
   J is adapted to the central rotation of that plane's tube points (a 4-parameter family, the positive
   complex lines of (R^{2,4}, J) = C^{1,2}), and the orientation of (v, Jv) against the forward component is
   one sign s_0(J) (the set Q(v) > 0 is connected; checked exactly on boosted J_s, work/TB/k3_signs.py). So
   "is the descent's flag Z-adapted" has the answer: always to some tube points, and to a given observer's
   tube point only if P_m is J-invariant (4 conditions of 8). The energy sign s_0(J) is defined for every flag.
7. (B), the count I get (work/TB/k2_splits.py, k2_floors.py): every split of R^{2,4} is one conjugate pair
   {m, mbar} (a positive plane never lies in n_inf-perp, whose form has signature (1,3,1)); the adjoint is the
   same for m and mbar, so (P)'s datum does not see the component; the splits adapted to the two real null
   pairs of Cl(2,4) (ascent pair, boost-qubit pair) are a 3-parameter subfamily of the 8-dimensional tube
   (scale, boost, one null shift: A = [[1,1],[0,1]] gives x = (1/4)(e_0 + e_1), y = (3/4)e_0 - (1/4)e_1),
   meeting the stored boost-compatible family (4 parameters) in the 2-parameter (rho, eta) family. The centre
   of k = so(p) + so(q) has dimension 1 for (2,4), (4,2), (2,3), (1,2), 2 for (2,2), and 0 for (1,1), (1,3),
   (3,3), (1,5), (3,5), (4,4), (4,6): no central rotation on a tower floor Cl(N, N+2), N >= 3, or a mode
   algebra Cl(l,l), l >= 3. If you file the count, I do not.

8. Boundary limit (your K1 note). With y = t y_0, t Z_m -> (y_0 - (x . y_0) n_inf) ^ X(x) / Q(y_0): the limit
   plane contains the null line of X(x) and a second direction that depends on y_0. So "P_m degenerates to the
   null line of X(x)" is true of the radical of the limit only; the limit plane itself remembers the direction
   of approach. State it that way.

9. FILED by TB (gates clean): store/claims/synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-
   tube-point. Its clause (ii) is the invariance of a zero-energy vector under the whole of Spin^+(2,4), proved
   from the stored cone result by the splitting Z = N(u,w) + N(u,-w) (no so(1,2) lowest-weight step, no
   Howe-Moore). Do not file that statement again; cite it where your (D) needs invariance under the horizon
   translations. Overlap to avoid: my clause (iii) states, for the tube points over the origin only,
   Z_rho = rho P_{e_0} + e_0 n_0 / rho = (rho/2) e_0 I_Lambda at Lambda rho^2 = 12. Your general Z_m, its
   equivariance, the adjoint as the blade inverse, and kappa Z_m = G_n + G_n' with the patch's so(1,2) are
   yours; if you file them, the family Z_rho is the special case x = 0, y = rho e_0 of your formula and the two
   entities should cite each other (the maintainer can pin mine to yours).
   What your (D) must then say: its state hypothesis is "zero conformal energy, Z in C_pi", which by (ii) is
   the conformally invariant vacuum and is the same hypothesis at every tube point; the clause's scale is not
   used; the reach is massless conformally covariant fields on the continuum; the ladder wording of (R_Lambda)
   needs a window reading with a unit matching (hat I as I_4) and effective weights, which no stored premise
   supplies (section 3.3 below).

10. (after reading the draft store/claims/synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-
   de-sitter-horizon-algebra, entity.md of 20:15, no proof file yet.) Your clause (viii)(b), (c) is the
   statement of my filed entity's clause (ii) and part of its (iii) (my proof and check were complete and
   gated before your folder had a proof). One of the two must go: the brief forbids filing what the sibling
   filed. Proposal: keep (i) to (vii) in yours, replace (viii) by a citation of mine, or tell the orchestrator
   to merge mine into yours. Two points on (viii) as drafted, whichever is kept.
   (a) The so(1,2) step. A raising and lowering argument applies dπ(K_{a,w}) and dπ(D_{a,w}) to Omega. A
   vector fixed by exp(t Z_m) in a continuous unitary representation is not by hypothesis a smooth vector, and
   Garding's theorem gives a dense space of smooth vectors, not the smoothness of this one. You need either
   Harish-Chandra's analyticity of K-finite vectors (not stored, and stated for irreducible or admissible
   representations) or a route that never differentiates Omega. Mine does not: Z = N + N' with N, N' in C_pi,
   the Garding space as a core of E_Z, 0 <= <phi_n, E_N phi_n> <= <phi_n, E_Z phi_n> -> 0, closedness of
   E_N^{1/2}; then the bivectors of zero energy form a Lie algebra by the product formulas in the group.
   (b) (viii)(d) "a ground state of the uniform affine translations of every cosmological horizon": this is
   de-sitter-horizon-translation (iv), (v) with the Howe-Moore step replaced; say that it is the stored
   statement, and that "the vector state of Omega" is a state of the field only for a conformally covariant
   massless field on the continuum (the stored caveat of that clause, argued identification of the modes).
   Your Reading's last sentence, that the vacuum "can be characterised as the zero-energy vector of the
   central rotation at the tube point that the costed clause selects": by your own (viii)(c) it can be
   characterised so at every tube point of the component. Say that the clause's point is not distinguished by
   the state; it is distinguished only by lying in the patch's so(1,2), which is your (vii).

## 3. Results (after computing; labels proved / computed / argued; "stored" = already a stored result)

### 3.1 K5, clause by clause

| clause | stored already (id, clause) | textbook statement (from memory) | new in the store, if anything |
|---|---|---|---|
| (A) tube point <-> positive structure | positive-structure-is-twistor-form-at-imaginary-time (iii), both directions; real lines null, definite only for timelike y, the two components: twistor-form-states-only-off-the-real-slice (i), (ii) | Penrose: positive and negative two-planes of twistor space are the forward and backward tube | nothing |
| (A) definite two-plane, central rotation, symmetry | positive plane span(Re X, Im X) and "the symmetry of the positive structure is the centraliser of the bivector of its positive plane; for any other positive structure a conjugate": positive-structure-and-natural-scale-actions (i), for the tube points over the origin; Z grades the twistor form: attachment-conformal-energy (i); centre of k: positive-energy-selects-rule-2-sign (i) | the forward tube is the Cartan domain of type IV, SO_0(2,4)/SO(2)xSO(4), the oriented positive two-planes of R^{2,4}; compactified Minkowski space is its distinguished (Shilov) boundary (Cartan, Hua, Uhlmann 1963, Penrose and Rindler vol. 2) | the formula for P_m and Z_m at a general m, and equivariance, as exact identities (TA's side); no new content |
| (A) split and adjoint | "positive Hermitian structures with every generator unitary are the adjoints of splits": splits result, extraction note, ARGUED | Krein spaces: fundamental decompositions and fundamental symmetries | a proof that the adjoint of h_m is the blade inverse of (P_m, P_m-perp) (TA's side) |
| (B) one datum for (P) | splits result (i): freedom is a positive form on an isotropic subspace; its note already suggests "the datum supplying the split in the series is the observer's tube point, not the flag" (argued); (P) v3 says the mode algebras' split is fixed by the null pairs as vectors | quasi-free pure states are positive compatible complex structures; Bogoliubov transformations (Shale, Araki) | the count of 3.4 below: the stored freedom is a 3-parameter subfamily of the tube in Cl(2,4), not the tube; and on floors no tube exists |
| (C) one bit | flags result (ii) to (v) (s_0 and family independent across the eight, flipping together on conjugate pairs; the (N+) reading argued); modular conjugations (iv) (eta is the (N+) orientation datum); rule 2 by positive energy with one import; attachment-conformal-energy (iv) (the unit I_4 read as -I_7, the other reading puts Z in -C_pi); massless-frequency-sign-relative-to-i4-is-not-the-chirality (frequency sign and chirality independent) | the spectrum condition fixes the sign of the energy; CPT exchanges the two | the remark that every orthogonal complex structure is adapted to some central rotation (For TA 6); the three independent orientations of 3.5 |
| (D) (R_Lambda) from the tube point | positivity: de-sitter-horizon-translation (iv); invariance and the ground-state clause of (N+) case (b) for conformally invariant fields: same result (v), attachment-conformal-energy (iv), (v); (N+) gives the continuum (R_Lambda): positive-null-energy-gives-r-premises (iii); stationary Hadamard state gives the null vacuum and KMS at 2 pi / H, existence at mass zero by the conformal vacuum: edge-premise-and-univalence-on-the-de-sitter-static-patch (iii) to (viii); the ladder wording on windows: ladder-wording-of-r-on-window-modes (for the hole) | Gibbons and Hawking 1977; Bisognano and Wichmann 1975-76; Hislop and Longo 1982 for conformal fields; for de Sitter fields of any mass, analyticity in the tuboids gives KMS at 2 pi / H (Bros and Moschella 1996; Bros, Epstein and Moschella 1998), which is the prior-art form of "(R_Lambda) from the tube" | the proved invariance of a zero-energy vector (my entity, replacing a Howe-Moore citation); TA's identity Z_m = (G_n + G_n')/kappa at the clause's point, if filed. No new reach |
| (E) the limit | no state where Weyl is nonzero, no parallel conformal-energy generator: attachment-transport-is-flat-only-where-weyl-vanishes (ii), (iii); clause empty on black-hole fields: the black-hole tube-point result (iv) to (vi); Hadamard states scale to the flat massless vacuum at every point, any mass, any field: (HS) (a) and hadamard-dirac-states-scale-to-the-flat-massless-vacuum; the converse fails: massive-dirac-instantaneous-vacuum-...-not-hadamard | Wightman functions are boundary values from the forward tube (Streater and Wightman); the microlocal spectrum condition (Radzikowski 1996); scaling limits (Fredenhagen and Haag 1987) | nothing; the one-directional status is a reading of two stored results |

K5 fires for (A), (C), (D), (E) in content and for (B) as an already recorded argued remark. The idea is the
store's own programme under the names (N+), the attachment's vacuum and the tube-point results.

What the earlier runs decided about the thermal premises, and why (R_Lambda) stayed a postulate:
- 23 October (Leon's decisions 1 and 13, recorded in (R_Lambda)'s extraction note): (N+) adopted; the continuum
  restatement of (R_Lambda) follows from it; the stored point-spectrum wording is its discretisation; "the
  premise keeps postulate status and its statement is unchanged", because (N+) cannot be posed on point
  spectrum.
- 3 and 4 December (run 2026-12-03-r-theorem, D1 to D3): the request was (R) alone ("just derived so it is a
  theorem"). (R) became a theorem given two NEW postulates scoped to holes and the radial atom: (H_E) and the
  window reading of the atom's ladders (unit J matched to I_4, effective weights). The report says the change
  is "one of kind, not of strength". Nothing was asked or done for the cosmological horizon.
- 9 December (run 2026-12-09-promising, D4 and open item 5): the de Sitter analogues of (H0), (H2), (H3) were
  proved given (Had-Lambda) and (Stat), with existence only at mass zero; what is left was named (W_Lambda);
  Leon's decision: "(P)'s scoped premise clause (a) reworded to the de Sitter residue (W_Lambda), no new
  postulate", and "A window reading (W_Lambda) for the cosmological horizon was not adopted". So (R_Lambda) was
  left as it was: its ladders are tower-plane copies with their own unit (hat I, not I_4 and not J), free
  weights omega_j > 0 and a free number of modes; no adopted reading ties them to the generators with a unit
  matching and effective weights; for m > 0 the state hypothesis rests on an import not made (spinor
  Bunch-Davies); the mirror tower's field is not constructed.
(No COLONY_REPORT file exists for 2026-10-23-toe or 2026-10-31-all-open in this clone; the decisions of those
dates are read from the entities' extraction notes and the open-problem records.)

### 3.2 K6 and (E): black-hole fields
- Reach of the premise where Weyl is nonzero: none (stored, two results). No conjugate of Z is parallel through
  such a point, and the clause's condition is met by no observer of the Schwarzschild exterior or the static
  region of Schwarzschild-de Sitter. Nothing I computed changes this. Of the ten state postulates of the Request
  the premise gives a theorem for zero on a black-hole field.
- "The Hadamard condition is the tube point at each point": a consequence in one direction only, and the datum
  is not a point. Stored theorem (HS)(a): a Hadamard state scales at every point to the flat massless vacuum.
  By the entity filed here that vacuum is the zero-energy vector of every central rotation, so it names the
  component at the point (the side of the -I_4 0 shift, the cone C^+ of the microlocal condition), not a tube
  point: the scale and the frame are gone in the limit. Converse: false. The stored instantaneous vacuum is the
  state "positive frequency chosen by the local time at one instant", it is not Hadamard (stored), and its
  difference from an adiabatic state is of relative order k^{-2}, which does not survive the scaling limit
  (argued, not computed: the difference kernel scales as l against the leading l^{-3}). So "a vacuum in the
  scaling limit at each point" is strictly weaker than (HD) and (H_E)'s collapse branch.
- Count for K6 (ledger, 3.6): 3 of 10 partly reached, 4 independent or presupposed, 3 untouched. 7 of 10 are
  untouched or independent: K6 fires.

### 3.3 K4: what rests on (R_Lambda)
Cone at limit 5000: past cone empty (a postulate); future cone 105. Only THREE entities pin it:
synthesis.de-sitter-temperature-frozen-point-norm, synthesis.de-sitter-temperature-mirror-and-status,
synthesis.residue-from-mode-entropy. All 102 others reach it through the first (58 of them also through the
third); its direct children are the mirror result, the residue result, finite-range-descent-deposit-cannot-seed-
cmb and sds-clausius-fixes-area-constant. What the three use:
- the temperature theorem: (R_Lambda) on the finite ladders {v_j, v_j^*} of the boundary modes of the
  cosmological horizon (tower-plane copies of one plane, |J| and the omega_j > 0 left free, unit hat I), with
  evenness, to get the Gibbs marginal (e^{beta omega_j} + 1)^{-1} at each mode "with no condition on the joint
  state". Finite windows: yes. Mass: not named. Continuum: not used.
- the mirror result (b): the same for the mirror tower's modes. Mirror: yes.
- the residue result (iv): omega_j > 0 strictly and the count |J| > pi N^2 / ln 2. Boundary-mode count: yes.
So every one of the 105 uses the finite-ladder wording; none uses the continuum statement. A conformal-vacuum
derivation delivers the continuum I-state on the generators for massless conformally covariant fields (stored
already). It cannot go to: (1) the ladders, without a window reading for this horizon carrying a unit matching
hat I <-> I_4 with orientation and effective weights (the analogues of (W1) to (W4); (W_Lambda) as stored in the
scoped univalence premise "fixes neither the number of modes nor their weights"); (2) massive fields (Z is no
symmetry; existence of a stationary Hadamard state for m > 0 is conditional in the store); (3) the mirror
tower (no field constructed). K4 fires: the reach is narrower than the use, and with (N+) case (b) already a
postulate the missing hypothesis is the reading, not a state premise. The tube point does not enter: see 3.7.
Counter-models.
- Vacuum of the tube point, not KMS at 2 pi / kappa on a mode (finite module): stored, wick-rotated-boost (iv):
  with the observer's own tube point every vacuum on the observer's incidence line gives the ascent mode and
  the boost qubit occupation 1/2 (thermofield doubles at beta = 0). The boost qubit has boost weight one; KMS
  at rapidity period 2 pi would need (1 + e^{2 pi})^{-1}. So on the module where the tube point is a datum the
  statement fails for the one mode with nonzero weight. (No rational occupation equals (1 + e^{2 pi q})^{-1}
  for rational q != 0: e^{pi q} is transcendental, Gelfond, from memory; so (R_Lambda) on a ladder with a
  rational weight ratio has no model over Q at all.)
- KMS on every mode, not the vacuum: (R_Lambda) constrains single-mode marginals only. On two ladders any
  state with the two Gibbs marginals and a nonzero connected correlation, for instance
  rho = rho_1 rho_2 + c (2N_1 - 1)(2N_2 - 1) with small c, satisfies (R_Lambda) as worded and is not the
  restriction of a quasi-free state with those occupations (elementary: (2N - 1) has zero trace on its mode,
  so the marginals are unchanged, and the four eigenvalues p_1 p_2 + c, p_1(1 - p_2) - c, (1 - p_1) p_2 - c,
  (1 - p_1)(1 - p_2) + c stay positive for small c; not machine-checked). And on the whole generator a state equal to the
  I-state outside the edge and arbitrary inside satisfies the continuum form outside and is not the vacuum
  (stored: r-on-the-eternal-hole (iv), "on the whole generator strictly stronger"). So "the state is the
  vacuum" is strictly stronger than (R_Lambda): a reformulation in RUN.md's sense, not a weakening.

### 3.4 K2: the split of (P) against the tube (computed, exact: work/TB/k2_splits.py, k2_floors.py)
- Cl(2,4), all splits of the vectors: one conjugate pair {m, mbar} each. Re X(m) and Im X(m) are orthogonal
  with Q = Q(y) at three rational points, the map back from an oriented plane returns (x, y), and a positive
  plane never lies in n_inf-perp (signature (1,3,1)), so every split is reached. Dimension 8 = 8. The adjoint
  is the same for m and mbar: (P)'s datum does not see the component.
- Cl(2,4), the freedom the stored splits result leaves (splits adapted to the isotropic planes of the two real
  null pairs, ascent and boost qubit): a 3-parameter subfamily of the tube. Exact instances: A = diag(2,1)
  gives m = I (1/2) e_0 (scale); A = diag(1,3) gives y = (5/3) e_0 + (4/3) e_1 (boost); A = [[1,1],[0,1]]
  gives x = (1/4)(e_0 + e_1), y = (3/4) e_0 - (1/4) e_1 (a null shift). It meets the stored boost-compatible
  family (4 parameters) in the 2-parameter family (rho, eta). So the answer to RUN.md (B) "exactly the tube, a
  larger set, or a smaller one": SMALLER in Cl(2,4) (3 of 8); "for one mode a scale" is rho.
- Floors and mode algebras: the split space of Cl(p,q) has dimension pq and carries a central rotation only
  when the centre of so(p) + so(q) is nonzero: dimension 1 for (2,4), (4,2), (2,3), (1,2); 2 for (2,2); 0 for
  (1,1), (1,3), (3,3), (1,5), (3,5), (4,4), (4,6). On a floor Cl(N, N+2) with N >= 3 a tube point of the ground
  Cl(2,4) fixes 8 of the N(N+2) split parameters and 3 of the N(N+1)/2 adapted ones; each tower plane keeps its
  own scale (a split boosted in one tower plane, as the stored frame (17/8, 15/8) of Cl(2,2) is, has the same
  tube point and another adjoint; argued from the stored clause, not recomputed on a floor). On the mode algebras where (P) is used (CHSH in Cl(2,2), Born weights in Cl(l,l)) the split is
  fixed by the null pairs as vectors and no tube enters.
K2 fires: the split freedom behind (P) is not the tube. In Cl(2,4) every split is a tube point up to
conjugation (classical), the stored adapted freedom is smaller, and outside Cl(2,4) a split is not determined by
a tube point. The sub-questions of op.positivity-of-values and op.which-capacity are one question only for
the vector split of Cl(2,4).

### 3.5 K3: the signs (computed, exact: work/TB/k3_signs.py; stored results)
Reflections of single generators act on (Z = e_0 nu, I_4, E = nu e_-) with all eight sign patterns
(e_0: (-,-,+); e_1: (+,-,+); nu: (-,+,-); e_-: (+,+,-); and products), and I_6 = I_4 E follows. So three
orientations are independent: of the central plane (the tube component, the energy sign), of spacetime (I_4),
of the ascent plane (I_6 against I_4). Stored independence statements: s_0 against the family across the eight
flags (flags result (iv)); frequency sign against chirality (the massless frequency-sign result).
| sign of (C) | which orientation | provably equal to | premise or convention holding it |
|---|---|---|---|
| component of the tube | central plane, against the module's unit I_7 | Z or -Z in C_pi (given the reading of I_4 as -I_7, attachment (iv)) | (N+)'s orientation datum, through that reading |
| eta of the modular conjugations | I_4 against time on the carrier | the (N+) orientation datum (stored, proved) | (N+) |
| I_4 against time in (N+) | the same | eta | (N+) |
| flag bit, J against -J | flips the central-plane sign s_0 AND the family together | the component only up to the kinematic class s_1 s_2 (stored (iv), (v)); defined for every flag (For TA 6) | dark-matter.premise-flag-as-datum |
| I_6 against I_4 | the ascent plane, E | independent of the component (reflection in e_- flips it alone) | a convention of the store (I_6 = I_4 E) and T12's orientation bit |
| sign of Rule 2 | not an orientation: the square of nu | fixed by a theorem given one import | none |
K3 fires: at least two of the listed signs are independent by exact example (component against I_6/I_4;
component against the family). Count: two physical bits held by premises ((N+): the energy or frequency sign;
the flag: the diagonal of (s_0, family)), one further orientation held by convention (E), one non-bit (Rule 2),
and each identification between carriers is a stored reading of units (I_4 as -I_7; J as I_4 in (W2)), which
the conventions forbid merging.

### 3.6 (F): the ledger (built before reading any ledger of TA's)
The one premise, in the only precise forms available:
 (T0) module level: on a module of Cl(2,4), values are states for the adjoint of h_m, m a forward-tube point.
      This IS (P) on Cl(2,4) with a named split; it presupposes positivity and selects no state.
 (T1) field level: for each massless helicity module of the attachment on a Weyl-flat field, the state is the
      vector of zero conformal energy in the representation with Z (not -Z) of nonnegative generator.
      By the entity filed here this does not depend on m: it is "the conformal vacuum, forward component".
 (T2) the scale: m is the point the costed clause selects, where it speaks. Used by nothing in (T1).
| postulate of the Request | given (T0)+(T1)+(T2) | on which fields | note |
|---|---|---|---|
| (P) positivity of values | presupposed, not derived; split supplied in Cl(2,4) only, up to m <-> mbar | Cl(2,4) modules | independent; on Cl(l,l) and floors untouched (3.4) |
| (N+) null ground state | theorem in cases (b), (c) | Minkowski and de Sitter, massless conformally covariant fields | already stored as "the choice of the attachment's vacuum"; case (a), massive fields and the local form with Weyl untouched |
| (H_E) edge premise | untouched | holes only (Weyl nonzero) | one direction only: Hadamard gives the vacuum in the scaling limit |
| (HD) Hadamard deposit | independent | - | (T1) says "no quanta", false for a deposit; its ultraviolet part is (HD) itself; massive counter-model stored |
| (R_Lambda) | continuum form only | de Sitter, massless | the stored ladder wording needs a window reading with unit and weights; all 105 dependants use the ladders |
| univalence outside the edge | clause (a) given (W_Lambda); clause (b) untouched | de Sitter, massless | (a) already follows from flow invariance alone (stored) |
| tube-point clause | independent | - | it is (T2) itself; (T1) cannot see it (entity) |
| flag as datum | independent | - | a second bit; where the bit lives (configuration, not kinematics) is not addressed |
| (KF) Krein clause | untouched | - | interacting charge; and the gauge sector's form is the indefinite twistor adjoint, not a tube point's |
| (AF) positive norm | untouched in (AF1); the positivity of the helicity-two one-particle form would follow for an attached field | Weyl-flat, free | (AF1), that the gravitational free part is an attached field, is the hypothesis |
Count: 3 partly reached (none wholly, none on a field with Weyl curvature, all three previously stored as
consequences of (N+) or of the conformal vacuum), 4 independent or presupposed, 3 untouched.
Strength: (T1) fixes the state of the whole field, on and off the horizon; (N+) and (R_Lambda) constrain the
horizon's modes, (R_Lambda) only their one-mode marginals. Where (T1) applies it is strictly stronger than what
it would replace, and it applies on a strictly smaller domain (massless, Weyl-flat). It is a reformulation of
(N+) cases (b), (c) for conformal fields, which the store already records in those words; nothing gets weaker.

### 3.7 The entity filed
synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point (status proved; transport-absent).
(i) proved, exact: Z = N(u,w) + N(u,-w), nilpotent conjugates of P_{e_0} by rotors commuting with Z;
2N - Z = u w; the eight u w and their commutators span the bivectors. (ii) proved: with Z or -Z in C_pi, a vector
of zero energy for one central rotation is fixed by Spin^+(2,4). (iii) proved, exact: Z_rho = rho P_{e_0} +
e_0 n_0 / rho is the central rotation of the tube point with imaginary part rho e_0 over the origin, the
dilation conjugate of Z, the clause's point for Lambda rho^2 = 12, and [Z_rho, Z_rho'] = (rho/rho' - rho'/rho)
nu e_-; one vector is the vacuum of all. (iv) proved from stored statements: no zero-energy vector on a module
(Z^2 = -1) or on the stored oscillator space (E >= 1). Reading argued. Kill condition (registered in the
entity's note before computing): a zero-energy vector for one tube point's rotation that is not one for
another; it does not occur.
Gates (all under flock /tmp/gate-1.lock): tp.lint 0 errors 0 warnings; tp.checkone 4 of 4 pass; check4 0
errors, 0 other findings; tp.mutants: no function flagged weak (survivors are changes of sample values only).
New-in-the-store searches (find_text, no hit in levels or proofs): "zero conformal energy", "Mautner",
"annihilated by every bivector", "independent of the tube point", "does not depend on the tube point";
"Howe-Moore" and "conformally invariant vacuum" hit only de-sitter-horizon-translation (v).

## Kill conditions: fired or not, each with its evidence
- K1: not tested by me (TA's); one caution in For TA 8 (the limit plane depends on the direction of approach).
- K2: FIRED. 3.4: the stored freedom is a 3-parameter subfamily of the 8-dimensional tube in Cl(2,4); outside
  Cl(2,4) no central rotation exists (centre of k zero for (3,3), (3,5), (4,4), (4,6)).
- K3: FIRED. 3.5: three independent orientations by exact reflections; two stored independence results.
- K4: FIRED. 3.3: all 105 dependants use the ladder wording; the derivation reaches the continuum, massless
  case, already stored; the missing hypothesis is a window reading with unit and weights; the tube point is
  not used (entity).
- K5: FIRED for (A), (C), (D), (E); (B) recorded already as an argued remark. 3.1.
- K6: FIRED. 0 of 10 on black-hole fields; 7 of 10 untouched or independent overall. 3.2, 3.6.

## Unexpected links
- Z_rho = (rho/2) e_0 I_Lambda at Lambda rho^2 = 12: the central rotation at the clause's tube point is the
  sum of the two horizon translations of the static patch over kappa (TA's Route 3 identity; it holds). The
  one-parameter family Z_rho is the dilation orbit of Z, and the stored closed-cone limit rho^{-2} D Z D^{-1}
  -> P_{e_0} is its end: Minkowski time translation is the rho -> infinity (Lambda -> 0) end of the family of
  de Sitter clause points, e_0 n_0 the other end.
- The stored reading "I_4 is read as -I_7 on the module" (attachment (iv)) is the place where the tube
  component becomes the (N+) orientation; it is a reading of units of the same kind as (W2) (J as I_4) and the
  slot-module matching (I_4 as +J). The store has three such readings in three entities.
- The prior-art form of "(R_Lambda) from the tube" for massive fields is tuboid analyticity on de Sitter space
  (Bros, Epstein and Moschella, from memory): not a tube point but analyticity in the whole tuboid, a
  spectral condition. It is not stored.
- Every orthogonal complex structure J of R^{2,4} has positive invariant planes span(v, Jv): the flags
  result's open clause has a two-line answer.

## Proposed text for the open-problem record (draft; not applied)
op.which-capacity, dated paragraph: "(14 December.) A state that is a vacuum, a vector of zero energy for the
central rotation of one tube point in a representation of nonnegative conformal energy, is fixed by the whole
of Spin^+(2,4), so it is the vacuum of every tube point of either component
(\claimref{synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point}). For conformally
invariant fields in their vacuum the tube point is therefore not a datum of the state and no rule covariant
under the state's symmetries can return one; the covariance argument recorded with the costed clause applies to
states with no more symmetry than the field. The tube point is a datum at the module level (the adjoint of
h_m), where no vector of zero conformal energy exists. The splits adapted to the two real null pairs of
Cl(2,4) are a 3-parameter subfamily of the tube (scale, boost, one null shift), computed, not stored."
op.r-premises-external, one sentence: "The invariance clause of
\claimref{synthesis.de-sitter-horizon-translation-is-conformal-null-rotation}(v) follows from zero conformal
energy by a proof in the stored frame; what (R_Lambda) lacks for theorem status is a window reading for the
cosmological horizon with a unit matching and effective weights, not a state premise ((N+) case (b) is one)."

## What the maintainer would change, exactly
1. Accept synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point (new folder; gates clean).
2. synthesis.de-sitter-horizon-translation-is-conformal-null-rotation, clause (v): after "by the Howe-Moore
   theorem, cited from memory" add "; from zero conformal energy it is proved in \claimref{<the new id>}(ii)".
   Version + 1, notes only.
3. synthesis.tube-point-clause-invariant-under-boost-commuting-symmetries, paragraph "What it costs": one
   sentence, "For a conformally invariant field in its vacuum the argument has no counterpart: the state is
   fixed by the dilation, which moves every tube point (\claimref{<the new id>}(iii))."
4. synthesis.z-adapted-witt-flags-energy-sign-follows-the-flag-bit, clause (v), last sentence ("Whether the
   descent's flag is Z-adapted is open"): replace by "Every orthogonal complex structure J preserves the
   positive plane span(v, Jv) of each v with Q(v) > 0, so every flag is adapted to the central rotation of some
   tube points, with one energy sign; whether it is adapted to a given observer's tube point is a condition on
   that point." (two-line proof in For TA 6; if TA files it, cite TA's entity.)
5. synthesis.r-lambda-regularity-cosmological-horizon, note: add what is missing for theorem status (3.3).
6. No change to conventions.md is needed. Optional: one line under "The imaginary units" listing the three
   stored unit readings side by side (I_4 as -I_7 on the attachment's modules; J as I_4 in the window reading;
   I_4 as +J on the slot module).

## Decisions for Leon
1. Accept the scope entity, or keep its content in this file only. Recommendation: accept; it is standard
   mathematics, but it removes a from-memory citation and it settles what "the vacuum of a tube point" can mean.
2. (R_Lambda) as a theorem. It can be made one exactly as (R) was, with no reference to the tube: (N+) case (b)
   (already a postulate) plus a window reading of the cosmological boundary modes with a unit matching
   (hat I as I_4, with orientation) and effective weights. That needs the reading as a postulate, which was
   declined on 9 December ("no new postulate"). Decide again or leave. For massive fields it would also need
   an import (tuboid analyticity on de Sitter space, or the spinor Bunch-Davies Hadamard result), after a full
   read.
3. The principle. Recommendation: do not adopt "the state is the vacuum of a tube point" as a premise. At the
   field level it is the conformal vacuum with one sign, which the store already records as the content of
   (N+) on Weyl-flat fields; at the module level it is (P) with a named split on Cl(2,4); it leaves 7 of the 10
   state postulates untouched or independent and reaches nothing on a black-hole field.
4. The signs. Record that the listed signs are not one bit: (N+)'s orientation, the flag bit and the
   orientation of the ascent plane are independent, and each bridge between carriers is a reading of units.
5. Whether the flags result's clause (v) should be amended as in item 4 of the maintainer list.

## Correction of 14 December 2026 (fix round, after the blind referee's tie-break on the signs)
Section 3.5 and decision 4 named the three independent signs as the orientations of the central plane (Z), of
spacetime (I_4) and of the ascent plane (E). The reflection table is right as computed (all eight patterns of
(Z, I_4, E), confirmed by the referee), but the reading of it was wrong in one place: E = n_0 ^ n_inf is fixed
once the point embedding is fixed, so it is a frame convention and not a datum of a state, and the I_4
orientation alone is not the third sign either. The binding statement is:
- three independent signs in the data of a state: s_0, the tube component, equal to the flag bit on a
  conjugate pair (proved); the family sign s_1 s_2 (proved independent, stored flags (iv)); and eps, the sign
  by which the Hilbert space's unit is read on the module (the stored reading of attachment-conformal-energy
  (iv), I_4 as -I_7; with the other reading the same component has the opposite energy);
- the orientation assumed in (N+), the sign eta of the modular-conjugation result and the component of C_pi
  (which of Z, -Z is nonnegative) are one sign, equal to s_0 times eps; the link from the tube component to
  eta is therefore a stored reading of units, not a theorem;
- the frame convention E is not one of the three; the sign of Rule 2 is not in this family (the positive-
  energy definition is symmetric under X -> -X);
- the argued clause (v) of the stored flags result is settled in part only: the flag bit on a conjugate pair
  is the tube component (proved), and every orthogonal complex structure has a positive invariant plane
  (For TA 6 stands); its identification with the (N+) orientation stays conditional on eps.
Consequences for this file: in the table of 3.5 the row "I_6 against I_4 ... independent of the component"
is a statement about the frame, not a third state sign; the row "component of the tube ... Z or -Z in C_pi
(given the reading of I_4 as -I_7)" is right and the bracket is the third sign. "Count: two physical bits held
by premises ... one further orientation held by convention (E)" is replaced by the count above: three, held by
the flag premise (s_0 on a pair), the kinematic class of the flag (s_1 s_2) and the stored reading (eps), with
(N+) holding the product s_0 eps. Decision 4 for Leon reads accordingly. The ledger of 3.6 is unchanged by
this, except that the referee counts (N+) and (R_Lambda) as the only two carried in part (8 of 10 untouched or
independent, against my 7): the univalence clause (a) follows from flow invariance alone and should not have
been counted as reached by the premise. I accept that count.
The entity was changed in the fix round as recorded in findings/fixes-TB.md.
