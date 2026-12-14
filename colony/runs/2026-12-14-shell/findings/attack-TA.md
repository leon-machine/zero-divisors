# attack-TA (constructive), run 2026-12-14-shell

Status of this file: written before any computation beyond what RUN.md discloses; updated as work proceeds.
Sections at the end are kept current.

## 0. Orientation (direct lookups, no computation)

Read: BRIEF, POLICIES, RUN.md, conventions (model, notation, units U1 to U6, "Where the unit stands", GTG), and
the stored entities named in the task. What the store already holds that bears on the clauses:

- Taxonomy. `obj.transport.obstruction-types` v1: type N is a null vector v TOGETHER WITH the annihilating
  idempotent wv of a hyperbolic partner (vw + wv = 1); type P a non-central idempotent, prototype (1 + u)/2,
  u^2 = 1; type C a central idempotent. `transport.exhaustiveness-...` v4 (2): for p - q not 1 mod 4 every
  annihilating idempotent is non-central, "type P, refined to type N exactly when the annihilating idempotent
  is the wv of a hyperbolic pair". `note.transport.hyperbolic-partner-supplies-annihilating-idempotent`: the
  choice of w is sheared by the null rotations, no equivariant choice in any ascent
  (`transport.no-go-level-elements` v5). `transport.type-p-self-repairing`: for an idempotent the identity is
  an equivariant pseudo-inverse, increment (0,0).
- The run's premise "the taxonomy is never applied to momenta" is not accurate: `rungs.fact-null-momenta-
  invite-one-rung` v7 applies the no-go, minimality and totality to the null momenta p^i of n conformal
  spinors (ideal points [p + n_inf/2]). So the third structure of clause (D) is already stored for momenta.
  What is not stored (find_text: "spinor-helicity", "principal spinor", "k F k", "little group" give nothing
  on this) is the symbol-as-zero-divisor statement, the typing of the two shells, and the photon line as the
  square of the spinor line. The curvature line as the square of the photon line IS stored (curvature theorem
  (iv)).
- Stored equations and modules. Massless spinor: even psi, S_k = {psi in Cl^+(1,3): k psi = 0}, real dim 4,
  = Lambda(k) Cl^+ with Lambda(k) = k gamma_0/(2 k_0) (`field-theory.second-quantisation` (1),
  `synthesis.massless-frequency-sign-...` (i), `synthesis.two-units-...`). Dirac: even form
  D psi I sigma_3 = m psi gamma_0, amplitudes {psi_0: p psi_0 = m psi_0 gamma_0}; the stored bijection
  psi -> psi w, w = (1 + gamma_0) q, q = (1 + sigma_3)/2, onto the left ideal Cl(1,3) q carries it to
  (R_{I_4} D - m)(psi w) = 0, the sign of the stored line S(k) = (k - m)^{-1} (`two-units` (iii)).
  Maxwell: bivectors f with k f = 0, real dim 2, I_4-stable (`field-theory.fock-space-maxwell-modes` (2)).
  Gravity: W in the 10-dimensional space with k W(B) = 0 for all B; one line c (f|B) f (curvature theorem).
- (D): `synthesis.helicity-one-pair-modes-...-quasi-spins`, `synthesis.helicity-two-composites-...`,
  `synthesis.fluctuation-forms-...`, `field-theory.no-canonical-commutation-relations-tower`: pair modes of
  helicity one are quasi-spins; four-fermion helicity-two modes have non-number commutators; canonical
  commutators arise only for normal (helicity-zero) density modes on edge-clean vectors or in a mean-square
  limit over many blocks.

## 1. Routes

R1 (the run's own). Work in the left regular module of Cl(1,3) and the stored submodules (Cl^+, the left ideal
   Cl(1,3) q, bivectors, the 10-dimensional space of free curvatures). Symbol = left multiplication L_k or
   L_{k-m}. Type by the stored definitions. Powers through the two-sided annihilator
   ker L_k intersect ker R_k = k Cl k and the bilinear map (psi, phi) -> psi X rev(phi).
   Delivers: (A), (B) powers and weights, (C) idempotent. Needs: nothing outside Cl(1,3). Fails if: a stored
   equation is not a left multiplication in its stored module (K1), or the products psi X rev(phi) leave the
   photon line or are not bilinear for the unit the conventions assign (K2).
R2 (from another subject: the conformal spinors of the one-relation results). Work in Cl(2,4) on
   CS = Cl^+(2,4) P. The incidence line L_x of a point; each vacuum [u] on it has a three-dimensional
   isotropic system W_u containing X(x); the stored clause (3) says the choice of [u] is "a null direction at
   the point". Test: W_u meets spacetime in a real null line R k_u and the massless spinor line at k is the
   vacuum [u] (so the "momentum twin" is not a twin but the same line), and separately the momentum-space
   reading: the line of k is L_0 intersect L_k when the momentum point X(k) is null-separated from the origin.
   Delivers: the dictionary of (B) as a theorem, and the test of (E). Needs: an exact model of CS. Fails if:
   the line in CS carries I_6 with a sign that clashes with I_4 in a way the powers cannot absorb.
R3 (own). The shell as the locus where L_k is a differential: L_k^2 = Q(k), so on the shell ker L_k contains
   im L_k and the question is the homology; compare with the stored free BRST charge (the Krein entity).
   And one generator up: K = k + m e_- in Cl(1,4) inside Cl(2,4) has Q(K) = Q(k) - m^2, so the massive shell
   is a null cone one generator up. Tests whether "type P at m > 0" is stable under ascent, which decides
   the sentence of (E). Fails if: the homology is zero and says nothing; or K is not related to k - m on any
   stored module.
R4 (for (D)). Element level: the Witt pair (k, k*), the bivector lines P_k, P_{k*} and their brackets (the
   root decomposition of the bivector algebra at a null pair); the trace obstruction in finite dimension; then
   second quantisation over the lines with tower planes in a small exact model, to see whether an even power
   has a number-valued commutator in the null vacuum.

Choice: R1 as the backbone of (A), (B), (C), because it uses the stored modules and the stored definitions
verbatim and every statement is a finite exact computation at rational momenta plus a short proof. R2 only for
the dictionary clause of (B) and for (E). R3's two tests are run inside (B) (gauge direction) and (C)/(E)
(the null vector one generator up). R4 for (D).

## 2. Kill conditions: how each is tested (registered before computing)

K1. For each of the four fields compute, at rational momenta on and off the shell, the solution space of the
    stored equation in its stored module and the kernel of L_k (or L_{k-m}) on the module named in (A); K1
    fires for a field if they differ, or if the only module in which the equation is a left multiplication is
    not one the store uses. Expected weak point: the Dirac field in the even form, where the stored symbol is
    psi_0 -> k psi_0 - m psi_0 gamma_0, a map Cl^+ -> Cl^-, not multiplication by an element; the test is
    whether the stored map psi -> psi w carries its kernel onto ker L_{k-m} on Cl(1,3) q. For gravity: whether
    "fixed by its source off the shell, by the reciprocal" holds for the curvature (candidate identity
    k R_k[h](B) = - Ric(B . k), to be checked with the stored signs) and not only for h modulo displacements.
K2. Compute span{psi X rev(phi)} for psi, phi in S_k and compare with the stored photon line; dimension must
    be 2, pure grade 2; bilinearity must hold for L_{I_4}; the rotation phase must double. Fires on: other
    grades, wrong dimension, bilinearity only for the right unit I sigma_3 (then the power lands in
    span{1, I_4} only after an identification the conventions forbid), no covariance under all rotors. For
    helicity two the stored clause (iv) of the curvature theorem is re-read, not re-proved.
K3. (a) null k: exhibit the partner and the idempotent k* k; (b) massive: k - m is a scalar multiple of an
    idempotent (1 - k/m)/2 and is annihilated by (1 + k/m)/2; test whether it is ALSO type N in Cl(1,3) by the
    stored criterion (annihilating idempotent of the form wv); (c) ascent: test equivariance of a
    pseudo-inverse on each shell (the stored no-go for N, the stored identity repair for P), and whether any
    statement of (A) to (D) changes when Cl(1,3) is replaced by Cl(2,4). K3 fires in its second half if
    nothing is resolved by the completion.
K4. Compute {.,.} and [.,.] for the candidate pairs at helicity 1/2 (k, k*), 1 (f in P_k, f* in P_{k*}),
    2 (their squares as maps), and the same after second quantisation in a small model. Fires if every
    commutator found is a non-scalar element (or state-dependent) and every scalar bracket is an
    anticommutator.
K5. List what of (A) to (C) is textbook, with the prior art from memory, and claim only what is not.
K6. Check whether the n-th power of the line exists with weight n/2 for every n on the same terms.

## 3. Results so far (scratch in work/TA/a1.py to a5.py; all exact, rational momenta)

Correction to the run's premise, found in orientation: the store already applies the transport to momenta
(`rungs.fact-null-momenta-invite-one-rung` v7). What is new below is the symbol and its type per field, not
the idea of a null momentum as a zero divisor.

### (A) symbol and type
- Massless spinor. Module Cl^+(1,3) (the stored even form); symbol L_k: Cl^+ -> Cl^-. Kernel = S_k, real dim 4
  at null k (5 momenta), 0 off the cone. [computed; proved in general: ker L_k = im L_k = k Cl when Q(k) = 0,
  since L_k^2 = Q(k) and rank L_k = 8.]
- Dirac. In the module the conventions fix (even form) the symbol is psi_0 -> k psi_0 - m psi_0 gamma_0, a map
  Cl^+ -> Cl^- that is NOT multiplication by an element. Under the stored bijection psi -> psi w onto the left
  ideal Cl(1,3) q it becomes L_{k-m}: the even-form amplitudes (dim 4 on the shell, 0 off it) map exactly onto
  ker L_{k-m} on Cl(1,3) q at 5 massive on-shell momenta, 2 null (m = 0) and 2 off-shell. [computed; the proof
  is two lines from `two-units` (iii): (psi gamma_0) w = psi w.] K1 does not fire for the Dirac field, with
  the module stated as the ideal and the unit the right unit R_{I_4} there (= R_{I sigma_3} on the even field).
- Maxwell. Module: bivectors inside the left regular module; k F = J; off the shell F = k J / Q(k), a pure
  bivector exactly when k . J = 0; on the shell the kernel is the stored photon line. [computed, proved]
- Gravity. For the FULL stored first-order curvature (not only the free one) the identity
      k R_k[h](B) = - Ric(B . k)      (all k, all symmetric h, all bivectors B)
  holds with the stored signs [computed at 7 momenta x 3 random symmetric h x 6 blades; proof: k ^ R(B) = 0 is
  stored clause (i)(c) and k . R(B) is two lines]. So off the shell R_k[h](B) = - k Ric(B . k) / Q(k): the
  curvature is fixed by its Ricci map, hence by the source, through the reciprocal of k; on the shell the
  homogeneous equation is the stored k W(B) = 0. This closed form is not in the store (find_text).
  K1: NOT FIRED for any of the four fields.
- Types. Null k: partner k* = gamma_0 k gamma_0 / (4 k_0^2), {k, k*} = 1, idempotent e = k* k, k (1 - e) = 0,
  and the stored projector of `field-theory.second-quantisation` (1) is Lambda(k) = k gamma_0/(2 k_0) = k k*
  = 1 - e: the complement of the type-N idempotent, with the time-reflected momentum as partner. [computed at
  4 momenta; proved]. Massive: k - m = -2m (1 - e_m), e_m = (1 + k/m)/2 idempotent, not central,
  (k - m) e_m = 0, ker L_{k-m} = e_m Cl (dim 8), no element of pure grade and none of pure parity in the
  kernel, so no annihilating idempotent of the form wv (which is even): type P and not type N in Cl(1,3), by
  the stored criterion of the exhaustiveness theorem (2). [computed; proved by parity]. Off both shells the
  inverse is (k + m)/(Q(k) - m^2). K3 first half: NOT FIRED.
- The ascent rule in momentum space. Type P: (k - m)/(4 m^2) is a pseudo-inverse of k - m on the shell,
  a polynomial in k and so equivariant under every rotor: the stored identity repair, in this normalisation.
  Type N: the stored no-go applies verbatim to the cone of momenta (signature (1,3), n = 4 >= 3): no
  equivariant pseudo-inverse of null k in any ascent; a null rotation 1 + k v/2 fixes k, fixes S_k and P_k
  pointwise, and moves the partner k* (computed: by a vector with a k-component and a transverse component).
  Physical reading (argued; prior art from memory: Wigner 1939 little groups E(2) against SO(3); Weinberg 1964
  on the absence of a covariant polarisation vector for helicity one): the non-covariance of every partner is
  the reference-vector (gauge) freedom of massless fields; the covariant idempotent at m > 0 is Dirac's energy
  projector and blows up as 1/m.
- Type C. Not in Cl(1,3) (p - q = -2), not in Cl(2,4) (-2), not in the complexification Cl(2,3) (p - q = -1,
  central unit I_5 of square -1): stored exhaustiveness (3). It occurs in two places next door: (a) the
  complexified EVEN algebra Cl^+(1,3) + Cl^+(1,3) I_5 has the central idempotents (1 +- I_4 I_5)/2: identifying
  I_5 with +-I_4 on even values is choosing one of them, which is exactly what the conventions' rule "two units
  are never identified" forbids; the symbol k exchanges the two ideals. (b) Cl(1,4) (p - q = 1 mod 4), the
  one-generator extension in which K = k + m e_- is a null vector on the massive shell (see (C)).
  So type C does not occur ON a shell; it is the sign of the unit / of the mass.

### (B) one line of vacua
- Two-sided annihilator. ker L_k intersect ker R_k = k Cl k, real dim 4, grades 1, 2, 3: span{k}, the stored
  photon line P_k (grade 2, dim 2), span{I_4 k}. [computed at 5 momenta; proved]
- Powers. S_k X rev(S_k) for even X spans exactly P_k (dim 2, pure grade 2); for odd X exactly
  span{k, I_4 k}. On each Weyl ideal l_k^{+-} = S_k q_{+-} (real dim 2, one line over span{1, I_4}) the map
  (psi, phi) -> psi sigma_1 rev(phi) is symmetric, bilinear for LEFT I_4, nonzero, onto P_k. And
  psi gamma_0 rev(psi) is a positive multiple of k. So: momentum = the sesquilinear square, photon line = the
  bilinear square, curvature line = fourth power (stored clause (iv) of the curvature theorem). [computed at 4
  momenta; proofs two lines each]. K5: this is p = lambda lambda-tilde, F_AB = phi o_A o_B,
  Psi_ABCD = psi o_A o_B o_C o_D (spinor-helicity; Penrose's null fields; Petrov type N), in the spacetime
  algebra.
- Unit (answers TB 2). On l^+ (ideal Cl^+ q_+): L_{I_4} = + R_{I sigma_3}; on l^-: L_{I_4} = - R_{I sigma_3}
  (computed; stored `two-units` (i)). The power is taken with left I_4 (U1: I_4 on even values); with it both
  chiral lines square onto the same P_k with the same unit, and the stabiliser phase doubles with one sign:
  S_k: exp(-I_4 theta/2), P_k: exp(-I_4 theta) (computed, cos theta = 7/25; matches the stored
  `massless-frequency-sign` (i)). Read with the right unit I sigma_3 instead, the square of l^- lands in P_k
  with -I_4: a matching with a sign, not an identification. K2: NOT FIRED under U1.
- Stabiliser. Null rotations 1 + k v/2 act as the identity on S_k and P_k (computed, 3 per momentum), so
  the stabiliser acts through the rotation alone with weights 1/2, 1, and 2 on the stored curvature line.
- Polarisation sums. Stored photon sum on the cone = -1/2 <A k B k>_0 for all 36 pairs of blades (computed at
  3 null momenta against the stored quadratic and at 4 against the transverse sum; off the cone the two
  polynomials differ by a multiple of Q(k), as the stored theorem allows). The sums are sandwiches by the
  symbol: degree 1 (k gamma_0 = 2 k_0 Lambda(k)), 2 (B -> -1/2 k B k), 4 (the tensor square).
- Gauge direction. Grade-one annihilator = span{k} = the stored pure-gauge polarisation; the stored
  field-strength map eps -> k ^ eps on k-perp is L_k there, its kernel is span{k} and its image P_k.
- Dictionary with the vacuum lines (Cl(2,4), CS = Cl^+(2,4) P, a4.py). L_0 = ker n_0 on CS has real dim 4;
  for every sampled u in L_0 the real spacetime vectors annihilating u form one null ray R k_u, and the real
  part of W_u is span{n_0, k_u}; for null k, ker(k) on L_0 = L_0 intersect L_k, real dim 2 (4 momenta); for
  Q(k) != 0 it is 0 (3 momenta); L_k has dim 4 for EVERY k, massive ones included. On L_0, right I_6 = - left
  I_4 (on L_inf, +). Grade-3 parts of u X rev(u') for u, u' on the line of k: span{n_0 k m_1, n_0 k m_2} =
  n_0 ^ P_k. THEOREM: the vacuum [u] on the point's line and the massless spinor line of k_u are one object;
  the "null direction at the point" of the stored clause (3) is the ray of k_u. READING: calling X(k) a point
  of a completed momentum space; nothing stored uses it beyond `rungs.fact-null-momenta-invite-one-rung`.

### (C) the massive shell
- k = k_1 + k_2 with k_1.k_2 = m^2/2; a = k_1/m, a* = k_2/m is a Witt pair, {a, a*} = 1, and
  e_m = (1 + a + a*)/2: the massive symbol is m (a + a* - 1), the self-adjoint combination of a ladder pair
  where the massless symbol is the ladder operator itself. [computed, 3 momenta; proved]
- For Weyl spinors psi_1, psi_2 in Cl^+ q_+ with k_i = psi_i gamma_0 rev(psi_i) and bracket z in span{1, I_4}
  defined by rev(psi_1) psi_2 = z sigma_1 q_+ (antisymmetric): Q(k_1 + k_2) = 2 k_1.k_2 = |z|^2 [computed, 5
  pairs: 1, 40, 17, 0, 36]. This is the stored two-spinor mass formula in the spacetime algebra (the factor 2
  is the normalisation of spinor to vector).
- One generator up: K = k + m e_- has Q(K) = Q(k) - m^2; on the shell v = K/2m, w = (k - m e_-)/2m is a
  hyperbolic pair and vw = (1 + u)/2 with u = e_- k/m a unit bivector: in Cl(1,4) the massive shell is type N.
- Verdict for (C): the type-P idempotent is a function of the total momentum alone; the stored massive
  objects (two constituents, their bracket, the internal U(2)) are the fibre over it: the choices of the split
  k = k_1 + k_2. Related, not the same object; the stored formula computes the m in e_m. Unit: e_m commutes
  with the right unit only; left I_4 maps the kernel of k - m to that of k + m (stored).

### (D) the pair (element level; a5.py)
- {k, k*} = 1, [k, k*] = B (boost bivector, B^2 = 1). Two distinct null momenta: {k_1, k_2} = 2 k_1.k_2 != 0
  (= 4 for (1,0,0,1), (3,2,2,1)). So (k, k*) is not a mode pair across momenta (answers TB 4): it is the
  one-particle projector pair, Lambda(k) = k k*.
- Even algebra: f = k m_1 in P_k, f* = k* m_1: f^2 = f*^2 = 0, {f, f*} = 1, [f, f*] = B; {k m_2, f*} = +-I_4.
  Cl^+(1,3) is the algebra of ONE fermion mode over span{1, I_4} whose annihilators are the photon line.
- Helicity two (maps W = (f|.) f, W* = (f*|.) f* of bivectors): neither {W, W*} nor [W, W*] is a number
  (ranks 4, traces 1 and 0).
- K4: FIRED at the element level. Details and the second-quantised test in section 5.

## 4. Answers to "For TA" in attack-TB.md (read midway)
1. Module: the left ideal Cl(1,3) q, q = (1 + sigma_3)/2, reached from the even field by the stored bijection
   psi -> psi w, w = (1 + gamma_0) q; there the symbol is L_{k-m} and the unit is the right unit R_{I_4},
   which is R_{I sigma_3} on the even field. On the even field itself the symbol is L_k - m R_{gamma_0} and is
   not multiplication by an element; I say so in the statement.
2. Unit: the powers use LEFT I_4 (U1) on both chiral lines; relative to the right unit I sigma_3 the sign is
   + on Cl^+ q_+ and - on Cl^+ q_-. Named as a matching with its sign; no identification.
3. Ascent: none is used. The no-go half of the type-N rule transfers verbatim; the repair half (points of the
   quadric) is used by no stored field-theory result. Ledger: transport-absent for (A), (C), (D);
   transport-convenient only for the dictionary clause. The sentence of (E) is a reading (section 6).
4. Not a mode pair: only the one-particle projector pair.

## Filing plan (so that TB does not duplicate)
Entity 1: the shell as the zero-divisor locus of the momentum symbol ((A), (B), (C)), with the identification
with the stored taxonomy, the closed form k R(B) = -Ric(B.k), the powers and the dictionary.
Entity 2 (only element-level, constructive side of (D), and (E)): what the Witt structures at a null momentum
give (the one-particle projector; one fermion mode on the even algebra; no number-valued bracket at helicity
two; the completion's plane and the null vector one generator up). I do NOT file: the central term of pair
modes for general channel matrices (TB's T4c), Weyl-algebra parity (T4d), the inversion-covariance
counter-models in other dimensions (T3d). If TB files a scope theorem on the ascent rule, my entity 2 keeps
only the brackets and cites nothing of it.

## 5. Second pass (after reading attack-TB.md in full)

Answers to TB's later questions (its "For TA" 3, 5, 7), all applied in entity 1:
- (3) Dimension. Agreed and stated: "line" means one chiral line l_k^+ or l_k^-; S_k has two dimensions over
  span{1, I_4}, its symmetric square three, and every product psi X rev(phi) with X even lands on the one line
  P_k. The two chiral lines have the same square; the photon's two helicities are the two frequency signs on
  P_k, not the squares of the two chiral lines.
- (5) Presentation. Agreed and stated: "type P" is a statement about the element k - m of Cl(1,3); clause (vii)
  gives the null vector K = k + m e_- one generator up, and the Reading says the invariant is the stabiliser.
- (7) Not filed by me: anything on the reciprocal of positions acting on fields (TB's entity). My clause on (E)
  is one sentence of the Reading of entity 1.

One correction found while writing the check (worth a sentence in the record): on the cone, "k annihilates the
first-order curvature" is NOT the same as "free". The maps h with k R_k[h](B) = 0 for every B are those with
Ric(b) = lambda (b . k) k: a seven-dimensional space, the stored six-dimensional kernel of the Einstein map plus
one direction (the identity map, lambda = 1, a source of the form b -> (b . k) k). The rank of h -> k R_k[h] is
3 on the cone and 6 off it. The stored free equation is posed on the free curvatures W, where the solutions are
the stored line; entity 1 (ii) says this.

### (D), full account
Element level (proved; entity 2):
- (k, k*) is the projector pair on amplitudes; not a mode pair (answers TB 6 the same way).
- For bivectors A B + B A = 2 (A|B): the stored pairing of the curvature theorem IS the anticommutator, so the
  Witt reading applies to the even algebra over span{1, I_4}; the photon line is a null line of it and the
  line of annihilators of one pair f, g with f g + g f = 1, [f, g] = B, g f = k* k (the type-N idempotent).
- Helicity two: for w = (f|.) f and its partner, neither bracket is a number.
- Scalar part of a product is symmetric: no commutator is a nonzero number in Cl(1,3), Cl(1,4), Cl(2,4), any
  floor (stored for the tower).
- Completion: (n_0, n_inf/2) is one more anticommuting pair; e_+ X(k) e_+ = n_inf/2 - k is an EQUIVARIANT
  partner of the point X(k) (consistent with the stored no-go, which is about k itself);
  {X(k), X(k')} = 2 k . k'.
- Small exact model (Cl(4,4), four tower planes): [A, A*] = 2 - N, values 2, 0, -2, third quantum absent: the
  stored quasi-spin. Proved for N blocks.
Not done by me and left to TB's section 6: the trace identity h tr(NM) = tr(W[M, N]) closing the central term
for pair modes of nonzero helicity, and the su(1,1) ladders of commuting spinor variables. I checked the trace
identity by hand (tr(W[M,N]) = tr([W,M]N) = h tr(MN)): it is right, and it is the stronger statement of K4 at
the bilinear level.
K4: FIRED.

### (E)
Nothing in (A), (B) powers, (C) first half, (D) uses Cl(2,4). The dictionary clause is set in Cl(2,4) because
the stored object it is compared with lives there; what it shows is that in the completion EVERY momentum is
a null point with a four-dimensional incidence line, so the completion does not tell the shells apart. One
generator up (Cl(1,4), inside Cl(2,4)) the massive shell is itself a null cone. So the first half of the
sentence ("a massless field needs the hyperbolic plane, a massive one needs no ascent") is true only as the
stored rules of types N and P read on the element k - m of Cl(1,3), and what those rules say on the shells is
the stabiliser dichotomy; the second half ("that is why massless fields are the conformally covariant ones")
is not established by anything here. Verdict: a READING for the first half; for the second half I defer to
TB's entity and its verdict (false as an implication), which I did not recompute.

## 6. Filed

1. store/claims/synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line
   status proved; clauses (i) to (vii) each labelled proved; Reading argued. 14 premises pinned, each cited with
   \claimref where used and touched by a check. Ledger: transport-absent for (i) to (v), (vii);
   transport-convenient for (vi).
2. store/claims/synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator
   status proved (a negative result); clauses (i) to (vi) proved, the N-block clause checked at N = 2; Reading
   argued. 9 premises pinned. Ledger: transport-absent, (v) transport-convenient.
Gates (lock 0), both entities: tp.lint 0 errors 0 warnings; tp.checkone 5/5 each; tp.mutants verdict ok on all
ten functions (entity 1: 0, 1, 0, 1, 1 of 8 sampled survivors; entity 2: 1, 0, 2, 1, 1; every survivor is a
sample index, a sample input or a search range, listed in the gate output); check4 0 errors 0 findings, exit 0.
Past cones (limit 5000): 299 and 313 entities; Premise (TT) in neither; the (AF) reduction in neither (it is in
entity 2's lineage only). Stored postulates enter both cones through the pinned curvature theorem and the
quasi-spin theorem, by clauses not used here (as on 13 December).

## Kill conditions: fired or not, each with its evidence
- K1 (symbol): NOT fired. Each of the four stored equations is "the symbol annihilates the amplitude" in a stored
  module: Cl^+ (spinor), the left ideal Cl(1,3) q_+ via the stored bijection (Dirac; on the even field itself the
  symbol is L_k - m R_{e_0}, not an element), bivectors (Maxwell), values of the curvature map (gravity, with the
  new closed form k R_k[h](B) = -Ric(B . k)). Evidence: entity 1 check 1, eight momenta.
- K2 (powers): NOT fired, with scope: a chosen chiral line, left I_4 (U1), m = 0. Dimension 2 = 2, weights
  1/2, 1, 2 with one sign, bilinear and covariant map psi sigma_1 rev(phi). Evidence: entity 1 check 3.
- K3 (type): first half NOT fired for the element k - m of Cl(1,3) (type N at m = 0 with Lambda(k) = k k*; type
  P at m > 0 and not N, by parity). Second half FIRED: no clause is resolved by Cl(2,4); in the completion every
  momentum is null; one generator up the massive shell is type N. All results labelled transport-absent or
  transport-convenient; the sentence of (E) recorded as a reading.
- K4 (the pair): FIRED. Anticommutators only: a number at helicity 1/2 and 1, not even that at helicity 2; no
  number-valued commutator in any finite algebra; quasi-spin for sums over tower planes. (AF) stays a
  hypothesis. Evidence: entity 2.
- K5 (standard physics, circularity): FIRED as registered. (A) to (C) are Dirac's projectors, the two-component
  spinor form of null fields (spinor-helicity; Penrose), Wigner's stabilisers, the two-spinor mass formula, all
  named from memory in the entity's note. Claimed as new, in the store only: the typing in the stored taxonomy
  with the stored rules as the stabiliser dichotomy; Lambda(k) = k k* = 1 - (type-N idempotent); the place of
  type C; k R_k[h](B) = -Ric(B . k); the photon line as the bilinear square of a chiral line for left I_4; the
  vacuum on a point's line = the spinor line of a null momentum. (TT) in no past cone.
- K6 (proves too much): FIRED, as expected. The 2s-fold power of a chiral line exists with weight s for every
  s; inside one copy of Cl(1,3) the two-sided annihilator stops at helicity one (grades 1, 2, 3); nothing in
  the shell statement selects helicity two.

## Unexpected links
1. The stored projector of the Dirac modes, Lambda(k) = k e_0/(2 k_0), is k k*: the complement of the type-N
   annihilating idempotent of the first paper, with the time-reflected momentum as hyperbolic partner. The time
   axis in the stored polarisation sum k e_0 is the choice of partner that the stored no-go says cannot be made
   equivariantly.
2. The stored pairing (A|B) of bivectors (curvature theorem) is half their anticommutator. So the even algebra
   is a Clifford algebra over span{1, I_4} for that pairing, the photon line is a null line of it, and the
   "two presentations" proposition applies one level up: the photon modes are ladder operators of the even
   algebra, anticommuting.
3. k R_k[h](B) = -Ric(B . k): the first-order curvature is the reciprocal of k applied to the Ricci map, at
   every momentum off the cone. On the cone the kernel is one dimension larger than the free fields (a source
   b -> (b . k) k is invisible to it).
4. Type C: absent from Cl(1,3), Cl(2,3), Cl(2,4); present (a) in the complexified even algebra, as the choice
   between I_5 = +I_4 and I_5 = -I_4, which is what the conventions' rule against identifying units forbids;
   (b) in Cl(1,4), where it is the sign of the mass (e_- acts as -+I_4 in the two ideals, K as k -+ m I_4,
   square-zero elements of Cl(1,3) with (1 - I_4)(k - m) = (k + m I_4)(1 + I_4)). TB adds (c): in R[k] alone.
5. Link to the principle "modes as null rays in position space" (not in scope, note only): entity 1 (vi) is its
   first lemma. P(L_x) is the set of null momentum rays at x.
6. Link to the principle "the domain of states" (note only): nothing here supplies a positive form; the
   idempotent k k* is orthogonal only for the Euclidean form of a frame.
7. The mass as m (a + a*), a Witt pair of null momenta: the massless symbol is a ladder operator, the massive
   symbol its self-adjoint combination minus one. The freedom in the split is the stored internal U(2) of the
   two-constituent composite (argued from the stored ladder theorem; not computed here).

## Proposed text for the open-problem record (not applied)
op.gravitational-field-at-null-momentum, addition to `known`:
"(14 December 2026.) The stored free first-order equations of helicity one half, one and two were put under
one description: at momentum k each says that the symbol, k or k - m, annihilates the amplitude
(\claimref{synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line});
for the first-order curvature, k R_k[h](B) = -Ric(B . k) at every momentum, so off the cone the curvature is
the reciprocal of k applied to the Ricci map. On the massless shell the symbol is of type N and the stored
photon and curvature lines are the second and fourth powers of a chiral spinor line (left I_4); this is the
two-component spinor description of null fields and is transport-absent. It gives no states: the structures
at a null momentum supply anticommuting pairs only, and no number-valued commutator at helicity one or two
(\claimref{synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator}),
so the hypothesis (AF) of the reduction of 13 December stays a hypothesis."
(To be merged with TB's proposed paragraph, which covers the reciprocal on positions.)
op.qft-bosons-and-the-rung-field, addition to `known` (one sentence): "The even algebra of spacetime is the
algebra of one anticommuting pair over span{1, I_4} whose annihilators are the photon line at a null
momentum; it contains no canonical pair (14 December 2026, same result)."

## What the maintainer would change, exactly (not applied)
1. field-theory.second-quantisation, clause (1): add "Lambda(k) = k k* for the partner k* = e_0 k e_0/(4 k_0^2);
   it is the complement of the type-N idempotent k* k" with a reference to entity 1 (iii).
2. synthesis.free-first-order-gravitational-curvature-..., clause (i): add the sentence "and
   k . R_k[h](B) = -Ric(B . k), so k R_k[h](B) = -Ric(B . k)" with a reference to entity 1 (i)(d); in clause
   (iii) or its Reading, the remark that on the cone k R = 0 on first-order curvatures allows Ric = lambda k (k .).
3. conventions.md, "The imaginary units", after the paragraph on the massive Dirac field in the even form (same
   place as TB's item 3; one of the two texts): "Bilinears of two massless spinor amplitudes at one null
   momentum (psi X rev(phi)) are taken with the left unit I_4: for it the map is bilinear on each chiral line
   Cl^+ q_+-, and the photon line is the square of either. Relative to the right unit I sigma_3 the sign is +
   on Cl^+ q_+ and - on Cl^+ q_-: a matching with a sign."
4. conventions.md, "Notation": "The pairing (A|B) = <AB>_0 + <AB>_4 of bivectors is half their anticommutator."
5. rungs.fact-null-momenta-invite-one-rung: a note that e_+ X(p) e_+ is an equivariant partner of the point
   X(p) with anticommutator one (entity 2 (v)), and that no field-theory result uses it.
6. RUN-level correction for the record: the store did apply the transport to momenta before this run (item 5's
   entity); the request's sentence "never to momenta" should not be copied into the open-problem record.
7. Both new entities inherit stored postulates in their past cones through the pinned curvature theorem (and,
   for entity 2, the quasi-spin theorem) by clauses they do not use. If "holds given" should be clean, the
   maintainer could split those premises' derivations; nothing to change in the new entities.

## Decisions for Leon
1. Keep "the mass shell is a zero divisor" as a dictionary entry, not as a principle that derives anything.
   Recommendation: yes as a dictionary (entity 1), labelled transport-absent; it unifies wording for the Dirac
   modes, the photon line, the curvature line and the gauge direction, and it does not reach the bosonic pair.
2. The sentence of (E): record as a reading, in the scoped form "on the element k - m of Cl(1,3) the stored
   rules of types N and P are the two kinds of stabiliser"; drop "that is why massless fields are conformally
   covariant" (TB's entity refutes the implication).
3. Entity 2 is a negative result that largely assembles stored facts with three new identities ((A|B) as the
   anticommutator, the pair on the photon line, the equivariant partner of the point). Decide whether it stands
   as an entity or is folded, as clauses, into the stored no-CCR and quasi-spin results together with TB's
   trace identity. Recommendation: keep it, and add TB's trace identity to the stored quasi-spin result.
4. Whether clause (i)(d) of entity 1 (k R = -Ric(B . k)) should instead be a clause of the curvature theorem
   (version + 1). Recommendation: add it there by reference; it is the one formula of this run that the
   gravitational open problem can use directly.
5. Type C: whether the conventions should say that identifying I_5 with +-I_4 on even values is a choice of
   central idempotent of the complexified even algebra (it explains the rule "never identified" in the
   taxonomy's own terms). Recommendation: one sentence, optional.
6. Nothing in this run needs pull request #86.
