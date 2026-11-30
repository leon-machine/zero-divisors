# Referee C: synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring (v1)

Verdict: **SOUND WITH FIXES.** The fixes are small wording changes. No clause is wrong. The entity mostly restates
classical structure theory in the store's language, and it says so at every level except the one-liner.

## What was read
REFEREE.md and the colony BRIEF standards; the entity (entity.md, proof-main.tex, check.py, coverage.yaml); the pinned
premise synthesis.signed-directions-and-the-integer-clifford-algebra@2 (clauses (ii), (iii), (vii), (viii)); and,
for context, blade-square-signs (v3), integer-clifford-algebras-contain-no-switch, std-algebra.periodicity,
born-weights (i) and tower.witt-index-quantum-capacity. I did not read findings/, work/, RUN.md or the
integral-twists run.

## Premises
There is one pinned premise. Its clause (ii) gives q, b and the blade signs; (iii) gives the radical; (vii) gives the
universal property over every commutative R, which the proof uses for the corner isomorphism; (viii) gives the values
of G, derived over the integers as <(1-j)(1+j)^p(1-j)^q>_0. These say what the proof needs at v2. The values of G come
from the integer computation and not from the real classification, so the claim that the derivation does not use the
classification holds. Three entities are cited but not used: integer-clifford-algebras-contain-no-switch, periodicity
and born-weights. The text states this correctly.

## Proof, line by line
- **(i)** Correct. The polar identity gives b = 0 on C. The idempotents are complete and orthogonal, each with
  2^m coefficients of +-2^-m.
- **(ii), the coset lemma.** Correct. For any T, the inner sum over C of (-1)^b(T,S) is a character sum, equal to
  |C| on C^perp and 0 otherwise. Double counting then gives G = sum over C^perp = |C| times the sum over C^perp/C.
  The dimension formula follows from rank and nullity, with right kernel C intersected with rad b. The lemma holds
  for any F_2 quadratic form, as the entity says.
- **(iii)** Correct. If the quotient is anisotropic, then b-bar = 1 on distinct nonzero pairs, and three independent
  vectors would give a contradiction, so d <= 2. The quotient forms are (0), (0,1) and (0,1,1,1), with sums 1, 0, -2.
  I rechecked the residue-class arithmetic (m, d and delta in all five columns) by hand. In every column
  n = 2m + d - delta holds.
- **(iv), the corner.** This is proved as an isomorphism of R-algebras. The generators u = e_T Pi and v = e_T' Pi have
  square -Pi because q-bar = 1 on every nonzero class. They anticommute because b-bar = 1 on distinct nonzero
  classes, so (x1 u + x2 v)^2 = -(x1^2 + x2^2) Pi. The universal property (premise (vii)) then gives a unital
  homomorphism from Cl_R(0,d) into the corner, with unit Pi. It sends the blade basis to +-{Pi, u, v, uv}, which is
  an R-basis because the supports are disjoint cosets with unit coefficients. The value of d and the signs are right
  in every residue class: the corner is always negative definite (Cl(0,0), Cl(0,1) or Cl(0,2)), never Cl(1,0),
  Cl(2,0) or Cl(1,1), because maximality makes the quotient anisotropic.
  The argument that there is no idempotent over a subring of an ordered field (2a = 1 forces N = -1/4) is correct.
  The Z/5 counterexample is correct: (3 + e1)^2 = 8 + 6e1, which is 3 + e1 mod 5.
- **(v)** Correct. The image of T -> b(T, .)|_C has dimension m - delta, which gives the orbit count. In the
  two-orbit case z is central and squares to 1. The matrix-unit map is shown to be bijective, multiplicative and
  unital.
- **(vi)** Correct. It uses Tr L_x = 2^n <x>_0, and EA Pi_0 is free over the division ring D. The counts match in
  both the one-orbit case and the two-orbit case (r_+ + r_-).
- **(vii)** The result is correct. Two checks on the proof:
  - The Gauss sum over the even sets is (G_(p,q) + G_(q,p))/2, because q(S) + |S| is the form with the signs reversed.
  - The radical of b restricted to the even sets is right.
  - Fix 1 (wording): in the p - q = 2, 6 step, the proof says "n is even, so delta = 0". That is a non sequitur. For
    even n the radical of b on the even sets is {0, z}, so delta = 1 is possible a priori. The right reason is parity:
    d = 1 gives delta = 2m + 2 - n, which is even, so delta = 0.

## Recomputation (independent route; scripts in verify/referee-C/)
I wrote my own Clifford product, using a bubble sort of generator words with Fractions. It does not use GA.py or the
stored formulas. The forms q and b are read off blade squares and commutators. I verified the polar identity for
every pair.
- **codes.py**: exhaustive over every totally singular code in all 44 signatures with n <= 8. The entity enumerates
  only for n <= 6 and uses greedy growth for n = 7, 8.
  - G equals the stored value.
  - The coset lemma and the dimension formula hold for every code.
  - Every maximal code has the tabled m, d, anisotropic quotient and z-membership.
  - A half-dimensional code exists iff p - q = 0 or 2 mod 8.
  - The counts agree: 78 codes and 170 idempotents for n <= 4; 1069 codes for n <= 6.
  - Maximal codes: 270 in (8,0), (4,4) and (0,8); 765 in (5,3) and (2,6); and so on. These match the classical
    products of (2^i + 1).
  - The radical cases with z in C ((1,0), (2,1), (3,2), (0,3), (1,4), (6,1), ...) and indefinite signatures are
    covered.
- **corners.py**: every idempotent of every maximal code (374 codes) in 27 signatures: all with n <= 5, plus (3,3),
  (2,4), (4,2), (1,5), (5,1), (6,0) and (0,6).
  - Pi e_T Pi is e_T Pi on C^perp and 0 elsewhere.
  - The generators have square -Pi and anticommute for d = 2.
  - Every corner element is a +-1 combination of {Pi, u, v, uv}, a Z[1/2]-basis.
  - For one code per signature, the conjugation rule, orbit count, a matrix-unit basis with determinant +-2^k, and
    the full matrix-unit product table for n <= 5.
- **rest.py**:
  - Order hypothesis: Cl(0,1) over Z/5 and Z/13 has 2 nontrivial idempotents, and over Z/3 none. Cl(0,2) over Z/3
    has 12 and over Z/5 has 30. Over Q there are none on an eighths grid.
  - All 368 idempotents of non-maximal codes (n <= 5) split as stated.
  - Scalar parts: I took every idempotent on the half-integer grid in (2,1), (0,3), (3,0) and (1,2). I also took
    random rational conjugates of sums of r atoms in (3,2), (1,3), (4,0) and (2,3), including two-orbit cases. In all
    of them <E>_0 = r/2^m.
  - Even codes: the dimensions match for all 44 signatures (exhaustive). A half-dimensional even code exists exactly
    for (1,1), (2,2), (3,3), (4,4), (8,0) and (0,8). Definite n = 9, 10 is exhaustive: maximum dimension 4, so no
    half-dimensional code.
  - Hamming code: weights 0, 4 (x14), 8. It is singular in (8,0), (0,8) and (4,4). Its 16 idempotents have
    coefficients +-1/16, 8 per pseudoscalar class. Of the 270 maximal codes, 30 are even.
  - Lounesto's k = q - r_{q-p} equals m for all p, q <= 16.
- **Gate check**: all 5 checks pass under the lock. I made five mutants of check.py (mut/, mutants.out):
  - the wrong m in column 5;
  - mod 7 instead of mod 5;
  - a shifted negative-direction mask;
  - a corrupted Hamming generator;
  - a 1/3 in place of 1/2.

  Each one is caught, and the unmodified copy passes.

## Points for referee C
1. The correspondence holds exactly as stated, with the stored signs. One half is used only to form the
   idempotents. "Primitive exactly when maximal" is claimed only over subrings of ordered fields. Non-maximal codes
   are never primitive over any R. The order hypothesis is necessary: Z/5 for d = 1, and also Z/3 for d = 2, where
   -1 is not a square.
2. **The clock.** The proof covers every signature with n >= 1. Starting from the stored values of G, the coset lemma
   gives G = |C| times G of the quotient for every totally singular C. For a maximal C the quotient is anisotropic,
   so G-bar is 1, 0 or -2.
   The direction is from G to (m, d, delta): G fixes the dimension of every maximal code. Existence of maximal codes
   is trivial because the space is finite, and all maximal codes have the same dimension. Two consequences are
   proved: a half-dimensional code exists iff p - q = 0 or 2, and a half-dimensional even code exists iff p - q = 0.
   The proof does not compute G from the codes; it takes the stored G as given. The counts 270 and 30 are labelled
   computed. I recomputed all counts exhaustively and they agree.
3. **Doubly-even self-dual codes.** The condition 8 | n is proved here from the stored Gauss sums by the coset lemma.
   Gleason's theorem and MacWilliams' identity are not used as premises. Lattices, theta series and weight
   enumerators are explicitly excluded. The classical condition is credited: MacWilliams and Sloane, and Gleason,
   flagged "from memory".
   I checked the attributions against the arXiv abstracts:
   - quant-ph/9605005 (Calderbank, Rains, Shor and Sloane, PRL 78 405): correct.
   - 1610.03583 (Ablamowicz): appendix A does state k = q - r_{q-p}, with Radon-Hurwitz numbers in footnote 6, as
     the note says.
   - math/0311289 (Nebe, Quebbemann, Rains and Sloane): about generalized doubly-even self-dual codes. Gleason is not
     in the abstract, and I did not check the body.
4. **Transcription.** The entity transcribes classical theory: Witt decomposition over F_2, Lounesto's structure
   theorem, matrix units, and the classical theorem that doubly-even self-dual codes need 8 | n. The links it adds
   are real but small. It derives, for all signatures, the m and the corner dimension that born-weights (i)
   computed for eight signatures, and the type that blade-square (iv) read off by comparison. These links sit only
   in the text; the derivation uses one premise.
   It is filed at that size in the title, the formal "Size and scope" paragraph, the technical level, the lay level
   and the extraction note. The one exception is the one-liner, where "the clock by p - q mod 8 without the real
   classification" reads as new.
   The statement over every ring containing 1/2 (Cl(p+1,q+1) = M_2(Cl(p,q)) and so on, when 2 is a unit) is also
   classical, and is not credited separately.
5. **Sixteen and twenty-four.** No claim ties sixteen components, twenty-four arrays or the stored recurrence to a
   code. "Sixteen idempotents" is just 2^4 in Cl(8,0), and the recurrence is explicitly disclaimed.

## Fixes
1. proof (vii), case p - q = 2, 6: replace "n is even, so delta = 0" with "d = 1 gives delta = 2m + 2 - n, which is
   even, so delta = 0".
2. formal (v): change "the matrix size and the type of Cl_R(p,q) are fixed by n and p - q mod 8" to
   "Cl_R(p,q) is Mat_{2^m}(Cl_R(0,d)) (or two copies of Mat_{2^{m-1}}), with m and d fixed by n and p - q mod 8".
   Over rings where Cl_R(0,d) splits (Z/5, the complex numbers), matrix size and type are not invariants. They are
   invariants over a subring of an ordered field, where the corner has no idempotent.
3. technical: after "over a ring with a square root of -1 the corner Cl(0,1) splits", add "and over every finite
   field of odd characteristic Cl(0,2) splits (Z/3: twelve nontrivial idempotents)".
4. lay: change "the pieces cannot be cut further" to "...cannot be cut further using ordinary fractions".
5. one-liner: add "(classical structure theory, restated)". Optionally credit the classical statement over
   commutative rings with 2 invertible (for example Knus, Quadratic and Hermitian Forms over Rings, from memory).

House style is clean: no em dashes, no banned words, no bare imaginary unit, and no run or method names in the store
text beyond the standard proposed_by and credit fields.

## Not verified
- The body of Nebe, Quebbemann, Rains and Sloane (only the abstract was read).
- The general-n statements beyond the enumeration, beyond the hand check of the proof. These are n > 8 for codes,
  n > 6 for corners, n > 5 for matrix-unit products, and n > 10 for even codes.
