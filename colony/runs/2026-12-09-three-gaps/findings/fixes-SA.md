# Fixes SA (fix round, run 2026-12-09-three-gaps)

Source: verify/RS.md (both entities SOUND WITH FIXES), FIXROUND.md, DECISIONS.md D2, findings/bridges.md L4.
No proved clause changed; no version bump (entities not yet accepted). No rebuttals.

## E1 synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp
- F1 applied at every level. One-liner: the referee's replacement text verbatim ("needs (GS)" removed; (GS)
  makes every conditional state sharp, and without it a conditional state on a record that is not an atom is
  in general sharp on no atom). Technical: "A hypothesis that makes every conditional state sharp, on every
  record and every sequence of records, is ...", plus the sufficient-not-necessary sentence. Lay: "the
  assumption named here that secures it". Extraction note: "(every record, including the trivial record 1)"
  and "sufficient and not necessary". Formal Reading: the referee's counter-model added
  (1/2 omega_{n0 n1} + 1/2 omega_{(1-n0)(1-n1)}: not sharp, records not atoms, both conditional states sharp).
  The counter-model is now also in check.py (check_mixed_state_conditioned_on_a_record_that_is_not_an_atom...),
  pinned (record weight 1/2, trace of the atoms 1/4).
- F2 applied: "given that the whole evolves by unitaries" (formal Reading and technical).
- F3 applied: convention sentence in clause (iii) (v annihilates, n = wv occupied; the companion uses the
  tower's labelling, where wv is the off test).
- D2: needs no change in E1; clause (ii) is the statement the restated Born account cites, and (GS) stays a
  hypothesis local to the Reading (already so; no postulate, no assumes edge).

## E2 synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs
- G1 applied: one-liner names the state (Q(sqrt 2) ordered with sqrt 2 > 0, occupation state of weight
  sqrt 2 - 1, no sharp extension with any number of partner modes).
- G2 applied: convention sentence in the setting.
- Bridge L4(d), optional, applied in the Reading (argued): for Boltzmann weights x^(2k+1) one partner per mode
  suffices exactly when x is a square in the scalars; at x = 1/2 each mode needs exactly two. The remark on the
  field Q(x) with an ordering x < 0 was NOT added: it rests on transcendence of e^(-pi), cited from memory.
- Bridge L4(a), (b): not put into the entities (they concern the window results and the Born account's
  restatement under D2); recorded here for the maintainer: under the window reading and the edge premise the
  stored Gibbs product state has no sharp extension inside a finite ladder algebra with fewer partners than
  modes (E2 (iii)(a)), so the Born account must be stated for mixtures (E1 (ii)), as D2 does.

## Gate
`flock /tmp/gate-0.lock python3 colony/runcheck.py` on both check.py: 7/7 and 6/6 PASS.

- Second pass (RS2): convention note (F3/G2) was already in the formal level of both entities (E1 clause (iii), E2 setting); now also in both extraction notes. runcheck 7/7, 6/6.

check4: pending (orchestrator)
