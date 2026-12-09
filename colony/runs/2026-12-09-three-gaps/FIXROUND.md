# Fix round, run 2026-12-09-three-gaps

Referee reports: verify/RG.md, verify/RS.md, verify/RE.md. Bridge report: findings/bridges.md. Leon's decisions:
DECISIONS.md (D1 to D3).
Read the report covering your entities in full and apply EVERY fix it lists, in place, in store/claims/<id>/.
OVERSTATED items are restated to the true weaker statement at every level (formal, technical, lay, one-liner,
title). Referee wording given verbatim is used verbatim unless you rebut it with a computation (rebuttal in your
fixes file). Also act on the bridge links addressed to you in findings/bridges.md (cite, repin or reword; no new
entities). Where two entities of this run overlap, cross-cite them (by mention, no pin unless a check uses it).

Run ONLY `flock /tmp/gate-<lock>.lock python3 colony/runcheck.py store/claims/<id>/check.py` (A attackers lock 0, B
lock 1). The orchestrator runs lint, checkone, check4 and mutants centrally. No git changes, no store files except
your own new folders (and references.yaml appends), no spawning, no killing processes. Write findings/fixes-<name>.md
ending "check4: pending (orchestrator)". Reply in at most 10 lines.

## Owners
- GA: verify/RG.md section E1 (model C sentence in (viii); define (M), named (Ms); labels at one-liner, technical,
  lay: "argued", (Inv), "listed maps only"; the (vi) point vs the stored family point). Cross-cite GB's entity.
- GB: verify/RG.md section E2 ("does not imply" scoped to the premises checked; the pure D-term excluded by a stored
  result: say so; the "what would make the clause a theorem" sentence with its hypotheses and first-order pole-form
  scope; lay names (M); notation clashes c0, zeta). Bridge links 1, 2: the normal pair gets a one-loop mass from
  EB's R (cite EB's entity by mention), so the counter-model is tree level only: say so at every level.
- SA: verify/RS.md, both of your entities (F1: "needs" -> "suffices", with the counter-model sentence; F2 unitary
  evolution; F3 and G2 convention notes; G1 name the weight sqrt2 - 1 state).
- SB: verify/RS.md section on your entity: OVERSTATED; restate at every level: only "sharp on an atom = pure on that
  algebra" is proved; drop the identification with (U) (say it is a reading for the maintainer); name (Q),
  quasi-freeness and the modes used (H2, with the straddling case: first resonance at two modes); fix the false lay
  sentence (H3); unpin the new-rung theorem and compute inline or name its premises as hypotheses (H4); pin the Fock
  module theorem where the checks use it (H5); remove the clauses that duplicate SA's entity and cite it instead
  (H6). Bridge links 7, 8, 9.
- EA, EB: after verify/RE.md lands (the orchestrator will tell you).
