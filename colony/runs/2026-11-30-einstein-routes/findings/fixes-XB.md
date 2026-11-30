# Fixes XB: synthesis.first-order-field-with-one-scalar-mixing-in-two-frames (referee R1, SOUND WITH FIXES)

All four fixes applied in place (entity.md, proof-main.tex, check.py). None rebutted.

- E2-1 (model C, OVERSTATED): DONE on every level. Formal (v) now says the eliminated equation has the
  OPERATOR FORM of model C with a coefficient depending on Q(p) and is not model C: two bodies at rest have
  the stored exchange times (1/f0)(1 + s Q/(Q - z m2/zeta)), s = 2c^2/(z f0 + 6c^2), strictly between 0 and
  1/3 for c != 0, z f0 > 0, against model C's 1/3. Model C exactly is stated apart, "Outside (N)": z = 0, the
  scalar block a constant -w, mu = 2c^2/(f0 w). (N) is kept (z != 0); relaxing it is listed as a decision.
  Technical, one-liner, Reading and the extraction note reworded as the referee asked: model A is a scalar
  without a mass, model C an auxiliary scalar, a propagating scalar with a mass lies between them.
  Check: a second GA.check in the model C function pins s = 1/72, 1/6, 2/17, 1/7 for the four sets of
  constants at three static momenta, each below 1/3, and verifies the z = 0 case against model C's operator
  and its static factor 1 + (1/3) Q/(Q - 1/(3 mu)), mu = 1/138 pinned. Proof (v) extended accordingly.
  (My first pins for s were wrong, 1/7 for the third set; the computed value is 2/17. Corrected before the
  gate.)
- E2-2 (conditions on beta): DONE. Formal (iv): "if c != 0 and z f0 > 0 then -1 < beta < 0; beta <= -1 or
  beta > 0 needs z f0 <= 0". Technical level carries the same condition. Proof (iv) has the converse.
- E2-3 (scope of "one line"): DONE. Hypothesis (L), clause (i), the technical level and the one-liner say
  that the block from h to maps is assumed and only the mixing block is classified.
- E2-4 (lay): DONE. "Einstein's law holds exactly at this order".
- Cross-entity (referee R2 on LA's entity, mu = -8 pi G b/3): my entity does not mention b. Its sign
  convention for mu is that of the stored model C (mu > 0 gives an added static term of the same sign as the
  stored exchange: here mu_p = 2c^2/(z f0 (m2 - Q)) > 0 below the shell for z f0 > 0), now said in the note;
  this agrees with R2's convention, in which the anomaly's b enters as mu = -8 pi G b/3.
- Overlap with PA's entity: no edit needed on my side; the frame statement and both model identifications
  stay here, and no sibling is pinned as a premise.

Correction to my own findings file (attack-XB.md, 4.1 and Unexpected link 1): "two of the four stored models
are one field" holds for model A; for model C read "operator form, exact only for an auxiliary scalar".

Gates (fixer): runcheck.py 7 of 7 functions pass; tp.lint 0 errors, 0 warnings.
check4: pending (orchestrator). tp.mutants: not rerun (the model C function gained literals).
Decision for Leon added: whether (N) is relaxed to admit z = 0 so that model C lies inside the hypotheses.

## Second pass (referee R3, ACCEPT WITH SMALL FIXES)
- E2-a: DONE. Technical gloss replaced by the referee's text (beta < 0 exactly when the scalar has positive
  energy in the second frame, f0 zeta > 0; -1 < beta < 0 when moreover z f0 > 0; beta <= -1 is still a scalar
  of positive energy). The optional clause was added at the end of formal (iv).
- E2-b: DONE. Technical level: strength 2c^2/(z f0 + 6c^2), below one third when z f0 > 0.
Gates (fixer): runcheck.py 7 of 7 pass; tp.lint 0 errors, 0 warnings. check4: pending (orchestrator).
