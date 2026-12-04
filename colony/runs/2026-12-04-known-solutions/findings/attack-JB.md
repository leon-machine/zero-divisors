# attack-JB (cluster J, angle B: cross-pollinating and adversarial)

Target: op.helicity-per-boundary-mode (joint J3, hawking.joint-j3-s-wave-reduction v4, postulate).
Assignment (RUN.md): attack JA; check the spin-2 and even-parity channels the record mentions.
Status of this file: written before any computation (routes, choice, kill conditions), then kept current.

## Orientation (direct lookups, 4 December)
- J3 v4 has three parts: (a) the current-boson identification ("the current boson of the s-wave theory is each
  partial-wave channel, l >= |s|, of each massless field of helicity s"), (b) the partial-wave lift, (c) the
  channel reduction, kept as premise for even-parity spin 2 only.
- (c) is derived for every spin in three stored results, GIVEN classical facts cited from memory:
  completeness of spherical and spinor harmonics and the exact/co-exact split (spins 0, 1/2, 1), and for spin 2
  (C1) completeness of the tensor harmonics plus "the axisymmetric representative suffices", (C2) reachability of
  the Regge-Wheeler gauge for l >= 2. (C3) was proved on 18 November.
- The store already holds the adversarial facts about (a): pair currents of light-ray arrays have helicity 0 or
  +-1, never +-2, and only helicity-zero ones are canonical
  (synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free v2,
  synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins,
  synthesis.helicity-two-composites-of-light-ray-fermions-on-a-generator-and-off-the-null-plane); J3 v3 already
  records that the identification is not one array tower per helicity channel. The exact commutation relations of
  the currents on finite windows are stored (singularity.bosonisation-bridge-s-wave-sector v8), with Frenkel-Kac
  as an imported Fact (hawking.imported-s-wave-bosonic-sector-external).

## Routes
R1 (the record's own, spin 2): make (C2) a theorem in Gauge Theory Gravity. A first-order field k_mu has 16
   components; the rotation gauge removes 6 algebraically (B = (1/2) g^mu ^ k_mu), a displacement in the channel
   removes 3 (even) + 1 (odd) algebraically when l >= 2. Delivers: (C2) with uniqueness and explicit formulas, the
   exact reason it fails at l = 0, 1 (the trace-free angular harmonic vanishes), and so the residue of the
   channel-reduction clause for spin 2 becomes (C1) alone. Needs: the gauge freedoms of the stored GTG object
   (clause (e)) and the stored Schwarzschild field. Fails if: the stored Regge-Wheeler representative (which is
   not rotation-symmetric: k_t has a gamma_1 part and k_r no gamma_0 part) is not reached by a displacement and
   one rotation, or reaching it needs an integration (then reachability depends on boundary conditions).
R2 (from another subject: the composite/Weinberg-Witten and quasi-spin results): show the standard solution of
   RUN.md (bosonisation) does not reach J3's clause (a) for s != 0, because the abelian current of a light-ray
   channel is invariant under rotation about the ray (spin weight 0, partial waves from l = 0) while a helicity-s
   channel has spin weight s (l >= |s|). Delivers: a scope statement. Already largely stored (see above); filing it
   would duplicate. Kept as an attack on JA's wording, not as an entity.
R3 (my own): the transverse density. On the horizon the four-dimensional field's currents have a Schwinger term
   proportional to delta^2(0) in the angles; "per light ray" needs a discretisation of the sphere, and the
   partial-wave lift of currents is canonical only if the discrete harmonic transform is unitary. Delivers: a
   precise statement of what "partial-wave lift" can mean for currents. Needs a fixed discretisation (fuzzy
   sphere), which the store lists as not attempted. Too far from stored objects for a proved entity today.

## Choice
R1 as the one derived entity (strong, exact, closes a cited fact by proof). R2 and R3 are used to attack JA and
are reported as argued remarks only. (C1): import if a source is verified in this session and JA has not
imported the same fact; otherwise pin JA's import or leave as decision.

## Kill conditions (registered before computing)
- KJB1: the gauge change to the stored Regge-Wheeler form needs solving a differential equation (not algebraic)
  for l >= 2. Then (C2) holds only with boundary conditions and the residue is that condition.
- KJB2: the displacement that reaches the gauge is not unique in the channel for l >= 2 (a residual gauge
  freedom the stored master-function bijection would then have to quotient by).
- KJB3: the stored closed forms use a representative that no rotation gauge reaches from the symmetric one
  (the difference k - k_RW has a nonzero symmetric part after the displacement).
- J1 (run): the current-boson identification needs a state or normal-ordering choice the store does not fix.
  My test of JA: is the Schwinger coefficient they prove independent of the state within the class the store
  fixes, and which class is that (vacuum on the ray, the (Q) state on the array, the tracial state where the
  stored fluctuation form is zero)?

### Resumed (second JB agent, Claude Opus 5.5, continuing the Fable 5.2 draft)
- The draft check work/JB/check.py (seven functions) runs clean in 4 s. It covers: (i) pure-gauge first-order
  Ricci vectors vanish; (ii) B = (1/2) g^mu ^ k_mu; (iii), (iv) channel-function changes under a displacement;
  (v), (vi) reach of the stored even and odd representatives with one displacement and one rotation, uniqueness;
  (vii) l = 0, 1 leftovers.
- KJB1 NOT fired: the displacement is algebraic in the field functions and their first derivatives
  (c = -G/2, b = f(j1 + r^2 d_r G/2), a = -(j0 + r^2 d_t G/2)/f; odd: Lambda = h2/r^2). No equation is solved.
- KJB2 NOT fired: the map (a, b, c) -> (dj0, dj1, dG) is triangular with diagonal (f, -1/f, 2) once the
  derivative terms are ordered (c first): the only displacement of the channel keeping G = j0 = j1 = 0 is zero;
  odd: dh2 = -r^2 Lambda, so Lambda = 0.
- KJB3 NOT fired, but it bites in a weaker form: the stored even representative is NOT the symmetric field of
  its metric (its own (1/2) g^mu ^ k_mu is (H1 P/2) gamma_0 gamma_1), so reaching it needs the rotation
  B = (1/2) g^mu ^ (k_mu - k^RW_mu), not (1/2) g^mu ^ k_mu. The rotation is still unique and algebraic.
- Plan: file one derived entity (the check above, plus proof by hand of the Lie-derivative formulas) and at most
  one import, the tensor-harmonic decomposition on the sphere (C1), if verified this session. Note to JA: if you
  import scalar or spinor harmonic completeness, I import only the symmetric-tensor decomposition on S^2; I will
  pin yours rather than duplicate if yours covers it.

## Established (labelled)
Filed: synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two (status proved,
transport-absent). Gates: tp.lint 0 errors 0 warnings; tp.checkone 8/8 pass; tp.mutants run (a W413 on clause (i)
fixed by pinning exact computed sums); colony/check4.py exit 0, 0 errors, 0 other findings. Past cone: foundation
postulates only (J3 not in it). Pins: obj.synthesis.gtg-flat-spacetime-gauge-fields@3,
pairing.imported-schwarzschild-connection-curvature@7,
synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional@2,
synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations@1. No imports.
Reference appended: MartelPoisson2005.
- (1) PROVED: first-order Ricci vectors of every displacement and rotation vanish (clause (e) carries the torsion
  equation and the curvature; background vacuum). Computed: two points, generic jets, control nonzero.
- (2) PROVED: k_mu = (1/2) h_{nu mu} g^nu + g_mu . B, B = (1/2) g^mu ^ k_mu, unique; 16 = 10 + 6.
- (3) PROVED (Lie derivative of the derived metric, by hand; every component computed at 3 points x 3 L):
  dH0 = -(f'/f) b - 2 a_t, dH1 = -f a_r + b_t/f, dH2 = -(f'/f) b + 2 b_r, dj0 = f a - r^2 c_t,
  dj1 = -b/f - r^2 c_r, dK = 2b/r, dG = 2c; odd dh0 = -r^2 Lambda_t, dh1 = -r^2 Lambda_r, dh2 = -r^2 Lambda.
  Agrees with Martel-Poisson 2005 eqs. (4.6)-(4.9), (5.5)-(5.6) after translation (checked by hand for dj1, dG,
  dK: their trace-free Y_AB shifts K by L G/2; their sign of the gauge vector and of the signature cancel).
- (4), (5) PROVED: the gauge is reached algebraically and uniquely for L not in {0, 2}; explicit closed forms
  of H0, H1, H2, K (even) and h0 - d_t h2, h1 - d_r h2 + 2 h2/r (odd).
- (6) PROVED (corollary of uniqueness), COMPUTED (generic displacement, all functions move, closed forms fixed,
  a wrong coefficient detected): the closed forms are gauge invariant, so the stored master functions are
  gauge-invariant functions of the channel.
- (7) PROVED: P'' - cot P' == 0 on a nonzero Legendre solution iff L = 0 or L = 2; leftovers at l = 0, 1 counted.
- Consequence: (C2) of the stored linearised-field theorem is a theorem given (C1); J3's spin-2 channel
  reduction rests on (C1) alone.
- (C1) NOT imported: Martel-Poisson 2005 (read via summarising fetch of arXiv gr-qc/0502028) states only
  orthogonality (Sec. III) and that for l >= 2 "one can always choose a gauge" (Sec. IV.A, V.A); Thorne 1980
  RMP 52, 299 Sec. II.E (read via fetch of a PDF copy) states orthonormality and unitarity of the basis change;
  neither states completeness in words. Completeness stays cited from memory (Regge-Wheeler 1957, Zerilli 1970).

## Attack on JA (read at midpoint and again before filing; JA's file holds routes and kill conditions only, no
## results and no work files, so the attack is on the plan)
A1 (PROVED, elementary; the strongest point). The partial-wave lift is an isomorphism of the NEUTRAL current
   sectors only. On N light rays the per-ray currents j_x are N commuting U(1) current algebras of equal level,
   and any real orthogonal harmonic transform O gives channel currents j_alpha = sum_x O_{alpha x} j_x with the
   same commutators: so far JA's step (5) is right. But the arrays are CAR algebras, and the fermion of ray x is
   the vertex operator of charge vector e_x: the charged sectors form the lattice Z^N. A vertex operator of the
   channel boson phi_alpha alone, exp(q phi_alpha) in the unit of U1, lies in the fermion algebra iff q O_alpha is
   in Z^N. For the s-wave O_0 = (1, ..., 1)/sqrt N the least charge is q = sqrt N, conformal weight N/2 (the
   product of all N fermions); for a rational rotation [[3/5, 4/5], [-4/5, 3/5]] of two rays it is q = 5; for
   harmonic transforms with irrational ratios of entries (l = 1 on generic points) there is NO q != 0: the
   channel boson has no charged sector inside the fermion algebra at all. So "one array's current boson is one
   (l, m) channel" holds for the current algebra and fails for the array (its CAR), unless the transform is a
   signed permutation, i.e. unless channels are light rays.
   SCOPE (after bridges.md L4, accepted): the strong form "no charged sector at all" holds only for transforms
   whose rows have incommensurable entries; in JA's exact quadrature instance (octahedron, l <= 1) the rows are
   +-1/sqrt2 on antipodal pairs, the least charge is sqrt2 with charge vector e_{+i} - e_{-i}, a flip bilinear of
   weight 1, and the s-wave needs sqrt6. So the criterion (q O_alpha in Z^N) stands, and its charged sectors in
   exact quadrature cases are JA's flip bilinears. This is J2 firing in a precise form, and it is not
   in the store (grep: no stored result on the charge lattice under the harmonic transform).
A2 (ARGUED from stored results). For s != 0 the identification cannot be covariant under rotation about the
   ray: the pair currents of light-ray fermions have helicity 0 or +-1 and only helicity-zero ones are canonical,
   never +-2 (synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins,
   synthesis.helicity-two-composites-of-light-ray-fermions-on-a-generator-and-off-the-null-plane), while a
   helicity-s channel starts at l = |s|. So for the photon and the graviton J3's clause can be at most an abstract
   isomorphism of chiral U(1) algebras with the little-group action dropped. JA's theorem should say so in its
   statement, not only in a remark.
A3 (ARGUED). JA's J3k cannot fire: with j = pi^{-1/2} d_u phi fixed by matching the Schwinger term, the
   Sugawara form pi :j^2: is (d_u phi)^2 identically. Matching the coefficient is a normalisation of the channel
   field, not a test. The nontrivial content of JA's R1 is (2) quasi-freeness of the restricted vacuum and (3)
   the boost weight and KMS restriction; a referee should weigh the entity on those.
A4 (ARGUED; standard, from memory: the Schwinger cocycle of a quasi-free CAR state depends on its one-particle
   projection only modulo Hilbert-Schmidt operators, Lundberg 1976, Carey and Ruijsenaars 1987, not looked up).
   J1(a) does not fire on the commutator: every state of the stored class (smooth difference from W_0 on a
   generator) gives the same Schwinger term. J1(c) fires mildly: the current defined by point splitting against
   W_0 and against another state of the class differ by the c-number function (W - W_0) on the diagonal, which
   changes the one-point function of j and the c-number in the boost generator (the Schwarzian shift between
   the null-vacuum and the boost-KMS orderings, kappa^2/(48 pi) per complex chiral fermion in energy density,
   from memory). The store fixes W_0, so the choice is fixed; JA should state the ordering in the theorem.
A5 (scope). JA's step (5) "orthonormality proved, completeness imported" covers scalar (and spinor) harmonics;
   the spin-2 channels need the tensor-harmonic completeness (C1), which the filed entity leaves cited. If JA
   imports a completeness Fact, the maintainer should check whether it covers symmetric 2-tensors (the absence
   of transverse trace-free tensors on the sphere); if it does, the filed entity can be repinned to it.

## Spin-2 and even-parity channels (the record's mention, checked)
- The record's sentence "derived ... for both parities of spin 2 on oscillating channels with l >= 2, in the
  static frame and given facts of harmonic analysis that are cited from memory": correct, and after the filed
  entity those facts reduce to (C1).
- KJB3 bites in a weak form: the stored even representative carries an antisymmetric part (its own wedge is
  (H1 P/2) gamma_0 gamma_1). Nothing stored is wrong, but "the Regge-Wheeler gauge" in the frame language is
  a gauge for the metric change plus a definite rotation gauge; the entity records the rotation explicitly.
- l = 0, 1: no radiative channel (stored), and the filed clause (7) gives the exact reason in the gauge
  algebra (the trace-free harmonic vanishes exactly at L = 0, 2; leftover gauge functions 2, 1, 1).
- The current-boson clause for spin 2 cannot hold covariantly (A2) and, for the CAR arrays, not at all beyond
  the neutral sector (A1).

## Unexpected links
- The gauge-invariant closed forms of clause (6) are the store's version of Martel-Poisson's gauge-invariant
  h-tilde_ab and K-tilde; the stored Zerilli-Moncrief and Regge-Wheeler master functions become gauge-invariant
  functions of the channel, which the second-order stress result
  (synthesis.second-order-stress-of-the-first-order-gravitational-field) could use to state its flux through
  the horizon per channel without a gauge choice.
- A1 links the bosonisation bridge (singularity.bosonisation-bridge-s-wave-sector, Frenkel-Kac vertex
  operators) with the capacity results (synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free):
  the harmonic transform preserves the current lattice's quadratic form but not the integral lattice, which is
  another reason the identification is not one array tower per channel.

## Proposed text for the open-problem record (op.helicity-per-boundary-mode; not edited)
Append to "known": "(4 December 2026.) The cited fact (C2), reachability of the Regge-Wheeler gauge for l >= 2,
is proved in Gauge Theory Gravity for fields in channel form, with an explicit, algebraic and unique displacement
and rotation, gauge-invariant closed forms for the representative's functions, and the exact reason for l = 0, 1
(\claimref{synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two}). The channel
reduction for spin 2 therefore rests on (C1), completeness of the tensor harmonics, alone. Argued, not filed: the
partial-wave transform preserves the per-ray current algebras but not their charge lattice, so an identification
of arrays (CAR) with (l, m) channels exists on the neutral current sector only."
Replace in "statement": "given facts of harmonic analysis that are cited from memory" by "given the completeness
of the tensor harmonics (C1), cited from memory".

## What would make the target premise a theorem (the maintainer's change, exactly)
- Channel-reduction clause of J3 (even-parity spin 2): drop it (J3 version 5), since the store derives the
  reduction for both parities given (C1); import (C1) as a Fact once a source stating completeness is read
  (candidates, not verified: Zerilli 1970 J. Math. Phys. 11, 2203; Thorne 1980 RMP 52, 299 Sec. II; or a
  mathematical source on the decomposition of symmetric 2-tensors on S^2 with no transverse trace-free part).
- Current-boson identification and partial-wave lift: cannot become a theorem as worded. The most that the
  standard solution gives (JA's route, if it lands) is: per channel, an isomorphism of chiral U(1) current
  algebras with vacuum, translations and boosts, on the neutral sector, not covariant under rotation about the
  ray for s != 0. Rewording J3's clause to that statement would make it a theorem; the rest (CAR arrays as
  channels) is false for non-permutation harmonic transforms (A1) and should be dropped, not assumed.

## Decisions for Leon
1. Accept synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two (proved,
   transport-absent, no imports, no new hypotheses beyond the channel form; (C1) is named in its Consequence).
2. J3 version 5: drop the even-parity spin-2 channel-reduction clause (recommend: yes).
3. Import (C1) (tensor-harmonic completeness on the sphere) as a Fact once a source is read: not done here,
   because no source looked up this session states completeness in words (recommend: assign it to the
   maintainer pass with Zerilli 1970 or Thorne 1980 read in full).
4. Dated note on synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional that (C2)
   is proved (maintainer pass).
5. Whether to file A1 (charge-lattice obstruction to the partial-wave lift of the arrays) as an entity in a later
   run, and whether to reword J3's current-boson clause to the neutral-sector isomorphism (recommend: yes to
   both, after JA's result, if any, is refereed).
