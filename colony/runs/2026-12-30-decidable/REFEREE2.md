# Referee brief 2, run 2026-12-30-decidable: the maintainer pass on Leon's decisions

LAB = /home/claude/zero-divisors (branch run/2026-12-30-decidable). Read colony/BRIEF.md (role: referee), the
"Language rules" and "Standards" sections of this run's RUN.md, and the section "Leon's decisions" of
colony/runs/2026-12-30-decidable/MAINTAINER2.md (the decisions D1 to D12 are fixed: you do not review whether
they were wise, you review whether the store now says exactly what they imply and nothing more). You may read
the maintainer's work record named in your section for the list of entities changed, but form your verdicts
from the store: `git diff 86523db -- store/claims/<id>` shows exactly what changed in each entity.

For every changed entity: is the change faithful to the decision; is every new or changed number right
(recompute the key ones by your own route in exact arithmetic); is anything adopted by decision presented as
derived, or anything computed by float sampling or argued presented as proved or certified, at any level
(title, one-liner, lay, technical, formal, notes); does the version, the amendments entry and the credit entry
follow the rule in MAINTAINER2.md (formal change means version + 1); does the check still test what the
statement says (run it: `flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`; perturb each new
check line once in a copy under verify/<your-name>/); is any casualty of the decision missed (search the store
yourself for other entities that state or use the replaced reading) or handled by more than the smallest change.
Verdicts per entity: SOUND / SOUND WITH FIXES (exact wording) / OVERSTATED / WRONG / UNCLEAR. Write
colony/runs/2026-12-30-decidable/verify/<your-name>.md. No store edits, no git state changes, no spawning, no
full-store check, no killing processes. Reply in at most 15 lines.

## RM2 (lock 0): decisions D3 and D4, the conformal reading (maintainer record: maintainer-M2.md)
Decisive points. (1) Recompute B on the stored content at the tree reading and at the conformal point from the
stored weights, for each cut-off and gauge the store names; confirm or refute "8 becomes 0" and "16 (n_g - 3)".
(2) The sentence that the zero of B now sits at exactly three generations: is it stated as an arithmetic fact
on a reading adopted by decision, in one gauge and cut-off, with no suggestion that the series predicts or
explains the generation number? Anything stronger is OVERSTATED. (3) The matching of the cut-off to Newton's
constant has no ground at B = 0: is every stored use of it found and flagged, and is any conclusion that
depended on it still labelled proved? (4) The restated end-of-stage figures (reheating temperature against
the cap of Premise (R), N_0, n_s): recompute one; are they labelled as resting on an underived rate bracket?
(5) The counter-model of op.einstein-from-the-field-theory "absent at the stored reading": is it said to be
removed by a decision and at one loop only? (6) Is the adopted reading itself stated as a decision, not a
derivation, wherever it appears? (7) The heating coefficient's new exact value: recompute.

## RM3 (lock 1): decisions D9, D10, D11, Premise (H) as a region and the mirror (maintainer record: maintainer-M3.md)
Decisive points. (1) Premise (H) version 2: is the region defined precisely (which variables, which windows,
which threshold); does every level say its extent and boundary are computed by float sampling and not
certified; are the certified points described correctly (which lie inside the region and which outside)?
(2) "Commits to the negative charged-lepton branch": the maintainer reports that some sampled region points
have a small positive value, so what is computed is "not the stored positive branch"; is the premise worded to
match what is computed, and is the stored value +0.286 said to be outside on computed, not certified, grounds?
(3) pred.neutrino-mass-sum-floor version 5: recompute the upper bound "floor + 0.1007 meV" from the threshold;
does the kill condition match Leon's rule of 29 December (two independent combinations at three sigma); is
normal ordering now a consequence of the region's definition and said so? (4) The casualty
synthesis.georgi-jarlskog-weight-free-on-the-stored-relations version 2: is the restatement the smallest true
one? (5) Search for users of the positive branch or of "the second stage is small" that were missed.
(6) The mirror premise version 2: scope, the corrected thresholds labelled argued, the flavour convention
stated as adopted by decision; nothing stored depended on the old figure (check).
