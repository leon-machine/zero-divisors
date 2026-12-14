# Fix round, run 2026-12-14-daily

The blind referee's report is colony/runs/2026-12-14-daily/verify/R1.md. All four entities: SOUND WITH FIXES.
Read the sections on your entities in full and apply every fix in place in store/claims/<id>/ (entity.md at
every level it touches, proof-main.tex, check.py, coverage.yaml). Rebut a fix only with a computation.

Role "fixer" of colony/BRIEF.md applies: run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`
(wrapped in your gate lock). Never check4.py, validate_draft, tp.mutants or tp check: the orchestrator reruns
lint, checkone, mutants and check4 centrally after the round and returns failures. A full store check is
running on the machine: keep computations short, kill nothing.

The entities stay at version 1 (they are new in this pull request): no `amendments` entry, no extra credit
entry. Keep every hypothesis named; keep every verdict ("reduced, not derived", "a relocation of (P)") at
every level. House style as in RUN.md. No agent, run or method names in store text: in particular the words
"kill condition" and the labels K1.1 to K3.4 do not appear in entity.md, proof-main.tex, check.py or
coverage.yaml (say "a test registered before the computation" if the fact matters, or drop it).

## Orchestrator's rulings on the referee's options
E1 (synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form), fixer A.
- Fix 2: move the five comparison-only pins (synthesis.attachment-conformal-energy-is-generated-by-z,
  field-theory.twistor-attachment, synthesis.locality-of-the-attached-free-fields-fixes-their-statistics,
  synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature,
  one-relation.two-presentations) from `derivations[].uses` to `lineage.motivated_by`. The text may still
  mention them with \claimref, as comparisons. Then: (a) the setting must be self-contained (state the frame,
  Z, P, I_6 in the entity instead of taking them from the pinned Proposition); (b) no check function may call
  premise() on an id that is no longer pinned: the numbers compared (energies |s| + 1 + n, multiplicities
  (n+1)(n+2|s|+1)) are written into the check as the values the comparison is made against, and the clause is
  labelled as a comparison with the stored statement at the version read (name the version in the text);
  (c) the ledger sentence in the text must then agree with what the cone gives. If, after the move, a clause
  really needs one of the five as a premise, keep that one pinned and name in the formal statement the
  postulates it brings; say which in your fixes file.
- Fixes 1, 3, 4, 5, 6: apply as worded in R1.md.
E2 (synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density), fixer A.
- Fix 1: state the definition of the quadratic part of the Einstein map in the setting and move
  synthesis.second-order-stress-of-the-first-order-gravitational-field from `uses` to `lineage.motivated_by`;
  no premise() call on it; clause (v) becomes a statement about the quadratic part so defined, with the
  comparison to the stored stress (at the version read, parametrisation r = 0 as the referee found) as a
  remark. Fixes 2 to 5: apply as worded, including the one-line proof for the variable h-bar, and say plainly
  at the lay level that the registered test of the stored stress could not have failed as worded.
E3 (synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra), fixer A.
- Fix 1: restate (FF) and clause (v) with values in a vector space V over Q (non-negativity only where the
  values are numbers). Fix 2 (optional): apply only if it shortens the proof without touching the check's
  coverage.
E4 (synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block), fixer B.
- Fix 1: replace hypothesis (H3) by a pin: `uses` synthesis.flag-sector-frequencies-at-three-modes-are-linear-
  on-the-even-subalgebra@1, cited with \claimref in the proof, premise() called in the check functions that
  rely on it. That entity's clause (v) will read, after its own fix, as linearity for additive flag-sector
  functions with values in a vector space over Q, given hypothesis (FF); so E4's clause (iv) is then proved
  given the four-mode form of the same hypothesis, which stays named in the title or one-liner. Update the
  one-liner, the labels and the coverage file to match. Fixes 2 and 3: apply.

## What to write
colony/runs/2026-12-14-daily/findings/fixes-<A|B>.md: each fix, applied or rebutted (with the computation),
the files changed, the runcheck result per entity, and "check4: pending (orchestrator)". Reply in at most 12
lines.
