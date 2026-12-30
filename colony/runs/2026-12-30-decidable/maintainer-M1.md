# Maintainer M1, run 2026-12-30-decidable

One store file edited: store/open_problems.yaml, fields `known` and `attack` only. A before/after comparison of the
parsed file shows no change to any status, difficulty, statement, success, entities or other field, and no other
record touched. The entities as they now stand and the second-pass verdicts were followed where the findings differ.

| Problem | `known`, dated 30 December 2026 | `attack` (item numbers from 1) |
|---|---|---|
| op.eigenbundle-class-of-degenerations | class by codimension; two-sided against one-sided count | 1, 2 updated; new 5 (m = 2, 3 mod 8 from m = 10), 6 (a wall where the counts differ, d >= 6), 7 (untested link with the premise on residues 0 and 4) |
| op.wall-class-invariant | second exit met as written; what it means | 1, 5 annotated; new 6 (restate the success clause with the added datum, awaiting the maintainer's decision), 7 (is the enlarged data sufficient; dimension four; L(4,1) x S^4) |
| op.curvature-coupling-across-subjects | one-loop running given (L), (A), (Z); tilt window computed only, on one branch | 3 updated; new 4 (certified enclosure of the flow) |
| op.helicity-per-boundary-mode | (SH) and the harmonic part of (C1) derived; what J3 still assumes | 1 updated |
| op.r-premises-external | outgoing sector, (Sc); Hafner's theorem does not match | 10 answered in part; 11 closed negatively as posed |
| op.second-order-breaking | certified points, identity, one bound; inverted ordering; corrections to the 24 December figures | 7 answered in part, open for the certified region |
| op.matter-asymmetry-origin | stationarity, baryon-number formulas, both pairs of slopes, charge term under (C), thresholds argued | 13, that is (l), answered in part |
| op.outcome-selector-premises | (A), (B), (C) one by one; problem narrowed to the indifference question | 3, 4, 5 answered in part; 6 done on a stated scope |
| op.einstein-from-the-field-theory | one sentence on the plane xi_8 = xi_9 = 0 | none |

One edit inside an older paragraph: in op.r-premises-external, the 28 December text on the two future horizons
carries a bracketed correction dated 30 December ("both fail" describes one state; the two are satisfiable alone).

## Left out on purpose
- The claims on walls of dimension four in attack-WB.md (argued, not filed, seen by no referee).
- "The frequencies are the weights of (P) only for the symmetric extension", "(B) refuted", "(A), (C) independent"
  without qualification, the 45 meV neutrino point: superseded by the referees.

## Labels to know about
- The comparison with Hafner's theorem is recorded as argued: no referee covered it, and the source was read through
  a summarised copy, proof not read.
- The sampled neutrino figures are recorded as computed and not certified.

## For the orchestrator / Leon
- The `statement` fields of op.eigenbundle-class-of-degenerations, op.curvature-coupling-across-subjects and
  op.helicity-per-boundary-mode, and the `success` fields of the first and of op.wall-class-invariant, now lag
  behind `known`. Not edited, by instruction.
- The new entity ids are not in the `entities` lists of the records (outside the two fields allowed).
- The texts of J3 (hawking.joint-j3-s-wave-reduction) and Premise (I) still carry the older wording on (SH), (C1)
  and Hafner.

## Checks
- yaml.safe_load: passes.
- tp check, layers 1, 2, 3: 0 errors, 11 warnings (7 W215, 4 W222), all on claim entities and none on
  open_problems.yaml.
