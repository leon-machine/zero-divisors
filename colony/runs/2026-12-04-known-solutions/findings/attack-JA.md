# attack-JA (cluster J, constructive): the current-boson identification and the partial-wave lift of J3

Target: op.helicity-per-boundary-mode; hawking.joint-j3-s-wave-reduction (J3, v4, postulate).
Status of this file: WRITTEN BEFORE COMPUTING (routes, choice, kill conditions); results are appended below.

## Orientation (direct lookups, 4 December 2026)
- J3 v4 keeps as premise, for every massless field: (a) the current-boson identification ("the current boson of
  the s-wave theory is each partial-wave channel"), (b) the partial-wave lift ("the lift from the boundary modes
  to the field is the standard partial-wave reconstruction"); plus the cited facts (C1) completeness of scalar,
  spinor and tensor harmonics, (C2) exact/co-exact split of one-forms on S^2 (and gauge reachability for spin 2,
  JB's side).
- Stored already (not to be redone): the discrete array's current algebra [a_m, a_n] = m delta (bridge, clause 1;
  window form with edge operators; band modes of the null vacuum with domain, fluctuation-forms (vi)); the
  imported Schwinger term / Mattis-Lieb Fact; the stored chiral CAR field per light ray CAR(L^2(R,du) (x) K) with
  null vacuum W_0 = (I_4/2pi)/(u - v + I_4 0) and boost of weight 1/2 (null-vacuum-on-a-horizon-generator);
  channel reduction at the horizon for spins 0, 1/2, 1, 2; photon null data are two chiral current algebras per
  generator and the fermion densities have helicity 0 (null-plane-photon-data).
- NOT stored: the local current j(u) = :psi^*(u) psi(u): of the continuum field, its commutator with the
  coefficient of the Schwinger term, its vacuum state (quasi-free or not), its boost weight and thermal
  restriction; the horizon datum of a field channel as a chiral boson with its coefficient; the statement that
  the two are one system; the partial-wave decomposition of the horizon symplectic form.

## Routes
R1 (the problem's own, standard bosonisation). On the stored continuum field define j(f) by point splitting
   against W_0. Prove: (1) [j(f), j(g)] = (I_4/2pi) int f g' (Schwinger term, coefficient 1/2pi); (2) the
   restriction of the null vacuum to the currents is quasi-free with two-point function
   -(1/4pi^2)(u - v - I_4 0)^{-2} (connected n-point functions vanish for n >= 3: a cycle-sum identity of
   Cauchy kernels); (3) boost weight 1, and the half-line restriction is KMS at 2pi/kappa by restriction of the
   stored fermion statement; (4) the horizon datum of one two-dimensional channel field, pi^{-1/2} d_u phi, has
   the same commutator and (in its null vacuum) the same two-point function, so the two are isomorphic as
   (algebra, state, translations, boosts); (5) the lift: the horizon symplectic form of a four-dimensional field
   is the orthogonal sum over (l, m) of the channel forms (orthonormality proved; completeness imported).
   Delivers: the identification as an isomorphism theorem per channel, coefficient and state included.
   Needs: stored null vacuum; one import for completeness of harmonics. Fails if: the state or the ordering is
   not fixed (J1), or the identification cannot be more than an isomorphism (J2 below).
R2 (from another subject: the tower's band modes). Take the stored band result (density modes rho_q of cells of
   width Delta in the P-spectrum) and pass to Delta -> 0. Delivers the same Schwinger coefficient from the
   stored central term q. Needs a limit argument on operators; fails as a proof (limit only argued), usable as
   an exact consistency check: central term m on a circle of length L <-> (1/2pi) int f g'.
R3 (my own: rotation covariance). Ask whether "the current boson of one array is one (l, m) channel of a field"
   can be an identification covariant under the rotations of the horizon sphere. The diagonal currents of the
   2j+1 members of a spinor shell are abelian; the SO(3)-covariant bilinears of a shell are the full set
   psi^*_a psi_b, a non-abelian current algebra. Delivers a sharp statement of what an identification can mean.
   Fails as a construction; is a result if the obstruction is exact.

Choice: R1, with R2 as an exact consistency clause in the check and R3 as a clause stating the limit of the
identification. Reason: R1 is the standard solution the run asks to bring in, and every step is short enough to
prove inside the entity; R3 decides how much of J3's wording the theorem can replace.

## Kill conditions (registered before computing)
J1 (the run's). The identification needs a state or normal-ordering choice the store does not fix. Fires if
   (a) the coefficient of the Schwinger term depends on the state inside the stored class (states with smooth
   remainder against W_0 on a generator), or (b) the state of the current is not determined by stored data, or
   (c) the current is defined only up to a term the store does not fix and that term changes a clause.
J2 (mine). The isomorphism of one array's current with one channel cannot be made covariant under rotations of
   the sphere (the abelian currents of a shell do not carry the representation a field's (l, m) channels carry).
   Then the theorem reached is "isomorphic per channel", and the residue of J3 is the modelling identity, stated
   exactly.
J3k (mine). The normalisation that matches the commutators (j = pi^{-1/2} d_u phi) fails to match the null
   energy (Sugawara pi j^2 against (d_u phi)^2) or the boost weight. Then the two are not one system even
   abstractly.

## Resumed (second JA agent, Claude Opus 5.5, 4 December; the predecessor stopped before computing)
Plan revision, written BEFORE computing. Route R1 kept; R3 is changed from an obstruction to a construction
after orientation:
- R3' (transverse partial waves of the density). The obstruction of J2 applies to the currents of fermion
  channels in a rotated basis of K (a one-particle unitary maps the abelian span of channel currents into
  itself only if it is monomial). It does NOT apply to the transverse harmonic components of the density:
  for N generators (cells of area s on the horizon sphere of radius R) the densities j_g are an abelian family
  with equal Schwinger terms, so any real orthonormal combination J_a = sum_g c_ag j_g is again a family of
  independent canonical currents with the same term; with c_{lm,g} = (s/R^2)^{1/2} Y_lm(x_g) these are
  rotation covariant (D^l on the m index) and there are at most N of them. Orthonormality of the rows needs
  an exact quadrature of Y Y' on the cell centres (exact for the octahedron at l <= 1, fails at l = 2;
  in general only to the cell size, argued).
- One derived entity (merged: the current-boson identification and the partial-wave lift), two imports:
  (I1) Axler-Bourdon-Ramey, Harmonic Function Theory 2nd ed. (Springer GTM 137, 2001), Thm 5.12 with
  Props 5.8, 5.9 (verified this session on the copy at sites.math.washington.edu/~morrow/336_12/HFT.pdf);
  (I2) Warner, Foundations of Differentiable Manifolds and Lie Groups (GTM 94, 1983), 6.8 and 6.11 (verified
  this session on the copy at mathweb.ucsd.edu/~lni/math251B/warner1983.pdf). Spinor harmonics: no source
  confirmed this session (Camporesi-Higuchi gr-qc/9505009 abstract read, completeness not stated there;
  Goldberg et al. 1967 abstract read, completeness not stated); the Dirac lift is therefore conditional on a
  named hypothesis (SH), cited from memory. JB imports the symmetric-tensor decomposition (spin 2): not
  duplicated here.
Additional kill conditions (registered before computing):
- J4 (mine). The cocycle of the multiplication operators on the circle band fails to equal
  (I_4/2pi) int f g' exactly, or the boson channel's bracket fails to match it with j = pi^{-1/2} d_V u.
- J5 (mine). The connected three- to six-point functions of the currents in the null vacuum do not vanish
  (cycle identity false at some exact point), so the current state is not quasi-free.
- J6 (mine). Orthonormal combinations of generator densities fail to be independent canonical currents on
  the edge-clean vectors of a window (exact GA computation), or the octahedral rows are not orthonormal.

## Established (4 December, second JA agent)
Filed (store folders owned by JA; all gates clean: tp.lint 0/0, tp.checkone 9/9 pass, tp.mutants ok on all nine
functions, check4 0 errors 0 findings; imports check4 clean, evidence none):
- DERIVED synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (proved, transport-absent).
  (i) proved: [j_eta(f), j_eta'(g)] = <eta,eta'> (I4/2pi) int f g' on the finite-excitation domain of the stored
      null vacuum, as the cocycle Tr(P- M_f P+ M_g P-) - (f<->g); exact on the circle band (check), Parseval on R.
  (ii) proved: current state quasi-free, two-point -(1/4pi^2)(u - v - I4 0)^-2 (Fourier: int_0^inf q f~(-q) g~(q)),
      connected n >= 3 vanish by the cycle identity of Cauchy kernels (residue proof; exact n = 3..6), the
      quasi-free cumulant rule checked exactly on a non-diagonal pure state of three tower modes; boost weight 1;
      half-generator KMS at 2pi/kappa by the stored restriction lemma (weak-closure step argued).
  (iii) proved: trace-class change of the reference symbol shifts j by a number, cocycle unchanged (exact check
      with a non-diagonal rank-one change). J1 NOT fired.
  (iv) proved: orthonormal combinations of generator densities are independent currents (exact on a two-generator
      window); harmonic rows (s/R^2)^{1/2} Y_lm(x_g) orthonormal iff the cells integrate Y Y' exactly; octahedron
      exact for l <= 1, fails at l = 2 (x1x2 vanishes on all cells); rank 6; quarter turn permutes cells and acts
      by its rotation matrix; at most N partial waves from N cells.
  (v) proved given the spherical-harmonic import: scalar horizon flux splits into chiral channel forms with
      u_lm = R phi_lm (the stored channel field); j = pi^{-1/2} d_V u has the fermion commutator, two-point
      function, Sugawara coefficient 1/2 and boost weight 1 (exact in powers of pi). J3k NOT fired.
  (vi) proved: unitary equivalence (vacuum, translations, boosts, cell-permuting rotations) of each orthonormal
      density family with any injectively assigned scalar channels, on the neutral sector; currents of fermion
      channels in a non-monomial basis are NOT in the span of the cell densities (flip bilinears; exact). J2 FIRED
      for rotated fermion channels, NOT fired for density partial waves.
  (vii) proved given the two imports and hypothesis (M) (Maxwell flux on the horizon, argued): exact/co-exact
      harmonic one-forms orthonormal after (l(l+1))^-1/2 (exact to degree 3), no harmonic one-forms on S^2
      (proved in the text), two chiral currents per (l, m), none at l = 0.
  (viii) proved given (SH) (spinor-harmonic completeness, cited from memory): Dirac horizon CAR is the product of
      spinor-harmonic channel CARs, null vacuum the product of channel null vacua.
- IMPORTED synthesis.imported-spherical-harmonic-decomposition-of-the-sphere (Axler-Bourdon-Ramey, HFT 2nd ed.,
  Thm 5.12, Props 5.8, 5.9; verified this session).
- IMPORTED synthesis.imported-hodge-decomposition-theorem (Warner GTM 94, 6.8, 6.11; verified this session).
- references.yaml: appended AxlerBourdonRamey2001, Warner1983.
Not reached: the physical identity "the field channel IS the density partial wave" (only isomorphism); (M) on the
Schwarzschild horizon in GTG; (SH); spin 2 (JB's tensor harmonics); the continuum limit of the cell quadrature
(argued: Riemann sums, defect of order the cell size for fixed l).

## Unexpected links
- JB's A1 (harmonic transform preserves the current form, not the charge lattice) is the same fact as clause (vi)'s
  last sentence seen from the fermion side; the isomorphism here is stated on the neutral sector, consistent.
- JB's attack "not covariant under rotation about the ray for s != 0": the density partial waves ARE covariant
  under all sphere rotations that permute the cells (rotation about a generator included); what they lack is the
  local helicity of the photon datum, because the map to the Maxwell channels is non-local on the sphere
  (through grad_S and the normalisation (l(l+1))^-1/2). This matches the stored result that local pair currents
  have helicity 0 and that helicity +-1 arises only transversally smeared
  (synthesis.null-plane-photon-data-and-the-pair-currents-of-the-generators (v)).
- Capacity (argued, not filed): an isomorphism of the joint algebra of independent field channels needs an
  injective assignment into an orthonormal density family, so the number of bosonic field channels up to a
  cut-off is at most the number of independent densities (cells x Weyl components). This is the "injective
  reading" that J3 v3 records as not a consequence of the premise; if J3 is restated as the isomorphism, the
  inequality becomes a consequence. Not evaluated against the stored capacity result
  (synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free); a decision for Leon.

## Proposed text for the open-problem record (op.helicity-per-boundary-mode; not edited)
Append to "known": "(4 December 2026.) The two clauses of J3 that stayed premise are reached as isomorphisms
(\claimref{synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon}): on a generator the
null-vacuum fermion density has the Schwinger term (I4/2pi) int f g', a quasi-free state with two-point function
-(1/4pi^2)(u - v - I4 0)^{-2}, boost weight 1 and the Hawking-period KMS property on the half-generator, with no
choice of state or ordering beyond the fermion state; orthonormal combinations of the generator densities with
spherical-harmonic coefficients are independent, rotation-covariant currents where the cells integrate the
harmonics exactly; and each such family is unitarily equivalent, with vacuum, translations, boosts and
rotations, to the partial-wave channels of the massless scalar on the Schwarzschild horizon, whose completeness
is imported (\claimref{synthesis.imported-spherical-harmonic-decomposition-of-the-sphere}); the Maxwell channels
likewise given the imported Hodge split (\claimref{synthesis.imported-hodge-decomposition-theorem}) and an argued
form (M) of the horizon flux, and the Dirac field splits into spinor-harmonic channels given their completeness
(SH), cited from memory. The currents of fermion channels in a rotated basis are not combinations of the cell
densities. What the result does not give is the identity of the field channel with the density partial wave."
Replace in "statement": "What remains of J3: the current-boson identification and the partial-wave lift, which
stay premise, and those cited facts." by "What remains of J3: that the field channels are the density partial
waves of the boundary modes (the isomorphism is proved), hypothesis (M) for Maxwell, the completeness of spinor
and tensor harmonics, and the channel-reduction clause for even-parity spin 2 as recorded."

## What would make the target premise a theorem (the maintainer's change, exactly)
- J3 v5: replace "The current boson of the s-wave theory is each partial-wave channel ... and the lift from the
  boundary modes to the field is the standard partial-wave reconstruction" by "Each partial-wave channel, l >= |s|,
  of each massless bosonic field on the horizon is realised by an orthonormal harmonic combination of the
  boundary-mode densities, the realisation being the isomorphism of
  synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon". The premise's content is then the
  realisation (one system, not two isomorphic ones) and nothing about algebra, state, Schwinger coefficient,
  boost or lift. It cannot become a theorem from standard physics: the standard solution supplies the
  isomorphism only.
- Repoint (C1, scalar part) and (C2) of synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-
  dimensional to the two imports (dated note); the spinor part of (C1) stays cited from memory.

## Decisions for Leon
1. Accept the two imports (synthesis.imported-spherical-harmonic-decomposition-of-the-sphere,
   synthesis.imported-hodge-decomposition-theorem): sources read this session (recommend: yes).
2. Accept synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (proved, transport-absent;
   named hypotheses (M) and (SH) inside clauses (vii), (viii) only; no assumes edges) (recommend: yes after
   referee).
3. Restate J3 (v5) to the realisation premise above (recommend: yes); and whether the capacity inequality that the
   isomorphism reading then implies is to be examined against the stored capacity result (recommend: a later run).
4. (SH) spinor-harmonic completeness: import when a source is read (no source stating it was found this session);
   (M): prove in GTG in a later result.
