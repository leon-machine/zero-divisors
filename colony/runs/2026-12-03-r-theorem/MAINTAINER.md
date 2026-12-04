# Maintainer pass after run 2026-12-03-r-theorem (acting for Leon, the maintainer)

LAB = /home/claude/phys-graph (branch run/2026-12-03-r-theorem). You are the one maintainer agent. Edit
`store/` directly in this cloud workspace. Never touch the user's computer; never spawn agents; no git
state changes; never kill processes.

Read first: CONTRIBUTING.md, store/conventions.md, this run's RUN.md, verify/RC.md, verify/RD.md,
findings/bridges.md, and the five run entities AFTER the fix round (they are final):
- synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole (per-ray model; (T), (G))
- synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels
- synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state
- synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space
- synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge

## Leon's decisions (3-4 December 2026)
- D1. (R) becomes proved if the referees pass, two derivations, hypotheses named.
- D2. Adopt the window reading of the atom's ladders as a named reading (no state, no period).
- D3. (J3go) is a named hypothesis of the collapse theorem (renamed (T) per-ray transport), not a clause
  of J3.

## The structure to implement (orchestrator's reading of D1-D3 after review)
(R) is a premise about the series' own boundary-mode state. A theorem that replaces it must hold given
postulates about that state, or its dependants lose their conclusion. The referees passed the eternal
derivation (SOUND WITH FIXES) and found the collapse derivation true only for the per-ray model (T),
which is false of the Dirac field (CB, RC). So:

1. NEW postulate `synthesis.premise-window-reading-of-the-atom-ladders` (D2): the ladders {v_k, v_k^*}
   of the radial atom are window ladders of the generators' continuum mode space (obj.hawking.continuum-
   mode-space), w_k the mode's effective Killing weight, the unit J on the atom matched to I_4 on the
   continuum by the orientation clause (positive Killing frequency of the future-directed flow goes to
   positive K_k weight; bridges.md B6, CB entity clause (i)). Names no state and no period. State what it
   is for, which results use it, and a refutation condition. Say it is a modelling identification that
   no theorem supplies (the no-exact-ladder entity shows it cannot be an inclusion of subsystems).
2. NEW postulate `synthesis.premise-boundary-state-regular-at-the-edge` (call it (H_E)): the late-time
   boundary-mode state on the horizon's generators is boost-stationary, gauge-invariant quasi-free, and
   satisfies the edge condition of the eternal entity (any one of its equivalent forms: bounded or
   square-integrable remainder against the null vacuum at the edge, the microlocal condition, or the
   restriction of a Hadamard Dirac state). No temperature, no period; the time orientation is stated.
   Its note must say plainly, from the eternal entity's clause (iv): on the exterior half its one-sided
   form is equivalent to the continuum form of (R) (a Kay-Wald-type characterisation); on the whole
   generator it is strictly stronger. So it replaces a thermal input by a regularity input of the same
   strength on the exterior, not a weaker one. Its scope note: for a hole formed by collapse it is
   supported (not implied) by the per-ray collapse theorem; the field-level late-time limit is open.
3. (R) `singularity.r-regularity-fixed-locus` version 4 -> 5: keep the formal statement's displayed
   relation verbatim (bridges.md B1: dependants use it as a predicate, #7 in both directions). Status
   postulate -> proved. One derivation "eternal-and-late-time": uses the eternal entity and the window
   entity at their final versions; assumes the two new postulates. Proof file: short, citing them with
   \claimref. Add a `supports` (or lineage `motivated_by`, whichever the schema allows from a claim)
   link to the collapse entity, stated as a model result. Replace the notes "recovered only for modes of
   vanishing Mellin width" and "A hole formed by collapse is not covered by (N+), and (R) remains a
   premise" with the current position (window ladders exact at effective weights, flow error at most
   |t| times window width; collapse: per-ray model proved, field-level double limit open). Credit entry
   for this version. Check: if (R) has no check.py, add one that pins the displayed relation on exact
   instances reached through the two premises (premise() for each), exact arithmetic.
   Remove `extraction.typing` claims that (R) has no derivation; keep every existing file.
4. `synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet` version 6 -> 7: repoint the
   edge to `synthesis.positive-null-energy-gives-r-premises@9` to `synthesis.null-vacuum-on-a-horizon-
   generator@1` (the clauses its proof uses, CA audit), and turn the `synthesis.r-loc-needs-sheet-
   labelled-modes` citation into a mention (it uses one phrase, no statement). Verify by `cone` that its
   holds_given then shrinks; record the before and after lists.
5. `store/open_problems.yaml`, op.r-premises-external: add a dated paragraph (4 December 2026) with the
   outcome, using the attackers' proposed record text in findings/attack-*.md as a source, corrected by the
   referee verdicts. Status stays reformulated (its success clause asks for a principle of the series,
   which this run did not supply). Add the open field-level step as an attack item: the double-limit
   propagation estimate between ingoing sheets for the Dirac field (CB, RC). Also add to op.helicity-per-
   boundary-mode one sentence that (T) is not J3 and is false of the Dirac field at finite distance.
6. Imported Facts the referees asked for, only if a filed entity uses the result in a proved step:
   triviality of the centre of the CAR algebra (RD, E2 fix 1). Cite from memory unless you verify; say so.

## Rules
- Changing an existing entity: version + 1, keep every file in its folder, add a `maintainer_pass` entry
  under `extraction` with `by: maintainer-2026-12-04`, date '2026-12-04', and one sentence on what changed.
- New entities: copy the format of existing postulates (grep `status: postulate`, e.g.
  synthesis.hadamard-deposit-premise); `proposed_by` as existing maintainer-made entities use;
  `ai_involved: 'yes'`; credit Leon Butler (decision) and Claude Opus 5.5 (maintainer drafting).
- House style: no em dashes; never "honest"/"honestly"; never "load-bearing"; Q(v); declared macros only;
  no agent, run or method names in store text.
- After changing a check: `flock /tmp/gate-0.lock python3 colony/runcheck.py <folder>/check.py` and
  `flock /tmp/gate-0.lock python3 colony/check4.py <folder>`.
- Validation: `flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going
  --author leon 2>&1 | tail -60`; fix every error on your entities. Do not run tp repin, tp lock, tp build
  or the six-layer check; the orchestrator does those.
- Write colony/runs/2026-12-03-r-theorem/maintainer.md: every entity created or changed (old -> new
  version, one line each), the holds_given of (R) after the change, dependants whose content might be
  affected, and anything not done and why. Your final reply is that file's summary.
