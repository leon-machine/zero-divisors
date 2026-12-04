# fixes-CA: synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole

Verdict received: OVERSTATED (verify/RC.md, E1). Accepted in full; no rebuttal. Every fix of FIXROUND.md's CA
paragraph applied in place (entity.md, proof-main.tex, check.py). RC's wording used verbatim where given.

runcheck: 6 of 6 check functions pass (flock /tmp/gate-0.lock python3 colony/runcheck.py .../check.py).
check4: pending (orchestrator). tp.lint, tp.mutants, validate_draft: not run (orchestrator).

## What the entity now says (the true weaker statement)
- For the FIELD: scaling limit at the horizon crossing on one late ingoing sheet is the I-state at 2pi/kappa
  for the dilation the symmetry induces on the outgoing-ray labels (iii-a). No late-time statement.
- For the PER-RAY MODEL (T): that is the late-time state (iii-b); content of (R) on the continuum for the
  model. C^1 ray tracing, in-state at any temperature (iv).
- For the field at late times: NOT PROVED (iii-c); double limit, Fredenhagen and Haag (from memory).

## Changes, item by item
1. Title -> "Collapse hole: Hadamard scaling limit at the horizon, and the per-ray late-time state" (85 chars).
   "given J3" removed from title and all levels; J3 removed from lineage; a sentence in the hypotheses says
   J3 is not a hypothesis (bridge B5, Leon's D3).
2. Hypothesis (J3go) replaced by (T), per-ray transport, "a model, not a property of the field", RC's text
   verbatim, including that it holds for no channel of the Dirac field. The sentence "(J3go) is a statement
   about the field, not about the state" deleted. alpha_tau is now the map defined in the model (RC Point 1
   item 5: no automorphism of the field algebra is claimed).
3. New named hypothesis (G) (gauge covariance of the stored scaling-limit theorem's clause (b)), RC's
   recommendation (a); used in (ii), (iii-a), (iii-b). The "argued" parenthetical in the proof of (ii) now
   points to (G). Status stays proved: no argued step is left inside a proved clause.
4. Clause (iii) split into (iii-a), (iii-b), (iii-c), RC's wording. The Fredenhagen-Haag backscatter
   sentence is now at the formal level in (iii-c).
5. Bridge B2 added to (iii-b), formal and proof: window-type modes (compact Mellin support) are not in
   A_ext; reached through the weak scaling limit of (ii) or the unique flow-invariant extension; convergence
   weak, never in norm; the e^{-kappa tau} rate does not transfer.
6. Clause (iv): "the conclusion of (iii-b) holds".
7. Clause (ii) last sentence: projection E_J written in, as in Definition (SL).
8. Clause (i): "sharp" replaced by "cannot be weakened to continuity with one-sided slopes" plus the gap
   (differentiable with xi' discontinuous: neither covered nor excluded); |xi'|^(1/2) for xi' < 0.
9. "What is not claimed (2)" -> pointer to (T) and (iii-c). (1) reworded for (iii-a)/(iii-b).
10. One-liner and the two lay sentences: RC's replacements verbatim. Technical: RC's two replacements, and
    the level rewritten around the field / model split.
11. Extraction note: headline is now RC's "true position"; overlap with the stored ingoing-sheet result and
    the stored scaling-limit theorem stated (RC Point 5); C-id recorded as fired in the sense that (T) holds
    for no Dirac channel; the remark that holds_given is empty although (iii-b) is a model statement.
    Decisions: (1) (T) as a modelling premise of its own; (2) (G): restate HS(b) without the gauge condition
    or store its displacement covariance; (7) renaming the id.
12. check.py: sixth check renamed check_schwarzian_of_the_kruskal_parameter_at_the_crossing_is_finite and
    now computes the derivatives from the series of -z e^z (checked_by ref updated); docstring says the sign
    of beta is not tested by the check and rests on the cited theorem.

## Not changed
- Clauses (i), (ii), (iv) content; the ten pins; the other five checks. Entity id (maintainer's call).

## Decisions for Leon (updated)
1. (T): store as a modelling premise of its own (D3 holds it as a named hypothesis here).
2. (G): discharge by restating or extending the stored scaling-limit theorem. Until then (ii) and both
   (iii-a), (iii-b) are conditional on it.
3. (R) by the collapse derivation (D1) is a theorem for the per-ray model only; for the field the late-time
   statement is open (iii-c). The restated (R) should carry (Had), (G), (T) as named hypotheses.
4. Repin of the stored ingoing-sheet result; after it this entity reduces to (i), (ii), (iv) plus a one-line
   corollary.
5. Rename the id.

## Second pass (verify/R2.md, entity 1: SOUND WITH FIXES)
Applied verbatim, text only (entity.md): fix 1, the one-liner parenthesis now names hypothesis (G) as assumed
and not proved; fix 2, (iii-b) opens "In the per-ray model (T), let the state of the outgoing carrier ... in the
class that (ii) proves", with the sentence that beyond (iii-a) it adds only the model's reading of epsilon as
e^{-kappa tau}, and the three matching edits (two in technical, one in the extraction note); fix 3,
"(argued, not proved here)" appended to the last clause of (T) in the formal level. Fix 4 (optional lay
tightening) not applied: not in the coordinator's list. runcheck once under /tmp/gate-0.lock: 6 of 6 pass.
check4: pending (orchestrator).
