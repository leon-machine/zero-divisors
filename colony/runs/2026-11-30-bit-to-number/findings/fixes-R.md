# Fix round: target R, entity synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there

Referee verdict: SOUND WITH FIXES (verify/referee-R.md). All six fixes applied, in the entity folder only.
Nothing rebutted.

1. (M) and (S). Ruling applied: the weights of a mixture (M) are taken in Z[1/2]. Then every (M) is an (S) and
   every (S) restricts to a (W), each inclusion strict (omega_{5/16}; omega_{1/2}). Thresholds restated exactly:
   in the family, (M) iff r dyadic and |r| <= 1/4; state of (P) iff 8r^2 <= 1, which for rational r is
   8r^2 < 1; (S) iff r dyadic and 8r^2 < 1; (W) iff |r| <= 1/2 (dyadic values iff r dyadic). Changed at: formal
   (definitions, clause (iii) heading, (a), (b), (c), the summary sentence, "over Q"), technical, one-liner,
   extraction note, proof ((iii): inclusions, (a), (b), (c)). The lay level speaks of no threshold in r and the
   title names none; both unchanged on this point. The example the old wording got wrong is stated (formal and
   proof) and pinned in the check: omega_{1/12} is a mixture of dyadic atoms with weights 2/3, 1/3, has
   omega(C) = 2/3 and is not a dyadic state. The check also counts the three conditions on the grid r = j/64,
   |j| <= 40: 33, 45, 65, each set inside the next, with the witness 8(1 - 8r^2) never zero.
2. Lay: "24 finest (rank-one) yes-or-no questions".
3. Lay: after "the value a world of pre-existing answers allows": "That does not make these states classical:
   the same 24 questions admit no answers fixed in advance." And "then, by a postulate, the continuum". Also
   "values as close as one likes to the quantum limit" in place of "up to".
4. Reading: the sentence on (RP) now says "if it stays within the algebra of two modes, where that hypothesis
   is stated". The referee's remark on a spectator mode is added, and one part of it is upgraded from argued to
   PROVED with an exact finite argument (new last sentences of clause (iv), with proof): every linear functional
   on Cl(3,3) that restricts to omega_{1/2} has density blocks with D'_11 + D'_22 = m(rho_{1/2}), so its values
   on the four dyadic atoms of the rays (v, +-w), (w, +-v), v = (1,0,-1,1), w = (1,0,0,0), have sum -1/4 (cross
   terms cancel in pairs), and one is negative. For the natural extension each is -1/16: the referee's number,
   verified exactly in the algebra of three modes by the check, which also verifies the sum -1/4 for three
   choices of the blocks. What stays ARGUED, and is said to be so: that non-negativity on the dyadic projectors
   of three modes gives the bound for every weight. Technical and lay levels carry one clause each on this.
5. Extraction note: "survey of the graph", "on the lead that", "named by the lead", "the same lead" removed.
6. Literature: Okay, Chung and Ipek reworded to what the abstract says (vertices of MP_0 and MP_1; a
   decomposition of the two-qubit polytope using MP_1 and the no-signalling polytope of the (2,3,2) scenario);
   "trace-one operators non-negative on all stabiliser projectors, the polar of the stabiliser polytope" is now
   attributed to Zurel, Okay and Raussendorf, from memory; the two sentences that said the polytope "is known to
   contain no-signalling tables" now say the literature relates it to a no-signalling polytope. Lubotzky,
   Phillips and Sarnak: reference given (Comm. Pure Appl. Math. 39 (1986) S149), flagged from memory, not read,
   not used.

Consequence for the proposed open-problem text (attack-R.md): the sentence "a derivation of the bound from
non-negative weights of records on projectors must use projectors with an odd prime in their denominators" is
true within two modes only; the proposed paragraph is corrected there.

Gates after the fixes (30 November, each under flock /tmp/gate-0.lock; logs in gates/R-*.log):
- tp.lint: 0 errors, 0 warnings, 6 info.
- tp.checkone: all 6 checks passed.
- tp.mutants (run once, check.py changed): exit 0, six functions ok, no W413 (survivors 2, 2, 1, 1, 3, 2 of 8).
- tp check layers 1,2,3,5: 0 errors, 3 warnings (the baseline's), no line naming the entity.
- check4: pending (orchestrator).
