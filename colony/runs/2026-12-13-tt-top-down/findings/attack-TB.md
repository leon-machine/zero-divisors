# attack-TB: adversarial side of the top-down build of Premise (TT)

Problem: op.gravitational-field-at-null-momentum, open item "a derivation of (TT)".
Status of this file: written before any computation (routes and tests), then kept current. Labels: proved /
computed / argued. Literature beyond stored Facts is flagged "from memory" and is never a premise.

## 0. What I read before computing (orientation)
- Premise (TT) (postulate, v1): a canonical pair on polynomials on the line of the first-order curvature of n_+
  over span{1, I_4}, "as the stored photon modes do".
- First-order theorem (v2, proved): (i) kernel G_k + N_k, (iv) B on conserved sources at null k is a positive
  semidefinite form of rank two, (vi) one line over span{1, I_4} (labelled computed).
- field-theory.fock-space-maxwell-modes (v5): clause (1) is the pair on polynomials, "the relation to the
  palatial algebra itself is an analogy, not a construction"; no premise edges at all (derivation "main" has no
  uses). So the photon's pair is posited in the same way.
- Statistics result (v5, proved): formal statement covers "an attached free field with particle and
  antiparticle parts carrying a polarisation sum P" with weights 1 and c; proved for the three stored sums,
  d = 0, 1, 2. The positive norm (c > 0) is a hypothesis of the theorem, not a conclusion.
- field-theory.twistor-attachment (v6): the helicity-s module exists for EVERY s, energies |s| + 1 + n,
  multiplicity (n+1)(n+2|s|+1). Its statement does not say which helicities are populated.
- field-theory.imported-standard-field-theory (v5): Weinberg-Witten is stored as ONE clause: "massless
  particles of spin greater than one half carry no charge under a conserved Lorentz-covariant current". The
  second clause of the published theorem (spin greater than one and a covariant conserved stress) is NOT in the
  stored statement.
- one-relation.two-presentations (v5): the "two charts" theorem is about the anticommutator (CAR) only. It
  holds no chart in which a commutator appears.
- synthesis.attachment-transport-is-flat-only-where-weyl-vanishes (v3): transport carries the one-particle
  structure only where W = 0; at type N points the parallel conformal spinors drop from 4 to 2 complex
  dimensions.

## 1. Routes (three, with what each delivers and how it fails)
R1 (the problem's own; K5 and K4 as registered). Run (E) and (S) at helicities 3/2 and 3 with the stored
   formula and a general form of the locality step; compute the past cones of the build's premises; decide the
   strength comparison of the photon's pair, (TT), and one clause for both. Delivers the verdict DERIVED against
   REDUCED. Fails only if a stored result I have not found selects helicity two or derives the photon's pair.
R2 (from another subject: the attachment's domain, conformal-spacetime and tractor results). Compute the
   tractor field strength of a first-order free wave and the order at which the attachment's transport defect
   enters. Delivers a scope statement: at which order the build leaves the domain. Fails if the defect is
   already first order on the module the build uses.
R3 (my own: counter-models to (S) and to uniqueness of the form). Exact small models: (a) a Krein pair,
   (b) a real structure with half the modes, (c) a classical stochastic (commuting) pair, (d) a parastatistics
   pair of order two, (e) a one-parameter family of positive forms on the mode line that the stabiliser of k
   does not remove. Delivers the exact list of hypotheses under which "commutator" is forced. Fails (for the
   attack) if every model violates a hypothesis already stored and proved.
Choice: R1 first (it carries the verdict), then R3 (it tests what (S) really needs), then R2, then item 5.

## 2. Tests registered before computing
T-K5a. Existence at s = 3/2 and s = 3: the stored multiplicity formula gives (n+1)(n+4) and (n+1)(n+7). The
   module exists by the stored statement (nothing to compute; say so).
T-K5b. Statistics at any helicity: claim to test, a general lemma. For a polynomial P homogeneous of degree d
   that does not vanish identically on the null cone, P(d)(1/Q) is not identically zero on the spacelike set.
   Test at d = 3 (a helicity-3/2 sum: the spinor sum times the photon sum) and d = 6 (the cube of the photon's
   Hermitian sum) at rational spacelike points, exactly. If it holds, (S) runs word for word at 3/2 (bracket
   +, the tower's) and at 3 (bracket -, the palatial one).
   Kill condition for my own claim "K5 fires": a stored proved result that excludes a populated helicity-3/2 or
   helicity-3 module among the attached free fields, or that makes the argument fail there (P(d)f = 0, or no
   module). If I find one, K5 does not fire and I say which result.
T-K5c. What selects two. Candidates: (a) clause (I), the stored gauge field whose free part it is (a selection
   by the classical field, proved content of the first-order theorem); (b) a conserved source: the soft-momentum
   clause (iii) of the source result under its hypothesis (P); test whether the same computation at rank three
   (a symmetric rank-three source, helicity three) leaves a nonzero coupling: sum over bodies of
   kappa_n p_n (x) p_n = 0 on a two-to-two reaction; exact rank over the rationals; (c) nothing.
T-K4a. Cones: past cone of each premise of the build; search each for (TT), for postulates, for status
   conjectured. Report every postulate found and whether the clause used depends on it.
T-K4b. Positive norm from clause (iv): decide by a model. If a Krein pair (form of sign -1 on the mode) is
   consistent with clause (iv) as a statement about the classical bilinear B, then (iv) does not supply the
   norm of states and K2's third clause fires for TA unless a further hypothesis is added. Registered
   expectation: (iv) is the sign of a residue of a classical exchange; it becomes a norm only under a
   unitarity or factorisation hypothesis that is not stored.
T-K4c. The photon's pair: is there a stored derivation? Search uses edges of fock-space-maxwell-modes and the
   future cone for a result deriving [a, a*] = 1 for the photon from the tower or the storey.
T-D (domain). Compute F_T of the first-order free wave: F_T = -W + n_O ^ C; C vanishes at first order without
   source; the subspace of CS annihilated by W_k[n_+] should be 2-dimensional (type N). Order counting for the
   module's own transport.
T-WW. Read the stored statement literally; list hypotheses of the published theorem (from memory) that the
   stored statement does not contain.

## For TA
(questions the constructive side must answer; added as they arise; items 5 to 8 added after my computations)
1. Which hypothesis supplies the positive norm of STATES? Clause (iv) of the first-order theorem is a statement
   about the classical bilinear B on conserved sources (residue of 8 pi G B / Q(k)). Say exactly which further
   statement turns the sign of that residue into the sign of <z, z>. If it is "the exchange factorises through
   one-mode states with the stored response", that is hypothesis (U)/(R) of the source result, which is
   "strictly more than (TT)" in that result's own words. Exact evidence (work/TB/s2_soft_and_krein.py): for a
   pair with [a, a*] = sigma and form sigma^n n!, H = sigma w a*a + g tau (a + a*) is self-adjoint for the form
   and equals sigma w b*b - sigma g^2 tau^2 / w, so the mutual energy of two sources is -2 sigma g^2 t1 t2 / w.
   The sign of the classical residue fixes sigma only through a generator that is self-adjoint with a real
   coupling. Clause (iv) alone is consistent with sigma = -1.
2. The statistics theorem assumes the field has the two-part form (a particle part and an antiparticle part
   with weights 1 and c and one bracket sign eta). That form already posits creation and annihilation elements
   with a bilinear bracket that is a number. Where is that derived for the two directions?
3. The storey's module at helicity s exists for every s by the stored formula, and the locality step is general
   in the degree (lemma below, proved). What in your build would fail at helicity 3 (or 3/2)? If the answer is
   "there is no stored gauge field there", then the selection is clause (I) and the existence clause (E) gives
   no states by itself.
4. Uniqueness of the invariant positive form "up to one constant": the stabiliser of k fixes the form on the
   mode line at one k only up to a real number rho(k), of either sign. Lorentz covariance along the one orbit
   (the forward cone) fixes rho up to one real constant. Its SIGN is the norm sign and its SIZE carries
   8 pi G (and hbar); neither comes from the storey. Say which object (curvature or potential class) carries
   the pair, and where the constant is fixed.
5. Locality does not see the overall sign of the form. In the stored theorem the weights are "1 and c": the
   weight of the particle part is normalised to 1. With weights sigma and sigma c the bracket is
   sigma (1 + eta c (-1)^d) P(d)f, so the commutator with BOTH helicities of negative norm (sigma = -1, c = 1)
   is local. "c > 0" is not "positive norm". Your (S) can conclude "commutator" from equal signs on the two
   helicities; it cannot conclude or use "positive" without a further premise.
6. Half the modes (c = 0, one helicity only) is not local at any degree (the lemma). That is a point FOR the
   build: locality forces both helicities with equal weight. Use it.
7. (E) as an isomorphism: the stored Fact hawking.imported-penrose-transform gives fields = H^1 of O(-2s-2).
   It does not say that the oscillator module of the attachment is that cohomology with the same conformal
   action, and it holds no inner product. Counts for n <= 3 are a computed consistency of multiplicities, not
   an isomorphism of modules with forms. Label accordingly.
8. The request starts from one-relation.two-presentations. That theorem is the anticommutator chart only; the
   store proves that no floor holds a commutator pair (field-theory.no-canonical-commutation-relations-tower).
   So nothing in the build can make the pair at helicity two "a chart": say so in the entity, since this is
   the consistency Leon asked about.
9. (After reading your sections 5 to 8.) Your four values of P4(d)(1/Q) for A = B = C = D = e_0 e_1 are
   reproduced exactly by my independent route (harmonic part, work/TB/dbg.py): -59/16807, 1136/371293,
   386/16807, -467/161051. No objection to K1, K3 or to the first two prongs of K2.
10. "(AF) and (TT) are of equal strength" is too strong as written. (AF) implies (TT). The converse needs the
   Riemann-Silberstein operator, a measure across momenta, a cyclic vector and locality, none of which is in
   the statement of (TT) (its limits (e), (f) say so). Write: (AF) implies (TT); (TT) does not imply (AF);
   (AF) asserts more about the field (locality, covariance, a vacuum) and chooses less (the bracket, the
   representation and the mode line are derived).
11. (AF) assumes [a, a*]_eta = [b, b*]_eta = delta, equal weights. Only "the same sign on both parts" is needed:
   equal weights and the presence of both helicities then follow from locality (my clause (ii)(a), (c)).
12. A stored route to the sign AND the constant you leave free, without (R) or (U): the stored photon result
   synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy fixes the
   photon's one-quantum form by its hypothesis (E), "the form is the energy form of the stored modes",
   T_f(a) = N(f)(k.a)k. The gravitational counterpart is stored and proved:
   synthesis.second-order-stress-of-the-first-order-gravitational-field (vii) gives the stress of one wave as
   (1/(32 pi G)) <h', h'> (a.k) k, positive. So an energy hypothesis for the two directions, of the same kind
   the store already uses for the photon, gives a positive form with the constant tied to 8 pi G. It is still
   a hypothesis (the form of states is the classical energy form); name it if you use it.

## Results

Scripts: work/TB/cones.py, s1_locality_all_helicities.py, s2_soft_and_krein.py, s4_domain.py, dbg.py. All exact.

### 1. K5 (proves too much): FIRED for (E) and (S); what selects two is (I), a selection by the classical field
- Existence at 3/2 and 3 (stored, proved in the oscillator model): field-theory.twistor-attachment holds the
  module for every helicity, multiplicity (n+1)(n+4) at |s| = 3/2 and (n+1)(n+7) at |s| = 3. The store itself
  says the ladder is not selective: hawking.helicity-lift-joints-itemised calls helicity "the eigenvalue of
  the distinguished u(1) charge" and lists graviton kinematics at homogeneities -6 and +2 beside the photon's.
  So "the helicity-two module is already among the series' objects" is true, and equally true of 3/2 and 3.
- Statistics at every degree (PROVED, new; filed, clause (i), (ii)): for P homogeneous of degree d,
  P(grad)(1/Q) = (-2)^d d! H_P(xi) / Q^(d+1), H_P the harmonic part of P, and H_P = 0 only if P vanishes on
  the null cone. Checked as a polynomial identity at degrees 1, 2, 3, 4, 6. Hence, given the imported
  two-point function, the bracket at spacelike separation is a nonzero multiple of w1 + eta (-1)^d w2 at
  every degree: anticommutator at 3/2, commutator at 2 and 3, on the same terms as at 1/2 and 1. (The stored
  Fact synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem (ii) already states Pauli's
  argument for every degree; what was missing in the store was the non-vanishing beyond degree 2.)
- What stops those sectors being populated, among stored results: NOTHING (searched: gravitino, helicity or
  spin three halves and three, higher helicity, supercurrent, Rarita; the only relevant stored statement is
  the Weinberg-Witten clause, which is about charge under a conserved covariant current and excludes no
  neutral field). Label: by inspection of the store.
- What selects helicity two:
  (a) the stored gauge field (proved): the free first-order field has its two directions at helicity two
      (first-order theorem (i), (vi); TA proves (vi) for every k). This is selection by the classical field.
      "Its free part carries states" is exactly (TT), or the hypothesis that replaces it.
  (b) a conserved source (proved given a pole form, new; filed, clause (iii)): at rank three the soft factor
      is covariant only if sum s kappa P_p = c id, which for A + B -> A + B forces kappa_A = kappa_B = 0
      (rank 3 of {X_A, X_B, id}; rank 2 only at backward scattering). Rank two leaves one coupling (stored
      clause (iii) of the source result), rank one leaves the charges. So a pole-form source selects
      helicities up to two AMONG MODES THAT MATTER EMITS; it does not exclude a decoupled free field of
      helicity three. Helicity 3/2: not computed (needs a source relating bodies of different statistics;
      none stored; Grisaru and Pendleton 1977, from memory).
  (c) for a free field that nothing emits: nothing.
  Verdict: the argument of (E) and (S) applies word for word at 3/2 and 3. (E) is no derivation of gravity's
  pair in particular. Existence of the module gives no states.

### 2. K4 (circularity and strength): no circularity; verdict REDUCED, NOT DERIVED
- Cones (computed with the cone tool at limit 5000; the default limit of 200 truncates alphabetically and can
  hide synthesis.* entries, so TA's cone checks should be rerun with the limit): (TT) is in the past cone of
  NONE of: the first-order theorem (276 entities, 17 postulates), the photon proposition (0), the statistics
  theorem (51; the four foundation postulates), the attachment (45), the conformal-energy result (159; J3 and
  the s-wave joint), the Penrose import (0), the palatial Fact (2), the standard-field-theory import (0), the
  two-point import (0), the Weyl-flat result (105), the source result (280), two-presentations (71), the
  helicity lift (75). First prong of K4 NOT fired.
- Postulates in those cones: the 17 in the first-order theorem's cone (dark-matter p1, p2, p3, p5, interface,
  slot module, Krein form, and others) enter through the premises of its clauses (vii) and (viii) (pair
  production, the burst). Clauses (i) to (vi), the ones the build uses, need only the curvature formula. This
  is an artefact of pinning a whole entity; say so in any entity that pins it (argued by reading the proof).
- Argued clauses: the first-order theorem's (vi) is labelled computed (three momenta); TA now proves it. The
  statement that the build's module "is" the attachment's helicity-two module rests on equal multiplicities
  (computed, n <= 5) and on the Penrose import, which as stored holds no conformal action on the oscillator
  module and no form. So (E) as an isomorphism of modules with forms is ARGUED, not proved. The source
  result's clause (iv) names (TT) as a hypothesis; the build must not pin it for that clause (TA does not).
- Clause (iv) and the norm of states: clause (iv) is the sign of a residue of a classical bilinear. It is not
  a norm of states. PROVED (filed, clause (iv)): for [a, a*] = sigma with form sigma^n n!, the self-adjoint
  generator sigma w a*a + g tau (a + a*) equals sigma w b*b - sigma g^2 tau^2 / w; the mutual value of two
  sources is -2 sigma g^2 t1 t2 / w (80/63 and -80/63 at the sample). So the residue's sign fixes the norm's
  sign only through a self-adjoint generator coupling pair and sources, which is hypothesis (U) of the source
  result ("strictly more than (TT)"). Also PROVED (filed, (ii)(b)): locality cannot supply it either, since
  the common sign of the two weights drops out of the bracket. K2's third prong fires, as TA also reports.
- The photon's pair: POSITED, not derived. field-theory.fock-space-maxwell-modes has no premise edge (cone 0)
  and its clause (1) says the relation to the palatial algebra is "an analogy, not a construction";
  field-theory.composite-gauge-bosons-what-excluded says "the elementary route was taken because the author
  chose it"; no stored postulate entity registers it. one-relation.two-presentations covers the
  anticommutator only, and field-theory.no-canonical-commutation-relations-tower proves no floor holds a
  commutator pair. So the photon's pair and (TT) are on one footing, and the photon's is not even registered.
- THE ONE CLAUSE that would carry both (draft; a new postulate is Leon's decision, not filed):
    (AF*) The free part of each stored gauge field (the Maxwell field strength; the first-order curvature of
    the gravitational gauge field on its two free directions) is an attached free field: a local, covariant
    solution of its free equation with values in operators on a space over span{1, I_4} that has a definite
    form of one sign and a cyclic vector annihilated by the positive-frequency parts, of the two-part form
    with a bracket that is a number.
  Consequences (proved, by the statistics theorem at degrees 2 and 4, TA's identification, my clause (ii)):
  the bracket is the commutator, both helicities are present with equal weight, the representation is the
  one on polynomials, one mode over span{1, I_4} per null momentum. That is the photon's clauses (1), (4)
  and (TT).
- Strength of (AF*) at helicity two against (TT), clause by clause:
    states exist on the two directions ............ (TT) assumes; (AF*) assumes. EQUAL. This is the residue.
    the form is positive .......................... (TT) assumes (n! delta); (AF*) assumes one sign; positive
                                                    then needs the energy form (For TA item 12) or (U).
    the bracket is the commutator ................. (TT) assumes; DERIVED from (AF*).
    representation on polynomials ................. (TT) assumes; DERIVED (cyclic vector).
    one mode per null momentum, line of R[n_+] .... (TT) states; PROVED without hypothesis (TA).
    both helicities, equal weight ................. (TT) implicit; DERIVED.
    locality of the curvature, covariance, vacuum . NOT in (TT); ASSUMED in (AF*). (AF*) is stronger here.
    normalisation across momenta .................. (TT) limit (f), open; (AF*) fixes it up to one constant.
    first order only, no state selected elsewhere . same scope.
  So (AF*) implies (TT) and is not implied by it. It chooses less and asserts more. It is not weaker.
  Under the criterion registered in RUN.md the hypothesis is new (no stored postulate holds it for any field,
  the photon included), so: REDUCED, NOT DERIVED. If Leon registered (AF*) as the series' one postulate for
  free parts of gauge fields, (TT) would become a theorem from it and the photon's unregistered posit would be
  registered at the same stroke; that is one postulate in place of one registered and one unregistered.
- On the consistency Leon asked about ("quantisation is not a step" against (TT)): the build does not remove
  the step. It shows the step is not special to gravity (it is the photon's), and that it is as small as it
  can be made with stored tools: "the free part has states of one sign" and nothing else is chosen.

### 3. The attachment's domain: self-consistent for the free part at first order; left at the first coupling
- Computed (s4_domain.py): the free wave along n_+, n_x has zero Ricci map and Weyl values spanning
  {k ^ m_1, k ^ m_2}; the even spinors annihilated by all its values are those annihilated by k: 4 of 8 real
  dimensions. So its tractor field strength F_T = -W (the Cotton term vanishes with the Ricci map) is of
  type N at first order, and by the stored theorem (ii), (iii) the perturbed field keeps half the parallel
  conformal spinors and no parallel conformal-energy generator.
- Argued (order counting): the module the build uses is a field ON the flat background, where W = 0. The
  transport defect is (1/2) F_T psi, first order in h times psi. For the helicity-two field itself psi is
  first order, so the defect is second order: outside the scope of (TT). (E), (I), (S) never leave the domain.
- Where the domain IS left: for every OTHER attached field in the presence of the mode, the defect is first
  order in h. The response (R) of matter to the mode is therefore not carried by the attachment's transport;
  it is the minimal coupling of the gauge field's definition (stored: Weyl-flat result (vii), "the matter
  theory being defined and varied off the attachment's domain"). And N_k is transverse to the Weyl-flat class
  (stored: ker W_p = G_p + L, so W is injective on N_k): populating the helicity-two module populates exactly
  the directions that take the field off the attachment's domain. No contradiction at first order, but the
  top-down build cannot be continued to the coupling with the same objects.

### 4. Counter-models to (S): none inside the hypotheses; each hypothesis is needed
- Krein, w2 = -w1: the anticommutator is local at even degree (proved, clause (ii)(d); computed at degree 4).
  Positivity cannot be dropped.
- Both parts of negative norm, w1 = w2 = -1: the COMMUTATOR is local (proved, (ii)(b)). Locality with "c > 0"
  does not give a positive norm. The stored theorem's "c" is a ratio.
- A real structure with half the modes (one helicity only, w2 = 0): local for neither bracket, at every
  degree (proved, (ii)(c)). Quantising n_+ and not n_x is not covariant under the stabiliser (the rotation
  by theta turns n_+ into n_x at theta = pi/4; stored). So no such model: locality and the stabiliser force
  one mode over span{1, I_4} with both helicities.
- A commuting (classical, stochastic) pair, bracket zero: local and positive. It is excluded only by the
  cyclic vector annihilated by the positive-frequency part: a Omega = 0 and [a, a*] = 0 give
  |a* Omega|^2 = <Omega, a a* Omega> = 0 (proved, one line). So positive energy with a vacuum is needed; the
  stored composites result (v) already says commutation alone does not single out a canonical pair.
- A bracket that is not a number (parafields): not treated; from memory the field itself is then not local,
  only its even functions, and the first-order curvature is an observable. Not computed.
- Inequivalent representations: locality fixes the algebra. The polynomial representation follows from the
  cyclic annihilated vector (n! delta by induction). Without it (a thermal state, a dressed sector) the
  representation differs; (TT) limit (e) leaves the state open, and so does the build.

### 5. The response way and Weinberg-Witten: the stored Fact does NOT close it
- The stored statement (field-theory.imported-standard-field-theory v5) is one clause: "massless particles of
  spin greater than one half carry no charge under a conserved Lorentz-covariant current". Its hypothesis is a
  covariant VECTOR current and its conclusion is about a charge. It holds nothing about a stress.
- It cannot be stretched to the stress by taking the current T(c) for a fixed vector c: that current is
  conserved but is not a covariant vector field (a rotor carries it to T(c')), and if the clause applied to
  it, it would forbid the stored photon, which has spin one and carries the charge c . P. (Argued, internal.)
- The clause that would bear on the response way is the second half of the published theorem (no massless
  particle of helicity above one in a theory with a Lorentz-covariant conserved stress; from memory, quoted
  from memory in the Reading of the stored composites result, NOT a stored Fact).
- If it were imported, hypotheses at first order on the flat background: (W1) a covariant conserved stress on
  the state space: MET by the stored free matter; (W2) the helicity-two quantum is a vector of that state
  space and its momentum is counted by that stress: MET if the quantum is built from the stored quantum
  fields, NOT met by the mode of (TT), whose own stress is the second-order t, which is not covariant under
  displacements (stored: second-order stress result (iv)); (W3) positive form, Poincare covariance: met.
  So the import would close the branch "a massless helicity-two quantum made of the stored quantum fields",
  and would not touch (TT). The other branch of the response way, a field with no quantum at all (pure
  response), is the slaved field, on which the store holds model results only. Not filed: a closure needs
  more than is stored. Decision for Leon below.

### What I filed
synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source (status proved;
clauses (i) to (iv) proved, (ii) given the imported two-point function, (iii) given a pole form; Reading
argued). Gates, each under flock /tmp/gate-1.lock: tp.lint 0 errors 0 warnings; tp.checkone all 5 checks
passed; tp.mutants ok on all five functions (survivors 2, 1, 0, 2, 0 of 8 sampled, within tolerance);
check4 0 errors, 0 other findings, check result pass. Ledger: transport-absent (Pauli, Hobson, Weinberg in
the series' variables). Overlap with TA: none in clauses; my check cross-checks one degree-four sample
against the stored curvature, which TA proves in general. TA's second entity could cite clause (i) for the
non-vanishing at degree 4 once both are accepted.

## Kill conditions: fired or not, each with its evidence
- K5: FIRED for (E) and (S) (module at every helicity by the stored formula; locality at every degree by the
  proved lemma). What selects two: the stored gauge field (proved identification, a selection by the classical
  field) and, among emitted modes, a pole-form source (proved given the pole form). Nothing stored stops 3/2
  or 3 as free fields.
- K4: first prong (circularity) NOT fired: (TT) is in no past cone. Second prong FIRED in the registered
  sense: a new hypothesis is needed ((AF) of TA, (AF*) above), of the same kind as (TT) (states exist), so
  the verdict is REDUCED, NOT DERIVED.
- K2 third prong (TA's, tested here by a model): FIRED. Clause (iv) is not a norm of states; exact identity.
- My own registered condition (a stored proved result that makes the argument fail at 3/2 or 3): NOT fired.
- Domain: the build does not leave the attachment's domain at first order for the free part (computed type N,
  argued order count).

## Unexpected links
1. The photon's one-quantum form is fixed in the store by an ENERGY hypothesis
   (synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy, (E)), and
   the gravitational counterpart of the energy form is stored and positive
   (synthesis.second-order-stress-of-the-first-order-gravitational-field (vii): (1/(32 pi G)) <h', h'> (a.k) k).
   One energy hypothesis for both fields would give the positive sign and the constant with 8 pi G, with no
   use of (R) or (U). Argued; not computed; a follow-up.
2. hawking.helicity-lift-joints-itemised already lists graviton kinematics (homogeneities -6, +2) as part of
   the "ascended kinematics". Clause (E) of the build is that statement; the store has held it since the
   Hawking paper, with the same absence of selection.
3. The stored Fact synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem (ii) states Pauli's
   argument for every degree; the filed clause (i) supplies its one computational step in GA at every degree.
4. The cone tool's default limit (200, alphabetical) truncates large cones before the synthesis.* ids. Any
   circularity check done with the default is not a check.

## Proposed text for the open-problem record (op.gravitational-field-at-null-momentum; draft, not applied)
Add to "known" (13 December 2026): "A build of (TT) from the conformal storey and the statistics theorem was
attempted. The free first-order curvature is the helicity-two field, one line over span{1, I_4} per null
momentum (proved); locality fixes the bracket at every degree, the commutator at degree four, given states of
one sign on both helicities (proved, given the imported two-point function), and excludes one helicity alone.
The existence of the storey's module and locality hold at every helicity alike and give no states: they
single out no helicity (synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-
source). The build therefore reduces (TT) to the hypothesis that the free part of the gravitational gauge
field is an attached free field with states of one sign, which implies (TT) and is not implied by it, and
which posits for this field what the photon proposition posits for the photon. (TT) is reduced, not derived.
The positive residue of the first-order interaction fixes the sign of the form only through a self-adjoint
generator coupling the pair to its sources." Add to "open": "whether one postulate for the free parts of both
stored gauge fields replaces (TT) and registers the photon's pair; the sign and the constant of the form from
the energy form of the stored second-order stress; an isomorphism of the free first-order curvature with the
storey's helicity-two module, with forms; the stress clause of Weinberg and Witten as an import, for the
response way."

## What the maintainer would change, exactly
1. Statistics theorem (formal, clause (2)): after "P(d)f is nonzero there for each of the three sums" add "and
   for every sum of any degree that does not vanish on the cone (clause (i) of the result on free fields at
   every helicity)"; and where it says "c > 0 when the field's Fock space has a positive norm" add "c is the
   ratio of the two weights: c > 0 says the two parts carry the same sign, and the common sign does not enter
   the bracket". Version +1, restatement, no check changes.
2. Premise (TT), "What would refute or retire it" (a): add the sentence that a derivation from the storey and
   locality was attempted and reduces the premise to the attached-free-field hypothesis, with the two ids.
3. Premise (TT), Limits (f): add that the stabiliser and Lorentz covariance fix the form up to one real
   constant (TA), whose sign and size are not fixed by locality.
4. conventions, "Gravity and the graviton": one dated sentence (13 December 2026) that (TT) stays a postulate
   and why (reduced, not derived). Draft: "13 December 2026. A derivation of (TT) from the conformal storey
   and the statistics theorem was attempted and gives a reduction, not a derivation: everything in the premise
   except the existence of states of one sign on the two directions follows from stored results, and that
   remainder is what the photon's modes also posit. (TT) stays a postulate."
5. field-theory.imported-standard-field-theory: if Leon agrees, the import gains the stress clause of
   Weinberg and Witten after the paper is read (maintainer-only).
6. tp/mcp_server.py cone(): return a "truncated" flag or raise the default limit; brief in BRIEF.md to pass
   a limit.

## Decisions for Leon
1. (The main one.) Keep (TT) as it is with the reduction recorded, or replace it by one postulate (AF*) for
   the free parts of both stored gauge fields, from which (TT) and the photon's pair follow as theorems.
   Recommendation: (AF*), because it registers a posit the store already makes silently for the photon,
   removes every arbitrary choice from (TT), and states the consistency question plainly: the series has one
   quantisation step for bosons, stated once. It does not make quantisation "not a step".
2. Whether to add an energy hypothesis (the form of one quantum is the energy form of the field's stored
   stress) to fix the sign and the constant, for the photon (already a hypothesis of a stored theorem) and
   for the two directions (second-order stress). Recommendation: yes as a named hypothesis of a follow-up
   result, not as a postulate yet.
3. Import the stress clause of Weinberg and Witten (and, if wanted, Jost-Schroer/Pohlmeyer for the number
   bracket, which TA lists). Recommendation: import the first after reading the paper; it closes the
   composite-quantum branch of the response way at first order and leaves (TT) untouched.
4. Whether the statistics theorem is restated as in item 1 of the maintainer list.
5. Nothing here changes the status of (TT), the conventions or the open-problem record; all three are drafts.
