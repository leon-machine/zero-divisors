# attack-FB (cluster F, angle B): harmonics for J3, and the attack on the running of the curvature couplings

Run 2026-12-30-decidable. Problems: op.helicity-per-boundary-mode (task 1), op.curvature-coupling-across-subjects
(task 2, adversarial on FA's target). Status of this file: routes and kill conditions written BEFORE any
computation (section 0 to 2); results are appended below them and labelled proved / computed / argued /
conjectured.

## 0. Orientation (direct lookups, no computation)

Stored and used as premises:
- SPH = synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1: Fischer split, dim
  H_l = 2l + 1, sphere mean, orthogonality of degrees, and (v) density of the finite sums of harmonics in C(S^2)
  and L2(S^2), proved there with a Landau-kernel Weierstrass theorem. So the store DOES hold the density of
  polynomials on the two-sphere.
- HODGE = synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1: surface gradient, divergence,
  curl, quarter turn *b = b I3 x, Green, (iii) no tangent field with zero divergence and curl, (iv) split of
  polynomial tangent fields, (v) smooth split, (vi) orthonormal channel basis.
What is cited from memory (the target):
- (SH), named in synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (viii) and as the
  spinor half of (C1) in synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional: "the
  eigenfields of the sphere operator T~ span the square-integrable even fields on the sphere", with
  T~ Phi = gamma^0 gamma^1 (K Phi) gamma_0, K = gamma^2 (d_theta + cot(theta)/2) + gamma^3 d_phi / sin(theta),
  in the polar-frame gauge of the static Schwarzschild field.
- (C1) of synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional: "symmetric tensor
  fields on the sphere decompose into even- and odd-parity tensor harmonics, complete in l and m, and by the
  rotational symmetry of the background the radial equations do not depend on m, so the axisymmetric
  representative suffices". The record reduces it to: no nonzero transverse trace-free symmetric field on the
  sphere, and the reduction to the axisymmetric form.
Related, not premises: synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials (the
monogenic Fischer decomposition in dimension six, with completeness left as classical background (CA1), (CA2)).

## 1. Task 1: routes, choice, kill conditions

### (SH), spinor harmonics
- Route S1 (the record's lead): monogenic polynomials of Cl(3,0). In the gauge in which the frame is constant
  (the fields are then functions on the sphere with values in the even subalgebra of Cl(1,3), which is Cl(3,0)),
  the sphere operator should be a function of the bivector operator x ^ grad. For a harmonic polynomial h of
  degree k with multivector values, h = P + x Q with P = h - x grad h/(2k+1) monogenic of degree k and
  Q = grad h/(2k+1) monogenic of degree k - 1; x ^ grad = -k on M_k and k + 1 on x M_{k-1}. Completeness is then
  SPH(v) applied to the eight components. Needs: the rotor that carries the polar-frame gauge to the constant
  frame, and the exact form of T~ there. Fails if T~ is not a function of x ^ grad and algebraic involutions.
- Route S2: rotor lift to the three-sphere (spinor harmonics as restrictions of polynomials on the rotor
  group). Needs density of polynomials on the three-sphere, which the store does not hold (SPH is for the
  two-sphere): would fire KF3. Not chosen.
- Route S3: split a multivector field on the sphere pointwise into functions and tangent fields and use the
  stored channel bases of SPH and HODGE; diagonalise T~ on the finite blocks. Longer algebra, same analytic input
  as S1. Fallback.
Choice: S1. It is the shortest and its only analytic input is SPH(v), which is stored.

### (C1), tensor harmonics
- Route T1 (two applications of the stored split): a trace-free symmetric tangential field h is a linear map
  c -> h(c) from constant vectors to tangent fields. Its divergence is a tangent field, split by HODGE(iv),(v).
  The tensor harmonics are Z_Y = 2 Hess_S Y - (Delta_S Y) id and its quarter turn; if div_S Z_Y is a multiple
  of grad_S Y vanishing only at l = 1, the divergence of h is matched and the remainder is transverse and
  trace-free. Lead for the remainder: for constant c, the tangent field h(c) of a transverse trace-free h has
  zero divergence, and its curl is minus the divergence of (*h)(c) with *h again transverse and trace-free; so
  HODGE(iii) kills h(c) for every c. If this stands, "no transverse trace-free field" is a corollary of
  HODGE(iii), with no Weitzenbock identity and no Riemann-Roch.
- Route T2: spin-weighted functions (the trace-free symmetric fields as sections of the square of the tangent
  line, raised from the scalar harmonics by two edth operators). Equivalent content, more machinery.
- Route T3: Bochner identity, integral of |grad h|^2 + 2|h|^2 = 0. Needs the covariant derivative of tensor
  fields on the sphere in the extension formalism; longer.
Choice: T1.
The clause "the axisymmetric representative suffices": route A1, the reproducing kernel of H_l: the rotated
copies of the axisymmetric harmonic span H_l (uses only SPH(ii),(iv) and the invariance of the area measure);
what it needs beyond harmonic analysis is the rotation covariance of the linearised equations, to be looked
up in the store and named if absent.

### Kill conditions registered before computing
- KF3 (orchestrator's): completeness needs an analytic fact the store does not hold. Name it.
- KB1: carried to the constant frame by the rotor, the stored T~ is NOT plus or minus (x ^ grad - 1) composed with
  an algebraic involution (exact test on generic jets), or the gauge map is not a pointwise isometry of the even
  fields. Then (SH) as stored is not the statement about monogenics.
- KB2: for some k <= 5, dim M_k differs from 8(k + 1), or H_k (x) Cl(3,0) is not M_k (+) x M_{k-1}, or the two
  summands are not orthogonal on the sphere.
- KB3: div_S Z_Y differs from -(l - 1)(l + 2) grad_S Y on some harmonic of degree <= 4; or a nonzero polynomial
  trace-free symmetric tangential field of low degree has zero divergence; or the count of polynomial trace-free
  fields of degree <= N differs from the count of tensor harmonics.
- KB4: the store's use of (C1) or (SH) needs a clause these routes do not reach (then say which and leave it
  cited).

## 2. Task 2 (attack on FA's target): routes and kill conditions, before reading FA

FA's target: the one-loop running dX/dt = L X of the departure X of the four curvature couplings of the linear
rung field from the conformal point, on the stored content.
- Attack A1 (is "fixed at one loop" a property of the scalar loop only?). The scalar loop has E containing
  (xi - 1/6) R, so its R phi^2 divergence is a multiple of the departure by construction. A fermion loop and a
  gauge loop each produce an R phi^2 divergence that is NOT a multiple of xi - 1/6 taken alone; the conformal
  point is fixed only if that inhomogeneous term is exactly one sixth of the same loop's renormalisation of the
  kinetic form. Test with the stored heat-kernel Fact (synthesis.imported-heat-kernel-coefficients-and-
  background-field-gauge (i)): fermion loop, ratio of the R M^2 term to the (dM)^2 term; gauge loop at gauge
  parameter one, ratio of the direct R m_A^2 terms (vector and ghost) to the mixed-block kinetic term.
  Kill condition KB5: one of the two ratios is not 1/6 (then the conformal point is NOT fixed on the full
  content and FA's KF2 fires for a reason FA may have missed).
- Attack A2 (a gauge trap). The stored running hypothesis (L) of synthesis.one-loop-closure-of-the-rung-field-
  d-term-action-and-the-two-family-couplings has its gauge terms "in Landau gauge" (gamma = Y_2 + 3 g^2 t t),
  while the record's convention for the induced coefficient is gauge parameter one. Mixing a Landau-gauge gamma
  with a Feynman-gauge direct term gives a spurious inhomogeneous term. Check FA's bookkeeping.
- Attack A3 (the tree value). What says zero: read synthesis.tree-level-curvature-couplings-stay-blue-at-the-
  isotropic-kasner-point (ii) and the record. Test whether "zero" is stable under the running FA derives, and
  whether the stored dictionary gives the conformal value for a scalar of weight -1.
- Attack A4 (the form of the conformal point with a running kinetic form). Clause (iv)(b) of the one-loop
  closure result: with both family couplings the kinetic form itself acquires a Re(z-bar Q(dc)) part. The
  conformal locus is "curvature form = one sixth of the kinetic form", not a fixed point in the four numbers
  unless the field is re-normalised, and the stored result says that re-normalisation does not preserve Q(c).
- Attack A5 (does the tilt's scalar exist before the descent). Read the record of op.primordial-spectrum and the
  note on hypothesis (P1).
Kill condition KB6: Y_2 has no Q-component on the stored content (then the couplings to Re Q, Im Q are not
generated from the tree reading and A3's instability claim is empty for them).


## 3. Task 1: what was established (written after the computations)

Scratch: work/FB/spinor_scratch.py, gauge_scratch.py, tensor_scratch.py. Kill conditions: KB1, KB2, KB3 did not
fire; KF3 did not fire on the chosen routes (it would fire on route S2, which needs density of polynomials on
the three-sphere); KB4 fired in one named clause (below).

### Filed 1: synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness
(status proved; premise SPH@1 only; 5 check functions; lint, checkone, mutants, check4 clean)
- (i) every multivector-valued harmonic of degree k is P + x Q, Q = grad h/(2k+1), P = h - x Q, both monogenic;
  dim M_k = 8(k+1). PROVED.
- (ii) x ^ grad is tangential, symmetric for the sphere mean of <A^dagger B>_0, equal to -k on M_k and k + 2 on
  x M_k. PROVED.
- (iii) the restricted spaces M_k, x M_k are mutually orthogonal and complete in the continuous and in the
  square-integrable fields on the sphere. PROVED. Analytic fact used: SPH(v) (density of the finite sums of
  spherical harmonics in C(S^2) and L2(S^2)), which the store holds as a derived result; plus the polar form of
  the area measure and its rotation invariance (already background of SPH and HODGE).
- (iv) the stored sphere operator T~ of the polar-frame gauge is, in the constant frame reached by the rotor
  R = exp(-phi sigma_2 sigma_3/2) exp(-theta sigma_1 sigma_2/2), exactly (1 - x ^ grad) after the grade
  involution. PROVED (hand derivation, and independently by an exact computation on all first-order jets, which
  is a complete proof for first-order operators).
- (v) spinor harmonics: eigenvalues +-(k+1), multiplicity 8(k+1) each, orthogonal, complete, and no other
  eigenfield is continuously differentiable in the constant frame; zero is not an eigenvalue. PROVED. This is
  (SH).
- (vi) left multiplication by x (in the polar gauge: by gamma^0 gamma^1) commutes with the operator and splits
  each eigenspace into halves of dimension 4(k+1): the bases of the two radial movers. PROVED.

### Filed 2: synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness
(status proved, with one clause's application labelled argued in the statement; premises SPH@1, HODGE@1;
7 check functions; lint, checkone, mutants, check4 clean)
- (i) surface divergence and quarter turn of a trace-free tangential symmetric field h, taken value by value on
  constant vectors; div_S *h = * div_S h; Hess_S. PROVED.
- (ii) Green: int <h, Z_f> = -2 int (div_S h).grad_S f; div_S h has no degree-one part. PROVED.
- (iii) Z_Y = 2 Hess_S Y - (Delta_S Y) P has div_S Z_Y = -(l-1)(l+2) grad_S Y; norms 2(l-1)l(l+1)(l+2); the two
  parities orthogonal. PROVED.
- (iv) no transverse trace-free field on the sphere: for constant c, h(c) has zero divergence and zero curl,
  and HODGE(iii) kills it. PROVED (three lines; the record had this as "argued, cited from memory").
- (v), (vi), (vii) polynomial, smooth and L2 completeness of Z_Y, *Z_Y, l >= 2; the full list of channels of a
  symmetric field (seven even, three odd per (l, m), l >= 2). PROVED. Analytic facts used: those of SPH and
  HODGE only (SPH(v); HODGE(iii), (iv), (v) with its rapid-decay bounds).
- (viii) the axisymmetric representative: the axisymmetric harmonics of degree l form a line, their rotated
  copies span H_l, the constructions commute with rotations. PROVED. Its use for "the radial equations do not
  depend on m" needs the rotation covariance of the first-order equations about the static Schwarzschild field
  in the stored polar-frame gauge: ARGUED from clauses (e), (f) of obj.synthesis.gtg-flat-spacetime-gauge-fields,
  not proved. This is where KB4 fired: (C1) as worded in the store has a physics clause that harmonic analysis
  does not reach.

### What J3 version 5 still assumes after these two results
1. Its only premise content, unchanged: each partial-wave channel of each massless bosonic field on the horizon
   IS the corresponding harmonic combination of boundary-mode densities (one system, not two isomorphic ones),
   on the neutral sector.
2. In its supporting text, what is still not a theorem: (M), the form of the Maxwell flux on the horizon
   (argued); for spin 2 no isomorphism at all (the horizon flux of the spin-2 channels is not stored); the
   convergence of the summed Regge-Wheeler displacement for a full field; the implication from the vacuum
   equations to the Zerilli equation off oscillating channels (sample points); l = 0, 1; charts regular across
   the horizon; the weak-closure step of the KMS property and the charge-lattice statement (both argued).
3. Newly named by this work, small: (a) the rotation covariance of the first-order equations (the last clause
   of (C1)), argued; (b) the domain on which the spinor eigenfields are all eigenfields (continuously
   differentiable in the constant frame), which the stored statements did not name; (c) the Hermitian structure
   and unit of the transverse space K of the current-boson result's clause (viii), which is that result's and
   is compatible (each eigenspace is stable under right multiplication by the even elements).
No longer cited from memory: (SH) and the harmonic-analysis content of (C1).

## 4. Task 2: the attack on FA's target, results

Read FA's findings and draft entity midway (synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-
linear-rung-field-about-the-conformal-point). I file nothing on this problem. Scratch: work/FB/attack_ratios.py.

Verdict: FA's central claims survive every attack I could mount; four scope fixes are owed.

A1 (is "fixed at one loop" only a property of the scalar loop?). No: it holds for the scalar, Weyl and gauge
loops together, and for the last two only when the static and the kinetic logarithm are both taken. KB5 did
not fire. Independent routes, not FA's: (a) Weyl loop from the stored heat-kernel Fact (i): with
E = -R/4 - M^2 - gamma.dM the coefficient of R M^2 is (-60 + 90)/360 = 1/12 and of (dM)^2 is 1/2, ratio 1/6, the
conformal ratio (COMPUTED, exact). (b) Gauge loop in a different gauge fixing from FA's (the background gauge
that cancels the first-derivative mixing, gauge parameter one): vector block (1/2)(1 - 4/6) = 1/6, ghosts 1/6,
mixed block 2 per g^2 (d phi . C d phi): ratio (1/3)/2 = 1/6 (COMPUTED by hand, exact arithmetic in the script;
the block operator itself is from memory, not stored: this is FA's KF1). (c) First column of L by the Laplacian
of the quartic on the eight components: 24(k1 + k2) + 16 k3 + 8 k10, 24(k1 - k2), 12(k4 + k6); at the D-term
point 3/2 g^2 + 1/2 g'^2, and with the gauge term -(3 g^2 + g'^2): agrees with FA's clauses (v), (vi)
(COMPUTED). These agree with the two-doublet mass-parameter running as I remember it (from memory, not looked
up). So with two doublets, gauge loops at gauge parameter one and both family couplings the conformal point is
fixed at one loop. It is a one-loop statement: beyond one loop an inhomogeneous term is expected (from memory,
not looked up; FA should say "at one loop" wherever the fixed point is used).

A2 (the gauge trap). Not sprung: FA computes the kinetic logarithm at gauge parameter one (2 sum g^2 t t) and
shows that with the mixing term it reproduces the Landau 3 of the stored (L). ARGUED on my side from FA's
identity, which I re-derived by gauge invariance of V: (t phi).V''(t phi) = -grad V.(t t phi).

A3 (what says the tree value is zero and not conformal). Three things, none a theorem: the stored actions have
no curvature term (minimal coupling of the imported Einstein-Cartan Fact; the D-term action); the third,
field-space, reading of the mass-weight dictionary gives 0; and decision 10 of 9 November 2026. The first
dictionary reading gives -w/6, the conformal value at w = -1, but the store says the rung field's modes sit on
the principal series, where that reading is complex, so it is not available for them
(synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point, (ii) and technical level).
What FA's theorem adds, and the store does not yet say: "all four zero" is not a scale-independent statement.
It can hold at one renormalisation scale only, the store names no scale, and the induced coefficient "B = 8 on
the content" is then 8 at that scale and between 7.1 and 9.7 over the range (FA's computed figures). The
conformal value is the only reading that is scale-independent at one loop. With both family couplings the
couplings to Re Q and Im Q are generated from the tree reading (slope -4 z/(16 pi^2); my estimate before
reading FA agreed in size and source: one sixth of the Q-part of Y_2). KB6 did not fire.

A4 (the kinetic form). Answered by FA in clause (v) (the departure is the curvature form less one sixth of the
kinetic form). Residual point for the referee: FA's link "conformal doublets remove the mixing with the
first-order field" is a statement at the stored tree vacuum in the canonical components. With both family
couplings the one-loop kinetic form has a Re(z-bar Q(dc)) part and the vacuum leaves alpha = 0 (stored closure
result, (iv)(a), (b)); at the conformal locus the mixing of a massless direction n is one sixth of the kinetic
pairing of n with the vacuum value, which the Q-part makes nonzero for the normal pair (Q(n, c_0) = -lambda/2).
ARGUED, first order in z; it weakens that link, not FA's theorem.

A5 (does the tilt's scalar exist before the descent). Not on the stored content. (1) The fit lives on a
contracting Kasner stage before the descent, hypothesis (P1), which was retired as a premise on 28 December
2026; the series keeps no stage before the radiation field (decision of 20 December; record of
op.primordial-spectrum). (2) The dating's reading takes the stage before the descent as pre-metric: no
curvature scalar, so no curvature coupling to speak of. (3) Among the stored Kasner points a coupling acts
only at the isotropic point, which exists with the wall's massless scalar as source; the fitted field is a
spectator there, and no stored result puts the rung doublets on that stage. (4) FA's range, weak scale to the
stored ceiling, is the range below the descent; a stage before the descent is above it, where the content is
not the stored one. So FA's clause (viii) answers the question on the range where the question is defined, and
the open-problem item "identify the scalar of the tilt fit" is about a stage the series no longer holds.
Extra line, ARGUED and not filed: if a doublet-like scalar had its coupling in the window at one scale, the
one-loop running would move it by X a ln(k2/k1)/(16 pi^2), with X about 1.37 and a = L_NN; over the eight
e-folds of observed scales that exceeds the window's width 0.0256 unless |a| < 0.37, against a about 3.9 at the
weak scale; the index would run by about -0.0086 a per e-fold (identification of the renormalisation scale
with the exit scale assumed; the measured running from memory).

Scope fixes owed by FA's draft (for the fix round):
- F1: clause (viii) should name its branch: quartics at the D-term point, on which FA's own flow has
  k1 = k2 < 0 above about 6.6 TeV; and the stored transmutation branch reaches strong coupling between 0.7 and
  4.1 TeV (synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch),
  so there the flow is not valid up to the ceiling. The window conclusion rests on the sign criterion (vii),
  which should be said to be what carries it.
- F2: the Reading should say that the tilt's stage is (P1), retired, and lies outside the range.
- F3: "fixed" should read "fixed at one loop" throughout; hypothesis (Z) is about logarithms only (the stored
  Krein-quartet result shows the quadratic term is regulator dependent).
- F4: the link to op.einstein-from-the-field-theory should carry the qualification of A4.

## Unexpected links

1. HODGE(iii) is stronger than its use so far: contracted with constant vectors it kills transverse trace-free
   fields of rank two. The same contraction lowers the rank of a symmetric trace-free tangential field of any
   rank by one, so an induction on the rank should give the completeness of the harmonics of every helicity
   (CONJECTURED, not attempted): the lift for any spin from the two stored results.
2. synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials holds the same monogenic
   decomposition in dimension six and leaves completeness and the "whole spectrum" claim as classical background
   (CA1), (CA2). The two arguments used here are dimension-free: density of polynomials (the SPH proof by the
   Landau kernel does not use the dimension) and "a symmetric operator with a complete orthogonal family of
   eigenspaces has no other differentiable eigenfields". So (CA1) and (CA2) of that result look dischargeable in
   the same way (ARGUED; a decision whether to queue it).
3. The spinor eigenvalues are +-(k+1), never zero, and the lowest space has 8 real dimensions per sign, 4 per
   radial half: for one Weyl field that is the pair m = +-1/2 of the shell j = 1/2, the count the record gives
   for the alternative per-shell reading of the arrays.
4. Cluster F to op.einstein-from-the-field-theory: see A4. The plane xi_8 = xi_9 = 0, which removes the stored
   counter-model, is kept by the one-loop flow only at the conformal locus or with one family coupling, and the
   conformal locus is defined with the running kinetic form.
5. Cluster F to op.primordial-spectrum: the one-loop running turns a fitted curvature coupling into a running
   index (A5, last paragraph); any future use of the tilt window has to say at which scale the coupling is read.

## Proposed text for the open-problem record

op.helicity-per-boundary-mode, `known`, dated paragraph:
"(30 December 2026.) The two harmonic-analysis facts that J3 still cited are derived in geometric algebra from the
two stored results, without import. Spinor harmonics: in the frame that is constant on flat space the sphere
operator of the Dirac field is $1 - x \wedge \nabla$ after the grade involution; every multivector-valued
harmonic of degree $k$ is $P + xQ$ with $P$, $Q$ monogenic; the eigenfields are the restricted monogenics and
$x$ times them, eigenvalues $\pm(k + 1)$ with multiplicity $8(k + 1)$, orthogonal and complete by the stored
density of polynomials, and no other eigenfield is continuously differentiable in the constant frame
(\claimref{synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness}); so
(SH) is proved. Tensor harmonics: a trace-free symmetric field on the sphere, taken as a map from constant
vectors to tangent fields, has no transverse part, by the stored absence of harmonic tangent fields applied to
each value, and the fields $Z_{Y} = 2\,\mathrm{Hess}_{S}Y - (\Delta_{S}Y)P$ and their quarter turns, $\ell \ge 2$,
are an orthogonal basis, with $\mathrm{div}_{S}Z_{Y} = -(\ell - 1)(\ell + 2)\nabla_{S}Y$
(\claimref{synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness}); so (C1) is proved in
its harmonic-analysis content, including that every harmonic of degree $\ell$ is a sum of rotated copies of the
axisymmetric one. What stays argued in (C1) is the rotation covariance of the first-order equations about the
static field. J3 (version 5) is unchanged in content: the realisation of the field channels by the densities.
Still not theorems in its support: (M); the spin-$2$ horizon flux; the convergence of the summed Regge-Wheeler
displacement; the off-channel implication to the Zerilli equation; $\ell = 0, 1$; regular charts.
Transport-absent."
In `attack`, first item: replace "(C1) for tensor harmonics (...argued, cited from memory); (SH) for spinor
harmonics (a lead, argued and not attempted...)" by "Done (30 December 2026): (SH) and the harmonic-analysis
content of (C1) are derived; what remains of (C1) is the rotation covariance of the first-order equations
(argued)". Add `entities`: the two new ids. Status stays partial (success clause "J3 proved at the horizon" is
not met: the realisation is a premise).

op.curvature-coupling-across-subjects (in addition to whatever FA proposes): "(30 December 2026, on the
readings.) The stored tree reading of the doublets' four couplings, all zero, rests on the stored actions having
no curvature term, on the field-space reading of the dictionary and on the decision of 9 November; it is a
statement at one renormalisation scale, which the store does not name, since at one loop only the conformal
value is kept by the running. The tilt window belongs to hypothesis (P1), retired on 28 December 2026, a stage
before the descent and so outside the range, weak scale to ceiling, on which the content is stored; the item
'identify the scalar of the tilt fit' is conditional on (P1)."

## What the maintainer would change, exactly

1. Accept the two entities (both pass lint, checkone, mutants and check4; no assumes edge; no import).
2. Dated notes, statements unchanged:
   - synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon, clause (viii): (SH) is proved by
     the spinor result, clauses (iii) to (vi); the eigenfields are those regular in the constant frame.
   - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional: the spinor half of (C1)
     likewise; with the note of 4 December all of its (C1), (C2) are then derived.
   - synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional,
     synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations,
     synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two: (C1) is proved in its
     harmonic-analysis content by the tensor result, clauses (iv) to (viii); its covariance clause is argued.
3. hawking.joint-j3-s-wave-reduction: reword "the tensor and spinor harmonic completeness (C1), (SH) cited" at
   the formal, technical, lay and one-liner levels (a premise's text: Leon's decision, see below).
4. store/open_problems.yaml: the texts above. No reference entry was appended to store/references.yaml (prior
   art is cited from memory in the notes and flagged).

## Decisions for Leon

1. Accept the two derived entities and repoint (SH) and (C1) as in the list above; reword J3's supporting text
   (version 6 to 7, a restatement that narrows nothing in the premise itself).
2. The covariance clause of (C1) (the radial equations do not depend on m): leave it argued, or queue a short
   derivation of the rotation covariance of the first-order equations about the static field in the polar-frame
   gauge. I recommend queuing it: it is the last cited piece of (C1) and should be short.
3. Whether to queue the discharge of the classical background (CA1), (CA2) of the five-sphere spectral result by
   the same two arguments (link 2).
4. From the attack on FA: the stored tree reading "all four zero" needs a scale, or a sentence that it is
   scale dependent (B = 8 at that scale only). Recommend the sentence, with the weak scale as the stated scale.
5. From the attack on FA: whether the item "identify the scalar of the tilt fit" stays in the record now that
   (P1) is retired; recommend marking it conditional on (P1).
6. Prior art cited from memory in the two entities' notes (Delanghe, Sommen and Soucek 1992; Camporesi and
   Higuchi 1996; Regge and Wheeler 1957; Zerilli 1970; York 1973): none is a premise; whether to look them up and
   add reference entries is the maintainer's routine choice.
