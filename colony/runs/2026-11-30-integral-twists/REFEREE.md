# Referee brief, run 2026-11-30-integral-twists

LAB = /home/claude/zero-divisors. Read colony/BRIEF.md (role: referee, and the house style under
Standards). You are blind: do NOT read colony/runs/2026-11-30-integral-twists/findings/, work/ or RUN.md,
nor anything under colony/runs/2026-11-30-bit-to-number/. You may read the store
(python3 colony/labcli.py <tool> '<json>'; conventions first), the entity under review and what it cites.

Entity: store/claims/synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third/
(entity.md, proof-main.tex, check.py). It builds on two stored results, which you should read in full
first: synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter and
synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points; and on the stored import
synthesis.imported-theta-function-identities. It bears on the open problem op.residue-killing-weights.

Procedure:
1. Check every proof step, and that each pinned premise says what the proof needs at the pinned version.
2. Run the check (`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with at
   least three targeted perturbations of your own (copy check.py to your scratch folder; never edit the
   entity).
3. Recompute the key results by a route of your own, in scratch scripts under
   colony/runs/2026-11-30-integral-twists/verify/referee/ (mpmath may be used for exploration; any claim you
   make about an exact value must rest on an exact or rigorously enclosed computation).
4. Verdict: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (the true weaker statement at every level),
   WRONG (counterexample), UNCLEAR (what decides it). Write
   colony/runs/2026-11-30-integral-twists/verify/referee.md. Do not edit store files, run no git command
   that changes state, spawn no agents; other processes share the machine's 2 CPUs.

Points to settle:
1. The exact value. The entity claims that the partition function of the twist-one-third array at its
   self-dual window, cubed, is 1 + sqrt2, proved from the stored theta import alone, with a degree-three
   theta identity proved inside the entity by a rotor of order six acting on a lattice. Is the lattice
   argument a complete proof of that identity (the map, its domain and image, convergence)? Is every later
   step (the inversion-closed points, the duplications, the octic relations, the selection of the right
   root among the algebraic solutions) justified, with signs and positivity? Confirm the value
   independently by a classical route (for example Schlafli's modular equation of degree three, or known
   singular values of Weber's functions) and say whether the entity's route uses anything not stored and
   not proved in it.
2. The classification. "Integral twist" is defined by an integer sum of the rotor and its reverse. Is the
   list complete, and is the entity exact about which direction of "an array passes both tests exactly when
   its twist is integral and its duality constant is positive" it proves and which is the stored
   uniqueness theorem plus inspection? Does any level present the coincidence of two finite lists as a
   mechanism?
3. The lemma that any duality r -> c/r forces c = -12 B_2(delta), so that the ground conic is the locus of
   self-dual windows: is it proved (the asymptotics at both ends), and is it really absent from the parent?
4. The two new relations for twists one sixth and zero: recompute.
5. Independence of ln(1 + sqrt2) and ln 2 over the rationals, and the consequence "no content including a
   twist-one-third array carries a rational number of bits": is the consequence stated for exactly the
   entropies it is proved for (each array at its own self-dual ratio, at the Hawking temperature)?
6. The count unit. The entity says the consequence for op.residue-killing-weights rests on a hypothesis
   (whole bits per unit) that is not stored. Is that hypothesis named at every level where the consequence
   appears? Does the title, one-liner or lay level suggest that the count unit is derived, or that the
   twists are derived from the foundation? The author reports that no stored premise requires integrality:
   is the Reading labelled as such?
7. Novelty against the parent: list anything presented as new that the parent already states (the three
   self-dualities are stored).
8. Literature: the author read none of the classical sources; is anything attributed that should be
   flagged, and is prior art (Weber's singular values) credited as prior art?
9. House style and language: no em dashes, never "honest"/"honestly", never "load-bearing", no agent, run
   or method names in store text, no bare imaginary unit, statements on the real variable where possible.
