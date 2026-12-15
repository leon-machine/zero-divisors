# Fix round, run 2026-12-15-daily

The blind referee's report is colony/runs/2026-12-15-daily/verify/R1.md. All three entities: SOUND WITH FIXES.
Read the sections on your entities in full and apply every fix in place in store/claims/<id>/ (entity.md at
every level it touches, proof-main.tex, check.py, coverage.yaml). Rebut a fix only with a computation.

Role "fixer" of colony/BRIEF.md applies: run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`
(wrapped in your gate lock). Never check4.py, validate_draft, tp.lint, tp.mutants or tp check: the orchestrator
reruns lint, checkone, mutants and check4 centrally after the round and returns failures. A full store check is
still running on the machine: keep computations short, kill nothing.

The entities stay at version 1 (they are new in this pull request): no `amendments` entry, no extra credit
entry. The ids do not change (a title may). Keep every hypothesis named and every verdict at every level.
House style as in RUN.md. No agent, run or method names in store text: the words "kill condition" and the
labels K1.1 to K3.4 and I1 to I3 do not appear in entity.md, proof-main.tex, check.py or coverage.yaml.

## Orchestrator's rulings on the referee's options
E1 (synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point), fixer A.
- F1, F3, F4, F5: apply as worded in R1.md. F4 touches the one-liner, clause (vii), and every other level that
  counts the hypotheses (lay, technical, the extraction note): everywhere the statement is "the one-particle part
  of (SQ) is reduced to (H1) to (H4); (H5), the existence of states, is the rest of (SQ) and is untouched". The
  title stays. F5 makes the whole result transport-absent: say so once, plainly, wherever the ledger is stated.
- F2 (optional): apply (one sentence).
E2 (synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only), fixer B.
- F1, F2, F3, F5: apply as worded (the new title is "Rotation-covariant delay maps on the profile of a
  plane-fronted field"; the id stays).
- F4: ruled as the referee proposes. Move synthesis.first-order-gravitational-field-has-two-free-directions-at-
  null-momentum-and-four-constraints@2 from `derivations[].uses` to `lineage.motivated_by`; remove every
  premise() call on it from check.py (and any import that is then unused); make the formal Setting
  self-contained (the vectors, the two maps, the pairing in the form that theorem uses, the displacements),
  keeping \claimref to that theorem only as a comparison ("as in"). The past cone must then contain no postulate.
  If a clause labelled proved turns out to need a proved clause of that theorem as a premise, keep the pin
  instead, name in the formal statement the postulates it brings, and say which clause in your fixes file.
- The verdict, at every level and in the extraction note (the referee's correction of the run's wording, which
  the orchestrator accepts): "model D is not excluded; the form of any polarisation dependence of the delay is
  classified under hypothesis (DL), locality included; the coefficient for model D is not computed here; (Q')
  is not derived". No sentence may say or imply that model D or any model is excluded.
- The four-dimensional statement attributed to Camanho, Edelstein, Maldacena and Zhiboedov could not be checked
  by the referee. Keep in store text only what you read in the session and mark it as read through summaries;
  anything about that paper's four-dimensional case that you did not read yourself is cut or marked "not read".
E3 (synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection), fixer B.
- F1, F2, F3, F4, F6: apply as worded.
- F5 (optional): do not add it as a proved or stated fact (the theorem it rests on would be an import). Leave
  the technical level as it is; put the remark in your fixes file under "Next steps" instead.

## What to write
colony/runs/2026-12-15-daily/findings/fixes-<A|B>.md: each fix, applied or rebutted (with the computation),
the files changed, the runcheck result per entity, and "check4: pending (orchestrator)". Reply in at most 12
lines.
