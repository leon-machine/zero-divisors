# Referee D: discretisation and the eternal hole (run 2026-12-03-r-theorem)

Blind: findings/ and work/ not read. Read: the three entities (entity.md, proof-main.tex, check.py), their
pinned premises at the pinned versions, (R) v4, and the stored neighbours named below. No orchestrator
check4 log for these three entities was present in the run folder (only baseline logs), so none was read;
check4 was not run by me. `tp.checkone` under /tmp/gate-1.lock: 6/6, 4/4, 4/4 pass.
Scripts: verify/RD/recompute.py (my recomputations, exact, prints ALL OK), verify/RD/e*/check.py (perturbed copies).

Short names: E1 = synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state,
E2 = synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space,
E3 = synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge.

## Verdicts

| Entity | Verdict |
|---|---|
| E1 | SOUND WITH FIXES (one missing proof line; summary levels must say where the content lies) |
| E2 | SOUND WITH FIXES, with clause (iv) OVERSTATED under hypothesis (A) as written, and the title missing (A) |
| E3 | SOUND WITH FIXES (assembly is correct; title, one-liner and clause (iv) heading overstate; two note errors) |

None of the three derives a period, and each says so. None has (R) or (N+) in its past cone (checked with `cone`).

## E1: ladder wording on window modes

Proof steps checked: (i) to (vi) all hold. Conventions agree with hawking.i-state-continuum@5 and the
quasi-free Fact @2 (two-point function, sign of the flow, KMS side). Pinned versions are current (5, 2, 2).
Past cone: 7 entities, 3 proved, 4 imported, no postulate. holds_given derived: none.

Point 1 (is the single-mode clause tautological). Yes, taken alone: the effective weight is defined by
m(varpi_f) = n_f, so "gluing relation at beta at weight varpi_f" holds for every state with 0 < n < 1, at every
period, for one weight. The entity says this, but only in formal (vi) (parenthesis), in (v)(b) and in the
extraction note. The technical, lay and one-liner levels do not. The real content is: (a) confinement of the
weight to the hull of the mode's spectral support, (b) the joint product statement on disjoint windows (ii),
which is not tautological (it fails for straddling modes, and I confirmed it also fails inside one window:
correlation 96/2023 between two orthogonal modes of one window in my instance), (c) the flow error (iii),
(d) the variance bound (iv), (e) the converse (vi).

Width constant recomputed (my instances, exact, with rational enclosures of the logarithms):
- masses 1/2 at e^{beta x} = 1 and 4 (mean 2): n = 7/20, shift 1/60, beta^2 V = (ln 2)^2; 432 (1/60)^2 <= (ln 2)^4 holds; ratio 0.0347.
- near the extremal point (q = 56/15 near 2 + sqrt 3, spread y = 101/100): shift 861/180748037, ratio shift/(beta^2 V) = 0.0481121 against 1/(12 sqrt 3) = 0.0481125. So the constant is right and is sharp (a constant below 0.04811 fails on this instance). The entity does not claim sharpness; it could.
- m'' = (beta^2/4) t (1 - t^2) agrees with E2's form beta^2 m(1-m)(1-2m).

Converse (vi) checked: invariance gives [A, E(I)] = 0; the hypothesis forces 0 < n < 1 and m_p(b) <= <f,Af> <= m_p(a) on each window; block norm at most (p/4)(b - a); partition of mesh epsilon gives A = m_p(h). Correct. It needs all windows of arbitrarily small width and invariance; both are stated.

Fixes (exact):
1. (iv)(b), proof gap. The proof shows only that n_f - m(xbar) has the sign of xbar. The stated conclusion |varpi_f| <= |xbar_f| ("nearer zero") also needs n_f <= 1/2 for xbar > 0. Add: "1/2 - (1/2)[1/(1+qy) + y/(y+q)] = y(q^2 - 1)/(2(1+qy)(y+q)), positive for q > 1, so n_f < 1/2 and varpi_f > 0" (verified exactly in recompute.py). The check tests 1 < qe < q on instances, so the claim is true; the proof text is one line short.
2. One-liner, replace by: "Given the continuum I-state at a period, the single-mode wording of (R) holds on every mode at that period at the weight defined by the mode's occupation; the content is that this weight lies inside the mode's spectral window, that disjoint windows give the Gibbs product state, and that the phase flow is within time times width of the true flow." Add the same sentence ("on one ladder alone the gluing relation holds at any period for one weight; what carries content is the confinement") to technical and lay. Lay: "is thermal at exactly the same temperature" should become "is occupied exactly as a single-frequency mode at that temperature would be, for a frequency inside its band".
3. State once that the pinned theorem's "beta = 2 pi/kappa" is any beta > 0 (kappa > 0 arbitrary); the entity uses general beta.
4. Reading, sentence "The results that use (R) through the occupation n_k ... obtain it with omega_k read as the effective weight": label it as a reading that gives nothing for dependants taking omega_k from (Q); there n_k is obtained to within (iv), or exactly only by the tuning of (v)(c), which uses the period. (Decision 3 already asks; the sentence itself reads stronger.)
5. Check weakness, optional: check_another_period_moves_the_weight_out_of_the_window compares pinned rationals only (no state is built). Acceptable, since the second check computes 18/7.

Perturbations (all detected): Fermi symbol 1/(1+2q); constant 4/27 to 4/28; converse state at the same period (weight then inside the window, check fails as it should); spectral point 3 moved to 4; "straddling" mode put inside one window.

## E2: no exact ladder inside the continuum

Proof steps checked.
(i) Asymptotic abelianness: {tau_t(a*(f)), a(g)} = <g, e^{I_4 t h} f> tends to 0 by Riemann-Lebesgue, which is exactly where (A) enters, and (A) is stated before the clauses. Graded commutation on monomials, density and isometry: correct. Eigen-elements: even part central, odd part satisfies x_1 x_1^* = -x_1^* x_1, hence zero: correct. One unstated ingredient: "the centre of the CAR algebra is the scalars" (simplicity of the CAR algebra, standard, Bratteli and Robinson Vol. 2 Thm 5.2.5 from memory). Name it as imported, or pin a stored Fact if one covers it.
(ii) Correct; duplicates E1 (i) and, for one mode, hawking.gibbs-states-are-kms-conversely-finite.
(iii) Correct. G is real-analytic in beta (uniformly on the compact support), G(0) = 0 always, G identically zero iff all odd moments of mu equal those of the point mass at varpi; with a density this forces varpi = 0 and mu symmetric. "No accumulation point in [0, infinity)" is right (0 is an isolated zero of G unless G vanishes identically). The reading "fitted to the period" is fair: for a given packet and nonzero weight the periods of exact agreement are a discrete set. Instance recomputed by my own route: masses 11/50, 3/50, 18/25 at -5, -1, 3 give mean 1, occupation 1/3 at beta, 92896/333125 at 2 beta (against 1/5), 15550/56601 at 3 beta (against 1/9), third moment -203/25. Confirmed.
(iv) OVERSTATED as written. The proof places bumps at -L and at -b, so it needs the spectrum of h to be all of R with Lebesgue class (the half-generator, h = -+ kappa w). Hypothesis (A) alone does not give that, and (A) names the s-wave sector (multiplication by the frequency on L^2(R_+)) as an instance. There the clause is false: every packet has n < 1/2 in every m_beta' (so n* = 2/3 is not attained), no packet has mean varpi < 0, and the ground-state symbol gives n = 0. True weaker statement on h >= 0: for varpi > 0 the attainable occupations in the state at beta' are exactly the interval (m_beta'(varpi), 1/2) (Jensen, strict), so a packet of mean varpi meets the ladder wording at period p exactly for 0 < p < beta', and at no p >= beta'. Fix: state (iv) under "(A') h has Lebesgue spectrum on the whole line (the half-generator)", and either drop the s-wave example from (A) or add the weaker statement for it.
(v) Correct. (a): a stationary symbol on the half-generator is s(w); D homogeneous of degree -1 on the quadrant; square integrable near the corner forces D = 0 by equal dyadic shells. (b), (c) are stored material (see duplicates).

Fixes (exact):
1. Title. The stored Definition obj.hawking.continuum-mode-space v2 includes the pure point case (h on l^2(J), "the countable mode space ... is the case"), where exact ladders exist. The title must carry the hypothesis: "No exact ladder for (R) on a mode space of absolutely continuous spectrum".
2. Clause (iv) as above.
3. Units. The ladder wording is written with J = e_2 e_3 and then applied to ladders a(f), a*(f) of CAR(h), whose unit is I_4 (conventions U1; E1 and E3 use I_4 there). Write the wording with I_4 on continuum ladders and keep J for the radial atom only, as E1 does.
4. Extraction, "Near entries, none a duplicate": add synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages (i), which already states "no closed subspace invariant under h has point spectrum: an array is a fibre of the continuum and not a Killing-invariant subsystem of it", and synthesis.positive-null-energy-gives-r-premises (iv) ("the boost has no eigenvectors on the continuum"). The one-particle half of clause (i) is those; what is new to the store is the algebra-level statement (not only quasi-free maps), and the entity should say exactly that.
5. Lay: "so the assumption as written cannot be a consequence of anything proved there" should be "so the assumption as written cannot hold on any subsystem of the continuous picture" (the result excludes ladders that are subalgebras with the restricted flow; it does not exclude other identifications). Also "matches the Hawking temperature only approximately" must say at which weight (the packet's mean, or one prescribed in advance): E1's lay says the same mode is thermal "exactly", at the effective weight. As written the two lay levels read as contradicting each other; they are one fact with two choices of weight.
6. Clause (v): move (a) and (b) to E3 (see "Home of the D3 analysis"); keep (c). Shorten the one-liner accordingly (it currently states four results).
7. Pins: the proof uses the quasi-free symbol calculus and, in (v)(a), KMS uniqueness; pin hawking.imported-quasi-free-states-car-algebra@2 (uniqueness is reachable through hawking.i-state-continuum@5, and within quasi-free states its clause (3) suffices; say which is used).
8. (v)(c) repeats E1 (iv)(a) (strict Jensen on positive frequencies), although the note says such clauses were dropped. Cite E1 instead.
9. No check exercises clause (i), the headline (the first check verifies the opposite fact, that the radial atom's ladder has a phase flow, and clause (ii)). Analytic content in the proof text is permitted; optionally add an exact finite instance of the odd-element step (in Cl(2,2), an odd x with x y = Theta(y) x for all generators is zero).

Perturbations (all detected): spectral points (-5,-1,3) to (-5,-1,4); kernel 1/(u+v) to 1/(u+v+1) (not homogeneous); J = e_1 e_2 (does not commute with the ladder); doubled-period assertion altered.

## E3: (R) on the eternal hole

Every pinned version is current and says what the proof takes from it:
- stationary-generator-states-and-the-edge-scaling@2 (i), (ii), (iii): boost = weight-1/2 scaling; bounded homogeneous remainder vanishes; the family omega_c^x. Yes.
- local-normality-at-the-edge@4 (iv), (v): stationary plus local Hilbert-Schmidt at the edge gives omega_0; products fail. Yes. (Its (iv) is worded "let the horizon be in the scope of (N+)"; that is a scope phrase, the premise is not assumed, and the eternal hole is in that scope.)
- microlocal-condition@6 (i), (ii): yes.
- hadamard-scaling-limit-premise@8 (b): W = W_0 (x) id + r + D with r bounded per pair of profiles, D smooth. Yes.
- null-vacuum-on-a-horizon-generator@1 (iii): half restriction is the I-state at 2 pi/kappa, unique, sign fixed. Yes.
- euclidean-section-period@6: kappa = f'(2M)/2 = 1/(4M). Yes.
- E1@1 (i) to (iii), (vi): yes (subject to E1's fixes).
holds_given (derived): empty. Confirmed.

But "Past cone: no postulate" in the extraction note is not what `cone` returns: the past cone (79 entities) contains four postulates, synthesis.premise-the-bit, synthesis.premise-superposition-over-the-integers, synthesis.premise-minimal-non-commutativity and synthesis.continuum-completion-premise. They enter only through hadamard-scaling-limit-premise@8 (whose own cone of 74 has them; not through `uses` edges, so they do not appear in holds_given), that is only through form (E2d). They are the programme's foundational premises, not thermal ones; (R), (N+), (Q) are absent. synthesis.imported-kay-wald-uniqueness-and-no-go is also in the cone although the note says "not used". Fix the note: "no thermal postulate; neither (R) nor (N+); forms (E2a) to (E2c) have no postulate in their cone; form (E2d) inherits the four foundational premises and the imported Facts of Theorem (HS)".

Steps the author labels argued:
- The Killing flow is the carrier's boost. In the formal statement this is asserted as fact ("For the eternal hole of mass M ... beta_t is the action of the Killing flow with t the Killing time") inside a theorem of status proved; the computation is in synthesis.positive-null-energy-gives-r-premises (iii)(a), which is not pinned and has (N+) in its cone. The Reading says it is "part of the setting". Fix: make it a named hypothesis (E0) in the formal statement ("the Killing flow acts on the generator field as beta_t, trivially on K; computed in ... (iii)(a), a clause that does not use that theorem's premise; not pinned here"), or label that sentence "(setting; argued)". The mathematics (affine parameter u = e^{kappa s}/kappa, dilation about the edge) is standard and I have no objection to it. Note that (E1) in each K-component also needs the flow to map each generator to itself, which holds for the Killing horizon.
- A chart containing the bifurcation surface. (E2d) is a hypothesis ("a gravitational field whose derived metric is smooth and globally hyperbolic on a region containing the edge points"), so the theorem is correct as a conditional. Whether the Schwarzschild field has such a gauge is not stored. E2 and the stored local-normality result say flatly that the bifurcation surface "is not carried by a single gravitational field on flat spacetime"; E3 says "in the store". Reconcile: (E2d) needs only a field on a neighbourhood of an edge point (which is all Theorem (HS) uses), so word it locally and say that no such field is stored. From memory, not read: Lasenby, Doran and Gull (1998) argue that the full Kruskal extension is not a global solution in Gauge Theory Gravity; if so, a global "Kruskal gauge" (decision 3) may not exist and only the local wording is safe. Flag for Leon.

Point 4 (is it presented as a Kay-Wald-type characterisation). The extraction note, the Reading, the technical level ("the hypotheses are those of Kay and Wald's theorem") and the lay level ("a known result of standard physics") are candid. Three places are not:
1. Title and one-liner say "(R)" and "(R) holds at 2 pi/kappa". What is delivered is the continuum form of (R) on the generators and the window-ladder wording at effective weights; the stored (R) is on the radial atom's ladders with unit J, and E1 says that identification is not supplied. Title: "The continuum form of (R) on the eternal hole from boost stationarity and an edge condition". One-liner: "For the eternal hole, a boost-stationary gauge-invariant quasi-free state of the generators' modes that is regular at the edge is the null vacuum (the Kay-Wald mechanism for the Dirac field on the generator algebra, assembled from stored results), so the continuum form of (R) holds at 2 pi/kappa and its window-ladder wording at effective weights; on the exterior half the hypothesis is equivalent to the conclusion."
2. Clause (iv), heading "Not a renaming of (R)" and its last sentence "the hypotheses do not restate the conclusion: they are a condition across the edge, which the modes of one half do not see". This contradicts E2 (v)(a), which is correct: the one-sided condition (E+) on the exterior half alone is equivalent to the conclusion there, so the exterior modes see all of the hypothesis that bears on them. (R) is a statement about exterior modes. True statement, at every level: "Within stationary gauge-invariant quasi-free states: on the whole generator (E1)+(E2) is strictly stronger than the thermal statement on the two halves (the excess is the cross-edge block, witness omega_1^x); on the exterior half its content, posed one-sidedly as (E+), is equivalent to the continuum form of (R). The theorem is a uniqueness (characterisation) statement: the hypothesis names no period, and the 2 pi comes from the Mellin symbol of the null vacuum." Heading: "(What is and is not equivalent; proved)".
3. The equivalence on the half should also be called what it is: both sides single out one state within the class, so they are equivalent for that reason alone. It is not evidence of circularity, and "holds trivially" (the note) is the right word; the formal clause should use it.
4. Formal (iii) should repeat E1's caveat: weights are the effective weights (defined from the occupations), and the ladders are window ladders of the continuum (unit I_4), not the radial atom's.

Check weaknesses (not blocking): the coefficient -(1/24)(c^-2 - 1) is evaluated from its own formula, not computed (I recomputed it from 1/(2c sinh(y/2c)) - 1/(2 sinh(y/2)) with cosech z = 1/z - z/6 + 7z^3/360: linear coefficient confirmed at c = 1/3, 1/2, 1, 2, 3, and the stored mixture's cubic coefficient 21/5760 as a by-product); the "bounded homogeneous remainder vanishes" check samples two kernels. Window number 701/3380 and weight 2679/701 recomputed by hand.

Perturbations (all detected): rotor (cosh, sinh) = (5/4, 3/4); c = 3 product replaced by c = 1 (then the weight stays in the window, check fails as it should); f = 1 - 2M/r^2; anticommutator weight.

## Points 2 and 3: consistency, and the home of the D3 analysis

E1 and E2 are consistent. E1 (v)(c) (prescribed weights met by tuning) and E2 (iii) (exact agreement only on a discrete set of periods) are the two halves of one statement; E1 (v)(b) (one window mode fixes the period to within its relative width, for 0 < x_-) and E2 (iv) (wide packets, with support of both signs, meet any period) do not conflict, since E2's packets are not confined to a window bounded away from zero. E2's hypothesis (A) is stronger than E1 (v)'s "no eigenvectors", with a stronger (algebra-level) conclusion. Only the lay levels and the unit (J against I_4) disagree in wording (fixes above).

E1 does not contain a D3 analysis. Its (vi) is a different equivalence (window ladders with confined weights for all windows are equivalent to the continuum I-state, within invariant states). The D3 analysis (the eternal premise against its conclusion) is in E2 (v) and in E3 (iv), and these two disagree in emphasis (E2: "fired in one of three senses"; E3: "not a renaming").

Home: E3, clause (iv), restated as in fix 2 above and extended by E2's (v)(a) (the one-sided condition (E+) and its dyadic-shell proof, which is local-normality (v) read on a quadrant) and (v)(b). E3 is the entity about the eternal hole and is where a reader asking "is the eternal premise thermal in disguise" will look; E2 is a no-go about ladders and its title does not announce an eternal-hole result. Then: E2 keeps (v)(c) only (ladder wording against (R_c)) and cites E3 (iv) in its Reading; E1 cites E3 (iv) nowhere except optionally in its extraction note, and keeps (vi), which E3 (iv) already uses for the c != 1 products. The kill condition D3 should be recorded once, in E3 and in the open-problem record: fired on the exterior half (trivially, by uniqueness on both sides), did not fire on the whole generator.

## Point 5: duplicates of stored results

- E3 (i), (ii), (iv) are stored: stationary-generator-states-and-the-edge-scaling (ii), (iii); local-normality-at-the-edge (iv), (v) and its Reading ("within the stationary class, (N+) is equivalent to local normality to the null vacuum at the bifurcation surface ... no temperature in it"); microlocal-condition (ii), (iii)(c); null-vacuum-on-a-horizon-generator (iii). stationary-horizon-state-is-its-own-edge-scaling-limit (v) already says that fixing the whole Mellin symbol on the chart "is (R) itself". E3 says it is an assembly; new to the store are only form (E2d) through Theorem (HS), clause (iii) through E1, and the chain written without citing (N+).
- E2 (i), one-particle part: stored in the twist-integral result (i) and positive-null-energy-gives-r-premises (iv). Not acknowledged in E2 (fix 4).
- E2 (v)(b): stored (same clauses as E3 (iv)). E2 (v)(c) first half: E1 (iv)(a).
- E2 (ii) = E1 (i) = one-mode case of hawking.gibbs-states-are-kms-conversely-finite.
- E1 (v)(a) and (v)(c): stored (twist-integral (i)); E1 acknowledges both.
- Nothing in the three contradicts a stored result. The stored note in (R) ("recovered only for modes of vanishing Mellin width") is refined, not contradicted, by E1 (i) to (iii).
- All three are standard mathematics (spectral theory of the Fermi function; asymptotic abelianness of the ideal Fermi gas; Kay-Wald/Unruh mechanism) and all three say so and declare transport-absent.

## For the maintainer

- With the fixes, what the D cluster establishes is: (1) for the eternal hole, the continuum form of (R) is a theorem given boost stationarity, gauge invariance, quasi-freeness and an edge condition naming no period (stored already up to assembly); (2) the stored ladder wording is reached only as window ladders at effective weights, an identification with the radial atom's ladders that no entity supplies and that E2 shows cannot be an inclusion of subsystems under absolutely continuous spectrum. So (R) as stored does not become a theorem from these three; a restated (R) (on the continuum, or on window ladders) would, for the eternal hole only.
- E3 depends on E1@1; E1's fixes do not change the clauses E3 uses.
