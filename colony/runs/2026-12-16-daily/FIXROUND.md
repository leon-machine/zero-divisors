# Fix round, run 2026-12-16-daily

Two blind referees reported: colony/runs/2026-12-16-daily/verify/R1.md (E1, E2) and verify/R2.md (E3, E4). All
four entities: SOUND WITH FIXES. Nothing WRONG or OVERSTATED. Read the sections on your entities in full and
apply every fix in place in store/claims/<id>/ (entity.md at every level it touches, proof-main.tex, check.py,
coverage.yaml). Rebut a fix only with a computation.

Role "fixer" of colony/BRIEF.md applies: run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`
(wrapped in your gate lock: A lock 0, B lock 1). Never check4.py, validate_draft, tp.lint, tp.mutants or
tp check: the orchestrator reruns lint, checkone, mutants and check4 centrally after the round and returns
failures. A whole-store check is still running on the machine: keep computations short and niced, kill nothing.

The entities stay at version 1 (they are new in this pull request): no `amendments` entry, no extra credit
entry. Keep every hypothesis named and every verdict at every level. House style as in RUN.md. No agent, run
or method names in store text: the words "kill condition" and the labels K1.1 to K3.5 and I1 to I3 do not
appear in entity.md, proof-main.tex, check.py or coverage.yaml. No git commands that change state, with the one
exception stated under E3.

## Orchestrator's rulings
E1 (synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature),
fixer A.
- F1 to F10: apply as worded in R1.md. The new title is "Storey helicity modules match tube-point spaces: (SQ)
  reduced to (H5) and three open items" (90 characters; the id stays).
- Pins: the referee's ruling stands. Keep all three pins. Name hawking.joint-j3-s-wave-reduction in the
  extraction note as entering only through the pin of the conformal-energy theorem and used by no step (F9).
- The optional label "standard" on the uniqueness lemma: apply (one word).
- The orientation finding (the storey's charge is minus the field's helicity under the stored orientation)
  stays worded as a finding relative to stated conventions; it is a decision for Leon and no sentence may read
  as a convention already adopted.

E2 (synthesis.dirac-line-one-loop-logarithms-at-gauge-parameter-one-and-the-contracted-vertex-identity), fixer A.
- F1 to F7: apply as worded in R1.md. For F1, state in Hypothesis (RD) where the unit stands, in the words of
  the conventions' paragraph "Where the unit stands" (on a massive Dirac line the right unit, a coefficient
  collected in front of the product).

E3 (synthesis.stored-contact-term-with-the-unit-generates-every-even-unitary-map-of-four-modes), fixer A.
- F1 to F10: apply as worded in R2.md. The new title is "Stored contact term with the unit against the unseen
  form at four modes, under (W) and (D)" (90 characters).
- The id is changed too, because it states as fact a group statement that the entity only argues. The new id is
  synthesis.stored-contact-term-with-the-unit-against-the-unseen-form-at-four-modes
  Rename the folder with `git mv store/claims/<old id> store/claims/<new id>` (the one git command you may run),
  change `id:` in entity.md and every self-reference, and remove any `__pycache__` in the folder. B changes the
  reference in E4.
- F6: the conclusion on the even subalgebra is restricted to the rational even subalgebra, where Premise (P) is
  stated, and stays labelled argued at every level.
- F8: hypothesis (W) is worded identically in E3 and E4, with the scalars of "even unitary" stated in each. Use
  this wording in both: "(W) the weight of a record with projector E after a map u is the value of the
  functional on u E u^dagger", followed in each entity by one sentence naming the maps u it is applied to and
  their scalars.

E4 (synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes), fixer B.
- G1 to G10: apply as worded in R2.md.
- G3 and G4: these touch two of Leon's open decisions (the hypothesis that only maps sending flags to flags
  occur before a record; the reading of the recording premise). Word both as findings: what is proved about the
  model coupling written by hand in the stored theorem, and the recording premise quoted in its own word
  ("inaccessible"). No sentence may recommend or presuppose either decision; recommendations belong in your
  fixes file under "Decisions for Leon".
- G5: cite E3 under its new id, synthesis.stored-contact-term-with-the-unit-against-the-unseen-form-at-four-modes,
  in `lineage.motivated_by`, and replace the sentence that calls the contact term "a separate question".
- G6: make the two proof steps self-contained if each takes a few lines; otherwise pin
  synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection@1 under
  `uses` and call premise() on it in the check functions that rely on it. Say which you did in your fixes file.
- G8: hypothesis (W) in the wording given under E3.
- G10: shorten the slow check so that no check function takes more than about two seconds alone.
- The sentence on Bravyi and Kitaev that the referee could not confirm (the quartic gate replaced by a
  measurement): cut it unless you read it yourself in the session, in which case mark it so.

## What to write
colony/runs/2026-12-16-daily/findings/fixes-<A|B>.md: each fix, applied or rebutted (with the computation),
the files changed, the runcheck result per entity, and "check4: pending (orchestrator)". Reply in at most 12
lines.
