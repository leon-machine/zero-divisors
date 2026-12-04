# Referee brief, run 2026-12-04-top-problems

LAB = /home/claude/phys-graph (branch run/2026-12-04-top-problems). Read colony/BRIEF.md (role: referee) and
the sections "Request", "How results are filed", "Language rules" and "Standards" of this run's RUN.md.
You are blind: do NOT read colony/runs/2026-12-04-top-problems/findings/ or work/. You may read the store
(read files directly; python3 colony/labcli.py <tool> '<json>' is slow), the entities under review
(entity.md, proof-main.tex, check.py) and anything they cite.

The run's goal: turn heavily used premises into theorems from standard, non-thermal inputs, or weaken or
refute them. The maintainer dislikes inflated claims: the weakest true statement where a stronger one is
not earned; a result that restates a premise in another form must say so; standard physics restated must
say so.

For each assigned entity:
1. Check every proof step; check each pinned premise says what the proof needs at the pinned version; check
   the past cone (`cone` past, derived holds_given): a result claimed premise-free must be premise-free in
   the graph, not only in the argument.
2. Run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with at
   least two targeted perturbations of your own (copy check.py to colony/runs/2026-12-04-top-problems/verify/
   <your-name>/; never edit the entity).
3. Recompute at least one key number or identity by your own route, in exact arithmetic.
4. Hunt hidden hypotheses, overclaiming in title, one-liner and lay level, labels stronger than the text,
   misquoted literature, circularity, textbook results presented as new.
5. Say where your entities duplicate or contradict each other or a stored result.
6. Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (true weaker statement, at every
   level), WRONG (counterexample), UNCLEAR (what decides it).
Write colony/runs/2026-12-04-top-problems/verify/<your-name>.md. No store edits, no git state changes, no
spawning, no full-store check, no killing processes.

## Referee RSK (lock 0): statistics and the Krein form
- synthesis.univalence-of-killing-stationary-states-of-the-generator-modes
- synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics
- synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy
- synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order
- synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops
Points:
1. Univalence: the bound |mean|^2 <= 4||A||^2 tau/T from anticommutation of dilated copies; is evenness of
   boost-invariant states really free of quasi-freeness and regularity? Clause (vi)(c) (grading at Killing
   time 2pi/kappa for weights in odd multiples of kappa/2): does it silently need the weight clause of (Q)?
   Is "(P) for stationary and late-time states" the exact scope everywhere, including the title?
2. Slot statistics: is "no operator has half-integer weight" stated for the store's construction only, and
   does the construction-independent clause (iv) follow? Does the entity's past cone contain the premise it
   examines (it may pin a result resting on the slot-module hypothesis); if so it must say so or unpin.
3. Krein: "forced" in the free-Krein title is forced given (C), (E), (G); is that in the title/one-liner?
   The ghost-quanta entity says (G) is not forced for free fields: consistent? Check the two-quanta Gram
   diag(2, 25, 1250) and signature (3,0,4); the second-order instance 11/50, 354409/992250, 645898/2480625.
   Does hypothesis (T) (tree rules of scalar matter, not stored) appear wherever (iv) is used?
4. Rank-condition entity: is (iii) (formal deformations keep positivity) a theorem or a reduction, and
   labelled so? Past cones: do any of these pin results that assume (KF) (the premise they examine)?

## Referee RH (lock 1): the boundary state
- synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
- synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
- synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
Points:
1. Double limit: recompute the leak integral w^2 dr_* = (lambda^2/r^2 + m0^2) dr/4 and L_0. Hypotheses (G),
   (S), (A), (Had): all in the formal statement and the one-liner? Clause (vi) is for one-sheet correlators;
   are the two-sheet (Killing-time KMS) correlators stated or only implied? Is the carrier of (H0) the
   scaling-limit algebra, and does the entity say that at fixed distance the remainder does not decay?
2. Null-vacuum among all states: check "a Fock state is fixed by its two-point function" as used (it is
   false for general states; check what class it is applied to), the triviality of the algebra at the edge,
   and the counter-state (mixture of quasi-free states with symbols m +- m(1-m)).
3. Split of (Q): the image-sum / Poisson identity and the claim that read as real weights the rates give
   the filled sea; the independence clause (tuned window families). Does clause (i) still say quasi-freeness
   is inherited from (H1), where the second entity makes it a conclusion?

## Referee RT (lock 0): tameness
- synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class
- synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order
- synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces
Points:
1. Doubling: hypothesis (X) (smooth extension of the Gram entries) stated wherever needed? The determinant
   criterion needs entries smooth in the defining function s, not in sqrt(s): is that said (the Kerr faces
   are a counterexample to the weaker reading)? Recompute det G = -r on the Painleve-Gullstrand class.
2. Charged centre: recompute the order 2 - n and det = -r^2, delta = 0 at n = 0. Is "no change of collar
   coordinate repairs it for Mq != 0" proved or argued?
3. Kerr ring: corank two on the faces, non-transversal; weights (1/2, 0, 0, 0) forced in the stored class.
   Its past cone contains sheaf.tameness via an edge the entity says is unused: say what the graph shows.
4. Across all three: is any physical claim made beyond the stored instances? A table in a findings file you
   cannot see claims no stored result applies a tameness consumer at a non-tame degeneration; spot-check by
   reading the direct dependants of sheaf.tameness (store files with "sheaf.tameness@" in derivations).
