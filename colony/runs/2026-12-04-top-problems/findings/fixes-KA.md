# fixes-KA (fix round, run 2026-12-04-top-problems)

Entity: synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy
Referee verdict (verify/RSK.md, entity 3): SOUND WITH FIXES, K1 to K5. All applied in place in entity.md, referee
wording verbatim; no rebuttal. proof-main.tex and check.py unchanged (the referee asked for no change to either).

- K1 (lay, required): first sentence of the second paragraph replaced by the referee's; the parenthesis on ghost
  modes ("That there are ghost modes at all is part of what is asked for ...") added after "paired with each other
  in one way".
- K2 (formal (iv)): heading now "The ghost pair of clause (K2) is forced up to isomorphism"; last sentence added:
  the tower carrier of (K2) and the polynomial carrier of (K1) are choices of carrier, not derived.
- K3: Reading, "the corresponding one-quantum statement (it is not Strocchi's theorem, which concerns local
  fields)", with "cited from the stored Fact, not looked up" (I did not look it up); technical, "the one-quantum
  counterpart of Strocchi's theorem".
- K4 with bridge L5(a): "What it does not give" now says the one-quantum argument of (iv) does not use the parity
  and that, given the pair, nilpotency of the Fock-space charge forces odd ghost quanta, with a \claimref to
  synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order (ii).
  Text citation only, no pin (maintainer's call at close-out whether "odd" then leaves (G)).
- K5: hypothesis (E) says it fixes the normalisation of one-quantum states by the coefficient of (k.a)k in the
  stress, positivity alone giving only alpha < 0.
- Bridge C4: "What it does not give" states both together: for the free field the pair is a choice of presentation
  (the ghost-quanta entity, clause (i)); within that presentation number, pairing and charge are forced.
- Bridge L5(b) and decision DK: extraction note, decision (2), now names repointing and lists the stored
  interacting spin-statistics result as a third candidate edge; decision (1) says what becomes a theorem is the
  abstract triple up to a unique isomorphism given (C), (E), (G), not the carrier, with (G) the stated convention.
- Bridge L6: nothing to do. The entity pins no result that assumes (KF); its past cone is the two pins
  (maxwell-modes@5, the imported Maxwell stress@2), as the referee counted. Pins unchanged.

Referee's weak spot (check (iv) tests nilpotency on chosen families, the general statement being in the proof):
noted, not an error; left as is.

runcheck (lock 0): 6 of 6 check functions pass.
check4: pending (orchestrator). lint and validate: pending (orchestrator).

Note for the orchestrator's lint: the entity now carries a \claimref to an entity filed in this run (KB's ghost
entity). If lint needs the target accepted first, the two sentences can be reduced to plain wording.
