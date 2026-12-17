# Fixes B, run 2026-12-17-daily

Entity: synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature
(version 1, id and title unchanged, the one pin unchanged). Verdict received: SOUND WITH FIXES (wording).
Only entity.md was edited; proof-main.tex, check.py and coverage.yaml are unchanged.

## Fix 1: the one-liner
Applied verbatim. The shorter sentence keeps every qualification of the old one that bears on the verdict
(levels 0 and 1 for the forms, levels n <= 2 for the reciprocal, "a hypothesis", the ratio not fixed, states
and completeness untouched, (AF) and (TT) neither derived nor used). It drops the two displayed formulas and the
words "linear" and "antilinear", which are in the formal and technical levels; no qualification is lost, so
nothing was added back.

## Fix 2: the level restrictions below the formal level (qualified, no pin added)
- Lay: the comparison of sizes is said to be worked out on the two simplest families of solutions in each
  space (levels 0 and 1); inversion of positions keeps each helicity where it is "on the levels checked (0 to
  2)".
- Reading: the reciprocal "keeps each space on the levels where (iii) is proved (levels 0 to 2; on every level
  given the stored generation of the polynomial solutions at every degree, which is not pinned here), and on
  levels 0 and 1 every invariant form is compatible with it".
- Technical: "keeps each space there" (the three lowest levels); "on the same two levels the reciprocal
  conjugates every invariant form".
- Note (extraction.note): the verdict sentence now carries "(shown on levels 0 and 1)" for the forms and "on
  the levels where this is proved (0 to 2)" for the reciprocal, with one sentence saying that both extend to
  every level given generation and uniqueness of the form at every level, which the stored result on the
  storey's helicity modules states and which is not pinned here.

Next step for the campaign log (the route to every level, not taken in this round because it needs a new pin):
pin synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-
curvature@1. Its clause (iv) (generation at every degree) supplies the hypothesis of the conditional last
sentence of clause (iii), so K_2 C_t = -C_t Pi holds on every level. Its clause (v) (the invariant form at every
level is fixed by its lowest-level constant) extends clause (iv) here by the pullback argument: a -> <Theta a,
Theta b>_{-t} is an invariant Hermitian form on V_t because Theta X = +-X Theta for every generator, and the
same for Pi with a conjugation and for K_2 within one space; an invariant form fixed by its constant then gives
the three displayed formulas on every level. Cost of the pin: one more postulate in the cone
(hawking.joint-j3-s-wave-reduction), unused; Premise (TT) stays out. To be done together with the
self-contained pass asked for in day 3's decision 10.

## Fix 3: "no stored result supplies it"
Reading, replaced as worded in the report: "That requirement is a hypothesis; no stored symmetry of the free
curvature supplies it (the stored locality theorem fixes the modulus of the ratio for a quantum field of the
two-part form, a different hypothesis, not used here)."

## Rebuttals
None. Nothing in the report was contested; the sign convention of the reflection on values (the reciprocal's
constant -1 at helicity two against +1 at helicity one) was confirmed by the report's own perturbation and is
already stated in the note.

## Checks
`flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/<id>/check.py`: 5 of 5 pass
(check_conjugation_table_of_the_two_reflections,
check_reflections_exchange_the_two_tube_point_spaces_on_levels_zero_to_two,
check_reciprocal_keeps_each_tube_point_space_on_the_lowest_level, check_reciprocal_on_level_one_samples,
check_forms_under_the_reflections_and_the_compact_generators_on_the_lowest_level), premise touched: the pinned
tube-point theorem only. The check was not changed in this round.

Style scan of the four store files for em dashes, the excluded words, "referee" and "kill condition": none.

check4: pending (orchestrator)
