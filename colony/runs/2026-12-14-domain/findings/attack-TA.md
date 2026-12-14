# Attack TA (constructive), run 2026-12-14-domain

Status of this file: written before any computation (sections 1 to 4), then kept current (sections 5 on).

## 1. What was read (before planning)
BRIEF.md, POLICIES.md, RUN.md (all), conventions.md ("The model", "Notation", "The imaginary units",
"Gravity: Gauge Theory Gravity"). Stored entities read at the formal level (entity.md), in the order of
RUN.md: positive-structure-is-twistor-form-at-imaginary-time (v5), twistor-form-states-only-off-the-real-slice
(v2), wick-rotated-boost-selects-observer-tube-point (v2), de-sitter-field-fixes-the-observer-tube-point (v6,
in full), tube-point-clause-invariant-under-boost-commuting-symmetries (v3, postulate),
tube-point-clause-on-black-hole-fields-... (v1), attachment-conformal-energy-is-generated-by-z (v5),
positive-conformal-energy-gives-positive-null-translations (v7), positive-energy-selects-rule-2-sign (v4),
imported-invariant-cone-classification (v1), de-sitter-horizon-translation-is-conformal-null-rotation (v4),
z-adapted-witt-flags-energy-sign-follows-the-flag-bit (v1), geometric-modular-conjugations-on-a-generator-...
(v5), splits-adapted-to-the-null-pairs-... (v1), clifford-conjugation-is-the-twistor-adjoint-... (v3),
incidence-vacua-thermofield-real-capacity (v6); one-liners of positive-structure-and-natural-scale-actions-...,
attachment-transport-is-flat-only-where-weyl-vanishes, phase-flow-is-time-..., de-sitter-static-boost-frozen-
point, euclidean-section-period; premises (P) v3, (N+) v12, (R_Lambda) v5, (H_E) v4, (HD) v5, the flag as
datum v4, the window reading v1; (R) v6 (now proved given (H_E) and the window reading) and
r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge (v2).

## 2. What the store already holds, clause by clause (K5 applied before planning)
(A) tube point <-> positive structure h_m: STORED, proved, both directions
    (positive-structure-is-twistor-form (iii): every positive Hermitian form with h^{-1} Sigma an involution is
    h_m for exactly one forward-tube m). Real points null, definite lines only for timelike y: STORED
    (twistor-form-states-only-off-the-real-slice (i), (ii)). At the base point only: the grading by
    J = I_7 e_1 e_+ (same theorem (i), (ii)); Z = e_0 nu grades the twistor form into the Hilbert form
    (attachment-conformal-energy (i)); the centraliser u(1) + so(4) of Z is the symmetry of the positive
    structure (positive-structure-and-natural-scale-actions). NOT found so far (to be confirmed by searches
    before any claim): the definite oriented two-plane P_m of R^{2,4} at a general tube point, a formula for the
    central rotation Z_m at a general tube point, the adjoint of h_m as the blade inverse of the split
    (P_m, P_m-perp), and the boundary limit of P_m and Z_m. The classical statement (the future tube is the
    Cartan domain of type IV, SO(2,4)/S(O(2) x O(4)), the oriented positive two-planes of R^{2,4}, with
    compactified Minkowski space as Shilov boundary) is prior art, cited from memory (Cartan; Hua; Penrose and
    Rindler vol. 2; Uhlmann 1963 for the tube), never a premise.
(B) The splits result is stated for Cl_k(l,l), not for Cl(2,4); (P) v3 says "for other indefinite signatures
    the premise does not say which stored datum supplies the split". Nothing stored relates the split of (P)
    to a tube point (to be confirmed by search).
(C) Stored: s_0 and the family independent across the eight Z-adapted flags, flipping together on conjugate
    pairs (flags result (iv), proved); the (N+) reading argued ((v)). eta = orientation of I_4 relative to
    time, the datum (N+) assumes (geometric-modular-conjugations (iv), stored as the same datum). Rule 2 sign
    fixed by positive energy (stored, with one import).
(D) Stored in pieces: Z in C_pi gives (1/2) n I_Lambda in C_pi (de-sitter-horizon-translation (iv)); with an
    invariant GNS vector, the ground-state clause of (N+) case (b) for conformally invariant fields ((v), the
    identification of the horizon's modes argued, the invariance by Howe-Moore cited from memory); the
    attachment's vacuum is that state (attachment-conformal-energy (v)); (N+) gives the continuum restatement
    of (R_Lambda) (positive-null-energy-gives-r-premises (iii), to be read); the ladder wording of (R) was
    reached on 4 December through the window reading of the atom's ladders, which is worded for the radial
    atom only. So the continuum content of (D) for conformally invariant fields is ALREADY STORED across four
    entities. What is not stored (to be confirmed): the relation of the central rotation AT THE DE SITTER TUBE
    POINT to the horizon's translations, and the assembled conditional statement for the ladder wording.

## 3. Routes
Route 1 (the run's own): equivariance from the base point. Take the stored statements at m_0 = I_7 e_0
  (h = h_{m_0}, J = I_7 Z) and carry them to every m by a rotor of Spin(2,4). Delivers (A) and (B) abstractly.
  Needs: transitivity on the tube (textbook, would have to be proved or cited from memory). Fails as a stored
  result: it gives no formula, and its only content beyond the stored (iii) is the citation.
Route 2 (from another subject: the null-vector calculus of the conformal model, T01/T06 and the de Sitter
  results). Work with the complex null vector X(m) = Re X + I_7 Im X directly: nullity gives
  Q(Re X) = Q(Im X) = Q(y) and Re X . Im X = 0, so P_m = span(Re X, Im X) and
  Z_m = Im X Re X / Q(y) are explicit; the incidence equation X(m) psi = 0 then gives Z_m psi = -I_7 psi in
  three lines, hence h_m = Sigma(., I_7 Z_m .) and, with the stored "twistor adjoint = Clifford conjugation",
  the adjoint of h_m as A -> Z_m Abar Z_m^{-1}, which is the blade inverse of the split (P_m, P_m-perp) by a
  one-line computation on vectors. Delivers (A), (B), the boundary limit (t Z_m as y = t y_0 -> 0), the bits
  (Z_{mbar} = -Z_m), and, in the de Sitter field, the position of I_Lambda relative to P_m. Needs only stored
  statements and exact algebra. Fails if a sign or a convention (n_0 . n_inf, the orientation of I_7) breaks
  one of the identities: that is K1.
Route 3 (my own, for (D)): the so(1,2) of a static patch. For the two null directions n, n' of the boost
  plane, the stored horizon generators G_n = (1/2) n I_Lambda, G_n' and the boost close into so(1,2); test
  whether the central rotation of the clause's tube point is the compact generator G_n + G_n' up to 1/kappa.
  If so, "vacuum of Z_m" at exactly that tube point gives invariance under the two horizon translations by
  the lowest-weight argument (no Howe-Moore), positivity by the boost-orbit limit inside so(1,2), then the
  stored uniqueness of the null vacuum and its Mellin symbol give the continuum form of (R_Lambda), and the
  ladder wording needs a window reading on the cosmological horizon. Delivers a conditional theorem with
  named hypotheses, and says what of the tube point is used (the scale rho^2 = 12/Lambda or only the
  component). Fails if Z_m is not in that so(1,2) at rho^2 = 12/Lambda (then the tube point plays no role in
  (D)), or if a needed link (the field's modes on the generators; massive fields) is only argued: K4.
Route 4 (considered, not chosen): the Kay-Wald route transplanted, (H_E) read on the cosmological horizon plus
  a window reading. It reaches every mass, but it does not use the tube point at all; it is the stored theorem
  of 3 December with "eternal hole" replaced by "static patch", so by K5 it is reported, not filed.

Chosen: Route 2 for (A), (B), (C), then Route 3 for (D), with Route 4 kept as the comparison for K4. Reason:
Route 2 is finite exact algebra that produces formulas the store can check, and every step can be pinned to a
stored statement; Route 1 adds only a citation; Route 3 is the only route in which the tube point of the
clause enters (D) at all, so it is the one that tests the run's idea.

## 4. Kill conditions: how each is tested (registered before computing)
K1: compute, at rational tube points m = x + I_7 y (y timelike, both components), Re X, Im X, their Gram
    matrix, Z_m^2 = -1, Z_{mbar} = -Z_m; equivariance under rational rotors (translation, boost, dilation,
    inversion-type rotor): g X(m) g^{-1} is a complex multiple of X(g.m) and g Z_m g^{-1} = Z_{g.m}; the
    limit t Z_{x + I_7 t y} at t -> 0 against the stored X(x). K1 fires if any identity fails, if the plane or
    its orientation is not preserved, or if the limit plane does not contain the null line of X(x). I also
    record whether the limit depends on the direction of approach (if it does, "the boundary point is the
    limit of P_m" is false as stated and only "the radical of the limit" is true).
K2: (a) is the blade inverse of (P_m, P_m-perp) the h_m adjoint? Test by the identity
    A -> Z_m Abar Z_m^{-1} on the six generators at several m. (b) count dimensions: all splits of R^{2,4}
    (the Grassmannian of positive two-planes), against the splits adapted to the isotropic lines of one null
    pair, to the two isotropic planes of two null pairs, and to a Witt flag (complex structure). K2 fires as
    "larger" if some split is not (P_m, P_m-perp); as "not a tube point" for the mode algebras Cl(l,l) of (P)
    that are not inside Cl(2,4). I expect: every split of R^{2,4} is one conjugate pair {m, mbar}; the freedom
    of the stored splits result is a proper subfamily; and for Cl(l,l), l > 2, a split is a point of another
    symmetric space. If so K2 does not fire for Cl(2,4) and FIRES for (P) as stored (general Cl_k(p,q)).
K3: list the signs as functions and look for two that take all four value pairs. The stored (iv) already
    gives s_0 against the family. Test which of the listed signs are s_0 under the stored identifications
    (tube component, Z against -Z in C_pi, the (N+) orientation, eta, the flag bit on a conjugate pair) and
    which are the second sign (the orientation of J on P_m-perp, the family, I_6 against I_4).
K4: write the derivation with every hypothesis; then read what the results resting on (R_Lambda) use
    (cone, limit 5000; sample the uses): the period, the occupation numbers, mass, finite ladders.
    K4 fires if a hypothesis is as strong as (R_Lambda) or the reach is narrower than the uses.
K5: before filing anything, find_text and search_claims for: "definite two-plane", "positive two-plane",
    "Grassmannian", "Lie ball", "Re X(m)", "\operatorname{Re}X", "Z_m", "central rotation" at a general point,
    "so(1,2)" with the horizon translation, "lowest weight", "Howe-Moore". Each "new in the store" claim below
    names the search.
K6: counted in the ledger of section (F); TB tests the black-hole side.

## 5. Correction to section 2 (found after planning, before filing)
Two stored results were missed in the first survey and change the K5 verdicts:
- synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state (v1):
  (H0) for the cosmological horizon is a theorem; a stationary Hadamard state of the Dirac field is the null
  vacuum on the horizon and KMS at 2 pi/H on the exterior half; at mass zero the conformal vacuum is such a
  state; what is left is the reading (W_Lambda). So the continuum content of (D) is ALREADY STORED AS PROVED
  for the massless Dirac field, not only "in pieces".
- synthesis.positive-structure-and-natural-scale-actions-... (i): the positive plane span(Re X, Im X) of the
  tube points over the origin and "the symmetry of the positive structure is the centraliser of the bivector
  of its positive plane; for any other positive structure a conjugate" are stored.
Route 4 of section 3 is therefore not a route but a stored theorem.

## 6. Results (scripts: work/TA/dom.py, dom2.py, dom3.py; all exact rationals in Cl(3,4) = Cl(2,4)_C)
Frame: e0, nu (+1); e1, e2, e3, e_- (-1); n_inf = nu + e_-, n_0 = (nu - e_-)/2; X(m) = R + I_7 S,
R = X(x) + Q(y) n_inf/2, S = y - <x,y> n_inf.

(A) The domain. Label: correspondences tube point <-> h_m STORED; classical statement TEXTBOOK (Cartan type IV
domain, future tube; from memory); the items below PROVED and new in the store (searches in the entity's note).
- Q(R) = Q(S) = Q(y), R.S = 0; every positive definite two-plane of R^{2,4} is P_m for exactly one m in the
  forward tube and its conjugate (a positive plane never lies in n_inf-perp; normalise <X, n_inf> = 1).
- Central rotation Z_m = S R / Q(y) = T_x (P_y + y^{-1} n_0) T_x^{-1}; Z_m^2 = -1; Z_mbar = -Z_m; Z at I_7 e_0
  is the stored e_0 nu; centraliser 7-dimensional; g Z_m g^{-1} = Z_{g.m} under translation, dilation, boost,
  special conformal and Cayley rotors (exact; images Q(y') = 3, 243, 3, 3888/649993, 151875/526513 for the
  sample, forward component kept).
- Z_m X(m) = -I_7 X(m), Z_m X(mbar) = +I_7 X(mbar), {X(m), X(mbar)} = 4 Q(y): Z_m is -I_7 on L(m), +I_7 on
  L(mbar); h_m = Sigma(., I_7 Z_m .), the stored J = I_7 e_1 e_+ being the base point.
- Boundary: Z_{x + I_7 t y0} = N_x(y0)/t + t P_{y0}, N_x(y0) = (y0 - <x,y0> n_inf) ^ X(x), nilpotent,
  commuting with X(x). The limit plane is span(X(x), dX_x(y0)), Gram diag(0, 1): its RADICAL is the stored
  point's null line; the plane and t Z_m depend on the direction of approach. So "P_m degenerates to the null
  line of X(x)" is true of the radical only (K1 not fired, statement sharpened; TB item 8 agrees).
(B) One datum for (P). PROVED, new in the store.
- The h_m adjoint of A in Cl(2,4) is Z_m Abar Z_m^{-1} (stored: the Sigma adjoint is Clifford conjugation),
  which is +1 on P_m and -1 on P_m-perp: the blade inverse of the split (P_m, P_m-perp), the adjoint of (P) for
  that split. The split is blind to the component (same for m and mbar); distinct forward points give
  distinct adjoints (adjoint of e0 at I_7 (5/4, 3/4, 0, 0) is (17/8) e0 + (15/8) e1: the stored boosted frame).
- All splits of R^{2,4} = the forward tube, 8 parameters. The freedom the stored splits result describes is a
  PROPER SUBFAMILY: lines of the ascent pair (v = n_0, w = n_inf/2) force x = 0 and leave the scale
  c = Q(y) = rho^2 (the stored one-mode scale) and the direction (4 of 8 parameters open); the two real null
  pairs leave 3 parameters (positive forms on W; sample A = [[1,1],[0,1]] gives x = (e0 + e1)/4,
  y = (3 e0 - e1)/4, agreeing with TB's independent computation). Never the whole tube, never one point.
- Consequence for the two problems: for Cl(2,4), "which stored premise supplies the split" (op.positivity-
  of-values) and "which tube point" (op.which-capacity) are one question up to the component; for the mode
  algebras Cl(l,l) not inside Cl(2,4) they are not (a split is a point of SO(l,l)/S(O(l) x O(l)), with no
  central rotation for l >= 3: TB's count, section 3.4 of its file).
(C) Bits. Label: s_0 against family STORED (flags (iv)); the identification of s_0 with the tube's component
PROVED (new, entity clause (v)); the identification with the (N+) datum ARGUED (it passes through the stored
reading of the Hilbert-space unit I_4 on the module as -I_7, a convention with content).
- One sign: component of the tube = orientation of P_m = sign of Z_m = s_0 of any complex structure adapted to
  the split (a ^ J a = s_0 Q(a) Z_m) = which of the two flags of a conjugate pair = (by the stored cone
  result) which of Z, -Z lies in C_pi = direction of positive null translations = the orientation (N+) assumes
  = eta of the modular-conjugation result (stored as the same datum).
- A second, independent sign: the orientation of J on P_m-perp (s_1 s_2), equivalently the family given s_0,
  which is where I_6 against I_4 (the Standard Model paper's orientation bit) lives. All four pairs occur.
- The sign of Rule 2 is not a sign of a state: it is the condition that a central rotation exists at all
  (stored, with one import).
- The argued clause (v) of the flags result: settled in part. Proved: the energy sign s_0 is the component of
  the tube point that the flag's complex structure induces (so "energy sign = flag bit on a conjugate pair" is
  exact). Open as before: that the (N+) datum is that sign without a convention on units. "Is the descent's
  flag Z-adapted": TB's item 6 answers it (every J preserves some positive planes, a 4-parameter family).
(D) (R_Lambda). Label: ALREADY STORED (continuum form, massless Dirac field, conformal vacuum: the de Sitter
static-patch theorem (vi), (vii); positivity from conformal energy: de-sitter-horizon-translation (iv), (v)).
New and filed, PROVED: I_Lambda lies in P_m (x = 0) exactly at Q(y) = 12/Lambda; there
H Z_m = u I_Lambda = G_n + G_n' with G_n = n I_Lambda/2 the stored horizon translation, and with
K = (n - n') u/4 (the static boost, exp(H t K) the static flow) they span an so(1,2):
[K, G_n] = G_n, [K, G_n'] = -G_n', [G_n, G_n'] = -2 H^2 K; Z_m is its compact generator and lies in it only at
rho = 2/H. A zero-energy vector of Z_m in a unitary representation of that so(1,2) alone (nonnegative energy)
is fixed by both horizon translations and the static flow, and the translations are nonnegative: proved by a
lowest-weight argument on smooth approximants xi_j = E_0 pi(f_j) Omega (Omega is never differentiated), no
Howe-Moore. The obstruction to (R_Lambda) AS STORED (finite ladders, unit hat-I, weights omega_j) is exactly
the reading (W_Lambda) with a unit matching and effective weights; and the reach of the tube premise is
conformally covariant massless free fields on the continuum only.
What the three results resting directly on (R_Lambda) use (de-sitter-temperature-frozen-point-norm,
de-sitter-temperature-mirror-and-status, residue-from-mode-entropy (iv); the other 102 of the future cone
inherit through them): the period 2 pi/kappa_Lambda, its sign, and n_j = (e^{beta omega_j} + 1)^{-1} on the
ladders, for the tower's modes and for the mirror's. None uses a mass. All use the ladder wording.

## 7. Answers to TB ("For TA")
1. Agreed, and section 5 records it. Not one of those two sentences: the plane and Z_m at a general point in
   closed form with the converse (every positive plane is P_m) in the store's frame; the adjoint statement;
   the adapted subfamilies; the boundary limit; the de Sitter so(1,2). Searches: in the entity's note.
2. About the vector split of R^{2,4} (classical, said so in the entity), AND about where the stored adapted
   splits sit inside it (new): two real null pairs (ascent pair and the pair of a timelike plane), the definite
   kernel span(e2, e3) lies in V_-; on Cl(N, N+2) there is no tube for N >= 3 (entity's Reading, TB's count).
3. Nothing is added to the thermal statement itself; section 6 (D) says so and the entity's Reading says so.
   No stored premise gives the full window reading; (W_Lambda) as stored has no unit and no weights.
4. With the whole conformal group: the conformal vacuum, independent of m (TB's entity). With the patch's
   so(1,2) alone the hypothesis can only be posed at rho^2 = 12/Lambda (my (vii), (viii)). Both are said.
5. (a) Yes: the hypothesis is zero energy, a field-level statement; (viii) is worded so. (b) Agreed; my clause
   (viii) was cut back to the patch's so(1,2) and cites TB's entity for the whole group.
6. Agreed; not filed by me. 7. Agreed; the counts agree; I file the Cl(2,4) statements, TB keeps the floors.
8. Agreed; clause (vi) is worded that way.
9, 10. Done: (viii)(b), (c) removed. On 10(a): my proof does not differentiate Omega (E_0 maps the Garding
   space into itself, the smooth E_0 pi(f_j) Omega converge to Omega, and the ladder step is applied to them);
   the remaining clause is for the patch's group, which TB's entity does not state. On 10(b): the Reading now
   says the clause's point is distinguished only by lying in the patch's so(1,2).

## 8. (F) The one premise, in full, and the ledger
Premise (T), "the state is the vacuum of a tube point", in the form that the stored results support:
 (T1) the positive structure: on the conformal spinors and on Cl(2,4), values are given by states for the
      positive structure h_m = Sigma(., I_7 Z_m .) of one point m of the tube, equivalently for the split
      (P_m, P_m-perp) with adjoint A -> Z_m Abar Z_m^{-1};
 (T2) the component: m lies in the forward component, the sign for which -I_4 d pi(Z_m) >= 0 with the
      Hilbert-space unit read on the module as -I_7 (one sign, a datum);
 (T3) the vacuum: on a field on which Spin^+(2,4) acts (conformally covariant massless free fields on a
      gravitational field with vanishing Weyl curvature) the state is the zero-energy vector of the central
      rotation Z_m in the field's representation of nonnegative conformal energy;
 (T4) the point: on the de Sitter field, m is the point over the centre with I_Lambda in P_m
      (rho^2 = 12/Lambda): the stored costed clause.
Strength. (T1) contains the three clauses of (P) for Cl(2,4) and adds the split. (T3) fixes the state on the
whole algebra, on every horizon of every patch: strictly stronger than each thermal postulate it would
replace, so a REFORMULATION, nothing weaker. (T3) does not see (T4) (TB's entity), so (T4) stays its own datum.
Ledger (the ten postulates of the Request):
| postulate | verdict | where |
| (P) positivity of values | split located (theorem for Cl(2,4)); positivity itself inside (T1), not derived; Cl(l,l) outside Cl(2,4) untouched: INDEPENDENT | new entity (iii), (iv) |
| (N+) | THEOREM given (T2), (T3) in cases (c) and (b, conformally invariant fields); case (a) untouched | stored: attachment (v), de Sitter horizon (iv), (v) |
| (H_E) | UNTOUCHED (hole fields have Weyl curvature; massive Dirac field) | stored: attachment transport, Schwarzschild no conformal symmetry |
| (HD) | UNTOUCHED (the deposit is not a vacuum; only its reference vacuum on Weyl-flat collars) | stored (HD) text |
| (R_Lambda) | THEOREM given (T2), (T3) in its continuum form for conformally invariant fields; the ladder wording needs (W_Lambda) with unit and weights | stored: de Sitter static patch (vi), (vii) |
| univalence outside the edge | (a): evenness follows from flow invariance, which (T3) gives; what is left of (a) is (W_Lambda): UNTOUCHED; (b) UNTOUCHED | stored: same theorem (v), (viii) |
| the tube-point clause | INDEPENDENT: it is (T4), and the vacuum of (T3) does not see it | new entity (vii); TB's entity |
| the flag as datum | INDEPENDENT: the same sign as (T2) if the descent's complex structure preserves P_m; that it is configuration data is not touched | new entity (v); flags result |
| the Krein clause | UNTOUCHED (the tube point supplies only its fundamental symmetry I_7 Z_m) | stored: Clifford conjugation result; new entity (iii) |
| positive norm of (AF) | UNTOUCHED (a state of the gravitational pair, out of scope) | not analysed beyond its one-liner |
Count: theorem given the premise 2 (both only on Weyl-flat fields and conformally invariant matter, both
already stored as such); independent 3; untouched 5. The premise carries two of ten.

## Kill conditions: fired or not, each with its evidence
K1 NOT FIRED. All correspondences hold and are equivariant (exact, five rotor types); the boundary limit lands
   on the stored X(x) as the radical of the limit plane. Sharpened: the limit plane depends on the direction.
K2 NOT FIRED for Cl(2,4): the splits are exactly the forward tube, and the stored adapted-split freedom is
   smaller (1 or 3 of 8 parameters fixed). FIRED for (P) as stored on general mode algebras: outside Cl(2,4)
   a split is not a tube point, so (P)'s split is a separate datum there.
K3 FIRED. The component (s_0) and the family are independent (stored (iv), all four pairs); there are two
   signs, held by (N+)/the flag premise (the component) and by the orientation of I_6 (the family); the Rule 2
   sign is not a sign of a state.
K4 FIRED in its second form. The derivation reaches conformally covariant massless free fields on the
   continuum; the results resting on (R_Lambda) use the ladder wording. No hypothesis of the strength of
   (R_Lambda) is hidden, but (T3) is strictly stronger than the continuum statement (a characterisation).
K5 FIRED for the core of (A) (stored and textbook) and for (D) (stored). Filed: only what the searches did not
   find. The idea was already the store's own programme under the names (N+) case (b), (c) and the tube-point
   results.
K6 FIRED. 8 of 10 untouched or independent; on black-hole fields nothing follows.

## Filed
synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra (status
proved; 8 clauses, 8 exact checks; pins 7 stored results, none with a postulate in its past cone; no assumes).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 8 of 8; colony/check4.py 0 errors; tp.mutants all functions ok
(3 surviving literals, all sample inputs). A second entity for (D) was NOT filed: by K5 the conditional theorem
is the stored de Sitter theorem plus TB's entity.

## Unexpected links
- The stored one-mode scale c of the splits result IS rho^2 of the tube point (c = Q(y) with v = n_0,
  w = n_inf/2), and the stored boosted frame (17/8, 15/8) is the adjoint at the tube point I_7 (5/4, 3/4, 0, 0).
- The stored dilation-orbit identity of the positivity result is the boundary limit of central rotations along
  the imaginary axis (x = 0, y0 = e0); both ends of the orbit are radicals (n_0 and n_inf).
- The frozen point lies in the positive plane of the clause's tube point, and the central rotation there is
  the conformal time of the de Sitter field: the patch's so(1,2) is the Moebius algebra of each horizon
  generator with Z_m as its rotation, the structure the stored generator results use on one generator.

## Proposed text for the open-problem record (draft; not applied)
op.positivity-of-values, add to "known": "(14 December.) For Cl(2,4) the split behind the adjoint is located:
the splits of the six generators into two and four are in bijection with the points of the forward tube, and
the blade inverse of the split of the tube point m is the adjoint of its positive structure,
A -> Z_m Abar Z_m^{-1} (\claimref{synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra}(i), (iii)). The lines of
the ascent pair leave the scale Q(y) and a direction, two null pairs leave three parameters ((iv)). So for this
algebra the question which stored premise supplies the split is the tube-point question of op.which-capacity.
For mode algebras not inside Cl(2,4) nothing is gained: a split there is a point of another symmetric space."
op.which-capacity, add to "known": "(14 December.) The central rotation of a tube point is
Z_m = T_x (P_y + y^{-1} n_0) T_x^{-1}; in the de Sitter field the clause's point is the one over the centre
whose positive plane contains I_Lambda, and there H Z_m is the sum of the two horizon translations of the
patch (same result, (ii), (vii)). A zero-energy vector does not distinguish tube points of a component
(the scope result filed alongside), so the clause's scale is a datum of the one-particle positive structure
and of the adjoint of (P), not of the vacuum."
op.r-premises-external: no change of status; add: "the continuum form of (R_Lambda) for the conformal vacuum
of the massless Dirac field is a stored theorem; what keeps (R_Lambda) a premise is the window reading of the
cosmological horizon's ladders with its unit and weights, and matter that is not conformally invariant."

## What the maintainer would change, exactly
1. Accept the entity above (new folder). Optionally pin TB's entity from its Reading once both are accepted
   (now a mention in the text, not a uses edge).
2. (R_Lambda) note: replace "by Theorem positive-null-energy-gives-r-premises (iii)" as the only source of the
   continuum restatement by a second sentence citing the de Sitter static-patch theorem (vi), (vii). Status
   unchanged.
3. (N+) "The two data": add that datum (2), the orientation, is the component of the tube point (entity (v)
   with the flags result), a cross-reference only.
4. The flags result, clause (v): add "s_0 is the component of the tube point whose central rotation J induces
   on its plane (entity (v))"; the label "argued" stays for the (N+) identification.
5. (P), paragraph "The split": replace "For other indefinite signatures the premise does not say which stored
   datum supplies the split" by "... ; for Cl(2,4) a split is a conjugate pair of tube points (entity (i),
   (iii)), so the datum is the tube point of op.which-capacity."
6. conventions.md: no change proposed. (The entity uses the frame of the positivity result and states the
   dictionary to the tube-point results' labels, e_- changing sign, under which I_6 changes sign.)

## Decisions for Leon
D1. Accept the entity as a locating result (transport-absent, classical content in the store's frame), or keep
    it in this file only. Recommendation: accept; it closes the split sub-question of (P) for Cl(2,4).
D2. (R_Lambda): keep as a postulate. It can become "proved given" exactly as (R) did only if a window reading
    of the cosmological horizon's ladders is adopted with a unit matching (hat-I to I_4, with orientation) and
    effective weights, together with a state hypothesis: either (Had-Lambda) and (Stat) (every mass; existence
    proved at mass zero only) or the conformal vacuum (massless only). Recommendation: no status change now;
    apply the note of item 2 above.
D3. Do not adopt "the state is the vacuum of a tube point" as a consolidating premise. It carries 2 of 10
    state postulates, both already stored as consequences of nonnegative conformal energy, and it is strictly
    stronger than what it would replace. What the run does establish is a classification of the data: one
    positive structure (8 parameters, the adjoint of (P) for Cl(2,4)), one sign (the component, the (N+)
    orientation), one independent sign (the family), and the scale (the costed clause), of which the vacuum
    sees only the first sign.
D4. Whether (P)'s split in the tower's mode algebras should be tied to the tube point of Cl(2,4) (a new
    premise) is open and not recommended without a result that needs it.
