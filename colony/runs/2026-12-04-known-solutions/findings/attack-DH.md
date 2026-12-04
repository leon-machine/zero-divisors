# attack-DH: deriving the two harmonic-analysis imports in geometric algebra

Task (orchestrator, relaying Leon's question): can the run's imported Facts
synthesis.imported-spherical-harmonic-decomposition-of-the-sphere@1 (Axler, Bourdon, Ramey Thm 5.12, Props 5.8, 5.9)
and synthesis.imported-hodge-decomposition-theorem@1 (Warner 6.8, 6.11) be derived in GA instead of imported, in the
form the store uses them?

## What the store uses (grep, 4 Dec 2026)
Only pinned by synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon@1 (JA's result):
- clause (v): expansion of a smooth horizon datum phi(V, .) in real harmonics Y_lm, orthonormal, 2l+1 per degree,
  Parseval for the symplectic flux. Needs: dimension, orthogonality, completeness (Parseval for smooth functions).
- clause (vii): "every smooth tangent field is grad_S p + *grad_S q" (Warner, p = 1, plus the vanishing of
  harmonic one-forms, which JA proves via simple connectivity), then orthonormality of
  (l(l+1))^{-1/2} grad_S Y, (l(l+1))^{-1/2} *grad_S Y and "closed span contains every smooth tangent field, hence all of L2".
  What is needed downstream is only: these fields are an orthonormal basis of the square-integrable tangent fields.
- (C1) scalar part and (C2) of synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2 cite
  the same facts from memory (the spinor part of C1, hypothesis (SH), is not in scope here).
Warner's full theorem (any compact manifold, any p, smooth potentials via elliptic regularity) is far more than is used.

## Routes
R1 (the sources' own): Fischer/Laplacian surjectivity for the split; Green's identity for orthogonality; Stone-Weierstrass
  for completeness; Hodge via elliptic regularity on a compact manifold. Delivers everything; the Hodge part needs
  elliptic theory (Sobolev spaces, regularity), many pages; overkill for S^2 and p = 1.
R2 (another subject, representation theory): H_l as the irreducible SO(3) modules of the angular-momentum bivector
  operator x^grad, Casimir -l(l+1); completeness by Peter-Weyl. Needs Peter-Weyl (heavier analysis than Weierstrass).
R3 (own, GA): (a) the Fischer pairing <p,q>_F = p(grad)q makes multiplication by x^2 = Q(x) adjoint to grad^2, so
  P_m = H_m (+) x^2 P_{m-2}, dim H_m = 2m+1, all algebra; (b) the sphere mean of a homogeneous p of degree 2j is
  (grad^2)^j p/(2j+1)! (Pizzetti), which makes orthogonality (Axler 5.9) a Fischer-pairing statement; (c) tangent fields
  via the projector a -> x.(x^a), quarter turn *a = a.(I3 x), surface derivative, div and curl as the scalar and
  pseudoscalar parts; (d) no harmonic tangent fields: the degree -1 homogeneous extension B of a div-free curl-free
  tangent field is monogenic in R^3 (grad B = 0), hence harmonic, and the polar form of the Laplacian with k(k+1) = 0 at
  k = -1 makes each component's angular part constant, so B = c/|x| with c.x = 0, so c = 0 (no simple-connectivity
  argument needed); (e) polynomial tangent fields split exactly as grad_S p + *grad_S q with p, q finite sums of
  harmonics (solve Delta_S on each H_l); (f) completeness: Weierstrass by a Landau kernel (half a page) plus density
  of continuous functions in L2 of the surface measure (regularity of a finite Borel measure on a metric space,
  ten lines).
Choice: R3. Reasons: it is short, every algebraic step is checkable exactly with rational arithmetic, and it reaches
exactly what the store uses, with the analytic remainder reduced to Weierstrass and regularity, both provable in a page.

## Kill conditions (registered before computing)
- DH1: the Fischer split or dim H_m = 2m+1 fails in the exact computation for some m <= 7.
- DH2: the Pizzetti mean disagrees with the monomial sphere moments, or harmonics of different degree fail to be
  orthogonal in the exact sphere pairing.
- DH3: the extension argument for (d) fails: the curl of the degree -1 extension picks up an x^b term that does not
  cancel, or a nonzero polynomial tangent field with zero surface div and curl is found.
- DH4: some polynomial tangent field is NOT grad_S p + *grad_S q with polynomial p, q (exact check over all
  P(e_i x^alpha), |alpha| <= 3).
- DH5: the store's users need a clause that R3 cannot reach (e.g. smooth potentials for every smooth tangent field);
  then that clause stays imported and is named exactly.

## What was established (all proved; checks exact; gates clean)

### synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness (v1, proved, no premises)
- (i) Fischer pairing <p,q>_F = p(grad)q: positive definite, <Q(x)p, q>_F = <p, grad^2 q>_F, so
  P_m = H_m (+) Q(x)P_{m-2}, grad^2 onto, dim H_m = 2m+1. PROVED (pure linear algebra). Checked m <= 7.
- (ii) restriction injective; polynomials of degree <= m restrict to (+)_{l<=m} H_l(S^2), dim (m+1)^2; rotors
  preserve H_l. PROVED. Checked m <= 4 (rank of exact sphere Gram), rotor (4 + 3 e1e2)/5.
- (iii) sphere mean of p in P_{2j} is (grad^2)^j p/(2j+1)! (from the divergence theorem on the ball), equal to the
  double-factorial monomial moments. PROVED. Checked degree <= 8.
- (iv) p in P_k, q in H_m, k < m => int pq = 0 (Axler 5.9 form), via Fischer + lemma p(grad)Q^j in Q P_{m-2}.
  PROVED (algebraic given (iii)). Checked k < m <= 5.
- (v) completeness in L2(S^2, sigma), Parseval. PROVED in the proof text: Weierstrass by a Landau kernel (half a page)
  + density of continuous functions in L2 (regularity of a finite Borel measure on a metric space, ten lines).
  Background used, not reproved: divergence theorem on a ball, polar integration, construction of the Lebesgue
  integral (simple functions dense in L2). Not checked (analysis); the check pins its algebraic ingredients.

### synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived (v1, proved, uses the above @1)
- (i) grad_S f = x.(x^grad F), div_S b = <grad B>_0 - x.((x.grad)B), curl_S b = I3-coefficient of x^(grad^B),
  *b = b.(I3 x) = b(I3 x): extension independent; Delta_S = grad^2 - E^2 - E on S^2; **b = -b;
  div_S *b = -curl_S b; curl_S grad_S = 0; curl_S *grad_S = Delta_S; Delta_S Y = -l(l+1)Y. PROVED, checked.
- (ii) Green; int div_S b = 0 (divergence theorem on a shell); norms l(l+1); exact and co-exact orthogonal. PROVED.
- (iii) no harmonic tangent fields: degree -1 extension B is monogenic (grad B = 0) => harmonic components =>
  (k(k+1) = 0 at k = -1) Delta_S b_i = 0 => b_i constant => b = 0. No simple-connectivity argument. PROVED; checked:
  x.(grad^A) = (n+1)A on homogeneous tangent fields, the polar coefficient 2s(2s+2n+1), and no nonzero polynomial
  tangent field (30 generators, 23-dimensional span on S^2) with zero div and curl.
- (iv) every polynomial tangent field = grad_S p + *grad_S q, p, q unique finite harmonic sums. PROVED (algebra);
  checked exactly on all 30 generators.
- (v) smooth split with smooth p, q, unique up to constants; smooth mean-zero f = Delta_S g. PROVED (rapid decay of
  harmonic coefficients + sup bound from the rotation-invariant sum of squares (2l+1)/4pi + |grad h|^2 identity).
- (vi) normalised grad_S Y_lm, *grad_S Y_lm (l >= 1) are an ONB of square-integrable tangent fields. PROVED.

Kill conditions: DH1-DH4 not fired. DH5 not fired: every clause the store's users use is reached. What is NOT
derived (and not used by the store): Warner's theorem on a general compact manifold, all degrees, elliptic
regularity; the de Rham side of 6.11 (replaced on S^2 by the direct proof of (iii)).

Ledger: transport-absent (both).

## Gates (lock 0)
- tp.lint: both 0 errors, 0 warnings.
- tp.checkone: 5/5 and 8/8 pass.
- tp.mutants: all functions verdict ok (no W413, no E408 after pinning the quarter-turn check; the "killed by an
  exception" counts are GA.check failures, which the tool classes as exceptions).
- colony/check4.py: both "0 error(s), 0 other finding(s); check result: pass", exit 0.

## What remains imported
Nothing that the store uses. Analytic background (divergence theorem, polar integration, Lebesgue integral basics,
termwise differentiation) is used as standard calculus, not as Facts. If the maintainer prefers a stricter line, the
single smallest analytic input of completeness is the density of continuous functions in L2(S^2, sigma); it is
proved in the proof text, not assumed.

## Unexpected links
- The quarter turn is right multiplication by the tangent-plane bivector I3 x, which squares to -1; at x = e1 it is
  e2e3 = J, the store's U2 unit. The odd-parity (co-exact) Maxwell channels are the J-rotated even ones.
- The Fischer pairing is the Bargmann-Fock inner product (x_i creation, d_i annihilation); Q(x)/2, grad^2/2 and
  E + 3/2 close an sl(2), and H_m are its lowest-weight vectors (Howe duality). Observation only, not filed.
- Lead for hypothesis (SH) of the current-boson entity (spinor-harmonic completeness): the same Fischer argument
  with multiplication by x adjoint to the vector derivative grad (Clifford-analysis Fischer decomposition,
  P_m = M_m (+) x P_{m-1}, M_m monogenic) should give the spherical monogenics and their completeness from the scalar
  completeness proved here, componentwise. Not attempted (two-entity cap; matching them to the store's sphere
  operator T~ needs a separate computation). Argued, not proved.

## Proposed text for the open-problem record
No open-problem record targets these Facts. Proposed note for the maintainer (no record edit):
"The harmonic-analysis inputs of the horizon partial-wave results (scalar spherical-harmonic completeness; the
exact/co-exact split of tangent fields on S^2 with no harmonic part) are derived in
synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness and
synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived; only the spinor-harmonic completeness (SH)
remains cited from memory."

## What would make the target premise a theorem (the maintainer's change, exactly)
1. In synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (version 2, restatement): replace
   the uses entries synthesis.imported-spherical-harmonic-decomposition-of-the-sphere@1 and
   synthesis.imported-hodge-decomposition-theorem@1 by
   synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1 and
   synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1; in proof (v) cite the first's (v); in proof
   (vii) cite the second's (iii), (v), (vi) (its own simple-connectivity paragraph and its "closed span ... hence
   all of L2" step become citations); in check.py replace premise(SH)/premise(HODGE) by the two new ids.
2. In synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional: the scalar half of (C1)
   and all of (C2) become citations of the two results; (C1) then means only the spinor harmonics.
3. The two imported Facts then have no users: keep as prior art (lineage) or retire.

## Decisions for Leon
1. Accept the two derived entities (transport-absent, proved, no imports).
2. Repoint the two users as above, and decide whether to retire
   synthesis.imported-spherical-harmonic-decomposition-of-the-sphere and synthesis.imported-hodge-decomposition-theorem.
3. Whether the standard calculus used in the proofs (divergence theorem on a ball/shell, polar integration, Lebesgue
   integral basics) is acceptable as background, as elsewhere in the store.
4. Whether to pursue the Clifford-analysis Fischer route to discharge (SH).

Prior art cited from memory, not looked up: Fischer (1917), Pizzetti (1909), Landau (1908); the sources of the two
imports were looked up by the entity that imported them, not by me.

## Fixes (referee RD, sections 1 and 2: SOUND WITH FIXES)
Spherical harmonics entity (v1, in place):
- technical: "Completeness, the one analytic step" replaced by the referee's wording naming the sphere-mean formula
  (divergence theorem, polar integration) as a second analytic step.
- lay: counting from the Fischer pairing; non-overlap from the pairing together with the sphere-average formula;
  completeness from calculus (referee's exact text).
- lineage: added synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres and
  synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials (related, not premises; also
  named in the note).
- decision (1) now includes the Regge-Wheeler entity's note
  (synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two cites the imported Fact for (C1)).
- extraction.open_problem: op.helicity-per-boundary-mode.
Hodge split entity (v1, in place):
- one-liner: now "every smooth tangent field is grad_S p + *grad_S q with p, q smooth and unique up to constants"
  (was an overclaim: "every tangent field ... uniquely").
- rotation invariance of sigma (from that of volume) named in the note's background list and in the proof's Scope;
  the Scope also names the constancy of a function with zero surface gradient on the connected sphere.
- lineage: added synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres (and named in the note).
- decision (1) includes the Regge-Wheeler note; extraction.open_problem: op.helicity-per-boundary-mode.
Optional lay item ("because a sphere has no holes") left as intuition.
runcheck after fixes: 5/5 and 8/8 PASS. check4: pending (orchestrator).
Decisions for Leon, addition: the Regge-Wheeler entity's note joins the repointing in decision 2.
