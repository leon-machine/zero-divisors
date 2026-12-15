# Attack A (constructive), run 2026-12-15-daily

Written before any computation of this run (routes, choice, tests); results are added below each plan as they
come. Labels: proved / computed / argued.

## I1. (SQ): the free first-order curvature against the helicity-two modules of the storey

### Orientation (read in full at current versions)
synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
(equation grad W(B) = 0 on the space shW, 5 dimensions over span{1, I_4}; polynomial counts (n+1)(n+5) over
span{1, I_4}, n <= 5, computed); synthesis.reciprocal-on-points-acts-on-free-first-order-fields-...@current
(K_2 W = x W(x^{-1})(xBx) x / Q(x)^5 maps solutions to solutions); field-theory.twistor-attachment@6;
synthesis.attachment-conformal-energy-is-generated-by-z (Q(Z/2) = -I_7 E, E = |s| + 1 + n, multiplicity
(n+1)(n+2|s|+1)); the tube-point result (central rotation of a tube point).

Observation before computing. The stored count is (n+1)(n+5) over span{1, I_4} for ALL polynomial solutions of
degree n, not per helicity: polynomial solutions are one complex space, not two. So "polynomial solutions =
helicity +2 plus helicity -2" cannot be right as worded in the campaign log; the two helicities must come from two
different maps out of the one polynomial space (or from the polynomial space and its conjugate).

### Routes
R1 (the problem's own: direct module comparison). Put the fifteen generators on polynomial solutions as
   first-order differential operators (P_a = -a.grad, rotor generators, D = x.grad + 3, K_a = K_2 P_a K_2), check
   the commutation relations and compare with the storey's oscillator module level by level. Delivers (a), (b).
   Fails for (c): the dilation has real eigenvalues n + 3, so no invariant Hermitian form exists; the comparison of
   modules of the real algebra is then negative at once.
R2 (from another subject: the tube point and its central rotation, 14 December). Carry polynomial solutions to
   rational solutions regular on spacetime by C = (translation by a tube point) o K_2 o (translation by half the
   conjugate point), translations by non-real vectors acting on polynomial and rational coefficient functions with
   the unit I_4 of the values. Then C D C^{-1} is a multiple by I_4 of the compact generator (P_{e0} + K_{e0})/2,
   so its eigenvalues on C(Pol_n) are n + 3 and the multiplicities are the stored counts. Needs: complex
   translations make sense (they do on polynomials: substitution) and preserve the equation (the equation is
   linear over span{1, I_4} for I_4 on the values); the Lie-algebra identity. Fails if the equation is not
   complex-linear for one unit, or if the two helicities do not separate.
R3 (my own: through the photon's line). Use the stored statement that the plane-wave line of the curvature is the
   square of the photon's line: build the helicity-two one-particle space as the image of the symmetric square of
   the photon space. Fails at once: the square of a one-particle space is a two-particle space, not a
   one-particle space of twice the helicity (only at a single momentum do they agree). Not pursued.
Choice: R1 for (a), (b); R2 for (c); (d) by the uniqueness of the invariant form on an irreducible lowest-weight
module, with the form computed exactly at the two lowest levels. Reason: R2 is the only route that produces the
compact generator's spectrum from the stored polynomial counts without a new count.

### Tests registered (how each is run)
K1.1: operator identities checked as identities of first-order differential operators on ALL polynomial fields
      of degree <= 1 with values in maps commuting with I_4 (a first-order operator is fixed by these); solutions
      to solutions on a basis of Pol_n, n <= 2; ranks of Pol_n recomputed, n <= 3.
K1.2: H = (P_{e0} + K_{e0})/2 on C(Pol_n), n = 0, 1 (all basis vectors), exact, as identities of rational
      fields; the sign of the eigenvalue on C_+ and C_-.
K1.3: invariant Hermitian form at levels 0 and 1 for each helicity with the one unit I_4; sign per helicity.
K1.4: verdict fixed by the criterion; no claim that (TT) or (AF) is derived.
K1.5: the same construction for bivector fields (grad F = 0, weight 2, exponent 3): eigenvalues 2 + n,
      multiplicities (n+1)(n+3); compare the sign structure with the stored photon modes.

## I2. No signal outside the cone against model D

### Routes
R1 (the published route). Shock field of an impulsive plane-fronted wave, probe wave of the two free directions,
   delay read from the matching across the front. In Gauge Theory Gravity the plane-fronted wave is exact with
   h-bar = id + (profile) k k. ; model D's correction to the probe's equation is the linearisation of its
   self-source about the shock.
R2 (stored four-models result). Use model D's stored self-source S_D[h, h] directly: probe plus background, cross
   term 2 S_D[h_shock, h_probe] as an effective source for the probe at first order in the coupling; read the
   delay as the shift of the front.
R3 (own: algebraic shortcut on the curvature). For the density (1/3) Tr(R^3), the correction to the probe's
   equation in a background of type N curvature is a contraction of the background curvature (second derivatives
   of the profile) with second derivatives of the probe along k; the delay correction is then a symmetric map on
   the two polarisations built from the fourth derivatives of f. Compute that map exactly as a quadratic form
   on the transverse trace-free maps.
Choice: R3 with R2 as the definition of what is computed (the stored self-source), because the delay matrix is an
algebraic object that an exact check can pin. Literature is read first (prior art only).

### Tests registered
K2.1: the 2 x 2 map on (n_+, n_x): zero, multiple of identity, or eigenvalues of both signs, at rational
      points for a profile of a positive source.
K2.2: redo with a displacement gauge change of the shock field (h -> h + displacement); delay against the flat
      cone.
K2.3: orders compared in the text. K2.4: the same computation with the stored second-order stress of Einstein's
      theory. K2.5: wording.

## I3. Two models at four modes

### Routes
R1 (the problem's own). List every stored postulate/premise that speaks of values, states or records; evaluate
   both functionals (trace; c = 2) on what each names; exact checks in Cl_Q(4,4).
R2 (from another subject). Composition/tensor powers (B's side); superselection and parity premises: does any
   make f1f2f3f4 or e1e2e3e4 a record label.
R3 (own). Look for a stored outcome projector (product of mode numbers, parities) on which c = 2 is negative
   (K3.4) directly: the element f1f2f3f4 has spectrum on mode-number projectors that can be computed in closed
   form.
Choice: R1 with R3 as its sharpest sub-test; R2 read from B.

### Tests registered
K3.1, K3.4: exact evaluation of x -> <(1 + c f1f2f3f4) x>_0 on every projector named by a listed premise.
K3.2: B. K3.3: the list is the scope.

---------------------------------------------------------------------------------------------------------------

## I1 results

Filed: store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point
(status proved; title "Tube-point energy levels of the free first-order curvature: (SQ) reduced, not
constructed"). Gates: tp.lint 0 errors 0 warnings; tp.checkone 8 of 8 pass; tp.mutants every function ok (0 or 1
survivor); check4 0 errors, 0 other findings. Scratch: work/A/i1_check.py. Past cone: 291 entities, 17 postulates
(inherited through the stored curvature theorem, as the (AF) theorem records), Premise (TT), the (AF) theorem
and the number-bracket result not in it (cone by id, limit 5000).

What is established, with labels.
(a) PROVED. P_a = -a.grad, D = x.grad + 3, M_B = -rho(B) + (B.x).grad, K_a = -Q(x) a.grad + 2 (a.x)(x.grad + 3)
    - 2 rho(x ^ a) (= K_2 P_a K_2, by a first-order expansion of the stored reciprocal map) act on the solutions
    of grad W(C) = 0 with values in the free curvatures; [D,P] = -P, [D,K] = K, [K_a,P_b] = 2 (a.b) D - 2 M_{a^b},
    [K,K] = 0, [P_b,M_B] = P_{B.b}. Polynomial solutions are preserved and graded; D = n + 3. Exact checks on
    fields of degree <= 1 that are not solutions (operator identities) and on bases of Pol_n, n <= 2.
(b) PROVED. No nonzero bilinear or Hermitian form on the polynomial solutions is invariant under the real
    algebra: beta(Dp,q) + beta(p,Dq) = (n + m + 6) beta(p,q). So "polynomial solutions = the storey's module" is
    false for the real algebra, whatever the counts. Also: the stored count (n+1)(n+5) is over span{1, I_4} for
    all polynomial solutions of degree n; it is one complex space, not one per helicity.
(c) PROVED (operator identity), with exact instances on levels 0 and 1. C_t = T_t K_2 T_{-t/2}, t = +-I_4
    (substitution of the tube point x - t e0 in the coefficient functions; K_2 is antilinear for I_4, which is why
    the inner shift is -t/2 and not +t/2: my first attempt with +t/2 failed the exact check, the conjugation was
    the error). C_t D C_t^{-1} = -t H, H = (P_e0 - K_e0)/2, so H = t (n + 3) on C_t(Pol_n); the images are
    rational solutions regular at every real point (denominator Q(x) - 1 - 2 t x^0). Lowering operators
    C_t P_a C_t^{-1} = K_a + P_abar + t (2 M_{a^e0} - 2 a0 D) annihilate the lowest level; raising operators are
    4 C_t K_abar C_t^{-1}, the conjugates. V_{+I4} and V_{-I4} meet in zero. Multiplicities are the stored counts
    (n <= 5 stored; n <= 2 recomputed). The two signs of t are the two helicities (ARGUED: continuation to the
    tube, as the plane waves e^{-I4 k.x} w_k with k future). Note the compact generator in the field
    representation is P_e0 - K_e0, not P_e0 + K_e0, with K_a defined through the reciprocal x -> x/Q(x).
    C_t is not an element of the real group (it carries D to I_4 times a generator). It needs no further
    hypothesis on polynomial solutions; what it uses is that the equation is linear over span{1, I_4} up to the
    conjugation by left multiplication with a vector.
(d) Uniqueness PROVED on levels 0 and 1, positivity COMPUTED there. Invariant Hermitian form: c times
    conj(h_0) on the constants (h_0 the sum of squared moduli of the entries of (sigma_i | W(sigma_j))), and
    <C K_abar v, C K_bbar w> = -(1/4) <C v, C P_a K_bbar w>; Gram matrix on the 40 real generators of level one
    has signature (24, 0, 16), null exactly on the relations (helicity one: (16, 0, 8)). The 16 null directions
    are the conservation relations: the module sits at the unitarity bound. The same form for both t.
    Sign: invariance leaves one real constant PER HELICITY. With c > 0 on both and the one unit I_4, the energy
    -I_4 H is +(3+n) on helicity +2 and -(3+n) on helicity -2. Positive form and positive energy on both need
    the unit -I_4 on helicity -2 (the unit H/|H|). The storey has -I_7 E on both modules, so an identification
    is linear on one helicity and antilinear on the other. This is what the conventions already say at a point
    (I_6 = +I_4 on one chiral half and -I_4 on the other) and what the stored photon modes do (helicity -1
    created).
(e) What is left of (SQ): (H1) the storey's helicity-two modules have no proper submodule, lowest level five
    dimensions at energy 3 (energies and multiplicities stored; irreducibility not stored); (H2) generation of
    Pol_n from constants for all n (computed n <= 2); (H3) the identification of units, necessarily of opposite
    sign on the two helicities; (H4) positivity on all levels (computed on two; standard, from memory, not
    imported); (H5) that the free part has states at all. (AF), (TT): not derived. Match with the (AF) form across
    momenta: argued only.
Ledger: transport-absent for (a) to (d) and the helicity-one clause; the comparison clause is
transport-convenient.

What failed or was not done. The identification with the storey's modules is by uniqueness of a lowest-weight
module with no proper submodule (argued, standard), not by an explicit map from the oscillator states to the
fields; the Penrose transform that would give the explicit map is a stored imported Fact that I did not use.
The comparison with the form of the stored two-point function was not computed. Exhaustion (every regular
solution on which H is diagonal lies in V_+ + V_-) is not shown.

## I2 results (no entity filed)

Literature, read in this session through the fetch tool (which summarises 100000 characters per call):
Camanho, Edelstein, Maldacena, Zhiboedov, arXiv:1407.5597, ar5iv page, characters 0 to 200000 of about 920000:
the abstract, the shock metric ds^2 = -du dv + h du^2 + dx^2, the Einstein delay proportional to G |P_u| /
b^(D-4), the Gauss-Bonnet delay with the factor 1 + 4 lambda (D-4)(D-2)/b^2 ((eps.n)^2/(eps.eps) - 1/(D-2)),
the statement that some polarisation is advanced whatever the sign, and that the fix is an infinite tower of
massive states of spin above two. I did NOT reach the part on the cubic term in four dimensions (not read; what I
say about D = 4 below is my own computation plus B's reading). Gao and Wald, Papallo and Reall, Hollowood and
Shore, de Rham and Tolley: not read by me (B read them; see attack-B.md).

Computed exactly (work/A/i2_modelD_delay.py, six on-shell rational kinematic points). Using the stored formula
of the four-models result, clause (viii), for the part of model D's self-source Theta bilinear in two waves,
a.Theta_p(b) = (p ^ a).(R_1 R_2 + R_2 R_1)(p ^ b): shock component h_s(a) = (a.k) k at momentum q + lambda k
(k null, q transverse), probe in N_l at a null l with k.l != 0, outgoing momentum p = l + q + lambda k null
(lambda = -Q(q)/(2 k.l)), paired with the outgoing N_p built on m_j' = m_j - (m_j.p / k.p) k. Result, in the
basis (n_+, n_x):
    M(q) = -(1/4) (k.l)^2 [[Re z^4, Im z^4], [Im z^4, -Re z^4]],   z = q_1 + I_4 q_2 ,
at all six points ((k.l)^2 scaling, trace 0, det = -(k.l)^4 |q|^8 / 16; conservation Theta_p(p, .) = 0 holds).
So in position space the correction is the trace-free symmetric map built from the fourth transverse derivatives
of the profile (real and imaginary parts of the fourth holomorphic derivative of a harmonic f), with
eigenvalues +-(1/4)(k.l)^2 |d^4 f| l^4-coupling: of both signs wherever that derivative is not zero (for the
logarithmic profile of a point source it is 6/b^4, nowhere zero). This is B's prediction "For A" item 7; the
coefficient is not zero.
Not done: the Einstein term in the same normalisation (so the ratio, hence the impact parameter at which the
advance exceeds the Einstein part, is not computed by me); the passage from the on-shell cross term to a delay
(eikonal step; off shell the transverse components of the cross term carry delta'(u), which becomes
the transverse Laplacian only on shell: a point an entity would have to prove, not assume); exactness of the
shock in the stored vacuum equations with lib/gtg.py (claim (a)); gauge. So claims (a), (b), (d) are not
established by me; claim (c) is COMPUTED at the level of the on-shell cross term, ARGUED as a delay.
Why no entity: the delay statement needs the eikonal step and the Einstein normalisation proved in geometric
algebra; that is more than the time left allowed, and a result filed without them would be the amplitude
matrix under the name of a delay.

## I3 results (no entity filed by A)

B settled the composition side first (attack-B.md, "For A" items 1 to 5): composition does not bound c (proved
for every number of copies); a linear premise removes all c != 0 or none; a non-quasi-free unitary followed by a
flag record gives the weight (1 - c)/16. B files that half. I did not build the exact checks of the premise
list in the time left, so I file nothing and give the list as a reading, not as a checked table.

The stored postulates that speak of values, states or records (ids and versions read from the store today; 74
postulates in all, the others do not name values, states or records by their titles, which is a title scan and
not an audit):
  one-relation.recorded-sectors-superselected-premise@1; one-relation.recording-irreversible-stated-so-it-can@1;
  one-relation.supervenience-stated-so-it-can-be@1; synthesis.premise-positivity-of-values@3 (this is (P));
  synthesis.premise-univalence-outside-the-edge-premise@2 and singularity.p-univalence;
  dark-matter.p2-indifference@2; scrambling.indifference-structural-premise-series@2;
  dark-matter.p1-single-frozen-point@3; dark-matter.hyp-u-equal-rank-one-eigenvalues@3;
  synthesis.premise-boundary-state-regular-at-the-edge@4; synthesis.n-plus-null-ground-state@12;
  synthesis.r-lambda-regularity-cosmological-horizon@5;
  synthesis.pre-descent-state-carried-into-descended-phase-premise@1; synthesis.field-space-premise-parallel-
  frozen-point@2; families.slot-covariance-of-mass-law@1.
Classification (ARGUED from B's lemmas, not checked exactly by me): the recording premises read as naming
sectors and no values: both models satisfy them; read as block-diagonality of values in the atoms of a fully
recorded flag: a linear condition that removes every c != 0, states included. Total-parity univalence: both
satisfy (f1f2f3f4 is even). Indifference scoped to sector labels: both satisfy (same weights on every flag
sector). The premises that select a state ((N+), (H_E), (R_Lambda), the carried pre-descent state): not
constraints both models can meet; independence from them is vacuous and must be listed as such. Not tested:
(U), P1, (FS), slot covariance.
Verdict for the campaign: independence of (P) at four modes holds from the recording premises as worded (sectors
named, no values) with quasi-free maps between flags only; it is B's theorem to file, with that scope.

## Kill conditions: fired or not, each with its evidence

K1.1 NOT FIRED. All fifteen generators act; polynomial solutions preserved; real dimensions 10, 24, 42 for
     n <= 2 by exact elimination (the stored counts; n = 3 not rerun here, stored value 64). Note: the counts are
     for the one complex space of polynomial solutions, not "per helicity"; the two helicities arise as its two
     images.
K1.2 NOT FIRED in the form asked, with a correction to the form: the space is not the polynomial solutions
     with the real algebra (no invariant form, proved) but V_{+I4} + V_{-I4}; H = (P_e0 - K_e0)/2 is diagonal
     there with eigenvalues +-I_4 (3 + n), multiplicities (n+1)(n+5) each (exact at n = 0, 1; identity proved);
     the helicities separate by the sign of t. The identification uses an element outside the real group.
K1.3 FIRED in its second and third prongs. Invariance fixes the form up to one real constant per helicity, sign
     included; with the one unit I_4 and positive forms the energy is positive on helicity +2 and negative on
     helicity -2. What decides: positive energy on both, with the unit -I_4 on helicity -2, the stored photon's
     assignment. So (SQ) carries the storey's positivity to the field only with an identification of units of
     opposite sign on the two helicities; that choice is a hypothesis ((H3)), consistent with the conventions.
K1.4 Verdict REDUCED (criterion applied): equivariance proved for all fifteen generators on the field side; the
     map to the storey's modules is not explicit and needs (H1) to (H4); forms matched on two levels only. Title
     says "(SQ) reduced, not constructed"; neither (TT) nor (AF) is said to be derived.
K1.5 NOT FIRED. Helicity one, same construction: energies 2 + n, real dimensions 6, 16, 30, Gram signature
     (16, 0, 8), sign structure equal to the stored photon modes (helicity +1 annihilated, -1 created).
     Helicity one half not run.
K2.1 NOT FIRED (computed, on-shell cross term): the correction is trace-free on the two polarisations with
     eigenvalues of both signs, coefficient -(1/4)(k.l)^2 times the fourth power of the transverse momentum.
K2.2 FIRED per B (not run by me): the Einstein part has no invariant sign in four dimensions; the invariant
     statement is the birefringence. My claim (b) as worded in RUN.md is not established.
K2.3, K2.4 not run by me (B). K2.5: no claim that (Q') is derived; nothing filed.
K3.1 to K3.4: B's (K3.2 not fired, proved for all numbers of copies; K3.4 fired in the sense that a
     non-quasi-free unitary followed by a flag record separates the model from a state; K3.1: a linear premise
     removes all or none). K3.3: my list above is a title scan with an argued classification, so it does not
     meet the criterion "each checked on both models"; I claim nothing beyond B's entity.

## Unexpected links

- The 16 null directions of the level-one Gram matrix at helicity two (8 over span{1, I_4}) are the statement
  that the module sits at the unitarity bound, and they are the divergence relations of the field; the stored
  equation grad W(C) = 0 is exactly the condition that makes the invariant form semi-definite rather than
  indefinite. A field of the same values with another weight would have an indefinite or a strictly definite
  level one: a one-line test of "why weight 3" that could be stored with the every-helicity theorem.
- The antilinearity of K_2 for I_4 is the same fact as "left multiplication by a vector conjugates span{1, I_4}",
  which is the stored reason the massive unit is a right unit (conventions, 1 November). It is also why the
  Cayley-type map is antilinear here while it is linear on the conformal spinors.
- I1 against I2: the trace-free 2 x 2 matrix of z^4 in I2 is the helicity-flip of the level structure in I1:
  a symmetric trace-free map of span{n_+, n_x} carries charge 4 under the rotation of the transverse plane,
  which is the difference of the two helicities (+2 and -2). Model D's correction is a pure helicity flip; the
  Einstein part cannot flip. So "no helicity flip at first order in the shock" is a candidate replacement for
  the bound on derivatives in this setting, to be tested.
- The sign rule "unit = H/|H|" is the conventions' sentence "at a point I_6 = +I_4 on one chiral half and -I_4
  on the other" seen from the field side.

## Proposed text for the open-problem records (for the `known` field)

op.gravitational-field-at-null-momentum. "15 December 2026. Hypothesis (SQ) (the free part of the first-order
field as a Fock space over the storey's modules of helicity two) is reduced, not constructed
(synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point). The
fifteen conformal generators act on the stored free equation with dilation weight 3; the polynomial solutions
carry no invariant form for the real algebra; the maps C_t = T_t K_2 T_{-t/2}, t = +-I_4, carry polynomial
solutions of degree n to rational solutions regular on spacetime on which the compact generator
(P_e0 - K_e0)/2 is t (3 + n), with the stored counts, the two signs being the two helicities; the invariant form
is definite on the two lowest levels, with one free real constant per helicity, and positive energy on both
helicities needs the unit -I_4 on helicity -2. Left open: irreducibility of the storey's helicity modules,
generation and positivity beyond the levels computed, the identification of units, and the existence of states.
Neither (TT) nor (AF) is derived."

op.einstein-from-the-field-theory. "15 December 2026. For model D the part of the self-source bilinear in a
plane-fronted shock component and a probe wave of the two free directions, on shell, is on the two
polarisations the trace-free matrix -(1/4)(k.l)^2 [[Re z^4, Im z^4], [Im z^4, -Re z^4]], z the transverse
momentum as a number of span{1, I_4} (computed exactly at six kinematic points, not stored). So the correction
has eigenvalues of both signs and is a pure helicity flip. Not yet shown: the passage to a delay, the Einstein
term in the same normalisation, the regime. The Einstein part has no invariant sign in four dimensions (the
profile is defined up to an affine function by a displacement), so the invariant statement is the
birefringence."

op.positivity-of-values. Left to B's text.

## What the maintainer would change, exactly

1. field-theory.twistor-attachment (note, wording only): add "Whether each helicity module has a proper
   submodule under the sixteen generators is not stated here; the comparison with the free first-order
   curvature (synthesis.conformal-action-on-...-tube-point, clause (vii)) needs it."
2. synthesis.free-first-order-gravitational-curvature-...: in the Reading, after "An isomorphism of modules of the
   conformal algebra ... is not constructed in this result", add a pointer to the new result and the sentence
   "the counts of (vii) are those of one space over span{1, I_4}; the two helicities are its two images under
   the maps of that result".
3. store/conventions.md, "The imaginary units", after the bullet on I_6: "On the free fields of the field theory
   the frequency sign relative to I_4 separates the helicities; the unit of a one-particle space of positive
   energy is +I_4 on positive helicity and -I_4 on negative helicity (the stored photon modes; the
   helicity-two result of 15 December 2026)."
4. synthesis.number-bracket-on-the-conformal-spinors-...: in clause (vii), where (SQ) is named, a pointer to the
   new result and its five hypotheses.
5. The campaign log's wording of the (SQ) step ("polynomial solutions ... and the helicity +2 and -2 modules")
   should read "the images of the polynomial solutions under the two tube-point maps".

## Next steps per thread

Thread 1, (SQ). (1) (H1): prove in the oscillator model that the helicity-s subspace has no proper submodule
(a short argument: the lowering operators a_i b_j kill only the lowest level; exact check at low levels); then
(vii) loses a hypothesis. (2) The explicit map: the stored Penrose transform of z^4-type elements against C_t on
the constants; one exact comparison at the lowest level fixes the sign kappa of (H3). (3) Positivity on all
levels by the closed formula for the Gram matrix on K-types (energy 3 + n, spins (n/2 + 2, n/2)); or import
after reading Mack 1977. (4) The form of the stored two-point function restricted to V_t at the lowest level:
one integral, compare the constant.
Thread 1, Einstein. (1) The Einstein cross term in the normalisation of work/A/i2_modelD_delay.py (the stored
second-order map), to give the ratio and to run the "proves too much" test. (2) The eikonal step in geometric
algebra with the delta'(u) term handled on shell. (3) Test "no helicity flip at first order in a plane-fronted
background" as a candidate for the bound on derivatives: does it exclude every conserved self-source with more
than two derivatives in a stated class? (4) Read the D = 4 part of the published paper (not reached today).
Thread 2. The premise list with exact checks per premise and per reading (not built today), restricted to what
B's entity does not already prove.

## Decisions for Leon

1. Store the irreducibility of the storey's helicity modules (after a proof with a check)? It is the one
   statement about the storey that the (SQ) comparison needs. Recommendation: yes, as a clause of the stored
   conformal-energy result or a small companion.
2. Conventions: record the rule "unit of a one-particle space of positive energy = +I_4 on positive helicity,
   -I_4 on negative helicity" (item 3 above)? Recommendation: yes; it is already what the photon modes do.
3. Whether (SQ) is worth completing before the storey premise of day 1 (decision 1 there) is taken: after
   today the remaining gap on the field side is small ((H1), (H2), (H4) are finite or standard); (H5), the
   existence of states, is untouched and is the premise itself. Recommendation: complete (H1) and the explicit
   map on one more day, then decide the storey premise.
4. Import Mack (1977) on the unitary positive-energy representations of the conformal group, after reading, so
   that (H4) becomes a cited Fact? Recommendation: only if the closed Gram formula is not proved in-house.
5. I2: whether "no helicity flip in a plane-fronted background" is to be pursued as a named candidate for
   (Q'). Recommendation: one more day's test before naming it.
6. Reword the campaign log's (SQ) step (item 5 above). Recommendation: yes.
