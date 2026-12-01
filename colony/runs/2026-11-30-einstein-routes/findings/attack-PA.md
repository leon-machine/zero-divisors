# Attack PA (constructive), route 1: path independence with one generator

Run 2026-11-30-einstein-routes. Model: Claude Fable 5.2. Target: op.einstein-from-the-field-theory, the SOURCE
CLAUSE. Labels: proved / computed / argued / conjectured. Scratch: work/PA/.
Status of this part: PRE-REGISTRATION, written before any computation. Results are appended below it.

## Orientation (direct lookups only)
Read: BRIEF, POLICIES, RUN.md; the earlier report's section E and attack-EA, attack-EB, fixes-EA, fixes-EB;
conventions; the open-problem record; the stored definition (clauses (d), (e), (f)); the closure result (formal
statement, hypotheses (CAN), (CON), (DS), (LOC2), (FC), and its check engine); hypotheses (R) and (U) of the
four-models result; the transport principle (statement).

What the store holds that bears on the route:
- Clause (e) of the definition gives the displacement freedom as a transformation of the fields. Nothing stored
  states that a law of evolution is covariant under it in canonical form; the words "path independence",
  "deformation of a slice", "embeddability" occur nowhere in the store in this sense (text search).
- The transport principle is about division at zero divisors and its completions. It says nothing about
  slicings. Expected: not a source of path independence.
- The closure result ASSUMES (CON) (the constraints, with the matter's energy and momentum densities in them)
  and DERIVES the response of matter through its whole stress. Its closure (FC) leaves the structure constants
  unknown and works at the order where the structure functions are constants.
- (U) is one generator for the (TT) pair and matter on the cone, with the source read from [a, H].
- (R), the response -1/2 <h, T>, is stored (Weyl-flat result, clause (v)).

## Routes considered
1. (the run's route) Teitelboim's argument in the store's variables. Evolution of any variable F by two normal
   deformations N, M in either order differs by a tangential deformation with vector Gamma(N dM - M dN), where
   Gamma is the inverse of the derived metric on the slice. If one generator H_0, H_a does this for field and
   matter and the brackets close with that Gamma, the Jacobi identity gives the mismatch as
   int {F, Gamma^{ab}} (N d_b M - M d_b N) H_a. So if Gamma depends on a canonical variable, path independence
   holds only where H_a = 0, and then H_0 = 0. With H = (field part) + (matter's own generator) that is (CON)
   derived, not assumed. Delivers: (CON) from (CAN), (R), one generator and path independence. Needs: that the
   matter's own generators in the field have structure function depending on h (to be computed from the stored
   response, not assumed). Fails if the structure function does not depend on h at the order considered, or if
   the same conclusion already follows without path independence (then (U) alone does it), or if a further
   gravitational variable gives a second solution (P1).
2. (another subject) The corner charges: the stored identity omega(h, Delta_xi) = 2 E[h](xi) + div Psi says the
   generator of a displacement is the constraint plus a corner term. Path independence could be stated as
   "the generator of a displacement of compact support vanishes". Delivers the same statement in covariant
   form at first order. Not chosen as the main line: it needs the functional (V) of the null-plane theorem
   for the field side, and the earlier run found the first-law converse saves no premise. Used as a cross-check
   of the reading only.
3. (own) Poincare covariance only (affine lapses; Dirac's condition). Weaker hypothesis, already native
   (Lorentz covariance), but the structure functions are then constants and nothing forces a constraint: a
   free spin-two field on the flat background with any coupling passes. Kept as the control that shows what
   arbitrary slicings add.

## Choice
Route 1, with route 3 as control. Reason: it is the only one that can turn (CON) from a hypothesis into a
consequence, and its one computational input (the structure function of the matter's generators in the field)
is an exact finite computation on the Part B flow engine of the stored closure check.

## Hypotheses fixed before computing
(CAN) as stored. (R) as stored. (ONE): the deformations of a slice act on field and matter by the bracket with
H_0[N], H_a[xi], each the sum of a functional of (h, pi) alone and the matter's own generator in the field h.
(PI): for every variable F and every N, M the two orders of normal deformation agree after the tangential
deformation with vector Gamma(N dM - M dN), Gamma the inverse derived metric of the slice, on the data
admitted. (ALG): the brackets of the H's are those of the deformations with that Gamma (Teitelboim's
representation condition; to be stated as a hypothesis, since closure of the field part at the order where
Gamma depends on h needs cubic terms the store does not hold).

## Kill conditions (registered before computing)
From RUN.md: P1, P2.
Mine:
- KP1. The matter's own generators in the field, with the stored response, have brackets whose structure
  function does not depend on h at first order. Then the mismatch vanishes, path independence forces nothing,
  and the route is dead.
- KP2. The mismatch on pi is zero or a number. Same consequence.
- KP3 (decides half of P2). One generator at unit lapse in one frame, with (R) and (CAN), already forces the
  four constraints with no use of (PI). Then (PI) is idle and the content is (U). Test: an exact first-order
  model with the six equations sourced by the stress and nonzero conserved constraint functions.
  Conversely, if (PI) is needed, the count is: (CON) and (FC) exchanged for (R), (ONE), (PI), (ALG).
- KP4 (decides P1). A family of matter generators with the same structure function and a free function of a
  second variable exists (expected: for the scalar field the structure function is the product A B of the
  two coefficient functions, so (A/f, f B) passes for every f). Then the route gives the source clause only
  relative to h and Omega being the sole gravitational variables.
- KP5 (the other half of P2). (PI) is not a reading of a stored object. Decided by the stored texts, not by
  computation. Expected before reading further: (PI) is the canonical form of covariance of the law of
  evolution under the displacements of clause (e); the clause is stored as a freedom of the fields, the
  requirement on the law is not stored, and (ONE) is not stored. If so it is counted as new.
- KP6. Different stored matter fields need different structure functions (scalar against Maxwell). Then no
  one generator exists and the route is dead for the stored matter.
- KP7. The result is only the abstract lemma with nothing computed in the store's variables. Then nothing is
  filed.
Predictions: structure function delta - h for the whole-stress response; a response through the trace alone
gives a multiple of delta; the mismatch on pi smeared with theta is gamma times int theta_ab zeta_b H_a up to
sign; matter alone as generator forces the matter's momentum density to vanish (the stored lattice model's
matter at rest).

## Literature (status before reading)
Teitelboim 1973; Kuchar 1974; Hojman, Kuchar and Teitelboim 1976; Brans and Dicke 1961: all from memory at
this point. To be fetched before citing.

---
# RESULTS (appended after computing; the pre-registration above is unchanged)

## Filed
`store/claims/synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free/`
(entity.md, proof-main.tex, check.py), version 1, status proved, subject einstein, open problem
op.einstein-from-the-field-theory. One entity; the second slot is not used. No reference appended.
Gates on 30 November after the last edit to check.py: tp.lint 0 errors 0 warnings; tp.checkone 5 of 5 pass;
tp.mutants ok on all 5 (no W413; one surviving literal in the last function, within tolerance). After that
only the extraction note of entity.md was edited (lint rerun clean).
Scratch: work/PA/ (eng.py the reused engine, s1.py structure functions, s2.py and s3.py the mismatch on pi,
checks2.py the final check functions).

## Hypotheses of the result
(CAN) as stored. (R) the stored response, with no coupling of the field's momentum to matter (this names XB's
first lead). (ONE) deformations of a slice act on field and matter by one generator, field part plus the
matter's own generator in the field. (PI) the two orders of two normal deformations agree after the tangential
deformation by Gamma(N dM - M dN), Gamma the inverse derived metric of the slice. (ALG), the representation
condition, is used in one clause only and is verified on pi at the order computed.

## What was established (labels)
1. proved (identity; verified exactly on flows): for the scalar field and the Maxwell field of the stored stress
   map, {E[N], S[M theta]} - {E[M], S[N theta]} = 2 P[theta(N dM - M dN)]. With the stored response the
   matter's generators in the field bracket to P[(delta - s h)(N dM - M dN)]: the structure function is the
   inverse derived metric, and it is that because the response is through the whole stress. Exact form for the
   scalar: structure function = A B, the product of the two coefficient fields; for Maxwell det(a) a^{-1}.
   KP1 and KP6 did not fire.
2. proved: the matter's part of the mismatch on pi[theta] is s gamma P[theta(N dM - M dN)], for any field part
   even in pi. So path independence forces the matter's whole momentum density to equal a field expression;
   with no field part, matter at rest (the stored lattice model's case). KP2 did not fire.
3. proved (Jacobi identity): under (ALG) the mismatch on F is int {F, Gamma} zeta H_a; it is zero for every F
   exactly where H_a = 0, and identically zero if Gamma does not depend on the canonical variables (the
   control, route 3: Poincare covariance alone forces nothing).
4. proved by exact finite computation (new to the store): with the forced quadratic terms of the stored closure
   result as the field part, the field part of the mismatch on pi[theta] is -(D pi)[theta zeta] for exactly
   one choice of the four cubic terms h pi pi, (-2, 1/2, 1, -1/4), the first-order expansion of the kinetic
   term of the canonical form of Einstein's theory; 120 equations, unique solution. The whole mismatch is then
   -(D pi - g P)[theta zeta]: path independence on pi is the stored momentum constraint. No solution for another
   multiple, without the tangential term, with the vector term changed, or with any one of the ten
   coefficients of the potential changed: the identity retests every coefficient of the stored potential. This
   is part of the "next order of closure" attack item: the cubic terms without derivatives are fixed.
5. proved: at unit lapse only, D pi - g P is constant in time, zero or not; so one generator for a single
   slicing gives the six equations sourced by the stress and not the four constraints. KP3 did not fire:
   (PI) is not idle, and (ONE) alone (the canonical sibling of (U)) does not give (CON).
6. proved: a scalar second variable phi coupled through (c/2) phi (E - S_kk) leaves every identity intact (for
   Maxwell the coupling is zero); generators (A f, B, C) and (A, f B, f^2 C) have one structure function.
   Static energy 1 + 2 sigma times Newton's, sigma = c^2/2g; sources with trace-free stress unaffected. It is
   the stored model A at beta = -6 sigma, local and with positive energy. KP4 fired: P1 FIRES.
7. argued (Reading): the energy constraint follows from the momentum constraint by the stored bracket; (CON)
   and the response imply one another given (CAN), (ONE), (PI) and the bound on derivatives; the full exchange
   of 6 at every momentum; the tie of phi to the stored rung field (xi_R nonzero with a vacuum value).

## Kill conditions
- P1: FIRED. Route 1 gives the source clause only relative to (h, pi) (that is, h-bar and Omega) being the
  sole gravitational variables. Precisely: it gives "the total generator vanishes", which is the source clause
  for the field the matter responds to only if nothing else gravitates.
- P2: FIRED IN PART. Not circular in the letter: (CON) is not assumed, and item 5 shows (ONE) is strictly
  weaker than (CON). But (PI) is not a reading of a stored object (KP5 fired in part): clause (e) of the
  definition stores the displacement freedom of the fields, not a requirement on a law of evolution in
  canonical form; the transport principle is silent; and (ONE) is (U) carried to the whole field and every
  lapse. Both are new hypotheses and are counted as such. The count does not fall: (CON) + (FC) are exchanged
  for (R) + (ONE) + (PI).
- KP1, KP2, KP3, KP6, KP7: did not fire. KP4: fired. KP5: fired in part.
- All four predictions confirmed (structure function delta - h; trace-only response gives a multiple of delta;
  mismatch = gamma theta zeta H up to sign; matter alone forces P = 0).

## What the route does not yield
The bound on derivatives (the quadratic terms used rest on (LOC2); squares of the first-order curvature not
tested; Hojman, Kuchar and Teitelboim assume ultralocality, per Kouletsis's account). Newton's constant and the
cosmological term. The Dirac field (no stored stress map in the needed form). Anything beyond order one of the
mismatch, or on variables other than pi. Exclusion of a second gravitational variable.

## Leads from XB (attack-XB.md, read at the midpoint; bridges.md was not present)
- "(LOC2) admits no coupling of the field's momentum to matter; xi_R produces one." Accepted: hypothesis (R)
  now says "neither depends on pi", and the Reading says the curvature coupling is excluded by (R) and not
  computed. In the frame where the velocities are not mixed the scalar passes (item 6).
- "Henneaux-Teitelboim adds a gravitational pair (Lambda, its time)." Accepted as a limit: the cosmological
  term is excluded here by taking the flat field as admissible; the statement "sole gravitational variables"
  is about variables the matter's generator or the structure function depends on.
- R1c "path independence = (FC) with the structure functions given; one generator = (CON) minus the weak
  vanishing." Agreed, with one addition computed here: the vanishing is exactly what (PI) supplies and (ONE)
  does not (item 5), and the dependence of the structure function on h comes from the response (item 1).
- XB filed the covariant form of the scalar mixing (two frames). Item 6 is its canonical counterpart; not a
  duplicate (the entity's note says so).

## Literature
Read on 30 November 2026 (summarising fetch of the ar5iv text, first 100000 characters): I. Kouletsis,
arXiv:gr-qc/9801019, for its account of Teitelboim and of Hojman, Kuchar and Teitelboim. Abstract of
arXiv:2010.16199 (a review naming the 1976 result) read the same way. NOT obtained, cited from memory:
C. Teitelboim, Ann. Phys. 79 (1973) 542; K. Kuchar, J. Math. Phys. 15 (1974) 708; S. A. Hojman, K. Kuchar and
C. Teitelboim, Ann. Phys. 96 (1976) 88 (volume and page numbers from memory); Brans and Dicke 1961.
No reference entry was added to store/references.yaml.

## Unexpected links
- To the stored closure result: item 4 is an independent retest of all ten coefficients of its potential and
  of its vector term, by an identity it did not use, and supplies four of its missing cubic terms.
- To the stored lattice model: "matter at rest" is item 2 with no field part.
- To the Weyl-flat result: the scalar second variable is the stored response to a Weyl-flat field, which is
  why Maxwell matter does not see it; the structure function sees only the product A B, so path independence
  is blind to exactly the Weyl-flat (trace) channel of a second variable.
- To (U): (U) is (ONE) at one lapse on the two free directions; item 5 says what it cannot reach.
- To FA and LA (derivative bound): nothing. Route 1 does not touch it.

## Proposed text for the open-problem record (for the maintainer)
Known, to add (30 November): "Path independence with one generator is tested
(\claimref{synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free}).
Given canonical variables for the first-order field, the stored response of matter with no coupling to the
field's momentum, one generator of the deformations of a slice for field and matter, and the requirement that
two normal deformations taken in either order agree after the tangential deformation the derived metric
prescribes, the mismatch on the field's momentum is the stored momentum constraint with the matter's whole
momentum density in it (proved; the field part computed exactly, for one choice of four cubic terms), and the
energy constraint follows; so the first-order source clause in the constraints and the response through the
whole stress imply one another. One generator at a single lapse does not give the constraints (proved). The
principle is blind to a scalar second gravitational variable coupled to the trace of the stress, which gives
the stored scalar admixture in local form (proved), and it does not bound the number of derivatives. Path
independence and one generator are not stored statements; the count of hypotheses does not fall."
Attack items: reword the item on the next order of closure to say that the cubic terms without derivatives are
fixed and that the mismatch on h and on the matter at the next order, and the cubic terms in h, remain; add
"derive (ONE) and (PI), or the absence of a further gravitational variable, from the series' structure".
Success clause: unchanged, not met.

## Decisions for Leon
1. Whether (PI) and (ONE) are registered as postulates beside (TT), kept local to the entity (as filed), or
   dropped as a route. Recommendation: keep local; they exchange one clause for two hypotheses.
2. Whether the source clause is recorded in the open problem as "equivalent to the response, given (CAN),
   (ONE), (PI) and the bound on derivatives, relative to the pair being the only gravitational variables".
3. Whether "h-bar and Omega are the only gravitational variables" is to be made an explicit premise (the
   definition says the gravitational field is the pair; the rung field with xi_R nonzero and a vacuum value
   would be a second one). This is the one place where route 1 needs a decision on the stored content.
4. Whether Teitelboim 1973, Kuchar 1974 and Hojman, Kuchar and Teitelboim 1976 are obtained and read before
   acceptance (the abstracts could not be retrieved in this run), and whether any is imported as a Fact.
5. Whether the stored closure result's note cites clause (iv) here for its cubic terms.
