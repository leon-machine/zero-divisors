# Fix round, run 2026-12-03-r-theorem

Referee reports: verify/RC.md (collapse entities) and verify/RD.md (discretisation and eternal entities).
Bridge report: findings/bridges.md. Read the report for your entities in full and apply EVERY fix it lists,
in place, in store/claims/<id>/. OVERSTATED clauses are restated to the true weaker statement at every level
(formal, technical, lay, one-liner, title). Numbers never appear above the proof text unless pinned in the
check. Corrected wording that a referee gives verbatim is used verbatim unless you rebut it with a
computation (write the rebuttal in your fixes file).

Run ONLY `flock /tmp/gate-<your lock>.lock python3 colony/runcheck.py store/claims/<id>/check.py`. Do not run
check4.py, validate_draft, tp.lint, tp.mutants or tp check: the orchestrator runs them centrally after the
round and returns failures. Never kill processes, no git state changes, no other store files, no spawning.
Write findings/fixes-<your name>.md with "check4: pending (orchestrator)".

## Leon's decisions of 3-4 December (apply them in your wording)
- D1. (R) is to become proved if the referees pass it, with two derivations (collapse, eternal), hypotheses
  named. The maintainer will do the change to (R) itself; you do not edit (R).
- D2. The reading "the radial atom's ladders are window ladders of the generators' continuum, with
  effective weights" is adopted as a named reading (no state, no period). The maintainer will store it.
  You may refer to it in words as "the window reading of the atom's ladders"; do not pin it.
- D3. (J3go) is held as a named hypothesis of the collapse theorem, not as a clause of J3. Per referee C it
  is to be renamed (T) per-ray transport, "a model, not a property of the field".

## Per entity
- CA, synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole: OVERSTATED. Apply RC.md
  "Exact wording for E1" (title, hypothesis (T), split of (iii) into (iii-a) field scaling limit, (iii-b)
  per-ray model late-time I-state, (iii-c) field at late times not proved). For the gauge step in (ii),
  name it as hypothesis (G) (RC's recommendation) and list it as a decision. Drop "given J3" everywhere.
  Bridge B2: state that window modes are reached through the weak scaling limit / the unique flow-invariant
  extension, convergence weak not in norm, and that the e^{-kappa tau} rate does not transfer.
- CB, synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels: SOUND WITH
  FIXES. Apply RC.md Point 4 fixes 1-5, cite the stored results RC lists under duplicates (clause (vi) of
  synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom; singularity.rate-rigidity-temperature-
  not-algebra-intrinsic (2)), and add RC's closing argument for the Phi_+ matching as an argued remark.
- DA, synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state: SOUND WITH FIXES (RD.md E1
  fixes 1-4). DA, synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge:
  SOUND WITH FIXES (RD.md E3 fixes 1-6). E3 becomes the home of the D3 analysis: take over DB's (v)(a),(b)
  (coordinate with DB by reading their fixes file; DB removes them from E2), reheaded "What is and is not
  equivalent". Bridge B4: acknowledge the stored twist-integral result as the second dictionary.
- DB, synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space: SOUND WITH FIXES, clause (iv)
  OVERSTATED (RD.md E2 fixes 1-7 and the (iv) restatement). Move (v)(a),(b) to DA's E3 (write the text into
  your fixes file for DA to paste, then delete it from E2 and cite E3 (iv)); keep (v)(c).
