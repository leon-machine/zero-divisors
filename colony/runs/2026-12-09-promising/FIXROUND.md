# Fix round, run 2026-12-09-promising

Referee reports: verify/RH.md, verify/RU.md, verify/RW.md, verify/RK.md. Bridge report: findings/bridges.md.
Leon's decisions: DECISIONS.md (read it: D1 to D4 change what some of you draft).
Read the report covering your entities in full and apply EVERY fix it lists, in place: in store/claims/<id>/
for your new entities, in work/<your-name>/patches/<id>/ for drafted corrections of existing entities.
OVERSTATED items, and clauses a referee says hold only on a narrower scope, are restated to the true weaker
statement at every level (formal, technical, lay, one-liner, title). Referee wording given verbatim is used
verbatim unless you rebut it with a computation (rebuttal in your fixes file). Also act on the bridge links
addressed to you in findings/bridges.md (cite, repin or reword; no new entities).

Run ONLY `flock /tmp/gate-<lock>.lock python3 colony/runcheck.py <folder>/check.py` (A attackers lock 0, B
lock 1); for a patch whose check.py changed, run it against a scratch copy of the store as before. The
orchestrator runs lint, checkone, check4 and mutants centrally. No git changes, no store files except your own
new folders (and references.yaml appends), no spawning, no killing processes. Write findings/fixes-<name>.md
ending "check4: pending (orchestrator)". Reply in at most 10 lines.

Pins: do not repin your new entities to the versions the audit patches will create; the maintainer repins at
close. Where a referee asks you to pin a new entity of this run (for example two-units@1), pin it and call
premise() for it in the check function that uses it.

## Owners and the main items
- HA: double-wedge entity (RH 1): the uniqueness "iff" in (iv) and the existence in (vi) hold only inside the
  stated family; restate at every level, or prove uniqueness over the full family of cross blocks s Y W (Y
  unitary commuting with h_+ and I) if you can, with an exact check; the sign is relative to the lift
  sigma = e_rho e_t; replace "carrier unit I_4 is I carried by the trace" and pin two-units@1 for clause (iv);
  heading of (v) to "carrier clauses". HHI scalar import (RH 3): add "quasi-free".
  Also, by D1, draft (H_E) version 4 as ONE patch at work/HA/patches/synthesis.premise-boundary-state-regular-
  at-the-edge/: eternal branch = (Stat) and a bounded remainder at the edge, (Had-K) a sufficient condition,
  realised by the double-wedge state, (HHI-D) named as the open residue; fold in UB's unit parenthesis from
  work/UB/patches/synthesis.premise-boundary-state-regular-at-the-edge/ with RU's corrected wording (the two units
  give different gauge-invariant classes at every mass, not "only at m0 = 0"); keep the collapse branch unchanged.
  It is a postulate: no check.
- HB: de Sitter entity (RH 2): unit sentence to right I sigma_3 for m > 0, drop the tautological check line and
  the two unused premise() calls (or use them), optional title rescope. By D4, draft the patch of
  synthesis.premise-univalence-outside-the-edge-premise at work/HB/patches/<id>/: clause (a) reworded to the de
  Sitter residue (W_Lambda) plus flow invariance or a time mean; clause (b) unchanged; no new postulate.
- UA: two-units entity (RU): the sign fix in (iii) (w = (1+gamma_0) q, or state the sign; fix the check comment);
  patches bulk-hadamard, dirac-causal-propagator, hadamard-scaling-limit-premise (W405: add premise("...two-
  units...") where the pin is used, and the (1 - e_0) sign in bulk-hadamard); imported-dimock (typo, boilerplate).
  By D3 and RU: add a patch for synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
  (kind (a): clause (iv) carrier gauge-invariance, fixed as r-on-the-eternal-hole is), and one-sentence patches
  (version + 1, amendments kind restatement) for the (c) rows in your half.
- UB: patches haefner-nicolas (evidence: cite the two-units check, apostrophes, `by:` format), colour-angle
  (cosmetic), instantaneous-vacuum (sign of B_k), r-on-the-eternal-hole (RU wording: classes differ at every
  mass; drop "which the mass does"); your (H_E) draft is superseded by HA's merged version 4 (leave it, mark
  it superseded in your fixes file); one-sentence patches for the (c) row in your half; fix the table count
  (244 rows) and the copied reason on one-loop-vacuum-polarisation.
- WA: residue entity (RW 1): lay sentence "among power-law geometries". Killing-bounded entity (RW 2): reword
  clause (iii), technical and lay per RW.md (the charged centre is tame only after the collar is re-smoothed in
  l^2, a decision, not sheaf.tameness v2 as stored); by D2 the entity defines a separate named wall class (name
  it) and says the class lies beyond the inner horizon for q < M^2; nothing implies a change to sheaf.tameness.
  Bridge: the k.Sch(k) = 0 radial-null remark may go in the proof as argued, with both stored ids cited.
- WB: rung-count entity (RW 3): name the spin-class condition (L2) on the L^5(4) lower bound and "given Stolz"
  on the six of L^7(4) at every level including the title or one-liner; pin two-rungs@3 (with premise()) or
  use RW's direct argument for s(L) = 4; cross-cite the order-four structure entity per the bridge.
- KA, KB: after verify/RK.md lands (the orchestrator will tell you). By D4, KB also drafts (KF) version 6 at
  work/KB/patches/synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields/: "chiral couplings"
  and "the two doublets" merged into one item, colour marked as covered by the Hurth import, the adiabatic-limit
  clause dropped; postulate, no check.
