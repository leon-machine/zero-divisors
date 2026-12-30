# Maintainer M4, run 2026-12-30-decidable: the records and the rest (items 1 to 6; item 7 waits)

No version was bumped, no pin needs moving, no `assumes` or `uses` edge changed, no entity added. No credit entry
was added, since nothing got a new version.

## Done
| Decision | Where | What |
|---|---|---|
| D1 | op.wall-class-invariant | settled; statement, source, `known` (settled paragraph), attack item 6 (decided, not restated). Follow-ups stay in its attack list, as in op.charged-centre; no new problem opened |
| D2 | synthesis.imported-euler-class-of-oriented-vector-bundles | READ, see below; so the "not yet checked" flag was not added |
| D5 | scrambling.indifference-structural-premise-series, one-relation.imported-indifference-instrument | dated note at the formal level, no clause changed |
| D5 | op.outcome-selector-premises | settled, with what was and was not shown; the exclusion is by a postulate and a decision on its wording. The series premise added to `entities` |
| D6 | hawking.premise-i-interface-identification; op.r-premises-external | Standing paragraph reworded, theorem dropped with the reason; last item of 28 December closed |
| D7 | op.r-premises-external | new last attack item: prove clause (v) of the Kruskal theorem on N', then restate branch (1). Premise (H_E) not touched |
| D8 | store/conventions.md | one bullet, "Standard calculus in a proof"; op.eigenbundle-class-of-degenerations says so too |
| D12 | hawking.joint-j3-s-wave-reduction (all levels) | (SH) and the harmonic part of (C1) derived, cited; covariance clause of (C1) argued |
| D12 | synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional (formal, note, one phrase of the proof) | (C1), (C2) named as stored theorems; clauses (1) to (4) unchanged; no pin added |
| D12 | op.eigenbundle-class-of-degenerations, op.helicity-per-boundary-mode | `statement` and `success` brought up to date; statuses unchanged |

## Settled records are in the other file
All 30 earlier settled records are in store/open_problems_settled.yaml and none in store/open_problems.yaml, so
the two settled here were MOVED there. Consequence: list_open_problems and the site no longer show them, and
`tp check` does not validate that file (I ran its open-problem checks on the two by hand: clean).
op.curvature-coupling-across-subjects would follow the same way in item 7.

## D2: what was read
Page images of the scan at https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf, viewed in a browser, not a
printed copy: pages 95 to 103 (all of Section 9), 140, 141, 146, 147. Theorem 9.1 (p. 97), the definition and
Properties 9.2, 9.3 (p. 98), 9.5 (p. 99), 9.6 with its orientation rule (p. 100), 9.7 (p. 101), the primary obstruction
class (pp. 140, 146), Theorem 12.5 (p. 147). The stored formal statement matches in all six clauses. Two notes:
- `source_formal` had a sign "up to" in the cartesian-product half of 9.6; the book states none. Corrected; the
  formal level never used it.
- "Paracompact" is not in the pages read of Section 9; as a hypothesis it only narrows the stored statement.
Still read only through a machine summary: the Kunneth formula (Hatcher, Theorem 3.15), hypothesis (K) of the
rung-count result, on which k = 3 also rests. Said in the settled paragraph; not part of D2.

## Lagging or in tension, not mine to edit
1. one-relation.record-chain-votes-measurement-without-collapse (v10): says the moduli clause "may admit" the string and
   that deciding the premises is the open problem. Its conclusions stand. Smallest change: a dated note pointing to
   the decision. Its follow-up is in the settled record.
2. The three selector entities of this run call the indifference question open or a decision to be made, in their
   readings and notes. Smallest change: one dated sentence each. No proved clause is affected.
3. A tension for Leon, not a contradiction found: "covers the data of a solution" taken generally would also bear on
   the flag (dark-matter.premise-flag-as-datum, "a datum of each solution") and on the cold mirror, which
   synthesis.indifference-is-curie-plus-single-valuedness (4) says needs a many-valued descent. The note limits the
   decision to the string, the allocation and the order of events, which is what was asked, and says that the flag
   was not part of the question.
4. The premise's text says each use rests on one of (S), (G), (X); this exclusion rests on the general first sentence.
5. (SH) or (C1) still "cited from memory" in synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
   (viii), synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional,
   synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations and
   synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two. Smallest change: a dated note each.

## Checks
Both YAML files parse; the same 72 ids before and after; only the five records above differ. tp.lint: 0 errors, 0
warnings on the six entities. runcheck passes on the one with a check.py. The layers 1-3 check was not run (item 7,
after M2).

# Second part: item 7, E206, the lagging entities

This part supersedes the first where they differ: Premise (I) is now version 3, and the notes below moved level.

## Records
records-M2.md and records-M3.md applied by script from the files' own text (ids expanded, text re-wrapped, nothing
reworded). op.curvature-coupling-across-subjects settled and moved to store/open_problems_settled.yaml (39 open, 33
settled, the same 72 ids). M2's offered text added to `known` of op.qft-structural-inputs and
op.descent-state-and-spectrum; in the second it follows the whole paragraph on the curvature-squared stage, since the
prices run on to (6). No other status changed.
Still lagging, not offered by M2 and left: op.qft-bosons-and-the-rung-field calls the doublets' curvature coupling an
open datum in its `source`, in `known` and in one attack item.

## E206
| Entity | What was done |
|---|---|
| hawking.joint-j3-s-wave-reduction | formal level restored; dated note in the technical level; version kept |
| synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional | formal level and proof restored; dated note in the technical level; version kept |
| scrambling.indifference-structural-premise-series, one-relation.imported-indifference-instrument | note moved from formal to technical; version kept |
| hawking.premise-i-interface-identification | VERSION 2 -> 3 (restatement: the Standing paragraph is in the formal level), amendments and credit entries added. Repin: hawking.greybody-inheritance-under-interface-premise (assumes @2); its content does not change |
| synthesis.imported-euler-class-of-oriented-vector-bundles | left at version 1: not on origin/main, so E206 comes only from the lock written earlier in this run. The formal change is the provenance sentence; the corrected sign was in `source_formal` only |

## Lagging entities
- one-relation.record-chain-votes-measurement-without-collapse: technical, lay and one-liner; version kept. Its formal
  level still calls op.outcome-selector-premises "the open problem" and leaves the moduli question to it. I read that as an
  outdated pointer and not a false result, so did not bump it; the technical note says what became of it.
- synthesis.outcome-selector-as-data-... (formal Reading, lay, one-liner) and
  synthesis.outcome-selector-on-two-spacelike-records-... (formal Reading, clause (d)): the ruling stated where the
  question was called undecided. Theorems, proofs and checks unchanged. Not on origin/main: version 1 kept.
- synthesis.reading-rules-with-the-sign-rules-...: never called it undecided; one technical sentence added.
- The four entities on (SH) or (C1): dated technical note each, version kept.

## Checks
tp.lint on the fourteen entities: 0 errors, 1 warning, L402 (dict.setdefault, check.py line 80) on
synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations, whose check.py is unchanged.
runcheck on the three selector entities: every function passes. tp check, layers 1, 2, 3: 3 errors, 0 warnings, all
E206 against this run's own lock, on entities not on main: the Euler import, outcome-selector-as-data-...,
outcome-selector-on-two-spacelike-records-.... They should go when the lock is rewritten.

The check raised no pin-version errors. Outdated pins found by comparing `id@n` with the current versions (18):
- on hawking.premise-i-interface-identification (now 3): hawking.greybody-inheritance-under-interface-premise
- on dark-matter.premise-mirror-deposit-thermal-in-conserved-charges (now 2): dark-matter.mirror-share-assembled,
  dark-matter.mirror-share-one-how-fragile, dark-matter.mirror-tower-copy-one
- on neutrino.h-second-stage-hierarchical (now 2): neutrino.rank-one-seesaw-ordering-sum-double,
  pred.neutrino-mass-sum-floor, pred.no-neutrinoless-double-beta
- on synthesis.attachment-modules-give-sakharov-weights-... (now 5): synthesis.capacity-and-sakharov-readings-...,
  synthesis.krein-quartet-drops-..., synthesis.light-ray-recurrence-test-verdict-..., synthesis.no-single-curvature-coupling-...,
  synthesis.one-loop-running-..., synthesis.series-content-induces-a-newton-coupling-...,
  synthesis.trace-anomaly-leaves-no-exact-radiation-field-..., synthesis.weight-zero-scalars-against-the-anomaly-weights-...
- on synthesis.capacity-and-sakharov-readings-... (now 3): synthesis.no-single-curvature-coupling-...
- on synthesis.no-single-curvature-coupling-... (now 2): synthesis.heating-coefficients-...
- on synthesis.curvature-couplings-of-the-linear-rung-field-... (now 2): synthesis.one-loop-running-...

# Third part: corrections after the review of the maintainer pass

records-M2b.md and records-M3b.md applied by script from the files' own text, every replacement matching exactly once.
Records changed: op.curvature-coupling-across-subjects (settled file: statement, known), op.einstein-from-the-field-theory
(attack), op.qft-bosons-and-the-rung-field (source, known, attack; the lag noted in the second part is closed),
op.second-order-breaking (known, attack items 3 and 7). No status changed; 39 open and 33 settled, the same 72 ids.

Premise (H) in both YAML files: the only sentence on the negative charged-lepton branch and on M3/alpha = 66 as a
commitment is in op.second-order-breaking and now says that (H) as defined does neither, and that both hold only at
||B|| <= 1 and only as computed. The settled paragraph of op.outcome-selector-premises does not mention (H).

tp check, layers 1, 2, 3: 4 errors, 0 warnings, all E206 and all expected until the lock is rewritten: the Euler import,
lightest-neutrino-mass-on-the-real-texture-with-no-120, outcome-selector-as-data-..., outcome-selector-on-two-spacelike-records-....
