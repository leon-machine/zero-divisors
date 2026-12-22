# Run 2026-12-22-helicity-three-halves: report

Problems served: op.einstein-from-the-field-theory, op.gravitational-field-at-null-momentum,
op.reversal-pair-shared-connection.
Request (Leon, 22 December 2026): read the graph's open problems for fresh angles of attack before committing to one;
then "Go ahead" on one angle and two closures. Method: registration committed before the attack round (40779ca), with
the chat pre-tests disclosed in it; one attacker, the orchestrator (Claude Opus 5.6); two blind referees in parallel;
one fix round; gates rerun centrally. No existing entity, premise or convention is changed; three open-problem records
are, by the decisions at the end.

The referees ran on Claude Opus 5.6. Opus 5.5 was asked for; the session's only Opus choice starts 5.6. So the
referees are the same model as the attacker, in separate contexts, and share its blind spots.

## Verdict

1. The main angle does not deliver what it was opened for. A field of helicity three halves on the frozen-point
   connection keeps its gauge freedom exactly where Einstein's vacuum equation holds, with the constant 6 rho. With
   matter the freedom fails, and the companion field that restores it restores it on every gravitational field. No
   premise is saved. The vacuum half is a textbook fact in the store's notation.
2. One mass moved alone: settled for masses at rest at first order. The rearrangements with a finite dressing are
   exactly those that keep total mass and centre of mass. One mass moved alone needs a string to infinity, which can be
   one lattice path. The stored obstruction stands.
3. The mirror's sign: the two stored readings of the shared connection differ by the sign of every vector of the six
   dimensions, and neither brings in a sign. Given positive energy in its own frame and equal G, the mirror sources
   the shared field as this tower's matter does.

## Kill conditions (registered in RUN.md)

| | outcome | what decides it | label |
|---|---|---|---|
| K1a vacuum clause fails | not fired | exact identity on every torsion-free field | proved |
| K1b source put in by hand | FIRED | with a compensator every torsion-free field is admitted | proved |
| K1c curvature terms survive | FIRED | models A to D are all admitted; C and D fall only under a further hypothesis (below) | argued |
| K1d nothing beyond a textbook | FIRED for clauses (i) to (iv), (vi) | A_rho on spinors is the standard (anti-)de Sitter derivative; clause (v) uses the transport's connection and is negative | referee |
| K1e no fewer hypotheses | FIRED | with matter the count is not smaller | argued |
| K1f contradicts a stored count | not fired | if populated, one further species and a compensator; if a test field, nothing | argued |
| K2a line dressing fails | not fired | commutes with every constraint; curvature within one site | proved |
| K2b only a restatement | not fired | the converse, the ray and the paths are new to the store | referee |
| K3a the readings differ in sign | not fired | no sign from either; the plus rests on named inputs | proved, for the listed matter |
| K3b radiation and matter differ | not fired | the stress form enters whole | proved, for the listed matter |

## What was wrong on the way
- In chat I expected angle 1 to exclude the stored models B, C and D. It excludes none of them by itself.
- In chat, and in the version sent to the referees, I said that a lone mass is no worse off than a charge. It is worse
  off: a charge that is moved has a finite string.
- The referee found one wrong sign in the proof of the mirror result; the conclusion did not depend on it.

## Entities (all new, all proved, none resting on a stored postulate as a premise)
1. `synthesis.helicity-three-halves-gauge-freedom-on-the-frozen-point-connection-is-the-vacuum-field-equation`
   SOUND WITH FIXES, applied. Transport-absent, with one negative comparison: the transport's own connection sees the
   Cotton term only, so it passes every Robertson-Walker field with any matter.
2. `synthesis.which-displacements-of-masses-have-a-local-dressing-and-one-mass-dressed-on-a-ray`
   SOUND WITH FIXES, applied. Masses at rest, first order, lattice.
3. `synthesis.mirror-stress-sources-the-shared-connection-with-this-towers-sign-in-both-readings`
   SOUND WITH FIXES, applied. Fluid, massive scalar, Maxwell, vacuum term. Dirac matter expected and not computed.

What was applied, and what no referee saw afterwards: findings/fixes.md.

## Decisions for Leon (none applied)
1. Accept the three entities, some, or none. Recommendation: all three; the first as a negative that stops the route
   being tried again.
2. op.einstein-from-the-field-theory, add to "known": "(22 December 2026.) A field of helicity three halves on the
   frozen-point connection keeps its gauge freedom exactly where the vacuum equation holds, with constant 6 rho
   (proved). With matter a compensator restores the freedom on every torsion-free field, so neither (Q') nor (C') is
   obtained. If the compensator multiplies nothing where there is no matter, models C and D are excluded; (C') is not
   obtained and the count of hypotheses is not smaller. Status unchanged." Recommendation: add.
3. op.gravitational-field-at-null-momentum, add: "One mass moved alone: finite dressings are exactly those of
   rearrangements that keep mass and centre; one mass is dressed near one path to infinity, with infinite energy. The
   obstruction stands." Recommendation: add; status unchanged.
4. op.reversal-pair-shared-connection: status. Recommendation: partial. The sign, the weight and the choice of reading
   are answered for the listed matter. Open: the time orientation and clause (P1b); the rate for gauge fields through
   the trace anomaly; Dirac matter.
5. Whether to name the hypothesis in item 2 (no compensator where there is no matter). Recommendation: no; it saves
   nothing on the count.
6. The two angles left for later: maps between spheres for the rung counts, and the mass label of the crossed product.
   The search for an explicit map in the first was inconclusive (its control found none either).

## Gates
Each entity: runcheck 6 of 6, 6 of 6, 5 of 5; tp.lint 0 errors, 0 warnings; tp.mutants exit 0 with no function flagged
weak; check4 0 errors, 0 other findings (gates/final-E1.log to final-E3.log). Store, layers 1 to 3: 0 errors, 0 warnings,
as in the baseline. Build (layers 1, 2, 3, 5): 2582 entities, 9432 edges, 0 errors. Layout, site and lock rebuilt. Unit
tests: 468 run, OK (1 skipped). Layer 4 on the whole store is left to CI.

## Notes for later runs
- Exporting TP_LEGACY_DIR makes one unit test fail (test_legacy_pass_fail_and_untagged): it points the test's fixtures
  at the wrong folder. Unset it before the tests.
- `tp build` without `--layers` reruns layer 4 on the whole store in a fresh clone. Use `--layers 1,2,3,5`.

## Ledger
3 problems, 3 proposals, 3 survived review (SOUND WITH FIXES), 0 overstated or wrong. Outcomes: negative, proved-partial,
proved-partial. Tokens: 201,080 for referee R1; the count of R2 was not kept, and ledger.jsonl holds 0 for its two rows.

## Leon's decisions of 22 December 2026 (taken after the report; applied in the same pull request)
1. The three entities enter.
2. op.einstein-from-the-field-theory and op.gravitational-field-at-null-momentum: a dated paragraph in "known" and the
   entity in each list. Status unchanged.
3. op.reversal-pair-shared-connection: open to partial, with a dated paragraph, the entity in its list and the source
   line. Left open there: the time orientation with clause (P1b), gauge fields through the trace anomaly, Dirac matter.

Items 5 and 6 of the list above were not put to him: the hypothesis of item 5 stays unnamed and the two angles of item 6
stay unregistered. No status of an existing entity changed; no postulate, import or assumes edge added. The gates were
rerun after the decisions: store layers 1 to 3, build, layout, site, lock and unit tests.
