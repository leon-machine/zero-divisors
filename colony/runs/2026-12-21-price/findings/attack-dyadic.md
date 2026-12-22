# Attack "dyadic" (angle A, constructive), target T4: rungs as denominator bits

Run 2026-12-21-price. Attacker: Claude Opus 5.5. Status: DONE. Verdict: first part ALREADY STORED (K6 fired); second question DEAD (K8 fired); K7 fires only on the choice of Witt basis over Z[1/2]. No proposal filed.
(Sections up to "Kill conditions" were written before any computation; "Results" after.)

## K6 decision (made from the stored entities, before computing)

Read in full: one-relation.two-presentations@5 with note.one-relation.two-presentations-differ-over-the-integers;
synthesis.signed-directions-and-the-integer-clifford-algebra@2; synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring (codes entity);
synthesis.exchange-of-set-and-clear-is-inner-and-fixed-by-no-integer-state@1; synthesis.premise-superposition-over-the-integers;
tower.fock-module-one-qubit-per-rung@6; tower.witt-index-quantum-capacity@5.

Decision: K6 FIRES on the first part. "The vacuum projector of k rungs has 2-adic valuation exactly -k in the
order spanned by the orthogonal blades" is immediately implied by three stored clauses:
1. Codes entity, clause (i): the idempotents Pi_chi of a totally singular code of dimension m "each has exactly
   2^m nonzero coefficients, all equal to +-2^{-m}; so for m >= 1 none lies in Cl_Z(p,q)".
2. Codes entity, clause (vii): "In the split signature (l,l) with pairs e_k, f_k the index sets of the mode
   parities f_k e_k span such a code" (totally singular of dimension n/2 = l, hence maximal by (iii), p-q = 0).
3. Exchange entity: h_a = 1 - 2 n_a = e_a f_a with n_a = v_a w_a, so 1 - n_a = w_a v_a = (1/2)(1 + e_a f_a), and
   p_off = prod_a (1 - n_a) is the vacuum projector (annihilated on the left by every w_a); clause (vi) adds
   tau(n_a) = 1/2 and that tau is integer-valued on the blade span and not on the monomial span.
So p_off = prod_a (1/2)(1 + e_a f_a) is an idempotent Pi_chi of the mode-parity code, m = k, and clause (i)
gives all 2^k coefficients equal to +-2^{-k}: valuation exactly -k. The remark on the integers
(two presentations) is the case k = 1 (index 4, idempotents need 1/2). Restating this would not be new.
Also implied: clause (vi) gives the idempotents of a maximal code, and every idempotent with r = 1, scalar
part 2^{-m}; with m read from the table of clause (iii) (m depends on n and p - q mod 8, so one rung, n -> n+2
with p - q fixed, raises m by exactly one in every row). Over Q a primitive idempotent of Cl(k,k) ~ Mat_{2^k}(Q)
has rank one, so its scalar part is 2^{-k} (trace form, signed-directions (viii)) and its valuation is at most -k.

What remains (second question): a second size and a product rule under the Witt rescaling (boost), and K7.

## Routes considered (before computing)
R1 (the problem's own): valuation of the vacuum projector and minimal idempotents from code idempotents.
   Delivers the -k statement. Needs only codes (i), (vii). Fails as a new result: already stored (K6).
R2 (from the outside source's two sizes, a 2-adic one and a Euclidean one): take the Euclidean norm of blade
   coefficients, ||x||^2 = <x x^dagger>_0 with e_S^dagger = e_S^{-1} (blades orthonormal), as the second size.
   Test (a) behaviour over rungs (commuting copies, disjoint blade supports), (b) behaviour under the Witt
   rescaling v -> lambda v, w -> w/lambda (lambda = 2^j), (c) whether the pair (|.|_2, ||.||) obeys a product
   rule beyond the product formula for the rational scalar 2^j. Fails if the only rule is that trivial one.
R3 (own): the invariance class of the valuation. Conjugation by a unit u with u, u^{-1} in the blade order
   localised at 2 keeps the valuation of a code idempotent at -m (scalar part is conjugation invariant);
   non-integral changes of Witt basis (unipotent 1 + t w_1 w_2 with v_2(t) < 0, or a boost by 2^j acting on an
   idempotent it does not fix) lower it. This decides K7.

Chosen: R2 and R3 together as one small exact computation (k = 1, 2, 3), since R1 is closed by K6.

## Kill conditions (pre-registered, before computing)
K6 (orchestrator): fired on the first part, clauses above.
K7 (orchestrator, sharpened): the valuation is not additive over rungs, OR it depends on the choice of code
   or Witt basis. Sharpened reading: compute (a) additivity of v_2 over rungs for p_off; (b) whether v_2 of a
   primitive idempotent is the same for every maximal code; (c) whether it is the same for every Witt basis
   over Z[1/2]. If (c) fails the valuation is a property of a chosen integral structure, not of the rung count.
K8 (mine, for R2): the second question is dead if, under the Witt rescaling, the vacuum projector is fixed
   (so any size is trivially invariant) and on idempotents the boost moves, no relation of the form
   f(|E|_2, ||E||) = const holds on the computed family beyond the product formula |2^j|_2 |2^j|_inf = 1.

## Results (after computation)
Script: work/dyadic/dyadic.py (GA.py, Fractions, about one second; 36 checks, all PASS).

1. Vacuum projector (COMPUTED k = 1, 2, 3; PROVED for all k by the stored clauses above, so not new):
   w_a v_a = (1/2)(1 + e_a f_a); p_off = prod_a w_a v_a is the mode-parity code idempotent; 2^k coefficients,
   all +-2^{-k}; v_2(p_off) = -k; Euclidean coefficient norm N(p_off) = sum of squared coefficients
   = <p_off>_0 = 2^{-k}. So |p_off|_2 * N(p_off) = 2^k * 2^{-k} = 1: the "pair of sizes" is just the product
   formula for the rational number 2^{-k}, and N = 2^{-m} for every code idempotent is again clause (i)
   (2^m coefficients of square 4^{-m}). Transport-absent.
2. K7, additivity over rungs: does NOT fire. For elements supported on blades of disjoint rungs the
   coefficients of the product are products of coefficients on distinct blades, so v_2 is additive and N
   multiplicative (PROVED, one line; COMPUTED for p_off).
   K7, choice of code: does NOT fire. Every maximal code of Cl(k,k) has dimension k (codes (iii)) and all its
   idempotents have valuation exactly -k (codes (i)). Stored.
   K7, choice of Witt basis: FIRES over Z[1/2]. In Cl(2,2) the unipotent U = 1 + t w_0 w_1 (U^{-1} = 1 - t w_0 w_1)
   carries the rung Witt basis to another Witt basis of vectors; the new vacuum projector U p_off U^{-1}
   (idempotent, annihilated by the new w's, scalar part 1/4) has v_2 = -2 for t = 1, 3, 1/3 and v_2 = -3, -4, -5
   for t = 1/2, 1/4, 3/8 (COMPUTED): v_2 = -k + min(0, v_2(t)) on these cases. Rational rotations with odd
   denominators (3/5, 5/13) keep v_2 = -2 and N = 1/4 (COMPUTED). So "-v_2 of the vacuum projector = number of
   rungs" holds only relative to an integral structure. The invariant forms are:
   (a) the scalar part: <E>_0 = 2^{-k} for every primitive idempotent over Q (stored, codes (vi) with rank one);
   (b) (ARGUED, short proof, not filed) on the integer CAR order Lambda_W(k), the integer span of ordered
       monomials in the v_a, w_a: each one-rung monomial 1, v, w, vw, wv lies in (1/2)Cl_Z(1,1) (the stored
       remark's 2 Lambda_W in Lambda_O), so Lambda_W(k) lies in 2^{-k} Cl_Z(k,k); hence every primitive
       idempotent E of Lambda_W(k) has v_2(E) >= -k, and v_2(E) <= v_2(<E>_0) = -k: exactly -k, independent of
       the Witt basis within that order (t = 1, 3 above are instances). Over Q, -k is the maximum of v_2 over
       primitive idempotents and there is no minimum. This is a two-step corollary of two stored clauses,
       so by the same standard as K6 it is recorded here and not filed.
3. Second size and product rule under the Witt rescaling (boost): DEAD (K8 fired).
   (i) The rescaling v -> lambda v, w -> w/lambda fixes every w_a v_a, so it fixes p_off exactly (COMPUTED
       j = 0..4, PROVED in one line): any size whatever is invariant, the product rule is vacuous.
   (ii) On an idempotent it moves, E = (1/2)(1 + e), boosted by lambda = 2^j: v_2(E_j) = -1, -3, -4, -5, -6 and
       N(E_j) = 1/2, 25/32, 289/128, 4225/512, 66049/2048 for j = 0..4 (COMPUTED); in closed form
       N(E_j) = (lambda + 1/lambda)^2 / 8 and 2^{-v_2(E_j)} = 4 lambda for j >= 1. The quantity 2^{-v_2} N is
       1, 25/4, 289/8, 4225/16, 66049/32: no product rule. Both sizes grow with lambda only because lambda is a
       power of 2; for lambda = 3 the 2-adic size is unchanged. The only exact relation is the product formula
       |2^j|_2 |2^j|_inf = 1 for the rescaling factor itself, which is about the scalar, not the algebra.
   Transport-absent: nothing here uses a rule of transport; the Witt rescaling is the stored boost
   (one-relation third-constant lemma) but the arithmetic is that of Q.

## Proposal
None. The established exact content is stored (codes (i), (iii), (vi), (vii); exchange (iii), (vi); the
two-presentations remark), and the new parts are either a two-line corollary (2(b)) or negative (3).

## Unexpected links
- The two orders of the stored remark (blade order Lambda_O, CAR order Lambda_W) are exactly what decides
  K7: the valuation -k is a property of the CAR order's idempotents measured in the blade order (the
  one-rung inclusion 2 Lambda_W in Lambda_O, taken k times).
- Overlaps the adversary's test A1 (same unipotent and boost tests, run independently); the outcomes should agree.

## Decisions for Leon
- Whether the CAR-order corollary 2(b) ("every primitive idempotent of the integer CAR order of k rungs has
  blade valuation exactly -k; over Q it can be anything at most -k") is worth a sentence added to the
  two-presentations remark or the codes entity's scope paragraph. My recommendation: at most a sentence in
  that remark; it is not a separate result.
