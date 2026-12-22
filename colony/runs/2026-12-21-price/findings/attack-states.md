# Attack T2 "States as prices" (attacker: states, angle A constructive; Claude Opus 5.5)

Status: routes and kill conditions registered BEFORE any computation; results below added after. FINAL.

## Orientation (direct lookups, done)
- op.positivity-of-values: open; (P) assumed; additivity of weights on projectors is linear for two modes
  over Q (synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear) and every size from four
  (synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four), so on 2 and 3 modes
  "additive over orthogonal sectors" already means "restriction of a linear functional"; with sign and
  normalisation, a state of (P).
- Premise (Q) v5 (singularity.q-joint-quasi-freeness-s-wave): its premise content is the WEIGHT clause only (the
  counted array is the self-dual array, weights kappa(k + 1/2)). The STATE clause (gauge-invariant quasi-free,
  product of marginals over window modes of disjoint windows) is marked derived, given (H_E) and the window reading
  (synthesis.split-of-q-under-the-edge-premise-and-the-window-reading (i)).
- Split: synthesis.mode-split-of-the-clifford-algebra-and-its-klein-twist-to-the-tensor-product (ii): with
  Gamma_A the parity of the modes of A, twisted generators y Gamma_A commute with Cl(A) and give an ordinary tensor
  product; this is tower.commuting-copies on the planes.
- Stored already: synthesis.local-weights-give-the-chsh-bound-and-do-not-fix-positivity-of-values (iv): on two
  modes the one blade K = e1 f2 = -f1 . f2 p1 (a product of two anti-self-adjoint elements of the two copies) is
  invisible to products of local observables (failure of local tomography over the reals). Relevant to the real
  case below; not to be refiled.

## The product rule, stated (the split I mean)
k modes, generators e_j, f_j of Cl(k,k) (Q(e_j) = 1, Q(f_j) = -1), p_j = f_j e_j, dagger fixing e_j and negating
f_j. Rung copies in the order 1, ..., k (the Klein twist of the stored mode split, iterated):
C_1 = alg{e_1, f_1}, C_j = alg{e_j G_j, f_j G_j}, G_j = p_1 p_2 ... p_{j-1}. Each C_j is closed under dagger,
isomorphic to Cl(1,1); the C_j commute and multiplication C_1 x ... x C_k -> Cl(k,k) is an algebra isomorphism.
Variants of the rule, for a linear normalised omega:
- (M) omega(x_1 ... x_k) = prod omega(x_j) for all x_j in C_j;
- (M_sa) the same for self-adjoint x_j only (observables);
- (M_rec) the same for self-adjoint idempotents x_j only (records), together with additivity over orthogonal
  projectors of the whole algebra (the stored additive-weights hypothesis).
Scalars: Q (real algebra, dagger = transpose in the Fock matrix picture) and Q + Q I_4 (the store's unit for
mode and Fock spaces by U1; dagger negates I_4).

## Routes
R1 (the problem's own). Solve the product rule exactly on 2 and 3 modes: parametrise states by their values on
  blades, impose (M), (M_sa), (M_rec); determine the surviving set, its positivity range, whether the survivors
  are quasi-free, gauge-invariant, even; compare with the state clause of (Q). Delivers the exact classification
  asked. Needs only linear algebra over Q and GA.py. Fails if the survivors are just the product states (K3).
R2 (from the outside source: Strassen's spectral points). Their axioms: F additive on direct sums,
  multiplicative on tensor products, normalised, and MONOTONE under restriction (local linear maps). Translate:
  F on projectors of the rung algebras, additive on orthogonal sums, multiplicative across rungs, and invariant
  (or monotone) under the unitary (orthogonal) conjugations of the algebra. Expected: only the normalised trace
  (rank) survives, the semiring of projectors up to equivalence being N, whose spectrum is one point. Delivers a
  sharp reason the "price" reading is empty here; fails as a constructive route by design.
R3 (own: split-independence). Ask the product rule in every rung split reached by the stored freedom: rational
  rotations of the modes (null pairs v'_j = sum A_ij v_i with A orthogonal, which keep the adjoint), per-rung Witt
  boosts v -> t v, w -> w/t, particle-hole v <-> w, and the order of the rungs (the twist). Determine the states
  product in all of them. Delivers K4 exactly and what premise would fix the split.
R4 (weaker rule on even elements only). Factorisation of occupation statistics only; argued to be far weaker
  (constrains only the diagonal of the number sectors); kept as a remark.

Choice: R1 as the main computation, with R3 for K4 and R2 as a short proved remark. Reason: R1 answers the
question asked exactly on the sizes asked; R3 is needed for K4; R2 costs little and tests the outside idea in its
own terms.

## Kill conditions (registered before computing; sharpened, not weakened)
K3 (orchestrator's, sharpened): over the store's scalars for Fock modules (Q + Q I_4), if the states satisfying
  (M_rec) with additivity on 2 and on 3 modes are exactly the product states omega_1 x ... x omega_k, K3 FIRES.
  Over Q alone, if anything beyond product states survives I record exactly what (expected: the blade K family,
  i.e. failure of local tomography, already stored) and do NOT count it as a rescue unless it contains a state that
  is not product in any rung split (a genuinely entangled survivor).
K4 (orchestrator's, sharpened): if some state satisfies (M) in the stored split and fails it after one rational
  rotation of the modes that keeps the adjoint, K4 FIRES; then I name the stored premise that fixes the split
  (expected: the window reading, which already yields the product form).
Further pre-registered kill for (Q): if the survivors are product states, the rule gives nothing for the weight
  clause of (Q) (a statement about real Killing weights, not about states) and only re-reads the state clause's
  product form, which is already derived; then T2 gives nothing for (Q).

## Results (computed 21 December; scripts in work/states/, each under one second, all checks PASS)
Scripts: work/states/s1_classify.py (17 checks), s2_k4_price.py (9 checks), s3_pair.py (2 checks); shared
helpers common.py. Exact Fractions and lib/GA.py throughout.

Verdict for T2: DEAD for (Q) and for op.positivity-of-values. K3 FIRES (on the store's scalars). K4 FIRES.

1. The rule (proved; transport-absent). On the stored mode split with the Klein twist (rung copies
   C_j = alg{e_j G_j, f_j G_j}, G_j = p_1...p_{j-1}; tower.commuting-copies / mode-split clause (ii)), (M) for all
   x_j in C_j holds iff omega = omega_1 x ... x omega_k (values on the product basis; one line). Computed for
   k = 2, 3: copies are Cl(1,1), dagger-closed, commuting, P_j = p_j, product basis of rank 4^k.
2. Additivity adds nothing beyond linearity (proved from stored results): by the stored additive-weights theorems
   (two modes; every size from four) additivity on orthogonal projectors on 2 or 3 modes is linearity; the
   self-adjoint idempotents of each copy (1, (1+E_j)/2, (1+p_j)/2, and over Q+QI_4 also (1+I_4F_j)/2) span its
   self-adjoint part, so the rule on records (M_rec) equals the rule on local observables (M_sa).
3. Over Q + Q I_4 (the store's unit for mode and Fock spaces, U1; also the scalars of the split of (Q)):
   I_4 F_j is self-adjoint of square 1 and F_1 F_2 = -(I_4F_1)(I_4F_2) (computed). Self-adjoint local elements span
   each copy over Q + Q I_4, so M_sa = M: the survivors are EXACTLY the product states omega_1 x ... x omega_k,
   for every k (proved). K3 fires. With evenness (univalence), the survivors are the products of
   1/2(1 + r_j p_j): the gauge-invariant quasi-free states with diagonal two-point function (the quasi-free
   reading is standard, argued). Every occupation r_j in [-1, 1] survives: the rule fixes no weight.
4. Over Q alone (real Fock module, dagger = transpose): survivors = product state + eta, eta supported on
   products with an even number >= 2 of the anti-self-adjoint factors F_j (computed: fibre dimension 1 at k = 2,
   9 at k = 3; in general 2^(k-1)(2^k + 1) - 3^k, proved by counting). At k = 2 the one extra value is
   omega(F_1F_2) = -omega(e_1 f_2), the blade K already stored in
   synthesis.local-weights-give-the-chsh-bound-and-do-not-fix-positivity-of-values (iv) (failure of local
   tomography over the reals; not new). The survivor is a state iff c^2 <= (1 - x1^2 - z1^2)(1 - x2^2 - z2^2)
   (computed at 40 rational points incl. boundaries; general proof not written); pure marginals force c = 0;
   even survivors at k = 2 obey Wick at four points (quasi-free, not product in the stored split). At k = 3 a
   survivor that is NOT quasi-free exists: 1/8(1 + F_1F_2P_3) is an even state obeying M_sa, all two-point values
   0, value 1 on a four-generator element (computed). Per the pre-registration this is not a rescue: it is the
   real-scalar artifact, and it disappears on the store's scalars.
5. The pure pair state c|00> + s|11> of mode-split clause (v) (thermofield-double form) obeys the rule iff cs = 0,
   even over Q (computed at (3/5,4/5), (5/13,12/13)): omega(P_1P_2) = 1 against r^2 = 49/625. So thermal pairs and
   purifications are excluded; the Gibbs PRODUCT state of the state clause is allowed.
6. No sign (computed): a product with marginal x_1 = 2 is linear, normalised, obeys the rule and fails (P). The
   rule reduces (P) to (P) on each rung (proved: products of states are states, mode-split (v) for even ones), and
   one rung is exactly where the stored additive-weights theorem fails (the parity weight on rays of Q^2). So it
   gives nothing toward deriving (P).
7. K4 (computed). (a) Rotating the null pairs by the rational orthogonal matrix (3/5, -4/5; 4/5, 3/5), which keeps
   the adjoint (stored adapted-split freedom), the even product 1/4(1 + r1p1)(1 + r2p2) obeys the rule in the
   rotated split iff r1 = r2 (36 rational pairs); the obstruction is omega(E'_1E'_2) = -omega(F'_1F'_2) =
   ab(r1 - r2), a product of observables. So the stored thermal state (occupations differ with the weights) is a
   product in its own split only. (b) The order of the rungs (which twist) matters for states that are not even:
   the product with x_j = z_j = 1/2 in order (1,2) fails in order (2,1); for even states the orders agree.
   (c) Per-rung Witt boosts and particle-hole map each rung's Cl(1,1) onto itself and keep p_j, so (M) depends only
   on the decomposition into hyperbolic planes (and their order, off the even states). The stored premise that
   fixes the planes is the window reading (synthesis.premise-window-reading-of-the-atom-ladders, (W1): window
   modes of disjoint windows), under which the product form is ALREADY a theorem
   (synthesis.split-of-q-under-the-edge-premise-and-the-window-reading (i)).
8. R2, the price reading (proved, computed k = 2, 3). Strassen's spectral points need invariance (monotonicity)
   under local maps. A functional invariant under conjugation by every local blade of every rung vanishes on
   every non-scalar blade: the only invariant state is the scalar part <x>_0 (tracial, infinite temperature),
   which is multiplicative; unnormalised (F(1_rung) = 2) it is the rank. The semiring of projectors up to
   equivalence is N, whose spectrum is one point. The outside notion is empty here, for the reason that makes
   tensors rich and matrices poor (prior art: Strassen; cited from memory).

What it gives for (Q): nothing for the weight clause (premise content since v4; a statement about real Killing
weights, untouched by any rule on states: every r_j survives). For the state clause: in the window split the rule
is the product form, already derived; it does not supply the split (K4). What it gives for
op.positivity-of-values: nothing (no sign; reduces (P) to one rung; the real fibre is the stored blade K).

Ledger: everything above transport-absent (standard fermionic linear algebra in GA dress).
Proposal: none filed (RUN.md: a dead idea goes in findings). The real-scalar fibre count and the k = 3 non-quasi-free
survivor are established but add little beyond the stored local-tomography clause.

## Sibling cross-check
attack-adversary.md A2(b) expects the rotated two-mode product to stay a product (<a1'* a2'> = 0). Computation 7(a)
says otherwise when n1 != n2: omega(E'_1E'_2) = ab(r1 - r2) != 0. Their objection's own kill fires. A2(a) agrees
with item 8 (theirs on equivalence classes, mine on local blade conjugation); not duplicated in a proposal.

## Unexpected links
- The real-scalar fibre of the product rule is exactly the stored blade K family (local-weights result (iv)); the
  unit I_4 of U1 is what closes it. That is a second, independent reason the unit choice U1 matters for states.

## Decisions for Leon
- None required. Optional: whether to store items 3, 4 and 7 as one synthesis note ("the product rule over rungs is
  the product form; it depends on the planes; it fixes no weight and no sign"). Recommendation: a remark only, not
  a claim; it is transport-absent and the store's (Q) split already contains the positive half.
