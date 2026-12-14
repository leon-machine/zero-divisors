# fixes-SB (fix round, run 2026-12-09-three-gaps)

Entity: synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records
(verdict OVERSTATED in verify/RS.md; restated at every level; id and title unchanged, version 1, status proved).
No rebuttal: every referee point is accepted.

- H1 (identification with (U)): withdrawn at formal Reading (1), technical, lay, one-liner and extraction note.
  What is claimed now: sharp on an atom = extreme (pure) on the algebra in which the atom is taken; the store
  postulates purity only as (U) of the rate model, and its scope is a decision for the maintainer. The kill
  condition is recorded as fired "in a weaker form". The identification with premise (A)'s actuality clause is
  dropped: formally the same condition on values, but (A) asserts a string as a datum, not a sharp state.
  Consistent with D2 ((GS) stays local; Born account restated for mixtures), which the note now cites.
- H2 (resonance scope): clause (iv) opens with a Scope sentence naming the weight clause of Premise (Q), the
  window on one side of the sea level and "need not be quasi-free". Added: the straddling window (-1/2, +1/2)
  has its first coincidence at two modes, commutant dimension 6 (new, computed in the check); evenness holds for
  every half-integer window; the resonant state is not quasi-free (<on_0 on_3> = 1/2, <on_0 on_1> = 0, pinned in
  the check); the stored joint state is a product state as in (e). Reading (3) and the one-liner reworded as the
  referee wrote them.
- H3 (false lay sentence): replaced with the referee's wording; Reading (2) and clause (iii) now say "invariant
  under both sign changes of its generators", and (iii) states that weight one half alone is not enough, citing
  (iv)(c).
- H4 (cone): the pin on the new-rung theorem is removed; (iii) defines the sign changes and proves the direct sum
  inline (blades); the theorem is under lineage and named in Scope as related, not a premise. premise() calls
  to it removed from the check. (U) is no longer in the past cone.
- H5: tower.fock-module-one-qubit-per-rung@6 pinned; premise() called in the five Fock-model checks; the first
  check now verifies v = wedge, w = contraction, dagger = transpose.
- H6 (duplication): the Schur step and its check are removed; (i) cites clause (ii) of the mixtures entity for
  "extreme implies sharp" (now stated for every Cl_k(p,q)), clause (i) of the restrictions entity for the atoms
  of a mode algebra, and (iii) cites the mixtures entity's (iv)(d). synthesis.mixtures-...@1 is pinned. The
  convention sentence (here w v = off, v creates; opposite in the companions) is in the Setting and the note.
  (ii) keeps the one-mode ensemble only as an instance of the companion's non-uniqueness.
- Bridges: FIXROUND names links 7, 8, 9; findings/bridges.md holds L1 to L4 only, so I acted on L4, the one
  addressed to SB. L4(a): Reading (2) now says that under (W3) and the state clause of (Q) sharpness on the
  atom's ladders is false for the stored state (argued from stored statements), citing the window premise.
  L4(b): Reading (2) says purity of a whole on a continuum is a statement where "atom" is undefined. L4(c):
  Reading (3) and the note say the resonances need exactly commensurate weights and are generically absent
  under (W4). L4(d) is addressed to SA.

Check: six functions, renamed first one
(check_fock_model_carries_the_mode_algebra_and_the_vacuum_projector_is_an_atom).
`flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/<id>/check.py`: 6 of 6 pass.
Not run by me in this round: lint, checkone, mutants, check4 (new literals were added: 6, the straddle levels,
the pair values 1/2 and 0, the 4+4+4+4 split).

Open for the orchestrator: the new pin on synthesis.mixtures-...@1 assumes that entity keeps version 1 through
its own fixes; the cross-citation the referee asks of the companions (F3, G2) is theirs to add.

check4: pending (orchestrator)

## Second pass (verify/RS2.md: SOUND WITH FIXES), both fixes applied
1. Formal (iv)(e), last sentence: replaced by RS2's wording, "(Argued, not proved here: by the state clause of
   Premise (Q), which is not a premise of this result, ...)". (Q) stays unpinned.
2. synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs@1 added to derivations.main.uses;
   premise() for it called in check_fock_model_carries_the_mode_algebra_and_the_vacuum_projector_is_an_atom.
runcheck: 6 of 6 pass. Lint, checkone, mutants, check4 not rerun by me.

check4: pending (orchestrator)
