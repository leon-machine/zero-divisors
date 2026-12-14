# Fixes A, run 2026-12-14-daily (fix round after verify/R1.md)

All three entities stay at version 1; no amendments entry, no extra credit entry. Every fix is applied; none
is rebutted. Every verdict is kept at every level. check4: pending (orchestrator).

## E1 synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form
Files changed: entity.md, proof-main.tex, check.py. coverage.yaml unchanged.
- F1 applied as worded: clause (v) and the technical level now say "a non-negative energy ... excludes the
  anticommutator, whose modules are finite with energies 0, +-1/2, +-1".
- F2 applied (orchestrator's ruling). The five comparison pins are moved from `uses` to `lineage.motivated_by`;
  `uses` is now std-algebra.fock-representation@1 and std-algebra.complexification-is-the-odd-extension@2 only.
  (a) The setting states the frame, I6, Z and P itself and no longer takes them from the stored Proposition.
  (b) The five premise() calls are removed; the energies |s| + 1 + n and multiplicities (n+1)(n+2|s|+1) stay in
  the check as the values compared against, with a comment naming the version read. Clause (vi) is relabelled
  "comparison with the stored attachment, at the versions read; computed; not premises" and names versions 5
  and 6; clauses (v) and (vii) and the proof name the versions of the other three and say "cited, not a
  premise". The sentence on the stored form h moved from the proof of (i) to the proof of (vi).
  (c) Ledger sentence changed from transport-convenient to transport-absent, with the reason; computed with
  tp.derive.ledger on the edited store: absent (read-only call, not a gate).
  No clause needed one of the five as a premise, so none is kept pinned. The extraction note now says the cone
  holds neither (TT) nor the palatial Fact and that the result holds given no postulate beyond the foundation.
  The proof now cites the odd-extension premise with \claimref (it was cited in the formal level only).
- F3 applied as worded (clause (i); one sentence added to the proof: the two subspaces are orthogonal for S).
- F4 applied as worded (after the hypotheses).
- F5 applied as worded (in (vii)); the proof of (vii) says why positivity does not depend on the sign.
- F6 applied as worded (lay). F7 applied.
runcheck: all 7 functions pass; premises touched: std-algebra.fock-representation,
std-algebra.complexification-is-the-odd-extension.

## E2 synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density
Files changed: entity.md, proof-main.tex, check.py, coverage.yaml.
- F1 applied (ruling). The setting defines G1[H1] and the quadratic part G2_1[H1] (coefficients of eps and
  eps^2 of the Einstein map of hb^{-1} = id - eps H1 with Omega from the torsion equation) and "first-order
  solution". The second-order-stress pin is moved to `lineage.motivated_by`; `uses` is the stored definition
  only; the two premise() calls on it are replaced by calls on the definition. Clause (v) is now a statement
  about the quadratic part so defined; the stored stress appears in a Remark, "comparison with the stored
  statement, read at version 1; not a premise".
- F2 applied: the Remark says the stored t is defined at r = 0 and that the quadratic part at r = 1 is
  G2[H1] + G1[H1 H1]; the one-liner says "the quadratic part of the Einstein map in the frame map (the
  quadratic part of the stored Einstein map at r = 1)".
- F3 applied as worded (end of (v), technical, lay); the lay level also says that a test of the agreement set
  before the computation could not have failed as it was worded; the extraction note says the same.
- F4 applied as worded ((BG) is not a reading of (FS), neither implies the other, argued; (L2) is (Q'), (M) is
  (C')); the technical level and the proof of (vii) follow.
- F5 applied as worded, with the one-line proof in proof-main.tex, and confirmed by computation: on
  hb = (1 + s) id the stored density times (1 + s)^2 equals its value at s = 0, at s = 1, 2, -1/2 (added to the
  first check function and to coverage.yaml). The label of (vi) is adjusted.
- F6 applied ("summaries of the full texts").
runcheck: all 5 functions pass; premises touched: obj.synthesis.gtg-flat-spacetime-gauge-fields.
Ledger: the text already said transport-absent; tp.derive.ledger on the edited store gives absent.

## E3 synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra
Files changed: entity.md, proof-main.tex. check.py and coverage.yaml unchanged.
- F1 applied as worded: (FF) takes values in a vector space V over Q; L is a Q-linear map to V; the sign and
  normalisation clause reads "if moreover V = Q"; clause (vi), the technical level, the one-liner and the
  proof of (v) follow (the proof says the stored corollary is stated for values in a vector space over Q).
- F2 (optional) not applied: it does not shorten the proof and the check exercises the Gram-Schmidt step.
- Ledger (the referee's remark, left to the orchestrator): I changed the sentence from transport-convenient to
  transport-absent so that it agrees with the build (tp.derive.ledger gives absent). If "convenient" is
  wanted, it is one sentence at the end of the technical level.
runcheck: all 3 functions pass; premise touched: the stored corollary on even projectors.

## Wording scan (entity.md, proof-main.tex, check.py, coverage.yaml of the three)
No "kill condition", no label K1.1 to K3.4, no agent, run or method name (the only run name is the `source`
field of the credit entry, as RUN.md prescribes), no em dash, none of the excluded words. Titles 85, 89, 84
characters. No __pycache__ left in the folders.

## For E4's fixer
E3's clause (v) now reads as linearity for additive flag-sector functions with values in a vector space over
Q, given (FF), as the ruling on E4 expects.
