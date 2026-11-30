# Referee brief, run 2026-11-30-bit-to-number

LAB = /home/claude/zero-divisors. Read colony/BRIEF.md (role: referee, and the house style under
Standards). You are blind: do NOT read colony/runs/2026-11-30-bit-to-number/findings/, work/ or RUN.md, nor
anything under colony/runs/2026-11-30-integral-twists/. You may read the store
(python3 colony/labcli.py <tool> '<json>'; conventions first), the entity assigned to you and what it cites.

Procedure, for the one entity assigned to you (entity.md, proof-main.tex, check.py under store/claims/<id>/):
1. Check every proof step, and that each pinned premise says what the proof needs at the pinned version.
2. Run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`, with the lock number
   given in your message) and break it with at least three targeted perturbations of your own (copy
   check.py to your scratch folder; never edit the entity).
3. Recompute the key results by a route of your own, in exact arithmetic, in scratch scripts under
   colony/runs/2026-11-30-bit-to-number/verify/<your-name>/.
4. Hunt hidden hypotheses; overclaiming in title, one-liner and lay level; labels (proved / computed /
   argued) stronger than the text supports; classical results presented as new; prior art not credited;
   two appearances of one number presented as a relation; misquoted literature; circularity.
5. House style and language: no em dashes, never "honest"/"honestly", never "load-bearing", no agent, run or
   method names in store text, no bare imaginary unit, geometric algebra where it does the work.
6. Verdict: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (the true weaker statement at every level),
   WRONG (counterexample), UNCLEAR (what decides it). Write
   colony/runs/2026-11-30-bit-to-number/verify/<your-name>.md. Do not edit store files, run no git command
   that changes state, spawn no agents, do not run the full-store check; other processes share the
   machine's 2 CPUs.

## Points for referee G
Entity: synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels.
Read first the stored results it builds on: synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy
and synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split.
1. The general equivalence: for an invariant symmetric current tensor, the bracket on dual channels plus
   currents plus channels is a Lie bracket exactly when the tensor's quartic remainder vanishes, exactly
   when the stored window remainder vanishes. Verify both directions, the range of validity stated (number
   of channels, excluded values), and whether "on one window, equivalently on every window" is proved.
2. The clause that invariance of the Killing form forces Sugawara's coefficients, K = 1/2 and "central
   values sum to n", and that the number current cannot be omitted: verify on an example of your own that
   is not the sixteen (for instance gl(n) on its vector, or a small symmetric pair).
3. The sixteen: recompute the bracket on so(10) + u(1) + S + S* in Cl(5,5) or another model of your own and
   confirm the Jacobi identity, the coefficient 1/3, the u(1) charge, the count of 72 roots of one length
   and the Cartan matrix. Is the identification of the algebra (by root system) stated as computed, and is
   the name of the classical algebra given as prior art only?
4. The negative clauses: no solution for the Pati-Salam and left-right algebras; only on singlets for su(5)
   and the gauge algebra "with all 21 torus tensors". Are the searches exhaustive for the tensors they
   claim to cover? Is "singled out" confined to the five algebras tested, with the other algebras that also
   pass (the entity is said to name gl(16) and a sum over multiplets) stated beside it?
5. Is the relation to the Goddard-Nahm-Olive theorem labelled argued, with what was and was not read stated
   in the extraction note? Is anything claimed about generations, the recurrence modulo 24, or a symmetry
   of the window? The entity is said to claim none: check every level, and check that the algebra is
   described as a record of a cancellation and not as a symmetry or a unification.
6. The ledger: the build marks the entity transport-essential through its parent's cone. Is that what the
   entity's own text says about itself, and is it right?

## Points for referee R
Entity: synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there. Read first
synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records,
synthesis.no-two-valued-weights-on-the-atoms-of-two-modes-the-even-subalgebra-admits-them,
synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear and
synthesis.integer-clifford-algebras-contain-no-switch.
1. The setting: which module, which form, and what "atom", "projector", "pure state" and "state" mean in
   the stored results; does the entity use them exactly as stored?
2. Recompute by your own exhaustive enumeration: the unit vectors and the rank-one symmetric projectors
   with dyadic entries in dimension four (and the claims in dimensions three and five, if made); the
   pure-state CHSH value at the stored settings over the dyadic ring; whatever is claimed about the stored
   eighteen atoms.
3. The separation claimed in the title: three notions of state that come apart over the dyadic ring. Is each
   notion defined, is each separation proved by an explicit example checked exactly, and is the statement
   about values (states in the sense of the positivity premise) correct: dyadic values are dense, so no
   bound on values follows?
4. Anything said about primes congruent to one modulo four, rational rotors, finite orthogonal groups or
   gate sets: is it proved, or credited as classical with what was read? Check the attributions (Peres;
   Kliuchnikov, Maslov and Mosca; Amy, Glaudell and Ross; Lubotzky, Phillips and Sarnak) against abstracts.
5. Does any level suggest that the dyadic world is classical or local, that the continuum is derived, or
   that the positivity premise moves? State exactly what bears on op.positivity-of-values, if anything.

## Points for referee C
Entity: synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring. Read
first synthesis.blade-square-signs-f2-quadratic-form, synthesis.signed-directions-and-the-integer-clifford-algebra,
synthesis.integer-clifford-algebras-contain-no-switch and std-algebra.periodicity.
1. The correspondence between totally singular codes of blades and idempotents over the dyadic ring:
   verify the statement with the stored quadratic form, including signs, the role of one half, and
   "primitive exactly when maximal" (or whatever the entity claims in its place), by exhaustive enumeration
   in small signatures of your own choosing, including one indefinite and one where the form has a radical.
2. The clock: what exactly is proved about the Gauss sum and the existence or dimension of maximal totally
   singular codes, in which signatures, and in which direction? Recompute the counts.
3. Anything on doubly-even self-dual codes, the code of length eight, lattices, theta series or weight
   enumerators: proved in the entity, or classical and credited? Is Gleason's theorem or MacWilliams'
   identity used as a premise without being named as a hypothesis?
4. Does the entity add an edge between stored results, or transcribe classical facts into the store's
   language? Say which, plainly; if the latter, is it filed at that size (title, one-liner, lay)?
5. Any claim tying sixteen components, twenty-four arrays or the stored recurrence to a code: is it a map
   or the same number?
