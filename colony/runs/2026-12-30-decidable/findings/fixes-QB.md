# Fixes QB (run 2026-12-30-decidable), from verify/RQ.md section 1 and FIXROUND.md

Entity: synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons
(verdict SOUND WITH FIXES). All four fixes applied in place; no rebuttal.

1. (v)(b), "hold as well exactly when": restated as a necessary condition at every level.
   - formal: the referee's sentence, verbatim in substance ("the occupancies that the conditions on the two
     future horizons require, n_b and n_c, are met exactly when Gamma (n_c - n_b) = 0 ...; this is necessary for
     those conditions, and sufficiency on the whole generators ... is not claimed"). The later "only when" kept.
   - technical: "can hold only if ... (a necessary condition on the occupancies; sufficiency is not claimed)".
   - lay: "ruled out unless the two horizons have the same temperature (whether it is then possible is not shown)".
   - one-liner: "only if" kept, as the referee allows. Title unchanged.
   - proof (v)(b): the equality of occupancies is said to be necessary for the future-horizon conditions, which
     concern the whole generators with the correlations across the edge, not computed; sufficiency not claimed.
   - extraction note: "necessary and not shown to be sufficient" added.
2. (Sc): added "for two horizons, the carrier spaces of the two past horizons are orthogonal in the one-particle
   space"; the proof of (v)(b) now says the two carrier spaces are orthogonal summands "by hypothesis (Sc)".
3. "What changes if branch (1) ... is posed on the outgoing sector": headed "(argued; a reading of the stored
   statements, none recomputed)". Its sentence on (Had-K) with (Stat) now says the sufficient condition is stored
   for N only (clause (v) of the Kruskal theorem) and that the same argument on N' is not carried out here; the
   double-wedge state satisfying both sectors is kept as proved (clause (ii)). I did not prove the N' case.
4. Lay: "a single standard regularity condition covers both, for late times and close to the horizon".

Check: unchanged (the referee's two perturbations already fail it). Bridge notes: none addressed to this entity.
Gates run (the two allowed): runcheck 6 of 6 functions pass; tp.lint 0 errors, 0 warnings.
check4: pending (orchestrator). Mutation test: pending (orchestrator).

Decisions for Leon: unchanged from attack-QB.md, with one addition to Decision 3 (restating branch (1) on the
outgoing sector): the statement that (Had-K) with (Stat) gives the past-horizon condition too is argued, not
stored; if branch (1) is restated with (Had-K) kept as its sufficient condition, that N' case has to be proved
first (the argument of clause (v) of the Kruskal theorem on N').

## Second pass (verify/RQ.md, "Second pass", Edge condition): one fix, applied
- Formal (v)(b): after "two horizons" inserted "whose carrier spaces are orthogonal summands, as in (a)", so the
  orthogonality is a hypothesis of the clause and (Sc) stays "used only in the readings".
- Proof (v)(b): "orthogonal summands of the one-particle space by hypothesis (Sc)" replaced by "orthogonal
  summands as assumed in (b) (for the field, part of (Sc))".
Gates: runcheck 6 of 6 pass; tp.lint 0 errors, 0 warnings. check4: pending (orchestrator).
Decisions for Leon: unchanged.
