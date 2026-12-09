# Fixes GB (fix round, run 2026-12-09-three-gaps)

Entity: synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field
Verdict received: SOUND WITH FIXES (verify/RG.md, section E2). No clause changed mathematically; no check logic
changed (label strings only). All fixes applied in place.

Referee fixes
1. Independence scoped: the note's and the Reading's "the stored premises do not imply the clause" replaced by the
   referee's sentence (under (M), (V), tree level, first order; meets (TT) and the pinned first-order results;
   no other premise checked: argued). The note now also says the pure D-term is excluded by the stored D-term
   result, clause (3).
2. Reading: "What would make the clause a theorem ..." replaced by the pole-form, first-order wording with its
   hypotheses ((M), (V), (S), (D), (L)); technical sentence replaced as given.
3. Lay: both sentences replaced as given; (M) now named in the lay text with the referee's sentence.
4. Notation: the massless mixing sum is sigma_0^2 everywhere (entity, proof, check labels and the variable
   sig0sq); c_0 is only the family point. A sentence in the formal says zeta is the D-term level and (M) names
   the model; the note records beta_0 = -beta/6 of the stored model A.
5. Nothing to do (recomputation agreed).

Bridge links
L1. Tree level only, said at every level (one-liner, formal hypotheses and clause (vi), Reading, technical,
    lay, note). The note and Reading cite, by mention and without an edge, the companion one-loop result
    (synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings): the normal
    pair's mean squared mass runs, slope (2 M_W^4 + M_Z^4)/(pi^2 v^2), leading logarithm, so the pair is
    massless at one scale at most.
L2. The phase of alpha alone is broken by the stored family couplings when both are present: the second remedy
    is reworded as a tuning, not a symmetry statement, in the note and the Reading. My decision D2 is withdrawn
    as a symmetry premise; it is superseded by Leon's D1 (the clause on the stored content is "the
    curvature-coupling vector lies in the range of the mass matrix"), which the Reading and decision (2) of the
    note now state.
L3. Cross-cite of the sibling entity
    (synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole), by mention in
    the note: clauses (iv) to (vi) are its case of unit kinetic matrix and diagonal masses, rho = beta_0; kept
    here: (i) to (iii), shells, bound, the model. No clause dropped (orchestrator's say needed). Noted limit:
    with both family couplings the kinetic form is not the unit one and (iv) to (vi) do not cover it.

Not done / for the orchestrator
- Companion entities are mentioned by id in the note and by description in the Reading, not by claimref and
  not pinned (same-run entities; lint not run by me). Convert to claimref at close-out if wanted.
- Version left at 1 (new entity).
- open_problems.yaml untouched; my findings file's proposed record text should be read with Leon's D1.

Gate run: flock /tmp/gate-1.lock python3 colony/runcheck.py .../check.py : 6 of 6 PASS.
check4: pending (orchestrator)
