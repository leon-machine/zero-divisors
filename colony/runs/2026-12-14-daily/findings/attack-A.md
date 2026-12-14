# Attack A (constructive), run 2026-12-14-daily

Order of work: I3, I1, I2. This file is written before computing and updated after each step.
Scripts: colony/runs/2026-12-14-daily/work/A/.

## I3. The bracket on the conformal spinors

### Orientation (direct lookups, before computing)
- field-theory.twistor-attachment v6, synthesis.attachment-conformal-energy-is-generated-by-z v5 (the stored
  oscillator model: [Z^a, Z^b*] = (h^-1)^ab, Q(Z/2) = -I_7 E, E = (N_a + N_b)/2 + 1, the other quantisation has
  generator -E), correspondence.twistors-are-states-three-ladder-pairs v6, field-theory.imported-statistics-no-go-
  palatial-algebra v2 (the palatial relation is imported there; it is the statement under test, so it is not a
  premise of anything I file), synthesis.positive-conformal-energy-gives-positive-null-translations v7,
  one-relation.two-presentations v5.
- Run 2026-12-13-tt-top-down, attack-TA.md: K2 prong 3 fired (the positive norm is not supplied by locality nor by
  clause (iv) of the first-order theorem); residue 8 asks for the commutator on CS from covariance and positivity.
- The stored proof of the attachment's energy uses Jordan-Wigner matrices with entries in span{1, I_7}. I work
  in the real algebra directly: CS = Cl^+(2,4) P with an even primitive idempotent P fixed by reversion, the form
  h(psi, phi) = reverse(psi) phi in span{1, I_6} P.

### Routes
R1 (the problem's own, residue 8). Classify the invariant real bilinear forms on CS; a number-valued bracket of
   one sign is then Clifford (symmetric part S) or Weyl (antisymmetric part A); show the Clifford lift has no
   positive covariant module and no energy of one sign; show the Weyl lift has them. Delivers: the commutator from
   covariance and positivity, conditional on what "bracket" means. Needs: the commutant of the conformal action
   on CS (one line in geometric algebra for a minimal left ideal). Fails if a covariant star structure or a
   multiplicity space rescues the Clifford lift (K3.1), or if "one of two signs" is the whole content (K3.2).
R2 (from another subject: the entanglement results' positivity, and the fermion second quantisation of the
   tower). A general lemma: for a real space V with a nondegenerate invariant symmetric form B and a symmetry
   algebra g, the Clifford lift has a positive star module with g acting by skew elements only if B is definite
   after a g-commuting involution. Then CS (S of signature (4,4), commutant span{1, right I_6}) fails, the
   one-particle spaces (definite real part of a positive Hermitian form) pass, and the vectors of the completion
   under the maximal compact subalgebra pass. Delivers K3.4 at once. Needs the same commutant.
R3 (my own: energy instead of norm). Without any form: in the Clifford lift the generator of the central
   rotation Z satisfies t(t^2 + 1/4)(t^2 + 1) = 0, so its energy is symmetric about zero in every module on which
   the conformal generators are elements of the lift; in the Weyl lift it is bounded on one side in exactly the
   modules with an invariant vacuum of the right polarisation. Delivers "positive energy selects the commutator"
   without a norm. Needs: the conformal generators inside the lift (hypothesis (G)).
Choice: R1 with R2's lemma as its engine and R3 as the second selection criterion, in one entity. Reason: R2
makes K3.4 a corollary and R3 separates the two positivity hypotheses, which is what claim (d) asks.

### Kill conditions: how each is tested (registered text is RUN.md's; this is my test plan)
K3.1: (a) star structures: the adjoint of a generator z(psi) is z(theta psi); covariance forces theta to commute
      with the conformal action, so theta is right multiplication by a + b I_6 with theta^2 = 1, hence +1 or -1;
      then z(psi)^2 = a S(psi, psi)/2 has both signs. Test: exact rank of the commutant (expected 2), exact
      vectors with S = +1 and -1. (b) boost test: a bivector X of square +1 acts with eigenvalue 1 on a real
      four-dimensional isotropic subspace; its lift Q(X) has a nonzero real eigenvalue on an explicit element of
      the lift; a skew element for a positive form has none. Test in Cl(4,4) exactly. (c) energy: minimal
      polynomial of Q(Z/2) in Cl(4,4), exact. (d) I will state what happens when the conformal generators are
      NOT in the lift (a multiplicity space with its own action): I expect K3.1 to fire for that wider class and
      will say so if it does.
K3.2: the classification is proved only for one sign and number values. Mixed sign on an invariant splitting:
      excluded if CS has no invariant real subspace (test: CS is a minimal left ideal; exact rank). Graded,
      trilinear, non-number brackets: outside the theorem; named as hypothesis (NB). I expect K3.2 to fire in
      the stated sense (the alternative is a hypothesis), and the result to be conditional on (NB).
K3.3: cone tool at limit 5000 on each pinned premise for synthesis.premise-canonical-pair-on-the-two-null-
      directions; the palatial Fact is not pinned. Verdict fixed in advance by the criterion: REDUCED unless
      every hypothesis is stored.
K3.4: apply the lemma of R2 to (i) the vectors of R^{2,4}, (ii) a tower plane, (iii) a one-particle space with
      a positive Hermitian form. Fired if the lemma excludes a stored positive form that the store asserts to be
      invariant under a non-compact algebra.

### Results (computed exactly; scripts i3_explore.py, i3_lift.py, then the entity's check.py)
Setting: Cl(2,4), e0, nu of square +1, e1, e2, e3, e_- of square -1, I6 = e0 e1 e2 e3 nu e_-, Z = e0 nu,
P = (1 + e0 nu e1 e2)(1 + e0 nu e3 e_-)/4 (even, idempotent, fixed by reversion), CS = Cl^+(2,4) P.
1. reverse(psi) phi = (S + T I6) P. S is symmetric of signature (4,4), with the orthonormal basis P, e0 nu P,
   e0 e1 P, e0 e2 P, e0 e3 P, e0 e_- P, e1 e3 P, e1 e_- P (squares + + - - - - + +). A = S(., . I6) = -T is
   antisymmetric of rank 8. Z = +I6 where S > 0 and -I6 where S < 0, so the stored h is a negative multiple of S.
2. PROVED (one line: a real-linear map commuting with left multiplication by Cl^+(2,4) on the left ideal is
   right multiplication by an element of P Cl^+ P = span{1, I6} P) and COMPUTED (exact ranks): commutant of the
   15 bivectors = span{1, right I6}, dimension 2; invariant real bilinear forms = span{S, A}, dimension 2. Under
   the 7 compact bivectors: 4 and 4, and the involution -Z I6 makes S definite.
3. Anticommutator lift = Cl(4,4). PROVED: a star preserving the generators and commuting with the conformal
   derivations is +1 or -1 on CS, so zhat(psi)^2 = a S(psi, psi) has both signs: no positive star module. For
   any star on the lift for which the form is a star form and the conformal algebra acts by skew operators:
   Q0(e0 e1) om = 2 om, om Q0 = -2 om for om = product of zhat over a null eigenbasis of the boost; the ideal of
   om contains 1 (exact, 16 idempotents); so no positive form. Energy: Q0(Z/2) has minimal polynomial
   t(t^2 + 1/4)(t^2 + 1) with ranks 6, 8, 2 of 16: energies 0, +-1/2, +-1 with multiplicities 6, 4 + 4, 1 + 1.
4. Commutator lift, [zhat(psi), zhat(phi)] = I7 c A(psi, phi), c real nonzero. PROVED and COMPUTED on polynomials:
   I7 Q(Z/2) = (1/(4c)) sum_i zhat(f_i)^2 = (1/(4c)) sum_k (alpha_k^* alpha_k + c), a sum of squares of Hermitian
   elements, so in EVERY positive star module the conformal energy has the sign of c and modulus at least 1 (no
   vacuum needed). Fock modules: of the 16 mode polarisations the form is positive for exactly one; there
   E = sign(c)(|s| + 1 + n). For c < 0 the polarisation with E >= 1 has the alternating form (norms -2, 4, ...).
   With c > 0 and the unit I7 this is the stored oscillator model (Q(Z/2) = -I7 E, central charge I7 s).
5. Which hypothesis selects what. Covariance and a number bracket of one sign: Clifford with a S or Weyl with
   I7 c A. A positive star form: excludes Clifford, leaves the sign of c, and gives |E| >= 1 with sign c.
   Energy bounded below (conformal generators in the lift): excludes Clifford (symmetric spectrum), leaves the
   sign of c, and for c < 0 gives an indefinite form. Both: c > 0, the stored attachment.
6. Second step: symmetric and antisymmetric powers of a positive form are positive (Gram of product form);
   on a one-particle module the real part of the positive form is definite, so BOTH lifts have positive
   covariant modules there and only locality selects (stored). So (AF2) follows from positivity at the storey
   plus the hypothesis (SQ) that the free part is a Fock space over the storey's helicity +-2 modules.

## I1. Self-coupling in Gauge Theory Gravity

### Orientation (direct lookups, before computing)
- obj.synthesis.gtg-flat-spacetime-gauge-fields: hb acts on background vectors, physical frame hb^{-1}(e_mu),
  calR(B) = -R(hb(B)), G(a) = calR(a) - a calR/2, field equation G(a) + Lambda a = -8 pi T(a).
- synthesis.second-order-stress-of-the-first-order-gravitational-field v1: the stored stress is DEFINED as
  t = G^(2)[H1]/(8 pi G), the quadratic part of the Einstein map of hb = id + eps H1 + eps^2 H2 with Omega from
  the torsion equation; under a change of second-order parametrisation it changes by G^(1)[q]; r = 1 is
  hb^{-1} = id - eps H1 - eps^2 H2. So the stored stress is not an independent stress of the free theory.
  Consequence for K1.2, noted before computing: with the density's own equations the agreement must hold as an
  identity; the real content of the test is (1) which parametrisation (r) the polynomial variables single out,
  (2) what the difference between the first-order-form self-source (Omega independent) and the stored
  second-order-form quadratic part is, and whether it is an identically conserved term.
- lib/gtg.py and the stored check of the second-order stress (class Eps) give the exact machinery.
- op.einstein-from-the-field-theory, known (30 November): (Q') a field equation affine in the curvature and of
  nothing else; (C') the whole conserved stress as its source. (FS) = synthesis.field-space-premise-parallel-
  frozen-point v2 (postulate).

### Routes
R1 (the problem's own, Deser's first-order form). Write the density with the frame map e = hb^{-1}: by the
   adjugate identity det(hb)^{-1} hb(B) = e^T(B I) I^{-1}, so the density is quadratic in e and of degree at
   most two in Omega. With e = id + f, the parts L1 (a divergence), L2, L3, L4. Because the density depends on
   the background frame e0 = id and on f only through e0 + f, d/de0 L_n = d/df L_{n+1}: the source of each
   order is the frame derivative of the order before, and L5 = 0. Delivers (a), (b); (c) by the identity
   dL/de = -det(e) sum_b e^b . G(de(hb(e_b))) at fixed Omega. Needs: nothing stored beyond the definition.
   Fails if the density is not polynomial (K1.1) or if the comparison with the stored stress fails (K1.2).
R2 (from another subject: the stored closure result and the stored models A to D). Use the stored
   classification of second-order terms as the test of what the iteration does not fix. This is B's side
   (K1.4); I take only one instance, a density with the same first-order equations and a different dependence
   on e0.
R3 (my own: second-order form). Eliminate Omega first and iterate on f alone with the stored stress as source.
   Delivers a statement in the stored variables; needs the Eps jets; the density is then not polynomial in f
   and the iteration does not stop. Kept as a remark.
Choice: R1, in exact algebra at a point with independent rational arrays for e, Omega, d Omega, dd Omega (no
jets needed for the identities), plus one comparison with lib/gtg.py's Einstein map to pin the conventions.

### Kill conditions: test plan
K1.1: at three rational samples (hb invertible, Omega and d Omega arbitrary) compare det(hb)^{-1} calR/2 with
      the polynomial -1/2 sum (e^a ^ e^b) . R(e^T((e_b ^ e_a) I) I^{-1}); fired if they differ.
K1.2: (1) dL/de(de) = -det(e) sum_b e^b . G(de hb e_b) at arbitrary samples (Omega not torsion-free, G not
      symmetric); (2) the divergence of the term 2B(e0, . ; d Omega) vanishes identically for every Omega (the
      coefficient of dd Omega is antisymmetric); so stored G^(2) at r = 1 on first-order solutions equals minus
      the frame derivative of L2 on first-order fields minus an identically conserved term. Fired if (1) fails
      or if the remainder is not identically conserved and not a local redefinition.
K1.3: list of hypotheses the iteration uses, each against the store; verdict by the registered criterion.
K1.4: one instance of mine (a second way the background frame can enter L2 with the same L2 at e0 = id); the
      rest is B's.
Literature (prior art only): the four papers are read in this session before they are described.

### Results (computed exactly in the entity's check.py; point algebra with independent rational arrays)
1. Adjugate identity det(e) e^{-1}(A) = e^T(A I) I^{-1}: PROVED (three lines from a . e^T(B) = e^T(e(a) . B)),
   COMPUTED on the six bivector blades at three maps.
2. K1.1 NOT FIRED. det(hb)^{-1} calR/2 = B(e, e; R), a polynomial of degree two in e = hb^{-1}, one in d Omega,
   two in Omega; equal at three rational samples with Omega and d Omega arbitrary (value -32209/2400 pinned).
3. Parts by degree in (f, Omega) for e = e0 + f: L1 = B(e0,e0;Rd) (a divergence), L2 = 2B(e0,f;Rd) + B(e0,e0;Rq),
   L3 = B(f,f;Rd) + 2B(e0,f;Rq), L4 = B(f,f;Rq); nothing of degree 0 or above 4 (interpolation of the stored
   form at five scales, tested at two more). d/de0 L_n = d/df L_{n+1}, n = 1, 2, 3; L4 has no e0. PROVED and
   COMPUTED. The first-order equation is the frame derivative of the DIVERGENCE L1. The rule is Taylor's theorem
   for a function of e0 + f, and conversely the rule for all n forces dependence through e0 + f only.
4. dL/de(delta) = -det(e) sum_b e^b . G(delta(hb e_b)) at fixed, ARBITRARY Omega (G not symmetric): PROVED and
   COMPUTED; conventions pinned against lib/gtg.py on a polynomial field.
5. K1.2 NOT FIRED, and it could not have fired as worded: the stored stress is defined as the quadratic part of
   the Einstein map. What the test does establish: at r = 1 (hb^{-1} linear in the first-order field), on
   first-order solutions, sum_b e^b . G2(delta e_b) = -d/de0 L2(delta)|(f1, Omega1) - 2B(id, delta; Rd[Omega2]),
   and the last term is conserved identically for every Omega (coefficient of dd Omega antisymmetric;
   computed for three symmetric arrays, fails for a non-symmetric one). So the stored stress and the
   first-order-form self-source differ exactly by an identically conserved term; at other r by G1 of a local
   quadratic field in addition (stored clause (iv)). The second-order expansion itself was not recomputed
   with jets: it is the expansion of identity 4.
6. K1.4, one instance of mine: L2 + mu (tr e0 - 4) B(e0,e0;Rq) equals L2 on flat spacetime and has another
   frame derivative, hence another cubic part. So the free part does not determine the iteration; (BG) does.
   FIRED in this sense (see B for the stored models and the pseudoscalar-part density).
7. K1.3: REDUCED, NOT DERIVED. Hypotheses: (BG) background frame and field enter only through e0 + f
   [criterion (iv)]; (ST1) the divergence L1 is kept and the source is the frame derivative, not another stress
   differing by an identically conserved term [criterion (i)]; (L2) only d Omega and Omega^2 [criterion (ii)];
   (M) matter through the frame map [criterion (iii)]. All four of the registered kinds are needed.
Literature read in this session (abstract pages, and the full texts of arXiv:0910.2975 and gr-qc/0409089
through the fetch tool's summarising reader, not verbatim): Deser's variables are the deviation of the
contravariant metric DENSITY and the affinity; the density there is linear in the field, so one step. In the
frame map the density is quadratic (the frame is a square root of his variable), so two steps. Padmanabhan's
objection that the start includes a divergence that iteration cannot produce is exactly item 3 here: the
first-order equation is the frame derivative of L1. Deser's reply that identically conserved sources are
removable by a shift matches stored clause (iv)/(v) of the second-order stress. Butcher, Hobson and Lasenby
(abstract only): the Fierz-Pauli stress does not give the second-order term; here the stored t and the
self-source differ by an identically conserved term, which is the same statement in these variables (argued).
Entity: synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density.

## I2. Flag sectors at three modes

### Orientation (direct lookups, before computing; B's findings read at this point, section "I2 results")
- synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on v1: an additive weight on ALL
  even projectors (self-adjoint idempotents of the even subalgebra) is linear for three modes or more; it cites
  the theorem for every size from four, used on each block.
- one-relation.recorded-sectors-superselected-premise v1: names "the flag sectors labelled by those records";
  no weights, no additivity, no statement that every rational flag is recordable (B's reading, which I share).
- B (read before computing): the stored theorems need values on all rational rays of a block and a constant
  sum over the frames of that block; weights on atoms alone are not enough, the parity sector must have its own
  context-independent weight; B's four-mode results assume my (a), (b) as "(H3)". I do not treat four modes.

### Routes
R1 (the problem's own). Purity by the exponential of a creation bivector: an even spinor with nonzero vacuum
   part is alpha (1 + B) s_0 with B a bivector of creators, B^2 = 0, and 1 + B conjugates vectors to vectors; one
   with zero vacuum part is moved by a product of two generators. So the annihilator of every rational ray is a
   rational maximal isotropic W. Then theta(W) is a complement because w . theta(w) > 0; Gram-Schmidt over Q for
   the positive form w . theta(w') gives the modes; the vacuum of that flag is the ray.
R2 (from another subject: the conformal spinors of Cl(2,4), where the store proves every conformal spinor pure
   and the spinor a state of three ladder pairs). The same statement over Q for the split form; supplies the
   wording "pure" and the uniqueness of the annihilated ray.
R3 (my own, for frames). The flag of an orthogonal frame E_0..E_3 of a block: w_k spans the line
   W(E_0) meet W(E_k). Proof by Wick: two-particle states a b psi_0 with a, b in theta(W) have inner product
   4[(a.theta a')(b.theta b') - (a.theta b')(b.theta a')], so the block's complement of psi_0 is the second
   exterior power of theta(W) with the induced form, and in dimension three orthogonal frames of the second
   power are the duals of orthogonal frames of the space.
Choice: R1 and R3 together (constructive, rational, checkable), R2 as the cross-reference.

### Kill conditions: test plan
K2.1: for every nonzero ray with coordinates in {-1,0,1} in both blocks (40 + 40 up to sign) and some larger
      ones: dim of the annihilator = 3, W + theta W = V, the flag from Gram-Schmidt has that ray as vacuum.
      For frames: rational orthogonal frames of both blocks (from Gram-Schmidt on integer vectors); the lines
      W(E_0) meet W(E_k) have dimension one, their generators are orthogonal for the positive form, and the
      flag's atoms in the block are E_0..E_3. Fired if any instance fails.
K2.2: by reading (B has read the proofs; I check the one construction step it needs: every block projector is a
      sum of atoms of one flag, and a mixed projector E_+ + E_- in general is not).
K2.3: applied to the wording; the result is a relocation of (P) on the even subalgebra of three modes.
K2.4: B's. Not treated here.

### Results (computed exactly in the entity's check.py)
1. K2.1 NOT FIRED. Rays: for the 40 rays with coordinates in {-1,0,1} and 4 larger ones in each block (88),
   the annihilator W(E) = {v : v E = 0} has dimension 3 and is null, W + theta(W) = V, Gram-Schmidt for
   w . theta(w') gives three modes with w + w^dagger in V+ and w - w^dagger in V-, and the vacuum projector of
   that flag is E. PROVED for every rational ray: a spinor with vacuum part is x0 (1 + B) P0 with B^2 = 0 and
   1 + B conjugating vectors to vectors; one without is moved by e_i e_j; odd ones by e_1.
   Frames: for five rational orthogonal frames in each block the lines W(E_0) meet W(E_k) are lines, their
   generators are orthogonal for the positive form, and the flag's atoms in the block are the frame. PROVED for
   every frame: <psi, psi'> = 4 N c1 c2 c3 <v_kappa, v_kappa'>_theta for two-particle states.
2. K2.2 NOT FIRED in its registered wording, with two sharpenings. (a) Mine: not every even projector is a flag
   sector (E_+ + E_- with E_- having a top part and a one-particle part relative to E_+ is a sector of no
   flag); the stored corollary still applies because every projector INSIDE a block is a flag sector and the
   weight of a mixed one is fixed by additivity. (b) B's: weights on atoms alone are not enough; the function
   must be a function of the projector on coarse sectors too (the block identities are sectors of every flag).
   Hypothesis (FF) is worded to include that.
3. K2.3 APPLIED: relocation of (P) on the even subalgebra of three modes. What is gained: frequencies need be
   assumed only on sector projectors of flags adapted to the split. Not gained: context-independence, which
   is of the strength of the conclusion; nothing in the recording premise grants it.
4. K2.4: not treated by me. B's result (flag sectors at four modes span the balanced part, 70 of 72; the state is
   not fixed) uses my clauses (i) to (iii) as its (H3).
Entity: synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra.

## Answers to B (read at one third and at two thirds; B's file has no section "For A")
- I3, B's (2): agreed and now in my entity, clause (iii)(a): positivity for a star of the kind of a split (the
  kind (P) uses) does not exclude the anticommutator on CS; the star must commute with the whole conformal
  algebra. Hypotheses (NB3) and (ST) say so.
- I3, B's (3) and K3.2(b): agreed; my (iii)(d) names the wider class as outside the hypotheses and (NB1)
  names "the bracket is a number" as a hypothesis. I did not compute the rank-one model or Green's ansatz.
- I3, B's K3.4 remark: added to my clause (v): that an invariant positive form is asked of the algebra
  generated by CS, and not of the vectors of the completion, is part of the hypotheses.
- I3, B's K3.3 list: one item is wrong. The past cone of field-theory.twistor-attachment (45 entities, limit
  5000) DOES contain field-theory.imported-statistics-no-go-palatial-algebra (it is a pinned premise of that
  entity), and so do the cones of the energy result, the statistics theorem and the (AF) entity. Premise (TT)
  is in none. My entity therefore has the palatial Fact in its past cone, through clauses (vi) and (vii) only;
  its note says so. The oscillator module is derived inside my entity (clause (iv)), as B asks.
- I2: B's "H3" is my clauses (i) to (iii). B's map J between blocks is consistent with my clause (iv): the odd
  atoms of the flag of a frame are fixed by the frame.
- I1: B's K1.4 by model D and K1.3 list agree with mine; my hypothesis names are (BG), (ST1), (L2), (M).

## Gates (each under flock /tmp/gate-0.lock; final state of the three folders)
- synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form: tp.lint 0 errors 0 warnings;
  tp.checkone all 7 checks pass; tp.mutants every function "ok" (0 to 2 survivors of 8 sampled perturbations);
  colony/check4.py 0 errors, 0 other findings, check result pass.
- synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density: tp.lint 0 errors
  0 warnings; tp.checkone all 5 pass; tp.mutants every function "ok" (after pinning values in two functions
  that the first run flagged, E408 and W413); colony/check4.py 0 errors, 0 other findings, pass.
- synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra: tp.lint 0 errors
  0 warnings; tp.checkone all 3 pass; tp.mutants every function "ok" (after pinning overlaps in the third
  function, W413 in the first run); colony/check4.py 0 errors, 0 other findings, pass.
Logs: colony/runs/2026-12-14-daily/work/A/ (check4-*.log, mutants-*.log, mutants2-*.log, mutants-final-i3.log).
Not run: validate_draft, the full-store check (not mine to run).


## Kill conditions: fired or not, each with its evidence

I1.
K1.1 NOT FIRED. Stored density = polynomial of degree 2 in e, at most 2 in Omega, at three rational samples
     with Omega and d Omega arbitrary; adjugate identity proved.
K1.2 NOT FIRED (and not able to fire as worded, since the stored stress is defined as the quadratic part of the
     Einstein map). Result of the test: at r = 1 the stored stress is minus the frame derivative of the free
     density up to an identically conserved term, 2B(id, .; d Omega_2), proved from the exact identity
     dL/de = -det(e) sum e^b . G(delta hb e_b); at other r up to G1 of a local quadratic field in addition.
     The second-order expansion was not recomputed with jets.
K1.3 FIRED (the registered criterion): REDUCED, NOT DERIVED. All four kinds of hypothesis are needed:
     (i) (ST1), (ii) (L2), (iii) (M), (iv) (BG).
K1.4 FIRED in the instance I tested (a second extension of the free part in the background frame gives another
     cubic part). B has the stored models.
I2.
K2.1 NOT FIRED (88 rays, 10 frames, and proofs for all).
K2.2 NOT FIRED as worded; sharpened as above.
K2.3 APPLIED: relocation of (P), filed as that.
K2.4 not tested by me (B: second prong fired).
I3.
K3.1 NOT FIRED under (NB2), (NB3), (ST): no positive star module of the anticommutator lift (star forced to
     +-1, S of signature (4,4)); lifted boost with eigenvalue 2; energies 0, +-1/2, +-1. FIRED outside them:
     with a star that commutes with the compact part only (the exchange on the negative part; exact), and,
     argued and from memory, for modules with a second factor (B computed the rank-one analogue).
K3.2 FIRED in the registered sense: "a number bracket of one sign" is hypothesis (NB1). Proved inside it: no
     mixed sign on invariant subspaces (CS has none). Trilinear relations are outside (B's Green ansatz).
K3.3 Verdict REDUCED, NOT DERIVED. (TT) in no past cone. The palatial Fact is in the past cone through the
     comparison clauses only; clauses (i) to (v) use std-algebra.fock-representation and
     std-algebra.complexification-is-the-odd-extension only.
K3.4 NOT FIRED. On the vectors of R^{2,4} the criterion gives no involution under the full algebra and the
     reflection under the compact one, which is the stored Hilbert form; on one-particle spaces both brackets
     pass, so the stored fermions are untouched.

## Unexpected links
- The conformal energy of the commutator lift is (1/(4c)) times the sum of the squares of the eight Hermitian
  generators in an S-orthonormal basis: I7 Q(Z/2) = (1/(4c)) sum z(f_i)^2. So E >= 1 in every positive star
  module, with no vacuum and no polarisation chosen. The stored result proves E >= 1 in the Fock module only.
- The sign of the energy is the sign of c, and c is the relative sign of the unit I7 of the numbers and right
  multiplication by I6 on the spinors in the bracket. This is the store's rule "related with a sign, never
  identified" turned into a statement: that sign is the sign of the conformal energy.
- One criterion covers three stored situations: an anticommutator lift of (V, B) under an algebra g has a
  positive covariant star module only if an involution in the commutant of g makes B definite. CS under the
  conformal algebra: none. Vectors of the completion under the compact part: the stored Hilbert form. A
  one-particle space: theta = 1. This is why the tower's fermions are a second step and not a first.
- I1 and Padmanabhan's objection: in the frame map the first-order equation is the frame derivative of the
  divergence part L1. The "dropped divergence" is the term that carries the first-order equation.
- I1 and I3 share a shape: in both, the nonlinear or quantum structure is forced only after a statement that
  two things enter through one object (e0 + f; one bracket on CS). Both are field-space statements.
- I2: the flag of a frame is given by intersections of annihilators, W(E_0) meet W(E_k). The same recipe at
  four modes fails for a generic ray (not pure), which is B's 70 of 72.

## Proposed text for the open-problem records
(Drafts; not applied.)
op.gravitational-field-at-null-momentum, add to "known": "(14 December 2026.) The bracket on the conformal
spinors was tested (\claimref{synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form}).
On CS = Cl^+(2,4)P the invariant real bilinear forms are the symmetric part S, of signature (4,4), and the
antisymmetric part A of the reversion form. A star algebra generated by CS with a covariant number bracket of
one sign is the Clifford algebra of aS or the commutator algebra of I_7 cA. States positive for a star that
commutes with the conformal algebra exclude the first; for the second the conformal energy is a sum of squares
over 4c, at least 1 in modulus, with the sign of c. With c > 0 this is the stored attachment. The hypotheses
(a number bracket; a positive star form with unitary conformal action) are not stored, so the palatial relation
is reduced to them and not derived. With the further hypothesis that the free part of the first-order field is
a Fock space over the modules of helicity two, the positive norm of (AF) follows. Trilinear relations and
modules with a second factor are outside the hypotheses." Open item, reworded: "a derivation of the existence
clause of (TT): either the two hypotheses on the storey of the conformal spinors and the identification of the
free part with the second quantisation of its helicity-two modules, or a proof that the response way fails".
Status stays partial.

op.einstein-from-the-field-theory, add to "known": "(14 December 2026.) The self-coupling iteration was carried
out in Gauge Theory Gravity (\claimref{synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density}).
In the frame map e = hb^{-1} the density det(hb)^{-1} R/2 is a polynomial, quadratic in e and of degree at most
two in Omega. With e = e_0 + f its parts of degree one to four satisfy d/de_0 L_n = d/df L_{n+1}: the source of
each order is the frame derivative of the order before, the first-order equation is the frame derivative of a
divergence, and the iteration stops after two steps. The stored second-order stress at r = 1 is minus the frame
derivative of the free density up to an identically conserved term. The rule is Taylor's theorem for any
function of e_0 + f, so the iteration yields Einstein's equations only given that field and background enter
through their sum, that the divergence part and this choice of stress are kept, the bound on derivatives, and
matter through the frame map. No premise is saved." Attack item of 24 November: mark as carried out, with this
outcome; it ends as the item said it would ("if the iteration cannot close without a premise equivalent to
the field-space postulate": it closes, and the premise it needs is (BG), a weaker relative of (FS), with (Q')
and (C') unchanged).

op.positivity-of-values, add to "known": "(14 December 2026.) The exact test at three modes is decided
(\claimref{synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra}): in Cl_Q(3,3)
every rank-one projector of either block of the even subalgebra is the vacuum of a flag adapted to the split,
and every rational orthogonal frame of a block is the atom set of one flag. So a frequency function on flag
sectors that is a function of the projector and additive within each flag is linear on the even subalgebra, and
with non-negativity it is a state of (P). This relocates (P) on the even subalgebra of three modes to the
sector projectors of flags; it does not derive it: dependence on the projector alone is of the strength of the
conclusion and the recording premise does not grant it." The attack item of 24 November: the three-mode test is
done; the four-mode part is B's result.

## What the maintainer would change, exactly
(Drafts; none applied by me.)
1. store/open_problems.yaml: the three paragraphs above, in the `known` fields; the two attack items marked as
   carried out with their outcomes.
2. store/conventions.md, "The imaginary units", after the bullet on I6 against I7 on CS: one sentence, "In the
   commutator bracket on the conformal spinors, [z(psi), z(phi)] = I7 c S(psi, phi I6), the sign of the real
   constant c is the relative sign of I7 and right multiplication by I6, and it is the sign of the conformal
   energy in every positive star module (synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-
   star-form (iv)); the stored attachment has c > 0."
3. field-theory.twistor-attachment (wording only, no version change): after "the conformal energy is the palatial
   quadratic of the reversion form h", add "(the stored h is a negative multiple of the scalar part of
   reverse(psi) phi on Cl^+(2,4)P; it is positive where Z = -I6)".
4. synthesis.attachment-conformal-energy-is-generated-by-z, clause (iii): a pointer, "E >= 1 holds in every
   positive star module of the bracket, not only in the Fock module (the bracket result, clause (iv))".
5. synthesis.second-order-stress-of-the-first-order-gravitational-field: a pointer in its note, "at r = 1 the
   stress is minus the frame derivative of the free density of the polynomial form, up to an identically
   conserved term (the self-coupling result, clause (v))".
6. No status change, no assumes edge, no new postulate.

## Next steps per thread
I3. (1) Decide (SQ): construct the isomorphism between the polynomial solutions of the free first-order
    curvature (stored multiplicities (n+1)(n+5) up to degree 5) and the s = +-2 modules of the positive
    polarisation, equivariantly. That is the one constructive step left between the storey and (AF1). (2) The
    wider class: compute B's rank-one model for CS itself (S16 tensor a module of energy d) to settle whether
    K3.1 fires there, exactly. (3) Ask whether (NB1), order one, can be replaced by masslessness of the
    one-particle modules (B's remark: order p has lowest energy p).
I1. (1) Recompute clause (v) with the stored Eps jets on the stored sample solutions, to pin the identically
    conserved term numerically. (2) Test (BG) against the gauge principle: does covariance of the density under
    the displacement and rotation gauge changes of the stored definition, acting on hb, imply dependence
    through e0 + f? If yes, (BG) is a consequence of the stored definition and only (L2), (M), (ST1) remain.
    (3) Matter: the frame derivative of the stored Dirac and Maxwell densities against the stored stress maps.
I2. (1) With B: file the four-mode statement (balanced part, 70 of 72). (2) Decide whether "every rational flag
    adapted to the split is recordable" can be derived from the recording premise plus the symmetry of the
    split (the stabiliser of the split acts transitively on flags up to scale?): computed nowhere yet.

## Decisions for Leon
1. I3: whether to adopt a premise on the storey of the conformal spinors: "the algebra generated by the conformal
   spinors is a star algebra with a number bracket of one sign, and its states are positive for a star that
   commutes with the conformal algebra". It would turn the imported palatial relation into a consequence and
   carry the positive norm of every attached free field. Recommendation: not yet; first decide (SQ) for
   helicity two (next step 1), since without it the premise does not reach (TT).
2. I3: whether the stance "quantisation is not a step" is to be read as (NB1) (order one). B's family shows that
   every order p is covariant, positive and of positive energy. Recommendation: record (NB1) as a named
   hypothesis of the attachment, in the attachment's note.
3. I3: the convention sentence on the sign of c (item 2 above). Recommendation: add it.
4. I1: whether to mark the attack item of 24 November as closed with outcome "reduced". Recommendation: yes.
   Whether (BG) is to be named in the open-problem record as a fourth condition beside (Q') and (C'), or
   folded into (FS). Recommendation: name it separately; it is weaker than (FS).
5. I2: whether the record hypothesis is to be worded as (FF), and whether the recording premise is to be
   extended to say that every rational flag adapted to the split is the flag of a measurement.
   Recommendation: word the hypothesis as (FF) in the open-problem record; do not extend the premise.
6. The six decisions of run 2026-12-13-tt-top-down are untouched. Decision (2) there (one premise covering the
   photon as well) now has a candidate: the storey premise of item 1.
7. Literature: Deser 1970 and 2009, Padmanabhan 2004, Butcher, Hobson and Lasenby 2009 were read through
   abstract pages and a summarising reader; none is imported, none is a premise. Lasenby, Doran and Gull 1998
   (the density) and the decomposition of products of a finite module with modules of positive energy are
   from memory.
