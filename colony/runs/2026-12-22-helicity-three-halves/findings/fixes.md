# Fix round, run 2026-12-22-helicity-three-halves

Both referees returned SOUND WITH FIXES on all three entities. Every fix they asked for is applied, at every level it
touches, in their wording or closer to the file's own where a sentence had to join its neighbours.

E1 helicity three halves (verify/R1.md)
- F1 to F4 (correctness): the sentence on the flat field at rho = 0 was false (u = n_inf is not zero there); the last
  sentence of (vi) was false for a general tau and is restricted; (ii) said "no gauge freedom" against (iv); the
  differentiability, P and the odd module are stated.
- F5: the family is said to be two-parameter with real coefficients, others not treated; the check is renamed.
- F7: the version that does better is added. If the compensator multiplies nothing where there is no matter, models C
  and D are excluded. Neither the source clause nor a smaller count of hypotheses follows.
- F8, F10: what is assumed is named at every level; the ledger is transport-absent; K1d recorded as fired.
- F6, F9: done.

E2 one mass moved (verify/R2.md, part E1)
- The comparison with charge was wrong and is replaced: a mass MOVED stands where a charge CREATED would stand. A charge
  that is moved has a finite string and a mass that is moved has none.
- The infinite energy of the infinite string is stated at every level.
- The stronger clause on paths is taken, with the referee's proof. A path with a bend and a step back is in the check.
- The rest of the list is done. The unit-field identities asked for in item 10 are in the check.

E3 the mirror's sign (verify/R2.md, part E2)
- A wrong sign in the proof of (iii) is corrected (the conclusion did not depend on it).
- (ii) says along which element the functional is read, and that along the reversed tower's own element it is the negative.
- (iv) says that the sign is not produced by the reversal: positive energy, equal G and no cross term are inputs.
- Reading 2 is Reading 1 with every vector of the six dimensions reversed; stated, with its one visible effect, the time
  orientation of the frame.
- The claim on hypothesis (G) is weakened to scalar decay.
- The field strength of the reversed tower is computed from its connection and not put in; the scalars come from the
  computed curvature.

Checks. Eight functions had been flagged weak by the mutation test: they tested identities true for any sample, so a
changed sample still passed. Values on the samples are now pinned. The first pinned version of the curvature check failed
because I had miscounted the end of the plateau (sites 3 to 12, not 3 to 11); the range is now derived from the sample.

Not seen by a referee after the round: the wording as applied, the referee's own path clause of E2 (ii), and the pinned
values.
