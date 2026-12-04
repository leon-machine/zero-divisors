# Referee RH (lock 0): the horizon state

Blind: findings/ and work/ not read. Read: colony/BRIEF.md (referee), RUN.md sections Request, Imports, How results
are filed, Language rules, Standards; REFEREE.md "RH"; the five entities in store/claims; the pinned
synthesis.hadamard-scaling-limit-premise@8 (formal); store/conventions.md "The imaginary units" and "Where the unit
stands"; the past cones (labcli cone). Scratch: this folder (gc_p1.py, gc_p2.py, eh_p1.py, eh_p2.py, ch_p1.py,
ch_p2.py, own_recompute.py). No store edits, no git changes.

## Summary of verdicts

| entity | verdict |
|---|---|
| synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit | SOUND WITH FIXES (unit of the massive field; clause (v) overreach) |
| synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge | SOUND WITH FIXES (one-liner and lay overclaim "KMS outside"; unit parenthetical; vacuity sentence missing from technical) |
| synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field | SOUND WITH FIXES (norm wording; comparison paragraph unlabelled; (G) still carried although the sibling discharges it) |
| synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields | SOUND WITH FIXES (spin-structure uniqueness sentence false in general; proof in source is a sketch) |
| synthesis.imported-haefner-hawking-effect-for-dirac-fields-in-a-collapse-to-kerr-newman | OVERSTATED (mildly: surface hypotheses omitted), repair below |

## Checks run

`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`: gauge-covariance 6/6 pass, eternal hole 5/5 pass,
collapse 6/6 pass.

Perturbations (copies in this folder, run with colony/runcheck.py under lock 0), all caught:
- gc_p1: one "null" direction (9,-1,4,8) -> (9,-1,4,7): projector check and rotation-gauge check FAIL.
- gc_p2: boost eigenvalue c = 2 -> 3 in the radial-boost check: that check FAILS.
- eh_p1: F = 32M^3/(rE) -> 30M^3/(rE): Kruskal identity check FAILS.
- eh_p2: radial factor rho0/rho -> rho/rho0 in hb^{-1}: metric, Killing-flow and horizon checks FAIL.
- ch_p1: C^2 = L + L^2/2 -> L + L^2/3: channel-constant check FAILS.
- ch_p2: h' = beta/(1+beta) -> beta/(2+beta): Kerr-Schild/PG check FAILS.

Weak spot (not W413): gauge-covariance `check_displacement_gauge...` asserts `matinv(h) h == ident`, true of every
invertible matrix; clause (iii)'s "identity at x_0" is a tautology, so nothing is lost, but the check adds nothing
there. No check touches the complex structure (point 1 below).

Own recomputation (own_recompute.py, exact, GA.py):
1. Plane-wave amplitudes of D psi I sigma_3 = m psi e_0 satisfy p psi0 = m psi0 e0. With p = (5,4,0,0), m = 3 and
   p = (3,1,2,0), m = 2, psi0 = p e0 + m: left I_4 psi0 and right psi0 I_4 (equal, psi0 even) are NOT solutions;
   they solve the equation with mass -m. psi0 I sigma_3 is a solution. The phase psi0 e^{I_4 theta}
   (cos 3/5, sin 4/5) is not a solution; psi0 e^{I sigma_3 theta} is. At m = 0 all of them are solutions.
2. On the range of Lambda_k (real dimension 4, three null k): right I sigma_3 commutes with P(t,k), keeps ker_k and
   the flux J.k; left I_4 and right I sigma_3 agree on a real 2-dimensional half and are opposite on the other
   half (the involution L_{I4} R_{I sigma3} has eigenspaces of dimension 2 and 2).
3. Vaidya: backward outgoing null ray from (v_1, 2M) has r(v_0) >= 2M - (v_1 - v_0)/2: positive at v_1 - v_0 = 3M,
   zero at 4M, negative at 5M (M = 1). So "v_1 - v_0 < 4M" is exactly the condition the comparison bound needs;
   it is sufficient, not necessary.
4. Kerr-Schild to PG: t_PG - t_KS from the two Schwarzschild time shifts gives h' = 4M x/(x+1) * 1/(4Mx) =
   1/(1+x) = beta/(1+beta) at x = 3/2, 2, 7. Kruskal exterior map (t_s, r_*) -> (T, X) has Jacobian
   kappa^2 e^{2 kappa r_*} > 0 (orientation preserved, so the "rotor field" lift to the static gauge is legitimate).

Past cones: 75, 111, 110 entities; the only postulates are the four foundation postulates (continuum-completion,
minimal non-commutativity, superposition over the integers, the bit), which each entity names as in the cone and
unused. No (N+), (HD), (H_E) premise in any cone. No circularity found.

## 1. Gauge covariance of the generator field (SOUND WITH FIXES)

Every step of (i) to (vii) checked. (i) idempotence, kernel, flux identity, real dimension 4: correct. (ii)
U ker_k = ker_k', T_U isometric: correct. (iii) displacement: correct (trivial at x_0). (iv) correct given (vii).
(vi) radial boost acts on the range of Lambda_k as c > 0 with c^2 mu = 1: correct, recomputed by the check at two
radii and by my perturbation.

Point (1) of the brief, decided: the left-I_4 reading is a defect for m_0 > 0. The entity writes psi even with
D psi I sigma_3 = m_0 psi e_0, reads numbers in span{1, I_4}, justifies the complex structure of E_k by "I_4
commutes with every P(t, k)" (only meaningful for LEFT I_4), and in the proof of (vii) defines gauge invariance by
the phase psi -> psi e^{I_4 theta}. On even values left and right I_4 coincide, and by computation 1 above neither
maps mass-m_0 solutions to mass-m_0 solutions for m_0 > 0 (it maps m_0 to -m_0), and psi e^{I_4 theta} is not a
symmetry of the massive equation (it is the chiral rotation). So for m_0 > 0 "gauge-invariant quasi-free" in this
entity's sense is not defined (the phase is not an automorphism of the field algebra), and the "Hilbert space over
span{1, I_4}" of the one-particle space is not the field's. The conventions' rule ("right unit on a massive Dirac
line") does not rescue it: on the even Hestenes field the right unit I_4 equals the left one. The unit that commutes
with the massive Dirac operator, with every left P(t, k) and with every left rotor is right multiplication by
I sigma_3. The covariance content survives intact: every gauge action is a left multiplication by an even U or a
displacement, which commute with any right action, and the flux norm 1/2 J.k is invariant under right I sigma_3
(computation 2). Fixes:
- Setting, last sentence: replace "Numbers are read in span{1, I_4}, I_4 the field theory's unit." by "The
  one-particle space's unit is the unit of the pinned Theorem (HS); every map in this entry is a left
  multiplication or a displacement and commutes with any right unit. For m_0 > 0 left (equivalently, on even
  values, right) multiplication by I_4 does not preserve the solutions (it reverses the sign of m_0); the unit that
  does is right multiplication by I sigma_3, which commutes with every P(t, k) and every rotor; at m_0 = 0 left
  I_4 is also a unit."
- (i): replace "($I_{4}$ commutes with every $P(t, k)$)" by "(the unit acts on the right and commutes with every
  $P(t, k)$; at $m_{0} = 0$ left $I_{4}$, which commutes with the even $P(t, k)$, is also a unit)".
- (ii): "span{1, I_4}-linear isometry" -> "isometry, linear over the unit of the field".
- Proof (vii): "(under the phase psi -> psi e^{I_4 theta}, which commutes with both actions)" -> "(under the charge
  phase psi -> psi e^{I sigma_3 theta}, which commutes with both actions and with the massive Dirac operator; at
  m_0 = 0 also under psi -> psi e^{I_4 theta})".
- Decision for Leon (store-wide, not this entry's alone): the pinned Theorem (HS)@8, the restriction and
  cancellation theorems and the Dimock Fact read the massive even Hestenes field's numbers in span{1, I_4}; with
  the store's own second quantisation ("one chirality entering complex-linearly and the other conjugated") the mass
  term is antilinear for I_4, so an I_4-gauge-invariant quasi-free state of the massive field does not exist.
  Either those statements restrict their I_4 reading to m_0 = 0, or "Where the unit stands" records that on the
  even (Hestenes) massive field the unit is the right factor I sigma_3.

Clause (v), overreach: "the conclusion of (iv) can be carried from one gauge to another by (ii) without being
derived again, including to a gauge that is not defined at x_0, on the part of H where it is defined." The bound
sup|d_u T|/(2 pi) needs T to be C^1 up to x_0; for a gauge singular at x_0 (the static gauge at the crossing:
boost rapidity unbounded as r -> 2M) the sup is infinite in general and the form "W_0 + bounded" is not preserved
near x_0 by (v). The static case works only because (vi) shows T is the identity on flux-normalised radial
representatives. Fix: replace the last clause of (v) by "including to a gauge not defined at x_0, on the part of H
where it is defined, provided T there extends to a C^1 field up to x_0 (as in (vi), where T is the identity)"; same
in the proof of (v) and in the Consequence ("with (v)" -> "with (v) in the case of (vi)").

Hidden hypotheses: k future-pointing is used for J.k >= 0 (stated in the proof, not in the formal; add "future-
pointing" to "physical tangent k"). Overclaim in levels: none beyond the above; the one-liner is accurate. The
"Consequence" ("Neither is a hypothesis any longer") is a statement about other entities, conditional on the
maintainer's restatement (decision (1)); acceptable.

## 2. (H_E) on the eternal hole in a Kruskal gauge (SOUND WITH FIXES)

Point (2), the Kruskal gauge: correct. X = rho_0 ln(rho/rho_0) maps rho in (0, inf) onto R, so flat spacetime minus
the worldline rho = 0 is R_T x R_X x S^2, and the region K x S^2 = {X^2 - T^2 > -1} x S^2 is the whole r > 0
Kruskal extension (r = G^{-1}(X^2 - T^2), G: (0, inf) -> (-1, inf)). Derived metric Q(hb^{-1}(dx)) =
F(dT^2 - dX^2) - r^2 dOmega^2: checked by the entity and broken by my eh_p2. F kappa^2 G = 1 - 2M/r: recomputed by
hand ((2M/r)(r/2M - 1)). kappa = 1/4M, F_H = 16M^2/e, k = (1/2)F_H^{1/2}(e_t + e_rho): correct. The radial term's
sign (-F^{1/2}(rho_0/rho)(a.e_rho)e_rho) is +F^{1/2}(rho_0/rho) a^rho e_rho in signature (+,-,-,-), and the
exterior map (t_s, r_*) -> (T, X) is orientation and time-orientation preserving (computation 4), so the
gauge-equivalence to the static gauge by a rotor field is legitimate. So the stored sentences that "the whole
generator lies beyond one flat chart" are false for the Schwarzschild field; decision (1) of the entry is right.
Lead for Leon (my argument, not checked): the other stored "beyond one flat chart" sentences (e.g.
synthesis.series-wald-entropy-changes-without-flux-on-local-horizons, synthesis.collapse-in-vacuum-regular-at-
future-horizon-selects-hawking-temperature, synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-
collapse-hole, synthesis.imported-kay-wald-uniqueness-and-no-go) should be reviewed; for de Sitter the maximal
extension is R x S^3, diffeomorphic to flat spacetime minus a point, so there is no topological obstruction there
either.

(ii), (iii): correct and checked; (iv): the partition-of-unity and dilation argument is sound (N is achronal: on
U = 0 a causal vector with dU = 0 has dOmega = 0; U is nondecreasing; the isometry extends from a dense set). (v):
correct given the pinned eternal-hole theorem.

Point (1) for clause (iii): the parenthetical "(A rotation about k, by contrast, acts on E_k as a phase in
span{1, I_4})" is true as left multiplication, but relative to the unit that commutes with the massive equation it
is a phase of opposite sign on the two halves of E_k (computation 2), i.e. a helicity phase. Fix: "(A rotation by
theta about k, by contrast, acts on E_k as left multiplication by e^{I_4 theta/2}; relative to the right unit it is
a phase of opposite sign on the two helicity halves, not a scalar.)". (Had-K) and (iv) "gauge-invariant" inherit
the decision of section 1; add "gauge-invariant (for the charge phase of the field, section 1 of the companion
entry)" once that is settled.

Point (3), vacuity: if no state with (Had-K) and (Stat) exists, (v) is vacuous. This is said in the formal ("What is
not obtained (1)", "if none exists, clause (v) is vacuous"), in the title ("given a stationary Hadamard state"), in
the one-liner ("existence of such a stationary Dirac state is not shown"), in the lay text and in the note. Missing
from the technical level: add at its end "Whether any state with (Had-K) and (Stat) exists for the Dirac field is
not shown; if none exists, (v) is vacuous." My own search (WebSearch, 4 Dec 2026) found the same as the entry:
Sanders arXiv:1310.5537 and Gerard arXiv:1608.06739 for the scalar field, Gerard-Hafner-Wrochna arXiv:2008.10995
(Unruh state, massless fermions, Kerr), no Dirac HHI existence result.

Overclaims to fix:
- One-liner "which is therefore the null vacuum on the horizon and KMS at 8 pi M outside": (v) proves that the
  restriction of omega to the exterior half V > 0 of the horizon is the continuum I-state (KMS for the dilations);
  it does not prove that omega is KMS on the exterior field algebra (the Kay-Wald statement), which is not generated
  by the horizon half. Replace "KMS at $8\pi M$ outside" by "KMS at $8\pi M$ on the exterior half of the horizon".
- Lay: "The thermal state then follows from the two standard assumptions alone" -> "The thermal state of the
  horizon modes then follows from the two standard assumptions alone"; and "which the literature has proved only for
  the simplest kind of field" -> "which, in the literature found for this entry, has been proved only for the
  simplest kind of field".
- Clause (vi) overlaps the collapse entity: (vi) gives "finitely many channels" given (Had), (S), (A); the collapse
  entity gives all channels given (G). Neither states the combined result. See section 3.

## 3. Collapse hole: all-channel bound and smooth collapse field (SOUND WITH FIXES)

(i) the divergence identity: correct (checked, with controls). (ii) every step checked: orthogonal sums by (i),
Cauchy-Schwarz to sum_j C_j^2 ||X_j||^2, density, split at C = 2 with (x+y)^2 <= 2(x^2+y^2), min(C^2, 4) <= 2L_0
(L_0 <= 2: L_0(1 + L_0/2) <= 2L_0; L_0 > 2: 4 < 2L_0), the graph-norm identity, dominated convergence; recomputed.
(iii) the rate: rho_0 - 1 <= eps U_0, rho_0^2 - 1 <= eps U_0(2 + eps U_0) and
|omega(b*a) - omega(b'*a')| <= ||b - b'|| ||a|| + ||b'|| ||a - a'||: correct. (iv): correct.

Point (4), smooth Vaidya: hb(a) = a + (m/r)(a.l)l with l = gamma_0 - e_r gives (a.l) = dt + dr = dv and the derived
square (1 - 2m/r)dv^2 - 2 dv dr - r^2 dOmega^2, the ingoing Vaidya metric (dm/dv >= 0, positive-energy dust).
Flat causality, time function (Q(hb(grad t)) = 1 + 2m/r), trapped region dr < 0 for r < 2m(v): correct. Global
hyperbolicity of O (domain minus the closure of J^+(q)) with Cauchy surface t = t_0 < v_0: the argument is
correct (past ends: t -> -inf, or q, or the removed closed future set, the singular half-line being excluded by the
trapping); push-up for the closure is cited from memory and labelled. Fast accretion: correct as the sufficient
condition r_H(v_0) >= 2M - (v_1 - v_0)/2 > 0 (computation 3). One hidden definition: q = (v_0, 0) is not a point of
the domain, so "causal future of q" needs its meaning stated. Fix in (v)(b): "the causal future of q, the set of
points reached by future causal curves of the domain whose past end is q". (S) with rho_1 = inf, (V) and so (A):
correct. KS -> PG displacement h(r) = 4M(x - ln(1 + x)): recomputed (computation 4).

Point (5), the norm: ||Delta_tau F|| is the norm of an element of the field algebra (for smeared CAR fields, the
one-particle norm), and the bound is in the graph norm of T~; there is no bound on the map F -> Delta_tau F,
uniform in the channel, better than the trivial 2. The formal (ii) phrase "an operator norm, the same for every
state" invites the opposite reading next to "What is not claimed (1) An operator-norm bound on Delta_tau uniform in
the channel". Fixes:
- (ii): "an operator norm, the same for every state" -> "the norm of the field algebra, which for a smeared field
  is the one-particle norm and does not depend on the state".
- What is not claimed (1): "An operator-norm bound on $\Delta_{\tau}$ uniform in the channel" -> "A bound on the
  map $F \mapsto \Delta_{\tau}F$ in the $L^{2}$ operator norm, uniform in the channel, other than the trivial
  $\|\Delta_{\tau}\| \le 2$".
- (iii): "uniformly in $\tau$ and in the channel content" -> "uniformly in $\tau$, and uniformly over profiles of
  bounded graph norm $\|\tilde TF\|^{2} + \|F\|^{2}$".
- One-liner: after the displayed bound add "(a bound in the graph norm of $\tilde T$; the double limit holds for
  every profile without a rate)". The title is a name and is acceptable.

Other fixes:
- "The standard theorem, compared": the sentence "The two agree where both speak: ... in accordance with Reading
  (a)" is a reading, not proved (the proof says so); in the formal insert "(a reading of the two statements side by
  side, not proved)" after "The two agree where both speak". Also Hafner's initial state is not known to be
  Hadamard (the source has no Hadamard notion); add "Whether the static star's vacuum is Hadamard is not known
  here, so the comparison is between different classes of states."
- (G): this entity still assumes (G) in (ii), (iii), (v)(e), one-liner and lay ("one remaining assumption ...
  which a companion result addresses"), while the gauge-covariance entity, filed alongside, proves it and the
  eternal-hole entity (vi) uses that to drop it. Consistency: pin
  synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1, delete (G) at every level
  and from "What is not claimed (2)", and repoint eternal-hole (vi) to this entity (all channels). Then the smooth
  Vaidya hole has (H_E) in scaling form, all channels, given only that the state is Hadamard, which no single entity
  currently states. If the maintainer prefers to keep the decision open, at least cross-reference.
- (v)(e) and lay "mathematicians have proved": the source's proof of Theorem 7.2 is a sketch (section 4); add "(the
  source sketches the proof, by analogy with the scalar case)" in the import and keep "proved" here, citing the
  Fact.
- (v)(e) "gauge-invariant quasi-free" inherits section 1's unit decision for m_0 > 0.

## 4. Import: Gerard and Stoskopf (SOUND WITH FIXES)

Read: https://arxiv.org/abs/2108.11630 (v3, 11 Jan 2022, DOI 10.1142/S0129055X22500088, "Will appear in Rev. Math.
Phys."), and https://arxiv.org/pdf/2108.11630v3 through WebFetch (summarising fetch; Theorem 7.2, Def. 2.3,
Defs. 3.3, 3.6, Lemma 3.7, Sec. 1.2, 2.4.1, 3.3, 7.3, 7.3.1 confirmed). Confirmed: Theorem 7.2, Subsection 7.3
"Existence of Hadamard states", verbatim "Let (M, g) an even dimensional globally hyperbolic spacetime with a spin
structure and D a Dirac operator on (M, g). Then there exist pure Hadamard states for D."; Def. 2.3 mass term
m in C^inf(M, L(S(M))) with m* beta = beta m; Def. 3.6 WF(Lambda^pm)' in C^pm; Lemma 3.7 the N^pm x N^pm form;
Sec. 1.2 the states are gauge-invariant quasi-free; 7.3.1 does not give pure states. The GA restatement does not
strengthen the theorem. Fixes:
- The parenthetical "(on a four-dimensional globally hyperbolic region it is the only one)" reproduces Sec. 2.4.1,
  which says uniqueness follows from orientability (w_1 = 0). That is false in general (cited from memory:
  inequivalent spin structures are a torsor over H^1(M; Z_2); e.g. R x T^3 with a flat metric is globally
  hyperbolic and has eight). Theorem 7.2 does not need uniqueness. Replace by "(the spin structure is the one
  induced from flat spacetime; Theorem 7.2 holds for any spin structure; on the regions the store uses, R x Sigma
  with Sigma simply connected, it is the only one)".
- The source introduces Theorem 7.2 with "We now sketch a proof" and follows it with "The proof is completely
  analogous to the case of scalar bosonic fields." Record this in the extraction note, and in the technical level
  replace "Gerard and Stoskopf proved it by deforming the geometry" with "Gerard and Stoskopf prove it by deforming
  the geometry (a sketched proof, by analogy with the scalar case)". Add "Sec. 7.3" to the locator.
- Unit (U4): the source's i commutes with the Clifford action; in the store's even Hestenes form it is the right
  factor I sigma_3, not left I_4 (section 1). Add to the note: "the source's unit is the right unit (U1); on the
  even Hestenes field it is not left multiplication by I_4 when m_0 > 0".

## 5. Import: Hafner (OVERSTATED, mildly)

Read: https://arxiv.org/abs/math/0612501 (v2, 25 Mar 2009) and https://arxiv.org/pdf/math/0612501v2 through
WebFetch (summarising fetch, three passes). Confirmed: Theorem 1.1 and Eq. (1.2) as stored, verbatim limit formula,
T_Haw = 1/sigma = kappa_+/2pi, mu = e^{sigma eta}, eta as stored; subextremal Q^2 + a^2 < M^2 (Sec. 3.1.1); MIT
condition, independence of the chiral angle (Sec. 2.1); m >= 0 (Sec. 4.3); omega_col's two-point function
<1_[0,inf)(H_0) S_col Phi_1, S_col Phi_2> (Sec. 5.2); the precise restatement is Theorem 5.1, (5.27)-(5.28); no
occurrence of "Hadamard" in the parts read. The Numdam record (Mem. SMF 117) was not opened by me.

Overstatement: the stored hypotheses on the star are the introduction's "typical asymptotic behaviour" plus
"static for t <= 0". The theorem holds under the precise assumptions (3.51)-(3.54) of Sec. 3.2.2, in coordinates
adapted to the collapse: z^(t, theta) = z^(0, theta) < 0 for t <= 0; d/dt z^(t, theta) < 0 for t > 0;
z^(t, theta) = -t - A^(theta) e^{-2 kappa_+ t} + xi^(t, theta) with A^(theta) > 0 and xi^ = O(e^{-4 kappa_+ t});
and the surface is modelled on incoming timelike geodesics with L = 0 and Carter constant Q = 0 (Sec. 3.2,
conditions (A)-(C)). The stored formal omits the monotonicity and A^ > 0 (and the geodesic conditions are only
paraphrased), so it covers surfaces the source does not. True statement: the stored formal with "in these labels
the surface is ... as t -> inf (the behaviour of incoming timelike geodesics)" replaced by "in the coordinates
adapted to the collapse (source Sec. 3.2) the surface is r^_* = z^(t, theta) with z^(t, theta) = z^(0, theta) < 0
for t <= 0, d_t z^ < 0 for t > 0, and z^(t, theta) = -t - A^(theta)e^{-2 kappa_+ t} + xi^(t, theta), A^ > 0,
xi^ = O(e^{-4 kappa_+ t}) (assumptions (3.51)-(3.54), modelled on incoming timelike geodesics with vanishing
angular momentum and Carter constant)"; "mass m" -> "mass m >= 0"; the same in technical ("the star's surface
approaches the horizon at the exponential rate" is fine) and one-liner (add "under the source's assumptions on the
surface"). Locator: add "Theorem 5.1, Eqs. (5.27)-(5.28); Sec. 3.2.2, (3.51)-(3.54)". The asymptotic-velocity
proposition: one pass of the fetch gave Prop. 4.2, another gave Prop. 4.4 (Sec. 4.4.3 "Scattering results"); not
resolved through the summarising fetch: UNCLEAR on that number only; the maintainer should check it against the
published text. "The statement is not restricted to one angular channel": correct for the theorem as stated; the
proof fixes D_phi = n by axial symmetry (Remark 6.1), which does not restrict the statement.

## Duplicates and contradictions across the three

- Collapse (v)(e) "given (G) alone" versus gauge-covariance "Consequence" and eternal (vi) "(G) deleted": not a
  contradiction, but inconsistent within one filing; fix as in section 3.
- Eternal (vi) (finitely many channels, no (G)) is weaker than collapse (iii) plus gauge-covariance (all channels,
  no (G)); after the fix, (vi) should cite the collapse entity or be dropped.

## Decisions for Leon

1. The unit of the massive even (Hestenes) Dirac field: I_4 (left = right on even values) maps m_0 to -m_0 and
   psi e^{I_4 theta} is not a symmetry for m_0 > 0 (own exact computation). Store-wide: HS@8, the restriction and
   cancellation theorems, the Dimock Fact, and these three entities read that field's numbers in span{1, I_4}.
2. Whether "beyond one flat chart" sentences about the Schwarzschild bifurcation sphere are corrected store-wide in
   light of the Kruskal chart (and whether de Sitter is checked the same way).
3. Accept the two imports with the fixes above (Gerard-Stoskopf: spin-structure sentence, sketch; Hafner: the
   precise surface hypotheses).
