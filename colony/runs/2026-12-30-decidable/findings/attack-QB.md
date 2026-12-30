# Attack QB (cluster Q, angle B), run 2026-12-30-decidable

Target: op.r-premises-external, the two items added 28 December 2026 (numbered 10 and 11 in the stored record;
RUN.md calls them items 9 and 10): one premise on the outgoing sector, and H\"afner's theorem for Premise (I).
Then an attack on QA's numbers. Written before any computation; kept current below.

## 0. Orientation (direct lookups, no computation)
- Premise (I) version 2 (hawking.premise-i-interface-identification): (a) carriage of each near-horizon channel's
  occupancy to its asymptotic channel, (b) no late ingoing quanta. The flux Gamma n is the case n_2 = 0 of
  T n_1 + (1 - T) n_2 (synthesis.scope-of-the-collapse-route-...(iii)).
- (H_E) version 4 (synthesis.premise-boundary-state-regular-at-the-edge): branch (1), eternal hole: (Stat) and a
  bounded remainder at the edge for the carrier state of the FUTURE horizon; branch (2), collapse: Hadamard form
  near a Cauchy surface before the collapse, read on the OUTGOING modes scaled into the crossing of an ingoing sheet.
- Stored collapse model: the collapse setting of synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-
  collapse-hole (a region O with exterior part O_ext, the Schwarzschild field of mass M, ingoing sheets N_c), the
  hypotheses (S), (A), (Had); the one named field on which they are proved is the smooth null-dust (Vaidya) field
  with fast accretion (synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field(v)).
  Its conclusions are in the scaling limit; "the flux at infinity" is explicitly not claimed there.
- Why the H\"afner import of 4 December was dropped (read: runs/2026-12-04-known-solutions FIXROUND.md lines 24-27,
  verify/RH.md section 5, findings/fixes-HB.md, COLONY_REPORT_2026-12-04 "Imports (Leon, D4)"): (1) it was pinned by
  no derivation, a comparison only (Leon's decision D4: dropped, cited as prior art); (2) the blind referee found the
  stored statement mildly OVERSTATED: it gave the introduction's "typical asymptotic behaviour" of the surface and
  omitted the precise assumptions (3.51)-(3.54) of Sec. 3.2.2 (static for t <= 0, strictly ingoing for t > 0,
  A^ > 0, the geodesic conditions L = Q = E~ = 0); (3) the attacker's own kill condition H1 had fired for it as a
  proof of (H_E): a star with a timelike boundary and an MIT condition, one initial state, the fixed-position limit.
  So an import now must (i) be used by a derived entity, (ii) carry the surface assumptions exactly, (iii) not be
  presented as a theorem about the stored collapse field unless the hypotheses are shown to hold there.

## 1. Item "H\"afner for Premise (I)" (RUN.md item 10)
Routes.
- R1 (the record's own): read Theorem 1.1 / 5.1 of arXiv:math/0612501, set a = Q = 0, match clause by clause
  against the stored collapse model; if all match, import and derive Gamma n. Delivers Premise (I) as a theorem for
  the Dirac field in the stored model. Needs: the surface, the initial state, the limit and the field to match.
  Fails if any hypothesis is not a property of the stored model.
- R2 (another subject: the store's own channel algebra): derive (I) inside the stored model from the stored
  double-limit theorem plus the two-flux channel pair, with clause (b) as a named hypothesis on the state at late
  advanced time. Delivers a conditional statement; needs a fixed-distance transport statement the store says it
  lacks ("the remainder does not decay with the Killing time", argued). Fails at the fixed-distance step.
- R3 (my own): import H\"afner as a Fact about its OWN model (a reflecting star) and state the flux there, leaving
  the stored model untouched. Delivers "Premise (I) is a theorem in the reflecting-star model"; needs Leon to adopt
  a second collapse model (a new modelling premise), so it is a decision, not something I may file under KQ3.
Choice: R1, as instructed; R3 is prepared as text in this file only if R1's kill condition fires.
Kill condition KQ3 (registered by the orchestrator, adopted): any one of the following is not a property of the
stored collapse model or is not what Premise (I) needs: (K-surf) the star's surface and its boundary condition;
(K-state) the initial state; (K-limit) the limit taken; (K-field) the Dirac field's mass and charge; (K-ext) the
exterior field at a = Q = 0. If KQ3 fires I file nothing for this item and say which clauses fail.
My own additional kill condition KQ3': the limit state of the theorem does not by itself give "Gamma n" (for
example the horizon term is not the Fermi factor of the exterior Hamiltonian on the part of the mode that comes
from the horizon); then even in the source's model the flux formula is not a corollary.

## 2. Item "one premise on the outgoing sector" (RUN.md item 9)
Routes.
- S1 (the record's own): reflect the carrier: pose branch (1) of (H_E) on the PAST horizon of the eternal hole
  (carrier parameter U, Killing flow acting as the inverse boost), rerun the null-vacuum theorem and univalence.
  Delivers the eternal branch on the outgoing sector, exact. Needs: (H0) on the past horizon in the Kruskal gauge
  (stored for both horizons?), and that the stored carrier theorems do not use the sign of the flow.
- S2 (cross-subject, from the collapse results): pose ONE condition on both branches, the Hadamard form near a
  Cauchy surface of a globally hyperbolic region O that contains the crossing of a late ingoing sheet with the
  future horizon (for the eternal hole O = the exterior and the hole's interior, the future horizon without the
  bifurcation sphere; for collapse O as stored). If the stored collapse setting does not use the collapse itself,
  the stored double-limit theorem then applies to the eternal hole verbatim, with no stationarity. Delivers one
  premise, scaling form, both branches. Fails if the stored setting needs something the Kruskal field lacks.
- S3 (my own, adversarial): show the stored pair "(H_E) branch (1) with Premise (I)" does not give the outgoing
  flux on the eternal hole at all: exhibit the occupancy algebra of a state that satisfies branch (1) with zero
  outgoing occupancy at infinity (the time reverse of the Unruh state), as a two-channel computation.
- Two horizons, Lambda > 0: one mode of each Killing frequency couples the hole's and the cosmological horizon
  with transmission Gamma. Recompute the future-horizon occupancies in the state regular on both past horizons
  from the stored two-channel theorem, and decide when the future-horizon conditions can hold.
Choice: S1 and S2 together (S1 exact on the eternal hole, S2 the common form), S3 and the two-horizon algebra as
the computed part, in ONE derived entity if it reaches the standard.
Kill conditions, registered before computing:
- KO1: the stored null-vacuum theorem or the univalence theorem uses the direction of the Killing flow on the
  generator (so the past-horizon rerun is not a corollary). Then say what changes.
- KO2: (H0) for the past horizon is not stored and is not a two-line consequence of the stored Kruskal-gauge
  computation. Then the past-horizon branch is conditional on (H0^-) as a named hypothesis.
- KO3: the stored collapse setting needs the collapse (a regular centre, a Cauchy surface before the collapse, no
  past horizon), so S2 does not apply to the eternal hole. Then only S1 is filed.
- KO4 (two horizons): in the state regular on both past horizons the future-horizon occupancies are
  n_b + Gamma (n_c - n_b) and n_c - Gamma (n_c - n_b) (the audit's unstored values). Fired if my recomputation
  from the stored channel algebra gives different values, or if the two future-horizon conditions CAN hold with
  Gamma != 0 and unequal surface gravities.
- KO5: the outgoing-sector conditions on the two past horizons cannot hold together (the data on the two past
  horizons are not independent in the stored algebra).

## 3. Attack on QA
To do midway and at the end: recompute one number of each QA result by another route (see section 6).

---------------------------------------------------------------------------------------------------------------
# RESULTS (appended after the computations; labels: proved / computed / argued / conjectured)

## 4. H\"afner's theorem against the stored collapse model: KQ3 FIRED (two clauses). Nothing filed.

Source read in this session: https://arxiv.org/abs/math/0612501 (v2, 25 March 2009; math.AP, gr-qc, math-ph) and
https://arxiv.org/pdf/math/0612501v2 through WebFetch, four passes over characters 0 to 200000 of 351201
(Chapters 1 to 5 and the start of 6 and 7; Chapters 6 to 11 and the appendices, which hold the proof, NOT read).
WebFetch returns a summarising model's reading, not the page text, so every item below is "confirmed through a
summarising fetch"; where two passes disagreed I say so. The journal reference (Mem. Soc. Math. France 117, 2009)
is not on the arXiv page and was not opened.

What the theorem says (Theorem 1.1, Eq. (1.2); precise form Theorem 5.1, Eqs. (5.26)-(5.28)):
- Exterior: sub-extremal Kerr-Newman, Q^2 + a^2 < M^2 (Sec. 3.1.1), which the source says contains Kerr at Q = 0 and
  Schwarzschild at Q = a = 0; no division by a and no assumption a != 0 was found in Chapters 1 to 5.
- Star: M_col = union of the slices {r^ >= z^(t, theta)}; the field lives OUTSIDE the star only, and the interior
  is not modelled. Surface assumptions (3.51)-(3.54) of Sec. 3.2.2: z^(t, theta) = z^(0, theta) < 0 for t <= 0 (at
  rest before t = 0); d_t z^ < 0 for t > 0; a non-degeneracy bound (3.53) of size k_0 e^{-2 kappa_+ t} keeping the
  surface timelike; z^ = -t - A^(theta) e^{-2 kappa_+ t} + xi^, A^ > 0, xi^ = O(e^{-4 kappa_+ t}) with derivatives;
  modelled on incoming timelike geodesics with L = 0, E~ = 0 and vanishing Carter constant (Sec. 3.2, (A)-(C)).
- Boundary condition: the MIT condition with a chiral angle nu on the surface (Eq. (4.2)); the evolution is a
  unitary propagator U(t, s) between the slices' L^2 spaces; both sides of the result are independent of nu
  (Remark 5.1). The source shows independence of the chiral angle only, and says it is "largely believed" that the
  result does not depend on the boundary condition.
- Field: charged Dirac, mass m >= 0 (Sec. 4.3), charge q; the charge enters only through qQ.
- Initial state omega_col: the vacuum of the Hamiltonian H_0 of the slice t = 0 (the exterior of the star at rest,
  with the boundary condition): two-point function <1_[0,inf)(H_0) S_col Phi_1, S_col Phi_2> (Sec. 5.2-5.3).
- Limit: Phi^T(t, r^, omega) = Phi(t - T, r^, omega), T -> infinity at fixed position (the abstract: an observer
  far from the star, at rest in Boyer-Lindquist coordinates).
- Conclusion: lim omega_col(Psi*_col(Phi_1^T) Psi_col(Phi_2^T)) = omega_Haw^{eta,sigma}(Psi*_BH(1_{R+}(P^-) Phi_1)
  Psi_BH(1_{R+}(P^-) Phi_2)) + omega_vac(Psi*_BH(1_{R-}(P^-) Phi_1) Psi_BH(1_{R-}(P^-) Phi_2)), with
  T_Haw = 1/sigma = kappa_+/2 pi, mu = e^{sigma eta}, eta = qQ r_+/(r_+^2 + a^2) + a D_phi/(r_+^2 + a^2); omega_Haw
  has two-point function <mu e^{sigma H}(1 + mu e^{sigma H})^{-1} S Phi_1, S Phi_2>, omega_vac has
  <1_[0,inf)(H) S Phi_1, S Phi_2>, H the Kerr-Newman Hamiltonian, P^- the asymptotic velocity for t -> -infinity;
  1_{R+}(P^-) is the part that comes from the horizon, 1_{R-}(P^-) the part that comes from infinity.
- At a = Q = 0: eta = 0, mu = 1, kappa_+ = 1/(4M), T_Haw = 1/(8 pi M); r^ reduces to the tortoise label (argued from
  l(theta) = a sin theta; the constant in (3.35) not checked).
- A numbering point the referee of 4 December could not resolve: Chapter 4 opens with a summary section (Sec. 4.1:
  Prop. 4.1 tetrad form, Prop. 4.2 asymptotic velocity, Thm 4.1 wave operators, Prop. 4.3 propagator) and restates
  them later (Prop. 4.4 asymptotic velocity in Sec. 4.4.3, Thm 4.2 wave operators, Prop. 4.5 propagator). Both
  numbers are right; they are the same statements. (Read through the summarising fetch; argued.)

Clause by clause against the stored collapse model (the Setting of synthesis.hadamard-state-gives-the-late-time-
hawking-state-of-a-collapse-hole, hypotheses (S), (A), (Had); named field: the smooth null-dust field):
| clause | source | stored model | verdict |
| exterior field | Kerr-Newman, a = Q = 0 allowed | Schwarzschild field, Painleve-Gullstrand gauge | MATCH |
| Dirac field: mass | m >= 0 | m_0 >= 0 | MATCH |
| Dirac field: charge | q, enters as qQ only | free field, no charge coupling | MATCH at Q = 0 |
| unit | the source's i commutes with the Clifford action | right I sigma_3 on the even field | MATCH (U4) |
| limit taken | fixed position, T -> infinity | modes scaled into the crossing, then late time | the source's limit is the one Premise (I) needs; the store does not have it. Not a mismatch for the purpose, but the stored theorems cannot be compared mode for mode |
| star's surface | a timelike boundary of the field's domain, at rest for t <= 0, with (3.51)-(3.54); field outside only | smooth globally hyperbolic gravitational field on a region O of flat spacetime; the field propagates through the matter and the centre; no boundary | FAILS (K-surf) |
| boundary condition | MIT condition, chiral angle nu | none | FAILS (K-surf): no object of the stored model carries it |
| initial state | one state: the vacuum of H_0 on the exterior of the star at rest | every gauge-invariant quasi-free state with the Hadamard form near a Cauchy surface before the collapse | FAILS (K-state): a different algebra and one state against a class; whether that vacuum is Hadamard is not a question the source poses |
KQ3 fired on (K-surf) and (K-state). KQ3' (the limit state does not give Gamma n) NOT fired: in the source's
model the limit state is the Fermi factor of H at kappa_+/2 pi on the horizon part and the vacuum of H on the
infinity part with no cross term, which is clauses (a) and (b) of Premise (I) together (argued from the formula:
for a packet of energy E the horizon part has weight Gamma(E), so the occupancy is Gamma n_F; the definition of
Gamma through 1_{R+}(P^-) needs the asymptotic completeness the source cites and I did not read).

Two further findings (argued):
- Premise (I)(b) cannot be a theorem on the stored hypotheses, whatever is imported: the stored class (every
  Hadamard state before the collapse) contains states with late ingoing quanta (a state thermal on the ingoing
  modes is Hadamard), so clause (b) needs the initial state narrowed to an in-vacuum. The stored scope theorem
  already says the Hadamard condition leaves n_2 free.
- The dropped import of 4 December and this item are the same obstruction seen twice: the theorem is about a
  reflecting-star model. It could not prove (H_E) then and it cannot be the stored model's Premise (I) now.
What Premise (I) becomes: unchanged, a postulate. Its "Standing" paragraph should say that the published theorem
is for a star with a boundary carrying a boundary condition and the vacuum of the star at rest, not for the stored
smooth collapse field. See Decisions 1 and 2.

## 5. One premise on the outgoing sector: FILED
synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons (status proved;
lint 0/0, checkone 6/6, check4 0 errors 0 findings; mutants: see the last lines of this section).
Scratch: work/QB/outgoing.py. Kill conditions: KO1, KO2, KO3, KO4, KO5 all NOT fired.
- (i) PROVED (assembly of stored clauses, recomputed in GA): on the past horizon N' of the Kruskal field the
  Killing flow is the inverse boost, alpha_t psi_N'(U) = e^{-kappa t/2} psi_N'(e^{-kappa t} U); U increases to the
  future; the exterior half is U < 0. This was already inside clause (iv) of the double-wedge theorem
  (u_t j' = j' b'_{-t}); nothing new, only made a stated clause.
- (ii) PROVED (corollary): (Stat) and a bounded remainder at the edge for the carrier state of the PAST horizon
  give the null vacuum there, and the outgoing modes of the exterior are the I-state at 8 pi M, exactly, for any
  class of state; univalence likewise. Neither stored argument changes (they use the group, not its direction).
  Satisfiable by the double-wedge state.
- (iii) PROVED (new content: global hyperbolicity of the Painleve-Gullstrand field on all r > 0 with the explicit
  Cauchy surface (rho - 1) e^rho = e^{v/2M} - 1/2, and (S), (A) there; the classical fact "a region with a Cauchy
  surface is globally hyperbolic" is cited from memory as in the stored collapse results): the eternal hole is an
  INSTANCE of the stored collapse setting, so the stored double-limit theorem holds for it as it stands. One
  hypothesis (O), the Hadamard form near a Cauchy surface of such a region, gives the outgoing-sector condition on
  both branches in the scaling form, with no stationarity and no condition at the bifurcation sphere. The stored
  all-channels theorem lists "the eternal hole" under "not claimed"; that remark is superseded for the scaling
  form. Weaker than (ii) in its conclusion (scaling limit, not every mode).
- (iv) PROVED as algebra, the reading ARGUED under a named hypothesis (Sc): for two modes mixed with transmission
  Gamma, the three conditions (F) thermal occupancy on the future horizon, (B) no late ingoing quanta, (Phi) flux
  Gamma n_F exclude each other in pairs for Gamma n_F != 0. (F) with (B) gives the flux Gamma n_F/(1 - Gamma)
  and no state at all where n_F > 1 - Gamma. So the stored eternal branch with Premise (I)(b) does NOT give the
  stored flux formula; the outgoing-sector condition with (I)(b) does, and then the stored eternal branch fails
  ((1 - Gamma) n_F on the future horizon). Instance: Gamma = 9/25, n_F = 1/5: fluxes 9/80 against 9/125.
- (v) PROVED as algebra, reading under (Sc): with the null vacuum on both past horizons the two modes are
  uncorrelated (a Cauchy-Schwarz lemma valid for every state, new) and the future-horizon occupancies are
  n_b + Gamma (n_c - n_b), n_c - Gamma (n_c - n_b): the audit's unstored values CONFIRMED. All four conditions
  hold only if Gamma (n_c - n_b) = 0. CORRECTION to the record's wording: the two future-horizon conditions do
  not "fail together" as such; they are satisfiable by themselves (the time reverse), and fail in the state
  regular on both past horizons.
What is NOT established: (Sc) on any stored field (no Schwarzschild-de Sitter field is stored; asymptotic
completeness for the Dirac field is prior art cited from memory: Nicolas 1995, Melnyk 2003, Daude 2010,
Haefner-Nicolas 2004); any derivation of the condition from a principle of the series; anything at fixed distance.
Transport-absent. The success clause of op.r-premises-external is NOT met; this meets the queued item only.

Stored results that change if branch (1) of (H_E) is moved to the outgoing sector (read, not recomputed):
- synthesis.premise-boundary-state-regular-at-the-edge: branch (1) reads "carrier state of the past horizon N'"
  (exact form, clause (ii)) or is merged with branch (2) into (O) (scaling form, clause (iii)); (H0) becomes the
  inverse boost; the Time-orientation paragraph is unchanged (same ground state, future-directed).
- singularity.r-regularity-fixed-locus (v5), synthesis.split-of-q-under-the-edge-premise-and-the-window-reading,
  singularity.p-univalence (v3): statements unchanged (they are about "the exterior half of the generators");
  the generators named are those of the past horizon; under the merged form (O) the eternal hole's (R) holds
  only in the scaling form, as for collapse, which is a real weakening of the eternal branch's exactness.
- synthesis.premise-window-reading-of-the-atom-ladders: (W1) has to name the outgoing modes (past horizon or
  ingoing sheet) as the ones the atom's ladders are identified with. This is a modelling choice of Leon's.
- synthesis.h-e-on-the-eternal-hole-...-kruskal-gauge (v), double-wedge (v): unchanged; (Had-K) with (Stat) gives
  both sectors; the double-wedge state satisfies both.
- synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch..., synthesis.premise-univalence-outside-
  the-edge-premise (cosmological horizon): in pure de Sitter the stationary Hadamard state satisfies both
  sectors, so nothing changes there; with a hole inside the patch only the outgoing-sector pair is consistent
  (clause (v)).
- hawking.greybody-inheritance-under-interface-premise: statement unchanged, but its horizon occupancy is then
  supplied by the premise; under the stored branch (1) it is not (clause (iv)).
- S = A/4, the period 8 pi M, the de Sitter temperature: unchanged (the state on the exterior half is the same
  I-state on either horizon).
Gates on the filed entity (final state): tp.lint 0 errors 0 warnings; tp.checkone 6 of 6; check4 0 errors, 0 other
findings; tp.mutants: 0 of 8 sampled perturbations survive in five functions, 1 of 8 in the sixth (a strict
inequality's constant; verdict "ok"). After a first mutants pass I replaced four redundant inequality thresholds
by exact identities and re-pinned two tallies.

## 6. Attack on QA (read at 21:07 state and again at the end; QA's file held routes and kill conditions only,
no results yet, so I recomputed its registered targets by other routes). Scratch: work/QB/qa_attack.py,
work/QB/qa_attack2.py.
- QA Problem 1, the identity det(J + B) = -(b0 b1^2 + (b1 - 2 b2)^2) (QA's route R2, "hand computation, to be
  checked"): CONFIRMED (computed) by two routes of mine: a cofactor expansion by hand, and the matrix determinant
  lemma det(B + u u^T) = det B + u^T adj(B) u on 200 rational points. QA's K1a does not fire.
- QA Problem 1, K1d (no inverted-ordering solution for a real texture because sin(delta_CP) = 0): the stored
  ranges are as QA quotes them (synthesis.imported-nufit-6-oscillation-parameter-ranges: inverted ordering 201 to
  348 and 201 to 335 degrees; normal ordering 96 to 422 and 124 to 364). Neither inverted range contains 180 or
  360, both normal ranges contain both. CONFIRMED as a reading of the stored entity (argued: a real symmetric
  charged-lepton matrix and a real symmetric neutrino matrix give a real orthogonal mixing matrix, so
  delta_CP is 0 or 180 degrees; negative mass eigenvalues go into Majorana phases, not into delta_CP).
  Consequence QA should state: the inverted-ordering "solution" of 24 December can satisfy angles and splittings
  only; whether to count the three-sigma delta_CP range as a constraint is Leon's choice.
- QA Problem 2, the two sensitivities: RECOMPUTED (computed, exact) by the textbook chemical-potential method
  (one potential per multiplet, Yukawa and anomalous-process equilibria, hypercharge neutrality in the unbroken
  phase and charge neutrality with a vanishing neutral-scalar potential in the broken phase; method cited from
  memory: Harvey and Turner 1990), not by the stored susceptibility form. Full equilibrium gives the known 28/79
  and 12/37. With one right-handed electron out of equilibrium, y_e := (n_e - n_e^eq)/(B - L), and a deposit
  symmetric in the three B/3 - L_i:
    lepton flavours separately conserved:  1 + (7821/6734) y_e  (unbroken),  1 + (1221/922) y_e  (broken):
      the audit's unstored values, REPRODUCED exactly;
    lepton doublets equilibrated across flavours:  1 + (869/994) y_e  and  1 + (407/406) y_e.
  So the two numbers are right under one convention and are NOT convention-free: they assume B/3 - L_i conserved
  flavour by flavour and a flavour-symmetric deposit. Intermediate values for QA to compare: unbroken,
  B = (6/13) D_1 + (12/37) D_2 + (12/37) D_3 + (198/481) n_e with D_i = B/3 - L_i and flavour 1 the decoupled one,
  n_e^eq = -(3/79)(B - L); broken, B = (206/461) D_1 + (140/461)(D_2 + D_3) + (198/461) n_e, n_e^eq = -(7/111)(B - L)
  (for a flavour-symmetric deposit the full equilibrium is the same in both conventions). QA's K2a does not fire
  under the first convention and fires under the second; QA should say which the stored conserved space is.
  (At the end of my run QA's scratch work/QA/mirror.py computes both conventions as its variants A and B; my
  values to set against its output: A 869/994 and 407/406, B 7821/6734 and 1221/922.)
- Not attacked: the threshold 1.7 to 1.9e-3 (QA's KQ2 expects it to need inputs the store lacks; I have no
  independent route that is cheaper than QA's).

## Unexpected links
- The eternal hole is an instance of the stored COLLAPSE setting (clause (iii) of the filed entity). Every
  stored collapse result (transport bound, double limit, all channels) therefore already holds for the eternal
  field restricted to the exterior and interior, for every Hadamard state there, without stationarity and
  without the bifurcation sphere. This bears on the residue (HHI-D) of the 9 December record: for the outgoing
  sector in the scaling form, (HHI-D) is not needed at all; existence of Hadamard states on the region is the
  stored Gerard-Stoskopf Fact.
- The audit's remark that branch (1) "describes an equilibrium hole" has an exact form: thermal occupancy on the
  future horizon together with thermal occupancy on the outgoing sector forces the ingoing modes thermal
  (Gamma (n_i - n_F) = 0). This is the same algebra as the stored two-channel clause, read on the other row of
  the unitary; it also explains why Premise (I) needed its clause (b) spelled out.
- Two horizons: the product of the two null vacua on the past horizons is the state the literature uses when
  Lambda > 0 (Hollands, Wald, Zahn 2020, from memory); the stored Kay-Wald no-go (scalar field) is the statement
  that the four-condition state does not exist. The filed clause (v) is its two-mode shadow for the Dirac field.
- For cluster S (outcome selector) and W: none found.
- QA's two sensitivities depend on whether lepton flavours are separately conserved, which is a question the
  neutrino sector of the store (the seesaw textures QA's Problem 1 works with) should answer: at the temperatures
  concerned, are the flavour-violating neutrino couplings in equilibrium in the mirror?

## Proposed text for the open-problem record (op.r-premises-external); I did not edit store/open_problems.yaml
Under "known", append:
"(30 December 2026.) The two items of 28 December. (1) One premise on the outgoing sector
(\claimref{synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons}).
On the past horizon of the Kruskal field the Killing flow is the inverse of the carrier's boost, and the stored
null-vacuum and univalence theorems apply unchanged: a Killing-invariant state with a bounded remainder at the
edge of the past horizon is the null vacuum there, and the outgoing modes of the exterior are the I-state at
$8\pi M$, exactly. The Painlev\'e-Gullstrand field on all radii is a globally hyperbolic instance of the stored
collapse setting, so the stored double-limit theorem holds for the eternal hole as it stands, and one Hadamard
hypothesis, (O), gives the outgoing-sector condition on both branches in the scaling form, with no stationarity.
For two modes mixed with transmission $\Gamma$ (the scattering hypothesis (Sc), not stored for any field): thermal
occupancy on the future horizon, no late ingoing quanta and the flux $\Gamma n$ exclude each other in pairs, so
branch (1) of the premise as stored does not supply the flux formula with clause (b) of Premise (I), and the
outgoing-sector condition does; with two horizons, the null vacuum on both past horizons gives the
future-horizon occupancies $n_{b} + \Gamma(n_{c} - n_{b})$ and $n_{c} - \Gamma(n_{c} - n_{b})$, the two
future-horizon conditions are satisfiable by themselves, and all four hold together only if $\Gamma(n_{c} - n_{b})
= 0$. No premise's statement is changed by this result. (2) H\"afner's theorem was read (arXiv:math/0612501,
Theorem 1.1 and Theorem 5.1, Chapters 1 to 5) and set against the stored collapse model clause by clause. At
$a = Q = 0$ the exterior, the field (mass $\ge 0$, the charge decoupled) and the unit match, and the limit is the
fixed-position one that Premise (I) needs; the star's surface (a timelike boundary of the field's domain with an
MIT condition, under the source's assumptions (3.51) to (3.54), the field living outside the star only) and the
initial state (one state, the vacuum of the star at rest) are not objects of the stored model. It is not
imported. Premise (I) stays a postulate; clause (b) cannot be a theorem for the stored class of states, which
contains states with late ingoing quanta. All of this is transport-absent; the success clause is not met."
Attack item 10: replace by "Decide whether branch (1) of the edge premise is restated on the outgoing sector (exact
form on the past horizon, or the common Hadamard form (O)); if so, restate the window reading on the outgoing
modes. Then: (Sc) for the Dirac field on the Kruskal field (asymptotic completeness), as an import or a
derivation; a stored Schwarzschild-de Sitter field."
Attack item 11: replace by "A fixed-position late-time theorem for the stored smooth collapse field with an
in-vacuum (no published theorem known for a smooth collapse; H\"afner 2009, Melnyk 2004 and Bachelot 1999 use a
reflecting star), or a decision to adopt the reflecting-star model as a second collapse model and import
H\"afner's theorem for it with the surface assumptions stated exactly."

## What the maintainer would change, exactly
1. Accept synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons
   (status proved, version 1) after review. No existing entity is edited by it.
2. If Leon says yes to Decision 3: synthesis.premise-boundary-state-regular-at-the-edge version 5, branch (1)
   reworded "the carrier state omega_{N'} of the past horizon N' = {V = 0}, induced through the flux trace, has a
   bounded remainder at the edge; the late-time state of the boundary modes is its restriction to the half
   U < 0; (H0) holds with the inverse boost (the new theorem, (i))", or branches (1) and (2) merged into (O);
   pin the new theorem; then repin singularity.r-regularity-fixed-locus, singularity.p-univalence,
   synthesis.split-of-q-under-the-edge-premise-and-the-window-reading; and reword (W1) of
   synthesis.premise-window-reading-of-the-atom-ladders to name the outgoing modes.
3. hawking.premise-i-interface-identification, "Standing": after "H\"afner 2009, arXiv:math/0612501, not yet
   imported" put "(read 30 December 2026: its star has a boundary with an MIT condition and its initial state is
   the vacuum of the star at rest; it is not a theorem about the stored collapse field and is not imported)". A
   wording fix, no version change of substance.
4. synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field, "What is not claimed
   (4)": add "the eternal hole is covered in the scaling form by <the new theorem>(iii)". Wording.
5. The record text above.

## Decisions for Leon
1. H\"afner 2009 is NOT imported (KQ3 fired on the star's surface with its boundary condition, and on the initial
   state). Recommendation: keep Premise (I) a postulate and apply wording fix 3. This is the second time the same
   theorem has been read and found to be about another model; the record should stop listing it as "the
   candidate import".
2. Option, only if you want Premise (I) as a theorem somewhere: adopt the reflecting-star model as a second,
   explicitly separate collapse model (a new modelling premise, yours to adopt) and import the theorem for it at
   a = Q = 0. Draft of the Fact's formal text, NOT filed, to be checked against the published memoir before use
   (I read Chapters 1 to 5 through a summarising fetch and none of the proof): "Imported (D. H\"afner, Creation of
   fermions by rotating charged black holes, Mem. Soc. Math. France 117 (2009), arXiv:math/0612501, Theorem 1.1
   and Theorem 5.1 with (5.26)-(5.28), surface assumptions (3.51)-(3.54), at a = Q = 0). On the Schwarzschild
   exterior of mass M let the field's domain be r_* >= z(t), with z(t) = z(0) < 0 for t <= 0, dz/dt < 0 for
   t > 0, the surface timelike with the bound (3.53), and z(t) = -t - A e^{-2 kappa t} + xi(t), A > 0,
   xi = O(e^{-4 kappa t}) with its derivatives, kappa = 1/(4M); let the Dirac field of mass m >= 0 satisfy the
   MIT condition on the surface (any chiral angle), and let omega_col be the vacuum of the Hamiltonian of the
   slice t = 0. Then for test spinors Phi_1, Phi_2 translated by T in t at fixed position, the two-point function
   of omega_col tends as T -> infinity to the Fermi state of the exterior Hamiltonian H at inverse temperature
   8 pi M on the parts 1_{R+}(P^-) Phi_j that come from the horizon, plus the vacuum of H on the parts
   1_{R-}(P^-) Phi_j that come from infinity, with no cross term." GA restatement (U4): the source's unit is right
   multiplication by I sigma_3 on the even field; H and P^- are real-linear operators commuting with it;
   outside_ga: imported. The derived flux would then read: on a packet of the horizon part with energy near E
   the occupancy is n_F(E) at 8 pi M, and Gamma is the weight of the horizon part; clauses (a) and (b) of Premise
   (I) hold in that model. Recommendation: do not do this now; the reflecting star is not a model the series
   uses anywhere else, and the import would sit beside the stored collapse field without touching it.
3. Whether branch (1) of (H_E) is restated on the outgoing sector. Recommendation: yes, in the exact form on the
   past horizon (clause (ii)), keeping (Had-K) with (Stat) as the sufficient condition (it gives both sectors),
   and recording (O) as the common scaling form. Reason: as stored, branch (1) does not supply the occupancy the
   flux formula uses (clause (iv)), and describes an equilibrium hole. Cost: the window reading must name the
   outgoing modes; nothing numerical changes.
4. Whether hypothesis (Sc) (the two-channel reading: asymptotic completeness for the Dirac field on the
   Schwarzschild exterior and between two horizons) is sought as an import in a later run. Recommendation: yes,
   it is published mathematics (Nicolas 1995; Melnyk 2003; Daude 2010; from memory, not looked up now) and it would
   turn the readings of clauses (iv), (v) and of the stored scope theorem into theorems.
5. The record's sentence that the two future-horizon conditions "fail together": correct it as in the proposed
   text (they fail in the state regular on both past horizons; alone they are satisfiable). Recommendation: yes.
6. For QA's cluster: say which convention the stored conserved space uses for lepton flavour; the two
   sensitivities are 7821/6734 and 1221/922 only if the B/3 - L_i are separately conserved.
