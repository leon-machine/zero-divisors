# Fix round, run 2026-12-04-top-problems

Referee reports: verify/RSK.md (SA, SB, KA, KB), verify/RH.md (HA, HB), verify/RT.md (TA, TB). Bridge
report: findings/bridges.md (links L1 to L11, collisions C1 to C9). Read the report for your entities in
full and apply EVERY fix it lists, in place, in store/claims/<id>/. OVERSTATED clauses are restated to the
true weaker statement at every level (formal, technical, lay, one-liner, title). Referee wording given
verbatim is used verbatim unless you rebut it with a computation (rebuttal in your fixes file). Apply the
bridge links addressed to you where they concern your entity text (cross-citations, pins, scope sentences).

Run ONLY `flock /tmp/gate-<your lock>.lock python3 colony/runcheck.py store/claims/<id>/check.py` (A
attackers lock 0, B attackers lock 1). The orchestrator runs lint, check4 and validate centrally after the
round. Never kill processes, no git state changes, no other store files, no spawning. Write
findings/fixes-<your name>.md with "check4: pending (orchestrator)". Reply in a few lines.

## Leon's decisions of 4 December (write your text consistent with them; the maintainer does the changes)
- DT. sheaf.tameness is re-kinded from postulate to definition; its assumes edges become `about`. Scope
  note: neutral centres in; the charged centre (counted in r) and the Kerr ring faces out.
- DP. (P) singularity.p-univalence becomes proved (version 3), scoped to stationary and late-time states,
  from SA's entity, assuming (H_E) (only (H0), (H2) used) and the window reading; a scoped namesake premise
  keeps the four uncovered dependants (de Sitter and pre-ascent cases).
- DK. (KF) is split: free clauses cited as proved (KA, KB); the premise keeps only (K3) and the existence of
  a nilpotent Krein-self-adjoint interacting charge (formal series, commuting with the scattering operator)
  with covariant propagators in loops. The assumes edges of the stored self-adjoint-charge and
  quartet-homotopy results will be repointed to KA's entity, so KB may then pin them: do NOT change pins
  for that now; instead, if your entity currently pins a result that assumes (KF), unpin it and prove the
  lemma inline (bridge L6), or say plainly in the note that the graph shows (KF) in your past cone.
- DQ. (Q) is restated: its state clause marked derived (HB's split entity), its premise content only the
  weight clause (the phase flow at Killing time 2pi/kappa acts as the grading), and the sentence "adopted as
  a consequence of" corrected.

## Owners
- SA: synthesis.univalence-of-killing-stationary-states-of-the-generator-modes
- SB: synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics (bridge L6(b):
  name reading (W) as a hypothesis and drop the pin that carries the slot-module premise into its cone, or
  state the inheritance)
- HA: synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
- HB: synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states,
  synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
- TA: synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class
- TB: synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order (OVERSTATED:
  restate per RT.md, counted in r, add the counter-frame clause (iv')),
  synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces
- KA: synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy
- KB: synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order,
  synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops
