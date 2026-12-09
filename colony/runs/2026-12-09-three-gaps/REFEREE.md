# Referee brief, run 2026-12-09-three-gaps

LAB = /home/claude/zero-divisors (branch run/2026-12-09-three-gaps). Read colony/BRIEF.md (role: referee), this run's
RUN.md (sections "Request", "Imports", "How results are filed", "Language rules", "Standards") and
store/conventions.md. You are blind: do NOT read colony/runs/2026-12-09-three-gaps/findings/ or work/. Read the
store directly (store/claims/<id>/) and what the entities cite.

For each entity: check every proof step and every pin at its version; past cone (no postulate unless named as a
hypothesis); run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with
two targeted perturbations of your own (copy check.py to verify/<your-name>/); recompute one key number or identity
your own way in exact arithmetic; hunt hidden hypotheses, overclaiming at any level (title, one-liner, lay,
technical, formal), labels stronger than the text, standard results presented as new, literature cited from memory
presented as checked. Verdicts: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED
(the true weaker statement at every level), WRONG (counterexample), UNCLEAR. Say where entities duplicate or
contradict each other. Write colony/runs/2026-12-09-three-gaps/verify/<your-name>.md. No store edits, no git
state changes, no spawning, no full-store check, no killing processes. Reply in at most 15 lines.

## RG (lock 0): the only gravitational variable (op.einstein-from-the-field-theory)
- synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole
- synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field
Points: (1) the exchange formula and null-momentum residue (B + rho tr tr)/f0, rank 2 iff rho = 0, and the range
criterion c in range(mu): recompute. (2) "No vector, bivector, connection difference or spinor mixes" under (S),
(D), (L): completeness of the lists rests on the first fundamental theorem, from memory: is the clause labelled
argued where it should be, and is "proved on the listed maps only" said at every level? (3) The rung field's four
invariant curvature couplings and the mixing of the normal pair via xi_8, xi_9: recompute; is hypothesis (M) (a
first-order scalar system with curvature coupling, identification from memory) named at every level? (4) Do the two
entities overlap (the n-scalar exchange) without contradiction (rho vs beta_0)? (5) Any claim that the clause is
derived, or that it is independent of "every stored premise", stronger than shown?

## RS (lock 1): sharpness on an atom (op.positivity-of-values, Born part)
- synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp
- synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs
- synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records
Points: (1) every state of (P) as a mixture of at most 2^m atom functionals with weights in k, no square root:
check the proof and the non-uniqueness example (one mode, weight 1/3). (2) Conditioning: sharp on the record's atom
iff the record is an atom or the state was sharp; the two-mode counterexample (weights 1/3, 1/4). (3) Partner modes:
1, 2 or 3 by square / sum of three squares (1/3 needs 2, 7/8 needs 3); the Q(sqrt 2) example. (4) Sharp on an atom
iff extreme (pure) on Cl_k(l,l): check the Schur step; the resonance at l = 4 (1+7 = 3+5), its scope (exact
kappa(k+1/2) weights, not quasi-free, not the stored (Q) state): said? (5) Overlap and consistency between the
three entities (Hypothesis (GS) vs clause (U); "a projector of l modes is no atom of l+1").

## RE (lock 0, after RG): electroweak and Higgs (op.qft-bosons-and-the-rung-field, op.qft-non-abelian-gauge-fields)
- synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings
- EA's entity, if filed (the orchestrator will name it)
Points: (1) recompute 16 pi^2 R' = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 at the D-term point, given hypothesis (L) (the
stored running formula); is (L) named at every level, and the Krein premise's role stated? (2) The Yukawa pattern:
four gauge-invariant numbers, two after the covariant completion, the phase of z free: check the exact model.
(3) The odd-quartic running -24 S z and the one-loop slope of alpha = 0: recompute one. (4) Readings (m_h near
125 GeV at a matching scale, fine tuning of Q(c) = -H^2) labelled argued and kept out of the statement? (5) For EA's
entity: the broken-phase identity in 1PI form at a named expansion point, the tadpole term, the full Pi^hh matrix,
chiral loops included, exact coefficients.
