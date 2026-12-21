# Referee brief, run 2026-12-20-anomaly-stage

LAB = /home/claude/zero-divisors (branch run/2026-12-20-anomaly-stage). Read colony/BRIEF.md (role: referee) and
the sections "Request", "Pre-test", "What the store already holds", "Prior art", "The six clauses", "Kill
conditions", "Imports", "How results are filed in this run", "Language rules" and "Standards" of this run's
RUN.md. You are blind: do NOT read colony/runs/2026-12-20-anomaly-stage/findings/ or work/. Read the store
directly (store/claims/<id>/, store/objects/, notes): the entities under review and what they cite.

For each entity assigned to you: check every proof step and every pin at its version; past cone with the cone
tool at `limit` 5000 (its default limit truncates, and it returns a list to be read by id): list the postulates
in each cone and say whether each is named as a hypothesis where the result needs it; run the check
(`flock /tmp/gate-<your lock>.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to colony/runs/2026-12-20-anomaly-stage/verify/<your name>/ and run it
there with colony/runcheck.py); recompute one key number or identity your own way in exact arithmetic
(lib/GA.py, lib/series.py, Fractions); hunt hidden hypotheses, overclaiming at any level (title, id,
one-liner, lay, technical, formal), labels stronger than the text (a clause called proved that is argued or
numerical), standard results presented as new, literature used as a premise without being a stored Fact or a
named hypothesis with its flag, numbers that rest on floating-point scratch but are stated as exact, and any
sentence that says or suggests that the transport principle explains, derives or predicts the stage.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the
true weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other. Write colony/runs/2026-12-20-anomaly-stage/verify/<your name>.md. No store
edits, no git state changes, no spawning, no full-store check, no killing processes. Keep scratch computations
under 2 GB of memory. A web fetch may be refused: do not make a point depend on opening a paper; say instead
that a quoted formula could not be confirmed. Reply in at most 20 lines: verdict per entity with its fixes, and
one overall sentence on whether the run's provisional verdict (below) is right.

## Entities
E1. synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient
E2. synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r
E3. synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-dilutes-earlier-deposits

Referee R1 (gate lock 0): E1 and E2. Referee R2 (gate lock 1): E3, and the consistency of E3 with E2 where they
quote the same numbers (read E2's statement, not its proof).

## The run's provisional verdict
The stored anomaly-corrected equation, with its free coefficient negative and large, has the standard
curvature-squared stage, and with one fitted number it gives an index inside the stored Planck interval. But
it is not available to the series as it stands: on the letter of the stored hypothesis (A) the stage never
joins a radiation field (K1 fires on its wording); with the doublets at the stored tree-level coupling the
radiation field begins about ten times above the stored cap of Premise (R) (K2 fires); a decay through the
shared metric heats the mirror copy equally, Delta N_eff about 7.4 (K3 fires); nothing stored fixes b (K5); the
stage contradicts stored postulates in every placement relative to the descent (K6); and every clause is
standard physics, transport-absent (K7). K4 does not fire against the stored Planck values; against the newer
combination with ACT and DESI, which the store has not imported, the index is more than three standard
deviations low. Proposed record: one costed standard mechanism, not adopted, with its prices.

## Points to settle
### E1 (R1)
(1) Conventions. The free term of the stored density written in H; the linearised trace equation about the
flat field in the stored sign; "b < 0 is the stable sign and lies in the first range of stored clause (iv)".
Check against synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall v1 with your own algebra.
(2) The stage. The invariant band for Hdot + M^2/6 with alpha and C included: is forward invariance proved (a
barrier argument with every sign shown), or only verified on instances? The two-sided e-fold count. Recompute
one instance with your own rational numbers. Is anything above the stage used (the root at 5.3 reduced Planck
masses), and is "the start is free initial data" said at every level?
(3) After the stage. What is labelled argued and what is numerical: are the three numerical constants pinned as
brackets and never used inside a clause labelled proved? "Under (A) and (E) alone the stage is not followed by
the radiation field": proved, or argued? Is it said in the one-liner and the lay level, so that no level reads
as "a mechanism the stored equation supplies"?
(4) The spectrum. Hypothesis (SR): is the literature result stated exactly, with source and a read or
from-memory flag, and does it name the state it assumes on the scalar direction? Is the use of clause (i) of
the stored red-tilt criterion legitimate for a stage that is of the stored form only locally, and is that said?
Are index, ratio and running stated as functions of N0 under (SR), not as predictions of the series?
(5) b from the stored A_s: the bracket; what N0 is taken and from where. Does E1 depend on E2 or the reverse,
and is there a circular pin?
(6) Status. RUN.md: proved only with a complete proof, every clause labelled. Does the entity's status match
its weakest clause that the title or one-liner leans on?
### E2 (R1)
(7) Hypothesis (DR), and any second rate hypothesis for conformally coupled doublets: stated exactly, sources
flagged. One of them is said to rest on tool summaries of a paper that disagreed with each other: is that
clause labelled no stronger than it deserves, bracketed, and kept out of anything called proved?
(8) The temperature: the convention, the exact brackets, the comparison with the stored cap 7.3e8 GeV (pin and
version of synthesis.untuned-fit-caps-lightest-heavy-neutrino), the factor against the registered threshold
1.46e9 GeV. Recompute the central case yourself (eight real components, g = 116).
(9) The matching that fixes N0: every constant and its origin (which are stored, which are numerical brackets,
which are from the literature), and the sensitivity of n_s to them.
(10) "Premise (R)" in the id and title: does every level say that the verdict turns on the curvature coupling
of the doublets (the stored tree-level value against the conformal value that hypothesis (A) of the stored
equation takes), and that the largest temperature during the decay is argued, not computed?
(11) The newer value of the index: not stored. Is it labelled prior art with its flag, and kept out of the
formal statement's proved clauses?
### E3 (R2)
(12) Hypotheses (St), (G), (T): what each says, whether any is a stored premise restated (then it is pinned,
not named anew) or strictly stronger than one, and whether "the metric is the only channel" is pinned at the
right entity and version.
(13) "A decay through the shared metric gives the mirror copy an equal share whatever the channel": the proof,
the use of dark-matter.mirror-tower-copy-one and of synthesis.common-ceiling-coupling-premise (a postulate: is
it named in the statement?). Delta N_eff = 7.447, the cap 0.3 and the rate ratio 0.0403: where each comes from,
recompute one. pred.no-dark-radiation stores no number: is the cap's source said exactly?
(14) The dilution bound (26 e-folds; 5 with the a^-3 law): its hypotheses, and whether "contradicts
synthesis.matter-asymmetry-registered-free-input" is the right word (contradicts, or makes idle, or bounds).
(15) Reach. Does any level claim more than the theorem (for instance "any reheating by anything that is not a
tower's own field"), and does the id assert only what is proved? A new entity's id can still be changed.
(16) Consistency with E2: the temperatures and N0 quoted in E3 against E2's statement.
