# Report, run 2026-12-03-r-theorem

Request (Leon, 3 December 2026), on Premise (R) (singularity.r-regularity-fixed-locus): "It doesn't need to
be derived via transport, just derived so it is a theorem." Then: "spin up Fable 5.2 agents to tackle this."

Outcome in one paragraph. (R) is now a proved claim (version 5), holding given two new postulates that name
no temperature and no period: (H_E), that the late-time boundary-mode state is boost-stationary,
gauge-invariant quasi-free and regular at the edge, and the window reading of the atom's ladders. Its
displayed relation is unchanged, so its eleven direct dependants were repinned with no proof changed. The
change is one of kind, not of strength: on the exterior half (H_E) is equivalent to the continuum form of (R)
(a Kay-Wald-type characterisation), so a temperature postulate has been replaced by a regularity postulate of
the same strength there. A genuine derivation from data before collapse is proved only for a per-ray model
whose defining transport property fails for every Dirac channel; the field-level double limit is open. All
results are transport-absent: recovery of standard physics, valuable as rigour, not as evidence for the
programme. op.r-premises-external stays reformulated (its success clause asks for a principle of the series).

Method: the standing method. Four attackers (Claude Fable 5.2): CA and CB on collapse holes, DA and DB on the
discretisation and the eternal hole, kill conditions registered in RUN.md and each findings file before
computing; one bridge-hunter (findings/bridges.md); two blind first-pass referees (Fable 5.2, verify/RC.md,
verify/RD.md) with exact recomputation and targeted perturbations; one fix round; one blind second pass on the
two restated entities (verify/R2.md), whose small fixes the authors applied; one maintainer agent for the
change to (R) under Leon's decisions D1 to D3 (maintainer.md); central gates and the store-level repin by the
orchestrator (Claude Opus 5.5).

Verdicts. First pass: CA OVERSTATED (restated), CB SOUND WITH FIXES, DA x2 SOUND WITH FIXES, DB SOUND WITH
FIXES with clause (iv) OVERSTATED (restated). Second pass: CA and DB SOUND WITH FIXES, fixes applied.

## What was established (five run entities, all transport-absent, holds given nothing)

1. synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole (CA). Title now "Collapse
   hole: Hadamard scaling limit at the horizon, and the per-ray late-time state".
   - proved: the null-vacuum scaling limit at a point survives any C^1 reparametrisation with nonzero slope
     (the stored lemma needed C^3 and a bounded remainder); a slope jump is the exact failure.
   - proved, given hypothesis (G) (gauge covariance of the stored scaling-limit theorem): on each late
     ingoing sheet of a collapse hole, for a gauge-invariant quasi-free Hadamard state, the scaling limit at
     the horizon crossing is the I-state at 2 pi / kappa.
   - proved in the per-ray model (T): that limit is the late-time state; a C^1 ray-tracing map suffices,
     for an in-state at any temperature.
   - not proved: the field at late times (a double limit; Fredenhagen and Haag 1990 as prior art, from memory).
2. synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels (CB).
   - proved: (R)'s one-mode relation is even in the unit J and odd under reversal of the radial plane, so its
     orientation datum is the time orientation (with the unit of flow and strip the same).
   - proved: no outgoing mover of a coupled Dirac channel is rigidly transported, so (T) holds for no Dirac
     channel (sphere eigenvalues never zero).
   - proved (algebra), argued (realisation): with transmission T < 1 a mixed mode's occupancy is thermal only
     if the incoming occupancy is; the Hadamard condition leaves the incoming state free.
3. synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state (DA).
   - proved: on window modes of the continuum I-state the ladder wording of (R) holds exactly at effective
     weights inside the windows, jointly on disjoint windows, with flow error at most |t| times window width
     and the variance bound beta^2 Var/(12 sqrt 3) (sharp); one ladder alone fits any period, the content is
     the confinement; converse within flow-invariant gauge-invariant quasi-free states.
4. synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space (DB). Title now "No exact ladder for (R)
   on a mode space of absolutely continuous spectrum".
   - proved, given CAR simplicity (imported): no non-scalar element is multiplied by a phase under the flow,
     so the continuum contains no exact ladder of (R).
   - proved: exact agreement at prescribed weights is fitted to the period (isolated periods); counter-models
     on the whole line, and the weaker half-line statement.
5. synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge (DA). Title now
   "Continuum form of (R) on the eternal hole from boost stationarity and an edge condition".
   - proved (assembly of stored results, plus (HS)): a boost-stationary gauge-invariant quasi-free state
     regular at the edge (four equivalent forms) is the null vacuum, so the I-state at 8 pi M on each half;
     (E0), the Killing flow as the carrier's boost, a named hypothesis.
   - proved, clause (iv), the home of the D3 analysis: on the exterior half the hypothesis is equivalent to
     the continuum form of (R) (trivially, by uniqueness); on the whole generator strictly stronger.

## Maintainer pass (Leon's decisions D1 to D3 of 3-4 December)

- NEW postulate synthesis.premise-window-reading-of-the-atom-ladders (D2).
- NEW postulate synthesis.premise-boundary-state-regular-at-the-edge, (H_E).
- NEW imported Fact synthesis.imported-car-algebra-is-simple-with-trivial-centre (theorem number checked
  against a secondary source; the book not read).
- singularity.r-regularity-fixed-locus 4 -> 5: status proved; derivation from entities 3 and 5; assumes the
  two new postulates; notes replaced; collapse entity as lineage (model result).
- synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet 6 -> 7: two citation edges
  repointed; holds_given went from ten postulates ((R), (N+), (R_Lambda), (C_loc), (IC), (P), C1, C2,
  tameness, J3) to J3 only.
- The eleven direct dependants of (R): pin moved from assumes@4 to uses@5, version + 1, maintainer note; no
  statement or proof changed. Then tp repin (67 edges re-confirmed).
- open_problems.yaml: op.r-premises-external, dated paragraph and the double-limit attack item;
  op.helicity-per-boundary-mode, one sentence that (T) is not J3.

## Decisions for Leon (beyond D1 to D3)

1. (H_E) is a new postulate. It is the hypothesis D1 needed so that (R)'s dependants keep their conclusion.
   Confirm it, knowing that on the exterior it is as strong as (R).
2. Hypothesis (G) in the collapse entity: discharge by restating the stored scaling-limit theorem's clause
   (b) without its gauge condition, or by storing its displacement covariance.
3. Hypothesis (E0) stays named until positive-null-energy-gives-r-premises (iii)(a) is split out premise-free.
4. A gravitational field covering the bifurcation surface may not exist globally in Gauge Theory Gravity
   (Lasenby, Doran and Gull, from memory); the edge condition is worded locally.
5. Ids of three entities no longer match their titles (CA, DB, DA eternal); rename or keep.
6. Pin the new CAR Fact in the no-exact-ladder entity (one sentence there says it is not stored).
7. 41 entities say "Premise (R)" in their text; now loose wording.
8. Next step to make the collapse derivation a real derivation for the field: the double-limit propagation
   estimate between ingoing sheets for the Dirac field (recorded as an attack item).

## Gates
- Five run entities: tp.lint 0 errors 0 warnings; tp.checkone all pass; check4 0 errors (gates/*.log);
  tp.mutants run by each author, no W413.
- All 60 touched entities: tp.checkone pass, apart from the two postulates and the imported Fact (no
  checks by kind) and one proof-only entity (gates/touched-checkone.log).
- Store, layers 1, 2, 3, 5: 0 errors, 3 warnings, identical to the baseline of main at cf977fa
  (baseline-layers1235.log, final-layers1235.log); eleven W221 (missing credit for the new versions) were
  found and fixed before this count.
- Layer 4 over the whole store did not finish on the 2-CPU machine inside 100 minutes; run it once on
  Leon's side or in CI (`python -m tp check --store store --author leon`).
- tp repin (67 edges), tp build (layers 1, 2, 3, 5: 2499 entities, 8737 edges, 0 errors), tp.layout,
  tp.site, tp lock, unit tests (468 run, OK, 1 skipped).
- About 3.9M subagent tokens.
