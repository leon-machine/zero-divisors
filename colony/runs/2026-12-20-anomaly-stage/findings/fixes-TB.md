# fixes-TB: fix round, run 2026-12-20-anomaly-stage, entity E3

Entity: synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits
(renamed by the orchestrator; version kept at 1). Referee R2, verdict SOUND WITH FIXES. Every fix applied in
place; nothing rebutted. Status stays `proved` (a conditional theorem). No mathematics, pin or number changed
except the removal of the 0.5 figures.

Ran: `python3 colony/runcheck.py store/claims/<id>/check.py` (3 of 3 pass) and `python -m tp.lint <id> --store
store` (0 errors, 0 warnings). check4: pending (orchestrator). mutants: not rerun (orchestrator).

Per referee point:
1. (G): retitled "(Universal rate)"; the referee's sentences added in the formal (stronger than (P1a); equal
   strength of the couplings, tied in the store to c_r = +-1 and the common N of (P1c); the sharing of the
   connection by the reversed-signature tower left open; the towers' fields assumed present). (P1a) and (P1c)
   named beside (CC) as stored postulates in the formal's opening and in the extraction note. The note's sentence
   that (G) may follow from (P1a) is struck. Same content added to the proof of (ii), the technical level, the
   lay level ("provided the twin's particles are already there and feel gravity exactly as ours do"), the
   one-liner ("the universal rate (G), which takes the towers' fields to be present"), the Reading ("as (G)
   assumes") and coverage.yaml (omits).
2. (T): added in the formal "Step 1 of the cited Proposition is superselection in the frozen phase; for a decay
   before the descent, (T) is assumed"; the proof of (ii) says the same.
3. (Q) renamed (Qd) in the formal, proof, one-liner, coverage and note; the note says why (the stored premise (Q)
   of joint quasi-freeness is in the past cone and is a different statement).
4. Clause (ii): the parenthesis replaced by the referee's wording ("both empty, or equal; if they differ, clause
   (i) carries the difference as a^-4 when the rates do not depend on rho_r"). The cap is now "the cap 0.3 of
   that Proposition (xi < 0.448)" with the sentence that pred.no-dark-radiation stores no number, its kill
   threshold is one confirmed massless dark species and its stored observation is Delta N_eff < 0.107 (formal;
   proof says the threshold is met at xi = 1). The 0.5 figures are removed everywhere (formal (ii) and (iii),
   proof, check.py lines and docstring, coverage.yaml), by the orchestrator's ruling. The epsilon aside is kept
   with "holds without Premise (R) to 2.4e-3 by that Proposition's closing sentence" (formal and proof).
   "Stored cap" in the one-liner and technical level now reads "the cap 0.3 of the stored audit of the open
   channels".
5. Reading: "any agent that is no tower's field and satisfies (G)"; "more than 26 e-folds, or 5 given (O), at
   the stated inputs, for a charge carried by free fermions"; the technical level and one-liner carry the same
   qualifiers; a condensate of scalars is named as not covered (formal (iv), proof, note, coverage).
6. Asymmetry premise: the Reading and the proof now say that (iv) bounds where the deposit can sit, is not in
   conflict with synthesis.matter-asymmetry-registered-free-input (which does not date the descent), and
   conflicts only with that premise together with a descent at the origin of the stage, the dating conjecture
   (standard-model.dating-descent, cited by reference). The word "contradicts" is not used of the premise.
   Technical and lay: "near the end" in place of "at the end".
7. E2 cited by \claimref (no uses edge) in formal (iv), the Reading (N_0 between 53.8 and 53.95, its clause
   (iii)) and the proof of (iv) (its M, N_0 and T_r convention), in place of "some fifty e-folds, from memory".
8. One-liner: "given (Qd) and the stated Hubble rates and temperatures" added.
9. Title: "Decay through the shared metric: equal mirror share; earlier deposits diluted by the stage" (90
   characters, the limit); no mention of the old id remains inside the entity.

On the run's provisional verdict (the referee's last paragraph): K3 fires on condition that the mirror's fields
are present during the decay (a decay after the descent), with (G), which carries (P1c) as well as (P1a), and
(CC). My findings file states K3 with "in every variant of (C) in which the towers' fields are present during
the decay"; the condition on (G) carrying (P1c) is added by this file. For the K6 line of my findings: the
asymmetry premise is not contradicted by itself; read "contradicted together with the dating conjecture".
