# Referee RS2 (gate lock 1, second pass): synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records

Blind: findings/ and work/ not read. Read: REFEREE.md, verify/RS.md, the restated entity in full (entity.md,
proof-main.tex, check.py), the cited clauses of born-weights@1 (formal), mixtures@1 (ii), (iv)(d),
restrictions@1 (i), and the one-liners and weight/sea-level text of singularity.q-joint-quasi-freeness-s-wave@5,
singularity.rate-models-kinematic-inputs-l-u@2, synthesis.premise-window-reading-of-the-atom-ladders@1.

## Verdict: SOUND WITH FIXES (two fixes, below)

## Gates
- `flock /tmp/gate-1.lock python -m tp.checkone <id> --store store`: 6/6 pass.
- `tp.lint <id> --no-run`: 0 errors, 0 warnings.
- Past cone (derive.logical_graph / cones / conditions): 48 entities, holds given (P) only. The new-rung theorem
  (cone 188 with postulates) is no longer in the cone. Pins at current versions: born-weights@1, mixtures@1,
  records@1, ladder-pairs@4, fock-module@6.
- premise() vs pins: every pin has a premise() call (born 1,2,3; mixtures 1; records 6; ladder 1,4,5; fock
  1,2,4,5,6) and every premise() call is pinned.

## Own work (verify/RS2/)
- `recompute.py`: commutant of K computed as 4^l - rank(ad_K) on the blade basis of Cl(l,l) in GA.py (no fock.py,
  no partition counting). One side, weights 1/2..(2l-1)/2: 2, 4, 8, 18 (l = 1..4), agreeing with (iv)(c),(d).
  Straddling window -1/2, +1/2: dimension 6 against 4 (empty and full string both at 0); one mode alone cannot
  coincide (dimension 2), so the first coincidence is at two modes: the new clause is right. Also: odd part of
  the commutant is zero for the straddling windows of 2 and 3 modes (evenness (a) for every window confirmed);
  the straddling analogue z = (1 + v0 v1) Pi_empty gives a stationary atom with on_j = 1/2 at two modes. Note: the
  clause needs the two modes -1/2 and +1/2 (a contiguous window); -3/2, +1/2 give no coincidence (dimension 4).
  The entity names the weights -1/2, +1/2, so it is correctly stated.
- Perturbations (copies in verify/RS2/P1, P2, baseline P0 passes 6/6; run.py runs a copy):
  P1 negative-weight modes counted as holes of weight |w| in `levels` (only the straddle lines see it): FAIL
     (stationary check), caught.
  P2 resonant state replaced by z' = (v0 v3 - v1 v2) Pi_empty (tests the sign of O that the proof leaves to the
     check): FAIL (stationary check), caught.

## H1 to H6, level by level
- H1 (identification with (U)): resolved at every level. Title "as purity"; one-liner, technical, lay ("what the
  Born account needs is purity of the state of the whole; the series assumes purity so far only for the
  black-hole rate model"), formal Reading (1) and Scope, extraction note ("fired in a weaker form", scope of (U)
  left to the maintainer). Premise (A) no longer identified (Reading (1), extraction note). Consistent now with
  the companion on mixtures ((GS) local, not (U)).
- H2 (resonance scope): resolved. Window of weights j + 1/2 on one side of the sea level named in formal (iv)
  Scope, technical, one-liner, lay ("starting at one half"); "need not be quasi-free" in (iv), technical,
  one-liner; non-quasi-freeness of the resonant atom proved (on0 on3 = 1/2 vs 1/4); straddling coincidence added
  at formal (iv)(d), technical, proof, check; Reading (3) restated as RS asked. Sea level at k = 0 with k in Z
  matches (Q)@5. One labelling defect introduced by the restatement: fix 1.
- H3 (lay sentence false as worded): resolved verbatim; formal (iii) adds the counterexample sentence; Reading (2)
  restated.
- H4 (cone through the new-rung pin): resolved. Pin moved to lineage; the direct sum and the sign changes are
  proved inline in (iii) (blades argument, checked); Scope says the theorem is related and not a premise.
- H5 (Fock model unpinned): resolved. fock-module@6 pinned and premise()d in five checks; the proof states the
  identification (basis vectors, transpose, trace / 2^l).
- H6 (duplication): resolved here. Schur step replaced by the citation of mixtures (ii) (the proof of (i) as
  restated is correct: sharp => extreme from born-weights (iii); extreme => sharp from mixtures (ii) with s > 0);
  (iii) cites mixtures (iv)(d); the convention note is in the formal Setting and the extraction note. The atoms of
  a mode algebra are cited from restrictions (i), but that entity is not pinned: fix 2. (The matching convention
  note in the two companions, F3/G2 of RS, is not yet there; outside this entity.)

## Fixes
1. Formal (iv)(e), last sentence, is inside a clause labelled "proved" but rests on the state clause of Premise (Q),
   which is neither pinned nor in the cone (correctly so: pinning it would bring postulates back, H4). Replace
   "The stored joint state, quasi-free and thermal by the state clause of Premise (Q), is a product state of this
   kind, so it is a mixture of occupation atoms, not uniquely at a resonance; the state of (c) is not that state."
   by "(Argued, not proved here: by the state clause of Premise (Q), which is not a premise of this result, the
   stored joint state is quasi-free and thermal, hence a product state of this kind over the reals, so it is a
   mixture of occupation atoms, not uniquely at a resonance; the state of (c) is not that state.)" The content is
   right (quasi-free, KMS for a K diagonal with distinct one-mode weights gives a diagonal two-point function,
   hence a product state with t_j strictly between 0 and 1).
2. Formal (i) ("In a mode algebra the atoms are the Pi_z (Theorem restrictions..., clause (i))"), the proof of (i)
   and the extraction note cite synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs,
   and check.py's docstring relies on it (sharp on an atom iff D has rank one), but it is not in
   derivations.main.uses. Add `synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs@1` to
   uses and `premise("synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs")` to
   check_fock_model_carries_the_mode_algebra_and_the_vacuum_projector_is_an_atom. Its cone holds (P) only
   (46 entities), so the cone stays postulate-free. (Alternative: drop the sentence from (i) and the proof.)
Optional: extraction note, "clause (v) shows the weights of records do not depend on sharpness" -> "clause (v)
   shows, in its model, that the weights of the records do not depend on the spectator's weight".

## New overclaims
None found beyond fix 1. Reading (2) ("false for the state the store selects") is labelled argued and scoped to
the ladders of the atom; Reading (4)'s extension to many pairs is labelled argued.
