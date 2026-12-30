# Maintainer M3, run 2026-12-30-decidable: decisions D9, D10, D11

Model: Claude Fable 5.2. Gate lock 1. No git state changed, nothing spawned, store/open_problems.yaml untouched
(text for it is in records-M3.md). Labels below: proved / computed / argued as in the entities.

## Entities changed

| entity | version | what |
|---|---|---|
| neutrino.h-second-stage-hierarchical | 1 -> 2 | D9: restated as a region (all four levels); the 28 December note replaced |
| pred.neutrino-mass-sum-floor | 4 -> 5 | restated under the region; value and kill condition unchanged |
| synthesis.georgi-jarlskog-weight-free-on-the-stored-relations | 1 -> 2 | casualty: its audit of (H) holds for the inequality only (statement and proof) |
| dark-matter.premise-mirror-deposit-thermal-in-conserved-charges | 1 -> 2 | D10, D11 in the supporting paragraphs; premise, scope value 2e-3 and refutation unchanged |
| neutrino.rank-one-seesaw-ordering-sum-double | 9 kept | dated note in the technical level |
| synthesis.no-120-excludes-hierarchical-second-stage | 2 kept | pointer note in the technical level |
| pred.no-neutrinoless-double-beta | 2 kept | dated note in the technical level |
| synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120 | 1 kept | technical level and record: the decision; formal untouched |
| synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term | 1 kept | technical, one-liner, record: convention and no claim; formal untouched |

Tool fact that shaped this: `tp check` (E206) treats ANY change to the formal level as substantive, so a dated
note in the formal level cannot keep the version. Where the brief said "version kept" the note is in the technical
level and the formal level is byte-identical to HEAD. The mirror premise had to go to version 2 because the
"1.7e-3" sentence is in its formal level.

## The region as now stated (D9)

Premise (H): the lepton sector is a point of R_H, the set of parameter points (a0, a1, a2; b0, b1, b2; rho = M3/alpha)
of the real texture with no 120 that fit the stored windows in normal ordering (one single analysis) and have
lightest mass at most 0.1 meV at every admissible scale. Threshold unchanged. Measure of the breaking: the operator
norm ||B||, chosen because the stored wording named no measure (only the unstored figures of 24 and 28 December used
|b0|); |b0| is quoted beside it.

- Exact (the only exact content): ten certified points, SIX inside the region ((iv)(a) to (f); rho = -489/25,
  -4691/1000, -20299/500, 10^4, 10^3, 158991) and FOUR fitting points outside it (2.7 to 2.9 meV on the stored
  charged branch, 25.8 to 26.0 meV, above 47.5 meV, and the inverted point with the phase range set aside);
  the massless locus D = 0; the one bound for rho > 0. "Ten points of the region" in the brief is not right: six.
- Computed, not certified, said so at every level: extent and boundary. rho < 0: found from -4.6 to -10^6; smallest
  ||B|| 0.53 (rho near -46), 0.40 (|rho| <= 10^4), 0.041 (<= 10^6); smallest |b0| 0.057, 0.021. rho > 0: none with
  ||B|| <= 1 and rho <= 10^3 (smallest lightest mass there 0.15 meV); ||B|| 0.41 for rho <= 10^4, 0.042 for <= 10^6.
  b0 > 0 only for |rho| above 3e4. No point on the stored charged branch.
- Three figures I read from the attacker's sample (work/QA, 654807 rows, 615008 inside one analysis) and which are
  not in the new entity's record: 1900 sampled points have lightest mass <= 0.1 meV; the least ||B||^2 |rho| over
  them is 4.60; the charged-lepton curves have a0 in [-0.2537, +0.0014] (two curves carrying all 1900) and
  [0.2847, 0.2863] (stored branch, 15396 fitting samples, all with rho < 0, smallest lightest mass 0.727 raw,
  0.66 refined). They are recorded in the premise's maintainer note as such.
- Refutation now: a lightest mass above 0.1 meV (registered form: the kill condition of the mass-sum prediction);
  confirmed inverted ordering or a leptonic phase away from 0 and 180 degrees (either takes the sector off the
  texture); inside the series, a result that requires a 120 or a complex second stage, or (as far as the computed
  extent is right) one that fixes the stored positive charged branch or 0 < M3/alpha < 10^3 at ||B|| <= 1.

## Candour: what D9 costs

D9 was chosen against the recommendation. Applied faithfully it does the following.

1. It folds the texture into (H). Version 1 was an inequality on the spectrum. Version 2 presupposes real second
   stages, no 120, the first stage along E in both sectors and M_R = alpha Pi + M3 J/3. Consequences: under (H)
   sin(delta_CP) = 0 (so pred.leptonic-cp-trivial is now a co-condition of (H)), and the "hull without the
   real-breaking assumption" of the double-beta prediction is a case outside (H).
2. "Commits to delta_c < 0" is not quite what the data say. Certified: a0 < 0 at the six points. Computed: every
   sampled point of the region has a0 <= +0.0014, and 117 of 1900 have 0 < a0 <= 0.0014. So what is computed is
   "not the stored branch +0.286" and "negative or negligible", not "negative". The premise says exactly that.
3. The second stage is not small anywhere in the region (||B||^2 |rho| > 4 certified at six points, >= 4.6 on the
   sample). The perturbative reading of "hierarchical second stage" is gone, and the title of (H) is now a name only.
4. M3/alpha = 66 is outside the region (computed: negative and <= -4.6, or positive and above 10^3 at ||B|| <= 1).

### Stored users of the positive branch (delta_c = +0.286) or of its instance (M3/alpha = 66)
None of these becomes false: each is a statement at its own texture or a conditional. What changes is that none
describes a point (H) allows. Not owned unless marked; left as they stand.
- synthesis.theta23-at-s3-s2-direction@3: the whole result is at delta_c = 0.286, alpha, M3 > 0, no second stage;
  instances M3/alpha = 66 (|U_tau3|^2 > 0.96), 176 (peak, 0.240 to 0.241), 469.5 (0.55 to 0.58), 530.7 (0.50 to
  0.55), 45.3. On that charged branch the sample has no fit with rho > 0 and lightest mass >= 0.66 meV with rho < 0.
- neutrino.breaking-relation@3: instance delta = 0.286, M3/alpha = 66 (ratio 0.168 to 0.172 against 0.267) in the
  proof and the check. Mathematics unaffected.
- note.neutrino.branch-m-3 (the paper's branch remark): "this paper takes the branch alpha << M3", delta_c = 0.286,
  M3/alpha about 66, the pair N_perp near 9e12 GeV (5.1e9 at the bottom of (U)). Outside the region. Its warning
  that alpha of order M3 "would void the second-order language and the analogy behind (H)" now describes part of the
  region (rho from -4.6).
- neutrino.r-descent-reheats-below-lower-heavy (Premise (R)): "T_desc <= alpha ... alpha nearly two orders below
  M3 on the branch taken". Under (H) |alpha| = |M3|/|rho| with rho <= -4.6 or rho > 10^3: from 0.22 |M3| down to
  10^-6 |M3| on the sampled domain. The premise still reads, but its scale is no longer M3/66.
- synthesis.seeding-remainder-excludes-perturbative-pati-salam, clause (iii): arithmetic with T_desc <= M3/66.
  (M3/|rho|)^4 is 1.9e-5 of (M3/66)^4 at rho = 10^3 and 4.2e4 times it at rho = -4.6. True as a conditional on 66.
- synthesis.one-type-second-stages-are-twins (proof remark): "theta23 fixes delta_c = +0.286, so the question is
  open on that branch"; its own exploration already found fits at delta_c < 0. Moot under (H), not false.
- synthesis.solar-angle-light-plane-sum-rule (record: exploration at delta_c = 0.286),
  synthesis.circulant-charged-leptons-excluded-with-real-neutrino-sectors, synthesis.residual-s2-decouples-first-family-from-ckm-and-pmns,
  synthesis.series-family-structures-give-no-lopsided-second-stage, families.skeleton-rank-one-plus-ordering-shift,
  note.neutrino.setting-machine-verification: use c(J + delta_c E) for either sign or 0.286 as one instance; no
  clause depends on the sign.
- store/open_problems.yaml, op.second-order-breaking: text in records-M3.md.

### Results "at the breaking lemma's order and under (H)"
synthesis.no-120-excludes-hierarchical-second-stage (pointer added), synthesis.solar-angle-light-plane-sum-rule,
synthesis.complex-neutrino-stages-keep-the-solar-sum-rule (v), synthesis.series-family-structures-give-no-lopsided-second-stage (v),
synthesis.residual-s2-decouples-first-family-from-ckm-and-pmns (iii), the note in the Cabibbo result. They take the
INEQUALITY of (H) as a clause hypothesis, so they stand; they now describe a regime with no certified and no sampled
point of the region. The title "Without a 120 the solar angle excludes Premise (H)" reads as a contradiction of the
stored premise unless "at the breaking lemma's order" is added; I left the title (pointer only was mine).

### Casualties, with what I did
- synthesis.georgi-jarlskog-weight-free-on-the-stored-relations (proved). Said: the diagonal model satisfies every
  postulate of the cone, Premise (H) among them, and (H) is a statement about the neutrino matrices alone, unchanged
  by h_mu. Under version 2 of (H) both fail: the diagonal model (M_R = diag(100, 1000, 1000)) is not a point of the
  texture, and (H) now constrains M_e, which h_mu moves. Smallest change, applied (owned: in the cone of (H), its
  statement depends on the wording): clause (iv) and three proof sentences say "the inequality of (H)", a note says
  the restated premise is not covered. Version 2, restatement. Whether the 126 weight is free given the restated
  (H) is open (attack item (f) in records-M3.md).
- neutrino.rank-one-seesaw-ordering-sum-double (proved). Clauses (2), (3) use only the threshold and stand. Clause
  (1) excludes inverted ordering "by rank plus the smallness of the breaking, not by fit": true as stated, but it
  does not reach the region, where the breaking is not small; there normal ordering is definitional and inverted
  ordering is excluded by the stored 3 sigma range of delta_CP (a certified inverted point exists with that range
  set aside, at ||B|| about 0.65). The embedded premise is the paper's wording and is left; a dated note says all
  this in the technical level. Version kept.
- The new entity's past cone contains (H) through its pin of the rank-one proposition (used for two splitting
  windows only), and (H) version 2 is defined by reference to the new entity. There is no derivation cycle (a
  postulate has no edges), but the store will list the result that defines the region as "holding given (H)".
  The repair is the one the attacker asked for: import the two splitting windows as a Fact. Not mine to create.

### Predictions
- pred.neutrino-mass-sum-floor (4 -> 5). Predicted, exactly: under (H) the sum is at least the floor
  sqrt(Dm21) + sqrt(Dm31), 58.0 to 59.3 meV over the stored windows, and exceeds it by at most about 0.1 meV
  (0.1007 meV at m1 = 0.1 meV); normal ordering. Number unchanged. Kill condition unchanged (below: two independent
  combinations at three sigma with w = -1 held, decision of 29 December; above: a sum meaningfully above the floor
  or m1 above a few meV; or confirmed inverted ordering). Changed: the premise named; the ground of normal ordering
  (the region's definition and the 3 sigma phase range, not rank and smallness); what a failure above refutes (the
  region, not the texture: certified fitting points have sums 61.3 to 62.6, above 109.0 and above 165.0 meV); the
  prediction does not depend on the uncertified extent, only on the threshold and on non-emptiness (certified).
- pred.no-neutrinoless-double-beta (note, version kept). Stored: 1.3 to 1.7 meV or 3.5 to 3.9 meV, hull 1.3 to 3.9.
  Those ranges were computed for sin^2 theta12 in (0.295, 0.319), narrower than the windows that define the
  region. Float evaluation at the six certified points (mine, computed, not certified, not stored as a result):
  3.43 to 3.50, 3.48 to 3.52, 3.50, 3.48, 3.42 meV at five and 1.24 to 1.26 meV at (b); so the five are
  at or just below the stored lower end 3.5 and (b) is below both 1.3 and the hull. No effect on "no signal at next-generation reach".
  For interest, outside (H): the same evaluation gives 27 and 16 meV at the two heavy certified points and 0.23 meV
  at the stored-branch point.
- pred.leptonic-cp-trivial: untouched. It is now a co-condition of (H).

## D10 and D11
- The store's convention: separately conserved lepton flavours (7821/6734, 1221/922); 869/994 and 407/406 named as
  the equilibrated-flavour values. Said in the premise (formal, technical) and in the new entity (technical,
  one-liner, record). Stated as adopted, not derived: nothing stored shows whether the mirror's lepton flavours
  equilibrate among themselves before its freeze-out.
- "1.7e-3" replaced by the range found, labelled argued: unbroken phase only above 1.78 to 1.83e-3, any conversion
  only above 1.3 to 1.5e-3, with the first-order origin of the old figure in a note. Scope sentence added: below
  the scope the series makes no claim. The lay level of the premise said the conversion "does not happen at all"
  below two thousandths; corrected.
- Casualties: none. No stored result uses either slope or the 1.7e-3, and the three mirror-share results already
  assert the share only above about 2e-3.

## Dependants to repin (content unchanged in all)
- (H)@1 -> @2: neutrino.rank-one-seesaw-ordering-sum-double (assumes), pred.neutrino-mass-sum-floor (assumes),
  pred.no-neutrinoless-double-beta (assumes). Repinning the rank-one proposition changes its derivations, so it will
  itself go to version 10 and its five users follow.
- mirror premise @1 -> @2: dark-matter.mirror-share-assembled, dark-matter.mirror-share-one-how-fragile,
  dark-matter.mirror-tower-copy-one.
- synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope carries a table
  of postulate versions as read (H at 1); its check is one-sided (version not below) and still passes.

## Checks
- runcheck on the five touched entities with a check file: all functions pass. tp.lint on all nine: 0 errors,
  0 warnings.
- tp check, layers 1, 2, 3, lock 1: 6 errors, 0 warnings, none on my entities. All six are E206 (formal level
  changed without a version bump) on M4's entities: hawking.joint-j3-s-wave-reduction, hawking.premise-i-interface-identification,
  one-relation.imported-indifference-instrument, scrambling.indifference-structural-premise-series,
  synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional, synthesis.imported-euler-class-of-oriented-vector-bundles.
  The check does not report stale pins at these layers.

## For Leon
1. The stored perturbative instance (delta_c = +0.286, M3/alpha = 66; theta23 result, branch remark, Premise (R)'s
   "alpha", the seeding clause with M3/66) is outside (H) as restated. Decide whether those entries get dated notes,
   and what Premise (R) means while M3/alpha is free on the region.
2. The double-beta ranges: recompute over the region's windows (they move by up to about 0.1 meV at the certified
   points), or leave them tied to the narrower angles.
3. Title of synthesis.no-120-excludes-hierarchical-second-stage.
4. The 126 weight given the restated premise: open.
5. Import the two splitting windows as a Fact, so the result that defines the region stops being listed as
   holding given (H).
6. The certified boundary, and the sign of a0 on the region, stay open items (records-M3.md, item 7).

# Fix round after referee RM3 (same day)

## The error, mine
Version 2 of Premise (H) as I first wrote it was wrong in (C2), the Refutation, the technical level, the one-liner,
the amendment and the maintainer note. R_H is defined with no limit on ||B||; the sampling had the limit ||B|| <= 1;
I dropped that limit when I wrote that the region, as computed, excludes the stored charged-lepton branch +0.286 and
the stored M3/alpha = 66. The same error is in this file above: withdrawn are item 2 ("what is computed is 'not the
stored branch'") and item 4 ("M3/alpha = 66 is outside the region") of "Candour: what D9 costs", the sentence "none
describes a point (H) allows" over the list of stored users, the Premise (R) line "rho <= -4.6 or rho > 10^3" (true
only at ||B|| <= 1), and "ten certified points". Correct statement: as defined, (H) does NOT commit the series to the
negative charged-lepton branch and does NOT exclude M3/alpha = 66; both hold only at ||B|| <= 1 and only as computed.

## The counterexamples, rechecked and stored
Rechecked in exact rational arithmetic with the stored check's own `observe` (script /tmp/m3b/recheck.py, not kept):
- P1 = (35821/125000, -21127/500000, -20587/10^6; -1921469/500000, 390047/500000, 94019/100000; -3): both
  normal-ordering analyses; squared sines 0.285500, 0.500091, 0.023241; charged ratios 0.004838, 0.059570;
  lightest mass at most 0.0698 meV at every admissible scale; 4.27 < ||B|| < 4.28; ||A|| < 0.29; a0 = 0.286568 with the
  charged-lepton eigenvalue signs of the stored-branch point; sum 58.28 to 58.68 meV.
- P2 = (-252843/10^6, -7087/500000, 769/200000; -95441/100000, 18813/50000, 471707/10^6; 66): first analysis only;
  0.276321, 0.430808, 0.023609; 0.004830, 0.059591; lightest mass at most 0.0881 meV; 1.32 < ||B|| < 1.33; a0 < 0;
  sum 58.97 to 59.16 meV.
Both confirmed. Added to synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120 as clause (vii), with a
seventh check function `check_instances_at_most_a_tenth_of_a_millielectronvolt_beyond_norm_one` (six-decimal pins of
all five dimensionless observables, the mass bounds, norm brackets, a0, rho), a proof paragraph, and the technical,
one-liner and record brought into line. Version stays 1 (new in this pull request). The referee's third point (rho = 40)
is not stored. runcheck 7 of 7, tp.lint clean, `python -m tp.mutants` exit 0 (new function: 2 of 8 sampled
perturbations survive, both loosenings of one-sided bounds; the other functions as before).

## Fixes applied (referee's numbering)
1. neutrino.h-second-stage-hierarchical, still version 2. Definition untouched (no limit on ||B||; putting one in is
   the owner's choice). (E1): the two points of (vii) added; "twelve certified points, eight inside, four outside".
   Computed section: a sentence that every item is at ||B|| <= 1, the limit written into the items on the sign of
   rho, of b0 and on the stored branch, the cap effect on the stored branch (0.66 meV at 1, 0.45 at 1.5, 0.29 at 2,
   0.10 at 3, 0.02 at 4, floating point, the referee's figures), the continuation to rho near 63 at ||B|| = 1.30.
   Commitments: a plain opening sentence on what (H) does not commit to; (C2) reheaded "Not the stored charged-lepton
   branch, at ||B|| <= 1" with the referee's wording, the sentence "A certified point ... would correct this clause"
   deleted; (C4) extended. Refutation, technical (both paragraphs), lay, one-liner, amendment and maintainer note
   corrected; the note records the correction.
2. Lightest-mass entity, technical: "no lightest mass below 0.66 meV at ||B|| <= 1 (the value is reached at that edge)".
3. pred.neutrino-mass-sum-floor, still version 5: technical first sentence, lay and one-liner now say that normal
   ordering is assumed by (H); "six points" is "eight".
4. pred.no-neutrinoless-double-beta: 3.41 -> 3.39 (technical note and maintainer note).
5. Georgi-Jarlskog result, still version 2: the opening of (iv), the technical level, the lay level and the one-liner
   now say "Premise (H) as its inequality".
6. No-120 result, version kept: one-liner reads "contradicting the inequality of Premise (H), which at that order
   needs a 120". Title left (owner's call; the referee proposes "At the breaking lemma's order, no 120 excludes a
   nearly massless lightest neutrino").
7. records-M3b.md: nine exact replacements for op.second-order-breaking (five in `known`, one in attack item 3,
   three in attack item 7). op.matter-asymmetry-origin needs none.

## Checks after the fix round
tp.lint clean on the six entities touched; runcheck passes on the three with a check file. tp check, layers 1, 2, 3,
lock 1: 4 errors, 0 warnings, all E206 on entities new in this pull request: the three expected and the fourth on
the lightest-mass entity (formal level and checked_by changed), expected until the lock is rewritten. No pin touched,
no version changed in this round.

## For Leon, changed by this round
- The question now open is whether ||B|| <= 1 goes into the definition of the region. With it, the exclusions of
  +0.286 and of 66 hold as computed, the certified point (e) (norm 1.34) and the two points of (vii) leave the
  region, and five certified points remain inside. Without it, (H) says nothing against the stored branch or 66.
- Under the definition as it stands the stored users of +0.286 and of 66 are not excluded by (H); what the sampling
  says about them holds at norm at most one.
