# fixes-UA: fix round, run 2026-12-09-promising (referee RU, decisions D3, bridges B1, B3, B5)

Every fix RU lists for UA is applied; nothing is rebutted. Gate used: only
`flock /tmp/gate-0.lock python3 colony/runcheck.py <folder>/check.py`.

## 1. synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (SOUND WITH FIXES)
RU's first option, verbatim in substance, at every place that writes the map:
- entity.md, clause (iii): w = (1 + gamma_0) q; (psi gamma_0) w = psi w; D psi I sigma_3 = m_0 psi gamma_0 iff
  (R_{I_4} D - m_0)(psi w) = 0, "the sign of the stored Dirac line S(k) = (k - m)^{-1}" and of the stored bulk
  kernels; one clause added saying that (1 - gamma_0) q reverses the sign of m_0 and carries the unit the same way.
  The extraction note's map is corrected too. Technical, lay and one-liner do not write w and are unchanged.
- proof-main.tex, (iii): (1 + gamma_0) throughout, the signs of the odd and even parts in the two injectivity
  arguments, the mass line, and one sentence giving the plane-wave form (p - m_0) Psi_0 = 0.
- check.py: w and w2 swapped; the check now pins gamma_0 w = +w, (p - m)(psi w) = 0 on solutions of mass m (rank 4
  on mass -m), and for w2 = (1 - gamma_0) q: gamma_0 w2 = -w2, R_{I sigma_3} -> R_{I_4} as well, (p + m)(psi w2) = 0.
  The wrong comment ("the sign of m as stored") is replaced. runcheck: 5 of 5 pass.
Version stays 1 (not yet accepted). Lint, checkone, mutants, check4 not rerun here.

## 2. Patches, regenerated from the store by work/UA/patch_all.py (eleven folders under work/UA/patches/)
Referee fixes to the four of the attack round:
- bulk-hadamard-states-restrict-... (5 -> 6): W405 fixed by `premise("<two-units>")` in
  check_good_part_projector_drops_the_mass (the check that compresses the kernel); the proof's map is now
  psi (1 + e_0)(1 + e_3 e_0)/2. runcheck 4 of 4 pass.
- dirac-causal-propagator-... (5 -> 6): premise() added in check_projector_algebra_of_the_null_trace. 6 of 6 pass.
- hadamard-scaling-limit-premise (8 -> 9): premise() added in
  check_projector_identity_and_null_flux_of_the_dirac_current. 3 of 3 pass.
- imported-dimock-... (3 -> 4): the note is rewritten for this Fact alone: the doubled apostrophe is gone and the
  boilerplate (left multiplications, the null vacuum, "check.py is unchanged") is deleted.
  In the three derived patches the note's last sentence now says that check.py gains one premise() call.
New, by D3 and RU section 4:
- h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge (1 -> 2), kind (a): clause (iv) gets the
  carrier-unit sentences of the restated r-on-the-eternal-hole, with RU's corrected wording used verbatim ("a state
  is gauge-invariant for both readings exactly when its symbol commutes with the chirality Gamma ...; at m_0 = 0
  either unit may be chosen as the carrier's, for m_0 > 0 only the right unit"). two-units@1 pinned, premise() in
  check_dilations_are_unitary_move_profiles_into_the_edge_and_fix_the_null_vacuum. runcheck 5 of 5 pass. Only
  clause (iv) is touched; if another draft of this entity changes clause (v), the two merge as one version 2.
- Six one-sentence restatements (version + 1, credit, amendments kind restatement, extraction note; the sentence
  "The unit and gauge invariance." appended at the end of the formal statement; two-units cited in text, not
  pinned; check.py byte-identical, so not rerun): dirac-states-restrict-... (4 -> 5), field-strength-cancels-...
  (6 -> 7), hadamard-dirac-states-scale-... (6 -> 7), hadamard-state-gives-the-late-time-... (2 -> 3),
  collapse-hole-dirac-modes-... (2 -> 3), hadamard-deposit-premise (4 -> 5).
The four changed checks were run from the patch folders with premises resolved in the live store (which holds the
new entity); no scratch copy of the store was needed since no premise of theirs is itself patched in content.
All eleven front matters parse as YAML. Not run: lint, checkone, mutants, check4 on any patch.

## 3. Table
After review my half reads (a) 11, (b) 111, (c) 0 (was 4 / 112 / 6): the six (c) rows are (a) by RUN.md's
criterion (definition of gauge invariance), and h-e-on-the-eternal-hole moves from (b) to (a). attack-UA.md
carries this amendment in its status line; the table rows are left as first written.

## 4. Bridges
- B1 (b): "this is that touch": done by the h-e patch above. B1 (a): the patches raise versions that new H
  entities pin; nothing repinned here, as instructed.
- B3: its reference to the map with (1 - gamma_0) is now (1 + gamma_0) and (R_{I_4} D - m_0); whoever cites
  two-units (iii) for (HHI-D) should quote the fixed form.
- B5: addressed to KB and UB; no action for UA. For the maintainer's conventions edit: the three presentations of
  the unit are right I sigma_3 (even field), right I_4 (bispinor ideal), central -I_5 (odd extension).

## 5. Left for Leon or the maintainer
- hadamard-deposit-premise is a postulate; its one-sentence restatement is drafted under D3 but is Leon's to accept.
- The six one-sentence patches cite two-units in text only. If the maintainer prefers a pin, each needs a
  premise() call in one check (and the postulate cannot take one).
- The sentence added to the six speaks of "the even values of the generator field"; in hadamard-deposit-premise,
  which has no generator field, the maintainer may shorten it to its first clause.

check4: pending (orchestrator)
