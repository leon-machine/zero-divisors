# fixes-TB: fix round, cluster T (adversarial)

Sources: verify/RT.md (E2 OVERSTATED, E3 SOUND WITH FIXES), findings/bridges.md (L7, C5), FIXROUND.md
(decision DT). Only `flock /tmp/gate-1.lock python3 colony/runcheck.py <check.py>` was run. No rebuttal:
the referee's counter-frame was recomputed from the gauge field and is right.

## E2 `synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order`: restated
The id (folder name) is unchanged; the title is now "Order of the central wall counted in the background
radius: two at a charged centre" (the maintainer may wish to rename the id to match).
- Title, one-liner, technical: the referee's weaker statement, verbatim in the one-liner and technical
  (order two in the background radial coordinate r; counted in x = r^2/N the same module has Gram
  diag(-1, x, -1, -1), first order, (0,3) and (0,4); within frames with angular generators x^c d theta no
  coordinate does this when Mq != 0).
- New clause (iv'), the counter-frame: frame (r dr / sqrt N, dt_S, mu_1, mu_2), Gram diag(-1, x, -1, -1),
  det -x, transition diag(N^{-1/2}, 1, 1, 1) smooth in r, y = r / sqrt N with x = y^2, boundary-tame and
  tame on the double with s = x; why (iv) is not contradicted. Proof paragraph added. New check
  `check_counted_in_the_dying_entry_the_same_module_is_first_order` (Gram from the gauge field at 36 points
  where N is a rational square; 2N - rN' = 2q - 2Mr + (2 Lambda/3) r^4; signatures), added to checked_by.
- Clause (iv): heading "(No collar coordinate with pure-power angular weights ...)", and a sentence pointing
  to (iv').
- Clause (ii)(b): "(T3) fails for the defining function r" in the same sentence; "(1,3) on both sides in
  this continuation"; a sentence that the order two is an order in r.
- Clause (iii): heading says "First order in r"; summaries no longer say "only".
- (ii)(a), (iii): "boundary-tame, and tame on the double" (TA's entity cited for the words, not a premise).
- Lay: second and third paragraphs replaced as the referee wrote; "no relabelling ... undoes this" and "marks
  where the class of tame walls ends" deleted; free fall restricted to no cosmological constant and unit
  energy; a sentence that charge is a number in the field and no electric field is treated.
- Note: "with the background radius as the counting function"; "no change of collar coordinate repairs it"
  dropped; decision (2) is now the main one (which function counts the order).
- "All six clauses" -> "All seven clauses".
runcheck: 9/9 PASS.

## E3 `synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces`: fixes 1-6
1. Past cone: the referee's sentence added verbatim to the close of the formal statement; the note now names
   the full path and the importing edge (gauge-trajectory-unipotent-ray -> type-n-only-type-n), and says
   unpinning is not possible without re-deriving H on the cover. Decision (2) repointed to that edge and
   marked moot under decision DT.
2. Reading of "tame" in (ii), technical, one-liner and decision (3): now the strong reading (a frame of the
   module, transition smooth in u and invertible at u = 0, with Gram smooth in rho and a simple zero of the
   determinant). Decision (3) says the weak reading is NOT to be adopted and why (the faces pass it).
3. Field-free caution added to (iii) verbatim, to the technical level, and to the proof (the sigma = 0 case
   of the existing face check covers it).
4. "corrects" -> "qualifies" in the note, with the referee's reason; lay sentence replaced verbatim.
5. "counted in rho" added to formal (iv) and the technical sentence on forcing; the proof notes the
   a_l = 1/2 pattern one level up.
6. (ii): "boundary-tame, and tame on the double"; (iii) and the proof say the stored criterion is used in
   its one-sided form.
Bridge L7 / C5(c): clause (iii) now states that the smoothness clause of TA's Setting (B) cannot be dropped
from its clause (1), with the faces as the example, and (ii) says TA's (B) and (X) hold on each open annulus;
TA's entity is cited by \claimref in the text and named in the note as not a premise. C5(b): noted as moot
under DT. C5(d): for TA to amend its table and record text.
runcheck: 6/6 PASS.

## Consistency with Leon's decisions
DT (tameness a definition; scope: neutral centres in, the charged centre counted in r and the Kerr ring
faces out): both entities now say exactly this; E2 adds that counted in the dying entry the charged centre is
boundary-tame of another type, which the scope note should mention.

## For the orchestrator
- Both entities cite TA's entity by \claimref without pinning it under `uses` (words and a necessity remark,
  not a premise). If lint objects, replace the \claimref by the plain id.
- E2 gained one check function; mutants was not rerun (fixers run runcheck only).
- findings/attack-TB.md is not rewritten; where it says the charged centre "fails (T3)" read "counted in r",
  and its proposed record text for op.kerr-ring should say "qualifies" where it implies a correction.

check4: pending (orchestrator)
