# attack-TB (adversarial, cross-pollinating): the mass shell as a zero divisor

Status of this file: PLAN written before any computation of this attacker (section 0 to 2). Results are
added below the plan as they come, each labelled proved / computed / argued / from memory.

## 0. What I read before planning
BRIEF, POLICIES, RUN.md (all), conventions (model, notation, units, gravity and the graviton), the report
of 13 December, and the stored statements of the taxonomy (obj.transport.obstruction-types,
transport.no-fourth-rule, exhaustiveness, existence-locus-type-n, no-go-level-elements, minimality,
totality), one-relation.two-presentations, one-relation.spacetime-manifold-vacuum-lines,
singularity.pseudo-inverse-identities-hyperbolic-atom, the field-theory entities (Maxwell modes, second
quantisation, attachment, no CCR in the tower, the palatial no-go, the Penrose-transform Fact), the three
entities of 13 December, Premise (TT), the free Krein result, the density-wave, quasi-spin and
four-fermion results. Nothing computed yet.

## 1. Routes (how each kill condition will be tested), registered before computing

K5 (standard physics). Route: search the store for each piece of (A) to (C) under other words; table of
ids against clauses. Name the textbook construction for each clause from memory, flagged. Expected before
looking: (A) at m > 0 is Dirac's energy projector (m + k)/2m; (A) at m = 0 with (B) is the two-spinor
(spinor-helicity) form of massless fields and Penrose's fields as symmetric spinor powers; (C) is
k = sum of two null momenta, the stored two-spinor mass formula.

K3 and (E). Four tests.
 T3a (literal use of the definitions). Type N needs a nonzero null vector with a hyperbolic partner in
     the algebra; type P needs a non-central idempotent that is not the wv of a hyperbolic pair. Check in
     Cl(1,3) that k - m (Q(k) = m^2 > 0) is annihilated by (1 + k/m)/2, that this idempotent is not even
     and so is no product wv of two vectors, and that no null vector generates the right ideal
     (k + m) Cl(1,3). Kill if the massive symbol is also of type N (then the dichotomy is empty).
 T3b (module). In which module is "multiplication by k - m" an element of the algebra? The conventions
     fix D psi I sigma_3 = m psi e_0 on the even field: the symbol is L_k - m R_{e_0} (a left and a right
     multiplication), not an element of Cl(1,3) acting on one side. Test whether the stored bijection
     psi -> psi w, w = (1 + e_0) q, carries it to left multiplication by k - m on the ideal Cl(1,3) q.
     Kill (K1 for the Dirac field) if it does not.
 T3c (what transfers from the rule). The stored rule for type N has two halves: the no-go theorem
     (no equivariant pseudo-inverse at the level of elements, in any extension) and the repair at the
     level of points by the hyperbolic plane (totality). The stored rule for type P is that the identity
     is an equivariant repair. Momentum-space test: (i) at m > 0, is there a Lorentz-equivariant
     pseudo-inverse of k - m in Cl(1,3) (candidate (k - m)/4m^2)? (ii) at m = 0, the stored no-go applies
     verbatim to the momentum cone; identify what the pseudo-inverses ARE physically (candidate: maps
     from field strength to potential in the gauge fixed by a reference vector, the null rotations acting
     by gauge displacements). (iii) Does the completion Cl(2,4) deliver anything on the momentum cone
     that a stored field-theory result uses? Search the store for how division at on-shell momenta is
     actually handled (i0 shifts; the conventions place them in the odd extension Cl(2,3), the rule of a
     one-generator ascent, not in Cl(2,4)). K3 second prong fires if no stored result resolves a
     momentum-space division by the hyperbolic plane.
 T3d (the sentence of (E)). Try to refute "type N symbol => conformally covariant, and that is why".
     Counter-model 1: other dimensions. In Cl(1,n-1) the null symbol is of type N and the rule adjoins
     the same hyperbolic plane for every n; test whether the bivector equation grad F = 0 is covariant
     under the inversion (two-sided action x F x / Q(x)^p) for n = 3, 5, 6 as it is for n = 4 (stored
     clause (viii) of the curvature theorem, p = 3). Counter-model 2: inside Cl(1,3), the grade-one and
     grade-three elements of the annihilator of k (the fields grad v = 0 on vectors and trivectors):
     same symbol, same type; test inversion covariance. Counter-model 3 (other direction): a conformally
     covariant free field with no shell (generalised free field of non-canonical dimension; from memory,
     notes only). Verdict rule, fixed now: "theorem" only if type N of the symbol implies covariance in
     every case tested and the completion is used in the proof; "reading" if the sentence is true of the
     stored fields but the implication fails elsewhere; "false" if a stored field already violates it.

K4 and (D). Both ways.
 T4a (the Witt pair k, k* as a mode pair). Mode operators at different momenta must anticommute to zero;
     test {k, k'} for two null momenta, and the number of mutually anticommuting null pairs available in
     Cl(1,3) and Cl(2,4). Then read how the stored Dirac field gets its pair (tower planes) to say which
     transport structure supplies it, if any.
 T4b (finite algebras). Any number-valued commutator in a finite-dimensional algebra is zero (scalar part
     of a geometric product is symmetric); record as the baseline and cite the stored no-go.
 T4c (central term on a generator, route (a)). In the stored window model of pair modes rho_q(M):
     compute [rho_q(M), rho_{-q}(N)] for arbitrary channel matrices of helicity h and -h (not only
     N = M^*): does a central term q tr(NM) ever stand alone? Conjecture to test, written before
     computing: tr(NM) = tr(W [M, N]) / h, so the central term is the W-moment of the operator part and
     vanishes when the operator part does. Kill of route (a) at the bilinear level if this holds on exact
     windows; a gap remains if it fails for some N.
 T4d (even powers of commuting spinor variables). The other reading of "powers of the vacuum line" uses
     commuting spinor components (the palatial pair of the stored storey). In a Weyl algebra the scalar
     part of the product of two homogeneous elements of degree d is (-1)^d-symmetric; so test: for degree
     2 and 4 the commutator has no scalar part at all. Exact polynomial (Moyal) arithmetic with Fractions.
 T4e (contraction). The quasi-spin's commutator 1 - 2p/q tends to 1: a number-valued commutator in the
     limit of many sites only. Count the pair modes at one total momentum (profiles of the split) against
     "one line per null momentum".
 T4f (which hypothesis). Compare what would have to be added with (AF) of the stored reduction; apply
     the lesson that a strictly stronger hypothesis is a reformulation.

K2 (powers). Tests: the unit (the squaring map from the spinor line with its right unit I sigma_3 to the
photon line with I_4: phase theta goes to 2 theta with which sign on each chiral half; is the matching
forced, and is it an identification of two units); real forms (is the map 2:1, is the image the whole
line, is "power" a tensor power over which field); both helicities (one stored line over span{1, I_4}
carries both helicities through the sign of frequency; do both chiral halves square onto the same real
line); the stabiliser weights; the dictionary with the stored vacuum lines (dimension of the kernel of a
null vector on the module: 2 of 4 on the conformal spinor half for a point, against the kernel of k on
the Dirac module; "two points null-separated iff lines share a vacuum" against two real null momenta).

K6. Does the 2s-fold power exist on the same terms for every s? (Expected yes.) What, if anything, in
the shell statement stops at two: look at the annihilator of k inside Cl(1,3) itself (grades 1, 2, 3
only: helicities 0 and 1), against maps of bivectors (helicity 2) and higher tensor modules.

## 2. Choice
Main effort on K3/(E) (T3c, T3d) and K4 (T4c, T4d), since these decide whether the principle says more
than its textbook content. One entity at most; candidates, to be decided after reading TA midway:
(a) a scope theorem "what the taxonomy's rules do and do not transfer to the mass shell" (T3a, T3c, T3d),
(b) an obstruction "no number-valued commutator from powers" (T4b, T4c, T4d).

## For TA
1. Module. In which module is your symbol "multiplication by k - m"? The conventions' Dirac equation on
   the even field has the mass term as a right multiplication by e_0; on the even field the symbol
   psi -> k psi - m psi e_0 is NOT left multiplication by any element (checked: it differs from
   L_{k - m e_0}). It is L_{k-m} only after the stored bijection psi -> psi w onto Cl(1,3) q
   (two-units (iii)); say so, and say that type P is a statement about that ideal.
2. Unit in the powers. With the right unit I sigma_3 the square of the spinor line goes to the photon
   line with e^{-2 I_4 t} on the half Gamma = +1 and e^{+2 I_4 t} on the half Gamma = -1 (computed,
   section 5). With the LEFT unit I_4 (allowed at m = 0) the squaring map is bilinear over
   span{1, I_4} on both halves and no two units are matched. State which unit you use; if the right
   unit, the sign per half is a matching, not an identification.
3. Dimension. The kernel S_k of k on the even field is 2-dimensional over span{1, I_4} (a projective
   LINE of vacua, as for a point), the photon line is 1-dimensional. So the photon line is not Sym^2 of
   S_k (3-dimensional): every bilinear psi X rev(phi), X even, from V+ x V+, V- x V- and V+ x V- lands on
   the same one line (computed). "Second power" is true of each Gamma-half separately (each a line) and
   of nothing else. Both halves square onto the SAME real line: the two helicities of the stored photon
   are not the squares of the two halves, they are the two signs of frequency on one line.
4. Type N and the ascent. rungs.fact-null-momenta-invite-one-rung already applies the rule to momenta
   (your find). But no stored field-theory result uses that completion: the store divides at on-shell
   momenta by an i0 shift, which the conventions (U3) put in the odd extension Cl(2,3), the
   one-generator ascent. Which clause of yours USES Cl(2,4)? If none: ledger transport-absent.
5. Type is presentation-dependent. Under Cl(1,3) = Cl^+(1,4), gamma -> e gamma (e^2 = -1), the massive
   symbol k - m goes to e K with K = k + m e NULL, and (1 -+ k/m)/2 go to the idempotents of the
   hyperbolic pair (K, (k - m e)/4m^2). So one generator up the massive shell is type N too. What
   survives every presentation is the stabiliser: null rotations fix a null k (stored class theta), none
   fixes a timelike k. That is Wigner's little-group dichotomy (from memory). If you file "type P at
   m > 0", scope it to the element k - m of Cl(1,3) and its extensions by gamma -> gamma.
6. The pair. k and k* anticommute to one, but two null momenta have {k, k'} = 2 k.k', nonzero unless
   parallel: (k, k*) is the one-particle projector structure (k k* is the stored Lambda(k) up to the
   choice of partner), not a mode pair. The stored Dirac mode pair is a tower plane orthogonal to
   spacetime (an adjoined hyperbolic plane), one per mode.
7. I am filing (if the gates pass) ONE entity on clause (E): the reciprocal on points acts on the
   solutions of the free first-order equation exactly at zero mass (spinor weight 2, Maxwell 3,
   first-order curvature 5, for ALL solutions, not only the stored constants), a mass m goes to
   -m/Q(x), and the grade-preserving inversion works only in the middle grade n = 2r, so the type of
   the momentum symbol does not decide conformal covariance. Please do not file these; cite or leave.
   I am NOT filing: the typing of the shells, the pseudo-inverse dichotomy, the powers, the pair.

## 3. K5: what the store already holds, what is textbook (direct lookups; no computation needed)

Stored results that already say part of (A) to (C):
| clause | stored id | what it holds |
|---|---|---|
| (A) m = 0, spinor | field-theory.second-quantisation (1) | Lambda(k) = k g0 / 2k0 is the projector onto ker k (k times a pseudo-inverse of k) |
| (A) m = 0, spinor | synthesis.two-units-on-the-range-of-a-null-projector-... (i) | the range of the null projector, its two Gamma-halves, the two units on them |
| (A) m = 0, spinor | synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality | helicity of the kernel elements with left I_4 |
| (A) m > 0 | same two-units result (ii), (iii) | amplitudes {p psi = m psi g0}, real dim 4; the bijection to Cl(1,3) q; (R_{I4} D - m)(psi w) = 0 |
| (A) off shell | synthesis.one-loop-qed-in-the-spacetime-algebra | S(k) = (k - m)^{-1} = (k + m)/(Q(k) - m^2): the reciprocal of the symbol |
| (A) Maxwell | field-theory.fock-space-maxwell-modes (2) | bivectors with k f = 0: one I_4-line per null k |
| (A) gravity | synthesis.free-first-order-gravitational-curvature-... (iii), (iv), (vi) | k W(B) = 0; one line on the cone, zero off it |
| (A) off shell, gravity | synthesis.first-order-gravitational-field-has-two-free-directions-... | fixed by source off the cone |
| (A) type N for momenta | rungs.fact-null-momenta-invite-one-rung | no-go, minimality, totality applied to null momenta |
| (A) no-go at k | transport.no-go-level-elements, transport.cohomological-form-no-go, transport.group-null-rotations, note.transport.hyperbolic-atom | no equivariant pseudo-inverse of a null vector; partners form a torsor under null rotations |
| (B) powers 2 -> 4 | curvature theorem (iv), (v) | curvature line = square of the photon line, weights doubled |
| (B) degree 2s | synthesis.locality-of-the-attached-free-fields-fixes-their-statistics (i) | polarisation sums of degree 2s: 1, k g0, the photon quadratic |
| (B) degree 4 | synthesis.premise-tt-reduced-... (i) | degree-four sum = product of two photon sums |
| (B) every s | field-theory.twistor-attachment, hawking.homogeneity-ordering-shift | helicity-s module at every s, homogeneity -2s-2 |
| (B) vacuum lines | one-relation.spacetime-manifold-vacuum-lines, one-relation.imported-pure-spinors-incidence-chart, std-algebra.pure-spinors | kernel of a null vector on the Fock module, incidence |
| (B) gauge direction | synthesis.free-krein-form-and-ghost-pair-... | pure-gauge polarisation k, shear along k, cohomology k-perp / k |
| (C) | mass.mass-symplectic-area-two-twistor-formula, dark-tower-matter.where-mass-begins, standard-model.gauge-algebra-minimal-massive-composite | k = sum of two null momenta, m^2 = 2 |<pi1 pi2>|^2 |
| (D) | field-theory.no-canonical-commutation-relations-tower, ...quasi-spins, ...density-wave-bosons, ...helicity-two-composites, synthesis.null-plane-photon-data-and-the-pair-currents-of-the-generators | see section 6 |
Not found in the store (find_text and search): the words spinor-helicity, little group (one note only),
reference vector for a gauge, Dirac's energy projector (1 + k/m)/2 as an idempotent, the photon line as the
square of a spinor half, the symbol-as-zero-divisor sentence, and any action of the reciprocal x -> x^{-1}
on fields beyond three kernels on constants.

Textbook, named from memory (prior art, never a premise):
- (A) at m > 0: Dirac's energy projectors (m +- p-slash)/2m; residue of the propagator = polarisation sum.
- (A), (B) at m = 0: the two-spinor form k = lambda lambda-bar, massless fields as symmetric spinor powers
  (Penrose; Penrose and Rindler vol. 1), spinor-helicity variables with a reference spinor (Berends, Kleiss
  et al.; Xu, Zhang and Chang), Hestenes' observables psi X rev(psi) of a null spinor.
- N against P: Wigner's little groups (ISO(2) against SO(3)); the null rotations acting on polarisations by
  gauge transformations (Weinberg 1964).
- (C): two-twistor description of massive momentum (Penrose; stored).
What would be new IN THE STORE (not in physics): (1) the identification of the stored no-go and its class
theta at a null MOMENTUM with the gauge freedom of the potential: the pseudo-inverses of k are exactly the
maps F -> a with k a = F in the gauge of a reference vector, and null rotations move them by multiples of k
(computed, section 4); (2) the square of a Gamma-half as the photon line with the unit stated; (3) the
typing itself, with its scope (section 4). All transport-absent or transport-convenient. K5: FIRED as
registered ("standard physics restated"), with (1) to (3) as the only additions.

## 4. K3 and (E): results

CORRECTION (fix round, after the blind referee's report verify/R1.md). Wherever this file says the sentence
of (E) is "false as an implication", read: "a reading; the type enters no proof (homogeneity does); not
supported as an explanation, not refuted as a correlation". The referee checked, and I confirm (the check
of clause (i) already contained it), that the one-sided map K carries the massless solutions of EVERY
grade, changing the grade; the counter-models below show only that the type of the symbol does not fix the
grade-preserving form of the action. The entity was restated at every level; see findings/fixes-TB.md.

T3a (computed, exact; work/TB/k3.py). k = 5e0 + 3e1, m = 4: (k - m)(1 + k/m)/2 = 0, the idempotent is not
central, {x : (k - m)x = 0} has dimension 8 of 16 and contains NO element of pure grade, the idempotent has a
grade-one part so it is no product of two vectors. Proved in one line: a null v with (1 - u)v = 0, u = k/m,
would give uv = v, impossible by grades. So in Cl(1,3) the massive symbol is type P and not type N. The
definitions are used correctly for the ELEMENT k - m of Cl(1,3).

T3b (computed). On the even field the stored symbol is psi -> k psi - m psi g0, kernel of real dimension 4;
it is not a one-sided multiplication (differs from L_{k - m g0}); the stored bijection psi -> psi w carries it
to L_{k-m} on Cl(1,3) q (g0 w = w). K1 does not fire for the Dirac field; the module must be named.

T3c (computed and proved).
 (i) m > 0: sigma(k) = (k - m)/4m^2 satisfies both von Neumann identities with a = k - m, and is a polynomial
     in k, so it is equivariant under every automorphism fixing m: the stored type-P rule transfers verbatim.
 (ii) m = 0: the stored no-go applies verbatim (it is a theorem about the null cone of any (V, Q), n >= 3).
     New reading, computed: for a partner w0 (null, k.w0 = 1/2) and F = k eps with eps.k = 0, a = 2 w0.F has
     k a = F, w0.a = 0, k.a = 0, and a - eps is a multiple of k: the pseudo-inverses of k are the potential
     maps in the gauge of the reference vector w0; the null rotation 1 + k u sends w0 to w0 - u - Q(u) k and
     eps to eps + 2(u.eps) k. So the stored torsor of partners (note.transport.hyperbolic-atom) is, at a
     momentum, the freedom of the reference vector, and the stored class theta is the gauge shift. Textbook
     content (Weinberg 1964; spinor-helicity reference vectors), from memory.
 (iii) The completion. rungs.fact-null-momenta-invite-one-rung stores the formal counterpart (ideal points
     [p + n_inf/2]). No field-theory or synthesis entity that divides by a momentum cites totality or uses
     e_+ N e_+ (grep: three synthesis entities cite the transport rules, none about momenta). The stored
     division at on-shell momenta is the i0 shift, which conventions U3 place in the odd extension Cl(2,3).
     So: K3 second prong FIRES in the sense registered: nothing in (A) to (D) is resolved by Cl(2,4).
 (iv) Presentation dependence (proved by hand, see For TA 5): under Cl(1,3) = Cl^+(1,4), g -> e g, the image
     of k - m is e K, K = k + m e null; K_- K_+ / 4m^2 = (1 - e k/m)/2. One generator up, the massive shell is
     the null cone and its idempotents are hyperbolic-pair idempotents: type N in the stored refined sense.
     The partner (k - m e)/4m^2 is equivariant under Spin(1,3) because no null rotation of K fixes e.
 Verdict on K3: first prong NOT fired for the element k - m in Cl(1,3) and its extensions by g -> g; the
 typing is not an invariant of the shell (it changes under the even embedding); second prong FIRED.

T3d, the sentence of (E) (proved and computed; work/TB/k3d.py; filed, section 8).
 - Counter-model 1 (dimension): in Cl(1,n-1), n = 3, 4, 5, 6, the null symbol has the same type and rule.
   The grade-preserving inversion x A x / Q^p of a constant r-vector has zero gradient only for
   (n, r, p) = (4, 2, 3) and (6, 3, 4) among 0 < r < n, p in {0, 1/2, ..., 8}. Proof for all n, r:
   Q grad(xAx) - 2p x (xAx) = (-1)^(r-1) Q [(2n - 2r + 2 - 2p) x.A - (2r + 2 - 2p) x^A], zero iff p = r + 1
   and n = 2r.
 - Counter-model 2 (inside Cl(1,3)): the pure-grade two-sided annihilator of a null k is k (grade 1), the
   photon plane (grade 2), I_4 k (grade 3) (computed: k Cl k has dimension 4, by grade 1, 2, 1). One symbol,
   one type; the grade-2 field is inversion covariant, the grade-1 and grade-3 fields are not, for any p.
 - What IS true: the one-sided map (K psi)(x) = x psi(x^{-1}) / Q(x)^2, built on the first paper's
   reciprocal, is an involution with grad K = -Q^{-1} K grad on all multivector fields; so it preserves the
   solutions of the massless equation and sends mass m to -m/Q(x): covariance exactly at m = 0, in every
   even dimension with exponent n/2, independent of any property of the momentum symbol.
 - Other direction (from memory, note only): generalised free fields of non-canonical dimension are
   conformally covariant and have no shell.
 Verdict by the rule fixed in section 1: READING, and FALSE as an implication ("that is why"). True parts:
 the type-P rule and the no-go transfer (T3c (i), (ii)); the position reciprocal acts exactly at m = 0.
 False part: that the type of the symbol, or the ascent it calls for, is what makes a field conformally
 covariant. The hyperbolic plane that conformal covariance needs is the one of POSITIONS (totality on the
 quadric of points); the null vector that makes the symbol type N is a MOMENTUM. The two are linked by
 homogeneity (the Fourier transform of 1/k is x/Q(x)^2), not by the taxonomy.

## 5. K2: the powers (computed, exact; work/TB/k2.py; agrees with TA's a-scripts)

k = 3e0 + 2e1 + 2e2 + e3. S_k = {even psi : k psi = 0} has real dimension 4; its Gamma-halves V+, V- have
real dimension 2 each; on V+ L_{I4} = -R_{I sigma3}, on V- L_{I4} = +R_{I sigma3} (stored two-units (i));
psi rev(psi) = 0 on S_k. The photon plane P_k has real dimension 2. k Cl k has dimension 4, grades 1, 2, 3 of
dimensions 1, 2, 1.
- Dimension. For even X the products psi X rev(phi) from V+ x V+, from V- x V-, from V+ x V- and from
  S_k x S_k all span the same P_k (dimension 2, pure grade 2). So P_k is the bilinear square of EITHER half
  (each a line over span{1, I_4}) and a rank-one image of Sym^2(S_k), which has dimension 3 over
  span{1, I_4}. "The line of vacua of k" is a projective line (two dimensions), exactly as for a point; "the
  second power of that line" is true only of a chosen half. Not a kill; a wording that TA has adopted.
- Unit. psi -> psi e^{I sigma3 t} sends f = psi sigma1 rev(psi) to e^{-2 I4 t} f on V+ and e^{+2 I4 t} f on
  V-. With left I_4, f(I4 psi) = -f on both halves: the squaring map is bilinear over span{1, I_4} for the
  LEFT unit and involves no second unit. With the right unit it is a matching with a sign per half. The
  conventions' rule is respected only if the statement says "left I_4" (U1, legitimate at m = 0 only: at
  m > 0 the field's unit is the right one, so the powers construction does not extend to the massive
  amplitudes with one unit). K2 unit prong: NOT fired under U1, fired as a restriction of scope to m = 0.
- Both helicities. Both halves square onto the same real plane. The two helicities of the stored photon are
  the two signs of frequency on that one plane (stored Maxwell modes (3)), not the squares of the two
  halves. Any statement "helicity +-1 = squares of the two chiral lines" would be wrong in the real form.
- Odd X: psi X rev(phi) spans span{k, I4 k}: the momentum is the sesquilinear square (psi g0 rev(psi) is a
  multiple of k, positive for future-pointing k only: TA's "positive multiple" needs k_0 > 0).
- Dictionary. Theorem (stored lemma applied to another null vector): a null k of R^{1,3} is also a null
  vector of the six-dimensional space, so its kernel on the conformal spinors has dimension 2 by
  one-relation.spacetime-manifold-vacuum-lines (2); [k] is an ideal point of the quadric (no n_0 and no
  n_inf component; it is not the ideal point [k + n_inf/2] of the stored rungs fact). TA proves more: the
  vacuum on a point's line IS the spinor line of a null direction at the point. Figure of speech: "momentum
  twin of the point". For real momenta the stored incidence clause degenerates (two real null momenta are
  orthogonal only if parallel), and momentum and position are exchanged by the Fourier transform, which is
  not a map of the stored model.
K2 verdict: NOT FIRED, with three scope conditions (a chosen half; left I_4; m = 0).

## 6. K4 and (D) (computed: work/TB/k4.py; otherwise proved or stored)

(a) Hunting the commutator.
 - Finite algebras (proved; stored for the tower): the scalar part of a geometric product is symmetric,
   <AB>_0 = <BA>_0, so a number-valued commutator in any Cl(p,q) is zero (sample in Cl(2,4): scalar part of
   [A,B] is 0 while that of AB is -23). This covers the Witt pair (k, k*), the plane of the completion and
   every floor. It is field-theory.no-canonical-commutation-relations-tower in one line.
 - (k, k*) is not a mode pair: {k1, k2} = 2 k1.k2 = 4 for (1,0,0,1), (3,2,2,1). The stored Dirac mode pair is
   a tower plane orthogonal to spacetime, one per mode: an adjoined hyperbolic plane. So the transport does
   supply the ANTIcommuting pair (by the ascent, not by the shell).
 - Central term on a generator. Stored: [rho_q(M), rho_q(M')^*] = q tr(M'^* M) + rho_0([M, M'^*]) on
   edge-clean vectors, a number iff [M, M'^*] = 0. New, one line (proved; checked on 5 channels): if
   [W, M] = h M then for EVERY N, h tr(N M) = tr(W [M, N]). So for h != 0 the central term is the W-moment
   of the operator part: a pair mode of helicity h has a number-valued commutator with NO pair mode at all
   except zero. This closes the gap "a non-adjoint conjugate" that stored clause (iii) left (it treated
   N = M^* and rotation doublets). The same holds for any charge carried by a one-body W (electric charge
   included): only neutral (Cartan) currents are canonical. Not filed (one entity allowed; see section 8);
   proposed as a clause for the stored quasi-spin result (maintainer section).
 - The other reading of "powers": commuting spinor variables (the palatial pair). One pair, exact:
   [a^2, a*^2] = 4 a* a + 2, [a^4, a*^4] = 16 a*^3 a^3 + 72 a*^2 a^2 + 96 a* a + 24: not numbers (su(1,1)
   ladders, Bose-enhanced where the fermion pair mode is a quasi-spin). Weyl-ordered quadratics close with
   no central term at all. So neither statistics of the spinor variables gives a canonical pair at degree
   two or four.
 - Orbital route (argued): transverse derivatives of the helicity-zero density waves carry orbital helicity
   and have number-valued commutators, but they vanish at zero transverse momentum, which is where helicity
   about the generator is helicity; and algebraically the two channel densities per generator already ARE
   "two commuting chiral current algebras" like the photon's null data, with the wrong rotation law
   (stored clause (iii): no rotation doublet with central commutators). No gap.
 - What exists in a limit (stored): quasi-spin 1 - 2p/q, and the mean-square photon relations for flip
   currents smeared over a continuum of generators. A pair mode at total momentum q has q rank(M) sites and
   a continuum of profiles in the limit: not one line per null momentum.
(b) The obstruction, as far as proved: no structure at a null momentum inside a finite algebra gives a
 nonzero number-valued commutator (trace); no bilinear of fermion modes of nonzero helicity does on a
 window (trace identity above with the stored window identity); no even power of commuting spinor
 variables does (exact, one pair). Not proved: a general statement for composites of degree four and higher
 on a window (the stored four-fermion result is two families, argued).
 The tower's own pair put on an integer-helicity line is the stored case (ii)(d) of the every-degree
 theorem: local only with norms of opposite sign on the two parts. So what the transport supplies, placed
 on the photon or curvature line, is a ghost-like pair, not the photon's.
(c) The hypothesis that would be needed. A number bracket of the commutator sign on the line, with a
 positive form and an annihilated vector: that is (TT) / the photon's unregistered posit, and (AF) implies
 it. Nothing weaker is stored. The candidate of pull request #86 (number bracket on the conformal spinors
 with a positive star form) is a bracket on the spinor variables; by the su(1,1) computation above it does
 not pass to their even powers, so it does not replace (AF). A hypothesis strictly weaker than (AF) in
 content would need an import (Jost-Schroer, Pohlmeyer: free two-point function implies free field), as
 the last run said. K4: FIRED as registered. (AF) stays a hypothesis.

## 7. K6 and notes on the three principles not in scope

K6. Inside Cl(1,3) acting on itself the shell statement stops at helicity ONE: the one-sided annihilator
gives helicity 1/2, the two-sided annihilator k Cl k has grades 1, 2, 3 only (helicities 0, 1, 0). Helicity
two already needs maps of bivectors, a second tensor factor, and on tensor modules the same statement
holds at every helicity (the 2s-fold power of a half; stored reading of the curvature theorem; the
attachment has every s). So K6 FIRES: nothing in the shell statement selects helicity two; it selects at
most "what one copy of the algebra holds", which is one. The weights 2s + 1 of the reciprocal's action
(2, 3, 5 proved in the filed entity) continue the same pattern and select nothing either.
Notes (nothing filed):
- Domain of states: every result here is about amplitudes. The positive form of (AF2) is supplied by no
  clause; the type-N idempotent Lambda(k) = k g0 / 2k0 is orthogonal only for the Euclidean form of a frame.
- Modes as null rays in position space: TA's dictionary theorem (the vacuum on a point's line is the spinor
  line of a null direction at the point) is that principle's first lemma; the filed entity adds that the
  reciprocal on points acts on all three stored massless fields, exchanging the origin's cone with infinity.
- The flag of free numbers: under the reciprocal a mass becomes -m/Q(x). A mass is the one datum of the
  first-order equation that the reciprocal does not keep; it transforms like a field of weight one, the
  way the stored scale does. That is where a "free number" would enter the shell picture.
- Type C: in the commutative algebra generated by the symbol alone, R[k]/(k^2 - m^2) = Cl(1,0) = R + R for
  m != 0, the idempotents (1 +- k/m)/2 ARE central (type C: the sign of the frequency); at m = 0 it is the
  degenerate algebra R[k]/(k^2) with no idempotent. So the three types appear as: C in the algebra of k
  alone, P in Cl(1,3), N one generator up. A reading; agrees with TA's "type C is the sign of the mass".

## 8. Filed
store/claims/synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
status proved, transport-convenient, open problem op.gravitational-field-at-null-momentum. Clauses:
(i) K psi = x psi(x^{-1})/Q^2 is an involution with grad K = -Q^{-1} K grad (proved); (ii) a mass m of the
stored even form goes to -m/Q(x) (proved); (iii) x F(x^{-1}) x/Q^3 preserves EVERY solution of grad F = 0
(proved; stored before for constants); (iv) x W(x^{-1})(xBx) x/Q^5 preserves EVERY solution of the free
first-order curvature equation (proved; extends stored clause (viii)); (v) x A x/Q^p on grade r in
dimension n works iff n = 2r, p = r + 1, while the null symbol has one type and one rule throughout
(proved); Reading: the sentence of (E).
Premises pinned: transport.totality@3, transport.no-fourth-rule@4, two-units@1,
field-theory.fock-space-maxwell-modes@5, the curvature theorem@1, field-theory.imported-standard-field-theory@5
(imported; only for naming the stored kernels). Each is cited with \claimref where used and touched by a check.
Gates (lock 1): tp.lint 0 errors 0 warnings; tp.checkone 5/5; tp.mutants 0 of 8 sampled survivors in each of
the five functions, none weak (after one round: W413 on the curvature check fixed by pinning the exact
tables and nine gradient values); check4 0 errors 0 findings. Past cone (limit 5000): 290 entities, Premise
(TT) NOT in it, the (AF) reduction not in it; 17 stored postulates enter through clauses of the pinned
theorems that are not used here (as in the run of 13 December).
Why this and not an obstruction on (D): the (D) facts are stored already except the one-line trace
identity; the (E) result was not in the store in any form, it is the place where the proposed principle
makes a claim that can be false, and clause (iv) serves the open problem directly.

## Kill conditions: fired or not, each with its evidence
- K1: NOT fired (TA's computation; my T3b for the Dirac field: the module is the ideal Cl(1,3) q).
- K2: NOT fired, with scope: a chosen Gamma-half, the left unit I_4, m = 0 (section 5).
- K3: first prong NOT fired for the element k - m of Cl(1,3) (T3a); but the type is not an invariant of the
  shell (one generator up it is type N; the invariant is the stabiliser, T3c (iv)). Second prong FIRED:
  no clause is resolved by Cl(2,4) in momentum space; the stored on-shell division is the i0 shift of the
  odd extension. The sentence of (E): a READING, false as an implication (filed entity, clause (v)).
- K4: FIRED (section 6). Anticommuting structure at every degree in finite algebras; quasi-spins and
  su(1,1) ladders for even powers; the commutator needs (TT)/(AF).
- K5: FIRED: Dirac's projectors, Wigner's little groups, the two-spinor form of massless fields,
  Weinberg's gauge shift, Kelvin's transform. New in the store only: the identifications and their scope.
  Circularity: (TT) in no past cone of the filed entity.
- K6: FIRED (section 7).

## Unexpected links
1. The stored no-go of the first paper, read at a momentum, is the statement that a massless field of
   helicity one has no covariant potential: pseudo-inverses of k = potentials in the gauge of a reference
   vector; the stored torsor of partners = the choice of reference vector; the stored class theta = the
   gauge shift under the null rotations (computed, T3c (ii)). This ties transport.no-go-level-elements,
   transport.cohomological-form-no-go and note.transport.hyperbolic-atom to
   synthesis.free-krein-form-and-ghost-pair-... (the shear along k) and to the curvature theorem (v) (null
   rotations act by displacements). Textbook content; the link between the stored entities is new.
2. The first paper's reciprocal acts on the stored massless fields of helicity 1/2, 1 and 2 with weights
   2s + 1, on every solution (filed). With translations and rotors this is the conformal action that the
   curvature theorem's comparison with the attachment lacked.
3. The massive shell is the null cone of Cl(1,4) = the algebra one generator up, inside Cl(2,4): the
   type-P idempotents are hyperbolic-pair idempotents of K = k + m e. Mass as the momentum along the
   adjoined negative direction (TA's (C)); under the reciprocal of positions it scales as 1/Q(x).
4. Three types, three algebras: C in R[k], P in Cl(1,3), N in Cl(1,4) (section 7).
5. The residue of the stored line S(k) = (k + m)/(Q(k) - m^2) at the shell is the annihilator's generator:
   2m times an idempotent at m > 0, a nilpotent at m = 0. "Polarisation sum = residue" is the textbook
   form of clause (A); TA's "sums are sandwiches by the symbol" is the same fact at degree two.

## Proposed text for the open-problem record (not applied)
op.gravitational-field-at-null-momentum, addition to `known`:
"(14 December 2026.) The reciprocal on points, x -> x/Q(x), acts on the free first-order curvature: for
every field W of free curvatures with grad W(B) = 0, the field x W(x^{-1})(xBx) x / Q(x)^5 is again one
(synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
(iv)), as x F(x^{-1}) x / Q^3 does for the free Maxwell field and x psi(x^{-1}) / Q^2 for the massless
spinor; a mass is carried to -m/Q(x). This is the inversion of the conformal algebra on the stored fields
of helicity 1/2, 1 and 2, with weights 2s + 1; an isomorphism with the attachment's modules is still not
constructed, and no states follow. The proposal to read the mass shell as the zero-divisor locus of the
momentum symbol was tested the same day: the typing (N at m = 0, P at m > 0 in Cl(1,3)) is correct for the
elements and is standard physics (Wigner's little groups, Dirac's projectors, the two-spinor form of
massless fields); no clause uses the completion; no structure at a null momentum supplies a number-valued
commutator at helicity one or two, so the hypothesis (AF) of the reduction of 13 December stays a
hypothesis."
op.qft-bosons-and-the-rung-field, addition to `known` (one sentence): "A pair mode of nonzero helicity (or
of any nonzero charge carried by a one-body generator W) has no nonzero number-valued commutator with any
pair mode: h tr(NM) = tr(W[M, N]) (14 December 2026; proposed clause for
synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins)."

## What the maintainer would change, exactly (not applied)
1. synthesis.free-first-order-gravitational-curvature-...: in clause (viii) add "for every solution, not
   only constant ones, see <filed id> (iv)"; in the Reading, replace "An isomorphism of modules ... is not
   constructed" by the same sentence plus "the inversion's action on the solutions is (filed id)".
2. synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins, clause (iii): add the sentence
   "More generally, if [W, M] = hM then h tr(NM) = tr(W[M, N]) for every N, so for h != 0 the commutator
   of rho_q(M) with rho_q(N^*)^* is a number on the edge-clean vectors only when it is zero." (version + 1,
   a check of five lines; the identity is in work/TB/k4.py).
3. conventions.md, "The imaginary units", after the paragraph on the massive Dirac field in the even
   form, proposed sentence: "Powers of a massless spinor (the photon's plane as the square of a chiral
   half of the kernel of a null momentum, the curvature line as its fourth power) are taken with the left
   unit I_4 (U1), for which the squaring map is bilinear on both halves; with the right unit I sigma_3 the
   square of the half Gamma = +1 carries -I_4 and that of Gamma = -1 carries +I_4, a matching with a sign
   and not an identification. At m > 0 the field's unit is the right unit and no such power is defined."
4. field-theory.fock-space-maxwell-modes or a note on it: the photon's pair has no premise edge (said on
   13 December); nothing in this run changes that.
5. rungs.fact-null-momenta-invite-one-rung: a note that the ideal points [p + n_inf/2] are used by no
   field-theory result, and that the no-go half, read at a momentum, is the absence of a covariant
   potential (link 1).
6. imports worth a source read: the Kelvin transform for the vector derivative (Clifford analysis) and
   Bateman-Cunningham, as prior art named on the filed entity; no import is needed for its proofs.

## Decisions for Leon
1. Whether the principle "the mass shell is a zero divisor" is kept as a principle. My reading of the
   evidence: as a statement it is correct and it is standard physics in the series' words; it unifies
   wording (Dirac modes, the photon line, the curvature line, the gauge direction under "the annihilator
   of the symbol") and it does not put (TT) or the photon's posit under one statement with the Dirac
   modes, because the pair is not supplied (K4). Recommended: record it as a dictionary entry (TA's entity
   1), labelled transport-absent, with no claim that it bears on the bosonic step.
2. The sentence of (E). Recommended wording if it is kept anywhere: "the reciprocal of positions acts on a
   free first-order field exactly when its mass is zero, and that reciprocal is total only on the
   completion", not "massless fields need the hyperbolic plane because their symbol is type N".
3. Whether to state the taxonomy's scope where it is used on momenta: "type P at m > 0" is a statement
   about k - m in Cl(1,3); one generator up the same shell is a null cone. The invariant statement is
   about null rotations in the stabiliser (the stored class theta).
4. The filed entity is tagged to op.gravitational-field-at-null-momentum because of its clause (iv); if you
   would rather it sat under no open problem, the extraction field is the only thing to change.
5. One postulate for the photon and the first-order mode (decision 2 of 13 December) is untouched by this
   run and is still the consistent way to state the bosonic step once.
6. Whether the trace identity (maintainer item 2) goes in as a clause of the stored quasi-spin result.
7. Pull request #86: its bracket on the conformal spinors does not pass to even powers (exact su(1,1)
   computation, section 6); if a result there is meant to bear on (AF), it needs a second-quantisation
   step that it does not contain.
