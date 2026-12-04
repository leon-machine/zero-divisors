# fixes-CB: synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels

Referee verdict (verify/RC.md, E2): SOUND WITH FIXES. Every fix of Point 4 applied in place; no rebuttal.
runcheck: 3 of 3 functions pass (lock 1). check4: pending (orchestrator).

## Fixes applied (RC Point 4)
1. Clause (i), the plain reason and the proviso. Added to the clause: the equivalence holds "provided the unit of the flow
   and the unit of the continuation are one and the same"; changing J to -J in both is conjugation of the relation over
   span{1, J}, and a relation at a real period is conjugation-invariant; with flow in J and continuation in -J the period
   reverses (n = 1/(1 + e^{-p w})). Proof text extended with the same computation. Technical level and one-liner say
   "in flow and continuation together".
2. Stored results cited. Clause (i) now says that for J itself the occupancy statement and the failure at -p are clause
   (vi) of the pinned theorem on the atom, and that the radial reversal is an instance of
   singularity.rate-rigidity-temperature-not-algebra-intrinsic (2) (mentioned in words, not pinned: it is not used, and a
   pin would be an edge the proof does not need); what is new is the reversal of the unit alone. Same in the note.
3. Lay overreach. Replaced verbatim by the referee's two sentences; decision (2) of the note reworded the same way;
   Reading (d) now says the open orientation question is not removed and becomes "which ladder element is the nearly
   empty one" (with the window reading of the atom's ladders named in words, per Leon's D2, not pinned).
4. Clause (ii). (a) Last sentence replaced by the referee's wording: the couplings vanish as e^{kappa r_*}; recovery of
   rigid transport in the limit is argued (Reading). One-liner: "so exact geometric optics holds in no coupled channel
   (its recovery in the horizon limit is argued)". Technical level likewise. (b) The referee's closing argument (no
   radius-dependent rescaling g(r) Phi_+ is rigidly transported, by strict hyperbolicity of the pair) added to Reading
   (a) as an ARGUED remark, not as a clause (it needs the classical existence theorem for linear hyperbolic systems in
   two dimensions, not in the store); listed as decision (5) in the note. The sphere operator's spectrum is now cited to
   the stored channel theorem's proof (+-(j + 1/2)) instead of "from memory". Size of the failure reworded after RC
   Point 1 item 3 (order sqrt(f) at the mode's position, not decaying with Killing time).
5. Clause (iii). Header replaced verbatim by the referee's. Lay level, last sentence: "(this last step is argued, not
   computed)" added. hawking.greybody-inheritance-under-interface-premise cited as the stored neighbour (clause and note).

## Leon's decisions applied
- D3: the hypothesis of the companion theorem is called per-ray transport (T), "a model and not a property of the field",
  in the Reading, technical level and note; "geometric-optics hypothesis" removed from the note.
- D2: "the window reading of the atom's ladders" referred to in words in Reading (d); not pinned.
- D1: (R) not edited.

## Check weaknesses fixed
- Unit independence was built in by hand (D did not depend on the unit). r_relation now takes the flow unit and the
  continuation unit separately and derives the continuation factor from their product computed in the algebra. New
  control: flow with J, continuation with -J (and the reverse) holds at Q/(1 + Q) and fails at 1/(1 + Q). New: the trace
  T is the same function for J and -J.
- The missed perturbation (sphere term without gamma^0 gamma^1 on the left): new check of the displayed pair with its
  signs on sample even multivectors at four (lambda W, m sqrt f), and a control that the equation without the left
  gamma^0 gamma^1 does not give the pair.

## Not changed
Pins (three, versions unchanged), status, title, clause structure, id. No other store file touched.
