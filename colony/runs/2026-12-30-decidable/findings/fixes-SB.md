# fixes-SB: fix round on synthesis.outcome-selector-on-two-spacelike-records-order-dependence-and-the-datum-it-needs

Referee RS, verdict OVERSTATED (numbers right). Every point accepted; no rebuttal. The folder id is unchanged.
Gates run by me: `colony/runcheck.py` 7 of 7 pass; `tp.lint` 0 errors, 0 warnings.
check4: pending (orchestrator). Mutation test: pending (orchestrator).
Copies of the entity and proof before the fixes: work/SB/entity_before_fix.md, work/SB/proof_before_fix.tex.

## Per referee point

1. "Needs an order or distinct rungs" is false without covariance. ACCEPTED. I recomputed the referee's
   counterexample (one shared reading cut at (1+E)/4, 1/2, (3-E)/4, pair written as A's outcome, B's outcome):
   exact weights at all four settings, no order, no second sequence. Changes:
   - title: "...: order dependence and the datum it needs" -> "The outcome selector on two spacelike records:
     order dependence and exchange covariance" (87 characters).
   - formal (v): heading now "Rules covariant under the exchange of the parties"; the sentence "the shared
     sequence needs an order" is gone; the counterexample is stated in the clause with its failure of
     covariance on weight (1 - E_ii)/2; the closing sentence is the referee's weaker statement (a covariant
     rule cannot read one shared sequence; a rule on one shared sequence with the weights tells the events
     apart by an order or a fixed labelling of the parties). The covariant rule is now stated at every pair of
     settings (same formula with E_ij, covariant because E_12 = E_21), as asked.
   - technical, lay, Reading (b) and (c), extraction note: restated the same way (lay uses the referee's
     sentence, with "simply naming the two sides").
   - proof: new Scope paragraph at the opening; (v) proves the counterexample and the covariance at (1,2),(2,1).
   - check: the labelled one-reading rule is pinned (exact weights at four settings; not covariant on
     1/5, 1/10, 1/10, 4/5), and covariance of the two-reading rule is checked across (1,2) and (2,1).
2. The no-signal condition must bar records after the event too. ACCEPTED. Reading (e) now reads: met only
   if no record of the rungs an event reads is available to its party, before the event or after it; and it
   says that the "fresh rungs" clause of (A) therefore does not suffice. Technical and lay changed ("so the
   switches must stay unreadable, before and after they are used"). The proof of (vi) says the computation
   does not use when y is recorded.
3. "No Lorentz-invariant or per-frame order exists". ACCEPTED. One-liner: "no order is invariant under the
   restricted Lorentz group, and ordering each event by its own frame fails". Heading of (iv) reworded the
   same way. Reading (c): "as the data of each event's own observer it fails by (iv); one frame for all
   events would order them, up to ties, and is a datum the store does not supply". Technical: one frame for
   all events would order them.
4. (ii)(a) fails on n rungs. ACCEPTED, and recomputed: with N = 2^n each declared pair's frequency is within
   1/(2N) of its weight (strictly, and never equal at the stored settings; this is tighter than the referee's
   2^(1-n)); the event declared second has first-outcome frequency 1/2 + 1/(2N), the first 1/2. (ii)(a) now
   opens "On the unit square (readings of unbounded length)" and states the finite-n numbers; (ii)(b) says
   "on the unit square". Pinned in the check: all pairs, both orders, both assignments, n = 1..5, within
   1/(2N) and never exact; B's first outcome declared second on 3, 10, 36, 136, 528 readings and declared
   first on 2, 8, 32, 128, 512; at n = 4, E = 3/5 the pairs on 104, 24, 32, 96 of 256. Reading (b), (e), the
   technical level and the one-liner carry the qualification. Consequence worth noting: on n rungs the
   frequency of a record depends on whether it is declared first or second, by 2^(-n-1).
5. Bell's theorem label; "(B) refuted". ACCEPTED. One-liner: "applied event by event it gives S <= 2 (Bell's
   theorem, prior art)". Reading (a) now says the reading of the rule in which each party's record is
   declared by its own marginal weight is excluded under (P) by Bell's theorem, prior art, and that this
   does NOT refute premise (B) as the open problem words it (the system can be the pair). The hypothesis
   "whose reading is distributed independently of the settings" is added in the technical level and in
   Reading (a). The extraction note says the same. No sentence of the entity says "(B) refuted".
6. Scope. ACCEPTED. "Two commuting records on one state" is stated in the Reading's new Scope sentence, in
   Reading (b), (c), (d), in the technical and lay levels, the one-liner, the extraction note and the proof's
   opening. Reading (d) now says "an order of events", and the Scope sentence says the open problem's (C) is
   an order of reading rungs, a different datum. Reading (d) ends: a reading of the wording of a postulate
   with a survey, not a refutation and not a proof, not to be recorded as one.

Bridge note for S ((P-ii) is the same kind of datum (C) needs): one sentence added in Reading (c). The note
on clause (G) concerns premise (A), which this entity does not treat.

## Corrections to my findings file (attack-SB.md), which was written before review

The file is left as written; these override it.
- "(B): REFUTED in its one-event form" -> the event-by-event reading (each party's record by its own
  marginal weight) is excluded under (P) by Bell's theorem, prior art. (B) as worded is not refuted.
- "(C) ... needs an order or an assignment of distinct rungs" -> proved only for rules covariant under the
  exchange of the parties; a labelled rule on one shared reading needs neither. And the verdict concerns an
  order of EVENTS for two records on one state, not (C) as worded (order of reading rungs).
- "the fresh-rungs clause is what keeps the 18 November requirement" -> it does not suffice; the rungs an
  event reads must never be recorded, before or after.
- "gives the weights of (P) exactly in both orders" -> on readings of unbounded length; within 2^(-n-1) on
  n rungs.
- Proposed open-problem text: replace "premise (B) fails in that form" by "the event-by-event reading is
  excluded under (P) by Bell's theorem (prior art)"; replace "So premise (C), for events at spacelike
  separation, is an order of events or an assignment of distinct rungs to events" by "For two records on one
  state a sequential selector carries an order of events as a datum that the stored weights neither supply
  nor exclude; a rule covariant under the exchange of the parties cannot read one shared sequence"; replace
  "The clause of (A) that rungs are fresh is needed for the requirement" by "The requirement that no signal
  pass outside the light cone is met only if the rungs an event reads are never recorded, before or after".
  The final status line should follow the referee's table: problem stays open, narrowed to whether the
  indifference premise admits a string with its rule, allocation and orders as a datum.

## Changes to "Decisions for Leon"

- Decision 3 (restating (B)) is withdrawn as worded. New form: whether the open-problem record should say
  that the event-by-event reading of the rule is excluded by Bell's theorem and that for more than one event
  the other records enter the value. Recommendation: yes, as a note, not as a verdict on (B).
- Decision 2 (requirement on weights or on declared facts) gains a clause: on weights it is met exactly only
  for readings of unbounded length; with a fixed number n of rungs per event a record's frequency depends on
  the order of events by 2^(-n-1). Recommendation unchanged.
- New: the tension inside premise (A) is sharper than I reported. The rung values an event reads must stay
  unrecorded for ever, while (A) takes the occupation context as the level of facts. Whether that is
  acceptable is part of the decision on admitting a string.
- Decision 5 (status word) stands: clauses (i) to (vi) proved or computed on their restated scope, the
  Reading argued.

Could not fix: nothing. Not done, and not asked: more than two records; records that do not commute.

## Second pass (referee RS, verdict SOUND WITH FIXES): three wording fixes, applied as worded

1. Technical and lay no longer say that an exchange-covariant selector may use a fixed labelling (a labelled
   rule is not covariant, as clause (v) says). Technical now: "So a selector covariant under the exchange of
   the parties cannot read one shared sequence. A selector with these weights that does read one uses
   something outside the reading that tells the two events apart, for example an order or a fixed labelling
   of the parties; with distinct rungs for each event a covariant one exists." Lay: the referee's sentence,
   followed by "The series stores none of these."
2. Formal (v), last sentence: "for example" inserted before "an order of the events".
3. Reading (b): "the stored weights neither supply nor exclude".
coverage.yaml: added, in the siblings' form (seven records: two complete, five sampled, each with what it
omits). The validator does not require the file (an entity without one is skipped; W124 fires only for a
file with missing records), but about two thirds of the stored claims have one, docs/ALGEBRA_CORE.md says
it is where sampled against complete is recorded, and both sibling entities and the stored selector entity
carry one. Gates: runcheck 7 of 7 pass; tp.lint 0 errors, 0 warnings. check4: pending (orchestrator).
No change to "Decisions for Leon".

## Final gate: W222 (a bare imaginary unit)

Cause: the pair of settings written "(i, i)", which tp/galang.py cannot tell from the unit (three places in
the formal level, four in the proof). Renamed to "(r, r)", with E_{ii} to E_{rr} and "r = 1, 2" at the first
use in each file; no outside_ga declared; no statement changed. tp.galang scan of the entity: nothing found.
Store check, layers 1 to 3: no W or E line for the entity. runcheck 7 of 7; tp.lint 0 errors, 0 warnings.
