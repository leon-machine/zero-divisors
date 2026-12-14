# attack-TA: building Premise (TT) top down (constructive side)

Problem: op.gravitational-field-at-null-momentum, open item "a derivation of (TT)".
Target: clauses (E), (I), (S) of RUN.md; kill conditions K1, K2, K3 tested by exact computation, K4 applied here.
Status of this file: sections 1 to 4 were written BEFORE any computation (13 December 2026); later sections
are added as results come in.

## 1. Orientation (direct lookups, no computation)

- (TT) (`synthesis.premise-canonical-pair-on-the-two-null-directions`, postulate, v1) has four separable parts:
  (a) the free part has states at all; (b) one mode over span{1, I_4} per nonzero null momentum, the line of
  the first-order curvature of n_+; (c) the bracket is the commutator [a, a*] = 1; (d) the representation is
  on polynomials with the form n! delta.
- Stored and usable: the first-order theorem v2 clauses (i) (kernel = G_k + N_k, proved), (iv) (the classical
  bilinear B on the cone is two squares, proved), (vi) (the curvatures of n_+, n_x span one line over
  span{1, I_4}; COMPUTED at three null momenta, not proved); the Weyl-flat theorem v1 clause (i)
  (ker R_p = G_p at every nonzero p, proved); the photon v5 (pair on polynomials, {f : kf = 0} one I_4-line,
  positive frequency positive helicity, Riemann-Silberstein form); the statistics theorem v5 (degrees 0, 1, 2);
  the attachment v6 (helicity-s module, energies |s|+1+n, multiplicity (n+1)(n+2|s|+1)); the imported Penrose
  transform v3 and the imported two-point function and Pauli argument (v2).
- Past cones (labcli cone) of the first-order theorem, the statistics theorem, the attachment, the photon and
  the Weyl-flat theorem: none contains (TT). The source theorem
  (`synthesis.source-of-the-gravitational-field-...`) names (TT) as a hypothesis of some clauses; I do not
  pin it and prove the null-rotation statement I need inside the entity.
- No stored postulate says that the photon's modes, or any attached free field, "have states": the photon
  entity is a proved construction ("the relation to the palatial algebra itself is an analogy, not a
  construction"), and the stored postulates (listed by grep on status: postulate) hold nothing of the form
  "the free part of a stored classical gauge field is an attached free field". This matters for K4.

## 2. Routes

R1 (the run's own; curvature first). Work with the first-order curvature W and never with a potential.
  Delivers: a GA field equation, grad W(B) = 0 for every constant bivector B, derived from the stored
  R[h](B) = -(1/2) grad ^ h(B . grad) and the free equation Ric = 0; the plane-wave solutions at null k as the
  I_4-symmetric square of the photon's line, c f <f B>_{0,4} with kf = 0, hence one line over span{1, I_4};
  the map N_k -> line and its commutation with the stabiliser; the polynomial counts; the degree-4
  polarisation sum as a polynomial in the photon's stored sum; the form from the stabiliser.
  Needs: stored clauses above, exact linear algebra. Fails if a count differs (K1), if the line has a second
  direction (K3), or if the positive norm has to be assumed (K2 third prong, K4).
R2 (from another subject: the stored Krein/BRST treatment of the photon,
  `synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy`). Quantise
  the symmetric map h covariantly with an indefinite form, displacements exact for a nilpotent charge, and take
  the cohomology at each null k. Delivers the same two directions as a positive quotient and a covariant
  description. Needs Premise (KF) extended to symmetric maps, which the store does not hold ((TT) "What it
  gives" (4) says so): a new premise at the first step, so it cannot give a derivation under K4. Not chosen.
R3 (my own; the classical bracket). Take the bracket of the two free directions to be the unit I_4 times the
  classical causal bracket of the stored first-order interaction 8 pi G B / Q(k), whose residue on the cone is
  the two squares of clause (iv). Delivers the sign AND the one constant that R1 leaves free. Needs the rule
  "bracket = I_4 times the classical causal bracket", which is the quantisation step itself: a hypothesis of
  the same strength as (TT)(a),(c). Used only as a consistency reading of clause (iv), labelled argued.
R4 (representation theory). Count the K-types of the helicity-two module and match the polynomial solutions
  for every n by the Cayley transform. Delivers (E) for all n. Needs literature not stored. Not chosen; the
  count for all n is given a short argument and labelled argued, n <= 3 computed.
Chosen: R1, because it is the only route whose every step is either stored or a short GA proof plus exact
rank, and because it separates what is forced (b, c, d) from what is not (a). R3 enters as a reading only.

## 3. Kill conditions and how each is tested (registered in RUN.md; tests fixed here before computing)

K1. (i) Direct: unknown W homogeneous of degree n with values in the I_4-linear symmetric trace-free maps of
  bivectors (10 real dimensions); solve grad W(B) = 0 on all basis bivectors by exact rational rank; the
  real dimension must be 2 (n+1)(n+5) = 10, 24, 42, 64 for n = 0, 1, 2, 3. (ii) Independent route through the
  potential: h homogeneous of degree n + 2 with symmetric-map values; dim R(ker Ric) = rank(R) - rank(Ric)
  must give the same four numbers, and R(ker Ric) must lie in the solution space of (i). (iii) At rational
  null k (3e_0+2e_1+2e_2+e_3, e_0+e_3, one of negative frequency) the solutions of k W(B) = 0 in the same
  10-dimensional space must have real dimension exactly 2; at sampled non-null k exactly 0. Any other number
  fires K1.
K2. (i) P(-k) = P(k) and P(2k) = 16 P(k) for the degree-4 sum, on the cone equal to a polynomial; (ii)
  P(d)(1/Q) at four rational spacelike points for sample test bivectors, both terms of the bracket computed
  separately as in the stored check, with eta = +1, -1 and c = 1, 2, 1/2, -1; nonzero required; (iii) the
  positive norm: decide by reading clause (iv) and its proof whether it is a statement about states. Written
  down now, before reading further: clause (iv) is about the classical bilinear of two conserved sources. If
  it cannot supply the norm of states, the third prong of K2 fires and is reported as fired.
K3. Rank of N_k -> line (must be 2); rotation of m_1, m_2 with rational cosine and sine (3/5, 4/5) must act on
  the line as the rotation by twice the angle (-7/25, 24/25) in the I_4 phase, with the sign tied to the
  handedness; the rotors 1 + (1/2) k v, v . k = 0, must leave the line pointwise fixed and move n by a
  displacement; ker of the Einstein map modulo displacements must be N_k at null k (stored) and 0 at non-null
  k (prove). A third real direction in the plane-wave space, or a failure of commutation, fires K3.
K4. Applied to the final statement: list every hypothesis with its store status; cone check on every pin.
K5 is the adversarial side's; I record what in my argument is special to helicity two and what is not.

## 4. Expected outcome, stated in advance

I expect K1 and K3 not to fire, the first two prongs of K2 not to fire, the third prong of K2 to fire in the
form "clause (iv) gives the sign of the bracket's constant, not the existence of a norm of states", and so
K4 to give REDUCED, NOT DERIVED with one named hypothesis. This is a forecast, recorded so that it can be seen
to be wrong.

## 5. Results (added after computing; scripts in work/TA/)

Labels: proved / computed / argued.

### (E) and (I)
- The space of free curvatures (proved, by exact linear algebra on a basis; `s1_momentum.py`). The symmetric maps
  W of bivectors with sum_a e^a W(e_a ^ b) = 0 for every b (what Ric = 0 and the algebraic identity give) are
  exactly the symmetric maps that commute with I_4 and are trace-free over span{1, I_4}; real dimension 10.
- The equation (proved). R[h](B) = -(1/2) grad ^ h(B . grad) is a curl, so grad ^ W(B) = 0 for every h; with
  W(I_4 B) = I_4 W(B) and grad ^ (I_4 X) = -I_4 (grad . X) this gives grad . W(B) = 0, hence grad W(B) = 0 for
  every constant bivector B. Momentum form: k W_k(B) = 0.
- One line per null momentum (proved in GA, every nonzero null k; computed at four). The solutions W_0 of
  k W_0(B) = 0 in the 10-dimensional space are exactly c (f|B) f with kf = 0 and c in span{1, I_4}, where
  (A|B) = <AB>_0 + <AB>_4: the I_4-symmetric square of the stored photon line. At non-null k: only 0.
  Exact dimensions: 2, 2, 2, 2 at k = (3,2,2,1), (1,0,0,1), (-5,3,0,4), (5,3,0,4); 0 at four non-null k.
- Identification (proved). R_k[n_+](B) = -(1/2)(f_1|B) f_1 with f_1 = k m_1, and R_k[n_x] = sigma I_4 R_k[n_+],
  sigma defined by I_4 = sigma (k ^ n) m_1 m_2. This is a proof at every null k of the stored clause (vi), which
  was labelled computed at three momenta. N_k -> line is a real-linear bijection; it commutes with every rotor
  fixing k; the rotation of m_1, m_2 by theta acts on the line as exp(2 sigma I_4 theta); the rotors 1 + (1/2) k v
  act trivially on the line and by a displacement on N_k (`s1b_stabiliser.py`: all True at four null k, with
  cos, sin of theta = 7/25, 24/25 and of 2 theta = -527/625, 336/625).
- Nothing beyond (proved): ker of the Einstein map is G_k at non-null k (short proof from the Ricci formula) and
  G_k + N_k at null k (stored), so the free first-order field modulo displacements lives on the cone, one line
  per null momentum.
- Polynomial solutions (computed; `s2_poly.py`, `s2b_contain.py`). Real dimension of homogeneous solutions of
  degree n: 10, 24, 42, 64, 90, 120 for n = 0..5 = 2 (n+1)(n+5). By the independent route through potentials,
  dim R(ker Ric) on potentials of degree n+2 = rank R - rank Ric = 20-10, 60-36, 126-84, 224-160, and 90, 120 at
  n = 4, 5: the same. Containment of the curvatures in the solution space checked for n = 0, 1, 2.
  Control: bivector fields with grad F = 0 give 6, 16, 30, 48 = 2 (n+1)(n+3), the stored helicity-one numbers.
- A kernel (computed, complete on a basis; `s4_inversion.py`): x W_0(x B x) x / Q(x)^p solves the equation for
  every W_0 in the 10-dimensional space exactly when p = 5 (not for 3, 4, 6); the Maxwell control x F x / Q^p
  exactly when p = 3. So the stored list of kernels 1/Q, x psi_0 gamma_0 / Q^2, x B x / Q^3 continues with
  exponent 2s + 1.
- NOT shown: an isomorphism of modules of the conformal algebra between the polynomial solutions and the
  attachment's helicity-two module. What is shown is equality of the multiplicities for n <= 5 and the
  helicity of the plane waves. The identification of "massless free field of helicity two" in the imported
  Penrose transform with solutions of grad W(B) = 0 is a dictionary statement (argued, standard, from memory).

### (S)
- The degree-4 sum (proved on the cone; computed at four null k on all 1296 quadruples of basis bivectors;
  `s3_stat.py`). P4[A,B;C,D] = sum over n_+, n_x of <A R_k[n] B>_0 <C R_k[n] D>_0
  = (1/4)[Pi(A,C) Pi(B,D) + Pi(A,D) Pi(B,C) - Pi(A,B) Pi(C,D)] = (1/4)[Pi(A,C) Pi(B,D) - Pi(A,I_4 C) Pi(B,I_4 D)],
  Pi the stored photon sum. Homogeneous of degree 4, even: P4(-k) = P4(k), P4(2k) = 16 P4(k).
- P4(d)(1/Q) at spacelike points (computed, exact): for A=B=C=D=e_0 e_1 the values at (0,1,2,3), (1,3,1,2),
  (1/2,2,-1,3/2), (-2,1,4,-3) are -59/16807, 1136/371293, 386/16807, -467/161051; nonzero for the other three
  test quadruples too. The bracket table: with c in {1, 2, 1/2} the bracket vanishes exactly for c = 1,
  eta = -1 (commutator); with c = -1 exactly for eta = +1.
- Positive norm: see section 6, K2.

## 6. Kill conditions: fired or not, each with its evidence

K1 NOT FIRED. Counts 10, 24, 42, 64 (also 90, 120) = 2 (n+1)(n+5) by two independent exact ranks; plane-wave
  space of real dimension exactly 2 at four null k, 0 at four non-null k, and proved for all k.
K2 first prong NOT FIRED (P4 even, degree 4). Second prong NOT FIRED (P4(d)(1/Q) = -59/16807 at (0,1,2,3), a
  nonzero rational function). Third prong FIRED: clause (iv) of the first-order theorem is a statement about
  the classical bilinear B of two conserved sources at null k (its residue is two squares). It contains no
  state space, so it cannot supply positivity of a norm of states. What it gives is a sign: IF the two
  directions carry states AND their exchange between conserved sources reproduces the stored first-order
  interaction through the stored response (hypotheses (R), (U) of the stored source theorem, which that
  theorem itself calls strictly more than (TT)), THEN the norm has the sign of the residue, positive (argued).
  So the positive norm is a clause of the hypothesis, not a stored proved clause. Consequence, as registered:
  the commutator is forced only conditionally. With an indefinite form and c = -1 the local bracket is the
  anticommutator (computed), so positivity cannot be dropped.
K3 NOT FIRED. Bijection (rank 2), commutation with the stabiliser (rotation by twice the angle; null rotations
  trivial on the curvature), and nothing beyond the one line per null momentum, all proved and computed.
K4: verdict REDUCED, NOT DERIVED. See section 7.
K5 (the adversarial side's): from my side, nothing in (E) or (S) is special to helicity two. The line at k is
  the s-fold I_4-symmetric power of the photon line for every integer s, the module exists for every s, and
  the locality step depends only on the parity of the degree. What selects two is clause (I): the stored gauge
  field, whose free curvature satisfies this equation (proved). (E) by itself gives no states.

## 7. K4: the hypothesis, and the comparison with (TT)

Every hypothesis of the conditional theorem, with its status:
 H1 stored, proved: first-order theorem v2 (i) (kernel), Weyl-flat theorem v1 (i) (ker R_p = G_p).
 H2 stored, proved: photon v5 (1), (2), (3) (polynomial pair; the line kf = 0; helicity convention).
 H3 stored, proved: statistics theorem v5 (the bracket formula at spacelike separation; used at degree 4 with
    the same proof).
 H4 stored, imported: the massless two-point function (imported spin-statistics Fact v2 (i)).
 H5 stored: the polynomial representation of the pair (Fact on the palatial algebra v2).
 H6 NEW, named (AF): the free part of the first-order gravitational gauge field is an attached free field with
    a positive norm. In full: (AF1) a space over span{1, I_4} with a nondegenerate Hermitian form and a cyclic
    vector annihilated by the positive-frequency parts; the first-order curvature of the free part acts on it
    as W(x) = integral of [exp(-I_4 k.x) a(k) u_k + exp(+I_4 k.x) b(k)* v_k] with number brackets
    [a, a*]_eta = e_a delta, [b, b*]_eta = e_b delta of one unknown sign eta and signs e_a, e_b; (AF2) the form
    is positive definite; (AF3) W is local; (AF4) the weights N, N' of the two parts do not depend on k and
    are not both zero.
 (AF) is not a stored result, not a stored imported Fact, and not a stored postulate for any field: the photon
 entity is a construction with no premise edge, and the statistics theorem takes positive norm and the
 two-part form as hypotheses of its statement for the scalar, the spinor and the photon. So by the criterion
 registered in RUN.md the verdict is REDUCED, NOT DERIVED.

Clause by clause against (TT):
 - "carry a canonical pair" (the bracket is a commutator, constant 1): (TT) assumes; here DERIVED from (AF)
   (locality, positive norm, the imported two-point function). (AF) assumes only a number bracket of unknown
   sign.
 - "on polynomials, form n! delta": (TT) assumes; here DERIVED from the commutator and the cyclic vector.
 - "one mode over span{1, I_4} per null momentum, the line of the curvature of n_+": (TT) assumes; here PROVED
   with no hypothesis (it is a property of the stored first-order field).
 - "as the stored photon modes do" (Riemann-Silberstein form; helicity +2 annihilated, -2 created): (TT)
   takes it over from the photon (its limit (f)); here DERIVED up to one real constant.
 - the states exist and have positive norm: ASSUMED in both. This is what is left.
 - locality of the curvature, covariance, a vector annihilated by the positive-frequency parts: assumed in
   (AF); NOT in the statement of (TT) (its limits (e), (f)), though they hold for (TT) once it is given the
   Riemann-Silberstein operator. So (AF) implies (TT) (the theorem); (TT) as stored does not imply (AF); (TT)
   supplemented by its field operator does. (AF) chooses less and asserts more about the field. It is not a
   weaker hypothesis, and on the existence of states of positive norm the two are the same. (Corrected after
   the adversarial side's item 10: my first wording, "of equal strength", was too strong.)

## 8. Answers to the adversarial side ("For TA" in attack-TB.md, read midway)

1. The positive norm of states is a clause of (AF). Clause (iv) does not supply it; the statement that would
   turn the sign of the residue into the sign of <z, z> is factorisation of the exchange through one-mode
   states with the stored response, that is (R) and (U) of the source theorem. Agreed, and filed that way.
2. The two-part form with a number bracket is not derived for the two directions. It is part of (AF). Entity 1
   derives only what does not need states: that an operator solution of the free first-order equations has
   its momentum support on the cone and values in one line per null momentum. A theorem that would derive the
   number bracket from locality, positive energy and the free equation exists in the literature for scalar
   fields (Jost and Schroer; Pohlmeyer for the massless case; from memory, not stored, and I do not know a
   version stated for a helicity-two curvature field); it is listed as a possible import, not used.
3. Nothing fails at helicity 3 or 3/2 in (E) or (S). The selection is clause (I). Agreed.
4. At one k the stabiliser fixes the invariant symmetric form on the two directions up to one positive number
   (and the invariant antisymmetric form up to one number). Across k: with the generator w_k = (f_k|.) f_k,
   f_k = k ^ m for a unit m orthogonal to k (fixed by k up to a factor exp(I_4 theta), which does not change
   |alpha|^2), a rotor L carries w_k to a phase times w_{Lk}; boosts along the momentum rescale k, so the
   restricted Lorentz group is transitive on each nappe and an invariant family rho(k)|alpha|^2 has rho
   constant. No dilation is needed. The pair sits on the curvature line (equivalently on N_k modulo
   displacements; R_k[n_+] = -(1/2) w_k has the factor k^2 inside w_k). The one remaining constant meets
   8 pi G only through a coupling to sources ((R), (U)); the store does not compute it ((TT), limit (f)).

### Second reading of attack-TB.md (items 5 to 12, added there after its computations)

5. Accepted, and the entity was restated. Locality fixes the bracket only relative to the signs of the two
   norms: with weights e_a |N|^2 and e_b |N'|^2 the spacelike bracket is
   -(1/4 pi^2)(e_a |N|^2 + eta e_b |N'|^2) P(d) f. Local iff |N'| = |N| and eta = -e_a e_b. The common sign drops
   out: both parts of negative norm with the commutator is local (and by the vacuum computation the form is
   then (-1)^n n!, indefinite). So "commutator" needs only "norms of one sign on the two parts"; "positive"
   is (AF2) and nothing else. Clause (ii) of the second entity now says exactly this, and its check runs over
   all four sign pairs, both brackets and the weight ratios 0, 1/2, 1, 2.
6. Used: clause (ii)(a). A field with one part alone (ratio 0) is local for neither bracket, so (AF4) now
   asks only that N, N' are not both zero, and both helicities with equal weight are a conclusion.
7. Agreed and labelled: equality of multiplicities for n <= 5 (computed); no isomorphism of modules, and no
   comparison of forms (the stored Penrose Fact holds no form). Said in the first entity's Reading and note.
8. Said in the second entity's Reading: the result does not make the pair a presentation of the one relation
   (the stored two-presentations theorem is the anticommutator; no floor holds a commutator pair).
9. Noted (independent reproduction of the four values of P4(d)(1/Q)).
10. Accepted; wording changed everywhere (clause (vi), (vii), one-liner, note, technical and lay levels).
11. Accepted: see 5 and 6.
12. Taken up as a second route in the argued clause (viii): with the stored stress of one wave,
   (1/(32 pi G)) <h', h'> (a.k) k (second-order stress theorem (vii), proved; (TT) is not in its past cone, 279
   entities), an energy hypothesis of the kind the stored photon theorem names (E) gives the positive sign and
   ties the one constant to G. It is still a hypothesis (the form of states is the classical energy form) and
   is named as such; it is not pinned, since no proved clause uses it.
   Cone checks rerun with limit 5000 as advised: (TT) is in the past cone of none of the nine pins, nor of the
   two filed entities (cones of 278 and 282 entities; the 17 postulates in them enter through clauses (vii),
   (viii) of the stored first-order theorem, which the filed results do not use).

## 9. What was filed, and the gates

1. `synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum`
   (status proved; no hypothesis about states). Clauses: (i) structure of the first-order curvature, proved;
   (ii) the 10-dimensional space of free curvatures, proved (finite computation on a basis); (iii) the equation
   grad W(B) = 0, proved; (iv) one line per null momentum, none off the cone, proved; (v) the two free
   directions are that line, with the stabiliser, proved; (vi) nothing else, helicity, proved; (vii) polynomial
   solutions (n+1)(n+5), computed for n <= 5, argued for all n; (viii) the kernel x W_0(xBx) x / Q^5, proved by
   computation on a basis; Reading on the attachment's module, argued.
2. `synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature`
   (status proved as a conditional theorem; hypothesis (AF) named in the title and one-liner). Clauses: (i) the
   degree-4 sum is the product of two photon sums, proved; (ii) locality fixes the bracket given the signs of
   the norms, proved given the imported two-point function; (iii) polynomial representation, proved; (iv) forms
   and bracket on the two directions from the stabiliser, one constant, proved; (v) Riemann-Silberstein form,
   proved under (AF); (vi) (AF) implies (TT), proved, and the converse only for (TT) with its field operator;
   (vii) verdict, a statement about the store; (viii) what clause (iv) supplies, argued.
Gates (each under flock /tmp/gate-0.lock), final state of both folders: tp.lint 0 errors 0 warnings;
tp.checkone all 6 and all 5 checks pass; tp.mutants 0 survivors of the sampled perturbations in every
function; colony/check4.py 0 errors, 0 other findings, check result pass, for both.

## Kill conditions: fired or not, each with its evidence (final)

K1 NOT FIRED: 10, 24, 42, 64, 90, 120 real dimensions for n = 0..5 by two exact ranks; plane-wave space of
   real dimension 2 at four null momenta and 0 at four non-null ones; proved for every nonzero momentum.
K2 first and second prongs NOT FIRED (P4 even of degree 4; P4(d)(1/Q) = -59/16807 at (0,1,2,3), reproduced
   independently by the adversarial side). Third prong FIRED: the positive norm is not supplied by clause (iv)
   of the first-order theorem (a classical bilinear), nor by locality (the common sign of the two norms drops
   out of the bracket); it is clause (AF2) of the hypothesis.
K3 NOT FIRED: bijection of rank 2, commuting with the rotation (twice the angle) and the null rotations
   (trivial on the curvature), nothing beyond one line per null momentum.
K4: no circularity ((TT) in no past cone, limit 5000). Verdict REDUCED, NOT DERIVED; the new hypothesis is
   (AF), the free part of the first-order gravitational gauge field is an attached free field of positive norm.
K5 (adversarial side's): from my side FIRED for (E) and (S) taken alone; what selects helicity two is (I).

## 10. Unexpected links

- The helicity-two line at k is the square, symmetric over span{1, I_4}, of the stored photon line:
  w_k = (f|.) f with kf = 0. Every statement about the mode (helicity, stabiliser, polarisation sum, field
  operator) is the photon's statement squared. In particular the degree-4 polarisation sum is the product of
  two photon sums Pi_I = Pi[A,C] + I_4 Pi[A, I_4 C], which is why its parity is even with nothing to compute.
- The stored list of Penrose kernels (1/Q, x psi gamma_0 / Q^2, x B x / Q^3) continues at helicity two with
  x W_0(x B x) x / Q^5; the exponent is 2s + 1. This is the inversion of a constant solution, so the equation
  of clause (iii) is covariant under inversion with that weight (computed, not developed).
- Clause (vi) of the stored first-order theorem (labelled computed at three momenta) is now proved at every
  null momentum, with the sign: sigma is defined by I_4 = sigma (k ^ n) m_1 m_2.
- The stored photon theorem on the Krein form uses an energy hypothesis (E); the stored second-order stress
  gives the same kind of energy form for the gravitational wave, with 1/(32 pi G). A gravitational
  counterpart of that photon theorem (covariant form on symmetric maps, gauge exactness for displacements)
  looks reachable with stored material; it would need (KF) extended to symmetric maps, which is a premise
  decision. Not attempted.

## 11. Proposed text for the open-problem record (op.gravitational-field-at-null-momentum; draft, not applied)

Add to "known": "(13 December 2026.) A top-down build of (TT) was carried out. Without any hypothesis about
states: where the stored first-order field is free its curvature is a symmetric trace-free map W of bivectors
commuting with I_4 with grad W(B) = 0; at each nonzero null momentum the plane-wave solutions are one line
over span{1, I_4}, the square of the stored photon line, onto which the two free directions map bijectively
and covariantly under the rotors fixing the momentum; off the cone there is nothing; the polynomial solutions
of degree n <= 5 number (n+1)(n+5), the multiplicities of the attachment's helicity-two module (computed; no
isomorphism of modules) (\claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum}).
With one hypothesis, (AF), that the free part is an attached free field of positive norm, (TT) follows: the
commutator from locality at degree four, the polynomial representation from the commutator and a cyclic
vector, one mode per null momentum, the helicities, and the form up to one constant
(\claimref{synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature}).
(AF) is not stored for any field, so (TT) is reduced and not derived: what stays assumed is that the free
part has states of positive norm at all. Locality does not supply the positive norm, and clause (iv) of the
first-order theorem gives only a sign under a further hypothesis."
Change in the open item: "a derivation of (TT)" becomes "a derivation of the existence clause of (TT), that the
free part has states of positive norm (the rest of (TT) follows from it, locality and covariance), or a proof
that the response way fails". Status stays partial.

## 12. What the maintainer would change, exactly (drafts; none applied by me)

1. First-order theorem, clause (vi): label "computed" -> "proved at every nonzero null momentum by
   \claimref{synthesis.free-first-order-...}(v); the counts in Cl(1,2) and Cl(1,4) stay computed". Version + 1,
   amendment kind restatement. (Optional; the clause is true as it stands.)
2. Premise (TT), limits (c) and (f): add after (c) "Reduced on 13 December 2026 to the hypothesis that the free
   part is an attached free field of positive norm (\claimref{synthesis.premise-tt-reduced-...}): the bracket,
   the representation, the mode line and the helicities follow from that hypothesis; the existence of states of
   positive norm does not follow from anything stored." and in (f) "the assignment of helicities is now derived
   (the same result, clause (v)); the one constant is still not computed in the store." Its status stays
   postulate unless Leon decides otherwise.
3. Conventions, section "Gravity and the graviton": one dated paragraph, "Reduction (13 December 2026). ..."
   with the two sentences of item 2; the Decision of 24 November stands as it is.
4. Open-problem record: the text of section 11.
5. No assumes edge anywhere; no status change.

## 13. Decisions for Leon

D1. Keep (TT) as worded, or restate it as (AF) for the gravitational field (posit: states of positive norm,
    free-field form, locality; derive: commutator, polynomials, one mode per null momentum, helicities)?
    Recommendation: restate. It posits less by choice and it is the form in which the stored statistics theorem
    already speaks of the scalar, the spinor and the photon.
D2. One premise for the photon and the gravitational mode together? The photon's pair is a stored construction
    with no premise edge; (AF) for "the free part of each stored gauge field" would register it and make (TT) a
    theorem from that one premise. This is the nearest the build comes to the stance that quantisation is not a
    step: one existence clause for every free gauge field, with nothing else chosen. It is still a postulate,
    and it does not make the pair a chart of the one relation (that theorem is the anticommutator).
    Recommendation: yes, if D1 is yes.
D3. The positive sign and the one constant: adopt an energy hypothesis for the two directions (the form of the
    one-quantum states is the stored energy form of the wave, 1/(32 pi G)), as the stored photon theorem does
    with its (E)? It would fix the constant that (TT)'s limit (f) leaves open. Recommendation: record as a
    route; it needs a short entity of its own.
D4. Import the theorem that a local field of positive energy and positive norm obeying a free equation has a
    number bracket (Jost and Schroer; Pohlmeyer at zero mass; from memory, scope at helicity two unknown to
    me)? It would remove the two-part form from (AF1). Recommendation: only after the sources are read.
D5. Clause (vi) of the first-order theorem: relabel as proved (item 1 of section 12)?
D6. The polynomial count for all n and the isomorphism with the attachment's module (with forms) are argued.
    Worth a run of their own only if (E) is wanted as more than a consistency of counts.
