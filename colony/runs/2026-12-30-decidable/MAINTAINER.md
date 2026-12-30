# Maintainer pass after run 2026-12-30-decidable (acting for Leon, records only)

LAB = /home/claude/zero-divisors (branch run/2026-12-30-decidable). One maintainer agent. You edit ONE file:
store/open_problems.yaml. No other store file, no git changes, no spawning, no killing processes, no tp repin /
lock / build / full check. The run's thirteen new entities (colony/runs/2026-12-30-decidable/gates/entities.txt)
are final: do not change them.

Read first: colony/POLICIES.md, this run's RUN.md (Request and Targets), every verify/*.md INCLUDING its "Second
pass" section (the referees' final verdicts override everything the attackers wrote), findings/bridges.md,
findings/fixes-*.md, and in each findings/attack-*.md the sections "Proposed text for the open-problem record"
and "What the maintainer would change, exactly". Then the thirteen entities' one-liners and formal statements as
they now stand (they were revised after the attackers wrote their proposed record text, so the entity and the
referee win over the findings wherever they differ).

## What to write
For each of the eight problems below, in store/open_problems.yaml: append to `known` one paragraph dated
"(30 December 2026.)" that says what was established, each part labelled proved / computed / argued, citing the
new entities by \claimref{id}, in the record's own style (read two existing paragraphs of that record first);
update the affected `attack` items in place in the record's style ("Answered (30 December 2026; \claimref{...})",
"Answered in part (...)", with what remains); add a new attack item where the run found a concrete next step.
Do NOT change any `status`, `difficulty`, `statement` or `success` field: those are Leon's decisions and are put
to him separately. House style: no em dashes; never "honest"/"honestly"; never "load-bearing"; Q(v) for the
square of a vector; macros only from store/notation.yaml; no agent, run, referee or method names; keep the
file's YAML valid and its existing quoting style.

1. op.eigenbundle-class-of-degenerations: the class of the position vector's eigenbundle in every codimension
   (zeros for m = 0, 4, 6, 7 mod 8 on every module by one more generator; twice the least module's class zero
   for m = 2, 3 mod 8; infinite order for m = 1 mod 4 by the pseudoscalar trace, with Stokes' theorem as
   unstored standard calculus; left: nonvanishing for m = 2, 3 mod 8 from m = 10; classical mathematics,
   transport-absent in its proof); the two-sided count (at most the one-sided count, equal in five cases and on
   every wall of dimension at most five, undecided from dimension six). The class relative to the whole base is
   untouched.
2. op.wall-class-invariant: the referee's final verdict is that the second exit of the success clause is met as
   written (two tame walls on L(4,1) x S^2, dimension five, identical ring data and side, counts 2 and 3; given
   the imported Euler class and Stiefel connectivity, background (G) and the Kunneth formula). Say so in
   `known` and say what it means (the first exit cannot be met as posed; a datum of the negative eigenbundle of
   the induced form must be added; whether ring data with that datum determine k is open; dimension four and
   definite sides untouched). Leave status and success clause as they are; add an attack item "restate the
   success clause with the added datum" marked as awaiting the maintainer's decision.
3. op.curvature-coupling-across-subjects: the one-loop running of the four couplings, conditional on the three
   named hypotheses; conformal point fixed at one loop; the tilt-window statement computed only and only on the
   branch named; the tree reading is a one-scale statement; the couplings to Re Q and Im Q are generated with
   both family couplings. Last exit met at one loop as a running, per the referee; status not changed.
4. op.helicity-per-boundary-mode: (SH) and the harmonic part of (C1) derived; what J3 still assumes.
5. op.r-premises-external: items 9 and 10: Hafner's theorem does not match the stored collapse model (which two
   hypotheses fail; why the December import was dropped); the outgoing-sector result with its hypothesis (Sc);
   correct the "fail together" wording as the referee-confirmed entity now has it.
6. op.second-order-breaking: item "Premise (H) as a choice of point": what is certified (points, an identity,
   one analytic bound), what is computed only (the region), the inverted-ordering exclusion, the corrections to
   the unstored figures; the item stays open for the certified region.
7. op.matter-asymmetry-origin: item (l): the stationarity, the baryon-number formulas, both pairs of slopes with
   their flavour conventions, the charge term under hypothesis (C); thresholds argued; what stays open.
8. op.outcome-selector-premises: per premise (A), (B), (C), exactly the referee's final wording of what is and is
   not established (conservative over premises that are conditions on the state; the indifference premise
   outside the pair; the event-by-event reading excluded under (P) by Bell's theorem, prior art; order of events
   for two commuting records on one state). The problem stays open, narrowed to whether indifference admits the
   string with its rule, allocation and orders as data.
Also on op.einstein-from-the-field-theory: one dated sentence in `known` on the bridge note (the plane where
the couplings to Re Q and Im Q vanish is not kept by the one-loop flow with both family couplings; kept at the
conformal point), citing the running entity.

## Check
python3 -c "import yaml; yaml.safe_load(open('store/open_problems.yaml'))"; then
python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon 2>&1 | tail -30 and fix any error
that comes from your edits (unknown claimref, macro, style). Write
colony/runs/2026-12-30-decidable/maintainer-M1.md (per problem: what was appended, items changed). Reply in at
most 12 lines.
