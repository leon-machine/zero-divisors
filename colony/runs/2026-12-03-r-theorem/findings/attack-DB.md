# attack-DB (cluster D, adversarial): break the discretisation and the eternal case

Status: FILED. One entity, gates clean. Sections below the kill conditions were written after computing.

## Orientation (direct lookups)
- (R) v4 is worded on a ladder {v_k, v_k^*} with a PHASE flow alpha_t = Ad(e^{J t omega_k K_k}). For one
  fermionic mode this is a single scalar equation: occupation n_k = 1/(1 + e^{p omega_k}), p = 2pi/kappa.
- Continuum: symbol m(w) = (1 + e^{beta w})^{-1} of the I-state; a normalisable packet f has occupation
  n_f = int m dmu_f (mu_f the spectral measure of f for the one-particle boost generator h).
- synthesis.point-spectrum-boost-admits-no-half-sided-translations: the Borchers mechanism is absent on
  point spectrum. It says nothing against KMS states on point spectrum (they exist at every period).
- synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit (ii),(iii),(v) and
  synthesis.local-normality-at-the-edge-gives-the-null-ground-state (iv),(v): within stationary g.i.q.f.
  states the edge condition is equivalent to (N+); omega_1^x (product of the two half I-states at 2pi)
  satisfies continuum (R) on each half and fails the edge condition.

## Routes
1. (The problem's own.) Use the point-spectrum no-go directly: any flow-intertwining embedding of a
   phase-flow ladder into the continuum mode space is zero (h has no eigenvectors). Delivers: the ladder
   wording is unreachable as an exact subsystem. Needs: absolutely continuous spectrum of h (Mellin).
   Fails if: the dependants never use the phase flow, only the occupation number.
2. (From another subject: convexity / moment problem.) Treat ladder (R) as the scalar equation
   n_f = m(omega_f) for a packet with an assigned weight. Jensen on the Fermi function gives a strict
   one-sided failure for positive-frequency packets at the mean frequency, an exact bound in the variance,
   and counter-models: packets of a state at ANOTHER period that satisfy ladder (R) at 2pi/kappa exactly,
   and packets of the right state that are KMS at any other period (including negative). Delivers: ladder
   (R) on packets is a property of the weight assignment, not of the state, unless the width is controlled.
3. (My own.) The exact identity that survives: with the TRUE Killing flow (not a phase), the displayed
   KMS relation of (R) holds exactly for every packet of compact spectral support. So the gap is located
   in exactly one clause of (R): "alpha_t acts on the ladder by a phase".
4. (Eternal case, D3.) Compare, inside stationary g.i.q.f. states, (E) = edge condition on the whole
   generator, (Rc) = joint continuum KMS at 2pi on a half, (R) = single-mode ladder wording. Decide
   equivalence or strict implication, on the full algebra and on the exterior (half-line) algebra.

## Choice
Routes 2 + 3 as one result (with route 1 as its first clause), because together they give the exact
statement the RUN's "known obstacle" asks for; route 4 decided by lookup plus one short argument, since
the store already holds both directions' ingredients.

## Kill conditions (registered before computing)
- K1 (kills my obstruction): a normalisable continuum mode exists on which the Killing flow acts by a
  phase. Then the ladder wording is exactly reachable and route 1 is void.
- K2 (kills the counter-models): for the I-state at 2pi, n_f = m(mean frequency of f) for all packets in
  some open family, with no dependence of the family on the period. Then DA has an exact discretisation.
- K3 (kills the Jensen clause): an exact rational instance with positive-frequency support where
  n_f <= m(mean).
- D3 (the RUN's): within stationary g.i.q.f. states the eternal-case premise is equivalent to (R).
  Pre-registered reading: equivalence must be tested separately (a) on the whole-generator algebra and
  (b) on the exterior half-generator algebra, and separately against joint continuum (Rc) and single-mode
  (R). D3 fires only where both directions are proved.
- Against DA (to test at midpoint): D1 if DA's packet family or its weight assignment depends on beta.

## What was established
Entity filed: store/claims/synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space (status proved,
uses hawking.i-state-continuum@5, synthesis.null-vacuum-on-a-horizon-generator@1,
synthesis.stationary-generator-states-and-the-edge-scaling@2,
synthesis.local-normality-at-the-edge-gives-the-null-ground-state@4; none of them holds given (R) or (N+)).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 4/4 pass; tp.mutants no W413 (two surviving samples are
loop-range literals of instance lists); check4 0 errors, check result pass.

Hypothesis (A): the one-particle Killing generator h has absolutely continuous spectrum (true on a
half-generator, h = -+ kappa w in the Mellin variable, and in the s-wave sector).

(i) PROVED. No element x of CAR(h) other than a scalar has tau_t(x) = phase * x; so the continuum mode
    space contains NO ladder {v, v*} on which the Killing flow acts by a phase, quasi-free or not, and any
    flow-intertwining map from a point-spectrum one-particle space is zero. This is task 1's answer: the
    ladder wording of (R) is unreachable from the continuum as an exact subsystem, not only hard to reach.
    (Graded asymptotic abelianness from Riemann-Lebesgue; odd part killed by x x* = -x* x.) It is the
    converse of the stored point-spectrum no-go: that one says the 2 pi mechanism is absent on point
    spectrum, this one says point spectrum is absent where the mechanism lives.
(ii) PROVED (elementary; DA has the same). With a phase flow put in by hand, the ladder wording is the one
    equation n = 1/(1 + e^{p w}).
(iii) PROVED. For a packet (compact spectral support) and a weight w chosen without reference to the
    period, the set of periods beta at which the I-state at beta meets the ladder wording on it has no
    accumulation point in [0, inf), unless w = 0 and the spectral measure is symmetric about 0 (then
    n = 1/2 and no period is named). Proof by odd moments (all odd moments would have to be those of a
    point mass). Exact instance: masses 11/50, 3/50, 18/25 at -5, -1, 3 (units delta, e^{-beta delta} = 1/2)
    meets it exactly at beta (n = 1/3 = m(1)) and fails at 2 beta (92896/333125 against 1/5).
    Consequence: K2 cannot fire; an exact discretisation at nonzero weights is always fitted to the
    period, i.e. DA's kill condition D1 fires for every EXACT discretisation at prescribed weights.
(iv) PROVED (existence by convexity) + COMPUTED (exact instances). Counter-models for task 2: for the
    I-state at ANY period beta' and for the boost ground state, every weight w != 0 and every period p,
    there is a smooth packet with mean frequency w (so the weight is inside the hull of its support)
    whose ladder marginal meets the wording at period p. Instances at e^{-beta delta} = 1/2: state at
    period 2 beta, masses 52/81, 1/27, 26/81 at 0, 1, 3: occupation 1/3 = m_beta(1) (own value 1/5);
    ground state, masses 1/3, 2/3 at -1, 2: occupation 1/3; state at beta/2: masses at -17, 1, 3.
    And in the right state the same construction gives every other period. So ladder marginals on single
    packets do not see the state's period without a width control.
(v) PROVED from stored results plus a shell argument. Task 3, see next section.

Not established / dropped: my own sign and bound clauses (Jensen on positive support, sharp constant
beta^2 sigma^2 / (12 sqrt 3), symmetric densities always hotter, inverted and colder straddling packets)
were all found independently and agree with DA's; removed from my entity as duplicates of DA's (iv).

## Kill conditions: outcome
- K1 did not fire (clause (i) is the proof that it cannot).
- K2 did not fire (clause (iii)).
- K3 did not fire (strict Jensen; instance 2/9 > 1/5).
- D3 (the RUN's): fired in ONE of three senses, not in the other two:
  (a) On the algebra OUTSIDE the edge (half-generator), within stationary g.i.q.f. states, the one-sided
      edge condition (W - W_0 square integrable near the edge), joint KMS at rapidity period 2 pi, "is
      the restriction of the null vacuum" and "extends to a state satisfying the eternal-case premise"
      are EQUIVALENT (proved). In this sense the eternal-case premise, seen from outside, IS the joint
      continuum (R): D3 fires. Mechanism: a stationary state is homogeneous under the scaling about the
      edge, so "regular at the edge" is a statement about the whole symbol, not a local one.
  (b) On the WHOLE generator the premise is strictly stronger than joint continuum (R) on both halves:
      the product omega_1^x of the two half I-states at 2 pi (stored) separates them. Not a renaming.
  (c) Against the STORED (R) (single-mode ladder wording): neither implies the other at nonzero width
      (clauses (i), (iv) and strict Jensen). Not a renaming.
  Candid reading: the eternal-case derivation is a characterisation theorem of Kay-Wald/Bisognano-
  Wichmann type. Its hypothesis names no period (the 2 pi comes out of the Mellin symbol of
  1/(u - v + I_4 0)), so it is a theorem and not circular; but for stationary states its hypothesis is not
  weaker than its conclusion as seen from outside. It changes the KIND of the input (regularity instead
  of temperature), not its strength. The collapse route (cluster C) is where the hypothesis is weaker.

## Attack on DA's route (read at midpoint and before filing)
DA filed synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state. Read in full (formal).
- No error found in its clauses. Its sign claim for symmetric densities (my first target) is TRUE:
  the pair sum m(x0+d) + m(x0-d) = (2 + a r)/(1 + a r + a^2) is increasing in r = 2 cosh(beta d) for a > 1.
- Its clause (ii) (window ladders are an exact restriction and "the I-state at beta of the phase flow
  with the effective weights") is true but the effective weight is DEFINED from the state through m_beta:
  w_f = beta^{-1} ln((1-n_f)/n_f). The same sentence holds for the restriction of ANY g.i.q.f. state with
  0 < n < 1 at ANY period. So the content is only "the effective weight lies in the window" (DA says so
  in its (vi)), which fixes the period to within the relative width of the window (DA (v)(b)). D1 does
  not fire on DA's statement as worded, but it fires on any reading in which the dependants' weights
  are prescribed: my clause (iii) proves the tuning then needs the period, which DA's (v)(c) remarks.
- DA's (vi) (converse: all window modes, weight in the window, tau-invariance => the I-state) is not
  contradicted by my (iv): mine is single packets with wide support; DA needs every mode of every
  bounded interval. Together: the quantifier "every window mode" cannot be weakened to "one mode per
  weight".
- DA's (v)(a) is the quasi-free case of my (i); mine is at the level of the algebra.
- Route B in DA's plan (image sum over a rapidity box of length L, weights 2 pi (k + 1/2)/L): if
  pursued, note that (Q)'s weights kappa (k + 1/2) need L = 2 pi in rapidity, i.e. a box whose length is
  the period itself (the weights are then the Matsubara frequencies of beta): D1 on that reading.
- Units: DA's ladders are in the continuum with unit I_4; (R)'s are on the radial atom with J. Both of
  us flag it; neither result supplies the identification.

## Unexpected links
- (i) and the stored point-spectrum no-go are a pair: no half-sided translations on point spectrum; no
  point spectrum (no eigen-elements at all) inside the continuum algebra. Together they say the ladder
  picture and the continuum picture are related only by a limit or by a re-modelling, never by inclusion
  with the flow.
- (Q)'s weights kappa (k + 1/2) are the fermionic Matsubara frequencies of the period 2 pi/kappa. A mode
  set with those weights already contains the period; (R) on it at p = 2 pi/kappa then reads
  n_k = 1/(1 + e^{2 pi (k + 1/2)}). ARGUED, not filed: worth a look by whoever owns (Q).
- For cluster C (bridge lead): CA's step 3 ("deliver the discrete wording") is bounded by (i) and (iii):
  whatever late-time continuum statement CA proves, the ladder wording follows only at vanishing width
  or with DA's effective weights.

## Proposed text for the open-problem record (op.r-premises-external, "known")
"Ladder against continuum (3 December): under absolutely continuous spectrum the continuum mode space
contains no element that the Killing flow multiplies by a phase, so no ladder of (R) sits inside it; on a
wave-packet the ladder wording is one equation n = 1/(1 + e^{p w}), met exactly at a nonzero weight only
on a discrete set of periods (so only by modes fitted to the period), while single packets of states at
other periods meet it at the Hawking period (\claimref{synthesis.no-exact-ladder-for-r-inside-the-
continuum-mode-space}). Within stationary gauge-invariant quasi-free states the edge condition is
strictly stronger than the joint continuum statement on the whole generator and equivalent to it on
the algebra outside the edge."

## What would make (R) a theorem (the maintainer's change, exactly)
By clause (i), (R) as worded in version 4 (ladders with a phase-acting Killing flow) cannot be the
conclusion of any theorem proved on the continuum mode space. Two exact options:
 A. Restate (R) (version 5) on the continuum: "the state on the half-generator algebra is the continuum
    I-state at rapidity period 2 pi" (or its single-packet form with the TRUE flow, which holds for every
    packet, DA (iii)). Then for the eternal hole it is a theorem already in the store up to assembly:
    stationary + g.i.q.f. + local Hilbert-Schmidt condition at the edge => null vacuum
    (local-normality (iv), holds given nothing) => I-state at 2 pi on each half (null-vacuum (iii)).
    The dependants then read their occupation numbers through DA's window-mode clause, with the stated
    width error or with effective weights.
 B. Keep (R) on ladders. Then it stays a premise; the continuum theorem supports it only in the limit
    of vanishing width, and the note in (R) should cite clause (i) and (iii) instead of "recovered only
    for modes of vanishing Mellin width".
No change to (R) was made by me.

## Decisions for Leon
1. Option A or B above. Recommendation: A, with the eternal case labelled as a characterisation (see
   D3(a)), and the collapse case left to cluster C.
2. Whether a characterisation whose hypothesis, for stationary states and seen from outside, is
   equivalent to its conclusion counts as "derived" for the eternal hole. Recommendation: yes as a
   theorem (it is Kay-Wald's and Bisognano-Wichmann's shape and names no period), but record D3(a) in
   the open problem so the thermal chain is not described as resting on a weaker input there.
3. Hypothesis (A) (absolutely continuous spectrum) is used by clause (i); the stored definition of the
   continuum mode space allows any self-adjoint h. Whether to add (A) to the generator case of the
   definition (maintainer-only).
4. Whether the dependants that take weights from (Q) (kappa (k + 1/2)) are to be read with DA's
   effective weights (then (R) on those ladders partly defines the weights) or with prescribed weights
   (then the modes are fitted to the period, clause (iii)). This is DA's D2 seen from my side.
5. Prior art cited from memory in the entity (Bratteli-Robinson vol. 2 for asymptotic abelianness of the
   ideal Fermi gas; Kay-Wald): to be looked up or imported as Facts in the maintainer pass. No reference
   entry was appended.
6. My entity mentions DA's entity in words ("the result filed alongside on window modes") without a
   pinned link; if both are accepted the maintainer may want a \claimref.
