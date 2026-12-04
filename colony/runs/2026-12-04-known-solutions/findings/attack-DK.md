# attack-DK: deriving the tree-level content of the Hurth import in GA

Run 2026-12-04-known-solutions. Target: synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
(Hurth 1995) v1, imported by KA for op.qft-non-abelian-gauge-fields. Question (Leon): can the imported Fact be derived in
GA instead of imported? The all-orders theorem cannot be derived in one run; find the clauses and orders the store uses and
derive those.

## Orientation (direct lookups)
- No stored entity pins the Hurth Fact (grep of store/: only its own folder). Its intended use (KA's note, bridges L6, KB):
  the interacting part of (K4) of synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields v4 (existence of a
  nilpotent self-adjoint charge, S commuting with it, physical space its cohomology, covariant propagators and ghost loops
  inside loops).
- Non-abelian order the store uses (KB, confirmed by reading the entities):
  (a) second order at tree level: synthesis.ghost-quanta-are-unnecessary-...-at-second-order v1 clause (iv) (scalar line,
      two gauge quanta, Hypothesis (T); KA's synthesis.tree-tensor-of-a-scalar-line-... derives (T));
  (b) one loop: the background-gauge determinants (running coefficients, quartic running, slot module gauge parts,
      Krein quartet of the induced coefficient), which use ghost loops and the covariant propagator inside loops.
- Free charge: synthesis.free-krein-form-and-ghost-pair-...-photon-energy v1 (v), (vi): Q_B = dGamma(Q_1) nilpotent,
  Krein-self-adjoint, ker Q_B positive semi-definite with radical im Q_B, any finite set of null momenta and colours.
- Rank condition: synthesis.positive-physical-space-is-a-rank-condition-... v1 (iii): positivity of H^0 of any formal
  nilpotent self-adjoint deformation of the free charge. In Hurth's construction the charge is the free charge itself
  (all higher Q_j zero), so (iii) applies with the constant family and adds nothing beyond free-Krein (v): positivity is
  free; what Hurth adds is [Q, T_n] = divergence, i.e. S(g) maps the free physical space into itself up to divergences.
- Field-level BRST: synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent v3 (pure gauge s,
  gauge fixing; no fermions).

## Clauses of the Fact and what the store uses
- (i) free charge: already proved in store (free-Krein (iv)-(vi)); only the field-level normalisation link is a restatement.
- (ii) at n = 1 (first-order gauge invariance [Q, T_1] = divergence): not stored. Derivable.
- (ii) at n = 2, tree part (the local term fixing the quartic coupling, Jacobi): not stored for pure gauge or Dirac
  matter; stored only for a scalar line under (T) (ghost-quanta (iv), closure form). Derivable.
- (ii) at n = 2 loop part and n >= 3: distribution splitting, normalisation of loop graphs. Not derivable here; stays imported.
- (iii) physical unitarity: at the lowest order of the two-gauge-quantum sector (norm of the closed tree vector equals the
  transverse sum) derivable; all orders stays imported.

## Routes
R1 (the Fact's own, operator level). Prove [Q_B, :W:] = :s_0 W: for Wick monomials from Q_B = dGamma(Q_1) (derivation
   property), then verify s_0 T_1 = div modulo free field equations in the jet algebra by plane-wave evaluation (exact,
   null rational momenta, GA vectors); second order tree as the BRST closure of the two-quantum tree vectors in the Krein
   Fock space (ghost-quanta (iii) form). Delivers n = 1 and n = 2 tree. Needs: explicit T_1/1^mu; plane-wave injectivity
   argument. Fails at loops.
R2 (from another subject: classical BRST invariance). Expand the stored field-level s-invariance of L_YM + s Psi in g:
   order g gives s_0 L_1 + s_1 L_0 = 0, and s_1 L_0 is a free-field-equation term plus a divergence, so s_0 L_1 = div on
   shell (Duetsch-Boas style, cited from memory). Delivers n = 1 for pure gauge from a stored result; no fermions in the
   stored s; does not give n = 2 local terms directly.
R3 (own: amplitude closure). Treat the tree-level second-order condition as Q_B-closure of S^(2)|in> in the free Krein
   Fock space: Dirac line emitting two gauge quanta (projector sandwich (p'+m) Gamma (p+m) in Cl(1,3), no spinor
   components, no unit), and the four-gauge-quantum tree (exchange + contact, Ward identity on transverse legs). Forces
   lambda = -1, no Dirac seagull, quartic coefficient and Jacobi. Norm identity = physical unitarity at lowest order.

Choice: R1 for n = 1 (with R2 as a cross-check in the proof text), R3 for n = 2 tree. Reasons: R1 is the Fact's own
statement and keeps the switching function (divergence terms explicit); R3 is the store's established closure form
(ghost-quanta (iii), (iv)), so the new results plug into existing entities.

## Kill conditions (pre-registered before computing)
- DK1 (first order): if with the store's s (field-level entity, g = 0 part, B = -div A on shell at xi = 1) and the standard
  cubic couplings no current T^mu makes s_0 T_1 - div T vanish on shell at exact instances, the conventions or the claim
  fail; report.
- DK2 (Dirac, second order): if no lambda closes the antisymmetric part with ghost components, or the ghost-corrected
  Krein norm differs from the transverse sum at an exact instance, the import's tree content is not reproduced.
- DK3 (four gauge quanta): if the Ward identity on transverse legs fails at the standard quartic coefficient with a Lie
  algebra (su(2) or su(2)+u(1)), or holds for a non-Jacobi bracket, convention error or claim false.
- DK0 (scope): whatever is derived is tree level (n = 1 and n = 2 tree). The one-loop results' use (ghost loops and
  covariant lines inside loops, renormalised) is not reached; the import stays for that. Expected to fire; reported.


## What was established (filed)
Entity: synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level v1,
status proved, transport-absent, open_problem op.qft-non-abelian-gauge-fields. Pins: field-level BRST @3, free-Krein @1,
ghost-quanta @1, rank-condition @1. Hurth Fact, Krein premise and KA's scalar tree-tensor entity in lineage only.
- (i) First order, PROVED both directions (symbol form). L1 = -f((A^b.grad)A^a).A^c + f(grad cb^a.A^b)c^c + j_a.A^a,
  s0 the g = 0 part of the stored s with B = -div A (xi = 1). s0 L1 = div T_{1/1} mod free field equations iff f is
  totally antisymmetric and the mass matrix commutes with the generators; T_{1/1} = f c^c A^a.(grad^A^b)
  - 1/2 f (grad cb^a) c^b c^c + j_a c^a. Jacobi NOT needed at first order (checked with a non-Lie 5-generator bracket).
  Necessity via zero-total-momentum (collinear null) configurations: residual (n.u1)(n.u2)[ab(f123+f213) - (a+b)^2
  (f312+f321)]; fermion residual (m - m')(p'+m')(p+m), scalar part (m+m')^2/2 at K = 0.
- (ii) Second order tree, Dirac line, PROVED (matrix-element form, closure for the free charge per ghost-quanta (iii)):
  symmetric part closed iff no contact term (nu = 0); antisymmetric part closed iff lambda = -1, with ghost components
  Pi(k2)/q^2, Pi(k1)/q^2 (current contracted with the antighost momentum); norm = transverse sum, per real functional.
  Dirac handled through the projector form Pi(X) = (p'+m)X(p+m) in Cl(1,3): no spinor components, no unit.
- (iii) Positivity at that order, PROVED/COMPUTED: two-quantum ghost-number-zero space signature (11,7), rank of the
  free charge 7 = q, physical space (4,0) by the rank rule; closed Dirac vector in ker Q_B, norm = class norm.
- (iv) Second order tree, four gauge quanta, PROVED: with e1 = k1 and k_j.e_j = 0 the amplitude is
  (c_s - c_t + c_u) R(2,3,4) + (mu - 1) Contact; so the condition forces the Jacobi identity and mu = 1.
- ARGUED (not proved here): the forced values (lambda = -1, no Dirac seagull, mu = 1) are what the tree rules of the
  stored density give (standard Feynman rules, cited from memory; scalar case derived by KA); the operator form
  [Q, T_1] = I_4 div T_{1/1} from the symbol form (Wick-calculus step of the source); the ghost-loop reading of the
  norm identity as the two-gauge-quantum cut at order g^4.
- Nilpotency: in Hurth's construction the charge is the free charge at every order, so nilpotency is the stored free
  one; the rank-condition (iii) applies to the constant family and adds nothing. Stated in the Reading.

Kill conditions: DK1, DK2, DK3 did not fire. DK0 (scope) fired as expected: loops not reached.

Gates (lock /tmp/gate-1.lock): tp.lint 0 errors 0 warnings (8 checks pass, all under 3 s); tp.checkone all 8 pass;
tp.mutants no W413 (after pinning the residual total of the generic tensor); colony/check4.py 0 errors, 0 other
findings, check result pass (exit 0).

## What remains imported (the Hurth Fact stays, for)
n = 2 beyond tree level and every n >= 3 (inductive step, distribution splitting, Sec. 6 of the source),
normalisability, physical unitarity to all orders, the Wick/operator transfer at n = 1, and therefore every one-loop
use: the stored non-abelian one-loop results (running coefficients, quartic running, slot-module gauge parts, Krein
quartet of the induced coefficient) use ghost loops and covariant lines inside loops, which this entity does not reach.
Also outside both: scalar matter (the two doublets), chiral couplings (anomaly), gravitational backgrounds, the
adiabatic limit.

## Unexpected links
- First order needs only total antisymmetry of f; the Jacobi identity enters at second order, through the four-gauge-
  quantum channel. So the store's field-level result (iii) (Jacobi needed for s^2 = 0 classically) and this result
  place the Jacobi identity at the same order g^2: classical nilpotency of s at order g^2 and the operator condition at
  n = 2 are one constraint read two ways (argued).
- The scalar line (ghost-quanta (iv), KA's tree tensor) needs a contact term {X_a,X_b}(u.w); the Dirac line is closed
  only without one. Same lambda = -1 for both: the self-coupling is matter-independent, as the second-order condition
  says it must be.
- The overcount 2 phi(alpha)^2 of the all-polarisation sum is the per-channel form of the "four polarisations less two
  ghost quanta" count of the stored one-loop gauge coefficient (argued link, not proved).

## Proposed text for the open-problem record (op.qft-non-abelian-gauge-fields, append to known)
"(4 December 2026.) The content of the imported causal Yang-Mills theorem (Hurth 1995) at first order and at second
order on tree level is proved in the store's variables for Yang-Mills with Dirac fermions
(synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level): the free
BRST variation of the first-order coupling is a divergence on free solutions exactly when the structure constants are
totally antisymmetric and the fermion masses commute with the generators; at second order the free charge closes the
tree vectors exactly with the Yang-Mills self-coupling, no Dirac contact term, the Yang-Mills quartic term and the
Jacobi identity, and the closed Dirac vector has the transverse norm in a positive physical space (rank 7 = negative
index 7). Loops (second order beyond tree, all higher orders) remain imported; the stored one-loop non-abelian results
still rest on the import or on clause (K4) of the Krein-form premise."

## What would make the target premise a theorem (the maintainer's change, exactly)
Nothing in this filing makes (K4)'s interacting part a theorem: that needs the loop orders. The maintainer's change
for the tree level is: in the Hurth Fact's extraction note (or a version-2 restatement), add after clause (ii) "its
content at n = 1 and at n = 2 on tree level is proved in
synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level"; and in the
Krein-form premise's "What it does not give", replace "a tree-level computation in one channel shows the ghost pair to
be needed ..." with a sentence citing both the scalar channel (ghost-quanta (iv)) and the Dirac and four-quantum
channels of the new entity. No status change.

## Decisions for Leon
1. Accept the derived entity (proved, transport-absent). No new imports, no assumes edges, no postulates created.
2. Whether the Hurth Fact's clause (ii) should cite the new entity for n = 1 and n = 2 tree (above).
3. Whether the operator transfer at n = 1 (Wick calculus for the free charge) is worth a stored lemma; it is argued
   in the Reading, not proved.
4. Literature cited from memory, not looked up: Duetsch, Hurth, Krahe, Scharf (1993-94); Aste and Scharf (1999);
   Scharf (2001, book). Prior art only, not premises.
5. Credit: Leon Butler (direction), Claude Opus 5.5 (proof and drafting).

## Fixes (referee RD, section 3: SOUND WITH FIXES; all applied in place)
1. Formal (ii): representation hypothesis [X_a, X_b] = f_abc X_c stated (exchange colour factor f_abc X_c written as
   the commutator); one-liner mirrors it ("self-coupling -1 (with [X_a, X_b] = f_abc X_c)").
2. Formal (iv): "Jacobi and, for f != 0, mu = 1", with the note that C_s - C_t + C_u = 0 at e1 = k1 and R is not a
   combination of the contact structures. Proof (iv): referee's converse added (colours (a,b,a,b); f = 0 leaves mu
   free). Check: rank [R, C_s, C_t, C_u] = 3 and [C_s, C_t, C_u] = 2 over the 27 triples; the non-Lie bracket fails at
   mu = 1, 2, 1/3 at all 24 colour assignments with nonzero Jacobi combination.
3. Proof (iii): referee's rank argument added (rank 7 at every k1.k2 != 0: V(x)k2 + k1(x)V of dimension 7, the one
   relation carries no ghost part).
4. Lay: scope sentences replaced (first step and the loop-free part of the second; positivity only for the
   pair-to-two-carriers channel; loop part of step two and later steps imported).
5. Technical: "(at first order in the form of the classical density; the passage to the operator identity of the
   source is argued)" added.
6. Proof "Symbols": injectivity sentence deleted.
runcheck (lock 1): all 8 check functions pass. check4: pending (orchestrator).
