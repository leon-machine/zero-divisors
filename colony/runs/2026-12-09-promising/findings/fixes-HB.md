# fixes-HB (fix round, run 2026-12-09-promising)

Only runcheck was run (lock 1): the de Sitter entity's check passes 5 of 5 after the edits. No rebuttals.

## synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state (RH 2: SOUND WITH FIXES)
- Fix 1 (unit), referee text verbatim: "its unit is that of the pinned scaling-limit theorem" replaced by "for
  m_0 > 0 its symbols are read with the right unit I sigma_3 on E_n, and for m_0 = 0 either unit; the null vacuum is
  the same state for both (Theorem two-units (iv))". Pinned
  synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1 under uses, with premise()
  in the horizon check, which now also verifies that right I sigma_3 and left I_4 commute with the flow's rotor on
  the range of the stored projector and that the fibre weight e^{Ht/2} is the same on X I sigma_3. One sentence
  added to the proof of (vii): every map used is a left multiplication, a displacement or a real factor.
- Fix 2 (title), taken: "Carrier clauses of (H_E) and (P) on the generators of the de Sitter static patch". Id
  unchanged (it no longer matches the title word for word; the maintainer may rename).
- Fix 3, verbatim in (iv): "The anticommutation relation of clause (b) of that theorem does not depend on the
  state."; the proof of (iv) says the same.
- Fix 4 (check): the tautological beta_H_over_pi lines are deleted. premise(HS_ID) and premise(RESTRICT_ID) moved
  into the horizon function, which uses them (the edge relations carried along the generator by the flow), with the
  halving count now computed (first k with 60/2^k < 1 is 6) and no longer entered by hand.
- Statements (i) to (viii), the one-liner and the lay level are unchanged.
- Bridge B1: pins left at r-on-the-eternal-hole@1, hadamard-scaling-limit-premise@8, bulk-hadamard-states-
  restrict@5, imported-dimock@3, as instructed; the maintainer repins at close. Bridge B2 concerns HA's clause
  (vi); my objection (a) should read "every unitary in the commutant of the wedge generator other than the
  identity" (agreed; recorded here, nothing of mine to edit).

## Patch (D4): work/HB/patches/synthesis.premise-univalence-outside-the-edge-premise/entity.md (version 1 -> 2)
- Clause (a) reworded to the de Sitter residue: the window reading (W_Lambda) of the cosmological horizon's boundary
  modes (mirror tower's included) on the exterior half of the generators, in the restricted state, with invariance
  of the field's state under the static flow for one nonzero time or a static-time mean; evenness then follows from
  clause (viii) of the de Sitter entity (mirror part argued there). No new postulate: the reading is a clause of
  this premise. Version 1's clause (a) follows from version 2's, so the three dependants hold given nothing more.
- "Why these are not covered", the refutation condition for (a), the technical, lay and one-liner levels and the
  title follow; clause (b), its refutation condition and the list of dependants are unchanged; credit and
  amendments entries added (kind restatement); lineage gains the de Sitter entity. Postulate: no check.
- For the maintainer: the patch names the de Sitter entity by claimref, so it is accepted first; the three
  dependants pin this premise @1 and need repinning to @2 (content read: unaffected).

check4: pending (orchestrator)
- (after the central gate) W413 on check_dilation_separates_odd_elements_and_finite_chains_do_not_give_evenness: rewritten with computed and pinned values (first separating step and gap per sample, the time-mean bounds 1, 7/16, 19/100, the squares 2, 4, 5, the count of generators anticommuting with the volume element 4 and 0, a fingerprint FP_SEP); runcheck 5 of 5. check4: pending (orchestrator)
- W215: proof-main.tex now cites the three pinned premises by claimref where used (horizon-translation in (iii), the conformal-covariance Fact and the Weyl-flat theorem in (vii)); lint 0 errors 0 warnings, runcheck 5 of 5. check4: pending (orchestrator)
