# Fixes GA (fix round), entity synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole

Verdict received: SOUND WITH FIXES (verify/RG.md, E1). Every fix applied in place; no rebuttal. Files touched:
entity.md, proof-main.tex, check.py of my own folder only.

1. (viii), model C sentence: replaced by the referee's text (the pole reading excludes A only; the gauge-law
   reading excludes none of the four, by (i); C has no state at null momentum and is excluded by (L) in its
   fourth-order form or by the content having no scalar without a kinetic term; B fails (S); D second order).
   Technical and lay sentences replaced as given. Proof (viii) gains the matching two sentences.
2. (M) renamed (Ms) throughout (entity, proof) and defined in the hypotheses paragraph, with (Inv) defined beside it.
3. One-liner: the (vii) conclusion now carries "argued" and "(Inv)" and "exactly when".
4. Listed-maps scope at technical, lay and Reading levels, as worded by the referee; (ii) now says the kinds of
   field are themselves a list and that higher-rank fields are not treated.
5. (vi) instance: the charge-preserving point is named (alpha = (3,0), beta = (2,0), not the stored family
   point); the stored family point alpha = 0, beta = (-2, 0) is added to the check (orbit dimension 3; with V a
   function of I1, I2 the range of mu has rank 1 and neither part of alpha^T beta has its gradient in it), and
   the statement says so. Twelve new pinned results in check.py; the label updated.
6. (vii) and its proof: the step "with z the identity" for the absorbed directions in the presence of the gauge
   vectors is stated.
7. Status (proved, with argued clause (vii) in the formal list): left as filed, the one-liner fixed as in 3;
   recorded in the note as a decision for the maintainer.
Bridge links. L3: the note cross-cites GB's entity by id as the instance (unit kinetic matrix, diagonal masses;
its null coefficient is rho here, both -1/6 of the stored beta); no edge, no pin. L1: the Reading says (Ms)
fails only at tree level for the normal pair (a flat direction, not a symmetry direction) and that a one-loop
result filed the same day gives it a mass off one tuned scale (by mention, not a premise). L2: one sentence,
clauses (iv), (v) cover a non-unit kinetic matrix. Not done: citing the stored 2.5 TeV bound on the second
doublet in (vii) (L1's suggestion): I did not read that entity, so I did not pin it; for the maintainer.
Decision D1 (Leon): consistent with the entity as fixed; record text is in findings/attack-GA.md.

Gate run (only this one): flock /tmp/gate-0.lock python3 colony/runcheck.py .../check.py: 6 of 6 PASS.
check4: pending (orchestrator)
Addendum (Leon's decision, 9 December): the argued clause (vii) on the stored content moved from the formal list into the Reading (labelled argued, with (Inv) and (Ms) kept as its conditions); the four-models clause renumbered (viii) -> (vii); note, technical, lay and proof adjusted; check.py unchanged; runcheck 6 of 6 PASS. check4: pending (orchestrator)
