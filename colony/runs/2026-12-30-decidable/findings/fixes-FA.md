# Fixes FA: synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point

Referee report: verify/RF.md, section 1, verdict SOUND WITH FIXES. All nine fixes applied in place
(entity.md, proof-main.tex, check.py); no rebuttal. Gates run in the fix round, as FIXROUND.md allows:
`python3 colony/runcheck.py store/claims/<id>/check.py` (8 of 8 pass) and `python -m tp.lint <id> --store store`
(0 errors, 0 warnings). check4: pending (orchestrator). Mutation test: pending (orchestrator).

## Per referee point

1. Lay level, tilt sentence: replaced with the referee's wording (a numerical calculation, under two
   assumptions: the four numbers zero at one energy, the self-couplings starting from one simple set of values;
   for the other starting values the calculation does not apply).
2. Reading, tilt sentence: replaced with "On the branch of (viii), with the tree reading imposed at m_t or at the
   ceiling, the doublets do not reach the coupling of the tilt fit at any scale of the range (computed) ...; on
   the stored transmutation branch nothing is concluded above a few TeV"; the sentence on the retired hypothesis
   (P1) is kept. The two other figures of the Reading (xi_N moves by 0.02 to 0.035; B between 7.1 and 9.7) now
   carry "computed, on the branch of (viii)".
3. Clause (viii), last sentence, and Step 9 of the proof, last sentence: "The conclusion is computed: it follows
   from the proved criterion of (vii) once Theta < 1 along the flow, and Theta is known from the numerical
   integration, with a margin of a hundred; the exact check covers the couplings frozen at their values at m_t
   only." The downward value is added: Theta <= 0.0082 (my run: 0.0081; the referee's: 0.00813). The same
   weakening is made at the technical level and in the one-liner ("a sign criterion ... is proved, and on the
   branch ... a numerical integration (not certified) finds it met ..., so the tilt window is not reached there;
   on the transmutation branch nothing is concluded above a few TeV"). The title makes no claim about the window.
4. Clause (vii): added "For decreasing t the same holds with the largest eigenvalue of a - D in place of delta."
5. Clause (iv), label: now "proved given (A), (Z); the Weyl part of gamma_1 given (L)".
6. Hypotheses: added, under (Z), "Standard one-loop rules are used and not derived: the second-order term of the
   effective action with free contractions, and the one-loop energy as half the frequency integral of the
   logarithm of the determinant."
7. Extraction note and check: the four-component instance is now in the check, in exact arithmetic
   (check_linear_system_of_the_four_curvature_couplings: k_1 = lambda/4 = 3/28, the other quartics zero, the
   family coupling on c only with y_t^2 = 1/2, g = 2, g' = 1; the form A = N + m of one doublet is an eigenform
   with factor 12 lambda + 6 y_t^2 - (9/2) g^2 - (3/2) g'^2 = -159/14). The note now says so, and names
   arXiv:1407.3141, equation (7), as confirmed in review and not read by the author. The proof's Step 6 states the
   instance.
8. Reading, unreadable sentence: replaced with "so xi_8 = xi_9 = 0, one of the conditions that remove the stored
   counter-model of ..., is not kept by the running unless ...".
9. Optional strengthening, done. I rederived the referee's route and added it as a second route: the vectors and
   scalars as one block of 24 components with the mixing as a connection; E = -Ric - (3/4) M_V^2 on the vectors,
   -S + G on the scalars; sum of tr [omega, omega]^2 = -(3/2) tr M_V^4; the curvature of the vector index adds
   R_s tr M_V^2 to the sum of tr Omega^2. The integrand of a_4 of the stored Fact is then half the gauge and scalar
   part of B, exactly, on the flat field and on the Einstein static field. It is stated in clause (iii) (labelled
   computed exactly, a second route), in Step 3 of the proof, under (Z), and checked by a new function,
   check_stored_heat_kernel_coefficient_gives_the_static_logarithm_of_the_gauge_and_scalar_block (wired in
   checked_by; pins the Fact, the Krein-quartet result and the closure result, all already in `uses`). (Z) is not
   removed: the Fact is imported, partly from memory, and stated for closed Riemannian manifolds, so the
   zero-point reading stays as the first route and the statement says the two agree. Scratch: work/FA/heat_block.py.

Check tightening: the referee's four perturbations were all caught; no check was found vacuous. One of my own
scratch runs printed a float from an integer division on an empty sum; the entity's check has no such division
(sums start from Fraction zero in the new helpers).

## Coordinator's point (5): the computed ledger

Not changed, and it cannot be changed from my folder. Exactly why:
- The store computes the ledger in tp/derive.py::ledger from the pins alone: an entity is "essential" when every
  derivation has at least one pinned premise that is a transport root or is itself computed essential; "absent"
  only when no pinned premise of any derivation is essential or convenient. No front-matter field enters: a
  declared `ledger:` is not read by that function, it is a maintainer-only field (E601 "only a maintainer may
  declare a ledger class"), and no entity in the store declares one at present.
- My entity has one derivation. Of its twelve pins, nine compute essential (the four-couplings result, the one-loop
  closure result, the D-term action, the linear rung field, the attachment modules, the Krein-quartet result, the
  stored quartic running, the Kasner tilt result, the tree-level result) and three compute absent (the heat-kernel
  Fact, the vacuum-polarisation theorem, the imported quartic running). The essential ones define the object of
  the statement (the rung field, its generators, forms, family coupling, the stored spectra) and each is touched
  by premise() in a check; dropping them would unpin what the statement is about and misrecord the dependence.
- So "essential" here means "about an object built from the transport", not "the argument uses the transport".
  The stored closure result (synthesis.one-loop-closure-...), whose text also says transport-absent, computes
  essential for the same reason; the two harmonic results compute absent because their only pins are absent.
- What I did instead, inside my folder: the Reading and the note now say that the argument is transport-absent,
  that the object is the series' own, and that the ledger the store computes follows the pins and is therefore
  that of the defining results. The text no longer contradicts the computed value; it explains it.
- What would make the site show "absent": a maintainer's declared ledger class on this entity (and on the closure
  result), if the site is made to prefer a declared class; or a change of the computed rule. Both are outside
  my folder.

## Bridge note (findings/bridges.md, cluster F)

"The plane xi_8 = xi_9 = 0 ... is not kept by the one-loop flow when both family couplings are present. To be
recorded on that problem." The entity's Reading carries the sentence, with FB's qualification. Proposed text for
the record of op.einstein-from-the-field-theory (the maintainer's edit, not mine): "(30 December 2026.) On the
stored content the condition that removes the linear rung field's counter-model, vanishing couplings to
$\operatorname{Re}Q$ and $\operatorname{Im}Q$, is not kept by the one-loop running when both family couplings are
present: from the tree reading $\xi_{8} + I_{4}\xi_{9}$ runs with $-4\bar{y}\tilde{y}$
(\claimref{synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point},
clause (vi); a statement in the components in which the kinetic form is the unit one)."

## Changes to "Decisions for Leon" (attack-FA.md)

- New, 7: the ledger shown for this entity (and for the stored closure result) is "essential" because the
  computed ledger follows the pins; whether to declare a ledger class on such results, or to let the site show
  the computed one with the text's explanation. Recommendation: declare "absent" on both if declared classes are
  to be used at all; otherwise leave as is.
- Changed, 3: the one-doublet comparison is now in the check, and a second source (arXiv:1407.3141, eq. (7)) was
  confirmed by the referee; the question whether to import one of them as a Fact stands, recommendation unchanged
  (prior art only).
- Changed, 6: the tilt conclusion is labelled computed at every level and restricted to its branch; a certified
  enclosure of Theta along the flow would turn it into a theorem on that branch. Not done.
- Proposed record text in attack-FA.md, to be read with this restriction: replace "and never reaches the tilt
  window (computed, not certified)" by "and does not reach the tilt window on the branch with the quartics at the
  D-term point at $m_{t}$ (computed, not certified); on the transmutation branch nothing is concluded above a few
  TeV".

## Second pass (verify/RF.md, "Second pass": SOUND WITH FIXES, wording only)

All four insertions applied as written; no mathematics or check changed.
1. One-liner: "a numerical integration (not certified) from the tree reading imposed at m_t or at the ceiling finds
   it met ..."; technical: "there, with the tree reading imposed at either end of the range, over the whole range
   ...". Without it the bound on xi_N was false, X_N at the start being free.
2. Lay, last paragraph: "checked with exact arithmetic apart from that numerical step".
3. Proof, Step 9: Theta reaches 0.0101 (was 0.0100), agreeing with clause (viii).
4. Reading, ledger sentence: "The ledger the store computes from the pins is essential, because the results that
   define the rung field are; that describes the object, not the argument."
Gates after the edits: runcheck 8 of 8 pass; tp.lint 0 errors, 0 warnings. check4: pending (orchestrator).

## Final gate (W215, proof never cites a premise)

Six pinned premises were used by the proof without a \claimref; each is now cited at the step where it is used,
with no change of mathematics and no pin removed: the linear rung field and the imported general quartic formula
in Step 0, the D-term action and the tree-level result in Step 7, the stored quartic running and the Kasner tilt
result in Step 9. The entity is new, so its version stays 1 and no orig-proof file is made.
