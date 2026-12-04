# Referee brief, run 2026-12-03-r-theorem

LAB = /home/claude/phys-graph (branch run/2026-12-03-r-theorem). Read colony/BRIEF.md (role: referee) and
the sections "Request", "How results are filed", "Language rules" and "Standards" of this run's RUN.md.
You are blind: do NOT read colony/runs/2026-12-03-r-theorem/findings/ or work/. You may read the store
(python3 colony/labcli.py <tool> '<json>'; conventions first, or store/conventions.md), the entities under
review (entity.md, proof-main.tex, check.py) and anything they cite.

The run's goal: make the content of Premise (R) (singularity.r-regularity-fixed-locus) a theorem from
premises carrying no temperature or period. The maintainer dislikes inflated claims and wants the weakest
true statement where a stronger one is not earned. A result that is standard physics restated must say so.

For each assigned entity:
1. Check every proof step; check that each pinned premise says what the proof needs at the pinned version,
   and that no postulate enters the past cone (`cone` past, and the derived holds_given) unless named.
2. Run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with at
   least two targeted perturbations of your own (copy check.py to colony/runs/2026-12-03-r-theorem/verify/
   <your-name>/ to perturb it; never edit the entity).
3. Recompute at least one key number or identity by a route of your own, in exact arithmetic.
4. Hunt hidden hypotheses (stationarity, a period, a chosen packet, a chosen gauge), overclaiming in title,
   one-liner and lay level, labels stronger than the text supports, misquoted literature, circularity,
   textbook results presented as new.
5. Say where the entities assigned to you duplicate or contradict each other or a stored result.
6. Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (true weaker statement, at every
   level), WRONG (counterexample), UNCLEAR (what decides it).
Write colony/runs/2026-12-03-r-theorem/verify/<your-name>.md. Do not edit store files, no git state changes,
no spawning agents, no full-store check, no killing processes.

## Referee C (lock 0): collapse holes
- synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
- synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels
Points to settle:
1. The two entities appear to conflict. The first proves the late-time I-state at 2pi/kappa given
   hypotheses (Had) and (J3go) (the outgoing sector carried rigidly along outgoing rays near H+). The
   second claims (J3go) holds for no nonzero solution of the Dirac channel equation (the movers are coupled
   by lambda W I sigma_3 +- m sqrt(f), invertible unless lambda = m = 0), and that with transmission T < 1
   the occupancy T n_H + (1 - T) n_in is thermal only if n_in = n_H. Decide: is (J3go) false for the field,
   vacuous, or true in a limit (near-horizon, late time)? Is the first entity's theorem then a theorem
   about a model rather than about the field, and must its title, one-liner and lay level say so? Give the
   exact wording.
2. First entity, clause (i): the claim that the null-vacuum scaling limit survives any C^1 change of
   parameter with nonzero derivative (the stored lemma needs C^3). Check the proof and its sharpness claims.
3. First entity, clause (ii): the step labelled argued (gauge independence of the stored Hadamard
   scaling-limit theorem's conclusion). Is the label right, and is anything else in (ii) or (iii) argued
   but labelled proved?
4. Second entity: the orientation clause (invariance under J -> -J, reversal of the period under reversal
   of the radial plane). Recompute. Is the coupled-channel counter-model's "algebra proved, realisation
   argued" labelling exact?
5. Is either result already stored (search thermality and singularity subjects)?

## Referee D (lock 1): discretisation and the eternal hole
- synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state
- synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space
- synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
Points to settle:
1. First entity: the "effective weight" is defined from the state through the Fermi function at the
   period. Is the single-mode clause then tautological, and does the entity say plainly that the content
   lies in the window confinement and the width bound? Recompute the width bound constant
   beta^2 Var/(12 sqrt3) on an instance of your own. Check the converse clause (window ladders with
   confined weights for all windows equivalent to the continuum I-state within flow-invariant
   gauge-invariant quasi-free states).
2. Second entity: under hypothesis (A) (absolutely continuous one-particle spectrum) no non-scalar element
   is multiplied by a phase under the flow. Check the asymptotic-abelianness step and whether (A) is
   stated where needed. Check "exact agreement at prescribed weights is fitted to the period" (periods
   with no accumulation point) and the exact instance 92896/333125 against 1/5.
3. First and second entities together: consistent? Both state a D3-type analysis (the eternal premise
   equivalent to the conclusion on the exterior algebra); the third entity's clause (iv) also does. Say
   which is the home and what the others should cite.
4. Third entity: an assembly of stored results. Check every pinned version and that holds_given is empty;
   check the steps the author labels argued (the Killing flow is the carrier's boost; a chart containing
   the bifurcation surface). Is the title/one-liner honest that this is a Kay-Wald-type characterisation
   (on the exterior algebra its hypothesis is equivalent to its conclusion), not a weaker input?
5. Is anything here already stored (search thermality)?
