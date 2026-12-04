# attack-KA (cluster K, constructive): the Krein-form premise (KF)

Status of this file: written before computing (routes, choice, kill conditions); updated as work proceeds.

## Orientation (direct lookups)

Target: synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields@3 (postulate; clauses K1 Gupta-Bleuler
form, K2 ghost twist, K3 Pauli-Villars, K4 nilpotent self-adjoint charge with positive cohomology).

Already stored, so NOT to be redone:
- synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts@4: no nonzero self-adjoint
  nilpotent on a positive space; the free charge Q = L^dagger b + d^* L at a null k is nilpotent and Krein-self-adjoint;
  cohomology positive to three quanta; one-particle cohomology k-perp/k is the stored photon mode space (as vector spaces).
- synthesis.quartet-homotopy-...-positive-at-every-number-of-quanta@4: contracting homotopy, positivity at every number
  of quanta, any number of colours, finite sets of null momenta; massive vectors in the Feynman-'t Hooft gauge.
- synthesis.clifford-conjugation-is-the-twistor-adjoint-...@3 (iv): momentum-independent Lorentz-invariant forms on
  polarisations are multiples of the metric, none definite.
- synthesis.imported-brst-kugo-ojima-strocchi-and-gribov@1 (iii): Strocchi's theorem is ALREADY an imported Fact. No new
  import of Strocchi is needed.
- synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent: classical field-level s^2 = 0.

So nilpotency, self-adjointness and free positivity (abelian and free non-abelian, every number of quanta) are in the
store, each as "proved, assumes (KF)". What is missing is anything that says WHY the form of (K1), (K2) and not another:
the op record says "the content left is that the unphysical modes are quantised with the indefinite form". The
constructive question is therefore: which standard inputs force (K1) and (K2), and what of (K4) is left for the
interacting charge.

## Routes

R1 (the problem's own: forcing). Show that the free one-particle Krein structure is forced, up to isomorphism, by
  (C) Lorentz covariance of the one-particle form W_k of the potential on the null cone,
  (G) gauge directions exact for an odd, nilpotent, Krein-self-adjoint differential on a minimal ghost extension,
  (E) agreement, on the gauge-invariant modes f = k eps, with the energy form of the stored Maxwell modes.
  Steps: stabiliser invariants of a null k are span{g, k(x)k} (exact linear algebra); positivity + covariance kills
  the field strength (per-momentum Strocchi, proved, the distributional theorem staying the imported Fact); the k(x)k
  part is removed by a covariant shear that commutes with the charge; the energy identity -1/2 f a f = -Q(eps)(k.a)k
  fixes the multiple at -1; self-adjointness and nilpotency force a ghost pair with <c, cbar> = 1 and Qu = -(k.u)c.
  Delivers: (K1), (K2) and the free part of (K4) as theorems given (C), (G), (E), with the cohomology ISOMETRIC to the
  stored positive photon Fock space. Needs: nothing outside the store beyond the named hypotheses. Fails if: the
  invariant space is larger than two-dimensional, the shear does not commute with the charge, the energy identity has
  the other sign, or the ghost extension is not unique.
R2 (another subject: deformation / perturbation theory as in the causal-perturbation results). Positivity for an
  interacting charge Q(g) = Q_0 + g Q_1 + ... as a formal power series: if Q(g) is nilpotent and Krein-self-adjoint
  and Q_0 has the free quartet property, the form on ker Q(g)/im Q(g) is positive in the sense of formal power series
  and the cohomology has no g-torsion. Short algebraic proof by descent on the order. Delivers: the positivity clause
  of (K4) for ANY interacting completion, reducing the interacting premise to existence of a nilpotent self-adjoint
  charge. Prior art from memory: Duetsch and Fredenhagen 1999 (positivity of the deformed physical space in formal
  power series). Fails if: the descent needs an extra stability hypothesis for positivity (it should be needed only
  for the SIZE of the cohomology).
R3 (own: avoid the premise). Show the covariant Krein construction is a resolution of the stored Coulomb-gauge
  positive Fock space and nothing more, so (KF) for free fields is a definition, and trace which dependants use only
  that. Delivers a table; needs reading each dependant; the loop dependants (covariant propagator inside loops, K3)
  are not reached by a free statement.
R4 (Strocchi in full, in GA). Prove the distributional theorem with locality and the spectrum condition. Too long for
  one entity and already imported; rejected, kept as prior art.

## Choice

R1 as the main entity, with R2 as its interacting clause (or a second entity if the first grows too long), and the
table of R3 in this file only. Reasons: R1 turns the two free clauses of (KF) from "taken as given" into "forced by
covariance, gauge exactness and the stored photon's energy"; R2 isolates what remains of (K4).

## Kill conditions (registered before computing)

K1 (the run's): positivity of the physical subspace fails, or needs an input the store does not have.
KA-1: the space of bilinear forms on polarisations invariant under the stabiliser of a null k has dimension other than
  two (then covariance does not pin the family and (K1) is a choice within a larger family).
KA-2: the shear removing the k(x)k part fails to commute with the charge or to preserve k.u (then the gauge parameter
  is physical at the one-particle level and (K1) is a genuine choice).
KA-3: the energy of the stored mode f = k eps is not a positive multiple of -Q(eps), or depends on the representative
  eps (then the sign of (K1) is not fixed by the stored photon).
KA-4: a minimal ghost extension not isomorphic to (K2) exists (one ghost, or a pair with another pairing).
KA-5: the descent argument for formal positivity needs a hypothesis beyond nilpotency and self-adjointness of Q(g), or
  an exact instance (the massless-to-massive deformation p = k + (g^2/2) kbar, beta = g) shows a non-positive class.
If any fires it is reported as the result.

## Established

Entity filed: `synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy`
(status proved; uses field-theory.fock-space-maxwell-modes@5 and the imported Maxwell stress
synthesis.imported-maxwell-stress-spacetime-algebra@2; no assumes edge; its past cone holds no premise).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 6 of 6 pass; tp.mutants every function "ok" after one check was
tightened (first run: W413 on the covariant-forms check, fixed by pinning the coefficients of the invariant forms);
check4 "0 error(s), 0 other finding(s); check result: pass".

What it establishes, with labels:
1. PROVED (no hypothesis). For null k and eps in k-perp the stress of the stored mode f = k eps is
   -1/2 f a f = -Q(eps)(k.a)k. So N(f) = -Q(eps) is a positive definite form on the stored mode space, independent of
   the representative, invariant under I_4. Exact check on five representatives.
2. PROVED given (C) covariance of the one-quantum form W_k on the forward null cone: W_k = alpha g + beta k(x)k, a
   plane, all symmetric, constants independent of k. Exact check: stabiliser of dimension 3, invariant forms of
   dimension 2, pinned.
3. PROVED given (C) and (E) (W_k is the energy form on k-perp): alpha = -1; signature (3,1) for every beta; the
   covariant shear u -> u - (beta/2)(k.u)k is an isometry onto -u.w fixing k, k.u and k ^ u. So (K1) is forced up to
   an isomorphism that changes no field strength. Without (E): no member with alpha != 0 is semi-definite and the
   members with alpha = 0 vanish on field strengths (the one-quantum form of Strocchi's theorem; a remark in the
   entity, not its headline).
4. PROVED given (C), (E) and (G) (the pure-gauge direction k is exact for an odd, nilpotent, self-adjoint Q_1 on the
   fewest odd modes): exactly two odd modes, with a UNIQUE basis c, cbar, both null, <c, cbar> = 1, Q_1 cbar = k,
   Q_1 c = 0, Q_1 u = -(k.u)c. One odd mode is impossible. So (K2) and the stored free charge are forced. Exact
   checks: one odd mode fails; for odd Gram diag(1,-1) the nilpotent charges are exactly the two with c on a null
   line; for definite odd Gram none.
5. PROVED given (C), (E), (G): the cohomology at every number of quanta is the Fock space of the transverse
   polarisations at ghost number zero, the Krein form is positive semi-definite on ker Q_B with radical im Q_B, and
   the field-strength map makes the cohomology ISOMETRIC to the Fock space over the stored modes with the energy
   form (the stored polynomial representation on two variables). The homotopy lemma is proved again inside the
   entity so that the stored quartet result (which carries an assumes edge to (KF)) is not in the cone. Exact check
   at two quanta: dimension 3, signature (3, 0, 4), Gram diag(2, 25, 1250).
6. PROVED: direct sums over finitely many null momenta and colours (the free non-abelian charge, order g^0, which is
   the order at which the store has an operator charge); on a simple colour algebra the invariant form is unique up
   to scale (COMPUTED for three colours) and positive energy fixes its sign.

Kill conditions: none fired. KA-1 (dimension two: holds). KA-2 (shear commutes with the charge: holds). KA-3 (energy
positive multiple of -Q(eps), representative-independent: holds). KA-4 (ghost extension unique: holds, given that the
odd modes are odd and minimal). K1 of the run (positivity fails or needs a missing input): did not fire for the free
field; for the interacting field see below. KA-5 was not tested by me (left to KB).

Candour about strength. This is a change of strength for the FREE clauses, not only of kind: the premise said "the
gauge fields carry this form"; the theorem says that any covariant description in which gauge directions are exact
and the stored photon's modes carry their energy IS this form, uniquely, and that its physical space is the stored
positive Fock space. The three hypotheses describe the description, not nature. But: (a) (G) is not forced for free
fields (KB's entity shows the subsidiary condition without ghosts gives the same quotient; the two results agree and
my entity says so); (b) oddness of the ghost modes is assumed in (G); (c) nothing here reaches the interacting
charge, loops, or (K3). Transport-absent throughout.

### The interacting part: an independent derivation (NOT filed; KB files this statement)

KB's entity synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops
covers the deformation statement. My derivation, written before reading theirs, for the referee to compare. ARGUED
in full below, not machine-checked by me.
Lemma. Let (K, <,>) be a real space with a symmetric form, graded by ghost number, Q(g) = Q_0 + g Q_1 + ... a formal
power series of operators of ghost number +1, nilpotent and self-adjoint, with the form on ker Q_0 positive
semi-definite with radical im Q_0 and H(Q_0) in ghost number zero only. Then on K[[g]]: (1) every closed psi not
in im Q is g^m psi' + Q chi with psi' closed and psi'_0 not in im Q_0, so <psi, psi> = g^(2m)(<psi'_0, psi'_0> + O(g))
with a positive leading coefficient; (2) H(Q) has no g-torsion; (3) H(Q) = H(Q_0)[[g]], at ghost number zero.
Proof. (1) If psi_0 = Q_0 chi_0 then psi - Q chi_0 = g psi' with psi' closed (K[[g]] has no g-torsion), and
<psi, psi> = g^2 <psi', psi'> since Q chi_0 is orthogonal to closed vectors and null. Iterate; if it never stops,
psi = Q(sum g^n chi_n) is exact. When it stops, psi'_0 is in ker Q_0 and not in im Q_0, so its square is positive.
(2) If g psi = Q chi with psi closed and not exact, <psi, psi> g^2 = 0 contradicts (1). (3) Extension: for psi_0 in
ker Q_0 of ghost number zero solve Q_0 psi_n = -sum_{j>=1} Q_j psi_{n-j}; the right side is Q_0-closed by nilpotency
of Q(g) at order n and has ghost number one, where H(Q_0) = 0, so it is exact. The R[[g]]-linear map
H(Q_0)[[g]] -> H(Q) so defined is injective by (1) and onto by the descent of (1). Closed vectors of nonzero ghost
number are exact by the same descent.
Consequence: the positivity half of (K4) for the interacting charge, in the sense of formal power series, follows
from EXISTENCE of a nilpotent self-adjoint charge of ghost number one whose free part is the stored one. No
hypothesis on asymptotic fields is needed for this formal statement. Prior art, cited from memory: M. Duetsch and
K. Fredenhagen, Commun. Math. Phys. 203 (1999) 71 (already a reference key DutschFredenhagen1999 in the store),
where positivity of the deformed physical space is proved in this formal sense.
Instance (by hand): massless to massive, p = k + (g^2/2) kbar, Q(p) = g^2, beta = g: Q(g) u = -(p.u)c,
Q(g) phi = g c, Q(g) cbar = p + g phi; the class of the scalar phi at g = 0 continues as phi + g kbar, of square 1.

### Route R3: which dependants of (KF) are reached by the free statement

From the list of results with an assumes edge in the premise's own text:
- reached (their use of (KF) is the free form, now forced): the self-adjoint charge at a null momentum (clauses (ii)
  to (v)); the quartet homotopy at every number of quanta; the free Feynman-gauge two-point function assumed in the
  interacting spin-statistics result (its other inputs are imported axioms).
- reached in part: the Krein quartet in the induced Einstein-Hilbert coefficient (the mode count 4 - 2 is the forced
  quartet; the regulator treatment is not).
- not reached (covariant propagators or ghosts inside loops, or regulator fields): one-loop electrodynamics with
  Pauli-Villars; the one-loop running coefficients; the two-loop vacuum polarisation; the charge-renormalisation
  sentence of the annihilation result; the self-energy and vertex extensions; the quartic running; the gauge parts
  of the slot-module coefficients.

## Unexpected links

- The Gupta-Bleuler norm of a physical polarisation IS the stored Maxwell stress of its mode:
  -1/2 f a f = -Q(eps)(k.a)k for f = k eps. This ties (K1) to synthesis.imported-maxwell-stress-spacetime-algebra
  (subject: interior) and to field-theory.fock-space-maxwell-modes; neither was linked to the premise before.
- The shear u -> u + lambda (k.u) k that removes the k(x)k part is a null rotation direction read as a gauge
  transformation; the stabiliser generators k ^ t act on kbar by -t, the same generators that give the two-parameter
  family of dual null vectors. Not pursued.
- Cluster S (ghost statistics): oddness of the ghost modes is an input of (G) here; KB's entity derives odd parity at
  second order. Together: number and pairing of ghosts from nilpotency and self-adjointness (this entity), parity
  from nilpotency of the second-quantised charge (KB).
- op.curvature-coupling-across-subjects fixes "the gauge parameter at one by clause (K1)". This entity gives that
  decision a basis only at the free one-quantum level (the form is forced up to the shear); it does not identify beta
  with the gauge parameter of the dipole gauges, and says so.

## Proposed text for the open-problem record

For op.qft-non-abelian-gauge-fields (known), to append:
"(4 December 2026.) For the free field the form of clauses (K1) and (K2) of the Krein premise is forced: a covariant
one-quantum form of the potential on the null cone is alpha g + beta k(x)k; agreement with the energy form of the
stored null modes (the stress of f = k eps is -Q(eps)(k.a)k) gives alpha = -1; the part along k is removed by a
covariant shear that changes no field strength; and exactness of the pure-gauge direction for a self-adjoint
nilpotent charge on the fewest odd modes forces one ghost pair with pairing one and the stored free charge, uniquely.
The cohomology at every number of quanta is then isometric to the stored positive photon Fock space with the energy
form, for any finite set of null momenta and colours
(\claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}). What
remains of the premise is the interacting charge (existence of a nilpotent self-adjoint charge to each order and its
commuting with the scattering operator), covariant propagators inside loops, and the regulator clause."
For op.qft-loops-and-renormalisation, attack item "Whether the Krein-form premise can be derived or avoided": replace
"the content left is that the unphysical modes are quantised with the indefinite form" by "for free fields the form
is forced by covariance, gauge exactness and the stored photon's energy (same reference); the content left is the
interacting charge and the regulator clause".

## What would make the target premise a theorem (the maintainer's change, exactly)

1. Accept the entity above.
2. Restate synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (version 4) so that (K1), (K2)
   and the free-charge sentence of (K4) are no longer premised: they become "the covariant description of the free
   field, forced and constructed in [the entity]". The premise keeps: (K3); and (K4-int): "to each order in the
   coupling there is a nilpotent, Krein-self-adjoint charge of ghost number one whose free part is the stored free
   charge, the scattering operator commutes with it, and covariant propagators with ghost loops compute the
   amplitudes between physical states". With KB's deformation result accepted, positivity of the physical space in
   the formal sense is then a theorem given (K4-int), not part of it.
3. Drop the assumes edges to the premise from the self-adjoint-charge result and the quartet-homotopy result (their
   free clauses compute in a form that is constructed, not assumed), or repoint them as uses of the new entity. The
   loop results keep their assumes edges, now to the narrower premise.
4. (K4-int) could later be discharged for electrodynamics by importing the causal construction (Duetsch and
   Fredenhagen 1999; the store already imports the Epstein-Glaser extension theorem); for Yang-Mills by Hollands
   2008 (cited from memory in the store already). That is an import, not a proof.
The premise does not become a theorem outright: its interacting and regulator parts remain.

## Decisions for Leon

1. Accept the split of (KF) into a forced free part (theorem) and a narrower premise (K3) + (K4-int)? Recommended:
   yes.
2. Status of the hypotheses (C), (E), (G): record them as the definition of "a covariant, gauge-exact description of
   the stored photon" (recommended; they add no claim about nature, since the physical space is the stored positive
   one), or as three postulates?
3. Drop or repoint the assumes edges of the two stored free-charge results (item 3 above)? Recommended: repoint as
   uses of the new entity.
4. Strocchi: ALREADY an imported Fact (synthesis.imported-brst-kugo-ojima-strocchi-and-gribov (iii)); no new import
   is proposed. The one-quantum form of it is a remark inside clause (iii). No decision needed unless KB files the
   one-quantum statement separately, in which case clause (ii)/(iii)'s lemma can be replaced by a pin.
5. Whether to import the causal construction of the interacting charge for electrodynamics as a Fact, which would
   discharge (K4-int) for the abelian loop results (not done here; literature from memory).
6. Overlap with KB: KB files the ghost-free free field with odd parity at second order, and the deformation / rank
   statement. I filed neither. Clause (ii) of my entity (the plane of covariant forms) is the only possible overlap.
