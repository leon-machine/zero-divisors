# Referee RS: the outcome selector (op.outcome-selector-premises)

Blind: findings/, work/ and the Targets section of RUN.md were not read. Own computation: `verify/RS/own.py`
(4x4 rational matrices, exact cell areas, grid enumeration; no lab code). Perturbed checks: `verify/RS/b*.py`.
Gate logs of all three: 0 errors, check result pass. `tp.checkone`: 7/7, 6/6, 7/7 pass. All pins are at the stored versions.
No entity has a postulate among its pinned premises; (P) is named as a hypothesis in each statement. The past cones do
contain postulates through the pinned results (for the third, also the indifference premise). I did not check that further.

Below, E1 = outcome-selector-as-data..., E2 = reading-rules..., E3 = outcome-selector-on-two-spacelike-records...

| entity | verdict |
|---|---|
| E1 | OVERSTATED: the theorem's core holds; three sentences are false as worded, one of them in the one-liner and the technical level |
| E2 | SOUND WITH FIXES (small) |
| E3 | OVERSTATED: every number is right; "needs an order or distinct rungs", the no-signal condition and "no per-frame order" are not what is proved |

Every fix is a wording fix. No number in any of the three is wrong.

## Recomputed by my own route (all agree)
- E3: E = (3/5, 4/5, 4/5, -3/5), marginals 0, S = 14/5. Order dependence, own rungs: 21/50, 12/25, 21/50 at E = 3/5, 4/5, -3/5.
  Shared sequence: 1/5, 1/10, 4/5. Grid counts for n = 1..5 as stated. Distant-setting weight 7/10, with values 4, 2, -2 on
  3/5, 3/10, 1/10. Two solutions on weight E^2. The clause (vi) intervals. Sigma self-adjoint, of square 1, exchanging the
  parties and fixing rho_u at five values of u.
- E1: the 1/2, 1/3, 1/5 table; the changes 12,10,6,8 / 6,4,4,6 / 4,4,4,6. Joint frequency for on_1 then on_2: (1,0) on
  96 and (0,1) on 160 of 256. Unconditional: both declared on 66.
- E2: 24 / 8 and 40320 / 48; the reflected-order differences 4,6,2,0; missing sizes {3,13} at n = 4 and 3 missing for
  n = 4..10; the bounds 3/16, 35/256, 6435/65536.

## Perturbations (two per check, all caught)
E1: sign of the value of e_j f_j; `<` to `<=` in the rule. E2: parity digit to OR digit; the counting threshold shifted by 1/8.
E3: u = -1/2 to -1/3; the second event reading x instead of y.

## E1: OVERSTATED

**1. "The symmetric extension alone gives the weights of (P)" is false.** It stands in the one-liner ("for which alone the
stored rule's frequencies are the weights of (P)"), the technical level ("only for the symmetric extension"), the Reading ("by
(i)(d) the weights of (P) are reproduced only then") and a check label ("only for the uniform weight": true, but the check
tests three values of t). The frequencies depend only on the weights of the strings, not on the rest of the state.
Counterexamples on two later rungs, with u_1, u_2 commuting, self-adjoint, of square 1 (e and e' made to commute by the parity twist):
- density (1/4)(1 + u_1)(1 + u_2): every string has weight 1/4, so the frequencies are exactly those of the rule; it is PURE,
  and u_1 has the value 1. It is not even.
- density (1/4)(1 + u_1u_2): even, every string of weight 1/4, u_1u_2 has the value 1. Not symmetric.

The pinned premises say this themselves: sharpness...@1 (iii), "Invariance under both sign changes is more than weight one
half", and state-of-a-new-rung...@1 (ii), the state with value 1 on e. What is true: among PRODUCT extensions, exact
frequencies on n rungs for every p force t = 1/2 on those rungs; in general they force only the uniform weight on strings.
(i)(d) itself computes three values of t and proves no "only".
Consequence for the Reading: purity of the later rungs does not exclude the selector's weights. It excludes the symmetric
extension, not the uniform weight. "They pull opposite ways" is true of the symmetric extension only.

Fix, one-liner: "exactly one extension is invariant under the later sign changes, the symmetric one, which gives every string
the same weight; the stored rule has the frequencies of (P) exactly when the strings read have the uniform weight, which the
symmetric extension gives and other extensions also give;". Technical: "The selector's frequencies are those of (P), to within
2^{-n}, when the strings have the uniform weight; among product extensions this is only the symmetric one." Reading: replace
"the weights of (P) are reproduced only then" by "among product extensions the weights of (P) are reproduced only then".
Add the pure example to (i)(d) or to the Reading.

**2. (iii)(b), last sentence, is false as worded.** "if Pi contains a symmetric extension it contradicts none that Pi allows":
the statement "rung l+1 has weight 1/3" is allowed by Pi and contradicted by the structure, whose state is symmetric. The
proof shows only the weaker sentence. Fix: "it contradicts none that holds for some symmetric extension in Pi". The first half
(conservative over Pi TOGETHER WITH "the later rungs are in the symmetric extension") is right. So the addition is not
conservative over Pi alone, and the levels below should say it. One-liner, after "(a conservative extension, no more)": add
"over those premises together with the symmetric state of the later rungs, where they allow it". Technical: the same.

**3. (iii)(e), last sentence, is false for the structure defined.** The structure reads n rungs per event. At n = 4 the record
(1,0) for on_1, on_2 has frequency 96/256 = 3/8 in one order and 80/256 = 5/16 in the other, against 9/25. The entity's own
check holds both rows. "Have the weights of (P) in either order" is true only as n grows (or reading until decided), and the
clause cited proves it only for the stored two-mode state. Fix: "That for two records on the stored two-mode state the declared
pairs have the weights of (P) in either order, exactly for unbounded readings and to within 2^{1-n} for n rungs per event, ...".
The citation of E3 is not pinned under `uses`: pin it, or move the sentence to the Reading. E3 does not pin E1, so there is no cycle.
Say once that at finite n the declared frequencies differ from p by less than 2^{-n}. That is a difference in outcome
statistics, and "no signature in any quantity computed from the state" does not cover it.

**4. The scope of "model of the stored premises".** What is shown: Pi is any class of STATES; the pair is (omega) and
(omega, s, kappa, R, order) with the same omega. Inside the scope: premises that are functions of the state. Outside:
- the indifference premise (said);
- the no-signal requirement of 18 November once a rung's value can be recorded (said, but see E3 point 2);
- premises on DYNAMICS. The Reading counts these as covered ("or on its dynamics"), but (iii) defines "about the state" as a
  function of the state. Fix: let Pi be a class of pairs (state, dynamics) and say that the selector changes neither;
- the stored vote, a stored result of status proved that says all branches are occupied. The pair does not "agree on every
  stored result", which attack item 6 asks for. The Reading admits it; the one-liner should too;
- whether the stored postulates together allow a symmetric extension at all is argued, not shown.

**Is it more than "adding data that nothing mentions changes nothing"?** Clause (iii)(a) to (c): no, and the entity says so at
the formal, technical and lay levels, the one-liner and the note. That labelling is good. The content beyond it is (i)(b), (c),
(ii), (iii)(d), (e): elementary and correct. The word "independent" without a qualifier must NOT go into the open-problem
record. Use: "independent of the stored premises that are conditions on the state; relative to the indifference premise, undecided".

**Thresholds and order of events.** Conditional in the formal, technical and one-liner levels, and correct (induction checked;
a repeated test repeats). The order of events is named as a datum at those three levels. The lay level names only orders of
reading: add "and, for several measurements, the order in which they are taken".

Ledger: "Transport-absent" stands only in the extraction note of E1 and E2; put it in the statement, as E3 does.

## E2: SOUND WITH FIXES
Proofs of (i) to (vi) checked line by line and correct, including the induction in (ii) and the use of p = 0 in (i).
Elementary, and said to be.
1. A "reading rule" is defined as a map from p to sets, but the second rule of (v) depends on the state and not on p alone.
   Add to the definition: "in (v) also a map from states of the system to sets".
2. "Exact" means the frequencies ceil(2^n p)/2^n of the stored rule, not the weights p. Where the Reading says "exactness fixes
   the rule", add "(exactness is relative to the stored rule's rounding; a rule that rounds down is as close to p)".
3. The ledger label, as above. Hewitt-Savage is flagged as from memory and is used in no clause: fine.

What it settles: given an actual uniform string, R_y and R_G are two rules with the same state, string and frequencies that
declare different outcomes. For (B) in the form of the stored element this is a genuine pair of models, not a triviality.

## E3: OVERSTATED

**1. "The selector needs an order of events or an assignment of distinct rungs" (technical, lay, note) is not proved, and is
false without covariance.** Counterexample: one shared reading z, cut at (1+E)/4, 1/2, (3-E)/4 into (+,+), (+,-), (-,+), (-,-),
the pair written (A's outcome, B's outcome). It has the exact weights of (P) at all four settings, one sequence of rungs and no order
of events; it uses only the names of the parties. What (v) proves: no rule on one shared reading is covariant under the
exchange AND has the weights. Fix, technical: "So a selector covariant under the exchange of the parties cannot read one shared
sequence; it needs something that tells the two events apart: an order, distinct rungs, or a fixed labelling of the
parties." Lay: "either an agreed order of far-apart events, or a fixed allotment of switches to each event, or some other fixed
way of telling the two events apart". The Reading (c), last sentence, likewise. The formal (v) and the one-liner's "an exchange-covariant rule needs distinct
rungs per event" are right. (v) defines its covariant rule only at settings (i,i) but claims "the weights of (i)": add
"the same formula with E_{ij} serves at every pair of settings, E_{12} = E_{21}".

**2. The no-signal condition is too weak.** Reading (e), the technical level, the lay level ("unreadable until used") and E1's
Reading ask only that no record of a rung exist BEFORE the event. Clause (vi) does not depend on when y is learned: if B reads
its own rungs AFTER the event, still spacelike to A, then for y in [4/5, 9/10) at j = 1 its outcome + has weight 0 or 1/2
according to A's setting, and a signal passes. The condition must be: no record of an event's rungs, before or after. This
sharpens the tension with "the occupation context is the level of facts", since freshness does not help. Fix (e): "it is met only if no
record of the rungs an event reads is available to its party, before the event or after it"; lay: "so the switches must stay
unreadable, before and after they are used". The one-liner ("a record of an event's own rungs would make...") is right.

**3. "No Lorentz-invariant or per-frame order exists" (one-liner) is wrong as worded.** Clause (iv) itself says that one unit
timelike u orders every pair with u.v nonzero. What fails is an order invariant under the group, and each event using its OWN
frame. Fix: "no order is invariant under the restricted Lorentz group, and ordering each event by its own frame fails".
Reading (c), "as observer data it fails by (iv)": replace by "as the data of each event's own observer it fails by (iv); one
frame for all events would order them, up to ties, and is a datum the store does not supply".

**4. (ii)(a) is false on n rungs, although the definition of "weight" covers that case.** At E = 3/5, n = 1, A first: (+,+) has
frequency 1/2 (not 2/5) and b = + has 3/4; B first, b = + has 1/2. At n = 4: 17/32 against 1/2. So at finite n even one
party's marginal depends on the order. Fix: open (ii)(a) with "On the unit square (unbounded readings)" and add "with n rungs
per event these hold to within 2^{1-n}, and one record's frequency differs between the two orders by 1/(2N)".

**5. The hypothesis of (iii).** "Any deterministic rule with these weights depends on the distant setting on weight at least 2/5"
(technical, Reading) needs "whose reading is distributed independently of the settings", as the formal level says. Add it.

**Is "(B) refuted in its one-event form" a refutation from stored content?** It is Bell's theorem in CHSH form, proved in full in
(iii), applied to a stored state under the hypothesis (P). It is labelled as restated prior art in (iii), the Reading, the
technical and lay levels and the note. The one-liner is the only level without the label: write "applied event by event it gives
S <= 2 (Bell's theorem)". It does not refute (B) as the open problem words it: "the system" can be the pair, and then a joint
rule declares by values of the system's own state. It refutes only the reading "each party's record by its own marginal weight". The
Reading says nearly this; the open-problem record must not say "(B) refuted".

**The verdict on (C), and more than two records.** Two records suffice to show that the order is not a function of the state, and
a larger set contains two. For m > 2 commuting records nothing is proved here; the positive part (weights of (P) in any order)
follows from the chain rule omega(F_m) = product of the conditional weights, with one independent unbounded reading each. E1's
note lists it as not done: a one-line proof there would close it. Records that do not commute are not covered. (C) in the open
problem is the order of READING RUNGS; E3 is about the order of EVENTS. They are different data, and Reading (d) runs them
together ("premise (C), an order of reading, is excluded for spacelike events"): write "an order of events". What bears on (C)
as worded is E2 (ii), (vi) and E1 (iii)(c), (d).

**Does anything rest on the wording of the indifference premise?** Yes: Reading (d) of E3, the admission of the string in E1, and
the claim that clause (G) is typicality. All are labelled argued, or a decision. None is a proof, and none may be recorded as one.
Quotation check: step (3) of the slow-shadow theorem (version 8) and (P-ii) say what E3 says they say. The count of 79
postulates in E1 is right; I did not re-read all 79.

## The success clause of op.outcome-selector-premises, premise by premise

| premise | derived | refuted | two models | clause met? |
|---|---|---|---|---|
| (A) actual, typical, fresh, independent string | no | no | yes, relative to premises that are conditions on the state (conservative extension) | NOT in full. The one stored premise that bears on it, indifference, lies outside the pair and on its face goes against a string; whether to admit the string is a maintainer's decision. Uniform weight and independence follow only if the later rungs are given a symmetric (or another uniform) state, which nothing stored does |
| (B) the sign rule is a law | no | only the event-by-event reading on entangled pairs, under (P): Bell | yes: R_y against R_G over one state and one string (E2 (iii), E1 (iii)(c)) | Met in the restricted sense: the stored rule is independent of the premises on the state, and also of (A) with the weights of (P). Not met relative to indifference |
| (C) an order | no | no | yes: kappa against kappa', and the two orders of events, over one state | Met in the same restricted sense; moreover an order of reading is not needed for selection (counting rule), so (C) belongs to the stored rule and not to selectors as such. Its exclusion by indifference is a reading of wording |

The problem should stay OPEN, narrowed to one question: does the indifference premise, as the maintainer means it, admit a string
(with its rule, allocation and orders) as a datum? Neither "independent" without qualification nor "settled" is supported.

## Overlaps
E1 (iii)(c), (d) reuses E2 (iii), (iv), with citation. E1 (iii)(e) and E3 (ii) treat the same construction, one on n rungs
and one on the unit square; that mismatch is the source of E1 point 3 and E3 point 4. No contradiction once those are fixed.

# Second pass

The three folders as they now stand; findings/ and work/ still not read. `tp.checkone`: 7/7, 6/6, 7/7. New numbers recomputed in
`RS/own2.py`. Three perturbations of the new check code (3/8 to 5/16; a cut of the labelled rule; u_2 replaced), all caught.

| entity | verdict |
|---|---|
| E1 | SOUND WITH FIXES: four wording fixes; the theorem is now right as stated |
| E2 | SOUND |
| E3 | SOUND WITH FIXES: three wording fixes; one of them is an error in the wording I proposed in the first pass |

## New numbers (all confirmed)
- 3/8 (96/256) with on_1 first and 5/16 (80/256) with on_2 first, against 9/25; errors 3/200 and 19/400, both below 2/16.
- Second event's first outcome: 3, 10, 36, 136, 528 of N^2 for n = 1..5, at E = 3/5, 4/5 and -3/5. At n = 4, E = 3/5: 104, 24, 32, 96.
  Every pair frequency is within 1/(2N) of its weight and never equal to it. This bound is sharper than the 2^{1-n} I gave.
- Labelled one-reading rule: interval lengths equal the joint weights at all four settings (2/5,1/10,1/10,2/5; 9/20,1/20,1/20,9/20
  twice; 1/10,2/5,2/5,1/10).
- E1 (i)(d): the pure and the even non-symmetric states and their proof are right, as is the converse (uniform weight from p = m/2^n and
  (m+1)/2^n). E1 (iii)(f): the product formula, the bound m 2^{-n} and the order independence of omega(F_m) are proved.

## E1 against the first report
1 (symmetric alone): fixed at every level, in the proof, the check label and coverage.yaml. 2 (conservative over Pi with the symmetric state): fixed at every level.
3 (finite n): fixed, now clause (f); the citation of E3 has moved to the Reading. 4 (dynamics, vote, satisfiability, indifference): fixed.
Lay order of events: fixed. Ledger: fixed. Remaining:

1. **Not applied: the no-signal condition.** The Reading still asks only that no record exist BEFORE the event. Replace "if a record of a rung's value could exist
   before the event that reads it, the weight of an outcome given that record depends on a distant setting" by "if a record of the
   rungs an event reads is available to its party, before the event or after it, the weight of the outcome given that record depends on a distant setting".
2. **Dangling reference in the Reading.** The inserted sentence on (P-ii) now stands before "Relative to it the two ways of writing the model fare
   differently", so "it" points to the entangling-phase premise. Write "Relative to the indifference premise the two ways ...".
3. Reading: "differs from its weight by less than 2^{-n} and is not equal to it": false when 2^n p is an integer (p = 1/2, 0, 1). Write "and is in
   general not equal to it".
4. Extraction note, "Not done: the weights of the declared records for more than two events": clause (f) now does this. Delete the item.

## E2 against the first report
All three points applied. (ii) and the Reading say what exactness is relative to; the one-liner excludes the indifference premise. No new claim is wrong.

## E3 against the first report
1 (order or distinct rungs): formal (v) and the one-liner fixed, but see below. 2 (no signal, before or after): fixed in the Reading, technical, lay, note and
proof. 3 (per-frame order): fixed at every level. 4 (n rungs): fixed at every level. 5 (independence of settings): fixed. Bell is
labelled in the one-liner. Order of events and order of reading are separated. Title changed, consistent with the content. Remaining:

1. **Technical and lay: "a selector covariant under the exchange ... needs ... an order, distinct rungs, or a fixed labelling of the
   parties".** The technical wording is mine and it is self-contradictory: a rule that uses a fixed labelling is NOT covariant, as (v) itself says. The lay sentence ("A
   recipe that treats the two sides alike therefore needs ... simply naming the two sides") has the same fault.
   Technical: "So a selector covariant under the exchange of the parties cannot read one shared sequence. A selector with these weights that does read one uses something
   outside the reading that tells the two events apart, for example an order or a fixed labelling of the parties; with distinct rungs for each event a covariant one exists."
   Lay: "A recipe that reads one row of switches for both therefore needs something extra that tells the two sides apart, such as an agreed order of far-apart events or simply a name for
   each side; if each side has its own switches, a recipe that treats the two alike exists." Then: "The series stores none of these."
2. Formal (v), last sentence: "by something outside the reading, an order of the events or a fixed labelling of the parties" reads as exhaustive, which is not
   proved. Insert "for example" before "an order".
3. Reading (b): "a datum of the sequential selector that the stored results neither supply nor exclude" goes further than its premise and sits badly with (d). Write "that
   the stored weights neither supply nor exclude".

E3 has no coverage.yaml, while E1 and E2 have one: for the orchestrator to decide.

## The two global checks
- "(B) refuted": no sentence says it. E3 says in terms that (B) as worded is not refuted, and credits the exclusion of the event-by-event reading to Bell.
- "independent" unqualified: none found. In E1 every use about the premises names "taken with the symmetric state of the later rungs" and leaves indifference undecided.
- Scope "two commuting records on one state": in E3 at the formal Reading (Scope, (b), (c), (d)), technical, lay, one-liner, proof and note. E1 states its order-of-events result
  for m commuting events on one state; it proves that, so the wider scope is right there.

The table of the first report on the success clause stands unchanged: (A) not met in full, (B) and (C) met relative to premises on the state only; the problem stays open.
