# Report, run 2026-12-14-shell

Request (Leon, 15 December 2026, his local date): read the whole graph for consolidating principles; of the
four proposed, start with "the mass shell is a zero divisor" (the transport taxonomy applied to momenta).
Problems served: op.gravitational-field-at-null-momentum, op.qft-bosons-and-the-rung-field.
Method: five clauses and six kill conditions committed before the attack round (RUN.md, commit a604c463; one
exploratory check run before registration is disclosed there); one constructive and one adversarial attacker
(Claude Fable 5.2); one blind referee (Claude Opus 5.5); one fix round; gates rerun centrally.

## Verdict
The idea does not consolidate anything. "The mass shell is a zero divisor" is true and is standard physics in
the store's language: a dictionary entry, transport-absent. The completion Cl(2,4) does nothing in momentum
space. The transport supplies no commuting pair, so the bosonic step is untouched and the hypothesis (AF) of
the run of 13 December stays a hypothesis. Four of six kill conditions fired.

## Corrections to what the orchestrator said when proposing the idea
- "The graph applies the transport to positions, never to momenta" was wrong: the store holds
  rungs.fact-null-momenta-invite-one-rung, and most of clauses (A) to (C) under other words (about twenty
  stored results, listed in findings/attack-TB.md section 3).
- "Massless needs the hyperbolic plane, which would explain why massless fields are the conformal ones": a
  reading. The type of the symbol enters no proof (homogeneity does); the sentence is not supported as an
  explanation and not refuted as a correlation.
- "T01's taxonomy would classify particles": the type depends on the presentation. For k - m in Cl(1,3) the
  massive shell is type P; one generator up, in Cl(1,4), k + m e_- is null and the same shell is type N. The
  invariant is the stabiliser (Wigner), not the type.

## What is filed (three new entities, all proved, all SOUND WITH FIXES by the blind referee, fixes applied)
1. synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line
   (transport-absent apart from one identification). Each stored first-order free equation says the symbol
   k - m annihilates the amplitude, in a stated module (for the Dirac field the left ideal, not the even
   field, where the mass term is a right multiplication). Off the shell the inverse is (k + m)/(Q(k) - m^2);
   on the massless shell the symbol is type N with the stored projector equal to k k*; on the massive shell,
   in Cl(1,3), type P with idempotent (1 + k/m)/2. Type C occurs in none of Cl(1,3), Cl(2,3), Cl(2,4). The
   stored photon and curvature lines are the second and fourth powers of the spinor line for left I_4, with
   weights 1/2, 1, 2, for one chiral line and at m = 0 only. New closed form: k R_k[h](B) = -Ric(B . k) at
   every k. Standard physics (Dirac's projector, two-component spinors of null fields, Wigner's stabilisers),
   named from memory in the entity.
2. synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator, now
   titled "The photon line as the annihilators of one anticommuting pair of the even algebra" (transport-
   absent; a negative result). For bivectors AB + BA = 2(A|B); at a null momentum f = k m_1, g = k* m_1 form
   one anticommuting pair over span{1, I_4} whose annihilators are the stored photon line; for the generator of
   the stored curvature line and its partner neither bracket is a number. With the stored results cited beside
   it (no commutator is a nonzero number as an element; quasi-spins for pair modes; the one canonical case,
   helicity-zero normal pair modes), the canonical commutator of the photon and of Premise (TT) is not
   supplied. Reduced in the fix round to what is new, on the referee's finding that four of its six clauses
   repeated stored results.
3. synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
   (transport-convenient). The first paper's reciprocal on positions acts on every smooth solution of the
   massless spinor, Maxwell and free first-order curvature equations (exponents 2, 3, 5), where the store held
   it for constants only; a mass m of the stored Dirac equation goes to -m/Q(x). The grade-preserving form
   x A x / Q^p works only for n = 2r, p = r + 1. This is the classical inversion (Kelvin; Bateman and
   Cunningham, from memory) in the series' algebra.

## Kill conditions
K1 (symbol): NOT fired. All four stored equations are "the symbol annihilates the amplitude", with the module
   stated.
K2 (powers): NOT fired, with three scope conditions: one chiral line, left I_4, m = 0 only.
K3 (type): first half NOT fired for the element k - m of Cl(1,3). Second half FIRED: nothing in momentum space
   is resolved by Cl(2,4); the stored on-shell division is the shift of the odd extension; the type is not an
   invariant of the shell.
K4 (the pair): FIRED. Anticommutators only. (k, k*) is the one-particle projector pair, not a mode pair. No
   commutator is a nonzero number in any finite Cl(p,q) as an element; pair modes of nonzero helicity have no
   number-valued commutator with any pair mode (a trace identity, proposed as a clause for the stored
   quasi-spin result; not filed).
K5 (standard physics): FIRED. Textbook throughout; the store already held most of it.
K6 (proves too much): FIRED. The 2s-fold power exists for every s; inside Cl(1,3) acting on itself the shell
   statement stops at helicity one; nothing selects two.

## What this means for the four principles
This was the one judged cheapest and most likely to give a transport-essential result in the field theory. It
gave none. The pairing proposed with it ("modes are null rays", the same statement in position space) loses
its momentum half as a source of mode operators: a null ray with its partner is a projector pair. The other
two principles (one domain of states; the flag of free numbers) are untouched by this run. One link noted: the
stored on-shell division is the shift into the odd extension, which is the "domain of states" idea and not
the completion.

## Decisions for Leon (none applied; draft texts in findings/attack-TA.md, attack-TB.md, fixes-TA.md, fixes-TB.md)
1. Keep "the mass shell is a zero divisor" as a dictionary entry only (both attackers recommend this), or drop
   entity 1 as adding nothing a physicist does not know.
2. Entity 2: keep it as a short separate entity (as filed), or merge it into entity 1 (the referee's
   recommendation). Its id no longer matches its title; rename before acceptance if it is kept.
3. Add the trace identity h tr(NM) = tr(W[M,N]) as a clause of the stored quasi-spin result (text in
   fixes-TB.md).
4. Add k R_k[h](B) = -Ric(B . k) to the stored curvature theorem by reference, and let its clause (viii) cite
   entity 3 for every solution (it holds the constant case).
5. A conventions sentence on which unit the spinor powers use (left I_4), and on (A|B) as half the
   anticommutator.
6. Whether entity 3 stays tagged to op.gravitational-field-at-null-momentum.
7. Unchanged from 13 December: the one postulate for the photon and the first-order mode. Pull request #86's
   bracket on the conformal spinors does not pass to even powers and does not replace (AF).

## Gates
All three entities: tp.lint 0 errors 0 warnings; tp.checkone 5/5, 4/4, 5/5; tp.mutants no function flagged
weak (0 or 1 of 8 sampled perturbations survive per function, sample inputs or indices); check4 0 errors
(gates/final-E1.log, final-E2.log, final-E3.log). Whole store, layers 1 to 3 with the new entities: 0 errors,
0 warnings (final-check-l123.log; baseline-l123.log the same on main). Layer 4 store-wide is left to CI on the
pull request. Referee: verify/R1.md, fifteen stored checks rerun, each perturbed and caught, twenty-eight exact
checks by an own route. Premise (TT) and (AF) are in no past cone (limit 5000); thirteen to fifteen stored
postulates enter through clauses of pinned theorems that are not used, and are named in the entities.
About 1.2M subagent tokens (attackers 0.47M and 0.39M, referee 0.24M, fix rounds the rest).

## Literature from memory (prior art only, never a premise)
Dirac's energy projectors; Wigner's little groups; the two-component spinor and spinor-helicity forms; Penrose's
massless fields as spinor powers; Weinberg's gauge shift; the two-twistor mass formula; the Kelvin transform;
Bateman and Cunningham on the conformal covariance of Maxwell's equations.
