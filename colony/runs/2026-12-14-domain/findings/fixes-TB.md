# fixes-TB (fix round, run 2026-12-14-domain)

Entity: store/claims/synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point (version 1,
not yet accepted, edited in place). Referee: verify/R1.md, SOUND WITH FIXES. No rebuttal: every fix applied.
Run after the edits: `python3 colony/runcheck.py store/claims/<id>/check.py`, 4 of 4 functions PASS.
check4: pending (orchestrator). tp.lint, tp.checkone, tp.mutants: not run in this round (orchestrator).

## Fixes
G1 (past cone). The four postulates entered through two pins.
- Pin synthesis.de-sitter-field-fixes-the-observer-tube-point@6 REMOVED (it brought indifference and the
  tube-point clause). It is now lineage (motivated_by). No \claimref to it remains in the formal level or the
  proof; clause (iii) names the clause's point by the Premise's own statement (a mention of the postulate, as
  before, not a pin and not an assumes edge).
- Pin synthesis.attachment-conformal-energy-is-generated-by-z@5 REMOVED (it brought J3 and (Q)). The oscillator
  half of clause (iv) is taken out of the clauses: (iv) is now the exact statement that a central rotation
  squares to -1 and annihilates no vector of a module (title of the clause changed to "On a module no vector
  has zero energy; proved, exact"). The oscillator statement (E >= 1, the oscillator vacuum at E = 1, the Fock
  vacuum) moved to the Reading and to the proof's Reading paragraph as "cited, not used", with the sentence
  that the attachment result holds given Premises J3 and (Q) of the s-wave reduction and that no clause rests
  on it; the attachment result is lineage. The premise() call for it in
  check_no_vector_of_zero_energy_on_a_module_and_controls is replaced by the frame's source (the positivity
  result), which that function does rely on; the check body and its pinned values are unchanged.
  Expected holds-given after this: none beyond the foundation (the remaining pins are the positivity result,
  the natural-scale result and entity 1, which the referee found postulate-free).
G6 and the duplicate. New pin
  synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra@1.
  Clause (iii) no longer states the form of the central rotation or the de Sitter identity as its own: it
  takes Z_rho as that result's Z_m at x = 0, y = rho e_0 (its clause (ii)) and Z_rho = (rho/2) e_0 I_Lambda at
  Lambda rho^2 = 12 from its clause (vii) at u = e_0, and says "Added here": the dilation conjugacy
  Z_rho = D_r Z D_r^{-1}, the commutator [Z_rho, Z_rho'], and what (ii) gives for vectors of zero energy.
  Proof (iii) cites it with \claimref at the step; check_central_rotations_of_the_tube_points_over_the_origin
  calls premise() for it and now verifies its two formulas in this frame at the four sample values
  (Z_rho = S_m R_m / Q(y) = P_y + y^{-1} n_0; H Z_rho = e_0 I_Lambda with H = 2/rho, H^2 = Lambda/3 =
  Q(I_Lambda)); the exact pins (rho = 1, 4, 9/4, 1/9; [Z_4, Z] = (15/4) nu e_-; coefficients 3/10, -2/5, 1/2;
  ranks 8, 7, 15) are kept. The natural-scale pin stays (the stored positive plane, cited in the proof, with
  its premise() call). coverage.yaml updated for both functions.
G2 (Luscher-Mack). Note: "(Mack 1977; Luscher and Mack 1975, from memory)" replaced by the referee's text
  naming the stored Fact synthesis.imported-luscher-mack-conformal-energy-on-the-einstein-static-field, "which
  does not state the invariance". The Fact is cited by id (a \claimref mention in the formal remark of G3, by
  id in the note and the proof); it is not pinned, since no step uses it.
G3 (universal cover). Formal, after (ii): the referee's sentence added verbatim (with the Fact's id). Proof:
  a paragraph "The universal cover" after Step 3 says why each step holds for the covering group (the cone,
  the Lie-algebra limits of the stored Proposition, the adjoint action, the Garding space, product formulas in
  any Lie group, connectedness). Technical level and one-liner say it in one phrase.
G4 (Reading). "one state for all tube points: the conformally invariant vacuum" replaced by "the same vectors
  for all tube points, the conformally invariant ones (uniqueness is not claimed)". One-liner: "one vector is
  the vacuum of every Z_rho" replaced by "such a vector has zero energy for every Z_rho".
G5 (note). "The computed ledger label is inherited from the frame's sources." added at the end.
The signs (FIXROUND.md, binding). Wherever the entity spoke of the component as the datum of the
  representation: the note (consequence (1)), the Reading, the technical level, the one-liner and the proof's
  Reading now say that which of Z, -Z lies in C_pi is the tube component times the sign by which the Hilbert
  unit is read on the module (the stored reading, I_4 as -I_7), an independent sign; that with the family sign
  of the stored flags result these are three independent signs; that the link from the component to the
  orientation assumed in (N+) is a stored reading of units and not a theorem; and that E = n_0 ^ n_inf is
  fixed by the point embedding and is not one of them. No level says "one bit". Clause (iii)'s "the vector
  determines neither rho, nor Lambda, nor the component of the tube" is unchanged (it is clause (ii) applied
  to -Z_rho) and is true under either reading.
Lay level: the last paragraph's sentence on the lower level reworded to match the new (iv) (no oscillator
  claim in the lay level).

## Findings file
colony/runs/2026-12-14-domain/findings/attack-TB.md: dated correction appended (the third sign is the reading
of the Hilbert unit, not E; (N+) orientation = s_0 times eps; the flags clause settled in part only; the
referee's count of 8 of 10 untouched or independent accepted).

## Not changed
Title, id, status (proved), clauses (i) and (ii) and their proofs, Steps 1 to 3, the four check functions'
names. No other store file, open_problems.yaml or conventions.md touched; no git state change.

## For the orchestrator's gates
- Two unpinned mentions by \claimref remain in the formal level: the tube-point Premise (as before the round;
  lint was clean with it) and, new, the Luscher-Mack Fact and the attachment result in the remark after (ii)
  and in the Reading. If lint wants every \claimref pinned, the choice is yours: write those two ids in words,
  or pin the Fact (the attachment result should stay unpinned, or J3 and (Q) return to the cone).
