# Referee RD, run 2026-12-04-known-solutions

Blind: findings/ and work/ not read. Read: colony/BRIEF.md (referee), RUN.md (Request, Imports, How results are
filed, Language rules, Standards), REFEREE.md (general instructions), the three entities in full (entity.md,
proof-main.tex, check.py), the two imported Facts they replace, their store users (current-boson clause (v), (vii)
and proof; horizon-channels (C1), (C2); Regge-Wheeler extraction note), the four pinned premises of the Yang-Mills
entity at their pinned versions, and the gate logs in gates/ for the three ids (lint clean: 0 errors, 0 warnings).

Scratch: verify/RD/recompute_ym.py, verify/RD/recompute_sh_hodge.py (own code, sympy exact rationals, not GA.py),
verify/RD/{sh_p1,sh_p2,ho_p1,ho_p2,ym_p1,ym_p2,ym_p3}/check.py (perturbed copies).

| Entity | Verdict |
|---|---|
| synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness | SOUND WITH FIXES (wording only) |
| synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived | SOUND WITH FIXES (one-liner overclaim, one unnamed background fact) |
| synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level | SOUND WITH FIXES (a hypothesis to state in (ii), a gap in the converse of (iv), lay and technical scope) |

---

## 1. synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness (v1)

**Checks.** `flock /tmp/gate-0.lock python -m tp.checkone`: 5/5 pass. Perturbations (verify/RD/):
- sh_p1: Q(x) replaced by x1^2 + x2^2 + 2 x3^2 in the check. All 5 checks FAIL (adjointness, split, Pizzetti
  comparison, orthogonality, restriction rank). Caught.
- sh_p2: the Laplacian replaced by the wave operator d1^2 + d2^2 - d3^2 (signature flip; its kernel still has
  dimension 2m + 1). All 5 FAIL. Caught: the checks see the Euclidean signature, not only the counting.

**Recomputation (own route).** (1) Sphere means of all monomials of degree <= 10 from the Gamma-function formula
int_{S^2} x^a dsigma = 2 prod Gamma((a_i+1)/2)/Gamma((|a|+3)/2) agree with the entity's prod (a_i - 1)!!/(|a| + 1)!!.
(2) dim H_m = 2m + 1 for m = 0..9 by sympy linear algebra on coefficients. (3) The Landau-kernel constants:
(1 - 1/n)^n >= 1/4 for n >= 2 and 2 * 36 pi / (9 pi) = 8, as in the proof.

**Proof steps.** Checked line by line. (i) Fischer pairing diagonal on monomials with norms a!, adjointness by the
substitution homomorphism, H_m = (Q P_{m-2})^perp, dimension count, surjectivity: correct. (ii) injectivity by
homogeneity; the rotor computation grad(p o rho) = R~((grad p) o rho)R is correct. (iii) the recursion
int p = (1/(d(d+1))) int grad^2 p from Euler + divergence theorem + polar form is correct; the product
2j(2j+1)...2.3 = (2j+1)!; the double-factorial conversion is correct. (iv) j > k from k < m, k + m = 2j; the lemma
(each derivative lowers the power of Q dividing by at most one) is correct; harmonicity of p not needed, right.
(v) Landau kernel: support |z| <= 5/2 for x on S^2, the lower bound on c_n^{-1}, the split at delta, the bound
8 sup|F| n^{3/2}(1 - delta^2/9)^n: all correct. The regularity argument (closed sets in the class, closure under
complements and countable unions, Urysohn-type g) is correct; Parseval and L^2 convergence follow from the best-
approximation property without invoking completeness of L^2. No step is assumed beyond the named background.

**What is assumed (named in the note, correctly):** divergence theorem on a ball, polar integration (which also
ties the cone definition of sigma to dV = r^2 dr dsigma), the construction of the Lebesgue integral (simple
functions dense). Not named but elementary: orthogonal projection onto a finite-dimensional subspace is the best
approximation; a continuous compactly supported function is uniformly continuous. Acceptable.

**Coverage of the imported Fact as used.** Users: current-boson (v) (L^2 expansion per V, real orthonormal basis
of each H_l of dimension 2l + 1, Parseval), (vii) (Parseval for smooth p and Delta_S p), horizon-channels (C1)
scalar half. All covered by (i), (ii), (iv), (v). The Fact's own content (Prop. 5.8 at n = 3, Prop. 5.9, Thm. 5.12,
real case) is covered in full. The eigenvalue -l(l+1) is not in this entity (it is in the Hodge entity (i) and
derived again in current-boson (vii)): consistent with the Fact, which also leaves it out.

**Pins and past cone.** uses: []; empty past cone; nothing imported. Correct.

**Overclaim hunt.** Title, one-liner, formal: accurate. Two wording defects:
- technical: "Completeness, the one analytic step" is not true: (iii) (the sphere mean, on which (iv)
  orthogonality rests) uses the divergence theorem and polar integration.
- lay: "the counting and the non-overlap come from a pairing of polynomials" omits that the non-overlap also
  needs the sphere-mean formula from calculus.

**Duplicates.** Not a duplicate. Related stored content to cite in lineage (not premises):
synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials clause (i) (the monogenic
Fischer decomposition P_k = M_k + x P_{k-1}, in another dimension); synthesis.imported-ikeda-taniguchi-spectra-of-the-
hodge-laplacian-on-spheres (at n = 2 it already carries the multiplicity 2l + 1 and eigenvalue l(l + 1) of the
functions, but not completeness). The Regge-Wheeler entity's extraction note also refers to the imported Fact
(not pinned) and should be in the repointing decision.

**Fixes (exact).**
1. technical: replace "Completeness, the one analytic step, follows from" by "Besides the sphere-mean formula
   (divergence theorem and polar integration), the analytic step is completeness, which follows from".
2. lay: replace "the counting and the non-overlap come from a pairing of polynomials in which multiplying by the
   squared distance and taking the Laplacian undo each other, and only the completeness needs a short argument
   from calculus" by "the counting comes from a pairing of polynomials in which multiplying by the squared distance
   and taking the Laplacian undo each other, the non-overlap from that pairing together with a formula for averages
   over the sphere, and the completeness from a short argument from calculus".
3. Extraction note: add to decision (1) synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-
   least-two (its note cites the imported Fact for (C1)); add to lineage (related, not premises)
   synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres and
   synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials.
4. (Optional) extraction.open_problem: op.helicity-per-boundary-mode, the op of the result it serves.

---

## 2. synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived (v1)

**Checks.** checkone: 8/8 pass. Perturbations:
- ho_p1: surface divergence without its radial term (div_S b = <grad B>_0). FAIL of
  check_surface_operators_do_not_depend_on_the_extension; the other 7 still pass (the extensions used elsewhere
  happen to have zero radial term on S^2: for G = Q grad F - x EF, x.((x.grad)G) = 0 on S^2). Caught, by one check.
- ho_p2: quarter turn with the bivector on the left, *b = <I3 x b>_1 (rotation sense reversed). FAIL of the
  quarter-turn check and of the polynomial split. Caught.

**Recomputation (own route).** (1) The textbook Laplace-Beltrami operator in angles gives -6Y on x1x2 and -12Y on
x1^3 - 3x1x2^2, and equals grad^2 F - E^2 F - EF on a non-harmonic test polynomial. (2) The 30 fields
x.(x ^ e_k x^a), |a| <= 2, evaluated at 120 rational points of S^2 (inverse stereographic projection), have rank
23, the entity's number (15 gradient channels of degrees 1 to 3, 8 quarter-turned of degrees 1, 2).

**Proof steps.** (i) the extension lemma ((Q - 1)C near S^2), the three cancellations on S^2, the Laplacian
computation (div G = grad^2 F - 3EF - E^2 F, x.((x.grad)G) = -2EF), the quarter-turn algebra ((I3 x)^2 = -1), and
div_S *b = -curl_S b (the term differentiating x is sum e_i ^ B ^ e_i = 0; x.(I3 (W ^ x)) = 0): all correct.
(ii) shell divergence theorem with B = b(x/|x|): coefficient int_1^2 r dr = 3/2, correct; Green and the Gram
identities correct. (iii) the key step: x.(grad ^ B) = EB - grad(x.B) + B = 0 for the degree -1 tangent extension;
so grad ^ B = lambda I3 x, lambda = curl_S b = 0 on S^2; div_S b = grad.B on S^2; homogeneity of degree -2 makes
grad B = 0 on R^3 minus 0; components harmonic; the formula of (i) at degree -1 gives Delta_S b_i = 0; Green gives
grad_S b_i = 0. Correct, and it avoids simple connectivity as claimed. (iv) correct (degrees, zero means, unique p,
q via the norm identity). (v) K(x) constant (basis-independent sum, rotor invariance, transitivity), the sup bound,
the derivative bound ||d^gamma h|| <= (l(2l+1))^{|gamma|/2}||h|| (from grad h = grad_S h + l x h on S^2 and
d_i h in H_{l-1}), the shell bound (the exponentials |x|^{+-l} cancel in Leibniz; the stated (l+1)^{2|alpha|+1} is
weaker than what the argument gives, so it holds), rapid decay by k-fold Green, uniform convergence with all
derivatives, identification of the uniform and L^2 limits: correct. (vi) density via tangential projection of
polynomial approximants, |b - a| <= |b - f| pointwise: correct.

**What is assumed.** Named: divergence theorem on a shell, the representation of a smooth function vanishing on
S^2, termwise differentiation. Used and not named: rotation invariance of sigma (step (v), "preserves sigma"; it
follows from rotation invariance of volume and the cone definition of sigma) and that a function with zero surface
gradient on the connected sphere is constant (step (iii)). Both are elementary; the first should be named.

**Coverage of the imported Fact as used.** current-boson (vii): smooth split grad_S p + *grad_S q, no harmonic
one-forms, orthonormal channel basis of the square-integrable tangent fields, norms l(l+1): all in (i), (ii),
(iii), (v), (vi), with the same *a = a.(I3 x). horizon-channels (C2): covered by (v). Warner's general statement
(any compact manifold, every degree, finite-dimensional harmonic spaces, de Rham) is not derived, and the entity
says so. No store user pins those parts.

**Pins and past cone.** uses: SH@1 (v1, current); premise() called in every check; past cone = SH only, no
postulate, no import. SH is cited at the clauses used ((ii), (iii), (iv), (v)), and they say what is needed.

**Overclaim hunt.**
- one-liner: "On the two-sphere every tangent field is uniquely grad_S p + *grad_S q" is stronger than (v), which
  is for smooth fields, with p, q smooth and unique up to additive constants; for square-integrable fields the
  entity proves only the orthonormal basis (vi), not potentials p, q.
- lay: "because a sphere has no holes" names the intuition the proof deliberately avoids; acceptable as intuition,
  optional to change.

**Duplicates.** Not a duplicate. Related: synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-
spheres at n = 2 states that the nonzero one-form eigenspaces split into exact and coexact parts with the coexact
eigenvalues (l + 1)l, which matches the channel norms here; it does not state completeness or the absence of
harmonic one-forms. Cite in lineage.

**Fixes (exact).**
1. one-liner: replace "every tangent field is uniquely $\nabla_{S}p + \star\nabla_{S}q$ with" by "every smooth
   tangent field is $\nabla_{S}p + \star\nabla_{S}q$ with $p, q$ smooth and unique up to constants,".
2. Extraction note "Analytic background used and not reproved" and proof Scope: add "the rotation invariance of
   sigma (from that of volume)".
3. Lineage (related, not premises): synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres;
   decision (1): add the Regge-Wheeler entity's note, as for SH.

---

## 3. synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level (v1)

**Checks.** checkone: 8/8 pass. Perturbations:
- ym_p1: fermion propagator numerator p - k + m replaced by p - k - m. FAIL of both Dirac-line checks and of the
  two-quantum norm check. Caught.
- ym_p2: ghost pairing <c1 cb2, cb1 c2>_K = -1 instead of 1 (the signature (11, 7) is unchanged by this). FAIL of
  the two-quantum check through norm = transverse sum. Caught; the norm identity is not vacuous.
- ym_p3: sign of the exchange propagator in the four-quantum amplitude flipped. FAIL of the four-quantum check.

**Recomputation (own route, own Cl(1,3), sympy).**
- Dirac line at the stored instance, with lambda and nu symbolic: Pi(Gamma_A(k1, w)) = (1 + lambda) Pi(w)
  - lambda (k2.w)/q^2 Pi(k1) and the mirror, Pi(Gamma_S(k1, w)) = -nu (k1.w) Pi(1), for the four basis vectors
  and one generic w: all hold. q^2 = 100, scalar part of alpha-hat = 22/25, Pi(1) scalar part -18,
  Pi(k1 + k2) = 0. Agrees with the entity.
- First-order collinear residual recomputed by hand from the six placements of L_A and the two of the ghost term:
  N(ab(f123 + f213) - (a + b)^2(f312 + f321)); determinant of rows (1, -4), (-2, -1) is -9. Agrees.
- Four gauge quanta on a second, independent kinematic family (k = (3,1,2,2), (3,-1,-2,-2), (-3,2,1,2),
  (-3,-2,-1,-2)), c_s, c_t, c_u, mu symbolic: A_mu = (c_s - c_t + c_u)R + (mu - 1)C on all 27 triples. Agrees.
  New: at e_1 = k_1 the three contact structures satisfy C_s - C_t + C_u = 0 identically (rank 2), and the rank of
  [R, C_s, C_t, C_u] over the 27 triples is 3, so R is not in the span of the contact structures.

**Proof steps.** Couplings from (1/2)<F F>_0 + s Psi of the pinned field-level result (clause (v), v3): correct,
with the normalisation stated in the note. (i) AAc sector: I recomputed div T_A term by term (term 1 matches after
a <-> b, term 2 after the cyclic relabelling, term 4 after a <-> b; S^{ab} symmetric; grad^2 term on shell):
correct, and indeed no Jacobi identity is used. Converse at K = 0: correct. cbar c c sector: correct, with the
odd-derivation sign. Dirac sector: (p' + m')(p - p')(p + m) = (m - m')(p' + m')(p + m), the K = 0 instance
(Q(p) = 16, k = p' - p = -(7/6)(g0 + g1) null, scalar part 49/2): correct. (ii) the identities
(p - k1 + m)k1(p + m) = 2(k1.p)(p + m) and its mirror: correct; closure via criterion (iii)(a) of the pinned
ghost-quanta result (v1) with alpha-hat = Pi(k2)/q^2, beta-hat = -alpha-hat: correct; norm via (iii)(b): correct.
(iii) signature (10, 6) + (1, 1) = (11, 7); the eight images have A-parts spanning 7 dimensions (u (x) k2 and
k1 (x) w meet only in k1 (x) k2), and the one relation carries no ghost part since Q(k1) = Q(k2) = 0, so rank 7 at
every k1.k2 != 0, not only at the instance; rank rule of the pinned positive-physical-space result (i) (v1),
hypotheses met: (4, 0). Correct. (iv) the lemma and the channel reduction to (c_s - c_t + c_u)R + (mu - 1)C:
correct (and confirmed on a second family).

**Defects found.**
1. Hidden hypothesis in (ii). The formal statement writes the gauge-exchange term with colour factor
   [X_a, X_b], i.e. it assumes [X_a, X_b] = f_abc X_c. The formal setting only says "a real module W on which the
   gauge algebra acts by generators X_a", while in (i) f is a general tensor; the identity is stated only in the
   Reading. With the exchange colour factor written as lambda f_abc X_c, the non-ghost part of the antisymmetric
   contraction is ([X_a, X_b] + lambda f_abc X_c) Pi(w) (my computation; for X_a = t L_a of so(3) closure needs
   lambda = -t), so the second-order condition forces the representation property with lambda = -1 as its
   normalisation. As written, "exactly when lambda = -1" is true only under the unstated hypothesis.
2. Gap in the converse of (iv). "Holds for every colour assignment exactly when Jacobi and mu = 1" needs (a) that
   R is not a combination of the contact structures (else a non-Jacobi f could be compensated by some mu != 1), and
   (b) that the contact term is nonzero for some colour assignment. The proof gives neither; the check tests the
   non-Lie bracket only at mu = 1. Both are true: (a) computed above (rank 3 against 2); (b) for colours (a, b, a, b)
   c_s = sum_e f_abe^2, c_t = 0, c_u = -c_s, so the contact term is (mu - 1) c_s (C_s - C_u) (using
   C_t = C_s + C_u), nonzero for some polarisations when f_ab. != 0 since C_s, C_u are independent (rank 2). For f = 0 (abelian)
   mu is not fixed, so the clause needs "f != 0".
3. Lay overstates scope: "This result checks the first two steps of it directly ... The later steps, which involve
   loops of virtual particles, are not done here" implies the whole second step is done; only its tree-level part
   is. "It also checks that probabilities come out positive at this step" holds only in the two-gauge-quantum
   sector of the Dirac channel.
4. Technical: "This result derives in the store's variables what that theorem says at the first two orders on
   tree level" does not say that the first-order statement is the symbol (density) form and that the passage to
   [Q, T_1] = I_4 div T_{1/1} is argued. The formal Reading (1) and the note do label it argued; technical and
   one-liner do not mention it (the one-liner states only the density form, which is accurate).
5. (Nit) Proof, "Symbols": the sentence that the symbol map is injective modulo the ideal of the free field
   equations is not needed for either direction (the forward direction is shown on densities, the converse uses
   only that a divergence has zero symbol at K = 0) and, for the Clifford-valued Dirac equations, is not proved.

**Symbol-to-operator step.** Labelled argued in the formal Reading (1) and the extraction note ("argued in the
Reading and not reproved"). Not labelled in technical (defect 4).

**Scope (tree level, second order) at every level.** Title: yes ("second-order tree"). One-liner: yes ("at second
order on tree level ... loops stay imported"). Formal: yes ((ii), (iv), Reading (2), (4)). Technical: yes ("What
stays imported is everything beyond tree level"). Lay: no (defect 3).

**Pins and past cone.** Four pins, all at current versions (field-level BRST @3, free Krein @1, ghost quanta @1,
rank rule @1); each cited clause says what is used. premise() is called in every check for the premises it uses.
Past cone (cone tool): 9 entities, all proved or imported (imported: brst-kugo-ojima-strocchi-and-gribov,
maxwell-stress-spacetime-algebra, via the premises); no postulate. The Hurth Fact is in lineage only, correctly.

**Duplicates.** Not a duplicate. Parallel to clause (iv) of the ghost-quanta result (scalar line under Hypothesis
(T)), which it mirrors for a Dirac line. No stored entity has the first-order divergence, the four-quantum
Ward identity or the Dirac two-quantum closure.

**Fixes (exact).**
1. Formal (ii), after "for polarisations $u$ at $k_{1}$ (colour $a$) and $w$ at $k_{2}$ (colour $b$),": insert
   "with the generators representing the bracket, $[X_{a}, X_{b}] = f_{abc}X_{c}$ (hypothesis; the gauge-exchange
   term has colour factor $f_{abc}X_{c}$, written below as the commutator),". Alternatively, and stronger: write the
   exchange term as $\lambda f_{abc}X_{c}V/q^{2}$ and state that the antisymmetric part is closed exactly when
   $\lambda f_{abc}X_{c} = -[X_{a}, X_{b}]$, so that with $\lambda = -1$ the condition forces the representation
   property. Mirror in the one-liner: "exactly at self-coupling $-1$ (with $[X_{a}, X_{b}] = f_{abc}X_{c}$)".
2. Formal (iv): replace "holds for every colour assignment exactly when the bracket satisfies the Jacobi identity
   and $\mu = 1$" by "holds for every colour assignment exactly when the bracket satisfies the Jacobi identity and,
   for $f \ne 0$, $\mu = 1$". Proof (iv), at the end, add: "Conversely: at $e_{1} = k_{1}$ the contact structures
   satisfy $C_{s} - C_{t} + C_{u} = 0$, and $R$ is not a combination of $C_{s}, C_{u}$ (the check computes the rank
   of $[R, C_{s}, C_{t}, C_{u}]$ over the triples: $3$); so vanishing for every polarisation forces the Jacobi
   combination to vanish and then $(\mu - 1)((c_{s} + c_{t})C_{s} + (c_{u} + c_{t})C_{u}) = 0$; at colours
   $(a, b, a, b)$, $c_{s} = -c_{u} = \sum_{e}f_{abe}^{2}$ and $c_{t} = 0$, so this is
   $(\mu - 1)\sum_{e}f_{abe}^{2}\,(C_{s} - C_{u})$, with $C_{s}, C_{u}$ independent; for $f \ne 0$ it forces $\mu = 1$."
   Check: add the rank computation (rank of the 27 x 4 matrix [R, C_s, C_t, C_u] = 3, of [C_s, C_t, C_u] = 2) and
   one non-Lie colour assignment failing at mu = 2 and mu = 1/3 as well as mu = 1.
3. Lay, second paragraph: replace "This result checks the first two steps of it directly, in the series' own
   algebra." by "This result checks the first step and the part of the second step without loops directly, in the
   series' own algebra."; replace "It also checks that probabilities come out positive at this step once the ghosts
   are counted." by "It also checks, for a matter particle and antiparticle turning into two force carriers, that
   probabilities come out positive once the ghosts are counted."; replace "The later steps, which involve loops of
   virtual particles, are not done here and remain imported." by "The loop part of the second step and all later
   steps are not done here and remain imported."
4. Technical, first paragraph: after "at the first two orders on tree level" add "(at first order in the form of the
   classical density; the passage to the operator identity of the source is argued)".
5. Proof, "Symbols": delete "The symbol map on polynomials multilinear in the legs is injective modulo the ideal of
   the free field equations ($Q(k)$ is an irreducible quadric, so the polynomials vanishing on the null cone are its
   multiples), so an identity of symbols on the null cone is an identity of densities modulo the free field
   equations, and", keeping "a divergence has symbol zero at every configuration with $K = 0$."

---

## Cross-entity notes
- No contradiction among the three. The Hodge entity pins SH@1 and uses exactly SH (ii), (iii), (iv), (v).
- Repointing (maintainer): current-boson clause (v) to SH; clause (vii) to SH and Hodge; horizon-channels (C1)
  scalar half to SH, (C2) to Hodge. The spinor half of (C1) (hypothesis (SH) of current-boson (viii)) and the
  transverse trace-free 2-tensor statement in the Regge-Wheeler note are not reached by either entity, and neither
  claims them.
- All three are transport-absent and say so; none presents a standard result as new.
