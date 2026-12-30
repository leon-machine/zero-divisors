# Referee RW: walls and degenerations

Blind: findings/, work/ and the Targets section of RUN.md were not read. All pins are at the current store version.
The four stored gate logs show 0 errors; the three derived checks pass when rerun (8, 7 and 5 functions).
Own computation: `verify/RW/own.py` (exact, no store code; ends ALL OK). Perturbed copies: `verify/RW/*/check.py`, seven, all caught.
Past cones: the only postulates are four foundation premises (continuum completion, minimal non-commutativity,
superposition over the integers, the bit). None is used in a proof step here.

| entity | verdict |
|---|---|
| position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace | SOUND WITH FIXES (labels only) |
| rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form | SOUND WITH FIXES (theorem right; its reading of the invariant is misleading) |
| two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension | OVERSTATED in clause (5), technical, lay and one-liner; clauses (1) to (4) SOUND |
| imported-euler-class-of-oriented-vector-bundles | SOUND WITH FIXES (one hypothesis to name) |

## 1. Rung count on L(4,1) x S^2

**Are both walls tame (sheaf.tameness v2)? Yes.** Counting function t, frame (sigma, xi) global on M, Gram entries polynomial in t,
det = t for both, so the determinant criterion gives (T2) and (T3); t = 0 is a smooth closed hypersurface. M is connected, both
sides are nonempty, signatures (4,2) | (3,3). The frame xi_i = dX_i with X = e^t z is global on S^2 x R. The G^B block is -z on S,
symmetric, of square one, signature (2,2), smooth in z.

**Is the ring data identical in the sense of the success clause? Yes, literally.** The clause lists: the integral cohomology ring with x;
where x^2 = 0 a class a with 2a = beta x, up to 2-torsion; the physical side's signature. Both walls have the same manifold, the same
line and the same signature. H^2 = Z_4 + Z, beta x = (2,0), and the set of a is the same for both. The wall form does differ
(N(Gbar), and with it P(Gbar)), and the clause does not count that. The clause says "or a pair of walls with isomorphic
data and different k", so the exit is met as written.

**Is k = 3 on wall B a proved lower bound? Yes, given the imported Fact, (G) and (K).** Under the store's definition (h restricts to G
along the wall, standard outside the collar, rungs in a trivial bundle):
- Necessity clause (1) at k = 2 gives nu + L + N = nu + R^2 with N a line. Determinants give N = L.
- The right side has a nowhere-zero section, so e(nu + L + L) = 0; an isomorphism can change e only by a sign.
- e(nu) = +-h (one full turn), e(L + L) = +-2y. The class lies in H^4 with constant integer coefficients: nu and L + L are oriented,
  so no twisted coefficients enter. The Kunneth formula (Hatcher 3.15, opened through a fetch summary) needs CW complexes and H^k(Y)
  finitely generated free for the second factor only. Y = S^2 qualifies, so the torsion of L(4,1) does no harm.
- One rung is excluded by x != 0.

**Own recomputation of the obstruction.** Cochain complex of L(4,1) x S^2 with a different cell structure of the sphere (2 + 2 + 2 cells),
Smith normal forms: H^0..H^5 = Z, 0, Z + Z_4, Z, Z_4, Z. The class is not a coboundary; twice it is. For a plane bundle of Euler
number c in place of nu the class is zero exactly for c even (c = -3..4). Dual check: the class is dual to twice the core circle,
the element of order two of H_1 = Z_4.

**Upper bounds.** Wall B, k = 3: rank 5 in 12, V_5(R^12) has pi_i = 0 for i <= 6, and d = 5. Wall A, k = 2: rank 4 in 10,
pi_i = 0 for i <= 5, and d = 5. Both suffice for a homotopy of sections over a 5-complex. No conflict with the stored stable bound
(s(L) = 2, p = 4, so 2 <= k <= 4).

**Defect: the class IS a function of a stable class of N(Gbar).** For N oriented, e(L + L) = beta x, and
e(N) u beta x = +-beta(rho(e(N)) u x) = +-beta(w_q(N) u x).
So clause (2)'s obstruction is the integral Bockstein of w_q(N(Gbar)) x, a function of the top Stiefel-Whitney class and x.
Verified at cochain level in own.py. On these walls the deciding datum is w_2(N(Gbar)) = h mod 2 against 0. It is true that no
stable class separates the two rank-four bundles nu + L + L and nu + R^2. But "the obstruction on the second wall is not a stable class", and
"for instance its Euler class 0 against +-h", hide that a mod-2 stable class of N(Gbar) already tells the walls apart and
determines the obstruction.

Fixes:
1. Clause (2), add: "For N(Gbar) orientable this class is, up to sign, the integral Bockstein of w_q(N(Gbar)) u x, since
   e(L + L) = beta x and w_q is the reduction of e; so it depends on N(Gbar) only through w_q." (beta x = e(L + L) needs one line of
   proof; on L(4,1) it is stored.)
2. Clause (5), replace "The obstruction on the second wall is not a stable class: the two bundles ..." by "The two bundles that two rungs
   compare there, ..., become isomorphic when one trivial line is added, so no stable class separates them; the obstruction is
   nevertheless determined by x and the stable class w_2(N(Gbar)), which is h mod 2 on wall B and 0 on wall A." Same change in the
   last sentence of the proof of (5).
3. Technical: "its reduction modulo two vanishes always" is false in general (the reduction is w_q(N) x^2). Write "vanishes whenever
   x^2 = 0". Also "is the unstable class that decides": write "that decides on this pair"; clause (2) is necessary only.
4. Clause (5) "it is that bundle ... that has to be recorded" and the note "what has to be added to the data is the isomorphism class of
   that eigenbundle": sufficiency is not proved. Add "whether the ring data together with N(Gbar) determine k is not shown".
5. One-liner: "(proved given the imported Euler class, the imported Stiefel connectivity and the stated cellular background)" omits (K).
   Add "and the Kunneth formula", or cite the direct cellular computation, which makes (K) unnecessary.
6. "The only difference is how the time-like directions are arranged" (lay): the positive eigenbundle changes with it. Write "The
   difference is in how the directions of the two kinds are arranged along the wall".

Perturbations: Euler number 2 in place of 1; changed negative frame of wall A; sign of the wall B block. All fail as they should.
Ledger: transport-absent for the bundle theory is right.

## 2. Two-sided against one-sided count

**Is k_2 <= k_1 trivial by definition? No, but it is short.** A one-sided completion stops at the wall. The two-sided one must continue
to G + K on the far side, K a form on the rungs alone. That needs the maximal negative subbundle of h on the wall to be moved to
N(Gbar) + L + N_K with N_K inside the rung summand. The three homotopies do this. I rechecked the injectivity of pr on W, the ranks,
the signature (p-1,q+1) + (k+1,k-1), and the use of (F). Correct. The two-sided definition imposes no condition along the wall, so
restricting h to the physical half does not give the converse, and clause (2) names what is missing.

**Clauses (2) to (4): correct.** (3): p + k - 1 >= d iff k >= q, and rank 2k >= d + 1 for (S1). (4): k = 1; k = 2 (the complement of
a line in R^4 is three copies of it); 2k > d forces k >= min(p,q); p = 1 (P(Gbar) = 0); q = 0. d <= 5 follows.

**Stored walls recomputed from the isomorphism alone.** Twisted cylinder and torus: x != 0, so k_2 >= 2 = k_1. RP^n: heights 2..7 for
n = 1..6, so k_2 >= n + 1 = k_1. L(4,1) definite: k_2 = 2 would make L + L trivial, but e = 2y != 0 in Z_4, so k_2 = 3 = k_1.
All agree with (4).

**Clause (5) is false as written.** "Every stored wall whose one-sided count is determined falls under (4)" fails for the stored result
synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs, clause (4): k = 4 on every side for (RP^3)^N, N >= 2.
Explicit tame wall: Sigma = (RP^3)^3, d = 9, T*M trivial of rank 10. The dying line is spanned in the first four coframe directions by
the quaternion product u1 u2 u3. The cometric is t on it, +1 on its complement in those four, -1 on the other six. Type (4,6),
determinant t, single valued (checked). Then k_1 = 4 (height 4, L inside R^4), while p >= 2, q >= 1 and 3 <= 4 <= 9/2: no case of (4)
applies. The two counts still agree there, but by the height bound and not by (4). The check's list of 25 walls leaves this family out, so it cannot see the gap; it also tests the cases with k_1 where (4) speaks of k_2.

Fixes:
1. Add to clause (4): "Also k_2 = k_1 whenever k_1 equals the least k for which a bundle N of rank k - 1 with
   N(Gbar) + L + N = N(Gbar) + R^k exists, in particular whenever k_1 = ht(x): the two-sided count satisfies that isomorphism too."
   This is one line, from clause (1) and the cited clause (3).
2. Clause (5): replace "Every stored wall whose one-sided count is determined falls under (4) ..." by "The following stored walls fall
   under (4) ...: [list]. The powers (RP^n)^N of the stored product result, on sides with p >= 2, q >= 1 and in dimension
   nN >= 2k, do not fall under the four cases; there the counts agree because k_1 = ht(x)."
3. One-liner, technical and lay ("every stored wall with a determined count", "every wall for which the collection has an exact count"):
   keep only with fix 1 in place, and say "by one of the five cases". Otherwise write "on the lens, torus, cylinder and
   projective walls listed". The extraction note has the same sentence.
4. Pin the product result, or name it, and add the (RP^3)^3 wall to the check.

Perturbations: sign of the constant c; first open lens wall moved to n = 3. Both fail as they should.

## 3. Position vector by codimension

Every clause checked. No mathematical error found.
- Frame from one more generator: recomputed on my own Kronecker-product modules for m = 4 (R^8) and m = 6, 7, 8 (R^16). R E = g R and
  R^T R = 1 hold. Conventions agree with the stored codimension-three result (symmetric generators of square one; m = 3 gives the stored turn).
- m = 5 trace, own route: P_+ = quaternions, gamma(u) = left multiplication by a unit quaternion, alternating product of L_i L_j L_k has
  trace of size 24 on R^4. So w = 24 * 2 pi^2 = 48 pi^2, twice the usual SU(2) normalisation 24 pi^2 because the trace is real. Agrees with (9a).
- Trace invariant: additive and zero on constants, yes. "Closed" is not claimed and not needed (top degree). The variation formula and its
  three signs are right for n odd.
- Homotopy invariance IS proved for merely continuous homotopies (8b): smoothing, then straight segments between nearby smooth maps. The
  stored completion theorem supplies continuous frames, so this is what is needed.
- Stokes is used as an unstored standard result, and that is said in (8) and in the proof.
- "Infinite order" is proved, not only "nonzero": the invariant of kS is k times a nonzero number.
- "Stably trivial iff trace zero" is proved both ways ((9b); (5c) with (2)).
- Remainder m = 2, 3 mod 8, m >= 10: stated at every level.

Fixes:
1. Ledger. Nothing here is new mathematics (Bott; Atiyah, Bott and Shapiro; the odd Chern character), and no step uses transport. Write
   "transport-absent in its proof and its mathematics; transport-convenient only in its use (the family is the position vector at its zero
   divisor)", the form the stored completion theorem uses.
2. Lay: "This result settles it for all dimensions but one family" reads as a new result. Add "The answer is classical; what is new here
   is a proof inside the collection."
3. "governs" in the Reading: add "in the cases decided", as clause (11) does.

Perturbations: g E replaced by E g; sign of the top power for m = 3 mod 4. Both fail as they should.

## 4. Import: Euler class

Source opened: Milnor and Stasheff, scan at webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf. Direct download was refused by the
network settings, so it was read through a fetch summary of the text layer, not page by page. Confirmed: definition after Theorem 9.1; 9.2 with
the trivial-bundle corollary for n > 0; 9.3; 9.5; 9.6 (orientation by concatenation; sign for the cartesian product); 9.7; Theorem 12.5
(oriented n-plane bundle over a CW complex, coefficients identified with Z by the orientation). Numbers and scope match.

Fixes:
1. "over a space B": the summary reports a standing paracompactness assumption in the source. Write "over a paracompact space B".
   Harmless for the use here (compact walls).
2. (vi), last sentence, on what background (G) calls its Euler class, is the store's remark and not the source's. Move it out of the
   imported statement or mark it as a remark.

## 5. Open problems

**op.wall-class-invariant.** Second exit (a pair with isomorphic data and different k): MET as written, on a wall of dimension five, given the
imported Fact and the stated backgrounds. It follows that the first exit (k as a function of those data on every side) is impossible as posed. What it does
not touch: definite sides (N(Gbar) = 0) and sides with p = 1, where the class is zero; walls of dimension four; and whether k is
a function of the ring data together with N(Gbar). The record should be restated with that datum rather than read as exhausted.

**op.eigenbundle-class-of-degenerations.** Not met in full.
- Class in every codimension: met except the nonvanishing for m = 2, 3 mod 8, m >= 10. Codimension five and all m = 1 mod 4 are closed.
- Clock: derived in the cases decided, open in the same remainder.
- Class relative to the whole base: untouched.
- Two-sided count equal to the one-sided count, or shown to differ: partly met (always k_2 <= k_1; equality for d <= 5 and the listed cases;
  undecided from d = 6).

## 6. Overlap
No contradictions among the four. The rung-count entity cites the two-sided notion consistently (k_2 = 3 = k_1 on wall B, d = 5). The only
conflict with the store is clause (5) of the two-sided entity, above.

# Second pass

Still blind to findings/ and work/. All four folders re-read; checks rerun: 8, 7 and 6 functions pass; the final gate logs show 0 errors.

| entity | verdict |
|---|---|
| two-sided-rung-count | SOUND WITH FIXES (no longer overstated; one false range at n = 1, one wrong dimension) |
| rung-count-depends-on-the-negative-eigenbundle | SOUND |
| position-vector-eigenbundle-class | SOUND |
| imported-euler-class | SOUND |

## Two-sided count
- Fifth case: true, and the proof is complete. With kappa the least k allowed by the isomorphism, kappa <= k_2 (cited clause (3)) and
  k_2 <= k_1 (clause (1)); ht(x) <= kappa, so k_1 = ht(x) forces equality.
- Clause (5), first list: true. Reading the cases at k_1 is now justified (each stored lower bound uses the isomorphism only; on
  definite sides kappa = e(L) = k_1).
- Sixth check: passes. It builds the (RP^3)^3 wall and agrees with my own construction in own.py. Two perturbations are caught: the
  third factor dropped from the line; one negative direction removed.
- The phrase "every stored wall" is gone at every level. k_2 <= k_1 is now said not to be definitional.

Two errors in the restated text. The first was in the wording I proposed in the first pass.
1. n = 1 is false. (RP^1)^N is a torus with k_1 = 2, so for N >= 4 it satisfies nN >= 2k and still falls under the first case (k_2 <= 2).
   Formal (5): replace "The powers $(\R P^{n})^{N}$ of the stored product result" by "The powers $(\R P^{n})^{N}$, $2 \leq n \leq 8$, $N \geq 2$, of
   the stored product result". Proof of (5): replace "On sides with $p \geq 2$, $q \geq 1$ and $nN \geq 2k_{1}$" by "For $n \geq 2$, on sides with
   $p \geq 2$, $q \geq 1$ and $nN \geq 2k_{1}$".
2. "From dimension nine" is wrong: (RP^2)^4 has k_1 = 4 and d = 8 = 2k_1, so 2k > d fails already in dimension eight. Technical: replace "the stored
   powers of projective spaces, from dimension nine on sides" by "the stored powers of $\R P^{n}$, $n \geq 2$, in dimension $nN \geq 2k_{1}$ (eight
   at the least) on sides". Extraction note: replace "in dimension nine and more" by "for n >= 2 in dimension nN >= 2k, eight at the least". (I did not
   examine whether a tame wall on (RP^2)^4 with such a side exists; the stored result is conditional on that too.)
3. Label: the count on the powers rests on the imported mod-2 Kunneth formula. The proof says so, formal (5) does not. After "clause (4))" add
   ", given its imported K\"unneth formula".

## Rung count on L(4,1) x S^2
- All six fixes applied at every level.
- The Bockstein label is right: in general it rests on e(L + L) = beta x and c u beta x = +-beta(rho(c) u x), said to be cited from memory;
  on the pair it is computed. Both identities are standard and true.
- The new pin (coboundary 4 of the integral lift, half of it 2 mod 4, equal to the product class) agrees with own.py section B, which uses
  another cell structure of the sphere. w_2 = h mod 2 on wall B and 0 on wall A is right.
- "Whether the ring data together with N(Gbar) determine k is not shown" is present in formal, technical, one-liner and note.
- The S^4 candidates are labelled undecided and are not a premise.

## Position vector
Ledger as asked. "In the cases decided" and "The answer is classical" are in. Stokes is named as unstored standard calculus in (8), (9b), the
one-liner and the proof, and the scope given ((9b) for m >= 5) is right; m = 1 does not need it. Optional: the Reading says Atiyah, Bott and
Shapiro are "cited from memory", while the ledger says their Theorem (11.5) was read on a copy; make the two agree.

## Import
"Paracompact" is in the formal statement and the one-liner; the sentence on background (G) is now a remark marked as the store's.
Nothing exceeds the source as I could read it (through a fetch summary, as before).

## The success clause
The second exit of op.wall-class-invariant is MET as written: two tame walls on L(4,1) x S^2 (dimension five) with identical ring data and side, and
counts 2 and 3. It rests on the imported Euler class and Stiefel connectivity, the stated cellular background (G), and the Kunneth
formula (replaceable by the direct cellular computation); it does not rest on the Bockstein reading.
