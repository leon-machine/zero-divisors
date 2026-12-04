# attack-DA (cluster D, constructive): continuum to ladder, the dependants, the eternal case

Status: DONE (two entities filed, all gates clean). Sections 0 to 2 were written before any computation; 2a onward after. Target: Premise (R),
singularity.r-regularity-fixed-locus v4. Open problem: op.r-premises-external.

## 0. What the ladder wording of (R) says, as one number per mode (argued, one line)
For a, b in {v_k, v_k^*} and the phase flow alpha_t = Ad(e^{J t w_k K_k}), the only non-trivial
correlation functions are F_{v^*,v} and F_{v,v^*}; the relation F(t + Jp) = omega(alpha_t(b) a)
is n_k e^{p w_k} = 1 - n_k, i.e.
    n_k := omega(v_k^* v_k) = 1 / (1 + e^{p w_k}),  p = 2 pi / kappa.
So the ladder wording is: one occupation number per mode, the Fermi value at the mode's weight. It
says nothing about omega(v_k), about pairs of modes, or about the weights w_k themselves (those are
(Q)'s weight clause).

## 1. Routes for the discretisation clause (written before computing)

Notation: continuum I-state at rapidity period 2 pi on CAR(L^2(R_+, du)), Mellin variable w
(u^{-1/2 + I_4 w}), symbol m(w) = 1/(1 + e^{-2 pi w}); a unit packet f has Mellin density
rho_f(w) = |f^(w)|^2 and occupation n_f = int rho_f m dw (stored: positive-null-energy (iv)).

Route P (packets, restriction to a subalgebra; the problem's own route).
  Delivers: (P1) for EVERY unit packet f, the correlation functions of a(f), a^*(f) under the TRUE
  boost satisfy the KMS relation at 2 pi / kappa exactly (no width condition): this is the
  single-mode clause of (R) with the Killing flow not replaced by a phase. (P2) the single-mode
  marginal of omega on the algebra of a(f) is even and is exactly the Gibbs state of a phase flow at
  period 2 pi/kappa with weight w_eff(f) defined by m(w_eff) = n_f (exists, unique). (P3) an exact
  bound |n_f - m(w_mean)| <= C sigma^2 with C = sup|m''|/2 = pi^2/(3 sqrt 3), sigma^2 the Mellin
  variance; for densities symmetric about w_0 an exact closed formula and a sign (the packet is
  always closer to 1/2 than the ladder value: "hotter"); (P4) a bound on the phase-flow error
  |F_f(t) - n_f e^{-I w_mean kappa t}| <= kappa |t| sigma.
  Needs: nothing but the symbol m. Fails if: the bound constant cannot be had exactly, or (D1) the
  packet family has to be chosen with a preferred width or centre lattice.
  Limit: exact ladder value at the dynamical weight is NOT recovered for any normalisable packet
  with w_0 != 0 and symmetric density (strict inequality). So Route P alone gives "limit plus exact
  error", not an identity.

Route B (box / image sum; from another subject: method of images, as for thermal states on a circle).
  Delivers: the ladder state with occupations exactly m(w_k), w_k = 2 pi (k + 1/2)/L, is the
  antiperiodic image sum over rapidity translations by L of the continuum two-point kernel
  (Poisson summation); exact for every box length L > 0. The ladder algebra is then the CAR algebra
  of the twisted-periodic sector (beta_{L/kappa} psi = - psi), NOT a subalgebra of the generator
  algebra. Needs: absolute convergence of the image sum (kernel decays like e^{-|s|/2}); an
  identification of the stored ladder with that sector (not in the store unless found). Fails if:
  the identification is a new premise that carries a period (D1): L = 2 pi gives (Q) v3's affine
  weights kappa(k + 1/2), so check that L stays free in (R).

Route E (effective period; my own).
  Read the packet marginal as KMS at an effective period p_f = log((1 - n_f)/n_f) / w_mean and
  compute p_f / (2 pi/kappa) exactly: leading deficit - pi sigma^2 tanh(pi w_0)/w_0, at most
  pi^2 sigma^2. Delivers the exact statement of what a dependant gets if it insists on the phase
  flow at the mean weight. This is the quantitative form of DB's expected counter-model ("ladder
  marginals KMS at another period") and bounds it.

Choice: Route P as the theorem (it is a statement about restrictions of the given state, so it
needs no new identification), with Route E as its corollary and Route B as a second clause IF the
image-sum identity is proved cleanly and the identification is stated as a hypothesis, not hidden.
Reason: P is the only route whose every premise is the continuum I-state itself.

## 2. Kill conditions (pre-registered)
- D1 (RUN.md): the discretisation needs a choice of packet that is itself a period or temperature.
  Operational form: any clause whose statement fixes the packet width, the box length L or the
  lattice of centres in units of 2 pi. Route P must hold for all unit packets; Route B for all L.
- D2 (RUN.md): some dependant uses a clause of (R) that no temperature-free theorem delivers.
  Operational form: a dependant's proof uses n_k = m(w_k) EXACTLY at a prescribed weight w_k on a
  mode that must be a normalisable vector of the generator algebra with the true flow. Then the
  packet theorem gives only an approximation and the exact value needs Route B's identification.
- D-own-1: the claimed sign (packets hotter than the ladder value) fails for some symmetric density
  (checked exactly on rational instances before being stated).
- D-own-2: the eternal-case assembly has (R) or (N+) or a KMS/period hypothesis in the past cone of
  any step (checked with `cone`).

## 2a. RESULT: the discretisation clause (FILED, gates clean)

Entity: store/claims/synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state/
(status proved; uses hawking.i-state-continuum@5, hawking.imported-quasi-free-states-car-algebra@2,
hawking.imported-ideal-fermi-gas-uniqueness@2; no postulate in its past cone; (R), (N+) in lineage only).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 6/6 pass; tp.mutants all functions "ok" (no W413);
check4 exit 0, "0 error(s), 0 other finding(s)".

Setting: CAR(h-space) with any self-adjoint one-particle generator h, the continuum I-state at beta
(symbol m(h), m(x) = 1/(1 + e^{beta x})) as the ONLY hypothesis. For a unit f: spectral measure mu_f,
n_f = int m dmu_f, effective weight w_f := m^{-1}(n_f).

What is recovered, exactly (all PROVED; exact rational instances in the check):
 (i)  One mode: the restriction to the ladder {a(f), a^*(f)} satisfies the gluing relation of (R) at
      the period beta for the phase flow of weight w iff w = w_f, and w_f lies in the closed convex hull
      of supp mu_f (interior unless f is an eigenvector). So: (R)'s ladder wording holds EXACTLY, at
      EXACTLY the period, at a weight the mode determines to within its own spectral window.
 (ii) Windows: for pairwise disjoint spectral windows I_k and any unit f_k = E(I_k) f_k, the restriction
      of the I-state to CAR(span f_k) IS the I-state (unique KMS state, Gibbs product) of the phase flow
      with weights w_k in hull(I_k), at the same beta. An exact restriction to a subalgebra, not a limit.
      (Straddling modes are correlated: the window hypothesis is needed; pinned instance 2/25.)
 (iii) Flow error: ||tau_t(a(f)) - e^{-I t w} a(f)|| <= |t| delta, delta = sup over supp mu_f of |x - w|
      (<= window diameter). The period is never approximated: the TRUE-flow two-point function of every
      packet satisfies the KMS relation at beta exactly (this is DB's route 3; it is stored already as
      hawking.i-state-continuum (1),(3) and I only restate it per mode).
 (iv) |n_f - m(mean)| <= beta^2 Var / (12 sqrt 3) (constant = half sup|m''|; in Mellin units at
      beta = 2pi/kappa: pi^2 sigma_w^2 / (3 sqrt 3)). Direction: for one-signed support (Jensen) and for
      measures symmetric about the mean (closed formula q(q-1)(y-1)^2 / (2(1+q)(1+qy)(y+q))) the mode is
      always occupied as at a weight NEARER ZERO than its mean weight ("hotter"). Mixed-sign asymmetric:
      no direction (two pinned instances, 257/259 < 2 < 89/43).
 (v)  Not recovered: with continuous spectrum no mode is multiplied by a phase by the true flow, and
      w_f != mean weight generically. The same ladder is consistent with period beta' iff
      w_f/x_+ <= beta'/beta <= w_f/x_- (hull [x_-, x_+], 0 < x_-): one window mode fixes the period only to
      within its relative width. Prescribed weights can be met exactly by TUNED modes (existence), but
      the tuning uses m, i.e. the period: D1 FIRES for that sub-clause and the entity says so.
 (vi) Converse: within tau-invariant gauge-invariant quasi-free states, "gluing at period p on every
      window mode with the weight confined to the window" <=> the state is the continuum I-state at p.
      So nothing is lost by the discretisation, and the confinement of the weight is what carries the
      content (unconfined, single-mode (R) is empty: any 0 < n < 1 fits any period at one weight).

For CA: your late-time continuum I-state at rapidity period 2pi is exactly the hypothesis; clauses
(i)-(iii) then give the ladder wording on every family of window modes with no further input. Cite the
entity id above (version 1). If your late-time statement is a limit of states, (i)-(ii) apply to the
limit state; n_f is continuous in the symbol (|n_f - n'_f| <= ||A - A'||).
For DB: the Jensen clause, the variance constant, the "true flow exact" clause and the other-period
interval are IN this entity (clauses (iii)-(v)); please do not file them again. Your counter-models
(packets of a state at another period that satisfy ladder (R) at 2pi/kappa at some weight) are
consistent with (v)(b) and bounded by (vi): they cannot do so on ALL window modes with confined weights
if the state is invariant. On "D1 if the weight assignment depends on beta": the effective weight is
not an assignment; it is the unique weight at which (R)'s own gluing relation holds for the given state
and period (the relation only ever sees the product p*w). The theorem is the beta-independent
statement that this weight lies in the mode's window.

Kill conditions: D1 not fired for (i)-(iv),(vi) (every unit vector, every disjoint family, every
width, no lattice); FIRED for (v)(c) (tuned exactness), recorded in the entity. D-own-1 not fired.

Stored prior content NOT claimed: "recovered only for vanishing Mellin width"
(positive-null-energy (iv)); "no vector lies in a fibre; tuned subalgebras carry any array's occupations"
(light-ray-continuum-is-the-twist-integral... (i)). Route B (image sum) is essentially that stored
fibre decomposition (the antiperiodic array is the fibre delta = 1/2 of the one-window flow); not refiled.

## 3. Dependants table (the eleven direct dependants of (R) v4; read from their statements and proofs)

Clauses of (R): [S] single-mode gluing at the period for a phase flow of weight w_k, i.e. the one number
n_k = 1/(e^{p w_k} + 1); [P] the value of the period p = 2pi/kappa only; [+] the sign of the period;
[E] the Euclidean wording (single-valued on the regular Euclidean section). Nobody uses a joint
statement, and nobody uses omega(v_k) or inter-mode data from (R).
"Cont." = the continuum statement (I-state at 2pi/kappa on the generator algebra) suffices as it stands;
"Win." = suffices through the window theorem (2a), with w_k read as the effective weight.

| # | dependant (future cone) | how (R) enters | clause | what suffices |
|---|---|---|---|---|
| 1 | singularity.rate-discharge-hypothesis-iii (141) | THE HUB: solves the gluing equation, n_k = 1/(e^{beta w_k}+1), faithful, same T at every mode | S, + | Win. (i): identical equation, exact; faithfulness from 0 < n_f < 1 |
| 2 | singularity.modular-descent (110) | normalises the modular parameter of ONE horizon pair to the geometric period; "positivity arrives with (R)" | P, +, S on one pair | Cont. for P and + (sign fixed by the null vacuum); the pair's Fermi matrix via Win. (i) |
| 3 | synthesis.boundary-mode-thermal-entropy (98) | via #1: s(x) of one mode, x = 2pi w/kappa; zero weight gives ln 2 | S | Win. (i); the zero-weight case is exact for any mode symmetric about weight 0 (n = 1/2) |
| 4 | synthesis.quarter-from-temperature (82) | only T = kappa/2pi, then Clausius | P | Cont. No discretisation needed at all |
| 5 | synthesis.residue-from-mode-entropy (58) | via #3, #4: sum of mode entropies at Killing weights w_j | S, P | Win. (i),(ii) with effective weights; equality case needs zero-weight modes (exact, as in #3) |
| 6 | hawking.imported-modular-descent-premises-geometric-normalisation (49) | restates #2: Fermi-Dirac at beta = 2pi of rapidity, per mode of frequency w | P, +, S | as #2 |
| 7 | singularity.chains-state-class-stability (12) | class C = even states with all single-mode marginals Gibbs at 2pi/kappa; "(R) constrains none of the correlations" | S, used in BOTH directions (member of C => (R)) | Win. (i) gives membership. NOTE: the theorem route delivers MORE than (R): on window ladders the state is the PRODUCT member of C (2a (ii)). See decision 5 |
| 8 | singularity.modular-flow-boundary-modes-holonomy-universal (6) | "the modular flow is the boost at the geometric period" | P | Cont. |
| 9 | one-relation.imported-single-mode-thermality-modular-period (2) | restatement: single-mode thermality; beta = 8 pi M is the state's modular period | P, S | Cont. + Win. (i) |
| 10 | angle.imported-singularity-papers-state-selection (0) | restatement: "(R) imposes KMS at that period mode by mode"; weights quoted from (Q) v2 | S, P | Win. (i); the weights are (Q)'s, not (R)'s |
| 11 | state-selection.rate-discharge-hypothesis-iii (0) | single-valued continuation regular at the fixed locus forces beta = 2pi of rapidity (with the GMC) | E, P | Cont. plus the stored equality of periods (singularity.euclidean-section-period: regular exactly at 2pi/kappa). The Euclidean wording is matched through the real period only, as (R) v4 itself says |

Findings from the table:
- D2 did NOT fire in its registered form: no dependant uses a clause that the continuum statement plus
  the window theorem fails to deliver. All eleven reduce to [P] (four of them to [P] alone or nearly:
  #4, #8, and the period parts of #2, #6, #9, #11) or to the one-number statement [S].
- No dependant needs the Killing flow to act on a mode by a phase beyond the gluing equation: the
  phase flow is used only to write that equation. So the stored obstruction (and DB's clause (i): no
  phase-acted ladder inside the continuum algebra) blocks none of them.
- The residual, common to all eleven and NOT closable by any theorem about the generator algebra: they
  are stated on the ladders of T05's radial atom (unit J, the boundary modes / the horizon pair), and
  the store has no statement identifying those ladders with window modes of the generators' continuum
  (unit I_4). This is a dictionary, not dynamics, and it carries no period. It is decision 1.
- Dependants that take prescribed weights (#5 equality case, #10, and everything downstream that
  uses (Q)'s kappa(k + 1/2)) get exact values only with tuned modes (2a (v)(c); DB (iii): tuning is
  always fitted to the period) or with weights read as effective weights. (Q)'s weight clause is not
  (R)'s business, and was already recorded as not given by the continuum.
- None of the eleven uses (R) at a finite time or on finite-distance field modes (CB's question): all
  are statements about the stationary marginals of the boundary modes.

## 4. The eternal hole (FILED as an assembly, gates clean)

Entity: store/claims/synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge/
(status proved; uses stationary-generator-states-and-the-edge-scaling@2, local-normality-at-the-edge@4,
microlocal-condition-on-a-generator@6, hadamard-scaling-limit-premise@8, null-vacuum-on-a-horizon-
generator@1, the window theorem@1, euclidean-section-period@6; every one has holds_given []).
Gates: tp.lint 0/0; tp.checkone 4/4; tp.mutants all "ok"; check4 exit 0, 0 errors 0 findings.

Answer to "is this already a theorem in the store up to assembly": YES. The store had every step:
stationary + g.i.q.f. + (local HS | microlocal | bounded remainder) at the edge => omega = omega_0
(edge-scaling (ii), local-normality (iv), microlocal (ii)); omega_0 restricted to a half is the I-state
at 2pi/kappa, unique KMS (null-vacuum (iii)). These four results have NO postulate in their cones
(checked: holds_given [] for each; `cone` past of the microlocal result has no premise). What the store
did not have: (a) the chain written as one theorem that does not route through (N+)
(positive-null-energy-gives-r-premises assumes (N+), so everything citing it inherits the premise);
(b) the bulk form: Hadamard near the bifurcation surface => bounded remainder, by the theorem (HS)
clause (b) (proved after the edge results were written); (c) the ladder wording (2a).
Labels: (i)-(iii) PROVED (assembly; given the imported Facts the stored results rest on);
(iv) PROVED, stored; the identification "Killing flow of the eternal hole = beta_t on the carrier" and
"a chart containing the bifurcation surface exists (Kruskal)" are ARGUED/literature and sit in the
setting, not in a proof step (the store's own computation of the first is in a clause of
positive-null-energy (iii)(a) that does not use (N+), but I could not pin it without importing (N+)
into the cone: decision 3).

Are the premises thermal in disguise? (agrees with DB's independent D3 analysis)
- They name no temperature, period or KMS condition; the 2pi comes out of the Mellin symbol of
  1/(u - v + I_4 0). The only non-neutral datum is the time orientation (which ground state omega_0
  is): it fixes the SIGN of the period, no magnitude.
- On the whole-generator algebra the premise is STRICTLY stronger than continuum (R) on both halves
  (omega_1^x, stored). Not a renaming.
- On the exterior half algebra alone, within stationary g.i.q.f. states, "extends to a state regular
  at the edge" <=> joint KMS at 2pi (DB (v)(a); in my entity: "(ii) is the whole state there"). So seen
  from outside the hypothesis is not weaker than the conclusion: the eternal case changes the KIND of
  input (regularity across the edge + stationarity, i.e. Kay and Wald's hypothesis), not its strength.
  It is a characterisation theorem. The collapse route (cluster C) is where the input is weaker.
- Kill condition D-own-2 did not fire. D3 (the run's): fires only in the exterior-algebra sense.

## Kill conditions: summary
D1: not fired for the untuned clauses; FIRED for exact recovery at prescribed weights (tuning uses the
period); recorded in the entity. D2: not fired; replaced by the identification gap (decision 1).
D-own-1, D-own-2: not fired. D3: see section 4.

## Unexpected links
- The effective weight is the only weight (R)'s own relation can see: (R) on one ladder constrains only
  the product p * w_k. So the stored ladder wording has content only together with an independent
  meaning of w_k; on the continuum that meaning is "inside the mode's spectral window", and with it the
  ladder wording on all window modes is EQUIVALENT to the continuum statement for invariant states
  (2a (vi)). DB's counter-models (single wide packets meeting any period) and my converse are two sides
  of this: the quantifier over all window modes cannot be dropped.
- A spread mode is always "hotter" than its mean weight (one-signed or symmetric content): any
  finite-width reading of the series' boundary modes biases occupations towards 1/2, by at most
  pi^2 sigma_w^2 / (3 sqrt 3) in Mellin variance. Relevant to the residue count (#5), where the equality
  case wants n = 1/2 exactly: a mode symmetric about weight zero has it exactly at any width.
- chains-state-class-stability (#7) says (R) leaves the joint state free; the theorem route gives the
  product state on window ladders. For the stationary eternal hole there is no tension (nothing
  evolves), but the rate model's use of correlated members of C is then about states that are not the
  stationary one. Worth one sentence in #7 if (R) is repinned.
- DB's remark that (Q) v3's weights kappa(k + 1/2) are the fermionic Matsubara frequencies of 2pi/kappa
  fits the stored twist-integral result: the (Q) array is the fibre of the one-window flow at window
  length exactly one thermal period. A weight lattice of that spacing carries the period; (R) does not
  need it.
- For C: CA's clause (iii) (late-time continuum I-state for collapse) is exactly the hypothesis of 2a;
  nothing else is needed for the ladder wording there. CB's "current-boson identification / dictionary"
  is the same object as my decision 1.

## Proposed text for the open-problem record (op.r-premises-external, appended to "known")
"(3 December.) The eternal hole without the premise: a boost-stationary gauge-invariant quasi-free
state of the generators' modes whose difference from the null vacuum is bounded, square integrable or
smooth at the edge, or which is the restriction of a Hadamard state of the Dirac field, is the null
vacuum, hence the I-state at $2\pi/\kappa$ on each half; the chain uses no postulate
(\claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}).
It is Kay and Wald's mechanism: on the whole generators the hypothesis is strictly stronger than the
conclusion, on the exterior algebra it is equivalent to it. Ladder against continuum: given the
continuum I-state, every mode with spectral support in a window carries the ladder wording of (R)
exactly at the same period at an effective weight inside the window, families of disjoint windows
carry it jointly as an exact restriction, the phase flow is within time times width of the Killing
flow, and for invariant states the ladder wording on all window modes with confined weights is
equivalent to the continuum statement
(\claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}). What remains
for (R) as stored: the reading of the radial atom's ladders as window ladders of the generators'
continuum, which no result supplies, and the case of collapse."

## What would make (R) a theorem (the maintainer's change, exactly)
1. Adopt, as a definition-level reading (a new object or a clause of obj.hawking.continuum-mode-space;
   maintainer-only, Leon's decision 1): "the ladders {v_k, v_k^*} of Premise (R) are ladders of window
   modes of the generators' continuum mode space, and w_k is the mode's effective Killing weight".
   It names no period and no state.
2. (R) version 5: keep the formal statement; change status postulate -> proved FOR THE ETERNAL HOLE with
   derivation uses = [synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-
   the-edge@1, synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1], hypotheses
   named in the statement: (E1) boost stationarity, (E2) the local condition at the edge, g.i. quasi-free,
   the reading of step 1. For holes formed by collapse use CA's theorem in place of the first premise
   (its hypotheses: Hadamard, g.i. quasi-free, J3, geometric-optics scope as CA/CB state it).
   If Leon prefers not to split by case: leave (R) a postulate and add the two entities as `supports`.
3. Replace the note in (R) "recovered only for modes of vanishing Mellin width" by: "recovered exactly,
   at the same period, on every window mode at an effective weight inside its window; the Killing flow
   acts on the mode as the phase flow to within time times the window's width; no mode is multiplied by
   a phase exactly" with the two claimrefs (mine and DB's clause (i)).
4. Repin the eleven dependants per the table: #4 and #8 need only the continuum statement; the rest go
   through #1 (rate-discharge), whose proof is the gluing equation and holds verbatim.
5. No change is needed to (Q); its weight clause stays an input.
I made none of these changes.

## Decisions for Leon
1. The dictionary: are the radial atom's ladders (unit J) to be READ as window ladders of the
   generators' continuum (unit I_4)? Without it no theorem on the generator algebra reaches the stored
   wording of (R); with it the two filed entities do, for the eternal hole. Recommendation: yes, as a
   named reading (not a postulate about the state), recorded as an object or note; it is the same
   dictionary CB asks for.
2. Whether the eternal-hole theorem counts as "(R) derived" given that, seen from the exterior algebra
   and within stationary states, its hypothesis is equivalent to its conclusion (characterisation, not
   a weaker input). Recommendation: accept it as the theorem it is (Kay-Wald's shape, no period in the
   hypothesis), say "characterisation" in the open-problem record, and rest the claim "the thermal chain
   no longer starts from a thermal postulate" on the collapse result, where the input is weaker.
3. Split synthesis.positive-null-energy-gives-r-premises (iii)(a) (Killing flow = the carrier's boost,
   affine parameter e^{kappa s}/kappa) into a premise-free result, as was done on 7 November for the null
   vacuum and the edge scaling, so the eternal entity can pin it instead of carrying it in its setting.
4. Store a gravitational field covering the bifurcation surface (a Kruskal gauge), or accept form
   (E2d) on a chart taken from the literature. Forms (E2a) to (E2c) do not need it.
5. chains-state-class-stability: add a sentence that a derived continuum statement gives the product
   member of C on window ladders (the freedom of the joint state is then a statement about
   non-stationary states).
6. Overlap to merge before refereeing: my eternal entity clause (iv) and DB's clause (v) both state
   the D3 analysis (mine as a short stored citation, DB's with the exterior-algebra equivalence
   proved). Recommendation: keep DB's as the home of the equivalence and let mine cite it.
7. Literature cited from memory in the two entities (Araki 1971 / Bratteli-Robinson for restriction
   of quasi-free states; Kay-Wald; Hartle-Hawking; Israel; Kruskal; Sanders 2015 for the Dirac HHI
   state, not read): to look up or import in the maintainer pass. No reference entry was appended.
