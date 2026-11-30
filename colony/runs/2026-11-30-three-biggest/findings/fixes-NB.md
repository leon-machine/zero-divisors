# fixes-NB (fix round, run 2026-11-30-three-biggest)

Entity: synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential.
Referee verdict: SOUND WITH FIXES. Every fix applied; nothing rebutted. Gates: lint 0 errors, 0 warnings;
checkone 7 of 7. mutants: pending (orchestrator).

## Referee points and what changed
- F2.1 (the conflict with NA; ruled against this entity). The referee's wording is used as given:
  one-liner ("one norm at most when W = w0 + kappa N^2 with kappa nonzero, at every norm or none when kappa = 0,
  on an interval only if m_h = M_Z and m_pm = M_W at tree level"); formal (v)(b) (the two appended sentences,
  with "twice continuously differentiable" added to the hypothesis on W, which the W'' step needs); Reading
  (b); extraction decision (2). The technical level and the proof's paragraph on the Reading follow. The proof
  gains the two short arguments (kappa = 0; a general W: W' = 0 on an interval of vacua forces W'' = 0 and the
  pure D-term spectrum by the stored clause (4)). The check gains the kappa = 0 case: the two stored frames are
  vacua of the pure D-term at one level, 52000/9, with one vacuum value, 54080000/81, and one constant makes
  V* vanish at both norms (the referee's perturbation q1 made into an assertion).
- F2.2 (the condition m_pm >= M_W). Carried to the technical, lay and one-liner levels and to the check's
  label, beside the (121 GeV)^4 floor and the bound N_dS < 3.5 x 10^33, with the unconditional floor
  g^2 m*^2/8 next to it. One number differs from the referee's rounding, by computation: v^2 M_W^2/8 at the
  stored record values is 48944137 GeV^4 (floor), which is 1.031 x 83^4 and below 84^4, so the texts say
  "about (83 GeV)^4" (formal: "between (83 GeV)^4 and (84 GeV)^4") where the referee wrote "about (84 GeV)^4".
  Pinned in the check.
- F2.3 (extraction note). Now "the stored D-term part of the rung potential at the stored vacuum, which is
  positive, the full value depending on the free added invariant W". The lay level is reworded the same way.
- F2.4 (pins and label). uses edges added: dark-energy.vacuum-region-registration-condition@8 (the sign in
  (F)) and synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point@4 ((Min));
  premise() calls for both in the frame-equation check and the instanton and clock check; (F) and (Min) stay
  named, and the formal level says each is the content of stored statements pinned as premises. The
  attachment of the record's rate to H_dS is labelled argued in the heading of clause (ii), in its sentence,
  in the technical level, in the one-liner and in the proof.
- Status stays proved: what the formal statement asserts as proved is proved in the entity; the one argued
  step is labelled wherever it appears and the title does not rest on it.

## Left for Leon
- Unchanged from the attack round: which number Premise (N) registers; whether the potential's constant is a
  third registered input; qualifiers on the stored texts that hold only at V* = 0.
- New from the ruling: the two entities on N now state the same trichotomy (one norm at most; every norm or
  none; an interval only with the excluded spectrum). NA's (V0) family is the "every norm" case.
- The assumes question: (F) and (Min) are now uses edges to stored results, not assumes edges; whether the
  rung field's coupling to the gravitational field deserves a premise of its own is the maintainer's.
