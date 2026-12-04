# Report, run 2026-12-04-top-problems

Request (Leon, 4 December 2026): "take a similar approach with the other open problems - not everything
necessarily needs to be proved via the transport principle. Look at the most important open problems and
tackle those with Fable 5.2."

Targets were ranked by future cone, foundation postulates excluded: sheaf.tameness (318), the slot-module
hypothesis's fermionic-slots clause (284, op.hypothesis-s), univalence (P) (186), the edge premise (H_E) (176),
joint quasi-freeness (Q) (143), the Krein form (KF) (82). The two indifference premises and dark-matter P1, P3
were left out (unlikely to yield to standard physics in one run).

Method: eight attackers (Claude Fable 5.2) in four clusters, constructive and adversarial in each, kill
conditions registered before computing; one bridge-hunter (findings/bridges.md: 11 links, 9 collisions); three
blind first-pass referees (verify/RSK.md, RH.md, RT.md) with exact recomputation and 54 targeted
perturbations, all caught; one fix round; one blind second pass on the restated entities (verify/R2.md, its
four wording fixes applied); two maintainer agents with disjoint ownership under Leon's decisions DT, DP, DK,
DQ (maintainer-M1.md, maintainer-M2.md); a cite pass; central gates, repin and build by the orchestrator
(Claude Opus 5.5). All eleven new results are transport-absent: standard physics, there to stop the store
resting on ad hoc premises, not evidence for the programme.

## Outcome per target

- **Tameness: re-kinded from postulate to definition (DT).** It was a definition stored as a postulate; no
  stored result applies a tameness consumer at a degeneration that is not tame. 19 of its 22 direct
  dependants now hold given no postulate beyond the foundation (three keep the indifference premise). New
  instance theorems and failures: the Painleve-Gullstrand class (Schwarzschild, with Lambda of either sign, any
  smooth mass function) is boundary-tame and doubles to a tame wall; a charged centre is second order counted
  in r (first order counted in the dying entry, of the other type); the Kerr ring in its corank-one profile is
  two tame annuli joined at corank-two faces, which are not tame. The definition now states the counting
  convention (the determinant criterion needs entries smooth in the counting function; the Kerr faces show it).
- **(P) univalence: proved (version 3), scoped to stationary and late-time states (DP).** Every state of the
  generators' modes invariant under one boost, and every late-time limit, is even, from the anticommutation of
  dilated copies alone (no quasi-freeness, regularity or temperature); sharp (a finite chain does not give it).
  Holds given (H_E) (only its stationarity clauses used) and the window reading. Three dependants outside
  (H_E)'s scope (de Sitter, a pre-ascent descent lemma) moved to a new scoped postulate,
  synthesis.premise-univalence-outside-the-edge-premise. This is a change of strength for the covered systems.
- **(H_E): version 2.** Its quasi-free clause (H1) is now a conclusion in forms (a), (c) and normality of its
  edge condition (any state, stationary and two-point regular at the edge, is the null vacuum), and stays a
  hypothesis in forms (b), (d). For collapse holes the field-level double limit is now proved per channel: the
  Dirac modes near the horizon are carried between ingoing sheets with a state-independent operator bound
  uniform in Killing time, so (H_E) holds for collapse holes in the scaling limit, for finitely many channels,
  given (Had), (G) (gauge covariance, asserted in the store, not stored as a result), (S), (A). At fixed
  distance the remainder does not decay. (R) moved to version 6 to take its quasi-freeness from the new theorem.
- **(Q): version 4 (DQ).** The state clause is a theorem given (H_E) and the window reading. The weights
  kappa(k + 1/2) are proved NOT to follow: they are one datum, the array's phase flow at Killing time 2pi/kappa
  acting as the grading; kappa(k + 1/2) are the exterior state's relaxation rates, and read as real weights
  they give the filled sea. The premise now carries only that weight clause.
- **(KF): version 4, narrowed (DK).** The free clauses are theorems: given covariance, gauge exactness and the
  photon's energy form, the Gupta-Bleuler form and the ghost pair are forced up to isomorphism and the
  ghost-number-zero cohomology is positive and isometric to the stored photon Fock space, also for finitely
  many colours at order zero. Ghost quanta are unneeded for free fields, odd by nilpotency, and needed at
  second order in one tree channel (under the textbook tree rules, not stored). Positivity is a rank condition,
  kept by formal deformations and lost at rank drops (counter-models), so interacting positivity reduces to
  existence of the charge. The premise keeps only (K3) and the existence of the interacting charge with
  covariant propagators in loops. The self-adjoint-charge and quartet results now rest on the free theorem.
- **Fermionic slots: no change; the spin route is closed (S2 fired).** Slot operators carry no half-integer
  weight in the store's construction or in any realisation where every state is a Weyl component, and
  field-level conditions cannot tell one-doublet from three-doublet slot modules; the slot statistics stay a
  consequence of clause (G) and CPT closure.

## Decisions for Leon (beyond DT, DP, DK, DQ)

1. M2's departures (maintainer-M2.md): (H1) kept as a hypothesis of forms (b) and (d), not (d) only; the
   ascended-marginals lemma lost its (P) edge, and the scrambling result that relied on it gained an edge to
   the scoped premise; the scoped premise covers three kinds of system; residue-from-mode-entropy carries both
   (P)@3 and the scoped premise; titles of (KF), (P), (Q) renamed.
2. Hypothesis (G) (gauge covariance of the scaling-limit theorem) is now a hypothesis of three entities:
   store it as a result.
3. Three (Q) dependants outside (H_E)'s cone use the state clause (s-wave current algebra, bosonic sector,
   bosonisation bridge): give them (H_E) and the window reading, or say they take the clause as assumed.
4. Cleaner form of (Q): make the weight clause its own postulate and (Q) proved.
5. Store the tree rules of scalar matter as a result (Hypothesis (T) of the ghost-quanta entity).
6. "Odd" can leave hypothesis (G) of the free-Krein entity once the ghost-quanta entity is cross-cited.
7. Which function counts the order of a boundary degeneration (stated in the tameness definition; confirm).
8. Literature cited from memory (Bratteli-Robinson vol. 2, Fredenhagen-Haag 1990, Duetsch-Fredenhagen 1999,
   Seeley, Strocchi via the stored Fact): look up or import.
9. Ids that no longer match titles (charged centre, ghost quanta); the pr.* labels with no record (C9).
10. Text in dependants still says "Premise (P)" or "tameness hypothesis"; wording only.

## Gates
- Eleven run entities: lint 0 errors 0 warnings, check4 pass (gates/*.log); mutants by each author.
- All 144 touched entities: checkone pass where checks exist (8 have none by kind or are proof-only).
- Store, layers 1, 2, 3, 5: 0 errors, 4 warnings against the baseline's 3; the extra W503 (a one-liner
  without its hypothesis) was fixed and the build's layer 5 then reported none.
- The postulate-table check of the band-data entity, which reads statuses, was updated again (version 3) for
  the re-kinded definition; no other check reads statuses or the changed premises' ids outside the touched set.
- tp repin, tp build (layers 1, 2, 3, 5: 2511 entities, 8845 edges, 0 errors), layout, site, lock, unit tests
  (468 OK). Layer 4 store-wide is left to CI.
- About 7.0M subagent tokens.
