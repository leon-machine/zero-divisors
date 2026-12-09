# attack-KB (cluster K, cross-pollinating and adversarial): the obstructions

Targets: op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation. Run 2026-12-09-promising.
Status: orientation, routes, choice and kill conditions written BEFORE computing; results appended below.

## Orientation (direct lookups, 9 December)
- The triangle anomaly is ALREADY stored and proved:
  synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation
  v4, clause (vi): d(X,Y,Z) = tr(X{Y,Z}) vanishes on the whole complexified gauge algebra for the left-handed
  content of synthesis.anomaly-freedom-forces-slot-content v3 (m = 1), and tr X = 0 (the gravitational statement is
  a trace count, not a computed triangle). The classification entity proves the four sums vanish iff slots odd and
  F = m copies of Lambda(C^2). Stored imports: standard-model.imported-anomaly-coefficients (Weinberg 22.4),
  synthesis.imported-adler-bell-jackiw-axial-anomaly, synthesis.imported-bardeen-zumino-consistent-covariant-anomalies,
  synthesis.imported-witten-global-su2-anomaly (pinned by ONE entity only, the slot-module/generation result).
  So target (1) is a recomputation from the stored charges and a search for what the stored statements leave out;
  refiling the coefficients would duplicate stored work.
- Stored charges (grep, not memory): five-mode module, modes 1,2 slots, 3,4,5 pairs, Y = (3n - 2k)/6, chirality the
  grading (-1)^(n+k), particle half n+k even: (0,0) (1,1)_0; (0,2) (1,3bar)_{-2/3}; (1,1) (2,3)_{1/6};
  (1,3) (2,1)_{-1/2}; (2,0) (1,1)_1; (2,2) (1,3bar)_{1/3}  (synthesis.anomaly-freedom-forces-slot-content,
  synthesis.spin10-clause-content-is-the-neutral-singlet-choice, synthesis.light-ray-gauge-currents-...).
  The two doublets: even elements of Cl(3,0), weak bivectors on the left, hypercharge on the right with rational y
  (synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge v1); scalars enter no triangle.
- Stored tree level: synthesis.yang-mills-with-dirac-fermions-...-tree-level v1 (i): the first-order coupling is
  gauge invariant exactly when f is totally antisymmetric and the mass matrix COMMUTES with every generator; residual
  -(m_i - m_j)(X_a)_ji Pi(1) for unequal masses. This is the vector-like case. Hurth 1995 (imported) is vector-like.
  Nothing stored treats a chiral generator at tree level.
- (KF) v5: premises the interacting charge "for the series' matter content"; its text lists as not established:
  chiral couplings, the two doublets in the 't Hooft gauge, gravitational backgrounds, the adiabatic limit.

## Routes
R1 (the record's own). Recompute every triangle coefficient and the global count from the stored charges, on the
   five-mode module itself (operators, not the multiplet list), including the full symmetric tensor on the gauge
   algebra and the trace; add the two doublets (no contribution) and the Witten count. Delivers a confirmation and
   the check that the stored statements are complete; fails to be new if nothing is missing. Kill K2.
R2 (another subject: the stored tree-level BRST results, turned against the chiral content; chosen for filing).
   The stored first-order theorem's condition "M commutes with every X_a" is the vector-like case. With a chiral
   generator X = V + A gamma_5 the residual of the Dirac sector acquires an axial part (m_i + m_j) A Pi(gamma_5).
   Derive: (a) the exact residual; (b) with the free differential of a massive vector and its Goldstone mode
   (stored 't Hooft-Feynman quartet), the Dirac sector is a divergence exactly when the Goldstone couples to the
   Dirac line with scalar part fixed by [M, V] and pseudoscalar part fixed by {M, A}; for a massless gauge field
   exactly when the generator is vector-like on the massive fields; (c) on the stored particle half, from the
   stored charges: which mass bilinears are gauge invariant (expected: only the neutral singlet's own), and the
   subalgebra that stays vector-like once Dirac masses are present (expected: su(3) + u(1) of T_3 + Y, dimension 9,
   leaving 3 vectors that must be massive with Goldstone couplings). This decides what of "(KF) for chiral
   couplings" exists at first order and shows that neither the stored tree theorem nor the Hurth import reaches the
   stored content with any charged mass.
R3 (own, adversarial on KA). Chiral and massive versions of KA's Dirac loop: (a) with chiral vertices the massless
   two-point integrand is exactly half the vector one plus a pseudoscalar part antisymmetric in the two vector
   slots (zero after any covariant integration); (b) with a Dirac mass and chiral vertices the m^2 term of the
   vector trace is absent, so the fermion loop is not transverse by an exact m^2 term; (c) hypothesis (Sh) of KA
   against the stored schemes (zero-momentum subtraction needs a massive loop; the stored BMHV result breaks
   transversality for chiral loops by a finite term).
R4 (cross-pollination, op.order-four-anomaly-and-sixteen and the bridge-hunter's lead). The mod-16 count against
   the perturbative coefficients: whether the triangle sums see the neutral singlet (expected: no; sixteen and
   fifteen components have the same sums).

Choice: R1 first (short, decides K2), then R2 as the entity (a theorem at tree level, the order at which chirality
first bites the BRST charge; exact algebra at rational momenta, same standard as the stored tree results), R3 and
R4 as findings. Reason: R1's result is stored already; R2 is the one statement that the store lacks and that
bears on what (KF) still premises.

## Kill conditions (pre-registered, before computing)
- K2 (run): some triangle coefficient, the trace, or the doublet parity is nonzero on the stored charges. File it.
- KB-a: the stored operators' full symmetric tensor differs from the stored clause (vi) (a missing component, a
  normalisation under which a sum does not vanish), or the stored sums 10/3 (Y^2) and 95/54 (Y^4) are not reproduced.
- KB-b (R2): the axial residual is a divergence for a massless gauge field after all (then chirality costs nothing
  at first order and R2 is empty), or the Goldstone coupling that removes it is not determined by the masses.
- KB-c (R2, stored content): a gauge-invariant Dirac mass bilinear exists on the stored particle half, or the
  vector-like subalgebra of an aligned mass is not of dimension 9.
- KB-d (R3): the chiral massless two-point integrand is not half the vector one up to a part antisymmetric in the
  vector slots.

## Results

### R1. The anomaly coefficients from the stored charges (computed; K2 and KB-a did NOT fire)
Script: work/KB/r1_anomaly.py (exact; the five-mode module, particle half n+k even, generators the
number-conserving bilinears, Y = diag(1/2,1/2,-1/3,-1/3,-1/3) on the modes).
- Components (n,k): dimension, Y = (0,0): 1, 0; (0,2): 3, -2/3; (1,1): 6, 1/6; (1,3): 2, -1/2; (2,0): 1, 1;
  (2,2): 3, 1/3. Sixteen components, the stored list.
- tr X = 0 for all twelve generators (gravitational U(1): sum Y = 0).
- d(X,Y,Z) = tr(X{Y,Z}) = 0 on all 1728 ordered triples of a basis of the complexified gauge algebra. This covers
  SU(3)^3, SU(3)^2 U(1), SU(2)^2 U(1), U(1)^3 and every mixed component in one computation.
- Separately: [SU(3)]^2 U(1) = 0; [SU(2)]^2 U(1) = 0; sum Y^3 = 0; SU(3)^3: 2 triplets - 2 antitriplets = 0
  (weak multiplicity counted); the quark doublet alone has sum Y^3 = 1/36 (the stored number).
- Sums that are NOT anomaly sums, as stored: sum Y^2 = 10/3, sum Y^4 = 95/54 (reproduced).
- Global SU(2): 4 left-handed weak doublets per generation (3 colours of (1,1), one (1,3)); even. With n_g
  generations 4 n_g. The imported Witten Fact applies; the count is stored only inside the generation-number
  result (synthesis.slot-module-makes-the-faces-...), not in the triangle result.
- The two doublets are scalars: no triangle, no contribution to the doublet parity. The neutral singlet (0,0) has
  zero rows in every generator, so sixteen and fifteen components have identical coefficients (R4).
Verdict: the standard one-loop obstruction to the interacting charge vanishes on the stored content. This was
already stored (the triangle result v4, clause (vi)); nothing is filed for it. Two gaps in the stored statement,
neither an error: (a) the gauge-gravitational coefficient is a trace count, no gauge-gravitational triangle is
computed in the store (matters for the (KF) item "on gravitational backgrounds"); (b) the triangle result does not
state the global count.

### R2. Chiral couplings at first order (FILED; proved; KB-b and KB-c did NOT fire)
Entity: synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields
(status proved; lint 0/0, checkone 6/6, mutants ok on all six functions, check4 0 errors).
- (i) proved: Pi((p-p')(V + A e)) = (m-m')V Pi(1) - (m+m')A Pi(e) + two terms on the free equations; e the vector of
  the odd extension Cl(2,3), Q(e) = 1, e = -I_4 I_5 (the stored chirality with the central unit).
- (ii) proved, both directions: s_0(j_a.A^a + phi^a y_a) is a divergence on free solutions iff
  mu_a S_a = [M, V_a], mu_a P_a = {M, A_a}. Massive vector: the Goldstone coupling exists, is unique, fixed by the
  masses. Massless gauge field: vector-like on massive fields. Necessity is proved at points over span{1, I_5}:
  with real momenta a massless gauge field and equal masses have NO point of total momentum zero, which is why the
  stored vector-like theorem's necessity argument could not have seen the axial case.
- (iii) proved, counts computed, from the stored charges: the only gauge-invariant mass form on the particle half is
  the neutral singlet's square; colour-invariant Dirac forms: 8 = two weak doublets of Y = +1/2, two of Y = -1/2;
  annihilator of a nonzero one: 9 (aligned: colour and T_3 + Y) or 8 (misaligned). Any Dirac mass forces at least
  three massive vectors with Goldstone couplings -(T.mu)/mu_T; the count 9 + 3 of the stored quartet result,
  reached from the fermion side.
- (iv) identity proved, reading argued: the Dirac loop with insertions u(v + a e) has numerator
  (v^2+a^2) N_V - 8 a^2 m^2 (u.w) - 8 v a lambda I_5; contracted with k it is a shift difference minus
  8 a^2 m^2 (k.w)/(D D'). Transverse (under shift and reflection invariance) exactly when a m = 0.
Labels: (i), (ii), (iii) proved; (iii) counts computed; (iv) identity proved, reading argued. Transport-absent.
Prior art confirmed by lookup in this session: Duetsch and Scharf, hep-th/9612091, Sec. 5, relations (5.3)
(c = i(m_e - m_nu)/m_W b, c' = i(m_e + m_nu)/m_W b': the same relations), free variation (2.7), (2.8).

### R3. Attack on KA (one-loop transversality at gauge parameter one)
KA filed a check for synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-
taylor-logarithms (no entity.md at the time of reading). Its numbers agree with the textbook values I know from
memory (5/3 C for the two-point log at xi = 1, 2/3 for the three-point, 1/2 and -1/2 for the ghost functions,
giving -11/3 C). Not attacked further. What I would put to a referee:
1. Scope of the Dirac loop. KA's Dirac loop is vector-coupled. On the stored content it applies to exactly nine
   directions (colour and T_3 + Y for aligned masses, R2(iii)(c)); for the other three the Dirac loop is not
   transverse, by -8 a^2 m^2 (k.w)/(DD') (R2(iv)). For massless chiral fields the loop is (v^2 + a^2) times the
   vector one plus a part odd about the loop centre, so "4/3 per Dirac field" becomes 2/3 per Weyl field with its
   own index; per generation the index sums are 2 (colour), 2 (weak), 10/3 (sum Y^2): 4/3, 4/3, 20/9.
2. Hypothesis (Sh) (shift and reflection invariance of the integration). The one-line terms h(l) = (2 l.b - 5/4
   k.b)/Q(l) are of degree -1: a shift of a cubically divergent integral. No four-dimensional cut-off integration
   has (Sh) for these; the stored regulator-free scheme (zero-momentum subtraction at the integrand level) does not
   exist for a massless loop (the Taylor terms at k = 0 have 1/Q(l)^3 l^2: an infrared logarithm at l = 0 at the
   order needed, the same defect the stored self-energy result records on shell; argued, standard). The scheme in the store that has
   (Sh) is the imported dimensional regularisation. There the stored BMHV result says the chiral loop is NOT the
   four-dimensional integrand: it breaks transversality by the finite local term -(e^2 Y^2/48 pi^2) Q(q) g, removed
   by a finite counterterm. So for the series' chiral content "transverse under (Sh)" is true as a statement about
   the four-dimensional integrand and false in the one stored scheme that realises (Sh) for the gauge loop, before
   the stored finite counterterms. KA's entity should name (Sh) as a hypothesis on the integration in its title or
   one-liner and say that for chiral matter the scheme that realises it needs the stored counterterms.
3. Massive vectors. In the 't Hooft-Feynman gauge the W and Z self-energies are not transverse; the identity there
   involves the Goldstone two-point and mixing functions. KA's clause (2) ("which stored results need which
   identity") should say that its identity is for the unbroken directions.
4. The Slavnov-Taylor relation is checked for su(2) (the stored bivectors); for su(3) it follows from the colour
   algebra alone (tr(ad ad ad) = 1/2 f tr(ad ad)), which KA's part (E) checks. No objection.
None of this refutes KA's arithmetic. KB-d did not fire.

### R4. Cross-links (bridge-hunter's lead; argued unless marked)
- Computed: the neutral singlet contributes zero to every anomaly coefficient of the TWELVE STORED generators and
  to the doublet count, so no perturbative or Witten condition of the stored gauge algebra distinguishes sixteen
  from fifteen components (agrees with the stored record of op.order-four-anomaly-and-sixteen).
- Corrected in the fix round (bridge link B4; computed, work/KB/r1_anomaly.py, last block): this is false as soon
  as X = 5 - 2N (N = n + k; B - L up to hypercharge) is adjoined, and X is number-conserving, so inside u(5).
  Rows (tr X, tr X^3, tr X^2 Y, tr X Y^2, [SU(2)]^2 X, [SU(3)]^2 X):
    sixteen, the empty state as the singlet:   (0, 0, 0, 0, 0, 0)
    fifteen (no singlet):                      (-5, -125, 0, 0, 0, 0)
    sixteen, the full state as the singlet:    (-10, -250, 0, 0, 0, 0)
  So with anomaly freedom required of an adjoined X the triangle sums fix both the sixteenth component and which
  neutral state is the singlet (the empty one). tr N = 40 on the sixteen and on the fifteen, 45 with the full
  state: N alone cannot be gauged. Stored already: U(1)_X is anomaly free on the sixteen; not stored: that the
  same sums separate the halvings. No entity filed (bridge instruction).
- Computed (R2(iii)(a)): the neutral singlet's square is the ONLY gauge-invariant mass form on the particle half.
  Argued: an order-four element acting with one odd charge on all sixteen components multiplies every mass form by
  its square, the grading, so it forbids this form too: the unique mass that the gauge algebra allows is exactly
  the one the order-four element forbids, which is the stored statement that the Majorana element breaks omega to
  the grading, read off the mass forms. Not filed (a remark on a stored result).

### (3) What is left of the (KF) v5 clause "for the series' matter content"
- Chiral couplings, one loop: the obstruction (the gauge anomaly, with the global count) vanishes; stored.
- Chiral couplings, first order: now a theorem (R2). Its content changes the list: "chiral couplings" and "the two
  doublets in the 't Hooft gauge" are ONE item. A chiral direction acting on a massive field must be massive and
  must have a Goldstone mode coupled to the Dirac line with a coupling fixed by the masses; without the scalar
  sector the first-order condition already fails. Only for massless charged matter is "chiral couplings" a separate
  item.
- Reached by a stored imported Fact: the colour sector with massive quarks. Colour annihilates every mass form
  (R2(iii)(c)), so the quark multiplet is a vector-like Dirac multiplet with M commuting with the colour
  generators, the hypothesis of the Hurth Fact (su(N), Dirac fermions, Feynman gauge, formal series, switching
  function kept). The same holds for T_3 + Y as an abelian direction, but the Hurth Fact is for su(N) and the
  stored abelian results are one-loop; no stored Fact covers colour and charge together.
- Reached by no stored Fact: the weak and hypercharge directions with the two doublets beyond first order (the
  physical scalars' couplings at second order, the potential at third order, loops); gauge fields WITH matter on
  gravitational backgrounds (the stored Hollands clause is pure Yang-Mills; the gauge-gravitational coefficient is
  stored as a trace count only); the adiabatic limit (nothing stored; every stored statement keeps the switching
  function).
- Literature that would reach more (NOT imported; see decisions): Duetsch-Scharf and Aste-Duetsch-Scharf (one
  physical scalar, tree level to third order, anomaly at third order; looked up); E. Kraus, The renormalization
  of the electroweak standard model to all orders, hep-th/9709154 (abstract looked up: all orders by algebraic
  renormalisation, Slavnov-Taylor identity; the abstract does not state the Higgs sector or the anomaly
  hypothesis); for two doublets I know no all-orders source (from memory: the general cohomological results of
  Barnich, Brandt and Henneaux would be the route).

## Kill conditions
K2: not fired. KB-a, KB-b, KB-c, KB-d: not fired.

## Unexpected links
1. The stored quartet count (nine massless, three massive vectors, from the scalar side with the neutral aligned
   vacuum as input) is reproduced from the fermion side: the annihilator of an aligned Dirac mass form on the stored
   half has dimension 9. The fermion side adds the alternative: 8 for misaligned masses (charge-breaking).
2. The first-order tree condition for a massless gauge field (a m = 0) and the one-loop transversality defect of
   the Dirac loop (-8 a^2 m^2) are the same condition.
3. The Dirac mass forms of the stored half are weak doublets of hypercharge +1/2 AND -1/2, two of each. One doublet
   and its conjugate, or two doublets of opposite hypercharge, both serve; the stored 't Hooft entity gives both
   doublets the same rational y (instance y = 1/2), so on that reading each sign of form is served by a doublet or
   by a conjugate doublet, and which doublet couples to which form (the Yukawa pattern) is not fixed there.
4. Necessity of the first-order condition needs points with coefficients in span{1, I_5} (U3): real kinematics has
   no point for a massless gauge field with an axial coupling to one massive field. A use of the odd extension's
   central unit as scalars that is forced by the problem.
5. The only gauge-invariant mass form is the neutral singlet's, and it is what the order-four element forbids (R4).

## Proposed text for the open-problem record (op.qft-non-abelian-gauge-fields, `known`)
(9 December 2026.) Chiral couplings at first order. For a Dirac line with chiral generators $V_{a} + A_{a}e$ ($e$
the vector of the odd extension) and a massive vector with its Goldstone mode, the Dirac sector of the first-order
coupling is a divergence under the free differential, on free solutions, exactly when the Goldstone couplings are
$\mu_{a}S_{a} = [M, V_{a}]$, $\mu_{a}P_{a} = \{M, A_{a}\}$; a massless gauge field must be vector-like on massive
fields. On the stored generation no Dirac mass form is gauge invariant, the colour-invariant ones are weak doublets
of hypercharge $\pm\tfrac12$, and a nonzero one is annihilated by at most nine generators (colour and, for aligned
masses, $T_{3} + Y$), so any Dirac mass forces three massive vectors with Goldstone couplings fixed by the masses
(\claimref{synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields}).
So the stored vector-like theorem and the Hurth import reach, of the series' content, the colour sector with massive
quarks, and nothing in the weak and hypercharge directions once a charged field has a mass; there the chiral
couplings and the scalar sector are one item. The anomaly coefficients were recomputed from the stored charges
(all components of the symmetric tensor, the traces, four weak doublets per generation): the one-loop obstruction
vanishes. Standard physics in the store's language; transport-absent.
Proposed line for op.order-four-anomaly-and-sixteen (`known`): "(9 December 2026; computed, not stored.) With
$X = 5 - 2N$ adjoined to the gauge algebra (inside $\uu(5)$), $(\mathrm{tr}X, \mathrm{tr}X^{3})$ is $(0, 0)$ on
the sixteen with the empty state as the neutral singlet, $(-5, -125)$ on fifteen and $(-10, -250)$ with the full
state as the singlet, the mixed sums with $Y$, $\su(2)$ and $\su(3)$ vanishing in all three: the triangle sums of a
gauged $X$ fix the sixteenth component and the neutral-singlet bit, the continuous face of the count modulo
sixteen (that the second is the reduction of the first is argued only)." 
Attack item 1, add: "(9 December 2026.) Left: the weak and hypercharge directions with the two doublets beyond
the Dirac sector at first order (bosonic sectors with massive vectors, the physical scalars at second order, loops);
gauge fields with matter on gravitational backgrounds; the adiabatic limit. The colour sector with the stored quarks
is within the Hurth Fact."

## What the maintainer would change, exactly
1. open_problems.yaml, op.qft-non-abelian-gauge-fields: append the paragraph above to `known`, the sentence to
   attack item 1, and the new id to `entities`.
2. (KF) text ("What of (K4) is covered", item (2) or (3)): one sentence citing the new result, and the remark that
   the colour sector with the stored quarks satisfies the Hurth Fact's hypothesis.
3. Triangle result (v4), clause (vi): optionally add the global count (four weak doublets per generation, Fact
   synthesis.imported-witten-global-su2-anomaly). Wording only; a maintainer edit, not done here.
4. The pinned vector-like theorem: a cross-reference from its clause (i) to the chiral case.

## Decisions for Leon
1. Import or not: Duetsch-Scharf (hep-th/9612091) and Aste-Duetsch-Scharf (hep-th/9702053) for the electroweak
   theory at first to third order on tree level (one physical scalar). I looked both up (the first in full text
   through a summarising fetch: sections and equation numbers confirmed; the second by abstract) and did NOT import:
   the first-order content is now derived, the rest is for one doublet, and I did not read the text verbatim.
   Recommendation: no import now; import if a later run derives the second order for the two doublets and needs
   the comparison.
2. Kraus 1998 (all orders, algebraic renormalisation): abstract only; it is the natural import for "the charge
   exists for the electroweak sector with one doublet", but its hypotheses must be read first. Recommendation: a
   lookup task, then decide.
3. Restate (KF) so that "chiral couplings" and "the two doublets" are one item, and so that the colour sector is
   marked as covered by the Hurth Fact (given this result's clause (iii)(c))? Recommendation: yes.
4. The adiabatic limit: nothing stored reaches it and no stored result uses it. Recommendation: drop it from the
   premise's assertion (state the charge as a formal series with the switching function kept, as the Hurth Fact
   does), or keep it as the named open item.
5. The Yukawa pattern of the two doublets (which doublet, or conjugate doublet, couples to which of the four
   Dirac forms) is not fixed by the stored scalar-sector entity; the forms need both signs of hypercharge.
6. KA's hypothesis (Sh): require that the entity name it and say which stored scheme realises it (R3, item 2).
