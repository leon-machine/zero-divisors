# fixes-SA (fix round, run 2026-12-04-top-problems)

Entity: synthesis.univalence-of-killing-stationary-states-of-the-generator-modes (verdict SOUND WITH FIXES).
All fixes applied in place in store/claims/<id>/ (entity.md, proof-main.tex, check.py). No rebuttal.

## Referee RSK
- U1: applied verbatim in formal (vi)(c) (the weight clause of (Q) named as a premise; the phase flow alpha_t, not
  the carrier's beta_t, beta_{2 pi/kappa} being the dilation by e^{2 pi}); same qualifier in the proof of (vi)(c),
  with the one-line reason U_t != -1; decision (5) of the extraction note extended with the referee's sentence.
  Added (bridge L4): since (Q) takes its marginals from (P), the third group cannot serve to derive (P); clause
  (iv) does not use it.
- U2: lay, both changes verbatim.
- U3: technical, "(a postulate)" added.
- U4 (optional): "(hence for its multiples)" added in (iii)(a).
- U5: extraction note, Near entries: the stationary-states-regular-at-the-edge proposal named, consistent, to
  cite each other (the maintainer's call).

## Bridges
- L1 / C2: covered by U5; no pin added in either direction. Text is consistent with decision DP ((P) proved from
  this entity, assuming (H_E) with only (H0), (H2) used, and the window reading).
- L2: Reading (3) rewritten: the time mean needs no limit and no condition on the state; the existence of the
  limit is referred to the collapse-hole entity (a \claimref mention, not a pin); the combination "(P) on a
  collapse hole for every state" is recorded as ARGUED with its two unchecked steps (isometry of the
  profile-to-mode map; odd polynomials). Not claimed as proved. The proposed open-problem record text in
  attack-SA.md was changed accordingly (the overtaken "still open" sentence removed).
- L3: the last sentences of (vi)(d) replaced: on the atom J sigma = I_4, so the gauge map is conjugation by
  e^{I_4 theta/2}, at theta = pi conjugation by I_4, the grading as a volume element (now PROVED in the proof of
  (vi) and checked exactly); (W2) carries the two-sided form, not the one-sided one; (Rot) stays a hypothesis on K.
- L4: see U1.
- C7: the slot-operator entity named in the extraction note as an overlap, not a conflict.

## Check
check.py: one block added to check_rotation_by_two_pi_...: J sigma = sigma J = I_4, I_4^2 = -1, conjugation by
I_4 negates the two null vectors of the atom's plane, sigma has left weights -1, +1 on them, J commutes with them.
`flock /tmp/gate-0.lock python3 colony/runcheck.py store/claims/<id>/check.py`: 5 of 5 PASS.
check4: pending (orchestrator). lint / validate_draft: pending (orchestrator).

## For the maintainer
One new \claimref mention to an unpinned entity filed alongside
(synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets) and one to the postulate
singularity.q-joint-quasi-freeness-s-wave (named as a premise in (vi)(c), not assumed). If lint objects to either,
they can be reduced to plain names without changing content.
