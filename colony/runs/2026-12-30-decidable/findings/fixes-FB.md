# fixes-FB: fix round on the two harmonics entities (referee report verify/RF.md, sections 2 and 3)

check4: pending (orchestrator). Gates run here: colony/runcheck.py and tp.lint on both entities, clean
(12 check functions pass, 0 errors, 0 warnings).

## synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness (SOUND)
- Optional point applied: the formal level's closing paragraph now says that this is the content of the
  classical theorems on spherical monogenics and on the Dirac spectrum of the sphere (Delanghe, Sommen and
  Soucek; Camporesi and Higuchi; cited from memory), derived without import. No clause, proof step or check
  changed.

## synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness (SOUND WITH FIXES, minor)
1. Check (the surviving perturbation). check_surface_operators_on_trace_free_symmetric_fields now also tests
   fields with a trace: div_S P = 0 on the sphere; the sum without the trace term x tr h equals -2x and is not
   zero; and div_S (f P) = grad_S f for f = x_1 x_2. The proof of (i) gained the two-line derivation of
   div_S (f P) = grad_S f. Confirmed: with the trace term deleted from div_S h in a copy of the check, that
   function now fails (it passed before).
2. Sample counts in the proof text, corrected against the check: (i) six trace-free fields (every other one of
   the eleven samples), not eleven; (ii) five fields (four samples and a quarter turn) and three functions,
   fifteen cases, plus the nonzero instance on a harmonic of degree 2 and its quarter turn; (iii) every other
   stored harmonic of degree at most 4, and the norms on two harmonics of each of the degrees 2 and 3;
   (iv) the curl identity on six samples and one more field, and the seventeen fields named as eleven samples
   and six quarter turns.
3. Clause (viii), Reading: the statement now says that the use of (C1) needs also that each channel part of a
   solution is itself a solution; that the equations do not couple different degrees follows from the same
   rotation covariance; that they do not couple the two parities needs covariance under reflections as well,
   since rotations do not separate Z_Y from *Z_Y, or the stored closed forms; all argued, none proved here.
   The proof's last paragraph carries the argument (rotations commute with the projections onto the degrees;
   a reflection reverses I_3 x and so the quarter turn). The technical level and the note say the same.
4. Formal closing paragraph: "This is classical (T. Regge and J. A. Wheeler; F. J. Zerilli; J. W. York; cited
   from memory), derived here without import", and it now lists what stays argued.
5. One-liner: "the harmonic-analysis part of (C1) derived; its covariance clause (no dependence on m, no mixing
   of channels or parities) argued".

## Rebuttals
None.

## Bridge notes
The note addressed to cluster F (the plane xi_8 = xi_9 = 0 is not kept by the one-loop flow) concerns FA's
entity and the record of op.einstein-from-the-field-theory; it asks nothing of the two harmonics entities.

## Changes to "Decisions for Leon" (attack-FB.md)
- Decision 2 is widened: the covariance derivation to queue should cover three statements, not one: no
  dependence on m, no coupling of different degrees (both from rotations), and no coupling of the two parities
  (needs reflections, or a reading of the stored closed forms of the two parities). Recommendation unchanged:
  queue it.
- The proposed record text for op.helicity-per-boundary-mode should read "What stays argued in (C1) is the
  covariance of the first-order equations about the static field under rotations and reflections (no dependence
  on m, no mixing of channels or parities)".
- The referee's wording for the other problem is adopted in my proposed record text: "one-loop running,
  conditional", not "the coupling is derived".
