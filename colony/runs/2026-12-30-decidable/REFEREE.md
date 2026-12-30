# Referee brief, run 2026-12-30-decidable

LAB = /home/claude/zero-divisors (branch run/2026-12-30-decidable). Read colony/BRIEF.md (role: referee) and the
sections "Imports", "How results are filed in this run", "Language rules" and "Standards" of this run's RUN.md,
and store/conventions.md as needed. You are blind: do NOT read colony/runs/2026-12-30-decidable/findings/ or
work/, and do not read the "Targets" section of RUN.md (it holds the orchestrator's leads). Read the store
directly (store/claims/<id>/), the entities under review and what they cite, and the open-problem record
(`python3 colony/labcli.py get_open_problem '{"id": "op.x"}'`).

For each DERIVED entity: check every proof step and every pin at its version; the past cone (no postulate
unless named as a hypothesis in the statement); read the orchestrator's gate log
colony/runs/2026-12-30-decidable/gates/check4-<id>.log; run the check
(`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to colony/runs/2026-12-30-decidable/verify/<your-name>/, never edit the
stored one); recompute one key number or identity your own way in exact arithmetic; hunt hidden hypotheses,
overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the text (a clause
called proved that rests on a float computation, on literature from memory or on an unstored standard theorem),
standard results presented as new, and the transport ledger (essential / convenient / absent).
For each IMPORTED entity: open the source yourself (WebSearch / WebFetch) and check the stored statement says
what the source says, in its scope and hypotheses, at the cited theorem number, and that the GA restatement does
not strengthen it. Stronger than the source: OVERSTATED; not confirmable: UNCLEAR.
Then say, for the entity's open problem, whether the success clause (or which named part of it) is met.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities duplicate
or contradict each other. Write colony/runs/2026-12-30-decidable/verify/<your-name>.md. No store edits, no git
state changes, no spawning, no full-store check, no killing processes. Reply in at most 15 lines: verdict per
entity with the one or two points that matter most.

## RW (lock 0): walls and degenerations (op.eigenbundle-class-of-degenerations, op.wall-class-invariant)
- synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace
- synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form
- synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension
- import: synthesis.imported-euler-class-of-oriented-vector-bundles
Points: (1) The first entity claims the class in every codimension except a named remainder. Check the frame from
one more generator on every module it is claimed for (signature and module conventions against the stored
codimension-three result; recompute one case yourself, for example m = 4 or m = 6). Check the trace invariant:
is the form closed, additive and zero on constants as claimed; is homotopy invariance proved for merely
continuous homotopies or only smooth ones, and does the stored completion theorem it is combined with
(synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial) speak of continuous
maps; is Stokes' theorem used as an unstored standard result and is that said; is "infinite order" proved or
only "nonzero"; is the claim "stably trivial iff the pseudoscalar's trace is zero" proved in both directions.
Recompute the m = 5 trace by your own route. Is anything here not classical (Atiyah-Bott-Shapiro; the Chern
character)? The ledger says transport-convenient: is absent the true label? (2) The two rung-count entities:
do they meet either exit of op.wall-class-invariant's success clause, or only move it; is "isomorphic ring data"
used in the sense of the success clause (class a and side included). (3) The import: source, theorem number,
hypotheses.

## RF (lock 1): fields (op.curvature-coupling-across-subjects, op.helicity-per-boundary-mode)
- synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point
- synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness
- synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness
Points: (1) The running: it is "proved under named hypotheses". Are the hypotheses all named in the statement,
are any of them stronger than what the store holds, and is anything in the derivation a standard loop rule used
silently? Recompute the coefficient of the scalar loop for one coupling by the stored heat-kernel Fact, and the
claim that gauge and fermion loops keep the conformal point fixed only when the kinetic and the curvature terms
are both taken (gauge parameter one). Is "the conformal point is fixed" said "at one loop" at every level? One
clause rests on a float integration of the flow: is it labelled computed everywhere and kept out of the check?
Does the entity meet the last exit of the success clause of op.curvature-coupling-across-subjects, and does the
tilt-window conclusion follow from the proved sign criterion or from the float run? Compare the one-doublet
limit with the literature value you can look up (the Standard Model's one-loop running of the Higgs curvature
coupling). (2) The harmonics: is completeness proved from stored results only (which analytic facts are used,
and does the store hold them); are these textbook results presented as such; what exactly do they remove from
the stored J3 (version 5) and from (C1) and (SH) of
synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional, and what stays.

## RS (lock 0): the outcome selector (op.outcome-selector-premises)
- synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs
- synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them
- synthesis.outcome-selector-on-two-spacelike-records-order-dependence-and-the-datum-it-needs
Points: (1) The pair of models: what exactly is a "model of the stored premises" in the entity, which premises
are inside its scope and which outside (the indifference premise, the no-signal requirement of 18 November), and
is the conclusion more than "adding data that no stored statement mentions changes no stored statement"? If it
is only that, is it said so at every level, and is "independent" the right word for it in the open-problem
record? (2) With several events on one state, are the thresholds conditional and is the order of events named
as a datum everywhere (a first draft had unconditional thresholds)? Recompute one joint frequency. (3) The
spacelike entity: recompute the order-dependence weights for the stated state and settings by your own route
(both rung allocations); is "(B) refuted in its one-event form" a refutation from stored content or Bell's
theorem restated, and is it labelled prior art; is the verdict on (C) "independent, a datum" supported for more
than two records on one state; does anything rest on the wording of the indifference premise (then it is a
decision, not a proof). (4) Do the three entities together meet the success clause for each of (A), (B), (C)?

## RQ (lock 1): queued derivations (op.r-premises-external, op.second-order-breaking, op.matter-asymmetry-origin)
- synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons
- synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120
- synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term
Points: (1) The edge condition: clause by clause, what is proved and what is a reading under the hypothesis
(Sc) of asymptotic completeness, which the store does not hold; the claim that the Painleve-Gullstrand field on
all r > 0 is an instance of the stored collapse setting (check the stored setting's hypotheses one by one); the
claim that the stored eternal branch with Premise (I)(b) gives Gamma n/(1 - Gamma) and not Gamma n: recompute.
(2) The neutrino entity: is the search certified (exact or interval arithmetic in the check, covering the whole
stated region, not sample points); recompute the lightest mass at two points of the region by your own exact
route; does it use the stored ranges at their stored versions; is the statement about inverted ordering a
proof of non-existence on the stored ranges or a failed search; what does it say Premise (H) becomes, and is
that left as a decision.
(3) The mirror entity: recompute the two baryon-number formulas (unbroken and broken phase) and the two slopes
from the stored conserved charges by the chemical-potential method, and say on which lepton-flavour convention
they hold; is hypothesis (C) (the condensate's charge) named in the statement wherever it is used, and are the
threshold temperature ratios labelled argued at every level, outside the check.
