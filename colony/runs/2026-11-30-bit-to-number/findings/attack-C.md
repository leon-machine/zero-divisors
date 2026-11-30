# Attack findings: target C (codes, lattices and theta functions as the chain from the bit to number), run 2026-11-30-bit-to-number

Written before any computation (everything below is by hand or by reading the store; nothing has been run).
Role: attacker, adversarial towards the leads. Bears on the foundation layer (F1 to F4) and on the primer's
section on the bit. No open problem is attacked; low yield on open problems is expected and is said in
anything filed.

## 1. What the store already holds (to be cut from anything filed)
Read in full: premise-the-bit (F1), premise-minimal-non-commutativity (F2), blade-square-signs-f2-quadratic-form
(v3), signed-directions-and-the-integer-clifford-algebra, integer-clifford-algebras-contain-no-switch,
std-algebra.periodicity, obj.std-algebra.primitive-idempotent, imported-theta-function-identities,
tower.rigidity-clock-frozen, one-window-parity-recurrence (the 24). Also found by search and read:
born-weights-under-positivity (clause (i)), note.synthesis.grading-of-the-bit-ladder, tower.witt-index-quantum-capacity,
std-algebra.fock-representation, the classification entities, the findings of author R and of the run on integral twists.

Stored, so not mine to claim:
- S1. e_S^2 = (-1)^{q(S)}, q(S) = C(|S|,2) + |S cap N|, polar form b(S,T) = |S||T| + |S cap T| = anticommutation;
  radical; Gauss sum G = sum_S e_S^2 = <(1-j)(1+j)^p(1-j)^q>_0 and its five values by p - q mod 8
  (blade-square-signs (ii)-(iv); re-derived over Z, with no use of the real classification, in
  signed-directions (ii), (iii), (viii)).
- S2. The NUMBER of blades of square +1 is (2^n + G)/2 (signed-directions (viii), the P of its proof), and the
  form q is equivalent to H^m or H^{m-1} + P (n even), with the odd cases, by an explicit hyperbolic
  decomposition inside that proof. So "a totally singular subspace of dimension n/2 exists when G = 2^{n/2}" is
  one line from a stored PROOF; it is not in any stored STATEMENT.
- S3. Lead C1, first half, is stored: born-weights (i) proves that for commuting, independent, maximal blades
  b_1..b_m of square 1 the 2^m products prod (1 + chi_i b_i)/2 are pairwise orthogonal atoms summing to 1, with
  corner spanned by the b Pi, b a commuting blade of square -1. It is stated over Q or an ordered field, with
  "atom" meaning self-adjoint corner = k Pi. What it does NOT hold: any formula for m; the corner dimension is
  only "computed: 1, 2 or 4 for p + q <= 5 and (2,4), (3,3)", with m = 1,1,2,3,1,0,1,2 listed for eight signatures.
- S4. Over Z there is no idempotent but 0, 1 (no-switch (i)); with 1/2 a switch exists when p, q >= 1 (iii).
  Nothing stored says what Z[1/2] gives in general (the ring Z[1/2] is named in one note only; author R found the
  same and is working on the two-mode rung).
- S5. The identification "sign of G <-> real / complex / quaternionic type" is stored only BY COMPARISON with the
  real classification: blade-square-signs (iv) pins transport.classification-real-clifford-algebras and compares
  tables; the extraction note of signed-directions says in so many words that this identification "is not"
  re-derived there. The ladder note puts the classification by p - q mod 8 at step 6, after completion (F4),
  through std-algebra.periodicity (tensor rules over R).
- S6. The real Witt index min(p,q) as the number of VECTOR mode pairs (tower.witt-index-quantum-capacity). This is
  a different index from the F_2 Witt index of the blade-square form (for Cl(8,0): 0 against 4).
- S7. Theta: only the import (products, the inversion, the quartic identity, theta_2 theta_3 theta_4 = 2 eta^3),
  at one argument, and the Jacobi triple product import. No lattice, no code, no weight enumerator, no
  MacWilliams identity, no Hamming/Golay/E_8/Leech anywhere in the store (grep: zero hits for each).
- S8. The recurrence: U = e^{2 pi J n/24} Gamma, proved; the grading Gamma is clause (i), exact on finite windows;
  the 1/24 is the zeta value zeta(-1,1/2) = 1/24 of the window reading. The 9 November decision: a test only.

## 2. Leads against the store, by hand
- C1. "Totally singular code = commuting involutions; products of (1+e_S)/2 idempotent; primitive iff maximal."
  First half stored (S3). Not stored and provable in a few lines: (a) the exact dictionary (a set of blades closed
  under product up to sign, commuting, all of square +1 <=> a subspace on which q vanishes; b vanishes on it for
  free by polarisation); (b) the dimension m of EVERY maximal code and the corner of its atoms, read from the
  stored Gauss sum by a coset lemma, G = |C| * (Gauss sum of q on C^perp/C), with C^perp/C anisotropic of
  dimension 0, 1, 2 and Gauss sum 1, 0, -2 when C is maximal; (c) hence the type (R, C, H) and the matrix size
  WITHOUT the real classification, over every ring containing 1/2; (d) exact denominator 2^m over Z[1/2].
  "Count of maximal codes vs the Gauss sum": the count of singular vectors is stored (S2); the count of maximal
  codes (2*3*5*...*(2^{m-1}+1) in the split case, from memory) is a classical formula with no stored partner.
  Expect: computed for small n, findings only.
- C2. As stated the lead is slightly wrong in the store's terms, and the correction is the content: with the
  stored form in Cl(n,0), q(S) = 0 iff |S| = 0 or 1 mod 4, so a code of dimension n/2 of commuting square-one
  blades exists iff G = 2^{n/2} iff n = 0 or 2 mod 8 (at n = 2: {1, e_1}); the classical "doubly even" is the
  code inside the EVEN subalgebra, whose Gauss sum is <(1+j)^n>_0 = (G(n,0) + G(0,n))/2, positive with the
  pseudoscalar of square +1 exactly at n = 0 mod 8. So Gleason's condition 8 | n is clock position 0 read in the
  even subalgebra (Cl^+(n,0) two real matrix algebras), and BOTH directions follow from the coset lemma; no
  import of Gleason's theorem is needed for existence, because a maximal code exists trivially and the lemma
  fixes its dimension. The length-eight code: four commuting grade-4 blades of Cl(8,0).
- C3. Construction A, theta series = weight enumerator in theta_3(2 tau), theta_2(2 tau), MacWilliams <-> the
  stored inversion: all textbook (Conway and Sloane ch. 7; Ebeling). The store holds theta functions at one
  argument; the doubling relations theta_3(tau/2) = theta_3(2 tau) + theta_2(2 tau),
  theta_4(tau/2) = theta_3(2 tau) - theta_2(2 tau) are series rearrangements. Nothing here touches a stored
  result except the import itself. Expect KC2 for this lead: primer material.
- C4. By hand: the partition function of n half-offset arrays is theta_3^n / eta^n = (theta series of Z^n)/eta^n.
  Z^n is unimodular and ODD for every n. tau -> tau + 1 sends theta_3 to theta_4, the insertion of
  (-1)^{x.x} = (-1)^{sum x_i}: that is the stored grading Gamma (clause (i)), and eta^{-n} gives the stored
  phase e^{-2 pi J n/24} (clause (ii)). So in the stored recurrence the whole 24 is eta's (the zero-point value
  1/24); no code and no even lattice enters, and n is unrestricted. "The code's eight" belongs to a DIFFERENT
  condition the store does not pose (a sea whose charge lattice is even unimodular: then 8 | n is forced by the
  lattice and the left-over phase is a cube root of unity, trivial iff 3 | n/8). Sixteen arrays or twenty-four
  arrays as a code in the store's terms: I know of no stored map from arrays to directions of one Clifford
  algebra whose blade-square form would carry such a code. Expect KC3.

## 3. Routes
1. (the leads' own) One entity "codes, lattices, theta": C1 + C2 + C3 as a chain. Delivers a readable chain.
   Needs imports (MacWilliams, Construction A, theta at 2 tau). Fails KC2 on the C3 half: transcription.
2. (from another subject: the weights results, born-weights clause (i), and the ring ladder of author R) Take the
   stored atoms construction and the stored Gauss sum and prove the missing link between them: the coset lemma,
   the dimension and corner of every maximal code in every signature, the matrix structure over Z[1/2] with the
   type read from the sign of G, so that the mod-8 clock is a theorem at the rung Z[1/2] of the ladder and no
   longer rests on the real classification. Codes are the language; the length-eight code and the 8 | n statement
   are one clause and the example. Delivers: a proved edge foundation -> clock, an upgrade of a "computed" clause
   of a stored theorem to "proved", and the complement of the no-switch theorem. Needs: only stored forms and
   short F_2 linear algebra. Fails if the corner/matrix-unit argument needs more than 1/2 or if some signature
   breaks the pattern (then KC1).
3. (my own, adversarial) Try to break "primitive exactly when maximal" and "the role of 1/2": (a) over a ring in
   which -1 is a square (Z[1/2, J]-like, or F_5) the corner R[j] splits, so "primitive iff maximal" is false in
   general and needs an ordered-field hypothesis; (b) the count of halvings: is 2^{-m} the exact denominator, and
   is a complete system of 2^m orthogonal idempotents impossible in 2^{-(m-1)} Cl_Z? (c) do idempotents NOT of
   code form (boosted ones) evade any of this (they do not change the corner up to isomorphism, but the statement
   must be about code atoms only).
Choice: route 2 with the hypotheses found by route 3 written into the statement; C3 and C4 written up in this file
as primer material and kept out of the entity (a Reading of at most a few lines, and nothing in the title).
Reason: route 2 is the only one where a stored gap (S5) and a stored "computed" clause (S3) are closed by a proof;
route 1 is transcription.

## 4. Kill conditions (registered before computing)
- KC1 (RUN). C1 fails with the stored form: some totally singular code gives non-commuting or square -1 blades, or
  the products are not idempotent over Z[1/2], or the denominators are not 2^m. Test: exhaustive over all
  signatures n <= 6 and the length-eight code in (8,0), (0,8), (4,4).
- KC1b (mine). The predicted table fails somewhere: for some signature with n <= 8 a maximal code (found by
  exhaustive or greedy search from every starting vector) has dimension different from the value forced by G
  (n/2; n/2 - 1; (n+1)/2; (n-1)/2; (n-1)/2 for p - q = 0,2; 4,6; 1; 5; 3,7 mod 8), or a corner rank other than
  1, 4, 1, 4, 2. Then the lemma is wrong and nothing is filed.
- KC1c (mine). The stored table of born-weights (i) (m = 1,1,2,3,1,0,1,2 and corner 1,1,1,1,2,4,4,4 for (1,1),
  (2,0), (2,2), (3,3), (3,0), (0,2), (1,3), (2,4)) disagrees with the formula. Then one of the two is wrong.
- KC2 (RUN). Nothing beyond transcription and no new edge between stored results: file nothing, write the chain
  here. Decided AFTER the computation by this test: does the result (a) prove something a stored entity only
  computes or only compares, and (b) is every clause either that or a clearly labelled restatement of classical
  structure theory? If the stored entities already contain the type identification without the real
  classification (a second search before filing), KC2 fires for the whole target.
- KC3 (RUN). C4 gives no stored correspondence: say so, keep it out of the title. Expected to fire.
- KC4 (mine). Overlap with author R (the Z[1/2] rung on two modes) or with the integral-twists entity: read both
  findings files at the midpoint and before filing; if R files "Cl over Z[1/2] is the full matrix ring" for two
  modes, mine cites nothing of R's (proposals cannot cite proposals) and states the general case; say the overlap
  in the note. If R files the general case, I drop that clause.
- KC5 (mine). A doubly-even self-dual code exists in Cl(n,0) for some n not divisible by 8 with n <= 12
  (exhaustive count of maximal doubly-even codes), or none at n = 8: then the clause is wrong.

## 5. Literature (status: all from memory at this point; to be read before citing)
F. J. MacWilliams and N. J. A. Sloane, The Theory of Error-Correcting Codes (1977): MacWilliams identity,
doubly-even self-dual codes, Gleason's theorem. A. M. Gleason, Actes ICM Nice 1970. J. H. Conway and N. J. A.
Sloane, Sphere Packings, Lattices and Groups, ch. 7 (Construction A, theta series). W. Ebeling, Lattices and
Codes. A. R. Calderbank, E. M. Rains, P. W. Shor and N. J. A. Sloane, "Quantum error correction and orthogonal
geometry", Phys. Rev. Lett. 78 (1997) 405 (totally singular subspaces of the extraspecial group's form as
commuting groups of real Clifford elements: the closest prior art to C1). D. Quillen, Math. Ann. 194 (1971)
(maximal elementary abelian subgroups of extraspecial 2-groups and maximal isotropic subspaces). P. Lounesto,
Clifford Algebras and Spinors, ch. 17 (a primitive idempotent of Cl(p,q) as a product of k = q - r_{q-p}
factors (1 + e_T)/2, r_i the Radon-Hurwitz numbers). G. Nebe, E. M. Rains and N. J. A. Sloane, Self-Dual Codes
and Invariant Theory (2006) (codes, Clifford groups and weight enumerators). Ovsienko arXiv:1601.07664 and
Elduque and Rodrigo-Escudero arXiv:1801.07002 (already credited in the stored entities).

## 6. Progress log
- (computed, exact, work/C/explore1.py) KC1b does NOT fire. For all 44 signatures with n <= 8, by exhaustive
  enumeration of every totally singular code: every maximal code has the dimension m forced by the Gauss sum
  (n/2; n/2 - 1; (n+1)/2; (n-1)/2; (n-1)/2 for p - q = 0,2; 4,6; 1; 5; 3,7 mod 8), the quotient C^perp/C is
  anisotropic of dimension d = 0, 2, 0, 2, 1, and G = |C| x (1, 0 or -2). The coset lemma holds for every
  totally singular code, maximal or not.
- (computed) KC1c does NOT fire: the eight rows of the stored table of born-weights clause (i) are reproduced
  (m = 1,1,2,3,1,0,1,2; corner dimension 1,1,1,1,2,4,4,4).
- (computed) Counts of maximal codes (classical, no stored partner, kept here only): split case 2, 6, 30, 270 for
  n = 2, 4, 6, 8 (the product of 2^i + 1, i < m); elliptic case 1, 5, 45, 765; n odd with the pseudoscalar of
  square -1: 3, 15, 135. Nothing ties these to a stored result beyond the stored count of singular vectors
  (2^n + G)/2; not filed as a clause, except the two numbers at n = 8.
- (computed, exact, work/C/explore3.py, GA.py) KC1 does NOT fire. In the 20 signatures with n <= 5: the products
  of the (1 + chi_i b_i)/2 are orthogonal idempotents of sum 1 with coefficients +-2^-m; the corner of an atom is
  spanned by the e_T Pi, T in C^perp, with the multiplication table of Cl(0,d); the elements g c g'^-1 (blades g,
  c in the corner) are 2^n elements with dyadic coefficients whose determinant against the blades is a power of
  two, and they multiply as matrix units. So Cl over Z[1/2] is the matrix ring over Cl(0,d), or two copies.
- (computed, work/C/explore2.py) KC5 does NOT fire. Maximal dimension of a totally singular code of EVEN sets:
  n/2 exactly when p - q = 0 mod 8, for every signature with n <= 8 and for (n,0) to n = 10; (8,0): exactly 30
  doubly-even self-dual codes, all with weights 0, 4 (14 times), 8, among the 270 maximal codes; (2,2): 2, (3,3):
  6, (4,4): 30 (in (l,l) the mode parities span one).
- (computed, work/C/explore4.py) m equals Lounesto's k = q - r_{q-p} (Radon-Hurwitz numbers) in all 288
  signatures with p, q <= 16. So the dimension is Lounesto's count; what is added is that it is the Witt index of
  the stored F_2 form, read from the stored Gauss sum.
- Route 3 (adversarial) results: (a) "primitive iff maximal" is false over a ring with a square root of -1
  (3 + e_1 in Cl(0,1) over Z/5); an ordered-field hypothesis is written into the clause. (b) Over an ordered
  field every idempotent has scalar part r/2^m (trace of left multiplication = rank; right Peirce decomposition
  over the code's idempotents), so boosted idempotents do not evade the count: checked exhaustively on a grid of
  quarter integers in Cl(1,1), Cl(2,0), Cl(1,0) (60, 60, 2 proper idempotents, all of scalar part 1/2) and on
  conjugated sums of atoms in Cl(2,2).
- Midpoint reading (30 Nov): author R filed synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-
  that-separate-there and keeps "the blade order of the mode algebra over Z[1/2] is the full matrix ring" as a
  preliminary lemma for the mode algebras with the stored matrix units; the general statement and the type are
  mine (KC4: no clause dropped; neither entity cites the other). Author G agrees with the hand analysis of C4.
  The integral-twists entity does not overlap.
- KC2 decision. Second search of the store: no stored entity derives the type (R, C, H) or the matrix size from
  the blade-square form without the real classification (S5 stands), and no stored entity gives m or the corner
  in general (S3 stands). So KC2 does NOT fire for route 2: the entity proves what one stored theorem only
  computes (the table of born-weights (i)) and what two others only compare (the type against the classification).
  KC2 DOES fire for leads C3 and C4 and for the count of maximal codes: nothing but transcription; written in
  section 7 and kept out of the entity. KC3 fires (below).
- Literature read on 30 November (through fetched text, partly truncated): R. Ablamowicz, "On Clifford algebras
  and related finite groups and group algebras", arXiv:1610.03583 (appendix A (c): the product of k = q - r_{q-p}
  factors (1 +- e_T)/2 over commuting basis monomials of square 1 is a primitive idempotent, 2^k of them; no
  F_2 form, Gauss sum or code there); Calderbank, Rains, Shor and Sloane, "Quantum error correction and
  orthogonal geometry", arXiv:quant-ph/9605005 (the extraspecial 2-group as real orthogonal matrices, the quadratic
  form on its quotient, totally singular subspaces and their eigenspaces as codes; first half of the text only);
  Nebe, Quebbemann, Rains and Sloane, arXiv:math/0311289 (Gleason's theorem quoted with the generators H_8 and
  G_24; "the length of a doubly-even self-dual binary code is divisible by 8" used as known); Dymarsky and
  Shapere, "Quantum stabilizer codes, lattices, and CFTs", arXiv:2009.01244 (Construction A, the theta series as
  the weight enumerator in theta_3(q^2), theta_2(q^2), MacWilliams and the modular transformation; first half
  only). Not read, cited from memory: MacWilliams and Sloane; Conway and Sloane; Gleason 1970; Quillen 1971;
  Lounesto's book; Ebeling. One fetch (the arXiv abstract page of quant-ph/9605005) was refused by the permission
  system and the ar5iv copy was read instead.
- KC5 as run: the exhaustive enumeration of doubly-even codes reached n = 10, not the registered n = 12 (the
  enumeration at 11 and 12 was started and lost when the session was interrupted; not repeated). The statement
  for every n is proved in clause (vii), so the shortfall is in the size of the computed sample only.
- Filed: synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring. One
  premise pinned (synthesis.signed-directions-and-the-integer-clifford-algebra@2); status proved; seven clauses
  proved, two counts at n = 8 computed, one Reading argued; transport-absent; bears on no open problem.
  Gates (30 Nov, lock 1): tp.lint 0 errors 0 warnings; tp.checkone all 5 checks passed; tp.mutants exit 0, no
  W413 (survivors 0, 0, 0, 3, 1 of 8; the survivors are sample inputs); tp check layers 1,2,3,5: 0 errors,
  3 warnings, none naming the entity (the baseline's W503 x 2 and W501). Logs in gates/C-mutants.log, C-store.log.

## 7. The chain, as material for the primer's section on the bit
Labels: P proved in the filed entity; S stored; T textbook (transcribed, from memory unless marked); C computed
here; A argued.
1. (S) The bit: configurations F_2^n. One central sign bit: every blade squares to +-1, e_S^2 = (-1)^{q(S)}, and
   q is a quadratic form over F_2 whose polar form says which blades anticommute.
2. (P) A code (a linear subspace of F_2^n) on which q vanishes is the same thing as a set of commuting blades of
   square one closed under products. With one half, each such code of dimension m cuts the algebra into 2^m
   orthogonal idempotents, each with 2^m coefficients +-2^-m. Over the integers there are none (S).
3. (P) The Gauss sum G = sum of all blade squares counts them: for a maximal code G = 2^m x (1, 0 or -2), the
   last factor being the Gauss sum of what is left over, Cl(0,0), Cl(0,1) or Cl(0,2). So the sign of G is the
   type and its size is the matrix size: Cl over Z[1/2] is the 2^m by 2^m matrices over Cl(0,d), or two copies.
   That is the mod-8 clock, obtained with the bit, the sign, the integers and one halving; no completion.
4. (P) The clock position 0 is where a half-dimensional code fits inside the EVEN subalgebra. In definite
   signature such a code is a doubly-even self-dual code, so these exist exactly when 8 divides n (Gleason's
   condition, T; proved here from the Gauss sum). At n = 8 it is the extended Hamming code: four commuting
   4-blades of Cl(8,0), sixteen primitive idempotents with coefficients +-1/16 (C: 30 such codes among 270
   maximal codes). In split signature (l,l) the same role is played by the stored mode parities (S).
5. (T; C for the first six coefficients) Construction A: the integer vectors that reduce modulo 2 to a codeword,
   with the form x.x/2. The lattice is even exactly when the code is doubly even, and unimodular exactly when the
   code is self-dual. Its theta series is the weight enumerator evaluated at theta_3(2 tau), theta_2(2 tau) (a
   coordinate is even or odd). For the length-eight code the lattice is E_8 and the series is
   1 + 240 q + 2160 q^2 + 6720 q^3 + 17520 q^4 + 30240 q^5 (C, exact integer series; equal to 1 + 240 sum
   sigma_3(n) q^n to that order).
6. (T) MacWilliams' identity W_{C^perp}(x,y) = |C|^-1 W_C(x + y, x - y) is the finite Fourier transform on
   F_2^n, the same one-line character sum as the coset lemma of step 3. Under tau -> -1/tau the stored inversion
   (S) with the rearrangements theta_3(tau/2) = theta_3(2 tau) + theta_2(2 tau),
   theta_4(tau/2) = theta_3(2 tau) - theta_2(2 tau) sends the pair (theta_3(2 tau), theta_2(2 tau)) to
   sqrt(-I_4 tau/2) times (x + y, x - y): so the inversion of the theta series of a code's lattice IS MacWilliams'
   identity, and a self-dual code gives a series that returns to itself. Number enters here: the coefficients
   count lattice vectors, and for an even unimodular lattice the series is a modular form (E_4 for E_8).
7. (A) What the chain does NOT reach in the store: see C4 below. The primer can say that the same finite Fourier
   transform over the bit appears three times (the Gauss sum that gives the clock, MacWilliams' identity, the
   theta inversion); it should not say that the store derives modular forms from the bit: steps 5 and 6 are
   textbook and nothing stored uses a code's lattice.

### C4, decided (argued, with the stored clauses named)
- The partition function of n half-offset arrays is (theta_3/eta)^n; theta_3^n is the theta series of Z^n,
  which is unimodular and ODD for every n. Under tau -> tau + 1, theta_3 -> theta_4: the insertion of
  (-1)^{x.x} = (-1)^{x_1 + ... + x_n}, which is the stored grading Gamma (recurrence clause (i), proved exactly
  on finite windows), and eta^-n gives the stored phase (clause (ii)), whose 1/24 is the stored zero-point value.
  So in the stored recurrence U = e^{2 pi J n/24} Gamma the whole 24 is eta's. No code enters and n is free.
- "The code's eight" belongs to a different condition, not posed in the store: that the charge lattice be EVEN
  unimodular (so that no grading is left). That needs 8 | n (step 4 and 5), uses a sector of zero-offset arrays
  that the stored premise (Q) does not contain (the store has the zero offset only as a remark: the one-window
  flow is the identity there), and leaves a cube root of unity that is trivial when 3 | n/8. The split
  1/24 = 3/8 - 1/3 is arithmetic (author G's G1).
- Sixteen: in the store's own terms the sixteen components of a generation are sixteen of the 32 idempotents of
  the stored mode-parity code of the ten twisted Majorana directions (signature (5,5), length ten, dimension
  five, a half-dimensional even code at clock position 0). So sixteen is a number of ATOMS, 2^5/2; it is not a
  code length. The only code that structure gives on sixteen coordinates is the table of the parities' signs on
  the sixteen states, the first-order Reed-Muller code of length 16 and dimension 5 (T): doubly even, not
  self-dual, and nothing stored uses it. Twenty-four arrays: no stored structure at all (Golay, Leech, Niemeier:
  the same number only). KC3 fires; none of this is in the entity or its title.
- Is the eighth-root part of the zero-point phase the stored clock? No stored map. The clock is e^{2 pi J/8} per
  DIRECTION ((1 + j)^n in the stored Gauss sum); the zero-point phase is 1/24 per ARRAY, an array being an
  infinite tower of hyperbolic planes each of Arf invariant 0 (the stored ascent does not move the clock). From
  memory: the classical relation between a central charge and a Gauss sum (Milgram; the sixteenfold way) has
  period sixteen in real fermion modes against eight for the Clifford clock, so even the modulus differs by a
  factor of two under the naive identification. Same number only.

## Unexpected links
- born-weights clause (i) <- blade-square form: the stored "computed" table of m and of the corner's dimension
  is a theorem in every signature (filed clauses (iii), (iv)).
- The F_2 Witt index m of the blade-square form against the real Witt index min(p,q) of
  tower.witt-index-quantum-capacity: m counts commuting square-one BLADES, min(p,q) counts mode pairs made of
  VECTORS; m >= min(p,q) (the mode parities), with m = 4 against 0 in Cl(8,0). Stated in the entity's technical
  level as a caution, not a result.
- The coset lemma and MacWilliams' identity are one character sum over F_2 (section 7, step 6).
- Author R's Z[1/2] rung: R's 24 dyadic atoms on two modes live in Cl over Z[1/2] = Mat_4(Z[1/2]), which is the
  case (2,2) of filed clause (v); R's preliminary lemma and my clause agree there (R: denominators 4 = 2^m, m = 2).
- The ladder note (note.synthesis.grading-of-the-bit-ladder) puts the classification at step 6, after
  completion. Filed clause (v) puts type and matrix size at the first ring containing 1/2 (between its steps 3
  and 4). What still needs (F4): that Cl_R(0,1), Cl_R(0,2) are the only further division algebras (Frobenius).

## Proposed text for the open-problem record
None. The target bears on no open problem; the entity says so. For op.positivity-of-values (author R's problem)
nothing is added beyond the remark that atoms exist over Z[1/2] in every signature.

## Decisions for Leon
1. Accept or not: the entity is classical structure theory restated; its case rests on three edges (the stored
   "computed" table becomes a theorem; the type is derived, no longer compared; the clock sits at Z[1/2]). If
   that is judged transcription after all, the right outcome is to drop it and keep section 7.
2. founded_on: give the entity the edge to synthesis.premise-superposition-over-the-integers, as the two results
   it continues have (maintainer-only; not set).
3. Re-pointing (maintainer): born-weights clause (i) could cite this result for m and the corner in place of
   "computed"; blade-square-signs (iv) and the note of signed-directions could cite it for the type, which would
   let the blade-square theorem drop its pin on the real classification; step 6 of the ladder note could say
   that type and size are available at Z[1/2] and that completion is needed only for Frobenius.
4. Imports NOT requested: MacWilliams' identity, Construction A, Gleason's theorem. Nothing filed uses them. If
   the primer's section on the bit is to state steps 5 and 6 of section 7 as Facts, they would be imports from
   MacWilliams and Sloane and from Conway and Sloane (both cited from memory here).
5. Title uses "atoms" for the idempotents of a maximal code (they are the stored atoms over an ordered field);
   the statement calls them "the idempotents of C". Rename if the stored word should be reserved.
6. Whether the primer should carry the caution of section 7, step 7 and of C4: the same finite Fourier transform
   appears three times, but the store derives nothing about theta functions or the recurrence from codes.
