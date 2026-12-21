# Fix round, run 2026-12-17-daily

Two blind referees reported: colony/runs/2026-12-17-daily/verify/R1.md (E1) and verify/R2.md (E2, E3). All
three entities: SOUND WITH FIXES. Nothing WRONG or OVERSTATED. Read the sections on your entities in full and
apply every fix in place in store/claims/<id>/ (entity.md at every level it touches, proof-main.tex, check.py,
coverage.yaml). Rebut a fix only with a computation.

Role "fixer" of colony/BRIEF.md applies: run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`
(wrapped in your gate lock: A lock 0, B lock 1). Never check4.py, validate_draft, tp.lint, tp.mutants or
tp check: the orchestrator reruns lint, checkone, mutants and check4 centrally after the round and returns
failures. A whole-store check is still running on the machine: keep computations short and niced, kill nothing.

The entities stay at version 1 (they are new in this pull request): no `amendments` entry, no extra credit
entry. The ids and titles stay. Keep every hypothesis named and every verdict at every level. House style as in
RUN.md. No agent, run or method names in store text: the words "kill condition", "referee" and the labels
K1.1 to K3.6 and I1 to I3 do not appear in entity.md, proof-main.tex, check.py or coverage.yaml. No git
commands that change state. No new pins: where a referee offers "add a derivation or add a pin", add the
derivation or the qualification; a new pin after review would bring a cone no referee has read.

## Orchestrator's rulings
E1 (synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order), fixer A.
- F1: add the derivation of the cross entry of D^4 of the logarithm to the proof (the referee wrote one and
  checked it; use it or your own) and correct the clause reference to the delay-maps theorem ((v), not (iii)).
  Do not pin the delay-maps theorem. Add an exact instance of the cross entry to the check.
- F2: the label "computed on samples" for the gauge invariance of Einstein's term at every level that states
  the invariance (technical, the end of formal (iv), the note's test (2)).
- F3: "a multiple of the identity" is said, at every level that says it, to hold with the free directions
  identified by the rotor that fixes k (modulo k); the Reading's "alpha' = 0" too. Add the referee's exact
  counter-instance (another natural identification gives -(k.l)^2 times a rotation with entries 7/25, 24/25)
  as one sentence, and as a check instance if it fits in a few lines.
- F4: the lay level: no "held back" (no sign is established); "proves the step ... to the shift" says that
  reading the shift as a delay is argued; (NS) named in plain words.
- F5: the one-liner as the referee words it: the model is not excluded, since no cone beyond first order is
  named; a thin front, a harmonic profile and the identification modulo k are named. Keep it one sentence if
  you can; it must stay accurate before it stays short.
- F6: |kappa|, with the store's sign of kappa stated once.
- F7: the limits for the logarithmic profile stated as the referee words them (the limit of a thin front at
  fixed impact parameter, read at the rear of the front; the two conditions at finite width or distance).
- F8 (the referee recommends it): add, as a labelled remark in the Reading and one short lemma in the proof,
  that for null dust along k the left-out bilinear stress pairs to zero with the outgoing free directions
  because they annihilate k, with one exact instance in the check. Hypothesis (NS) stays named in the formal
  statement as the hypothesis; the remark says for which source it is shown to cost nothing and that other
  sources are not examined. If the lemma does not come out in two lines as the referee states it, leave (NS)
  as it is and say so in your fixes file.

E2 (synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma), fixer A.
- Fix 1 is the serious one: the one-liner and the technical level state a damping rate per flavour that is
  false. Restate at every level: what is proved is the equation for the total, dL/dt = -sum_a Gamma_a L_a, and
  the per-flavour equations are the referee's dL_a/dt = -(3T^3/(2 pi^3 v^4)) sum_b |m_ab|^2 (L_a + L_b)
  (verify it by your own enumeration before writing it; state it only if you verify it). The one-liner must
  not say a flavour is damped at Gamma_a. Extend the check so that it tests the per-flavour equations, not only
  the total: the referee's perturbation (mu_a -> mu_b in the second class) must now fail. The bound of clause
  (v) is on the total; check that its proof uses only the total equation and Gamma_a <= the stated maximum.
- Fix 2: "(LE) at the reheating temperature, that is, the temperature far below the lightest heavy mass" in the
  Reading, the technical level and the one-liner; say that neither Premise (R) nor the stored cap supplies that
  margin, so it is a condition of clause (v).
- Fixes 3 to 6 as worded in R2.md (the example under (D); the rung doublet's potential entering both classes as
  mu_a + mu_b + 2 mu_H; the tuned-rows factor; the massless spin sum called standard, not attributed to the
  stored tree theorem).
- The note's sentence on the published rate may now say that equations (130) and (131) of the paper were also
  read in a second session and match the form quoted, with the paper's v_0 = 174 GeV. No session, agent or run
  is named.

E3 (synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature),
fixer B.
- Fix 1: the referee's shorter one-liner, verbatim unless it drops a qualification (then add it back).
- Fix 2: qualify, do not pin: the lay level and the Reading say "on the levels checked (0 to 2)" for the
  reciprocal and "on levels 0 and 1" for the forms, as the formal level does. Record in your fixes file, for
  the campaign log, the referee's route to every level (pinning the storey theorem, clauses (iv) and (v), with
  the pullback argument) as a next step.
- Fix 3: "no stored result supplies it" is qualified as the referee words it: the stored locality theorem
  fixes the modulus of the ratio for a quantum field of the two-part form, which is a statement under (AF)'s
  kind of hypothesis and not about the two spaces alone.

## Report
Write colony/runs/2026-12-17-daily/findings/fixes-<your name>.md: per entity, each fix with what was changed
and where, anything rebutted with its computation, the runcheck result, and "check4: pending (orchestrator)".
Reply in at most 12 lines.
