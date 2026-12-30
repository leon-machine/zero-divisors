# Attack QA (cluster Q, angle A constructive), run 2026-12-30-decidable

Targets: op.second-order-breaking, item "Premise (H) as a choice of point" (added 28 December 2026);
op.matter-asymmetry-origin, item (l) "The mirror's conversion at low mirror temperature".
Status of this file: routes and kill conditions written BEFORE any computation (first section of each
problem); results are appended below them and labelled proved / computed / argued / conjectured.

## Problem 1. Premise (H) as a choice of point (op.second-order-breaking)

### Setup, fixed before computing
Family matrices in the textures' basis, u' = (1,1,1), J the all-ones matrix, Pi = 1 - J/3, E = e3 e3^T,
P12 the exchange of the first two families. A real symmetric P12-odd matrix is b1 O1 + b2 O2 with
O1 = diag(1,-1,0) and O2 = e1 e3^T + e3 e1^T - e2 e3^T - e3 e2^T (the odd symmetric space is two-dimensional,
so the region found does not depend on this choice of basis). The real texture with no 120:
  M_e = c (J + a0 E + a1 O1 + a2 O2),   M_D = d (J + b0 E + b1 O1 + b2 O2),   M_R = alpha Pi + M3 J/3,
  m_nu = M_D M_R^{-1} M_D^T,
seven real parameters (a0, a1, a2, b0, b1, b2, rho = M3/alpha of either sign) against six observables.
"Breaking size" is |b0|, the coefficient of the reference direction E in the Dirac neutrino matrix, as the
breaking lemma quotes it; the sign of b0 is reported separately.
Stored ranges used (each named with its entity):
- splittings: Dm21 in (7.3, 7.7)e-5 eV^2, Dm31 in (2.45, 2.55)e-3 eV^2 (neutrino.rank-one-seesaw-ordering-sum-double);
- angles: sin^2 th12 in [0.275, 0.345], sin^2 th23 in [0.430, 0.597], sin^2 th13 in [0.02023, 0.02409], and the
  delta_CP ranges per ordering (synthesis.imported-nufit-6-oscillation-parameter-ranges, union of the four analyses
  for the angles);
- charged leptons: m_mu/m_tau in (0.0594, 0.0596) (synthesis.theta23-at-s3-s2-direction); m_e/m_mu: the stored
  figure is tan = 0.06955 in synthesis.no-120-excludes-hierarchical-second-stage, i.e. 0.004837; window used
  (0.00483, 0.00484);
- (H): lightest mass at most 0.1 meV (neutrino.h-second-stage-hierarchical).
Parameter domain for exclusion statements: stated with each statement (a certified search needs a bounded box).

### Routes
R1 (the problem's own). Forward certified search: branch and bound with interval arithmetic over the seven
parameters. Delivers the region directly. Needs a bounded box in all seven and a cheap certified enclosure of
eigenvalues and of the squared mixing elements. Fails by cost: seven dimensions with two charged-lepton
constraints of relative width 2e-3.
R2 (from exact algebra, the store's own lemma). The breaking lemma's exact formula
m_nu = (d^2/alpha)(B Pi B + (1/(3 rho)) q q^T), q = (J + B)u', gives the product of the three light masses as
d^6 det(J + B)^2 / (alpha^2 M3), and det(J + B) is a polynomial in (b0, b1, b2). Hand computation, to be
checked exactly: det(J + B) = -(b0 b1^2 + (b1 - 2 b2)^2). If it stands: the lightest mass vanishes exactly only
on b0 b1^2 = -(b1 - 2b2)^2, which needs b0 <= 0 or no second stage; so (H) with the stored sign of b0 is a
neighbourhood statement and with b0 < 0 an exact surface; and at m1 = 0 the massless state v has
b0 = -(v.u')^2/(v.e3)^2. Delivers a proved structure theorem that organises the search. Fails if the identity
is wrong or if it does not constrain the region usefully.
R3 (own). Inverse parametrisation: prescribe the observables (masses with signs, a real mixing matrix inside the
ranges, the one-parameter family of charged-lepton matrices), and solve the texture's one constraint; certify
by exact root isolation. Delivers the solution curves; fails if the constraint has no usable closed form.

### Choice
R2 first (a proof, cheap, decides the shape of the answer), then existence statements certified by exact
rational instances with interval enclosures of every observable (inner points of the region), then R1 only on
the reduced problem R2 leaves, for the exclusion statements that are affordable; exclusion statements that the
certified search does not reach are labelled computed (global float search) and not filed as proved.

### Kill conditions (registered before computing)
KQ1 (the run's): the certified search contradicts the local search of 24 December 2026 (a quoted solution
cannot be reproduced inside the stored ranges, or a quoted minimum is undercut by a certified instance by more
than rounding). If it fires, the contradiction is the result.
K1a: the determinant identity fails an exact check. Then R2 is dead and the search goes by R1 alone.
K1b: on either sign of M3/alpha no certified instance with lightest mass at most 0.1 meV exists in the box
|a_i|, |b_i| <= 4, 1 <= |M3/alpha| <= 1e6. Then (H) is not available on that sign in the box and the record's
figure for that sign is contradicted (KQ1).
K1c: the interval exclusion does not finish for a stated box within the session. Then boundaries of the region
are labelled computed and only the inner points are proved.
K1d (inverted ordering): a real texture has a real mixing matrix, so sin(delta_CP) = 0; the stored three-sigma
ranges of delta_CP for inverted ordering are [201, 348] and [201, 335] degrees. If neither 180 nor 360 lies in
them, no inverted-ordering solution exists within the stored ranges whatever the angles do, and the solution
quoted in the record satisfies the angles and splittings only. To be checked against the stored entity, and
the record's instance reproduced or not (KQ1 applies).
K1e (mass sum): if the lightest mass over certified solutions is bounded above well below m2, the reading
"m1 free up to order m2" of the stored premise text is contradicted for this texture; report the certified
range either way.

## Problem 2. The mirror's conversion at low mirror temperature (op.matter-asymmetry-origin, item (l))

### Setup, fixed before computing
The stored susceptibility form chi(X, X') = N_f tr_15(X X') + 2 sum_b X(b) X'(b) and the two phases' conserved
spaces, from synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio
clauses (iv), (v), with N_f = 3, N_H = 1. A species-level state is a vector of chemical potentials on the
species; a reaction is a vector of stoichiometric coefficients; equilibrium under a set of reactions is
orthogonality of mu to each of them; conserved charges are chi-linear functionals of mu.

### Routes
R1 (the store's own form). Exact linear algebra on the stored form: (a) stationarity: the full-equilibrium
state is annihilated by every reaction's affinity, so it is an equilibrium of every subset of reactions at the
same values of all charges (a theorem of linear algebra once stated; includes the converse: it is the only
state with that property at given B - L); (b) with the right-handed electron number of one flavour conserved
(its Dirac pairing removed), n_B = c (B - L) + k (n_e - n_e^eq), so f_2 = 1 + (k/c) y_e; compute k/c in both
phases and set it against 7821/6734 and 1221/922.
R2 (another subject: the stored lattice import). The lowest xi: needs the mirror's critical temperature as a
function of its B - L. Exact part: the charge-dependent term of the free energy at fixed B - L,
F = (B - L)^2 / (2 chi_eff), with chi_eff the Schur complement of the stored form, and its dependence on the
phase. The (v/T)^2 coefficient needs mass corrections to the susceptibilities, and the threshold needs the
doublet's thermal mass and the rate of the anomalous process in the broken phase.
R3 (own). A bound that needs no effective potential: linear response fails when eta/xi^3 is of order one; give
the exact inequality and say what it does and does not imply.

### Choice
R1 in full (exact, filed if it reaches the standard). R2 only as far as the store's content reaches: the
difference of the two phases' chi_eff is exact; the rest argued.

### Kill conditions (registered before computing)
KQ2 (the run's): the estimate of the lowest xi needs a thermal-field-theory input the store does not hold
(expected: the thermal mass coefficient of the doublet, the mass corrections to chi, the rate of the anomalous
process against v/T). If it fires, name the inputs; nothing about the threshold is filed as proved.
K2a: the rederived coefficients differ from 7821/6734 or 1221/922. Then the record's figures are corrected
(file the corrected values, say which convention differs if one does).
K2b: stationarity fails for some subset in the stored linear-response model (it cannot, if the model is
linear; if the two phases are mixed, it can: check the statement "within one phase").

# Results

## Problem 1 results (op.second-order-breaking, "Premise (H) as a choice of point")

Filed: store/claims/synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120/ (status proved; lint,
checkone, mutants, check4 clean). Scratch: work/QA/ (tex.py, globalscan.py, refine.py, exact.py, certify.py,
mkinst2.py, massless.py, run_inst.py, run_inst2.py, pins1.py and the .npy samples).

Kill conditions.
- K1a not fired: det(J + B) = -(b0 b1^2 + (b1 - 2b2)^2) =: -D exactly (QB confirms by two other routes).
- K1b not fired: certified instances with lightest mass at most 0.1 meV exist on both signs of M3/alpha.
- K1c FIRED: no interval exclusion was run. The boundary of the (H) region is computed (global float sampling plus
  local refinement), not certified. Only inner points are proved, plus one analytic outer bound (clause (iii)).
- K1d FIRED as registered: a real texture has sin(delta_CP) = 0; the stored inverted-ordering ranges [201, 348]
  and [201, 335] degrees contain neither 180 nor 360. So no inverted-ordering point fits once that range counts.
  The record's inverted solution exists in kind (angles and splittings only): a certified one has masses
  (51.5, 52.2, 16.7 to 17.0) meV at M3/alpha = -22.383, |b0| = 0.419, ||B|| = 0.645 (record: 52.8, 53.5, 19.4 at -32,
  0.384; not the same point, not reproduced digit for digit, and I did not look for it).
- K1e not fired in the direction registered (the lightest mass is NOT bounded near zero: 45 meV is certified).
- KQ1 (the run's): no existence statement of 24 December is contradicted; every quoted minimum is undercut, which the
  record allowed for ("upper bounds"), but the reading drawn from them in the maintainer note of
  neutrino.h-second-stage-hierarchical ("on the stored sign it needs a breaking size above 1 or M3/alpha of 10^4 or
  more") is wrong as a necessity: |b0| = 0.72 at M3/alpha = 10^3 and 0.25 at 10^4 are certified.

Established, with labels.
- PROVED (clause (i)): m1 m2 m3 = d^6 D^2/(alpha^2 |M3|); likewise m_e m_mu m_tau = |c|^3 |a0 a1^2 + (a1 - 2a2)^2|.
- PROVED (clause (ii)): m1 = 0 exactly iff D = 0. For b0 > 0 (the stored sign) only with no second stage; otherwise
  on b0 = -(1 - 2 b2/b1)^2 <= 0 with massless state (b1b2 + b1 - 2b2, b1b2 - b1 + 2b2, -b1^2); conversely a massless
  state v fixes B, with b0 = -(v.u')^2/(v.e3)^2.
- PROVED (clause (iii)): for M3/alpha = rho > 0, m_mid/m_max <= rho ||B||^2/(3 - ||B||)^2; so every normal-ordering
  fit has rho ||B||^2 > 0.169 (3 - ||B||)^2 (>= 0.676 for ||B|| <= 1; ||B|| > 0.038 for rho <= 10^3).
- PROVED by certified instances (clauses (iv), (v), (vi); exact rational parameters, eigenvalues bracketed by the
  law of inertia, mixing elements by eigenprojectors in rational interval arithmetic, all six windows and both
  splitting windows): lightest mass exactly zero at rho = -489/25 (||B|| < 0.85, sum 58.0 to 59.3 meV);
  <= 0.1 meV at rho = -4.691 with |b0| = 0.07; at rho = -40.598 with ||B|| < 0.57; at rho = 10^4 with |b0| = 1/4,
  ||B|| < 0.47; at rho = 10^3 with |b0| = 0.72 (||B|| = 1.34); with b0 > 0 at rho = 158991 (0.039 meV);
  lightest mass above 44.9 meV, sum above 157 meV (||A||, ||B|| < 1); on the stored charged-lepton branch
  (a0 = 0.286223) a fit with ||B|| < 0.073, rho = -2083, lightest mass 2.7 to 2.9 meV, sum 61.3 to 62.6 meV;
  an inverted-ordering fit (above).
- COMPUTED, not certified (global float sampling: 1.6e6 neutrino points, both signs, 1 <= |rho| <= 1e6, ||B|| <= 1,
  matched against the three charged-lepton curves with ||A|| <= 1; 6.6e5 solutions; SLSQP refinement with a 2 percent
  margin inside every window):

      smallest |b0| with m1 <= 0.1 meV      rho < 0: 0.057 (rho = -5.3, ||B|| = 0.95); 0.021 at -1e6
                                            rho > 0: 0.66 (<= 1e3, ||B|| = 1.22); 0.22 (<= 1e4); 0.022 (<= 1e6)
      smallest ||B|| with m1 <= 0.1 meV     0.52 (rho = -46); 0.40 (|rho| <= 1e4, either sign); 0.041 (|rho| <= 1e6)
      smallest m1, rho > 0, ||B|| <= 1      0.159 meV (<= 1e2), 0.154 (<= 1e3), 0.0146 (<= 1e4), then as 1/rho
      smallest m1, rho > 0 <= 1e3,          0.62 meV with |b0| <= 0.286; 0.74 meV with ||B|| <= 0.286
        at the stored instance's size
      stored charged branch (a0 = +0.286)   no solution with rho > 0; with rho < 0 the smallest m1 is 0.66 meV (||B|| = 1)
      b0 > 0 with m1 <= 0.1 meV             only for |rho| above about 1e5
      largest m1 at ||B|| <= 1              45 meV (sum 158 meV)
      no solution at all                    for 0 < rho < 10 and for |rho| < 3

  The numbers found against the unstored ones (unstored first): negative sign 0.25 near -7 -> 0.057 at -5.3 in |b0|
  (0.52 in norm, at -46); positive sign 1.03 / 0.37 / 0.038 -> 0.66 / 0.22 / 0.022; "about 1 meV at the stored
  instance's scale" -> 0.62 meV; inverted solution: exists in kind. The unstored "breaking size" is |b0| (the
  figures match that measure and not the norm).
- ARGUED: (H) is a choice of region whose centre is the surface D = 0; the stored exclusion without a 120 holds at
  the lemma's order and all certified (H) points have a second stage comparable with the first or larger; without
  (H) the mass-sum prediction reads as its lower bound only (any value from the floor to above 157 meV within
  ||B|| < 1; on the stored charged branch, computed, at least the floor plus about 0.7 meV).

Transport-absent. Next step: an interval branch and bound over the two-parameter fibre left after (ii) (prescribe
the massless state v on the sphere and rho; the charged curve is one-dimensional), which would certify the boundary
of the exactly-massless part of the region; and the stored-branch statement "no fit with m1 below 0.66 meV" as a
certified exclusion (the charged curve P is a small ellipse, so the box is three-dimensional in the neutrino sector).

## Problem 2 results (op.matter-asymmetry-origin, item (l))

Filed: store/claims/synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term/ (status
proved, conditional clauses name their hypotheses; all four gates clean). Scratch: work/QA/mirror.py, mirror2.py.

Kill conditions.
- K2a not fired for separately conserved lepton flavours: 7821/6734 and 1221/922 are reproduced exactly. With the
  flavours equilibrated among themselves the slopes are 869/994 and 407/406. The record does not say which
  convention it used; it is the first (the stored theorem's clause (vi)). QB reproduces all four by another route.
- K2b not fired: stationarity holds within each phase for all 16 subsets tried; between phases it fails, as it must.
- KQ2 FIRED: the lowest temperature ratio needs (a) the thermal mass coefficient gamma of the doublet (gauge, top
  and quartic couplings; not stored), (b) the quartic lambda, (c) the entropy count of this tower's plasma (about
  107; the store uses 100 in one place), (d) a treatment beyond linear response, since mu_(B-L)/T is 1.7 at the
  threshold. Nothing about the numerical threshold is filed as proved.

Established, with labels.
- PROVED (i): the full-equilibrium state is the unique state, in any larger space of conserved charges, with its
  own charge values; so it is stationary under any subset of decoupled pairings within a phase.
- PROVED (ii): n_B = (6/13) D1 + (12/37)(D2 + D3) + (198/481) n_e (unbroken), (206/461) D1 + (140/461)(D2 + D3)
  + (198/461) n_e (broken); n_e^eq = -(3/79), -(7/111) per unit B - L; slopes 7821/6734 and 1221/922; with mixed
  flavours 869/994 and 407/406. Also by the kernel method in the unbroken phase.
- PROVED under (C) (a condensate carries charge v^2 mu): n_B/n_(B-L) = 4(77 + 27x)/(869 + 333x), x = (v/T)^2, which
  is the imported relation (a) for every x; chi_eff = (869 + 333x)/(121 + 33x); the charge lowers the doublet's
  potential by (88/79) N^2 T^4 x/(869 + 333x), whose first order is the unstored -(48/6241)(N^2/6)(v/T)^2 T^4.
- PROVED under (L), (C), (M) (mean-field potential, gamma and lambda not stored): v = 0 is a local minimum for
  16 N^2 < 6241 gamma (1 - T0^2/T^2) and a local maximum beyond; none at any temperature for N >= (79/4) sqrt(gamma).
- ARGUED (inputs from memory: gamma 0.38 to 0.40, lambda 0.13, g_* 107; stored bracket of (B - L)/s): unbroken phase
  only for xi above 1.78 to 1.83e-3 (unstored 1.8 to 1.9e-3: agrees); the anomalous weak process acts at all
  (v/T below 1.2 to 1.5 at the broken minimum) only for xi above 1.3 to 1.5e-3 with the exact charge term, against
  1.62 to 1.72e-3 with its first-order form (unstored 1.7e-3: that figure is the first-order form used outside its
  range). Outside linear response either way.

Transport-absent. Next step: the cubic term of the massless fermion density (n = mu T^2/6 + mu^3/(6 pi^2) per
state) makes the Gram system a polynomial one; solve it at N near 12 for the true threshold, with gamma imported.

## Unexpected links
- The two problems share a structure: in each, a stored premise fixes a point in a family that a quadratic form
  leaves open. In Problem 1 the form is det(J + B) = -D and (H) is the neighbourhood of D = 0; in Problem 2 the
  form is the susceptibility chi and the premise is the chi-orthogonal projection onto the smallest conserved space.
- The massless-state formula b0 = -(v.u')^2/(v.e3)^2 is the same statement as the stored first-stage fact that
  (1,-1,0) is massless (there v.u' = v.e3 = 0 and the ratio is free): the stored texture sits at the singular point
  of the surface D = 0, which is why the stored sum rule sees a free direction there.
- The same identity in the charged sector, m_e m_mu m_tau = |c|^3 |a0 a1^2 + (a1 - 2a2)^2|, confines the stored
  charged-lepton branch (a0 = +0.286) to a small ellipse in (a1, a2) (|a1| <= 0.043, |a2| <= 0.024): on that branch
  the charged leptons can supply at most a few degrees of mixing at every order, not only at the lemma's. All the
  certified (H) points sit on the other branch (a0 < 0). This bears on attack item 3 of the record (the Koide
  circulant against the texture c(J + delta_c E)): the sign of delta_c is not a convention once a second stage is on.
- The stored floor of a dark tower's temperature ratio from gravitational seeding
  (dark-matter.seeding-gravity-floor-dark-towers-temperature: 1.23e-3 at its reference values, lower for the
  mirror's full Standard-Model content) lies just below both mirror thresholds (1.3 to 1.5e-3 and 1.8e-3). A mirror
  heated only by the floor does not convert at all; the premise's scope needs a deposit above the floor.
- QB's remark stands: the flavour convention of the sensitivities is a question for the neutrino sector (whether
  flavour-violating neutrino couplings equilibrate in the mirror before its freeze-out).
- For cluster F (curvature coupling of the doublets): the charge term of the doublet's potential is a second place
  where a conserved charge feeds the doublet's quadratic term; none of it is in the stored one-loop content.

## Proposed text for the open-problem record

op.second-order-breaking, append to `known`:
"(30 December 2026.) Premise (H) on the real texture with no $120$, exactly
(\claimref{synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120}). The product of the light masses is
$d^{6}D^{2}/(\alpha^{2}|M_{3}|)$ with $D = b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2}$, so the lightest mass vanishes
exactly on $D = 0$: for $b_{0} > 0$ only with no second stage, otherwise on $b_{0} = -(1 - 2b_{2}/b_{1})^{2}$, the
breaking being fixed by the family vector of the massless state. Certified rational points fit both charged ratios,
the three angles and both splittings with lightest mass exactly zero ($M_{3}/\alpha = -19.56$), at most $0.1$ meV on
each sign of $M_{3}/\alpha$ ($|b_{0}| = 0.07$ at $-4.69$; $0.25$ at $10^{4}$; $0.72$ at $10^{3}$) and with $b_{0} > 0$
(at $1.6 \times 10^{5}$), and with lightest mass $45$ meV; so (H) is neither forced nor excluded beyond the Lemma's
order, and without it the mass sum is only bounded below. A real texture has $\sin\delta_{CP} = 0$, which the
stored three-sigma range for inverted ordering excludes; an inverted-ordering point fits the angles and splittings
alone. For $M_{3}/\alpha > 0$ every fit has $(M_{3}/\alpha)\|B\|^{2} > 0.169(3 - \|B\|)^{2}$. Computed and not
certified (figures in the entity's record): the boundary of the region; on the stored charged-lepton branch
($a_{0} = +0.286$) no fit with positive $M_{3}/\alpha$ and no lightest mass below $0.66$ meV, at breaking norm at
most one. The figures of 24 December are superseded."
Replace the attack item "(Added 28 December 2026.) Premise (H) as a choice of point. ..." by:
"Premise (H) as a choice of region (restated 30 December 2026). Certify the boundary of the region
$m_{1} \le 0.1$ meV of \claimref{synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120} by interval
branch and bound on the fibre over the massless state, and the computed statement that the stored charged-lepton
branch has no fit with lightest mass below $0.66$ meV; then decide whether (H) is restated as the choice of that
region, with the sign of the charged-lepton first stage it requires, or kept as a premise."

op.matter-asymmetry-origin, append to `known`:
"(30 December 2026.) The mirror's conversion, the exact part
(\claimref{synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term}). The full-equilibrium
state is stationary under every subset of decoupled pairings within a phase; the sensitivities
$1 + \tfrac{7821}{6734}y_{e}$ and $1 + \tfrac{1221}{922}y_{e}$ are confirmed for separately conserved lepton
flavours ($\tfrac{869}{994}$ and $\tfrac{407}{406}$ if the flavours equilibrate among themselves); with the charge of
the doublet's condensate added, the stored form gives the imported interpolation for every $v/T$ and the charge
lowers the doublet's potential by $\tfrac{88}{79}N^{2}T^{4}x/(869 + 333x)$, $x = (v/T)^{2}$, of which the recorded
$-\tfrac{48}{6241}\tfrac{N^{2}}{6}(v/T)^{2}T^{4}$ is the first order; with a mean-field potential an unbroken phase
exists only for $N < \tfrac{79}{4}\sqrt{\gamma}$. The lowest temperature ratio is still an estimate: it needs
$\gamma$, $\lambda$ and the entropy count, which are not stored, and lies outside linear response; with literature
values it is $1.8 \times 10^{-3}$ for the unbroken phase, and $1.3$ to $1.5 \times 10^{-3}$ for any conversion (the
recorded $1.7 \times 10^{-3}$ used the first-order charge term outside its range)."
Replace item (l) by: "(l) The mirror's threshold beyond linear response (restated 30 December 2026). With the exact
charge term of \claimref{synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term}, the cubic
term of the fermion densities and an imported thermal mass of the doublet, compute the lowest $\xi$ with an unbroken
phase and the lowest $\xi$ with any conversion; then decide what the series says about a mirror below the scope."

## What the maintainer would change, exactly
1. Add the two new entities (no assumes edges; both list the premises they test under lineage.motivated_by).
2. neutrino.h-second-stage-hierarchical, maintainer note of 28 December: the sentence "on the stored sign it needs
   a breaking size above 1 or M3/alpha of 10^4 or more" is contradicted by clause (iv)(e) of the first entity
   (|b0| = 0.72 at M3/alpha = 10^3, certified); "an inverted-ordering solution exists at breaking size 0.384" needs
   "with the stored range of delta_CP set aside". Suggested replacement: a pointer to the new entity. Statement and
   version of the premise unchanged.
3. synthesis.no-120-excludes-hierarchical-second-stage: add a pointer (note, no clause change): "beyond the Lemma's
   order the exclusion does not hold: see the new entity, clause (iv)". Its scope sentence "whether the bound
   survives on the root past the peak ... is open" is now answered in the negative for the texture as a whole.
4. dark-matter.premise-mirror-deposit-thermal-in-conserved-charges: its paragraph "Calculation behind the scope and
   the sensitivity (..., not stored as a result)" can cite the second entity for the two slopes (stating the flavour
   convention) and for the charge term; "below about 1.7e-3 no conversion at all" should read "about 1.3 to
   1.5e-3" or be dropped; the scope value 2e-3 is unaffected. A lineage or uses edge from the three mirror-share
   results to the second entity's clause (i) would replace "proof of Theorem dark-matter.mirror-tower-copy-one,
   last paragraph" as the source of stationarity.
5. store/open_problems.yaml: the texts above. Neither problem's status changes (both stay partial/open).

## Decisions for Leon
1. Premise (H): restate it as the choice of a region of the no-120 texture (centre D = 0, which needs b0 <= 0 and,
   in every certified point, the charged-lepton first stage negative), or keep it as it is. Recommendation: keep
   the statement, add the pointer; restating commits the series to delta_c < 0, against the stored 0.286.
2. Whether the three-sigma range of delta_CP counts as a stored window. If it does, the real texture excludes
   inverted ordering by itself (a stronger and cleaner statement than "rank plus smallness"), and for normal
   ordering it predicts delta_CP = 0 or 180 degrees, which the stored ranges allow.
   Recommendation: count it, and say so in neutrino.rank-one-seesaw-ordering-sum-double.
3. The stored charged-lepton branch: computed, it admits no fit with positive M3/alpha at breaking norm <= 1, and
   with negative M3/alpha only with m1 >= 0.66 meV. The stored instances (delta_c = +0.286, M3/alpha = 66, 176,
   469.5, 530.7 > 0) therefore do not extend to a full fit without a 120. Decide whether to queue the certified
   exclusion (three-dimensional box) or accept the computed statement in the record.
4. Which measure of "breaking size" the record uses: |b0| (as the 24 December figures did) or the operator norm of
   the whole breaking. They differ by a factor up to 17 on the (H) points. Recommendation: the norm.
5. Flavour convention for the mirror's sensitivities: separately conserved lepton flavours (7821/6734, 1221/922) or
   flavours equilibrated among themselves (869/994, 407/406). Recommendation: the first, as stored clause (vi).
6. The mirror below the scope: no claim, or a premise on the deposit's split between baryons and leptons.
   Recommendation: no claim; say only that with no conversion the share is the deposit's baryon fraction over c,
   between 0 and 79/28 (or 37/12).
7. Hypotheses (C) and (M) of the second entity are named in its statement and are not stored. Decide whether (C)
   becomes an imported Fact (Khlebnikov and Shaposhnikov 1996, section on the Higgs phase; I did not look the source
   up in this session, the agreement with the stored relation (a) is proved in the entity) and whether the doublet's
   thermal mass is imported (it is needed by any estimate of the threshold).
8. Literature cited from memory in this run: the mean-field thermal mass gamma = (3g^2 + g'^2 + 4y_t^2 + 8 lambda)/16
   and its inputs; g_* = 106.75; the min-max characterisation of eigenvalues (proved inline, not imported).
