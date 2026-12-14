# Attack B (cross-pollinating and adversarial), run 2026-12-14-daily

Status of this file: written before any computation (routes, choices, tests of the kill conditions), then
kept current. Labels: proved / computed / argued / conjectured. Literature is prior art, flagged "read in
this session (what was read)" or "from memory".

Read before writing: colony/BRIEF.md, colony/POLICIES.md, RUN.md of this run, the conventions (all
sections), CONTRIBUTING.md and docs/CONTRIBUTING-rules.md, the format model entity, the three open-problem
records, and for I2 the three stored theorems on additive weights (two modes, size four and up, even
projectors) with their proofs, and the recording premise.

---------------------------------------------------------------------------------------------------------

## Pre-registration (written before computing)

### I2. Flag-sector frequencies (K2.2, K2.4, and the adversarial reading of K2.3)

Setting fixed now. Cl_Q(n,n), generators e_j (square +1), f_j (square -1), adjoint the blade inverse.
V+ = span(e_j), V- = span(f_j). A mode is a pair (u, u') with u in V+, u' in V-, Q(u) = -Q(u') = c != 0;
its ladder pair is w = (u + u')/2, w^dagger = (u - u')/2 and its number projector is
p = (1 + u u'/c)/2. A flag is n pairwise orthogonal modes. Its sector projectors are the products of
p_i or 1 - p_i over all modes (atoms) and their sums (coarse sectors).

Routes.
 R1 (the problem's own): prove (a), (b) at three modes and quote the stored theorem. This is A's.
 R2 (from another subject, the spinor geometry of the store's tower floors and triality): at four modes
    the vacua are the null rays of an invariant quadratic form beta on a block. Use the grade structure of
    the algebra: a flag-sector projector is a product of factors (1 +- u u'/c)/2, each of bidegree (0,0) +
    (1,1) in (V+, V-). So every flag-sector projector lies in the balanced part, the sum of the bidegrees
    (k,k). The self-adjoint even elements have bidegrees (k,l) with k - l divisible by 4. At three modes
    that is the balanced part only; at four modes it also holds e1e2e3e4 and f1f2f3f4. This is the lead
    of the orchestrator in grade form (B = e1e2e3e4), and it gives the lead for every n >= 4.
 R3 (my own): existence by gluing. Fix one mode; the flags through it are the flags of three modes in each
    occupation sector of that mode. So a weight restricted to them is a quadratic form on each of the two
    four-dimensional sectors (given the three-mode theorem). Glue the quadratic forms over all modes: the
    cross term is a function on incident pairs (a, b), a in L, b in L*, b(a) = 0, linear in each argument
    on the other's annihilator; show it is bilinear modulo the pairing (over Q: a derivation of Q is zero).
Choice: R2 for K2.4 second prong (non-uniqueness), R3 for the first prong (existence), with exact checks.
 Tests registered.
 T2.1 Exact rank over Q of the span of flag-sector projectors of a finite family of rational flags at
      three modes (expect 20 = all self-adjoint even elements) and at four modes (expect 70 of 72; if 72,
      the lead is wrong; if below 70 on a large family, the span is smaller than the balanced part and
      the non-uniqueness is larger).
 T2.2 <B P>_0 = 0 for B = e1e2e3e4 and every sector projector of the family; rho = 1/16 + c B fails
      positivity for |c| > 1/16 while all flag-sector weights are those of the trace. If this holds,
      K2.4 second prong FIRES (flag-sector frequencies do not fix the state at four modes).
 T2.3 Existence: either a proof by R3, or a counter-model by exact linear algebra on a finite family:
      the space of additive context-independent functions on the atoms and coarse sectors of the family,
      against the restrictions of linear functionals. On a finite family extra solutions are expected
      (too few constraints), so a finite family can only refute a proof step, not prove existence.
      K2.4 first prong fires only if a non-negative additive function on ALL rational flags is shown not
      to be the restriction of a state. The sign: non-negative on the null rays of beta gives a positive
      rho + cB only through a lemma on two quadratic forms (Finsler's; from memory), to be labelled.
 T2.4 K2.2: read the proofs of the stored theorems and list what they use. Registered question: is
      additivity on the atoms of each flag enough, or is a context-independent weight on a coarse sector
      (the two parity projectors (1 +- Gamma)/2) needed? Test: at three modes, is the odd-block frame of
      a flag determined by its even-block frame? If yes, atom-level frame sums only constrain the sum of
      the two block functions, and a non-linear non-negative counter-family exists.
 T2.5 K2.3 (adversarial): the wording of one-relation.recorded-sectors-superselected-premise.

### I3. The bracket on the conformal spinors (K3.1, K3.2, K3.4; circularity K3.3; hypothesis (AF))

Routes.
 R1 (the problem's own): invariant forms on CS, two lifts, positivity selects. A's.
 R2 (from the entanglement results): the store's own positivity, Premise (P), is positivity for the adjoint
    of a split, which is not invariant under boosts. Test the anticommutator lift against THAT positivity.
 R3 (my own): representation theory. The anticommutator lift is a simple finite-dimensional algebra, so
    every module is a multiple of one finite module; the trace of a generator of a simple algebra on a
    finite module is zero; a boost has real eigenvalues there. Then look for the ways out: a module that
    is not irreducible for the algebra generated by CS (a tensor factor carrying its own conformal
    action), an adjoint that does not map CS to CS, and relations that are not number-valued (trilinear
    relations of para-statistics, the Green ansatz).
Choice: R3 with R2 as the scope test.
 Tests registered.
 T3.1 (K3.1) Obstruction A: on a module with a positive definite form for which conformal generators are
      skew and the adjoint maps CS to CS, covariance forces the adjoint on CS into the commutant
      span{1, right I_6}, hence to +-1, and then x^2 = Re<x,x> < 0 for some x contradicts positivity.
      Obstruction B: on the irreducible module the conformal energy has trace zero, so it is not positive.
      Counter-model sought: (1) the positive form of a split (exchange of creators and annihilators on the
      negative part): positive definite, conformal action not trivial, invariant only under the compact
      subalgebra: K3.1 FIRES for positivity of the kind (P), and does not for invariant positivity.
      (2) a module S (x) M with M a positive-energy module on which CS does not act: is the sum action
      unitarisable with positive energy? Exact test in the rank-one analogue (su(1,1) and a two-
      dimensional spinor space of signature (1,1)), by the Gram form on lowest-weight vectors. If yes,
      K3.1 FIRES unless irreducibility (the storey is generated by CS alone) or reality (adjoint maps CS
      to CS) is a hypothesis.
 T3.2 (K3.2) (1) Mixed bracket: the invariant form pairs Som with Spi; test covariance under the null
      translations. (2) Trilinear relations: with p anticommuting copies of the commutator lift (Green's
      ansatz) the sum of the copies obeys the trilinear relations of the commutator lift, the bracket of
      two sums is not a number for p >= 2, the form is positive and the energy is at least p. Exact test
      on a truncated module for one degree of freedom. If it holds, K3.2 FIRES: "the bracket is a number"
      is a hypothesis (order one), named.
 T3.3 (K3.4) Run the obstruction on the vectors of Cl(2,4) (form symmetric of signature (2,4), invariance
      algebra not compact): it says the Dirac module has no positive invariant form with the vectors
      self-adjoint or skew. Check against the store: the store claims no such form (the reversion form on
      CS has signature (2,2)); so the obstruction is true there and excludes nothing stored, PROVIDED the
      argument is "no positive covariant module", not "the relation is excluded". On tower planes and the
      stored fermions the form on the one-particle space is positive definite and the invariance algebra
      of the anticommutator is compact; second quantisation over a positive one-particle space admits both
      signs with positive covariant modules. K3.4 fires only if the argument as A states it excludes one
      of these.
 T3.4 (K3.3) cone at limit 5000 for the four entities named; look for Premise (TT), the palatial Fact,
      (P), the Krein premise.
 T3.5 (AF): read the stored entity; compare clause by clause.

### I1. Self-coupling in Gauge Theory Gravity (K1.4, K1.3)

Routes.
 R1 (the problem's own): polynomial density in (e, Omega), iterate. A's.
 R2 (from the store): the four stored models A to D and the stored classification of conserved first-order
    operators, used as counter-models of the iteration: model D's Theta is identically conserved and
    quadratic in the first-order field, so it is exactly an "identically conserved term" in the sense of
    the published objection; test whether it is the frame derivative of a cubic density (then the
    iteration with that term closes at second order on a different theory).
 R3 (my own): a second density with the same first-order equations inside the SAME variables and the same
    number of derivatives: the density with the pseudoscalar part of the curvature contraction added
    (in the literature the Holst term; from memory). In Gauge Theory Gravity it is the grade-4 part
    of the same product whose grade-0 part is the stored density. Test: same first-order equations after
    solving for Omega? Does the iteration close, and on which second-order theory?
Choice: R2 and R3, both by exact polynomial algebra at sample points; the reading of the four papers
first.
 Tests registered.
 T1.1 (K1.4) Theta of model D as the variation of a cubic density built from the first-order curvature
      (exact, on plane-wave samples in momentum space). If yes: K1.4 FIRES in the form "the iteration
      fixes the second order only up to identically conserved terms; what removes them is the bound on
      derivatives", which is K1.3(i) and (ii).
 T1.2 (K1.4) the pseudoscalar-part density: quadratic part, its first-order equations, and whether the
      cubic and quartic parts follow by the same rule. Outcome either way is a scope statement.
 T1.3 (K1.4) variables: with h-bar = id - f' in place of e = id + f the same density is not polynomial;
      the iteration then does not stop. Same theory, different end: this tests "dependence on the choice
      of variables".
 T1.4 models A, B, C against the iteration: by the stored clauses, with what is argued marked.
 T1.5 (K1.3) hypothesis list, each against the store, compared with (FS), (Q'), (C').

---------------------------------------------------------------------------------------------------------

## Results

### I2 results (scripts: work/B/i2_flags.py, i2_geom.py, i2_incidence.py, i2_three.py)

What the stored theorems need (K2.2; read in full: the two-mode theorem with its proof, the theorem for
every size from four, the corollary on even projectors, the recording premise).
- The base theorem (size four) uses exactly: a value on every rational ray of Q^4 and the same sum over
  every rational orthogonal frame. Its clause (i) says this is the same thing as an additive weight on all
  projectors. No rank-two projector needs a value of its own. No sign condition.
- The corollary on even projectors uses the base theorem on each block separately. So it needs, per block,
  values on all rational rays of the block and a constant sum over the frames OF THAT BLOCK.
- A flag fixes a frame in both blocks at once. Computed (i2_three.py): at three modes there is one linear
  map J from the even block to the odd block, unique up to scale, that carries the four even atoms of every
  flag to its four odd atoms (192 atoms of 48 flags tested; the space of intertwiners has dimension 1).
  Proved from it: additivity on the atoms of each flag constrains only g(r) = f_even(r) + f_odd(Jr). For
  any quadratic g with trace 1 and ANY function t on rays with values in [0,1], f_even = t g,
  f_odd(Jr) = (1 - t(r)) g(r) is non-negative, context-independent on atoms and additive on every flag,
  and is not linear on a block. So the flag-sector form must give a context-independent weight to one
  coarse sector, the parity projector (1 + Gamma)/2 (a sum of sectors of every flag). With that, the block
  sums are constant and the stored corollary applies, given A's (a) and (b).
- Verdict on K2.2: NOT FIRED in its registered wording (no projector outside the sector sums of flags is
  needed, and no additivity across flags), with one sharpening that A must state: weights on atoms alone
  are not enough; the parity sector needs its own context-independent weight (or: the function is defined
  on all sector projectors, coarse ones included, as a function of the projector).

Four modes (K2.4).
- Proved (grade argument, all n): a flag-sector projector is a product of factors (1 +- u u'/c)/2 with
  u in V+, u' in V-, so it lies in the balanced part, the span of blades with as many e's as f's. The
  self-adjoint even elements are the bidegrees (k,l) with k - l = 0 mod 4. For n = 3 these coincide
  (dimension 20). For n = 4 the self-adjoint even part has dimension 72, the balanced part 70; the two
  missing elements are B+ = e1e2e3e4 and B- = f1f2f3f4 (B+ = B- on the even block, B+ = -B- on the odd).
- Computed (i2_flags.py): rank of the span of the atoms of 144 rational flags at n = 3 is 20 = everything;
  of 256 rational flags at n = 4 (4096 atoms) is 70 = the balanced part exactly, of 72. <B+ E>_0 = 0 and
  <B- E>_0 = 0 on all 4096 atoms.
- Computed (i2_geom.py): on the even block B- is symmetric, squares to 1, has trace 0 and signature
  (4,4); x^T B- x = 0 exactly on the vacua (annihilator of dimension 4 at seven null samples, 0 at a
  non-null one). So the lead is right, and in grade form it is a two-line proof.
- Consequence, proved: for every functional omega on the even subalgebra, omega and
  omega + c<B+ .>_0 + c'<B- .>_0 have the same value on every flag-sector projector of every flag.
  With omega the trace state and c = 1/8 (c' = 0) the second is not positive (it takes the value
  1/16 - 1/8 < 0 on a rank-one projector of the even block) and all its flag-sector weights are those of
  the trace state, non-negative. With |c| < 1/16 both are states. K2.4, SECOND PRONG: FIRED. Flag-sector
  frequencies do not fix the state at four modes, and not at any n >= 4 (the same two elements, or any
  blade of bidegree (k,l) with k - l = +-4, exist for all n >= 4; at n = 5 the unseen part has dimension
  at least 20).
- Existence (K2.4, first prong). Proved, given the three-mode statement (H3) [every rational ray of a
  block of three modes is an atom of a flag, and an additive weight on the flag-sector projectors of three
  modes is linear on each block; this is A's (a) to (c)]: every additive, context-independent weight on
  the flag-sector projectors of four modes is the restriction of a linear functional on the even
  subalgebra, unique up to the two elements above. Proof sketch (route R3): for a mode w the flags
  through w are the flags of three modes, so the weight is a quadratic form q_w on U_w = ker w in the
  block (dimension 4, all of whose rays are vacua). Take L = U_w, L' = U_{w^dagger} (orthogonal complement;
  beta pairs them). A vacuum is a + b with b(a) = 0; for each rational 2-plane P of L, P + P^0 is U_{w''}
  for a rational mode w'' (computed on five planes, proved by the count of dimensions), so
  c(a,b) = q(a+b) - q_L(a) - q_L'(b) is bilinear on P x P^0. Hence c(a,.) is linear on every 2-plane of
  the 3-space a^0, so linear on a^0, and likewise in a. Lemma (proved over Q; the last step uses that a
  derivation of Q is zero, so over R it would need continuity or the sign): such a c is a bilinear form
  on L x L' modulo the pairing. Computed on a finite family (i2_incidence.py): on the 440 incident pairs
  with coordinates in {-1,0,1} the 1280 additivity relations leave a solution space of dimension 15
  = 16 - 1. So q is a quadratic form on the block modulo beta: 35 = 36 - 1 parameters per block.
- The sign. If the weight is non-negative, the quadratic form Q of the block is non-negative on the
  rational null vectors of beta, hence on the real null cone (rational points are dense on it). That
  there is then a real c with Q + c beta positive semi-definite is Finsler's lemma in its non-strict form
  for an indefinite beta (from memory; via the convexity of the joint range of two quadratic forms,
  Dines 1941, from memory). ARGUED, standard. One point left open: the admissible c form a closed
  interval; if it is a single irrational point the state exists over R and not over Q. Not excluded.
- Verdict on K2.4, first prong: NOT FIRED. Given (H3), a non-negative additive weight on the flag-sector
  projectors of four modes is the restriction of a state (argued through Finsler; over R in the edge
  case), but not of one state.

The recording premise (K2.3, adversarial; read: one-relation.recorded-sectors-superselected-premise,
formal and technical levels).
- Its words: "the flag sectors labelled by those records are superselected". It names the sectors of the
  flag that the records of ONE laboratory measurement label. It names no weights, no sign, no additivity,
  and it does not say that every rational flag adapted to the split is the flag of some measurement.
- The three-mode theorem needs every rational ray of a block as an atom of some measured flag (rays with
  irrational unit vectors included: the stored theorem says the unit atoms alone admit non-linear and even
  two-valued weights). So "every rational flag is recordable" is a hypothesis, and so is context-
  independence of the frequency of a sector shared by two flags. Context-independence across flags is the
  whole content of a theorem of Gleason's kind: it is of the strength of the conclusion (linearity), and
  the sign and the normalisation are (P)'s. So the result is a relocation of (P) on the even subalgebra of
  three modes: (P) there is equivalent to "frequencies on the sector projectors of all rational flags,
  functions of the projector, additive, non-negative, normalised". What is gained is exact and small:
  the projectors can be restricted to those of flags, and at three modes this loses nothing because every
  even self-adjoint idempotent is a sum of atoms of flags. What is NOT gained: a reason why two flags
  sharing a sector give it the same frequency.
- At four modes the relocation is no longer faithful: (P) on the even subalgebra says more than the
  flag-sector frequencies can see (one number per block).

### I3 results (scripts: work/B/i3_green.py; cone checks by the cone tool at limit 5000)

Read: field-theory.twistor-attachment v6, field-theory.imported-statistics-no-go-palatial-algebra v2,
correspondence.twistors-are-states-three-ladder-pairs v6, one-relation.two-presentations v5,
synthesis.attachment-conformal-energy-is-generated-by-z v5 (one-liner, technical),
synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature v1
(formal, in full), field-theory.no-canonical-commutation-relations-tower, standard-model.hyp-s-slot-
statistics, synthesis.three-twistor-composites-massive (one-liners), attack-TB.md of 13 December, and A's
findings of this run (first third: A has the classification, the star obstruction, the boost obstruction,
the energy polynomial t(t^2 + 1/4)(t^2 + 1), the sixteen polarisations of the commutator lift).

Notation: S and A are the symmetric and antisymmetric invariant real forms on CS (A's names), the
anticommutator lift is Cl(CS, S) = Cl(4,4), the commutator lift is the Weyl algebra of (CS, A).

K3.1. Three statements, of three different strengths.
(1) PROVED (three lines; A has the same): on ANY module of the anticommutator lift with a positive
    definite form for which the adjoint maps CS to CS and the conformal generators L_B (with
    [L_B, z(psi)] = z(B psi)) are skew, the adjoint on CS commutes with the conformal action, so it is
    right multiplication by a + b I_6 with square 1, that is +-1, and then z(psi)^2 = S(psi,psi)/2 takes
    both signs on self-adjoint or skew elements. No such module. On the irreducible module (dimension
    16) no form at all is needed for the energy: a generator of a simple algebra has trace zero on a
    finite module, so the conformal energy is not of one sign. Both hold; K3.1 does not fire for
    "positive invariant form with a covariant adjoint" nor for "positive energy on the irreducible module".
(2) FIRED for positivity of the kind the store itself uses. Premise (P) is positivity for the adjoint of
    a SPLIT (the blade inverse), which is invariant under the compact part only. On Cl(4,4) = the
    anticommutator lift, the split of S into its positive and negative parts (A's involution -Z I_6;
    the exchange of creators and annihilators on the negative part) gives a positive definite form on the
    16-dimensional module, the states of (P) exist, and the conformal algebra acts non-trivially; the form
    is invariant under the 7 compact bivectors and not under the 8 boosts. So "positivity of values" in
    the sense of the store's entanglement results does NOT exclude the anticommutator on CS. What excludes
    it is a strictly stronger positivity: a positive form invariant under the whole conformal algebra
    (unitary conformal action), or positive conformal energy. That stronger positivity is not a stored
    premise for the storey; it is the hypothesis of the stored energy result ("the state's GNS space
    carries a unitary representation with nonnegative conformal energy"), which that result calls a
    restatement of (N+) and not a derivation.
(3) FIRED for the wider class of modules (A expected this; here is the model). Let M be a module of the
    conformal algebra on which CS does not act, X = S16 (x) M, L_B = s(B) (x) 1 + 1 (x) m(B). Covariance
    holds. PROVED in the rank-one analogue (su(1,1), spinor space of dimension 2 with a form of signature
    (1,1), anticommutator lift Cl(2,2) with module 1 + F + 1, M = D_k the lowest-weight module of weight
    k, [K0,K+-] = +-K+-, [K+,K-] = -2K0, K- v_n = n(2k+n-1) v_{n-1}): F (x) D_k = D_{k-1/2} + D_{k+1/2};
    the invariant product form is negative on the first summand (lowest vector f_- (x) v_0, norm -1, and
    the recursion n(2k-1+n-1) keeps the sign for k > 1/2) and positive on the second (lowest vector
    2k f_+ (x) v_0 + f_- (x) v_1, norm 2k(2k-1)); changing the sign on the first summand (a function of
    the Casimir, so it commutes with the algebra) gives a positive definite invariant form, and the
    energy is at least k - 1/2 > 0. ARGUED for CS itself: with M a scalar lowest-weight module of energy
    d >= 3 every lowest weight of S16 (x) M is inside the unitary region (the K-types of S16 have
    energies -1, -1/2, 0, 1/2, 1 and spins (0,0), (1/2,0), (0,1/2), (1/2,1/2)); standard, from memory,
    not computed. In such a module the adjoint of z(psi) is not in the lift and the conformal generators
    are not elements of the lift. So the exclusion needs one of: (G) the conformal generators are the
    quadratic elements of the lift (the storey is generated by CS alone, no other degrees of freedom), or
    (*) the adjoint maps CS to CS. Either is a hypothesis; (G) is the content of "the storey is an
    associative algebra generated by CS" in K3.3.

K3.2. (a) Mixed bracket, commutator on Som and anticommutator on Spi: NOT covariant, and not even
    definable from the invariant forms. ARGUED (standard structure; not computed here): S and A pair the
    two chiral halves with each other (each half is isotropic for both, since the dilation weights are
    opposite and the Lorentz-invariant form on one half is the antisymmetric complex-bilinear one, of
    dilation weight two), so a number-valued bracket has no "Som with Som" part to which a sign could be
    assigned; and the null translations map Spi into Som, so a grading with Som even and Spi odd is not
    preserved by the conformal algebra, only by the subalgebra of rotors, boosts and the dilation. Under
    that subalgebra the invariant real forms pairing the halves are four (two symmetric, two
    antisymmetric); none is a mixed-sign bracket. A's test (CS has no invariant real subspace) settles the
    full algebra.
    (b) Trilinear relations: FIRED. PROVED (general algebra) and COMPUTED (i3_green.py, one degree of
    freedom, orders 1, 2, 3, on polynomials of degree at most 3): take p copies z_a(psi) of the commutator
    lift, [z_a(psi), z_a(phi)] = c A(psi,phi), with different copies ANTIcommuting (Green's ansatz;
    realised on the p-fold product of the polynomial module by the parity operators of the earlier
    copies, which are self-adjoint and unitary for the positive form), and zhat(psi) = sum_a z_a(psi).
    Then for every p
       [ {zhat(psi), zhat(phi)}, zhat(chi) ] = 2c ( A(phi,chi) zhat(psi) + A(psi,chi) zhat(phi) ),
    the same trilinear relation that the commutator lift obeys; the quadratic elements {zhat, zhat} are
    the sums of the copies' conformal generators, so the conformal generators ARE in the algebra generated
    by zhat(CS) ((G) holds); zhat(psi) is Hermitian for the positive product form ((*) holds); the
    conformal energy is the sum of the copies' energies, at least p; and [zhat(psi), zhat(phi)] =
    p c A(psi,phi) + 2 sum_{a != b} z_a(psi) z_b(phi) is NOT a number for p >= 2. So covariance, a
    positive invariant form, a covariant adjoint, generators inside the algebra and positive energy do
    not force a number-valued bracket: they hold for every order p. "The bracket is a number" (A's (NB))
    is exactly "order one". It is a hypothesis with content: for p = 2 the module is a submodule of the
    two-spinor polynomial module, whose lowest conformal energy is 2 (massive content), where order one
    gives the massless modules |s| + 1 + n. So (NB) is what makes the storey's one-particle modules
    massless (the statement on the content at order two is argued, standard, from memory). The
    symmetric counterpart, p mutually commuting copies of Cl(4,4), stays finite-dimensional, so
    obstruction (1) persists there: the trilinear family exists on the commutator's side only.
    Verdict K3.2: FIRED in the registered sense. The alternative "one of two signs" is a hypothesis; it
    is weaker than the conclusion (it does not choose the sign) but it is not implied by the other
    hypotheses, by an explicit family.

K3.4. Does the argument prove too much? It does NOT, if stated as (1); it DOES if stated as "a relation
    whose invariance algebra is not compact and whose form is indefinite is excluded".
    - Vectors of the completion (the anticommutator chart of one-relation.two-presentations): form
      symmetric of signature (2,4), invariance algebra so(2,4), not compact, commutant of the action on
      the vectors the scalars. (1) applies word for word: Cl(2,4) has no module with a positive form for
      which vectors are self-adjoint or skew and rotors are unitary. This is TRUE and consistent with the
      store: the store never claims such a form; its invariant form on the Dirac module is the reversion
      form of signature (2,2) on CS, and its positive form is that of a split ((P)), invariant under the
      compact part only. So applied to the vectors the argument says: the anticommutator chart carries no
      conformally invariant positive states. If "no positive covariant module" were read as "excluded",
      the Clifford algebra of the completion itself would be excluded. So the argument must carry the
      hypothesis that the algebra generated by CS is a STATE-CARRYING algebra on which the conformal
      algebra acts unitarily; for the vectors of the completion the store makes no such demand. That
      asymmetry is a hypothesis about what the storey is, and it has to be named in A's statement.
    - Tower planes and the stored fermions: the one-particle form is positive definite (a positive
      Hermitian form; its real part is definite), the invariance algebra of the anticommutator is compact
      (unitary), and the non-compact conformal algebra acts on the infinite-dimensional one-particle
      module unitarily. (1) does not apply: its engine is "the adjoint on the generating space commutes
      with the action, and the form is indefinite". Over a positive one-particle space both lifts have
      positive covariant modules (symmetric and antisymmetric powers) and only locality selects (stored).
      Not excluded. Same for standard-model.hyp-s-slot-statistics: the two slots that conformal spinors
      occupy are fermionic modes over the compact U(2) of slot mixing, a positive form; consistent.
    - What distinguishes the cases: (i) which invariant form is used, symmetric or antisymmetric;
      (ii) whether the symmetric form is definite on the generating space (after a covariant involution);
      (iii) whether the generating space is a finite module with an indefinite form (CS, the vectors) or a
      one-particle space with a positive form; (iv) whether positive states with unitary symmetry are
      demanded at all (field algebra) or not (the kinematic algebra of the completion).
    Verdict K3.4: NOT FIRED for the stored fermions, tower planes and slots; for the vectors of the
    completion it does not fire only because the store demands no invariant positivity there, which makes
    the demand on CS a named hypothesis.

K3.3 (circularity; cone tool, past, limit 5000; CORRECTED after reading A's answer: my first pass listed
    only entities of status postulate or imported, and the palatial Fact is stored with status proved, as a
    restated Fact, so the filter missed it; A is right). Sizes, and which of the watched ids are inside:
    field-theory.twistor-attachment 45: the palatial Fact (it is a pinned premise, @2).
    synthesis.attachment-conformal-energy-is-generated-by-z 159: the palatial Fact.
    synthesis.positive-conformal-energy-gives-positive-null-translations 110: the palatial Fact.
    synthesis.locality-of-the-attached-free-fields-fixes-their-statistics 51: the palatial Fact.
    (AF) entity 286: the palatial Fact and the Krein premise.
    correspondence.twistors-are-states-three-ladder-pairs 35, field-theory.second-quantisation 41,
    one-relation.two-presentations 71: none of the watched ids.
    In NO cone: synthesis.premise-canonical-pair-on-the-two-null-directions (TT),
    synthesis.premise-positivity-of-values (P), synthesis.n-plus-null-ground-state.
    Consequence for A: an entity that pins the attachment, the energy result, the positivity result or the
    statistics theorem has the palatial Fact in its past cone. By the registered criterion the palatial
    relation then counts as derived only if those pins serve comparison clauses and the deriving clauses
    stand without them. A reports exactly that split (its clauses (i) to (v) on two std-algebra results,
    the pins for the comparison clauses) and says so in its note; the referee should verify it on the
    entity. Independently of the cone: field-theory.twistor-attachment's formal statement says "the
    palatial storey supplies a positive-energy one-particle space" and "in the oscillator model", and the
    energy result says "quantising twistors in the usual way" and "in the quantisation that makes the
    conformal energy positive": the commutator and the positive polarisation are inputs of those
    statements, so they cannot serve as premises for "the storey carries the commutator".

(AF), clause by clause, against "a positive form on the storey's one-particle module" (v).
    (AF1) states, a cyclic vector annihilated by a(k), b(k), and the field operator W(x) with one mode per
    null momentum: NOT supplied. It needs the identification of the free part of the first-order
    gravitational gauge field with the second quantisation of the storey's helicity +-2 modules (A's
    (SQ)), which the last run did not construct and which is the existence clause of (TT) itself.
    (AF2) positive norm: FOLLOWS from a positive form on the one-particle module, given (AF1) in the form
    (SQ) and the commutator at the second step (symmetric powers of a positive form are positive). It
    does not follow without (SQ).
    (AF3) locality, (AF4) covariance: untouched; given (SQ) and the stored Penrose transform they would be
    properties of the attached field (argued).
    The bracket sign eta at the second step is NOT what I3 decides: I3 is about the bracket on CS (first
    step); eta is fixed by locality given the positive norm (stored). So I3 replaces, at most, "(AF2) is
    assumed" by "(AF2) follows from unitary positive-energy conformal action on the storey plus (SQ)".
    Is positive conformal energy on the storey an assumption of the same kind as the positive norm? YES.
    For the commutator lift both the positive module (energies |s|+1+n) and non-positive covariant modules
    exist (the stored Fact's own realisation, all Z as multiplication and all Z-bar as derivatives, is the
    polarisation invariant under the whole algebra; its form has the signs (+1)^(a+b)(-1)^(c+d) on
    monomials and the conformal algebra acts on each degree by a finite module, energy of both signs).
    Choosing the positive one is choosing the vacuum, which is what (N+) and (AF2) do. Verdict: REDUCED,
    NOT DERIVED: {(TT)} -> {(AF)} -> {unitary positive-energy action on the storey, (NB), (G) or (*), (SQ),
    locality}. The count of hypotheses does not go down; what is gained is that the SIGN on CS is no
    longer an independent import once those are granted.

### I1 results (script: work/B/i1_modelD.py)

Literature, read in this session through ar5iv pages found by search (the arXiv abstract pages themselves
were blocked for fetching: arxiv.org/abs/gr-qc/0409089, /0906.0926, /gr-qc/0411023, /0910.2975):
- Padmanabhan, gr-qc/0409089: abstract, Sec. I.B (the list of objections), Sec. II around Eqs. 7 to 10,
  Sec. IV.C and Sec. V (conclusions), Appendix A in part. Sec. VI.C (on Deser's first-order form) was not
  reached; what Sec. I.B says of it was read.
- Butcher, Hobson, Lasenby, 0906.0926: abstract, Sec. I, Sec. II.A (Eqs. 3 to 10 and footnotes), Sec. IV,
  Sec. V, Appendix A in part. Secs. II.B to III were not read.
- Deser 1970, gr-qc/0411023: abstract and the gravitational section (variables, Eq. 9, the definition of
  the stress through an auxiliary metric density, universal coupling). The Yang-Mills part was not read.
- Deser 2009, 0910.2975: whole (short).
What each says, as read (paraphrase; a small model summarised the pages, so wording is not quoted):
  P1 (Padmanabhan): the stress of the free field is not unique (symmetrisation; identically conserved
     terms; a divergence in the action changes it), and no choice is gauge invariant.
  P2: the coupling h.T(h) does not give the right source; the right one is another tensor S.
  P3: the surface term of the Einstein-Hilbert action is linear in h and not analytic in the coupling;
     iteration reaches only the Gamma-Gamma action.
  P4: general covariance is put in (the stress is defined by Hilbert's or Rosenfeld's prescription);
     Deser's first-order form works because of the chosen variables (the densitised inverse metric).
  D1 (Deser 2009): identically conserved terms are removed by a shift of the field; the Belinfante part
     is not. D2: the non-analyticity is removed by a constant rescaling; surface terms are not needed for
     the equations. D3: second-derivative order is an ASSUMPTION ("one of an infinite set of geometrical
     models with as many derivatives as desired"); scalar admixtures and higher derivatives are excluded
     by observation, not by the argument. D4 (1970): the stress is the variation with respect to an
     auxiliary metric density; the cubic term is h times the Gamma-Gamma part of it; the iteration stops
     because the term h dGamma does not contain the auxiliary density; matter must then enter through
     eta + h (universal coupling from consistency of one action).
  B1 (Butcher et al.): Fierz-Pauli with its Hilbert stress does NOT reproduce G^(2); a non-minimal term
     (vanishing on vacuum backgrounds) must be added to the background-covariant action, the stress is
     defined by varying the background, field and background enter as a sum (their Eq. 3, called exact),
     and two covariantisations differ by curvature terms and give different stresses even on flat space.

Which objection applies to the Gauge Theory Gravity form (variables e = h-bar^{-1} = id + f and Omega).
  (O1) Ambiguity by identically conserved terms: APPLIES, and the store already holds the exact witness.
     Within two derivatives the ambiguity is harmless: the stored second-order result says the condition
     of solvability "fixes the flat divergence of that source and nothing more", and that the changes of
     gauge and of parametrisation are first-order Einstein maps of quadratic fields, superpotentials
     (its clauses (iv), (v), (viii)); this is D1. Beyond two derivatives D1 fails: the stored model D's
     Theta is identically conserved, gauge invariant, and (stored, computed) not the first-order Einstein
     map of any local quadratic field in the lists tried. COMPUTED here (i1_modelD.py, 256 exact samples,
     one constant): trace((R1 R2 + R2 R1) R_p[eps3]) = -(1/2) <eps3, Theta_p>. With the two-line proof
     (expand eps3 on the frame; the sum over bivectors of (E_I.(p^a)) E^I is p^a) this is PROVED: Theta is
     -2 times the first-order field derivative of the cubic density (1/3) trace(R[h]^3), R[h] the stored
     first-order curvature operator. So the same quadratic density, with the cubic step changed by
     l^4 times that cubic density, is again "the field coupled to a conserved quadratic source of its
     own", it meets the stored condition of solvability at second order, and it is a different second-
     order theory. K1.4 FIRES in this form; what removes it is the bound on derivatives, K1.3(ii).
  (O2) Dependence on the choice of variables: APPLIES to the claim of a finite end, not to the equations.
     The series' own gauge field is h-bar; in it the density carries det(h)^{-1} and is not polynomial
     (on the ray h-bar = (1 - t) id the density is (1 - t)^{-2} times a constant: Taylor coefficients
     n + 1, never zero). In e it is of degree two; in the bivector variable Sigma = e ^ e (the analogue
     of Deser's density) it is of degree one and the iteration would stop after one step, but in Gauge
     Theory Gravity Sigma is constrained (it must be the second exterior power of a frame map; without
     the constraint the density Sigma.R(Omega) has flat curvature as its equation and no waves; argued,
     standard). So "stops after two steps" is a property of the variable e. Choosing e is choosing the
     variable in which the density has no inverse and no determinant, which is clause (P) of reading (R1)
     of (FS).
  (O3) The need for the background-covariant form: APPLIES, and it is the centre of K1.3. Claim (b),
     "the parts of degree three and four are generated from the part of degree two by coupling the field
     to the frame derivative of the part before", is Taylor's theorem for a function of e0 + f in the
     grading by degree in f: L^(k+1) = (k+1)^{-1} f . d/d e0 L^(k). (Note the weights: the part
     e0 e0 Omega Omega gives 2 e0 f Omega Omega, the part 2 e0 f dOmega gives f f dOmega with the factor
     1/2; and the part of degree two in the fields is not homogeneous in f.) To apply it one must know the
     part before as a function of a general frame e0, not only at e0 = id. That knowledge is the
     statement that field and background enter only through their sum. So in the density form the
     iteration has no content beyond: (1) which quadratic density, (2) how it depends on the frame.
     In Gauge Theory Gravity (2) is not an extra premise in one sense: there is no background frame, the
     identity is the trivial gauge of h-bar, and displacement covariance of ANY density means it is a
     function of h-bar. But then the route is "the gauge-invariant densities of (h-bar, Omega) that are
     polynomial in e with no inverse and no further field", which is reading (R1) of (FS) with (T) and (P)
     and uses no iteration. In B1's terms: the first-order form needs no non-minimal term because the
     frame-dependence of each term is fixed by its contractions; terms in the derivative of the
     background frame (its torsion) are the remaining freedom and they are exactly the changes by
     identically conserved terms (argued).
  (O4) The surface term (P3): DOES NOT APPLY to the first-order form (the term e0 e0 dOmega is a divergence
     and linear; it is not needed for the equations; D2). It is, though, the ancestor of the quadratic
     term 2 e0 f dOmega under the same rule, which shows again that the rule is a Taylor expansion.
  (O5) P2 (the right source is not h.T): in the first-order form the source is the frame derivative with
     the Taylor weights; A's K1.2 tests it against the stored G^(2).

K1.4, the stored models against the iteration (ARGUED from stored clauses unless marked).
  - Scalar admixture (model A; synthesis.first-order-field-with-one-scalar-mixing-in-two-frames): BLIND.
    In the frame where the mixing is removed the equation for the pair is the stored one with the stored
    source and the scalar is matter coupled through its trace; the iteration for the pair is unchanged
    and closes on the same density plus a scalar. D3 says the same: excluded by observation.
  - Unequal couplings (model B): the field's own constant is FIXED (stored, proved: mu t meets the
    condition only for mu = 1). For two kinds of matter the version that closes as field equations is not
    excluded by the iteration; inside ONE density of e0 + f it is (D4: universal coupling from one
    action), and "one density for field and matter" is the stored hypothesis (R) or (ONE), not a stored
    result.
  - Fourth-order term (model C): BLIND. It changes the quadratic density; the iteration propagates
    whatever quadratic density it is given. Excluded only by (L) at first order.
  - Curvature-squared self-source (model D): BLIND, by the exact identity above; excluded only by (L)
    at the cubic step.
  - A second density in the same variables with the same degrees: the grade-4 part of the product whose
    grade-0 part is the stored density (in the literature Holst's term; from memory). It is polynomial of
    degree two in e, so the rule closes on it after two steps as well; its vacuum equations are those of
    the stored density for a real coefficient (from memory; NOT computed here, the registered test T1.2
    was not run for lack of time). If so the iteration does not select the coefficient, and with matter
    that has spin the second-order theories differ by a contact term. State on disk: nothing; next step.
  Verdict K1.4: FIRED (model D, exact). The iteration fixes the field's own coupling constant and nothing
  else that the store did not already hold; it is blind to the scalar admixture, to the fourth-order
  term and to the conserved curvature-squared source, and it needs one density to exclude unequal
  couplings.

K1.3, the hypotheses the iteration needs, each against the store.
  (h1) The pair (h-bar, Omega) is the only gravitational variable. Store: NOT held (9 December: tested,
       not derived; a stored model with a normal pair meets (TT) and the first-order results).
  (h2) A quadratic density whose equations are the stored first-order equations, with at most two
       derivatives: hypotheses (V), (L), (D) of the stored null-plane theorem. Store: hypotheses, not
       premises. Or the quadratic part of the imported density: then the action is imported.
  (h3) The matter's whole stress as the first-order source: (C') at first order. Store: a clause, not
       held. This is K1.3(iii).
  (h4) The frame-dependence of the density (field and background through their sum). In Gauge Theory
       Gravity: displacement covariance of the density, which the stored definition gives for any density
       but which supplies no density. This is K1.3(iv).
  (h5) No inverse frame and no determinant in the density, in the variable e: clause (P) of reading (R1)
       of (FS), word for word ("polynomial with no inverse frame"), with (T) "no further field" = (h1).
  (h6) The bound on derivatives at the cubic step: (L), or (Q'). Store: not held. This is K1.3(ii).
  (h7) A rule among sources differing by identically conserved terms: needed only beyond (h6); within two
       derivatives the stored second-order result makes it harmless. K1.3(i) is absorbed by (ii).
  Comparison. (FS) = a parallel frozen point for the varied connection; its reading (R1) is (T) + (G) +
  (S) + [(P) or (O)]. The iteration's list is (T) [h1] + covariance [h4] + (P) [h5] + the density's
  degree in derivatives [h2, h6] + (C') at first order [h3]. So it contains reading (R1) of (FS) with (P),
  and adds (C') at first order and (L). It does not derive (Q') (model D) nor (C') (assumed at first
  order; at second order the stored closure result already derives the response through the whole stress
  and the one constant under its own hypotheses). Against the stored closure result (synthesis.closure-
  of-the-first-order-gravitational-constraints-with-matter-at-second-order): that result also assumes the
  first-order source clause and the bound on derivatives and derives the second-order terms of four
  equations; the iteration would add the six dynamical equations at second order and the cubic and
  quartic orders IF (h4), (h5) are granted, and those two are (FS)(R1). Against the stored second-order
  stress: its clause (viii) already says that the field's own stress is the source at second order with
  the matter's constant, given (M1), (M2), and that the condition fixes the divergence only.
  Is "the field and the background enter only through their sum" the conclusion in disguise? At the level
  of the density, YES: with it the iteration is Taylor's theorem, and the only content is the polynomial
  degree, a property of the density one started from. Verdict K1.3: REDUCED, NOT DERIVED, and reduced to
  hypotheses the store already lists: (FS) in reading (R1) with (P), (L), and (C') at first order. What
  A's claim (a) adds, if it holds, is a clean statement of (P) for the stored density in the variable e.

### Entity filed, and how it fits A's

Filed (one entity; the limit was two):
  synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block
  status proved; clauses (i) grade lemma, proved for every number of modes; (ii) the span, proved (upper
  bound by (i), lower bound by two exact finite computations: rank 20 of 20 at three modes on four flags,
  rank 70 of 72 at four modes on ten flags); (iii) two functionals with the same weights, one not positive,
  and two states with orthogonal supports and the same weights, proved; (iv) linearity at four modes,
  proved GIVEN hypothesis (H3), the statement for three modes, named in the formal level and the
  one-liner; (v) the incidence lemma, proved; Reading: the sign, ARGUED (Finsler's lemma, from memory).
  Ledger: transport-convenient. open_problem: op.positivity-of-values. No assumes edge.
How it fits A's synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra: A's
  clauses (ii) and (v) are exactly my (H3)(a) and (H3)(b) (same flags, same notion of weight: a function
  of the projector, additive within a flag). I did not pin A's entity, because it is unreviewed; mine
  states (H3) as a hypothesis. Nothing is filed twice: A's is three modes, mine is four modes and the
  counter-model. If A's is accepted, the maintainer can pin it and delete "given (H3)" (decision below).
Not filed, with reasons: (a) the I3 scope statement (trilinear relations of every order with positive
  covariant modules; the module with a second factor). It is exact for the trilinear family and would
  reach the standard, but the check for CS itself (eight real dimensions, two anticommuting copies) was
  not written; the one-degree-of-freedom check is on disk (work/B/i3_green.py). (b) the I1 identity
  "Theta of model D is -2 times the field derivative of (1/3) trace(R[h]^3)": a two-line proof and an
  exact check (work/B/i1_modelD.py); it belongs as a clause of the stored four-models result, so it is
  listed under "What the maintainer would change".

Gates on the filed entity (each under flock /tmp/gate-1.lock):
  python -m tp.lint: 0 errors, 0 warnings, 7 checks pass.
  python -m tp.checkone: all 7 checks passed.
  python -m tp.mutants: every function "ok" (survivors 0, 0, 2, 1, 0, 1, 0 of 8, 8, 8, 8, 8, 7, 7; the
    survivors are a sample selector and three counter increments).
  python3 colony/check4.py: 0 errors, 0 other findings, check result pass (rerun after the last edit of the
    text: clean).

---------------------------------------------------------------------------------------------------------

## For A

(A had finished its three entities when this section was written; A's answers to my results are in its
file and I agree with them, including its correction of my first K3.3 list. What remains for A, or for
the referee of A's entities:)
1. I2. State in clause (v) of the three-mode entity, as you do, that the block identities are sectors of
   every flag: without a context-independent weight on them, additivity on atoms constrains only
   f_even(r) + f_odd(Jr) (one fixed map J between the blocks; computed) and non-linear non-negative
   weights exist. Your (FF) covers it. Say also that the theorem is for weights with values in Q; my
   (H3)(b) asks for values in a rational vector space V, which follows from yours applied to each linear
   functional on V and the uniqueness of L (one sentence would make the pin exact).
2. I3. Your (NB1) "the bracket is a number" is not implied by your other hypotheses: Green's ansatz gives,
   for every order p, Hermitian generators zhat(psi) for a positive form, a covariant adjoint, conformal
   generators inside the algebra (the anticommutators), energy at least p, the same trilinear relations as
   the commutator lift, and a bracket that is not a number for p >= 2 (proved; computed for one degree
   of freedom). So a referee cannot ask you to drop (NB1), and its content is "order one", which is what
   makes the modules massless. Please name the trilinear family in the Limits of your entity, with the
   label "outside the hypotheses", so that the reader does not take "one of two signs" as exhaustive.
3. I3. Your clause on modules with a second factor is "argued, from memory". The rank-one analogue is
   proved (three lines, in my I3 results (3)): F (x) D_k = D_{k-1/2} + D_{k+1/2}, the invariant product
   form has opposite signs on the two summands, and the sign change is a function of the Casimir. You may
   cite it as computed in the analogue; for CS itself it stays argued.
4. I3. The palatial Fact is in the past cone of everything you pin from the attachment. Your split
   (deriving clauses on two std-algebra results, comparison clauses on the pins) is the right one; the
   derivation name in `derivations` should make that visible to the cone tool if the maintainer wants it
   (two derivations: one without the attachment pins).
5. I1. Your title says the self-coupling is a Taylor identity. Two things to make explicit if not there:
   (a) the weights: the part of degree two in the fields is not homogeneous in f, so the rule is
   L^(k+1) = (k+1)^{-1} f . d/d e0 L^(k) in the grading by degree in f, and the quadratic term
   2 e0 f dOmega is itself the descendant of the linear divergence e0 e0 dOmega; (b) the identically
   conserved term is not always a field redefinition: the stored model D's Theta is -2 times the field
   derivative of (1/3) trace(R[h]^3) (exact, work/B/i1_modelD.py), so "up to an identically conserved
   term" hides a second-order theory unless (L2) is assumed at the cubic step. You have (L2); say that
   model D is the witness.
6. I1. In the variable h-bar the same density is not polynomial (det(h)^{-1}); "stops after two steps" is
   a property of the variable e, and choosing e is clause (P) of reading (R1) of (FS). If your entity
   says "no inverse and no determinant", cite that reading by name.

## Kill conditions: fired or not, each with its evidence

I1.
K1.4 FIRED. Evidence: exact identity trace((R1 R2 + R2 R1) R_p[eps3]) = -(1/2) <eps3, Theta_p> on 256
     samples with one constant, and a two-line proof: the stored model D's identically conserved Theta is
     the field derivative of a cubic density, so the same quadratic density with that cubic step is again
     self-coupling to a conserved source and is another second-order theory (it meets the stored
     condition of solvability; stored). The iteration is blind to the scalar admixture (model A), to the
     fourth-order term (model C) and to this term (model D); it fixes the field's own constant (stored)
     and excludes unequal couplings only inside one density. Not run: the pseudoscalar-part density (T1.2).
K1.3 FIRED (criterion registered in RUN.md): REDUCED, NOT DERIVED. Needs (i) only beyond two derivatives,
     (ii) the bound on derivatives at the cubic step, (iii) the first-order source clause, (iv) the
     frame-dependence of the density, which is the conclusion in disguise at the level of the density
     (Taylor's theorem); together with "no inverse frame" in the variable e this is reading (R1) of (FS)
     with (P) and (T). Evidence: the four papers read in session (which parts: see I1 results), the stored
     second-order result clause (viii), the exact identity above, the Taylor weights.
I2.
K2.2 NOT FIRED as worded; one sharpening proved and computed: weights on atoms alone do not suffice, the
     parity sector must carry a context-independent weight (the map J, 192 atoms of 48 flags).
K2.3 (adversarial reading) APPLIES: relocation of (P). The recording premise names no weights and not
     every rational flag; context-independence across flags is of the strength of the conclusion.
K2.4 second prong FIRED: at four modes the functional <(1 + c f1f2f3f4) x>_0 has the flag-sector weights
     of the trace for every c, is a state for |c| <= 1 and is not positive for |c| > 1 (value -1/16 at
     c = 2 on an even projector of rank one); the states at c = 1 and c = -1 have orthogonal supports.
     Proved, with rank 70 of 72 computed on ten flags. Filed.
K2.4 first prong NOT FIRED: given the three-mode statement, every additive flag-sector weight of four
     modes is the restriction of a linear functional (proved); with non-negativity it is the restriction
     of a state over the reals (argued, Finsler's lemma from memory; a rational state unless the
     admissible interval is one irrational point, not decided).
I3.
K3.1 NOT FIRED for a positive form invariant under the whole conformal algebra with a covariant adjoint
     (three-line obstruction; A has it). FIRED for positivity of the kind of Premise (P) (the split of S,
     invariant under the compact part only: the anticommutator lift has states of (P)). FIRED for modules
     with a second factor carrying its own conformal action (proved in the rank-one analogue, argued for
     CS). So the exclusion needs: invariance under the whole algebra, and (G) or (*).
K3.2 FIRED: the trilinear family of every order p is covariant, positive, of positive energy, with
     generators inside the algebra, and its bracket is not a number for p >= 2 (proved; computed for one
     degree of freedom). The mixed bracket is not covariant (argued; A proves the absence of invariant
     real subspaces).
K3.4 NOT FIRED for tower planes, stored fermions and slots (positive one-particle form, compact invariance
     algebra of the anticommutator, both lifts positive over a positive one-particle space). For the
     vectors of the completion the obstruction is true and excludes nothing stored, PROVIDED the argument
     is "no invariant positive module", and the demand for one is a hypothesis about the storey.
K3.3 (lookup only): (TT), (P), (N+) are in none of the cones checked; the palatial Fact is in the cones of
     the attachment, the energy result, the positivity result, the statistics theorem and the (AF)
     entity; the Krein premise in the (AF) entity's. Verdict for the idea: REDUCED, NOT DERIVED.

## Unexpected links

1. The element that flag-sector frequencies cannot see is the element that turns the store's positive
   form into its invariant one. At four modes B_- = f1f2f3f4 obeys B_- y B_- = y^dagger for every vector,
   so x^dagger = B_- reverse(x) B_-: it converts the adjoint of the split into the reversion. It is even
   and self-adjoint only when the number of modes is divisible by four in this form (at three modes the
   corresponding element f1f2f3 is odd), which is why three modes see everything. The same pair of forms
   is the subject of I3 (the positive form of a split against the invariant form on CS). Stored
   neighbours: correspondence.twistors-are-states-three-ladder-pairs (every spinor of three pairs is
   pure), std-algebra.pure-spinors; at four pairs purity is one quadratic condition per block.
2. The stored model D is the first-order shadow of a cubic curvature density: Theta = -2 d/dh of
   (1/3) trace(R[h]^3). This makes the attack item of 30 November on op.einstein-from-the-field-theory
   (the bound on derivatives from the requirement of no signal outside the light cone, with the published
   argument on cubic curvature terms) a statement about a named density, and it makes model D a
   variational counter-model, so "the equations come from a density" does not exclude it.
3. "The bracket is a number" is "order one", and order one is "massless". The store already holds
   composites of several conformal spinors that are massive (synthesis.three-twistor-composites-massive)
   and fermionic slots over the compact slot mixing (standard-model.hyp-s-slot-statistics). The trilinear
   family of order p on CS is the algebraic form of p conformal spinors with one conformal action, so the
   hypothesis (NB) of the I3 argument and the store's distinction between one conformal spinor (massless
   storey) and composites (massive) are the same line.
4. (FS), reading (R1), clause (P) "polynomial with no inverse frame" is word for word what makes the
   self-coupling iteration finite in the variable e = h-bar^{-1}. The outside idea (Deser's iteration)
   and the series' own premise meet in one clause.
5. A caveat on the cone tool as a circularity check: restated Facts are stored with status proved
   (field-theory.imported-statistics-no-go-palatial-algebra is "proved", version 2), so a filter on
   status imported or postulate misses them. The check must be by id. (My first pass made this error;
   A caught it.)
6. At three modes the odd-block frame of a flag is the image of its even-block frame under one fixed map
   (unique up to scale). So a flag is one frame of a four-dimensional space seen twice, and the two
   blocks are tied only by the parity sector's weight.

## Proposed text for the open-problem records

For op.positivity-of-values, `known` (a new dated paragraph):
"(14 December 2026.) The flag-sector form at four modes. In $\Cl_{\Q}(4,4)$ the sector projectors of all
rational flags adapted to the split span $70$ of the $72$ dimensions of the self-adjoint even elements;
the two elements they do not see are $e_{1}e_{2}e_{3}e_{4}$ and $f_{1}f_{2}f_{3}f_{4}$, equal up to sign on
each block, and the form of the second on a block vanishes exactly on the vacua. So a state is not fixed by
its flag-sector weights: the functionals $\br{(1 + c f_{1}f_{2}f_{3}f_{4})x}_{0}$ have the weights of the
trace for every $c$, are states for $|c| \le 1$ (two of them with orthogonal supports) and are not positive
for $|c| > 1$. Given the statement for three modes, every additive flag-sector weight of four modes is the
restriction of a linear functional, unique up to those two elements (proved); that a non-negative one is the
restriction of a state is argued (Finsler's lemma, not imported)
(\claimref{synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block}). The
flag-sector form therefore relocates (P) faithfully at three modes only. Context-independence of the
frequency of a sector shared by two flags, and the availability of every rational flag, remain hypotheses
that the recording premise does not grant."
For the attack item of 24 November (the flag-sector form of (RP)), replace its last three sentences by:
"For four modes the question is answered: existence holds given three modes, uniqueness fails by one form
per block. Open: five or more modes (the unseen part has dimension at least $20$ at five); whether any
stored premise makes the unseen element $f_{1}f_{2}f_{3}f_{4}$ a record label or forbids it; a reason for
context-independence across flags."

For op.gravitational-field-at-null-momentum, `known` (a sentence to add to whatever paragraph records
the bracket on the conformal spinors):
"The exclusion of the anticommutator on $\CS$ by positivity needs three things that are hypotheses and not
stored results: a positive form invariant under the whole conformal algebra (positivity for the adjoint of
a split, the kind Premise (P) states, admits the anticommutator), a module generated by $\CS$ alone or an
adjoint that maps $\CS$ to itself (with a second factor carrying its own conformal action the
anticommutator lift has positive modules of positive energy; proved in the rank-one analogue, argued for
$\CS$), and a number-valued bracket (the trilinear relations of the commutator lift have positive covariant
modules of every order $p$, with energy at least $p$ and a bracket that is not a number for $p \ge 2$;
proved, not filed). The palatial Fact is in the past cone of the attachment, of its energy result and of
the statistics theorem. Verdict: reduced, not derived."

For op.einstein-from-the-field-theory, the attack item of 24 November on the self-coupling iteration
(append):
"(14 December 2026.) Carried out in the density form. In the variable $e = \hb^{-1}$ the iteration is
Taylor's theorem for a function of the frame, so its content is the frame-dependence and the polynomial
degree of the density one starts from: reading (R1) of (FS) with (P) and (T). The objections of the
literature were read: the ambiguity by identically conserved terms applies beyond two derivatives, where
the stored model D is an exact witness (its $\Theta$ is $-2$ times the first-order field derivative of
$\tfrac13\operatorname{Tr}(\mathcal{R}[h]^{3})$); the dependence on variables applies to the finite end
only; the background-covariant form is needed and is the frame-dependence. The iteration fixes the
field's own constant, which was stored, and is blind to models A, C and D. The route is reduced to (FS)
in reading (R1), the bound on derivatives and the first-order source clause; it ends by its own registered
condition."

## What the maintainer would change, exactly

1. store/open_problems.yaml: the three texts above, in the places named.
2. synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models, clause
   (viii), one sentence after "it is unchanged by first-order displacements and rotation gauge changes":
   "It is variational: for symmetric maps $\epsilon_{1}, \epsilon_{2}, \epsilon_{3}$ and $p = k_{1} + k_{2}$,
   $\operatorname{Tr}\bigl((\mathcal{R}_{k_{1}}[\epsilon_{1}]\mathcal{R}_{k_{2}}[\epsilon_{2}] +
   \mathcal{R}_{k_{2}}[\epsilon_{2}]\mathcal{R}_{k_{1}}[\epsilon_{1}])\,\mathcal{R}_{p}[\epsilon_{3}]\bigr) =
   -\tfrac12\ip{\epsilon_{3}}{\Theta_{p}}$, so $\Theta = -2\,\delta/\delta h$ of
   $\tfrac13\int\operatorname{Tr}(\mathcal{R}[h]^{3})$." Proof: $\operatorname{Tr}(M\mathcal{R}_{p}[\epsilon])
   = -\tfrac12\sum_{a}M(p \wedge e^{a}) \cdot (p \wedge \epsilon(e_{a}))$ for a symmetric operator $M$ on
   bivectors, since $\sum_{I}(E_{I} \cdot (p \wedge e^{a}))E^{I} = p \wedge e^{a}$. Check to add: the 256
   samples of colony/runs/2026-12-14-daily/work/B/i1_modelD.py (one ratio, $-\tfrac12$). This is a
   correction-free addition (version raised as a restatement only if the maintainer counts a new sentence
   in a clause as one).
3. synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on, extraction note: a
   pointer "the family of flag-sector projectors: three modes in synthesis.flag-sector-frequencies-at-
   three-modes-are-linear-on-the-even-subalgebra (if accepted), four modes in synthesis.flag-sector-
   weights-at-four-modes-linear-and-blind-to-one-form-per-block".
4. field-theory.twistor-attachment, formal level: no change of statement; a note that "the palatial storey
   supplies a positive-energy one-particle space" takes the commutator and the positive polarisation as
   given, and that the result reducing the commutator to positivity (A's, if accepted) says under which
   hypotheses.
5. If A's three-mode entity is accepted: in my entity add its pin under `uses`, replace "given (H3)" by a
   citation of its clauses (ii) and (v), and add `premise()` for it in the similarity check. Until then
   leave (H3) as the named hypothesis.
6. Conventions, "Working with the store" or the BRIEF: one line, "a circularity check with the cone tool is
   made by id; restated Facts have status proved".
Nothing else in store/ should change on my account. No convention, premise or status change is proposed.

## Next steps per thread

I1 (self-coupling). (a) Run the unrun test: the density with the grade-4 part of the curvature
   contraction; same vacuum equations? the contact term with spin? (b) Turn the argued classification
   into a theorem: the displacement- and rotation-invariant densities of (h-bar, Omega) that are
   polynomial in e with no inverse, with their degrees; this is reading (R1) of (FS) stated on densities
   and would say exactly what (P) buys. (c) Prove or refute: an identically conserved symmetric map,
   quadratic in the first-order field, with two derivatives in all, is the first-order Einstein map of a
   quadratic field without derivatives (then "within (L) the self-source is unique up to a field
   redefinition" becomes a theorem and K1.3(i) is closed). (d) The thread should move from the iteration,
   which is now exhausted, to the two hypotheses it leaves: (L) and the first-order source clause.
I2 (flag sectors). (a) Five modes: the unseen part (dimension at least 20), and whether linearity still
   holds by the same gluing (the modes through a mode are four modes; the cross term lives on a larger
   incidence variety). (b) The sign over Q: can the interval of admissible multiples of beta be one
   irrational point? (c) Import or prove the non-strict lemma on two quadratic forms. (d) The real
   question stays context-independence across flags: look for it in the superselection premises, not in
   the algebra. (e) Which stored structure could make f1f2f3f4 a record label: it is a product of the
   negative generators alone and is not a sector of any flag.
I3 (the bracket on CS). (a) File the scope statement on trilinear relations once the check on CS itself is
   written (two anticommuting copies on polynomials in eight variables to low degree; the structure is in
   work/B/i3_green.py). (b) Compute, for CS, a module with a second factor exactly, or find the stored
   or importable statement on tensor products with lowest-weight modules. (c) The step that would count:
   (SQ), the identification of the free part of the first-order gravitational gauge field with the
   second quantisation of the helicity-two modules. Nothing in this run touches it.

## Decisions for Leon

1. I2, the result filed. Accept it as stored with (H3) as a named hypothesis, and, if A's three-mode
   result is accepted too, pin it so that clause (iv) no longer carries a hypothesis. Recommendation: yes
   to both.
2. I2, the sign. Import the lemma on two quadratic forms (Finsler 1937; the non-strict form for an
   indefinite second form; to be read first) as a Fact, so that "a non-negative flag-sector weight of four
   modes is the restriction of a state" becomes a clause, or leave it argued. Recommendation: import it
   after reading; it is standard and short.
3. I2, what the series wants of the flag-sector form. At four modes or more the record labels of flags do
   not fix the state. Either the form is kept as a statement about what records can see (then two states
   that differ only in the unseen elements are the same for every record, and (P) says more than records
   can test), or further record labels are admitted. Recommendation: keep it as a limit, record it in the
   problem's `known`, and do not adopt the flag-sector form as a replacement for (P).
4. I3. The argument "covariance and positivity select the commutator" is reduced, not derived, and needs
   three named hypotheses (invariant positivity for the storey, generation by CS or a covariant adjoint,
   a number-valued bracket). Decide whether the storey is to be given the hypothesis "the algebra
   generated by CS carries states with a unitary conformal action of positive energy" as a premise, of
   the kind of (N+), in which case the palatial relation becomes a theorem under it and (NB), or whether
   the palatial Fact stays imported. Recommendation: do not adopt a premise now; record the reduction.
5. I3. Whether the scope statement on trilinear relations (order p) is wanted as a stored result. It is
   standard (Green's ansatz) in the series' variables, transport-absent. Recommendation: yes, as a short
   companion to A's result, after the check on CS is written.
6. I1. Close the attack item on the self-coupling iteration with the text above (it ends by its own
   condition), and add the sentence on model D to the stored four-models result. Recommendation: yes.
7. Tooling. Record that circularity checks by the cone tool are made by id. Recommendation: yes.
