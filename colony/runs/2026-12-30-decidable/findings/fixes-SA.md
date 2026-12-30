# fixes-SA: fix round on the two SA entities (referee report verify/RS.md)

Gates run in this round: `python3 colony/runcheck.py` on both check files (7 of 7 and 6 of 6 pass) and
`python -m tp.lint` on both (0 errors, 0 warnings). check4: pending (orchestrator). Mutation test: pending
(orchestrator). No rebuttal: every point of the referee is accepted.

## E1 synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs (OVERSTATED)

1. "The symmetric extension alone gives the weights of (P)": false, withdrawn on every level.
   - formal (i)(d) restated: the weight of the declared set is a function of the weights of the strings read
     and of nothing else in the state; it is ceil(2^n p)/2^n for every p exactly when every string read has
     weight 2^-n (proved, two lines); among PRODUCT extensions exactly when t = 1/2 on the rungs read (proved);
     and two extensions that are not symmetric have it: density (1/4)(1 + u_1)(1 + u_2), pure and not even,
     and (1/4)(1 + u_1 u_2), even, with u_1 = e_a, u_2 = f_a e_a e_b (the referee's counterexamples, stated
     for an even floor state so that the product is a state).
   - one-liner, technical, lay, Reading ("Premise (A), part by part"): the referee's wording.
   - Reading, "pull opposite ways": now said of the symmetric extension only, with the sentence that purity
     excludes the symmetric extension and not the uniform weight on strings.
   - check: the label no longer says "only"; the function now builds both counterexamples in Cl(4,4) and
     verifies that they are states (self-adjoint, non-negative on a sample of x x^dagger), restrict to the floor
     state, give every string weight 1/4 independently of the floor, are not invariant, one sharp on an atom
     and not even, the other even, and that the stored rule has its frequencies on them; and that for product
     extensions the ratio of two string weights is t/(1 - t). coverage.yaml says the check shows no "only".
2. (iii)(b), last sentence: restated to "contradicts no statement about the state that holds for some
   symmetric extension in Pi", with the explicit sentence that the addition is conservative over Pi TOGETHER
   WITH the symmetric state of the later rungs and not over Pi alone, and the referee's example (rung l+1 of
   weight 1/3). One-liner and technical level say "over those premises together with the symmetric state of
   the later rungs, where they allow it". Proof of (b) extended by the third sentence.
3. (iii)(e), last sentence: removed. New clause (iii)(f), proved in the entity: the sequence x is declared
   with frequency prod q_k, within m 2^-n of the weight omega(F_m) (for one event within 2^-n of p); the weight
   does not depend on the order of events, the frequency at n rungs does: 96 of 256 (3/8) with on_1 first
   against 80 of 256 (5/16) with on_2 first, weight 9/25. Both numbers, the two errors 3/200 and 19/400, the
   bound 2/16 and the product form of the counts are pinned in the check. The pointer to the sibling entity
   (weights exact for unbounded readings, two records on the stored two-mode state) is moved to the Reading,
   so no clause rests on an unpinned citation. The Reading now says once that at finite n the declared
   frequencies differ from the weights, a difference in outcome statistics that "no signature in any value"
   does not cover.
4. Scope.
   - dynamics: Pi is now a class of pairs (state, dynamics); a selector structure contains no dynamics and
     changes none (formal, proof, technical, one-liner).
   - the vote: the one-liner and the Reading say that the pair does not agree on the stored vote's clause that
     all branches are occupied.
   - whether the stored postulates together allow a symmetric extension is said to be argued, not shown.
   - the indifference premise: said on every level to lie outside the pair; "relative to it, undecided".
5. Lay level: now says that the odds at each measurement are those given the results already picked, that
   the order of the measurements is one more assumed fact, and that with finitely many switches the odds are
   close to the usual ones, not equal.
6. Ledger: "Transport-absent" is now in the Reading (formal level) and the one-liner.
7. Bridge note (S): the Reading cites clause (P-ii) of the entangling-phase premise as a datum of the kind an
   order of events is. Clause (G) as the typicality clause was already there.
8. "independent" is nowhere unqualified: each use is "of premises that are conditions on the state and its
   dynamics, taken with the symmetric state of the later rungs", or is the statistical sense (independent of
   the floor).
Title unchanged (it names the construction and claims nothing). Status proved kept: clauses (i) to (iii)
are proved in the entity as now worded; the Reading is argued and says so.

## E2 synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them (SOUND WITH FIXES)

1. Definition of a reading rule: added that in clause (v) the word is also used for a map from states of the
   system to sets of strings.
2. Exactness: the definition and clause (ii) now say that it is relative to the stored rule's rounding
   upwards and is not equality with p (a rule that rounds down is as close to p); the one-liner says
   "frequencies in the stored rule's rounding".
3. Ledger: "Transport-absent" in the Reading and the one-liner. A sentence added that nothing is said
   relative to the indifference premise.
No change to the proof or the check.

## Corrections to my findings file (attack-SA.md), which I leave as written

- Section 6, verdicts: every "independent by models" there means "independent of the stored premises that are
  conditions on the state (and its dynamics), taken with the symmetric state of the later rungs; a
  conservative-extension statement; relative to the indifference premise, undecided".
- Section 5, item (3): "the selector's frequencies are the weights of (P) only for t = 1/2" holds among
  product extensions only; the uniform weight on strings is what is needed, and non-symmetric extensions
  have it.
- Unexpected link 6 ("no signature in any value") stands for values; at finite n the declared frequencies
  differ from the weights by less than 2^-n, which is a difference in outcome statistics.
- "Proposed text for the open-problem record": replace "the three premises are independent by models" by
  "the three premises are independent of the stored premises that are conditions on the state and its
  dynamics, taken with the symmetric state of the later rungs (a conservative extension); relative to the
  indifference premise the question is undecided"; replace "the selector's frequencies are the weights of (P)
  only for it" by "the stored rule has the frequencies of (P), to within 2^-n, exactly when the strings read
  have the uniform weight, which the symmetric extension gives and other extensions also give"; and replace
  the proposed status by the referee's: the problem stays OPEN, narrowed to one question, whether the
  indifference premise as the maintainer means it admits a string (with its rule, allocation and orders) as
  a datum. "Settled" is withdrawn.

## Decisions for Leon: changes

- Decision 1 is reworded: it is no longer "close the problem". The pair of models decides nothing relative
  to indifference; the question for Leon is whether indifference admits the string, its allocation and its
  orders as registered data. Until he answers, the record says "open, narrowed". My recommendation is
  unchanged (do not admit them; keep the no-collapse stance), and it is a recommendation about a premise,
  not a consequence of the two entities.
- Decision 4 (scope of (U)) is weakened: purity read beyond the rate model excludes the symmetric extension
  of the later rungs, not the uniform weight on strings, so it does not by itself exclude a selector.
- Decisions 2, 3, 5 unchanged.

## Second pass (referee RS, section "Second pass"): E1 only, four wording fixes, all applied as worded

1. Reading, no-signal sentence: now "if a record of the rungs an event reads is available to its party, before
   the event or after it, the weight of the outcome given that record depends on a distant setting"; the
   further clause the model needs ("no such record exists") therefore bars records before and after.
2. Reading: "Relative to it the two ways ..." now reads "Relative to the indifference premise the two ways
   ...", so the reference no longer falls on the entangling-phase premise.
3. Reading: "and is not equal to it" now reads "and is in general not equal to it" (equal when 2^n p is an
   integer).
4. Extraction note: the item "the weights of the declared records for more than two events" is deleted from
   "Not done"; clause (iii)(f) covers it.
No change to the formal clauses, the proof or the check. Gates this pass: runcheck 7 of 7 pass; tp.lint 0
errors, 0 warnings. check4: pending (orchestrator). E2: no change (SOUND).

## Final gate (store check, layers 1 to 3): two warnings removed

- W215 (both entities): proof-main.tex now cites the pinned premise tower.ladder-pairs-satisfy-car-vectors by
  \claimref at the step where the ladder pairs are used (E1: the Setting, where on and off are written through
  the pairs; E2: clause (iii), where the element of the reflected-order rule is built from them).
- W222 (E2): the product and the sum in the proof of (vi) used the index letter i, which the scanner reads as
  a bare unit in "1/(2i)"; the index is renamed r. No outside_ga declaration.
Gates: galang.scan empty on both; runcheck 6 of 6 and 7 of 7; tp.lint 0 errors, 0 warnings; the store check
(layers 1 to 3) prints no W or E line for either entity.
