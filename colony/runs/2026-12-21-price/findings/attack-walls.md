# Attack "walls" (angle A, constructive), run 2026-12-21-price, target T1

Model: Claude Opus 5.5. Status: routes and kill conditions registered BEFORE any computation (this section);
results below are appended after.

## Orientation (direct lookups)

- op.wall-class-invariant: k(Sigma) is the least number of rungs (hyperbolic planes) of a completion on the
  physical side of a tame corank-one degeneration (M, G) with compact wall Sigma and dying line L
  (synthesis.wall-rung-count-is-height-of-dying-line-class v3). Stored bounds, every side:
  ht(x) <= k <= e(L), x = w1(L), e(L) the least k with L a subbundle of the trivial R^k.
  Definite side (q = 0): k = e(L) exactly (synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial v3,
  clause 1). Few positive directions: s(L) <= k <= max(s, p, floor(dim/2)+1)
  (synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line v1).
  Lens family values: L(4,1) 2 (indef) / 3 (def); L^5(4) 4 (p<=4) / 5 (def); L^7(4) 4 (p<=4) / 6 (def, given
  Stolz). Projective RP^n with tautological line: n+1 on every side.
- The store has NO notion of independent walls, product of walls, or tensor product of dying lines
  (find_text: no "boxtimes", "axial", "Hurwitz-Radon", "tensor power" in the walls subject). A product of two
  tame degenerations (M1 x M2, G1 + G2) degenerates on Sigma1 x M2 union M1 x Sigma2, corank two on
  Sigma1 x Sigma2: not a tame corank-one wall. So the stored objects do not supply "product of walls".

Smallest definition needed (stated plainly): the *product of wall data* (Sigma1, L1) x (Sigma2, L2) :=
(Sigma1 x Sigma2, L1 boxtimes L2), with w1 = x1 + x2 (external tensor product of the dying lines). Every
statement below is a statement about tame walls whose cross-section and dying line are such a product
(existence on a definite side: argued below, not filed), and, unconditionally, about the bundle invariants
e, ht that the stored theorems tie to k.

## Routes (three or more)

R1 (problem's own; "independent" = disjoint walls). k(Sigma1 disjoint Sigma2) = max(k1, k2): a k-rung
completion plus one hyperbolic plane is a (k+1)-rung completion. Delivers: subadditive, never superadditive,
trivially. Fails: says nothing; max is not a price in the source's sense.

R2 (from the outside source, Strassen-type; "independent" = external tensor product of dying lines).
Price = rung count read through e (definite sides) and ht (every side). Tools: nonsingular bilinear maps
(Cauchy product of coefficient vectors) for e(L1 x L2) <= e1 + e2 - 1; restriction to a slice for
monotonicity; for tensor powers, the paravector product in Cl(0, e-1) acting on a minimal left ideal:
Phi(u^1, ..., u^N) = a(u^1) ... a(u^N) f with a(u) = u_0 + sum u_i f_i, a~(u) a(u) = Q(u) (Euclidean),
which embeds L^{boxtimes N} in a trivial bundle of rank d(e) = dim of a minimal left ideal of Cl(0, e-1),
whatever N. Lower bound by mod-2 height of x_1 + ... + x_N. Delivers: (a) subadditivity, (b) monotonicity,
(c) the regularised count. Needs: the stored clauses k = e (definite), ht <= k <= e (every side).
Fails if: the paravector product is not injective, or d(e) is not what is claimed, or the height formula
is wrong (computed below).

R3 (own; stable). Read the price as s(L) = 1 + gd(-(L - 1)) in KO and use
L1 x L2 - 1 = l1 + l2 + l1 l2. Delivers k on few-positive sides of products. Fails: geometric dimension of
stable classes over products is not computable from stored inputs in seconds, and the stored formula
k = s needs dim < 2s, which doubling the dimension breaks. Not chosen.

R4 (own; pullback, question (b)). e, s, ht are monotone under pullback of the dying line along any map of
bases; k is monotone where it equals e (definite sides) or s. Trivial; folded into R2.

## Choice

R2 (with R1 and R4 recorded as trivial remarks). Reason: it is the only route that can answer (a), (b), (c)
with exact, checkable constructions in GA, and the Clifford-module bound is native to the series' algebra.

## Kill conditions (registered before computing; RUN.md K1, K2 kept, sharpened, not weakened)

- K1 (RUN): a stored or computed example where k (or, on definite sides, e) of the product is neither
  <= k1 + k2 nor >= k1 + k2.
- K2 (RUN): the regularised count lim k(W^N)/N equals k on every stored example.
- KW1: for some e in 2..9 the exact computation finds a~(u) a(u) != Q(u) for a paravector of Cl(0, e-1),
  or the minimal left ideal of the chosen idempotent does not have dimension 2^{phi(e-1)}
  (phi(j) = #{1 <= i <= j : i = 0,1,2,4 mod 8}); then the uniform bound on tensor powers is dead.
- KW2: the exact mod-2 height of x_1 + ... + x_N in Z2[x_1..x_N]/(x_i^h) differs, for some h <= 9 and
  N <= 5, from 2^{ceil(log2 h)} when N >= ceil(log2 h); then the lower bound is dead.
- KW3: the Cauchy product fails to be nonsingular on some exact rational example (it cannot, being
  polynomial multiplication, but it is checked).

## Results (after computation; scripts work/walls/explore.py, work/walls/check.py, all exact, < 1 s)

KW1 did not fire: in Cl(0, m), m = 1..9, conj(a) a = Q(u) for paravectors (computed on exact samples; proved
from anticommuting generators of square -1); the greedy idempotent gives left ideals of dimension
2, 4, 4, 8, 8, 8, 8, 16, 32 (trace formula 2^m <f>_0, confirmed by exact rank for m <= 5).
KW2 did not fire: the mod-2 height of x_1 + ... + x_N in Z2[x]/(x_i^h) is 2^ceil(log2 h) for N >= ceil(log2 h),
h <= 9, N <= 5 (computed; proved by Frobenius and Lucas, given Kunneth).
KW3 did not fire (Cauchy product nonsingular, top-coefficient argument).

Established (proposal synthesis.tensor-powers-of-a-dying-line-need-boundedly-many-rungs, check4 exit 0 with no
findings, validate_draft ok apart from the E610 ORCID warning):
1. (proved) Paravector product a(u^1)...a(u^N) phi in Cl(0, e-1) embeds L1 x ... x LN (external tensor product)
   in a trivial bundle of rank d(e), whatever N: e(L^{xN}) <= d(e(L)), d = 2,4,4,8,8,8,8,16,32 for e = 2..10.
2. (proved) Two factors: max(e1,e2) <= e(L1 x L2) <= min(e1+e2-1, d(max e)) < e1+e2; e, s, ht do not increase
   under pull-back along any map of bases (question (b): yes, for every reading of k through e, s, ht).
   Definite sides: max(k1,k2) <= k(product) <= k1+k2-1. Strictly subadditive, never superadditive.
3. (proved) Every side: k(Sigma^N) <= d(e(L)), so lim k(W^N)/N = 0 for every wall datum. Definite sides:
   k(Sigma^N) nondecreasing and bounded, so it stabilises at k_inf in [e(L), d(e(L))].
4. (proved given (K), Kunneth mod 2, from memory, not stored) RP^n, n <= 8, N >= ceil(log2(n+1)):
   k = 2^ceil(log2(n+1)) on EVERY side (2,4,4,8,8,8,8,16), against k(RP^n) = n+1. RP^9: 16 <= k <= 32.
5. (proved) L(4,1)^N definite sides: 3 <= k <= 4 (explicit GA map z -> conj(z) f2 z, odd under J = f1 . ,
   then a paravector product in Cl(0,2)); L^5(4)^N definite: 5 <= k <= 8.

Kill conditions:
- K1 did NOT fire. No stored or computed example of a product that is neither sub- nor superadditive.
  Superadditivity fails strictly (RP^1 x RP^1: 2 < 4; L(4,1) x L(4,1) definite: <= 4 < 6); subadditivity holds
  on definite sides always and on every side for the projective family. Undecided (not a K1 instance): mixed
  sides where k_t < e_t, e.g. L(4,1) indefinite (k = 2, e = 3) times L^7(4) with p <= 4 (k = 4, e <= 6):
  product bounded only by 8 against 6. Also: comparing sides of factors with a side of the product needs a
  convention the store does not have.
- K2 did NOT fire as worded, but its intent holds more strongly: the normalised regularisation lim k(W^N)/N
  is identically 0 (bounded rung counts), so it adds nothing. The unnormalised stable count k_inf is not equal
  to k (RP^2: 3 -> 4; RP^4: 5 -> 8; RP^8: 9 -> 16) and on projective walls n <= 8 it is simpler (the next power
  of two). On the lens family it is not determined: L(4,1) 3 or 4; K-theory is blind there (2(1 - xi) = 0
  for the product line too, computed by hand: 1 - xi1 xi2 = a1 + a2 - a1 a2 with 2 a_i = 0).

Labels: transport-convenient as a rung count (it prices completions); the bundle theory and Clifford-module
bound are transport-absent. Prior art: in all likelihood classical (nonsingular bilinear maps, axial maps,
Hopf-Stiefel, Hurwitz-Radon, Atiyah-Bott-Shapiro), from memory, not looked up; not claimed as new outside
the series. The outside source supplied only the question (subadditive price, regularisation); nothing used.

Argued, not filed: a tame wall with definite side exists for every wall datum (Sigma closed, L any line):
in M = Sigma x R, L embeds in T*M|Sigma (rank dim Sigma + 1 > dim Sigma gives a nowhere-zero section of
Hom(L, T*M|Sigma)), and G_t = h + t (l x l) with h positive on a complement is tame with radical L.
Not checked against sheaf.tameness clause by clause.

## Unexpected links
- The uniform bound is the Clifford periodicity table: the rung price of a tensor power is the dimension of a
  spinor module of Cl(0, e-1). Rungs (Cl(k,k) = matrices of size 2^k) and the bound (a module of Cl(0, e-1))
  are both Clifford-module sizes, which is why log2 of the stable count is an integer on projective walls.
- T4 (dyadic) works with powers of two per rung; the stable count here is a power of two on projective walls.
  No shared statement found.

## Decisions for Leon
1. Hypothesis (K), the mod-2 Kunneth formula for products of finite cell complexes, is used (clause 4 only) as a
   flagged hypothesis, cited from memory. Import it as a Fact, derive it in the stored cell model, or leave it
   as a hypothesis? Recommendation: import as one Fact (it is textbook; clause 4 is the only user).
2. The "product of wall data" is a new notion, defined in the statement; the store has no product of tame
   walls. Whether to make it an object (obj.*) is a maintainer decision.
