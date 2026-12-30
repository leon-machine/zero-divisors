# Maintainer pass 2, run 2026-12-30-decidable: Leon's decisions of 30 December 2026

LAB = /home/claude/zero-divisors (branch run/2026-12-30-decidable, pull request #98). Three maintainer agents
with disjoint ownership. Read colony/POLICIES.md, colony/BRIEF.md (maintainer role), the "Language rules" and
"Standards" sections of this run's RUN.md, this run's REPORT.md, the verify/*.md reports with their "Second pass"
sections, and the findings files named under your part (their "What the maintainer would change, exactly" and
"Decisions for Leon" sections, as corrected by findings/fixes-*.md and by the referees).

## Leon's decisions (asked as questions; his answers, verbatim in substance)
D1. op.wall-class-invariant (two walls, same ring data, counts 2 and 3): MARK IT SETTLED.
D2. The Euler-class import (read only through a machine summary of a scan): CHECK THE BOOK FIRST; keep the
    import in the pull request, flagged as unverified until the statement is read from the book itself.
D3. op.curvature-coupling-across-subjects (last exit met at one loop under three hypotheses): SETTLE IT.
D4. The stored tree reading "all four curvature couplings zero", which the running shows cannot hold at every
    scale: USE THE CONFORMAL VALUE (replace zero by 1/6, the only value stable at one loop; Leon was told this
    gives B = 0 on the stored content, against B = 8). He chose this against the recommendation to keep zero
    at one scale.
D5. Does the indifference premise's parenthesis "(assignments, orderings)" rule out the selector's hidden
    string: YES. Keep the no-collapse stance; the selector is excluded by the indifference premise and
    op.outcome-selector-premises is closed on that reading.
D6. Premise (I): DROP HAEFNER'S THEOREM AS THE CANDIDATE IMPORT; (I) stays a postulate.
D7. (H_E) branch (1) on the outgoing sector: RESTATE AFTER THE PROOF of the missing case (queue it; no
    restatement now).
D8. Stokes' theorem inside a proved result: ACCEPT AS STANDARD CALCULUS when the statement names it.
D9. Premise (H): RESTATE AS A REGION NOW, labelled computed; this commits to the negative charged-lepton
    branch. (Chosen against the recommendation to keep (H) with a pointer.)
D10. Mirror slopes: SEPARATELY CONSERVED LEPTON FLAVOURS is the store's convention (7821/6734, 1221/922).
D11. Mirror below the premise's scope: NO CLAIM; correct the stored "1.7e-3" to the range found.
D12. APPLY TO #98: the decisions plus the lagging wording (the 28 December note on (H), the mirror premise's
    "1.7e-3", J3's text on the harmonics, the problem statements and success clauses that lag).

## Rules for all three
- Edit only the entities you own (below). Nobody but M4 edits store/open_problems.yaml: M2 and M3 write their
  record changes, as exact text per problem and field (status, statement, success, known paragraph to append,
  attack items to change or add), to colony/runs/2026-12-30-decidable/records-M2.md / records-M3.md.
- An existing entity changed in substance (statement, derivation, status, evidence, an `assumes` edge) gets
  `version` + 1, an `amendments` entry for the new version (kind: correction or restatement; what was wrong or
  what changed; "Leon Butler's decision of 30 December 2026"), keeps every stored file (orig-proof-*.tex
  included) and every credit entry, and adds a credit entry for this version (Leon Butler, direction and
  decision; Claude Fable 5.2 or the model you are, drafting; version: the new version). A wording-only change
  (a dated note, a pointer, a corrected figure in a note) keeps the version. Read two recent amended entities
  first for the exact front-matter form (for example one changed in pull request #97: grep -l "amendments"
  store/claims/*/entity.md | head).
- Do not run tp repin, tp lock, tp build, tp.site or the full check: the orchestrator does, once. List in your
  report every entity whose version you bumped, so dependants can be repinned, and say which dependants'
  content (not only pin) must change; change those you own, name the rest.
- Checks: a changed statement needs its check.py to agree (premise() calls, numbers). Run
  `python3 colony/runcheck.py store/claims/<id>/check.py` and `python -m tp.lint <id> --store store` on each
  entity you touch, and at the end, once:
  `flock /tmp/gate-<n>.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`
  (it will show pin-version errors for dependants not yet repinned: list them, do not fix by hand).
- Candour first. If a decision, applied faithfully, makes a stored proved result false, removes the ground of a
  stored prediction, or contradicts another stored premise or an earlier decision of Leon's, do NOT paper over
  it and do NOT silently restate the victim: apply the decision at its own entity, and for each casualty write
  in your report the id, what it says now, why it no longer follows, and the smallest honest change (lower to
  conjectured, make conditional on a named hypothesis, restate), and apply that smallest change only where the
  entity is in your ownership and the change is forced; otherwise leave it and report. Leon is told.
- House style: no em dashes; never "honest"/"honestly"; never "load-bearing"; Q(v) for the square of a vector;
  macros from store/notation.yaml only; everything in geometric algebra; no agent, run or method names in
  store text; no session links anywhere.
- No git state changes, no spawning, no killing processes, no new imported entity, no new postulate entity
  unless a decision above names it.
- Write colony/runs/2026-12-30-decidable/maintainer-<name>.md and reply in at most 15 lines.

## M2 (gate lock 0): D3 and D4, the curvature couplings
Own: synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field;
the new synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point
(wording only: it may now cite the adopted reading); every stored entity that STATES the doublets' tree-level
curvature couplings or uses their value (find them: search the store for the tree reading, for "B = 8" and the
Sakharov coefficient B on the stored content, for the tilt results that take the doublets' couplings as zero,
for the mixing of the normal pair with the first-order field, and for decision 10 of 9 November 2026 "the stored
reading of the rung doublets' curvature coupling is tree level, xi = 0"); records op.curvature-coupling-across-
subjects and op.einstein-from-the-field-theory (text to records-M2.md).
Do, in this order:
1. SURVEY before editing: the full list of entities and open-problem records that state or use the tree
   reading or B = 8, with for each what changes under xi_N = 1/6, xi_m = xi_8 = xi_9 = 0 (the conformal point).
   Recompute B on the stored content at the conformal point exactly, from the stored weights (the helicity
   weights 1 - 6 xi, 1, -4 and whatever the stored B result uses); do not take "B = 0" on trust. Write the
   survey to maintainer-M2.md first.
2. Apply D4 at the entity that holds the reading: the stored reading of the doublets' curvature couplings is
   the conformal point, adopted by decision of 30 December 2026 as the one value fixed by the one-loop flow
   (cite the running entity), replacing the tree reading of 9 November. Say plainly what kind of statement it
   is (a reading adopted by decision, not a derivation: the stored actions have no curvature term, and the
   running fixes the conformal point only at one loop, under its three named hypotheses).
3. Propagate to what you own, by the candour rule. In particular report, with numbers: what B becomes and
   every stored result or prediction that used B = 8 (the induced gravitational coupling, anything on the
   Sakharov route, the hierarchy statements); what happens to the stored counter-model of
   op.einstein-from-the-field-theory (the mixing of the normal pair with the first-order field is absent at the
   conformal point: is the counter-model removed, and is that stable under the flow, given that the couplings
   to Re Q and Im Q are not generated at the conformal point); what happens to the tilt results (the blue-tilt
   statements that assumed tree-level couplings; the window [1.5225, 1.5481]).
4. records-M2.md: op.curvature-coupling-across-subjects set to settled (settled paragraph: by its last exit, at
   one loop, under (L), (A), (Z); the reading adopted; what is not claimed: the value beyond one loop, the
   tilt's scalar), with statement and success fields brought up to date; the sentence for
   op.einstein-from-the-field-theory revised for the adopted reading.

## M3 (gate lock 1): D9, D10, D11, the neutrino premise and the mirror
Own: neutrino.h-second-stage-hierarchical; synthesis.no-120-excludes-hierarchical-second-stage (pointer only);
pred.neutrino-mass-sum-floor and any other entity whose statement depends on the wording of (H) (find them:
cone of (H)); the new synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120 and
synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term (wording: the convention is now
decided; (H) is now a region); dark-matter.premise-mirror-deposit-thermal-in-conserved-charges; records
op.second-order-breaking and op.matter-asymmetry-origin (text to records-M3.md).
Read findings/attack-QA.md and fixes-QA.md in full, and verify/RQ.md.
1. D9: restate Premise (H) as a region of the real texture with no 120, in the variables the new entity uses
   (state which measure of breaking size: the operator norm ||B|| was recommended over |b0|; they differ up to
   17 times; choose the norm unless the stored wording forces |b0|, and say so), such that the lightest mass is
   at most the stored threshold; say plainly at every level that the region's boundary is COMPUTED by float
   sampling and not certified, that ten points of it are certified exactly (cite the new entity), that the
   restatement commits to the negative charged-lepton branch (delta_c < 0) and what that excludes, and what the
   refutation condition now is. Replace the 28 December note on (H) (its figures are undercut; one sentence of
   it, "positive sign needs size above 1 or M3/alpha >= 1e4", is refuted by a certified point). Then the
   dependants: what the mass-sum floor prediction reads under the region (QA: without (H) only a lower bound;
   with the region, say exactly what is predicted and with which kill condition; Leon's decision of 29 December
   stands: two independent combinations at three sigma). Candour rule: if the stored branch delta_c = +0.286
   used anywhere else in the store is excluded by the restated (H), list every user of that branch.
2. D10: the store's convention is separately conserved lepton flavours; the new mirror entity and the mirror
   premise say so; the other pair stays in the statement as the equilibrated-flavour values.
3. D11: the mirror premise's "1.7e-3" becomes the range found, labelled argued (unbroken phase above 1.78 to
   1.83e-3, any conversion above 1.3 to 1.5e-3, with the first-order origin of the old figure in a note), and
   the scope sentence: below it the series makes no claim.
4. records-M3.md for both problems: no status change; the attack items brought up to date (the certified
   region stays an open item).

## M4 (no gate lock needed; if you run the layers 1-3 check use lock 0 after M2 is done): the records and the rest
Own: store/open_problems.yaml (all edits, including those M2 and M3 hand you in records-M2.md / records-M3.md,
applied last, when the orchestrator tells you they are ready); synthesis.imported-euler-class-of-oriented-vector-bundles;
the indifference premise as stored (scrambling.indifference-structural-premise-series and
one-relation.imported-indifference-instrument: a dated note only, unless a clause must change); Premise (I)
(hawking.premise-i-interface-identification, its "Standing" wording); hawking.joint-j3-s-wave-reduction and
synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional (supporting text on (SH) and
(C1) only); store/conventions.md if D8 needs one sentence there.
1. D1: op.wall-class-invariant set to settled (the form other settled records take: look at one), with a
   settled paragraph: the second exit met as written, given the Euler-class import (flagged unverified, D2),
   Stiefel connectivity, background (G) and the Kunneth formula; what follows (the first exit cannot be met as
   posed); what is NOT settled and goes to a new open problem or attack items elsewhere only if the file's
   conventions call for it (whether ring data with the negative eigenbundle determine k; dimension four;
   definite sides). State the caveat of D2 inside the settled paragraph in one clause.
2. D2: try to read the statements from the book itself this session: Milnor and Stasheff, Characteristic
   Classes (1974), Section 9 (Properties 9.2, 9.3, 9.5, 9.6, 9.7) and Theorem 12.5 (WebSearch / WebFetch for a
   readable copy; a publisher or library page with the text counts, a summary does not). If you read them,
   record exactly what you read and where, and say whether the stored statement matches; if you cannot, add to
   the import entity a plain flag in its note and one-liner: "not yet checked against the book; read through a
   machine summary of a scanned copy" (wording change, version kept), and say so in the settled paragraph.
3. D5: a dated note on the indifference premise (30 December 2026: the parenthesis covers data of a solution;
   an actual string, an allocation of rungs to events and an order of events that nothing in the framework
   determines are excluded by it), no clause changed; op.outcome-selector-premises closed on that reading:
   status settled, with a paragraph saying exactly what was and was not shown (the three new entities; a
   conservative extension relative to premises that are conditions on the state; Bell's theorem as prior art;
   two commuting records on one state) and that the exclusion is by a postulate and a decision on its wording,
   not by a proof.
4. D6: Premise (I)'s Standing wording no longer lists Haefner's theorem as the candidate import (say why in one
   sentence: a reflecting star and one initial state); op.r-premises-external item 10 closed accordingly.
   D7: an attack item on op.r-premises-external: prove the case of the second wedge, then restate branch (1) of
   (H_E) on the outgoing sector. No restatement now.
5. D8: one sentence where the conventions say what a proved result may use (standard calculus named in the
   statement, for example Stokes' theorem), if store/conventions.md has such a place; otherwise only the record.
6. D12: the supporting text of J3 and of the horizon-channels result: (SH) and the harmonic part of (C1) are no
   longer cited from memory, they are the two new results (cite them); the covariance clause stays argued.
   The statement and success fields of op.eigenbundle-class-of-degenerations and op.helicity-per-boundary-mode
   brought up to date with their `known` (what is now done, what remains), statuses unchanged.
7. When told that records-M2.md and records-M3.md are ready, apply them to store/open_problems.yaml exactly,
   then validate the YAML and run the layers 1-3 check.
