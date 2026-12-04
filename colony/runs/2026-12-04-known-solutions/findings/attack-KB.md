# attack-KB (cluster K, cross-pollinating and adversarial): gauge fields beyond the free theory

Run 2026-12-04-known-solutions. Targets: op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation.
Assigned: attack KA; decide what of (K3) is then left; check the non-abelian order the store uses.
Kill condition K1 (from RUN.md): the stored loop results use more than the Ward identity gives.

## Orientation (direct lookups, before computing)
- (KF) synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields v4 keeps (K3) (Pauli-Villars
  fields as negative-norm states) and the interacting part of (K4): a nilpotent Krein-self-adjoint charge as a
  formal series, commuting with the scattering operator, and covariant propagators with ghost loops inside loops.
- The store ALREADY holds the import of the causal construction:
  synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products v2, clauses
  (iii) (Scharf, Grigore: Ward-preserving normalisation in electrodynamics), (iv) (Duetsch and Fredenhagen 1999:
  the interacting BRST charge of electrodynamics in the local algebras, positivity stable) and (v) (Hollands
  2008: Yang-Mills, nilpotent interacting charge). Its extraction note records the arXiv abstracts read on
  2 November. So RUN.md's KA item (3) is a PIN of that Fact, not a new import; and the sentence of
  op.qft-loops-and-renormalisation "or from an import of the causal construction of the interacting charge;
  neither is done" is out of date on its second half.
- Stored one-loop electrodynamics (synthesis.one-loop-qed-in-the-spacetime-algebra v5): clause (2) has NO
  internal photon; clause (4) proves the line identity S(k+h) - S(k) = -S(k+h) h S(k) and the
  Ward-Takahashi identity integrand by integrand, for whatever stands on the photon line; clause (2) records
  that the part of the polarisation proportional to the identity has radial integral L - D + D^2/(L + D) at
  squared cut-off L, zero only under the two regulator conditions.
- Earlier run (2026-12-04-top-problems, attack-KB item 4) sorted the dependants of (KF) by what they use and
  named the missing theorem: "the covariant propagator differs from the Coulomb-gauge one by terms along the
  momentum, which drop on conserved currents by the Ward identity". KA is assigned that theorem in this run.

## Routes
R1 (the problem's own; KA's side). Prove the Ward identity for the stored abelian loop results, so that the
   covariant propagator in those loops is a theorem. Delivers: the clause for closed loops and on-shell lines.
   Needs: a sum over insertion positions and an integration invariant under shifts of the loop momentum.
   Fails: where the quantity is off shell, where the integration is not shift invariant, on charged vector lines.
R2 (adversarial, chosen). Compute exactly what a change of the photon propagator by terms along the momentum
   (covariant family, and the Coulomb gauge of the stored photon) does to each one-loop object of the stored
   electrodynamics: self-energy, vertex, vacuum polarisation. Expected: the self-energy changes by
   S^{-1}X + X~S^{-1} (a dressing of the line, zero mass shift, nonzero change of Z_2), the on-shell vertex by
   the inverse dressing, the closed loop by a shift of the loop momentum. This says precisely which stored
   numbers are covered by the Ward identity (F_2, the mass shift, Z_1 = Z_2 as a relation, transversality under
   a shift-invariant scheme) and which are not statements about nature at all (Z_2, Sigma off shell).
R3 (another subject: the stored cut-off computations). Use the stored radial integral of one-loop
   electrodynamics clause (2) and the floor-regulator result as counter-models: with a sharp cut-off the
   longitudinal part of a closed loop is a surface term, not zero. Delivers: the scheme clause ((K3) or a
   substitute) cannot be detached from "the Ward identity makes the covariant clause a theorem".
R4 (own). Compare the premise's clause (K4), word by word, with what the stored import (iv), (v) reaches:
   in particular "the scattering operator commutes with the charge" against a construction made without the
   adiabatic limit. Delivers the exact residue of (K4) given the import. Literature check needed.
R5 (non-abelian order). Contract the cubic vertex of a charged vector line with a momentum: exact defect of the
   abelian telescoping. And read what the stored non-abelian results use (one-loop determinants in the
   background gauge: the count 4 - 2).

## Choice
R2 with R3 as its closed-loop clause, one derived entity; R4 and R5 as findings and as the attack on KA
(R5's defect as a clause only if short). Reason: R1 is KA's; the adversarial content is the exact boundary
of what the identity gives, and it is checkable in exact arithmetic in Cl(1,3).

## Kill conditions (registered before computing)
- KB-a (on my own entity). If, at rational momenta, the gauge part of the self-energy integrand is not exactly
  S^{-1}(p) S(p-k) c + c S(p-k) S^{-1}(p) - 2c, or the on-shell vertex change is not -(g X(p) + X~(p') g)
  integrand by integrand, the dressing statement is false and nothing is filed on it.
- KB-b. If the sharp cut-off surface term of the closed loop is zero, the claim that a scheme clause is needed
  is dead (expected not to fire: the stored radial integral is L^2/(L + D)).
- K1, per dependant (prediction written before checking): does NOT fire for one-loop electrodynamics (2) to
  (4), the two-loop vacuum polarisation, the charge-renormalisation sentence; FIRES (the abelian identity is
  not what they use) for the one-loop running coefficients, the quartic running, the slot-module gauge parts
  (one-loop determinants with ghosts on a background) and the Krein quartet of the induced coefficient
  (a zero-point sum, and a gauge-parameter-dependent number).
- Attack list for KA (to test when its file exists): (a) a new import duplicating clauses (iv), (v) of the
  stored Fact; (b) "S commutes with Q" taken from a construction that has no adiabatic limit; (c) the covariant
  clause called a theorem with no scheme hypothesis; (d) Z_2 or the off-shell self-energy treated as
  gauge independent; (e) scalar lines telescoped without the contact vertex; (f) an all-orders statement
  proved at one loop only.

## Continuation (resumed agent, Claude Opus 5.5, after the Fable 5.2 draft stopped at its usage limit)
State found: findings above (routes, choice, kill conditions); a draft check.py in
store/claims/synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops/ (no entity.md,
no proof). Traced it: every structural identity in it holds exactly (line identity, telescoping, covariant and
Coulomb lines related along k with the stated c, self-energy change = S^{-1}Y + Y~S^{-1} - 2c, on-shell vertex
change = -(gY(p) + Y~(p')g), closed-loop shift, exact derivative t(2t+4D)/(t+D)^2 = 2 d/dt[t^2/(t+D)], cubic
contraction); what failed were integer pins written before computing (e.g. the pinned scalar of S(q+k)kS(q) is
-13/132, not 2/11 - 2/23; the Coulomb spatial trace is sum_i D_C(e_i,e_i) = 2/Q(k) without the metric signs;
the derivative of the gauge part of Sigma along (0,0,1,0) between projectors is zero at the chosen momenta, along
p it is -36(p+m)). KB-a and KB-b did NOT fire.

### Re-choice (11:5x, before further computing)
Reading the store for "what of (K3) is left": (K3) (Pauli-Villars fields as negative-norm states) is used by
exactly these stored statements: one-loop electrodynamics clauses (2) to (5) (fermion PV on the loop for (2) and
(5), photon PV on the line for (3), (4); its proof already says clause (3) is finite), and through it the
self-energy and vertex parts of clause (iii) of the regulator-free result. The other KF users (Krein quartet in the
induced coefficient, the curvature-coupling comparison, Sakharov weights, slot-module gauge parts, running
coefficients, quartic running) use the free form or covariant propagators inside zero-point sums or determinants,
with cut-offs, not PV fields (grep of each entity). Clause (2) is already covered by the regulator-free vacuum
polarisation. So (K3) is detachable from the whole store iff the one-loop self-energy and vertex (3), (4) and the
unit-placement clause (5) can be had with no regulator field.

Route R6 (new, chosen as the primary entity): zero-momentum (BPHZ-type) subtraction of the one-loop self-energy
(Taylor order 1) and vertex (order 0) at the integrand level, in signature (1,3). Delivers: an exact
Ward-Takahashi pair with no regulator field; F_2(0) = alpha/(2 pi) as part of it; the subtraction terms lie in the
stored freedom span {1, p} and {gamma^mu}; clause (5) restated as a non-polynomial remainder no local term removes.
Needs: the imported Wick rotation (Fact synthesis.imported-one-loop-integrals-and-pauli-villars-regulators); the
covariant photon line inside the loop (clause (K4) of (KF), named as hypothesis). Fails: if the subtracted
integrands are not O(|l|^-5), or the zero-momentum subtraction is IR singular with a massless photon, or the
subtraction breaks the identity.
Kill conditions (registered before computing):
- KB-c: Taylor-subtracted pair violates Sigma_R(p+h) - Sigma_R(p) = -h.Lambda_R(p+h,p) exactly at integrand level.
- KB-d: some component of the subtracted integrands decays slower than |l|^-5 along a generic rational ray.
- KB-e: after symmetric integration the subtraction terms leave span{1, p} (self-energy) or span{gamma^mu} (vertex).
- KB-f: the zero-momentum integrands are worse than |l|^-2 at l -> 0 (IR divergence of the subtraction).
- KB-g: clause (5)'s remainder becomes polynomial in Q(q) without PV (then (5) needs (K3)).
The gauge-change draft (R2) is kept as a candidate second entity, decided after reading attack-KA.md at the
midpoint (it overlaps KA's task-1 choice R1 + R2).

## Results
### R6: filed entity synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field
Gates (lock 1): tp.lint 0 errors 0 warnings; tp.checkone 8/8 pass; tp.mutants all ok (three W413 fixed by
pinning exact fingerprints of the computed multivectors); check4.py exit 0 ("check result: pass").
Kill conditions KB-c to KB-g: none fired.
- (i) proved, exact: sigma_R(p+h) - sigma_R(p) = -h.lambda_R(p+h,p) at integrand level, any xi (checked xi = 1, 3,
  three momentum sets); subtracting sigma(0) alone is NOT a Ward pair (control).
- (ii) proved, exact (RF in s): the subtraction terms are the Taylor terms of order 0 and 1.
- (iii) computed + proved: subtracted integrands fall as t^-5 on four rays (unsubtracted t^-3, t^-4); zero-momentum
  terms t^-2 at l -> 0 (no IR problem with a massless photon). Radial primitives exact: u^2[(u+D)^-3 - (u+D0)^-3]
  -> ln(D0/D) (rational parts 3/2 - 3/2), u/(u+D)^3 -> 1/(2D), u[(u+D)^-2 - (u+D0)^-2] -> ln(D0/D).
  Found on the way: the self-energy term alone is LINEARLY divergent, so a separate shift of its loop momentum adds a
  finite surface term along p; hence the pair is defined at integrand level and no value of Sigma_R is stated.
- (iv) proved, exact: subtraction terms are 4m d(l) and (Q(l) - 2m^2) d'(l) gamma^mu after the symmetric rule: in
  span{1,p}, span{gamma^mu}, no I4 part; so the pair differs from any Ward-preserving pair only by delta m and
  Z_2 = Z_1 (stored freedom clause (iii)).
- (v) proved: F_2 untouched; F_2(0) = alpha/(2 pi) with no regulator (parameter integral 1, exact).
- (vi) proved: within the covariant family the on-shell vertex change is 2(A + Bm) gamma^mu: F_2 xi-independent.
- (vii) proved: unit inside the product: remainder 8m^2 f(Q(q)) a, f(s) = sum B_n s^n/(n m^2n), B_n = n!^2/(2n+1)!
  > 0: not a polynomial, so no extension is transverse: clause (5) of one-loop QED holds with no regulator.
- Remark (argued): the momentum-space pair is an Epstein-Glaser extension (central solution).
- Ledger: transport-absent. No import created (0 of 3). Prior art verified on the publisher page: Zimmermann 1969
  (reference Zimmermann1969 appended to store/references.yaml). Cited from memory: Bogoliubov-Parasiuk 1957,
  Hepp 1966, Schwinger 1948, Scharf's central solution, Peskin-Schroeder 6.3 (on-shell IR divergence of F_1, Z_2).

### What of (K3) is left (the assignment)
Nothing, in the store, once one-loop QED (3), (4), (5) are read with the new entity: (K3) (PV fields as negative-norm
states) had exactly two users, one-loop QED (2)-(5) and through it the self-energy/vertex parts of the regulator-free
result's clause (iii) (grep of all 25 entities naming the premise; the others use the free form, covariant lines or
cut-offs on zero-point sums). (2) was covered by the regulator-free vacuum polarisation; (3), (4), (5) now are.
Not covered: the on-shell normalisation of F_1 and Z_2 (IR divergent with a massless photon; needs a photon mass, a
positive-norm massive vector, not a negative-norm regulator). So (K3) can be retired by Leon's decision after a
maintainer restatement of one-loop QED. The covariant clause (Cov) of (K4) stays.

### K1 per dependant (the store's loop results against what the abelian Ward identity gives)
Computed in work/KB/gauge_change_draft/check_draft.py (the Fable 5.2 draft, pins repaired, 6/6 pass; not filed,
see "Overlap" below) and work/KB/ir_dressing.py.
- Does NOT fire: one-loop QED (2) (closed loop, no internal photon; transversality is a scheme property: the
  non-transverse radial integral is 2 d/dt[t^2/(t+D)], boundary value L^2/(L+D): grows like L with a sharp cut-off,
  tends to 2 under the first PV condition alone, to 0 under both, so a shift-invariant scheme is needed, which the
  extension result or dim reg supplies); (3) F_2 within the covariant family (new entity (vi)); (4) Z_1 = Z_2 (an
  integrand identity for ANY photon line: uses less than the Ward identity gives); the two-loop vacuum polarisation
  (closed loops, dim reg is shift invariant); the charge-renormalisation sentence (Z_3); the Euclidean pair (kernel
  identities, c_V = -c_2 only). None states Z_2 or the off-shell self-energy as physical (they change by the dressing
  S^{-1}Y + Y~S^{-1} - 2c).
- FIRES (predicted before computing, confirmed): the one-loop running coefficients, the quartic running and the
  slot-module gauge parts (non-abelian one-loop determinants with ghosts: contracting the cubic vertex with its
  momentum gives (Q(q) b.c - (q.b)(q.c)) - (Q(p) b.c - (p.b)(p.c)), which differs from the abelian telescoping by
  (p.b)(p.c) - (q.b)(q.c) = 150 at the sample, zero only on transverse legs: the ghost loop's job, which the abelian
  identity does not give); the Krein quartet of the induced coefficient (a zero-point sum, not an amplitude).

### The non-abelian order the store uses
One loop (background-gauge determinants: running coefficients, quartics, slot module, induced coefficient) and second
order at tree level (the ghost-quanta entity (iv), whose tree rules KA derived). The stored import reaching it is
clause (v) of synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products
(Hollands 2008). Checked on arXiv:0705.3340 (abstract, 4 December): PURE Yang-Mills, operators built from the field
strength; no fermions or scalars. So for the store's gauge algebra with chiral fermions and two doublets the import
does not reach (K4)'s interacting charge. Argued: at one loop the only obstruction to a nilpotent charge with chiral
matter is the gauge anomaly, which the store shows cancels per generation
(synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation):
an unexpected link; a matter-coupled existence theorem (cited from memory only: Barnich, Brandt and Henneaux on local
BRST cohomology; Hollands' later work) was not looked up, so nothing is imported.

### Attack on KA (read at midpoint and before filing; KA's work/KA/gauge/check.py and tree/check.py run read-only:
all pass)
- Overlap and credit: KA's work/KA/gauge/check.py has the docstring and structure of the Fable 5.2 KB draft that sat
  in store/claims/synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops/ until this
  agent moved it to work/KB/gauge_change_draft/ (to avoid a duplicate). If KA files it, its credit should name Claude
  Fable 5.2 (proposal and drafting, run 2026-12-04-known-solutions). KB does NOT file the gauge-change entity.
- (A1, computed, work/KB/ir_dressing.py) The on-shell dressing is infrared divergent: X(p) = int S(p - l)c(l) with
  c = (1 - xi)l/(2Q(l)^2) has integrand of order t^-4 at l = t u -> 0 when Q(p) = m^2 (t^-3 off shell), and the
  leading term (p+m)u/(-2p.u) (1-xi)/(2Q(u)^2) is even under u -> -u, so the angular average does not remove it:
  logarithmic IR divergence in four dimensions (the Coulomb c behaves the same way, c ~ k^-3). So the LSZ statement
  "the three-point function changes by a dressing of its legs and the normalised residue is unchanged" holds with an
  infrared photon mass (or for IR-safe combinations), not for a massless photon at the pole; KA's clause (v) must
  name the IR regulator. This is the standard IR divergence of the gauge-dependent part of on-shell Z_2.
- (A2) Closed loops: KA's check pins the dim-reg Fact for the shift; good. The statement must say the shift is
  allowed only in a shift-invariant scheme (sharp cut-off counter-model: surface term L^2/(L+D)); with PV, both weight
  conditions are needed (one condition leaves 2).
- (A3) Scope of "the covariant clause is a theorem": abelian only; the non-abelian vertex defect (above) is not
  removed by the abelian identity, so the clause must not be extended to the running coefficients or the slot
  module.
- (A4) "S commutes with Q" in (K4): clause (iv) of the extension Fact (Duetsch-Fredenhagen) is a construction WITHOUT
  the adiabatic limit (local algebras); an S-matrix commuting with the charge needs the adiabatic limit, which for a
  massless photon is IR problematic. If KA pins clause (iv) for (K4)'s S-matrix sentence, that is an overreach; the
  local-algebra statement is what is reached.
- (A5) WITHDRAWN in the fix round (bridge L7: KA (ii) holds for every xi on shell, (iii) checks xi = 3 and 1/2). Task 2 (tree rules): KA's born.py/tree check derive lambda = -1 from the stored density at xi = 1 (Feynman-type
  fixing). The stored ghost-quanta clause (iv) is stated in the covariant description; check that KA's result names
  the gauge parameter (the momentum-independent propagator form holds at xi = 1 only).
- Duplicates: none between KA and KB (KA: gauge change, tree rules; KB: zero-momentum subtraction and (K3)).

## Unexpected links
- The stored per-generation cancellation of the triangle anomaly is the one-loop obstruction to (K4)'s non-abelian
  interacting charge with chiral matter; the stored Yang-Mills import (Hollands) is pure Yang-Mills and does not
  cover matter (argued link; see above).
- The surface term L^2/(L+D) of the closed loop under a sharp cut-off is the same object as the stored floor
  regulator's failure to be covariant: the series' native cut-off is not shift invariant, so it cannot replace the
  scheme clause even for abelian closed loops.
- The infrared divergence of the on-shell dressing ties the abelian covariant-clause question to the soft-photon
  item of op.qft-loops-and-renormalisation (the full one-loop e+e- cross section with soft emission).

## Proposed text for the open-problem record
op.qft-loops-and-renormalisation, append to known: "(4 December 2026, second entry.) The one-loop self-energy and
vertex need no regulator field: subtracting the Taylor terms at zero external momentum at the level of the integrand
(first order for the self-energy, zeroth for the vertex) keeps the Ward-Takahashi identity exactly, the subtracted
integrands fall as the fifth inverse power of the loop momentum so the integrals converge with no regulator and no
cut-off, the subtraction terms lie in the stored freedom space (delta m, Z_2 = Z_1), F_2(0) = alpha/(2 pi) is
unchanged and does not depend on the covariant gauge parameter, and the placement of the unit outside the product on
massive lines holds without regulators (the remainder with the unit inside is not a polynomial)
(\claimref{synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field}, given the
covariant photon line inside the loop). With the regulator-free vacuum polarisation, no clause of one-loop
electrodynamics uses the Pauli-Villars clause (K3). Not covered: the on-shell normalisation of F_1 and Z_2, infrared
divergent with a massless photon (it needs a photon mass, a positive-norm massive vector, not a regulator field);
higher loops (overlapping divergences); the identification of the momentum-space pair with an extension of
distributions (argued)." In the first attack item replace "F_2(0) and the on-shell conditions with no regulator field,
before the Pauli-Villars clause could be retired" by "the on-shell normalisation of F_1 and Z_2 (infrared); F_2(0)
and the Ward pair with no regulator field are done (4 December 2026)". In the last sentence of known ("neither is
done") note that the causal construction is already imported (clauses (iii) to (v) of the extension Fact) and that
clause (v) is pure Yang-Mills.
op.qft-non-abelian-gauge-fields, append to known (amended in the fix round after the bridge report, L6/K8):
"(4 December 2026.) The stored import of the interacting Yang-Mills charge (clause (v) of the extension Fact,
Hollands 2008) is for pure Yang-Mills; the causal construction with Dirac fermions coupled by a vector current
(perturbative gauge invariance through the free charge and physical unitarity, as formal series, up to divergence
terms, the adiabatic limit not taken) is imported in
\claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills} (Hurth 1995);
for the series' scalar matter (the two doublets) and chiral couplings nothing is imported, and the one-loop obstruction
with chiral matter is the gauge anomaly, which cancels per generation (\claimref{synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation}).
Contracting the cubic vertex with its momentum leaves (p.b)(p.c) - (q.b)(q.c) beyond the abelian telescoping, so the
abelian Ward argument for covariant lines in loops does not extend to the stored non-abelian one-loop results."

## What would make the target premise a theorem (the maintainer's change, exactly)
(K3) is not made a theorem; it is made unnecessary. Exactly: (1) restate
synthesis.one-loop-qed-in-the-spacetime-algebra to version 6: in the formal text, "Regulate with imported Pauli-Villars
fields ..." applies to clause (2) only as a stated alternative, and clauses (3), (4), (5) cite
synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field (v), (i)+(iii), (vii)
as holding with no regulator field; pin it (no cycle: the new entity pins one-loop QED @5 for the numerator data, so
the restatement should cite it as a Remark or the maintainer moves the numerator data; to avoid a cycle the
restatement can be a note, not a pin); (2) restate the regulator-free result's clause (iii) self-energy/vertex parts
to say existence at one loop is shown in momentum space by the new entity; (3) Leon's premise decision: remove (K3)
from synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (version 5), keeping (Cov) and the
interacting charge; refutation condition (b) loses "or on the regulator weights". (Cov), the covariant line inside
loops, stays: for abelian results it is KA's gauge-change question (with the IR caveat A1); for non-abelian results
it needs the Slavnov-Taylor identities with matter, not stored and not imported.

## Decisions for Leon
1. Accept synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field (proved,
   transport-absent, no imports; hypothesis (Cov) named, no assumes edge). Recommendation: accept.
2. Retire clause (K3) (Pauli-Villars negative-norm regulators) from the Krein-form premise after the maintainer
   restates one-loop QED (3)-(5). Recommendation: retire; nothing else in the store uses it.
3. Whether hypothesis (Cov) of the new entity carries an assumes edge to the premise (none declared, per RUN.md).
   Recommendation: yes, to keep the premise's list of users complete.
4. Credit: KA's gauge-change work (work/KA/gauge/check.py) continues the Fable 5.2 KB draft; if filed, credit Claude
   Fable 5.2 for proposal and drafting. Recommendation: credit both models.
5. Non-abelian interacting charge with matter: the stored Hollands import is pure Yang-Mills (checked); KA's Hurth
   import covers Dirac fermions with a vector current (bridge L6). Open: scalar matter and chiral couplings.
6. Imports created by KB: none.
