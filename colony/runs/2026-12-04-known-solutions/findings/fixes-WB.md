# Fixes, WB: synthesis.area-law-repointed-to-the-noether-charge-entropy (RWJ item 2, bridges L1, L9)

Verdict received: SOUND WITH FIXES. Every fix applied in place; no rebuttal.

## RWJ 2
1. Counterexample to (ii)(a) at Lambda != 0 (f = c R^2 on Schwarzschild-de Sitter gives (1 + 128 pi G c Lambda) A/4G).
   Accepted; recomputed (Wald density 4 pi F'(R) with R = 4 Lambda). (ii)(a) now reads, with the referee's wording,
   "for every L in the class with Lambda = 0, and, on families with Lambda != 0, for every L in the class with f = 0
   (on an Einstein field with Lambda != 0 a monomial of f adds a constant multiple of the area; f = c R^2 gives
   (1 + 128 pi G c Lambda) A/4G)". Proof of (i) states that the Ricci argument needs Ricci = 0 and gives the
   computation; proof of (ii)(a) restricted the same way. Note: the Schwarzschild-de Sitter and anti-de Sitter
   Clausius dependants still transfer because the series' MacDowell-Mansouri action has f = 0 (said so). Technical
   paragraph and one-liner restricted likewise. New check
   check_ricci_squared_term_spoils_the_transfer_at_nonzero_lambda pins the density (1/4)(1 + 128 pi c Lambda) on a
   table and that it equals 1/4 only at c Lambda = 0.
2. Spinors: clause (i) header now "proved given (W) for tensor matter fields; for spinor matter argued, remark in the
   proof"; the class lists spinor fields only "in the argued part of clause (i)"; the proof's tensor argument is
   labelled as such and the remark is labelled as the argued spinor part.
3. Wording: technical paragraph now says "the series' own action has alpha = -3/(4 Lambda) != 0 at Lambda != 0 and is
   not defined at Lambda = 0".
4. Weak check 4: rewritten. Each model (c arrays per light ray, u per unit) now carries its own matter content, c*u
   curvature-coupled fields with model-dependent couplings; the Wald density is computed from that content with the
   GA binormal contraction; it is 1/4 in every model at the vacuum value, and the four models give four different
   nonzero corrections off the vacuum (so the blindness is computed, not built in). Residues pinned as a list.

## Bridges
- L1, L2: (ii)(c) reworded to "removes from its cone no premise on which the temperature rests ((P) and (R), and the
  premises their proofs use)", since (P), (R) are now proved and the cone holds (H_E) and the window premise. In the
  findings file the temperature source is corrected to HA's entities (not the scalar Kay-Wald Fact), the state
  hypotheses are named as hypotheses replacing (H_E), and (Z), alpha = 0, (EM) are kept for value and matching uses.
- L9: the Reading now says that the gauge-vector term -4 N_1 of the induced coefficient rests on a regulator treating
  the indefinite-metric quartet alike, a clause of the Krein-form premise (cited by mention, not pinned) that the
  Ward identity does not cover.
- K5 (weight-clause wording) is Leon's; he has adopted the referees' "identification" wording. Nothing in my entity.

## Run
`flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/synthesis.area-law-repointed-to-the-noether-charge-entropy/check.py`:
6 of 6 functions PASS. Pins unchanged (no pin drags a postulate beyond the five stored results already pinned).

check4: pending (orchestrator)
