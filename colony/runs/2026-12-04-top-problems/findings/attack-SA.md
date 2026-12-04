# attack-SA (cluster S, constructive): Premise (P), univalence

Target: singularity.p-univalence@2 (postulate; future cone 190). Status of this file: FINAL.

## Orientation (direct lookups, before computing)
- (P): physical states of the boundary modes are even, omega o alpha = omega. Direct dependants (12) use it as
  omega(v_k) = 0 at single modes (diagonal marginals) and, in singularity.chains-state-class-stability, as the
  class "even states" (cross-mode part too).
- Stored already (not to be redone):
  - synthesis.univalence-from-even-stationary-dynamics@5 (proved): on FINITELY many modes the grading is the
    rotation by pi in every mode plane; Gibbs states of an even generator are even; stationary states of
    H = sum w_k N_k are all even iff no signed sum of an odd number of weights vanishes; counter-states at zero
    weight and at odd resonances. Thermal or finite-resonance-conditioned.
  - synthesis.univalence-even-extension-split@3 (proved): (P) is the choice of the even extension of the state on
    the even subalgebra; single-mode part from (R) read on the whole mode factor; cross-mode part from no
    single-mode condition; counter-models. Uses the imported Wick-Wightman-Wigner rule for "observables are even".
  - singularity.imported-univalence-superselection-rule@2 (imported; WWW).
  - (H_E) (synthesis.premise-boundary-state-regular-at-the-edge@1, postulate) clause (H1) "gauge-invariant
    quasi-free": gauge invariance contains the grading (angle pi), so (H_E) plus the window reading (W1), (W3)
    gives (P) in one line; the store says "jointly KMS, even" in passing. That is (P) from a premise that
    contains it, not a derivation from weaker inputs.
  - wedge-reflection / Kuckert / Guido-Longo entities: R(2 pi) = grading for a net with modular P1CT symmetry;
    they identify the grading with the 2 pi rotation, they do not say states are invariant under it.
- Where the boundary modes live after the 3 December run: the window reading
  (synthesis.premise-window-reading-of-the-atom-ladders@1, postulate): ladders v_k <-> a(f_k) of window modes of
  the continuum mode space CAR(L^2(R, du) (x) K) of the horizon's generators, state = restriction (W3). The
  Killing flow is the boost beta_t(psi(u)) = e^{kappa t/2} psi(e^{kappa t} u) ((H0)).

## Routes
1. (The problem's own: 2 pi rotor.) R(2 pi) acts as -1 on spinor-valued modes, so it IS the grading; any state
   invariant under a one-parameter rotation group through R(2 pi) is even, exactly, on finite windows too.
   Delivers (P) for axisymmetric states. Needs: the rotation action on the transverse labels K with half-integer
   weights (does the store supply it?). Fails as a derivation for general states: "every state is invariant under
   the 2 pi rotation" is (P) under another name (change of kind, not of strength).
2. (From another subject: locality of observables, Haag-Kastler.) If observables at spacelike separation commute
   and the observable net is covariant under a symmetry moving a region to a spacelike separated one, an
   observable's odd part X_o satisfies X_o g(X_o) = 0, hence X_o = 0: observables are even, as a theorem instead of
   the WWW import. With the stored even-extension result, (P) is then a normal form. Needs transverse structure
   (points of the same null generator are not spacelike separated). Fails to say anything about odd expectation
   values as such.
3. (My own: graded asymptotic abelianness of the Killing flow on the generator continuum.) The boost dilates
   the affine parameter, so beta_t(A) has support disjoint from A for |t| large, and odd elements with disjoint
   supports anticommute (CAR). Then for EVERY state and every odd local A the Killing-time average of
   omega(beta_t A) is bounded by 2 ||A|| sqrt(tau/T), tau = ln(b/a)/kappa. Hence every Killing-stationary state
   is even, and every late-time (averaged) limit state is even: (P) from (H0) + (H2) + CAR + window reading
   (W1), (W3), with NO quasi-freeness, gauge invariance, regularity, temperature or period. This is the
   standard theorem that invariant states of an asymptotically abelian graded system are even (Bratteli-Robinson
   vol. 2, Example 5.2.21, FROM MEMORY), proved here directly with an explicit rate.
   Fails: on a finite system (no dispersion), where a sharp counter-family should exist.
4. (Cluster decomposition alone.) Clustering states with anticommuting odd elements: omega(A) omega(tau_x A) -> 0.
   Without invariance this does NOT give omega(A) = 0: a product state non-even at one site clusters perfectly
   (stored clause (v) of the even-extension split: at most one non-even factor). So clustering alone is
   insufficient; invariance (homogeneity or stationarity) is the working input. Recorded as a negative.

## Choice
Route 3 as the main theorem (it is the only one that derives a statement about STATES from non-thermal inputs and
covers the cross-mode part), with its exact scope fixed by a sharp finite counter-family; route 1 and route 2 as
short clauses if they survive scrutiny (route 1 only if the rotation action is in the store or can be named as a
hypothesis).

## Kill conditions (registered before computing)
- S1 (from RUN.md): (P) is needed for a state class with no locality / dispersive structure (one point of E,
  a finite system). Test: on a finite chain of N modes with the shift as symmetry, is there an invariant state
  with a nonzero odd expectation? If yes, the theorem's scope is exactly "continuum carrier", and for finite
  standalone windows (P) is not derivable: say what replaces it.
- K-SA-1: if the anticommutator of an odd local element with its boosted copy does not vanish (or decay) for
  large |t| (for instance because the boost weight breaks the CAR, or supports do not separate), route 3 dies.
- K-SA-2: if the sharp finite bound is not 1/sqrt(N) (i.e. my inequality is not tight), report the true rate.
- K-SA-3: if the theorem is only (H1) of (H_E) restated (needs gauge invariance or quasi-freeness anywhere),
  say so and file nothing.

## Midpoint reading of attack-SB.md
Read after the first draft of the check passed. SB tested route 3 independently (work/SB/scratch_SA.py) and found
no error; its scope items were applied to the entity: (3) elements localised across the edge point u = 0 are reached
by density only, no rate (now said in clause (iii) and the proof); (4) stationarity is under the carrier's boost,
not the atom's phase flow, so the stored finite counter-states are not counterexamples (now said in clause (iv));
(5) non-stationary states are not covered (clause (v)(d), Reading (4)); (6) the rotation by 2 pi is the grading only
for a one-sided action, named as hypothesis (Rot) in clause (vi). SB's constant remark (1, not 2, for self-adjoint
A) agrees with the statement, which gives both. Nothing SB filed overlaps: SB's entity is on the slots.

## Established
Entity filed: store/claims/synthesis.univalence-of-killing-stationary-states-of-the-generator-modes/
(entity.md, proof-main.tex, check.py), status proved, version 1. One entity only.

Gates (all with flock /tmp/gate-0.lock): tp.lint 0 errors 0 warnings; tp.checkone 5 of 5 checks pass; tp.mutants
verdict ok on all five functions (no W413; survivors are loop bounds and signature sizes that do not change a
pinned value); check4.py 0 errors, 0 other findings, check result pass; validate_draft ok: true (after W215 was
fixed by citing the two premises in the proof).

Clause by clause:
- (i) PROVED. Odd elements of the local algebra A(a, b) (support a <= |u| <= b on the generators) anticommute with
  their boosts for |t| >= tau = ln(b/a)/kappa.
- (ii) PROVED. For EVERY state and every odd local A: |mean over [t0, t0 + T] of omega(beta_t A)|^2 <=
  2 ||A||^2 (2 tau T - tau^2)/T^2 <= 4 ||A||^2 tau/T; discrete form 2 ||A||^2/N for N separated translates; half
  the constants for self-adjoint A.
- (iii) PROVED. A state invariant under one boost of nonzero rapidity is even; every state is even in the Killing
  time mean; every late-time limit (point) is even. No quasi-freeness, gauge invariance, regularity, temperature or
  period is used.
- (iv) PROVED GIVEN two named hypotheses: (St) the generators' (or the exterior half's) state is Killing-stationary
  with the Killing flow acting as the boost (clauses (H0), (H2) of (H_E)), or is a late-time limit; (W) clauses
  (W1), (W3) of the window reading. Conclusion: Premise (P) on the atom's ladders, cross-mode part included.
- (v) PROVED (sharpness and scope). rho_N = 2^-N (1 + N^(-1/2) sum mu_n) is a permutation-invariant state, not
  even, with omega(mu_n) = N^(-1/2): the discrete bound is attained for every N; a finite chain does not yield (P);
  a state at one time need not be even.
- (vi) PROVED (the algebra), with (Rot) a named hypothesis: R(2 pi) = -1 is the identity on two-sided-acted
  elements (the atom's ladders) and the grading on one-sided-acted values; rotation-invariant states are then even
  exactly; "all states are invariant under the 2 pi rotation" is (P) restated (change of kind, not strength).
- (vii) PROVED for finite windows: two elements on disjoint modes commute iff one is even; so local covariant
  observables are even, and with the stored even-extension result (P) costs no observable.
- Reading: ARGUED (clustering alone insufficient, by the stored product clause; collapse holes; scope).
- COMPUTED (exact, in the check): rotor (5 + 4B)/3 two-sided factors 1/9, 9 and one-sided factor 3; step-function
  Gram values 8, (80, 24, 0, 0), (296, 48, 0); {X*, X} scalar part 157/6; rho^2 = 2 rho at N = 4, 9; -1/10 on a
  projection at c = 3/5; trace products (157/4)^2, 4, 1/81.

Kill conditions:
- S1 (RUN.md): FIRED IN PART. For a finite system standing alone, and for a state at one time, (P) cannot be
  derived from invariance: exact counter-family rho_N, defect N^(-1/2). What replaces it: (a) the window reading
  places the ladders inside the generators' continuum, where stationary states and time means are even (theorem);
  (b) where that is unavailable, clause (vii) plus the stored even-extension result: (P) is the even extension and
  changes no observable.
- K-SA-1: did not fire (clause (i)). K-SA-2: did not fire, the rate N^(-1/2) is attained. K-SA-3: did not fire;
  but note that under the WHOLE of (H_E), (P) was already a one-line consequence of (H1) (gauge invariance). The
  gain is that (H1) and (H3) are not needed for (P): stationarity alone.

Transport ledger: transport-absent. Literature cited from memory: Bratteli and Robinson vol. 2, Example 5.2.21
(translation-invariant states of the CAR algebra are even); not looked up. No reference entry was appended (BR2
and WWW1952 already exist).

## Unexpected links
1. (S with H.) (P) needs only (H0) + (H2) of (H_E). If cluster H weakens or replaces (H1)/(H3) for collapse holes,
   (P) survives as long as a late-time limit exists: every late-time limit state is even whatever the state.
2. (S with H, (Q).) The sentence of Premise (Q) "the Killing flow at one modular period is the parity
   automorphism" is one of three one-parameter groups through the grading (clause (vi)(c)); on the continuum no
   real Killing time implements the grading (the boost has no point spectrum), so that sentence is a property of
   the array's discretisation, not of the continuum.
3. (From SB.) The atom's unit J = e_2 e_3 is the transverse bivector, so the gauge U(1) of (H1) on the atom side
   has the form of a one-sided transverse rotation, gauge angle pi = turn by 2 pi. Recorded in clause (vi) as
   argued; (W2) (J <-> I_4) does not carry this reading to the continuum.
4. The stored graded asymptotic abelianness (synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space) and
   this result are two consequences of the same fact; that entity could cite this one.

5. (S with H; seen in the working tree at the end, not read in full.) Cluster H's
   synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states obtains evenness as a
   consequence of (H0), (H2) and (H3) together (the state is then the null vacuum). The result here gets evenness
   from (H0), (H2) alone, without (H3); the two are consistent and not duplicates (theirs fixes the state, this one
   fixes only its parity, for a larger class). The maintainer may want each to cite the other.

## Proposed text for the open-problem record
There is no open-problem record for (P) (the label pr.p-univalence on the two earlier results and on this one is
not in store/open_problems.yaml). Proposed new record, or a paragraph for the record the maintainer chooses:

  (4 December.) Univalence is derived for stationary states. On the continuum mode space of a horizon's generators
  odd local elements anticommute with their boosts after the Killing time ln(b/a)/kappa, so for every state the
  Killing-time mean of an odd expectation is at most 2 ||A|| sqrt(tau/T), every state invariant under the Killing
  flow is even, and every late-time limit state is even
  (\claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}; proved, no thermal input,
  no quasi-freeness). With clauses (W1), (W3) of the window reading this is Premise (P) on the atom's ladders,
  given that the generators' state is Killing-stationary (clauses (H0), (H2) of (H$_E$)). The scope is exact: on
  $N$ modes a permutation-invariant state gives each Majorana $N^{-1/2}$, so a finite system standing alone does
  not yield (P), and a state at one time need not be even; there (P) is the even extension, and local covariant
  observables are even by a commutation argument, so it has no observable content. The time mean needs no limit. For holes formed by collapse the late-time limit of modes
  scaled into the crossing is treated in
  \\claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}; combining
  its operator bound with the mean bound here, for every state, is argued and has two unchecked steps (isometry of
  the profile-to-mode map; odd polynomials). Still open: the same statement on the
  cosmological horizon's generators; whether the rotations of the edge act on the labels $K$ from one side (then
  axisymmetric states are even with no dispersion).

## What would make the target premise a theorem (the maintainer's change, exactly)
singularity.p-univalence: version 2 -> 3, status postulate -> proved, with
  derivations:
  - name: stationary-states-of-the-generators
    uses:   [synthesis.univalence-of-killing-stationary-states-of-the-generator-modes@1]
    assumes: [synthesis.premise-boundary-state-regular-at-the-edge@1,
              synthesis.premise-window-reading-of-the-atom-ladders@1]
    proof: clause (iv) of the new entity ((H0), (H2); (W1), (W3))
and the formal statement restated with its scope: "the state of the boundary modes (the late-time, stationary
state of (H_E), read on the atom's ladders by the window reading) is even". The twelve direct dependants repin
@3. Effect on "holds given": (P) is replaced by (H_E) and the window reading, which every dependant that also
rests on (R)@5 already carries; so for those (P) disappears at no cost. Not covered, and to be decided: the three
results that use (P) with (R_Lambda) on the cosmological horizon (synthesis.residue-from-mode-entropy,
synthesis.de-sitter-temperature-mirror-and-status, synthesis.de-sitter-temperature-frozen-point-norm) and the two
that use (P) with (L_E) only (descent-lift.imported-descent-modes-univalence-supplied-class,
singularity.chains-state-class-stability, whose class is "even states" and whose dynamics is even, so evenness at
one time propagates but must be supplied at one time).
Candid note: this is a change of strength relative to (P) as a bare postulate only in the sense that (P) no longer
needs its own premise; relative to (H_E) as a whole nothing is gained in "holds given", since (H1) already implied
(P). The gain is robustness: (P) survives any weakening of (H1)/(H3).

## Decisions for Leon
1. Make (P) a proved claim as above (recommended), or keep it a postulate with a note pointing to the new theorem.
2. If (P) is made a theorem: assume the whole of (H_E), or state a weaker postulate used only here ("the state of
   the exterior generators' modes is invariant under the Killing flow, or is a late-time limit")? Recommendation:
   the weaker postulate is cleaner, but it adds a postulate; assuming (H_E)@1 adds none. I would assume (H_E)@1 and
   say in the statement that only (H0), (H2) are used.
3. Cosmological horizon: (P) with (R_Lambda) needs the same hypotheses on that horizon's generators; none is
   stored. Keep (P) as a premise there (a scoped namesake), or state the analogue of (H_E).
4. Scope of (P)'s statement: restrict "physical states" to stationary and late-time states (what is derived), with
   the even-extension normal form for the rest (recommended), or keep the unrestricted wording as a convention.
5. Hypothesis (Rot) (one-sided action of the edge's rotations on K) and SB's reading of the atom's gauge U(1) as
   the transverse rotation: store as a definition/reading, or leave as named hypotheses (recommended: leave).
6. An open-problem record for (P) does not exist; the id pr.p-univalence used by three entities resolves to
   nothing. Create the record (text above) or drop the field.
7. Literature: Bratteli-Robinson Example 5.2.21 is cited from memory; to be looked up before it is imported or
   quoted with its number.
