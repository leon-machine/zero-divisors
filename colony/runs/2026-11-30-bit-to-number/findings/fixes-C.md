# Fix round, target C (entity synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring)

Referee verdict: SOUND WITH FIXES (verify/referee-C.md). All five fixes applied, in the entity folder only. No
clause changed in substance; version stays 1 (not yet accepted).

1. Proof (vii), case p - q = 2, 6 mod 8: "n is even, so delta = 0" replaced by the parity argument (the sum is 0,
   so d = 1, which gives delta = 2m + 2 - n, even because n is; so delta = 0 and m = n/2 - 1). The referee is
   right: for n even the radical of b on the even sets is {0, z}, so delta = 1 was not excluded by "n even".
2. Formal (v): now says that Cl_R(p,q) is Mat_{2^m}(Cl_R(0,d)), or two copies of Mat_{2^(m-1)}, with m and d fixed
   by n and p - q mod 8 and d read from the sign of G; and that the size and the ring Cl_R(0,d) are invariants only
   where Cl_R(0,d) has no idempotent of its own (a subring of an ordered field). Same change in "Size and scope",
   the technical level, the one-liner, the extraction note and the proof of (v), which now shows the other
   descriptions where the corner splits (two copies over Z/5 for d = 1; Mat_2(k) for Cl_k(0,2) over a field with an
   odd number of elements, by an explicit unit exchanging the two idempotents).
3. Technical: added that Cl(0,2) splits over every finite field of odd characteristic (Z/3: twelve idempotents
   other than 0 and 1, although -1 is not a square there). Also at the formal level (clause (iv), with the
   idempotent 2 + 2e_1 + 2e_2 over Z/3) and in the proof of (iv): if a^2 + b^2 = -1 then (1 + a e_1 + b e_2)/2 is
   idempotent, and in a field with an odd number s of elements the sets {a^2} and {-1 - b^2} have (s+1)/2 elements
   each and meet. Recomputed by my own script before writing: Cl(0,1) over Z/3, Z/5, Z/7, Z/13 has 0, 2, 0, 2
   nontrivial idempotents and Cl(0,2) has 12, 30, 56, 182 (agreeing with the referee's 12 and 30). The Z/3 counts
   (0 and 12) and the idempotent 2 + 2e_1 + 2e_2 are now in check.py (fourth function) and in coverage.yaml.
4. Lay: "cannot be cut further using ordinary fractions (in some other number systems they can)".
5. One-liner: opens with "(Classical structure theory, restated.)"; the clock is said to be derived from the stored
   Gauss sum, with type and size invariants over subrings of ordered fields. The extraction note credits the
   classical description over commutative rings with 2 invertible (Knus 1991; Hahn 1994; both from memory, not
   read).
Also recorded in the extraction note: the enumerations that the check runs by greedy growth for n = 7, 8 were redone
exhaustively in review by independent code with the same results; math/0311289 was read only in the quoted passages
(author) and in the abstract (review).

Not changed: the title, the statement of clauses (i), (ii), (iii), (vi), (vii), the pinned premise, the other four
check functions.

Gates after the fixes (30 November, lock 1):
- tp.lint: 0 errors, 0 warnings.
- tp.checkone: all 5 checks passed.
- tp.mutants (check.py changed): exit 0, no W413; survivors 0, 0, 0, 3, 1 of 8 sampled, all sample inputs
  (gates/C-mutants-fix.log).
- tp check, layers 1,2,3,5 (run once, after the last edit): 0 errors, 3 warnings (the baseline's W503 x 2 and
  W501), none naming the entity (gates/C-store-fix.log; /tmp/store-C.log).
