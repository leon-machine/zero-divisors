# Fixes, PA: synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free

Referee: verify/R1.md, entity E1, verdict SOUND WITH FIXES. All seven fixes applied in place (entity.md at every
level they touch and in the extraction note, proof-main.tex, check.py). Nothing rebutted. Status stays proved;
`review: draft` kept. Gates run by the fixer: runcheck 6 of 6 check functions pass; tp.lint 0 errors
0 warnings. check4: pending (orchestrator). mutants: pending (orchestrator).

| # | Referee point | What changed |
|---|---|---|
| E1-1 | Hidden input: the field's own generator in (iv) comes from the closure theorem, derived under (CON) | New named hypothesis (Phi) in the formal hypothesis list (the forced terms R, K, U, V divided by -g, with the four cubic terms unknown; "the store obtains these only from the closure theorem under (CON), (LOC2), (FC)"). Clauses (iv) and (v) are headed "given (Phi)"; (iv) ends "Without (Phi) what is derived is (ii)". Reading: the count sentence replaced by the referee's wording (exchange for (R), (ONE), (PI) and (Phi); counting (Phi) the count rises by one); the circularity paragraph now says (CON) is used indirectly through the form of the field's generator. One-liner, technical and lay carry the input and the raised count. Extraction note updated and credits the reviewer. |
| E1-2 | The energy constraint is argued | Reading: "The energy half is argued, not proved here ... if (PI) is to hold on the evolved data". Technical and lay say argued. Proof (v) ends with the same statement. |
| E1-3 | Clause (vi) is not a counter-model to (iv) | Added to (vi): (R), (ONE), (PI) and the conclusion of (iv) hold with phi among the matter; what fails is the source clause for h - c phi id, the field ordinary matter responds to; "h is the field ordinary matter responds to" is a further hypothesis. Final sentence reworded as asked. Proof (vi) has a paragraph "What the model shows". Technical and one-liner follow. |
| E1-4 | Label of the model A identification | The sentence is marked argued (from bodies at rest and a null source; the check pins only the static ratio) and cites clause (iv) of synthesis.first-order-field-with-one-scalar-mixing-in-two-frames for the identification at every momentum and for the statement in both frames. The clause heading reads "proved, except the sentence marked argued". Cited by claimref in the text only, not pinned as a premise. |
| E1-5 | Provenance of (R) | (R) now reads: the canonical form of the stored response; shown for the scalar in clause (vii) of the closure theorem; for Maxwell the canonical coupling in the space metric, argued there. |
| E1-6 | The tr pi coupling is computed in the sibling entity | Reading cites its clause (vi) (the cross entry of the velocities) and says the frame statement belongs to that result, of which the last sentence of (vi) here is one instance. |
| E1-7 | (iv) fixes the pointwise form of U | Checked on my own engine before adopting: with U in its first-derivative form (-1/4, -1/2, 1, -1/2, 1/4 on the five first-derivative terms, zero on the five h dd h terms) the bilinear form at unit lapse is unchanged on all 36 pairs of components and the mismatch system has no solution. Agreed. Stated in (iv), in the proof, and in a new check function (the potential tests were split off from the first mismatch check, which lint reported as slower than 3 s): `check_mismatch_identity_tests_each_coefficient_and_the_pointwise_form_of_the_potential`, added to checked_by. |

Also taken from the referee's point 1c: the Reading now says that reading (ONE) at unit lapse as (U) carried to
the whole field is argued, that without (PI) (ONE) at all lapses only defines the flows, and that the proved
content is (v).

Overlap (referee's point 3): this entity keeps only what is specific to path independence (the trace coupling
leaves the structure function and the mismatch on pi unchanged; the static and null ratios as a check). The
classification, both frames, the exchange at every momentum and the model identifications are the sibling's.

Effect on the earlier summary (attack-PA.md): "the count does not fall" becomes "the count rises by one when
(Phi) is counted"; "(CON) derived" becomes "(CON)'s momentum half derived given (Phi), its energy half argued;
without (Phi) only: the matter's whole momentum density equals a local expression in the field".

Decision for Leon added: whether (Phi) is named as a hypothesis with the count stated as rising by one (the
referee's decision 1); it is so named in the entity as fixed.

## Second pass (verify/R3.md, E1: ACCEPT WITH SMALL FIXES)
Edits 1 to 9 applied as written. Gates: runcheck 6 of 6 pass; tp.lint 0 errors 0 warnings. check4 and
mutants: pending (orchestrator).
- 1, 2 (overstated sentence on the pointwise form of U): formal (iv) and proof (iv) now say the identity is
  not blind to divergences and does not fix U at each point. Verified on my own engine before stating it as
  computed: the three divergence changes of U listed in the review are absorbed by changes of y of
  (0, 0, 0, 1/4), (0, 1, -1, 1/4) and (2, 0, -2, 1/2) per unit, and U + (1/2)(tau Lap tau + d tau d tau) gives
  y_4 = -1/8. This family is not in check.py (the check still pins the first-derivative form as detected).
- 3: extraction note reworded; the reference to a reviewer is removed.
- 4: check message changed; the function is renamed
  `check_mismatch_identity_tests_each_coefficient_of_the_potential_and_detects_a_divergence` and checked_by
  updated.
- 5, 6: the count sentence and the "imply one another" sentence in the Reading.
- 7: lay level, second caution.
- 8: s h - c phi id in formal (vi), the Reading and proof (vi).
- 9: title is now "Path independence with one generator: the momentum constraint and what it leaves free"; the
  id is unchanged.
