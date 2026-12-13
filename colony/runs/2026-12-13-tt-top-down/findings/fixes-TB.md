# fixes-TB: fix round on synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source

Referee: verify/R1.md, verdict SOUND WITH FIXES. Every fix applied in place; no rebuttal. Version kept at 1,
clause numbering (i) to (iv) unchanged (the other entity pins @1 and cites (ii) and (iv)). No clause of (ii)
or (iv) changed in content; (iv) gained one sentence naming a convention.

## Fixes applied
1. Lay, overclaim on spin (referee's wording, verbatim). entity.md, lay: "Here the rule's key step is proved
   for every spin at once." is now "Here the rule's key step is proved for polarisation sums of every degree;
   a particle of spin s has a sum of degree 2s in every case the series holds (spins 0, 1/2, 1 and the
   spin-two wave of gravity)." For consistency the next paragraph's "the rule works for every spin" is now
   "the rule's key step works at every degree".
2. Lay, overclaim on emission (referee's wording, verbatim). "and that only spins up to two can be emitted by
   slowly moving matter at all." is now "and that, if matter's coupling to a slow wave has the standard pole
   form, a spin-three wave cannot be emitted in a collision of two kinds of body, where a spin-two wave can."
3. Clause (iii), hidden hypothesis named. Heading now (referee's wording): "(The soft source at rank three;
   proved, given the pole form (P_3) and the requirement that the coupling be unchanged by the rotors fixing
   k, the rank-three form of the condition of clause (ii) of the stored source theorem.)" The requirement is
   given a name, (Inv_3), in the body of (iii), with the sentence that at rank two the stored theorem derives
   the corresponding condition and at rank three nothing stored supplies it. Restated at every level it
   touches: formal Reading ("with the coupling unchanged by the rotors that fix the momentum") and Limits
   ("and so is (Inv_3)"); technical (the two hypotheses named; the Reading paragraph); one-liner ("given a
   pole-form source whose coupling is unchanged by the rotors that fix the null momentum ... in a reaction of
   two kinds of body"); proof (iii) (one sentence saying the vanishing is the hypothesis and why it cannot be
   derived at rank three); extraction note (two places); coverage.yaml (the omits of the soft-source check);
   check.py docstring (the check computes the change and what its vanishing forces; it does not check the
   requirement).
4. Decision (1) reworded (referee's wording, with one added sentence): "(1) whether the stored statistics
   theorem's formal statement is to cite clause (i) here for every degree, and to add that its normalisation
   of the particle weight to +1 is a choice of sign, so that locality alone does not fix the sign of the form
   (clause (ii)(b) here); this is a clarification of the stored theorem, whose statement 'c > 0 when the norm
   is positive' is true as stored, and not a correction". The same correction applies to my findings file,
   attack-TB.md ("The stored theorem's c is a ratio", maintainer item 1): read those as the clarification
   above; the stored theorem is not wrong.
5. Clause (iv), nit on the sign convention. Formal (iv), technical, Limits and proof (iv) now say that reading
   a negative constant of the generator as attraction, and matching it with the positive residue of the stored
   interaction, is the usual convention, used and not derived.
6. Duplicate with the other entity's clause (i) (the degree-four identity). Taken the referee's second option:
   the sentence in the proof of (ii) and the check function are kept as an illustration, and the proof now
   says so and names clause (i) of
   synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature as the
   place where the identity is proved for all bivectors, "which is not a premise here". No pin, no uses edge,
   so no cycle when that entity pins this one. coverage.yaml says the same. Note for the orchestrator: this is
   a \claimref to an entity filed in the same run; if its id changes or it is not accepted, replace the
   parenthesis in proof-main.tex, paragraph (ii), by "(an illustration only; the identity for all bivectors is
   the two lines that follow)".

## Not changed
- Version (1), clause numbering, the checks' logic and pinned values, the premises and their pins.
- The past cone remark of the referee (seventeen stored postulates entering through unused clauses of the
  first-order theorem and the attachment) is addressed in the other entity by the fix round's list; for this
  entity it stands as recorded in attack-TB.md, section 2. If the orchestrator wants the same sentence in this
  entity's note, it is: "The past cone holds seventeen stored postulates that enter through clauses not used
  here (the four foundation postulates, the Krein-form premise, and twelve through the burst-ratio clause of
  the first-order theorem); Premise (TT) is in no past cone."

## Rebuttals
None.

## Check
`python3 colony/runcheck.py store/claims/synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source/check.py`:
5 of 5 functions PASS (only the docstring of check.py changed). check4: pending (orchestrator). lint,
checkone and mutants not rerun, by the fix round's rules.

## Second pass (after the central gates): W215 and five surviving perturbations
- W215. proof-main.tex now names each pinned premise with \claimref at the step that uses it: the statistics
  theorem at the start of (ii) (its bracket formula); the photon proposition in (ii) (the modes kf = 0 behind
  the Hermitian sum) and in (iv) (the pair and form at sigma = 1); the first-order theorem in (ii) (the
  curvature and n_+, n_x of the degree-four sample) and in (iv) (its clause (iv)); the source theorem at the
  start of (iii) (its clause (i), the rotors); the attachment in a new closing paragraph "The multiplicities
  of the Reading", which says they are quoted as stored and recounted by the check. All seven pins are used
  by a proof step or a check; none removed. The two already cited (the two-point Fact, the Weyl-flat theorem)
  are unchanged.
- Perturbations. check.py: `any(P(k) != 0)` replaced by the exact values of P at the null vector (3, 2, 2, 1):
  7, 75, 1200, 450, -78000 for degrees 1, 2, 3, 4, 6; the ">= 3" test replaced by the exact count of spacelike
  sample points where P(grad)f is not zero: 3, 4, 4, 4, 4; the slice `SPACELIKE[:2] + SPACELIKE[3:]` replaced
  by the same three points named at module level (BRACKET_POINTS); the "columns not zero" test replaced by the
  exact columns [0, 3, 8, -3] and [0, -3, -8, 3]; the "6 X_A - 13 X_B is not zero" test replaced by its exact
  16 entries (936 and 1248 at the four places, zero elsewhere). What each check establishes is unchanged.
- Version 1 and clause numbering unchanged; entity.md and coverage.yaml untouched in this pass.
- runcheck: 5 of 5 PASS. Gates: pending (orchestrator).
