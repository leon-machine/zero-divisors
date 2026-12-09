# fixes-KB (fix round, run 2026-12-09-promising)

## Entity synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields
Referee verdict (verify/RK.md, section 2): SOUND WITH FIXES. Every fix applied in place; no rebuttal.
1. Past cone (KF). The triangle-anomaly result is no longer in `derivations[].uses`; it is in `lineage.motivated_by`
   and stays a mention (claimref) in the formal text. `premise(TRIANGLE_ID)` removed from
   check_stored_half_has_one_invariant_mass_form_and_eight_dirac_forms_in_doublets and from
   check_chiral_dirac_loop_numerator_and_its_contraction_with_the_external_momentum, and the unused constant deleted.
   The note now carries the referee's sentence verbatim ("Clauses (i), (ii) and (iv) use no postulate; clause (iii)
   is a statement about the module it defines, and the stored premises enter only through the identification of that
   module with the series' generation.") and says the triangle result is mentioned, not a premise.
2. Real points in (ii): the parenthetical replaced by the referee's wording verbatim.
3. Lay: "matter family" replaced by "multiplet (a set of particles the force turns into one another)".
4. Referee's suggestion (cross-citation): clause (iv) now cites the one-loop self-energy entity by mention for the
   unbroken directions with vector-coupled loops. No pin.
5. Bridge B5: one sentence in the opening paragraph of the formal statement naming the correspondence of units
   (central -I_5 here, right I sigma_3 on the even field, right I_4 on the bispinor ideal; the two-units result,
   clauses (ii) and (iii), by mention, no pin): the axial terms of (i), (ii), (iv) are that result's statement that
   the operator reverses the mass.
Statement, proof and numbers unchanged. Gate run: `flock /tmp/gate-1.lock python3 colony/runcheck.py .../check.py`:
6 of 6 PASS; premises touched are now the Yang-Mills tree theorem, the 't Hooft-Feynman result and the slot-content
result only.

## Bridge B4 (findings and proposed record text only; no entity)
attack-KB.md, R4: the sentence "no perturbative condition distinguishes sixteen from fifteen" is restricted to the
twelve stored generators, and the three rows for X = 5 - 2N are added from the script (work/KB/r1_anomaly.py):
(tr X, tr X^3, tr X^2 Y, tr X Y^2, [SU(2)]^2 X, [SU(3)]^2 X) = (0,0,0,0,0,0) on the sixteen with the empty state as
singlet, (-5,-125,0,0,0,0) on fifteen, (-10,-250,0,0,0,0) with the full state as singlet; tr N = 40, 40, 45. These
agree with the bridge-hunter's numbers. A proposed line for op.order-four-anomaly-and-sixteen is in the findings file.

## (KF) version 6, drafted by D4 (a patch, not applied to the store)
work/KB/patches/synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields/entity.md (the stored folder
holds entity.md only; postulate, no check). Version 5 -> 6, credit entries (Leon Butler, decision D4; Claude Fable
5.2, drafting), amendments entry (kind restatement, evidence: two checks of the chiral entity), an extraction note.
Changes:
- (K4) interacting clause: the scattering operator commutes with the charge "as a formal series with the switching
  function kept ... up to divergence terms (the adiabatic limit is not asserted, since version 6)".
- "What of (K4) is covered": new item (4) citing the chiral first-order theorem; colour with the stored quarks, taken
  alone, marked as within the Hurth Fact (colour annihilates every Dirac mass form); "what remains premised" is now
  (a) the weak and hypercharge directions with chiral couplings and the two doublets as ONE item, and the charge of
  the whole algebra acting together, (b) gauge fields with matter on gravitational backgrounds, plus the Coulomb-gauge
  loop rules; the adiabatic limit removed.
- A dated note (9 December 2026) on what changed and what did not; technical, lay and one-liner restated to match.
- Refutation condition, title, status, tags, lineage: unchanged.
Two points for the maintainer: (1) "colour covered" is stated for colour taken alone; the charge of the whole
algebra acting together stays premised, which I wrote in explicitly since D4 does not say otherwise; (2) dropping the
adiabatic limit changed the wording of (K4) itself (commutation up to divergence terms), so the dependants' pins
should be read against it at repin; none of the listed loop results uses the limit.

check4: pending (orchestrator)
