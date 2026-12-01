# Fix round, run 2026-11-30-einstein-routes

Read colony/BRIEF.md (role: fixer) and your referee's report: verify/R1.md for PA and XB, verify/R2.md for FA
and LA (your entity's section, and the cross-entity points). Apply every fix in place in your own entity folder
under store/claims/<id>/. Where a clause is OVERSTATED, restate it to the referee's weaker statement on every
level (formal, technical, lay, one-liner, title if needed); numbers never appear above the proof text unless
the formal level states them. Rebut a fix only with a computation, written in your fixes file. Name prior art
the referee identifies, and mark as from memory anything not read. Keep `review: draft`. Add an amendments
entry only if the entity was already stored (it was not; these are new entities, so just edit).

Where two entities overlap (the referee says which clause belongs where), the clause stays in the entity the
referee names and the other entity cites it by claimref (do not pin a sibling as a premise unless the proof
needs it).

Gates for fixers: run ONLY `flock /tmp/gate-<your lock>.lock python3 colony/runcheck.py store/claims/<id>/check.py`
and `flock /tmp/gate-<your lock>.lock python -m tp.lint <id> --store store` (PA, FA lock 0; LA, XB lock 1).
Do not run check4.py, validate_draft, tp.mutants or the full-store check: the orchestrator runs them centrally
afterwards and returns failures. Write colony/runs/2026-11-30-einstein-routes/findings/fixes-<your-name>.md:
each fix, done or rebutted (with the computation), and "check4: pending (orchestrator)".
