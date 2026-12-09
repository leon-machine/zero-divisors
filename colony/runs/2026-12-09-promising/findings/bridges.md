# Bridges (run 2026-12-09-promising)

Read: RUN.md, BRIEF.md, all eight findings/attack-*.md (HA, HB, UA, UB, KB, WA complete when read; KA and WB
had plans only, so their filed entities were read at the level of entity.md). No checks and no work/ files read.
Tests are direct store lookups (entity.md of the ids named, labcli get_open_problem) and one six-line exact
trace sum from the stored charges. Nothing in the store was edited. Labels: LOOKED UP (both statements read in
the store), COMPUTED (exact arithmetic here, not stored), ARGUED.

Short ids used below:
- two-units = synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (UA)
- double-wedge = synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons (HA)
- de-sitter-patch = synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state (HB)
- chiral-first-order = synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields (KB)
- self-energy = synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms (KA)
- charged-residue = synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress (WA)
- killing-module = synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion (WA)
- stable-rungs = synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line (WB)

## Links sent

### B1. Unit audit against the horizon-state entities: consistent, but four pins and one premise collide
Ids: two-units; double-wedge; de-sitter-patch; synthesis.premise-boundary-state-regular-at-the-edge.
Acts: HA, HB (fix round), UA, UB; the maintainer for the merge.
LOOKED UP. The candidate from RUN.md is confirmed as a consistency, not as a defect: both new H entities already
use the right unit. double-wedge sets the one-particle unit to right multiplication by I sigma_3, says the
carrier's "I_4" is that unit carried by the trace, and its check pins that left I_4 reverses the mass;
de-sitter-patch defines gauge invariance by the right-unit phase, with the I_4 phase added only at m_0 = 0. So no
H conclusion changes. What the two clusters must reconcile is bookkeeping:
(a) Pins. double-wedge pins r-on-the-eternal-hole@1 and imported-dimock@3; de-sitter-patch pins
r-on-the-eternal-hole@1, hadamard-scaling-limit-premise@8, bulk-hadamard-states-restrict...@5 and
imported-dimock@3. The audit patches all four (to 2, 9, 6, 4). If the patches are applied, both H entities need
repinning; content is unaffected (the patched clauses are the unit wording only).
(b) One premise, three drafts of version 4. synthesis.premise-boundary-state-regular-at-the-edge is rewritten by
UB (patch 3 -> 4: carrier unit = restricted right unit), by HA (scope (1), option A or B) and by HB (a third scope
item for the cosmological horizon and the reworded vacuity sentence). These touch different sentences and are
compatible, but they must land as one version 4. Same for
synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge: HA rewrites clause (v), UA asks
for the gauge-invariance sentence "when next touched"; this is that touch.
(c) Duplicate evidence. double-wedge re-proves "left I_4 reverses the mass" as a contrast check; that is two-units
clause (ii). HA can cite two-units@1 in text (no new premise needed).

### B2. The phase family of double-wedge states is the commutant of the wedge generator; at m = 0 it contains the chirality
Ids: two-units (clauses (i), (ii), (v)); double-wedge (clauses (iii), (vi)), with HB's objection (a).
Acts: HA (fix round), HB.
ARGUED from two stored statements. HB's objection (a) enlarges HA's sign epsilon to a unit number z of
span{1, I} (or a unitary function of h_+). The same argument admits every unitary on the wedge space that
commutes with the Killing generator. By two-units (ii) the chirality Gamma = L_{I_4} R_{I sigma_3} carries mass
m_0 to -m_0, so it commutes with the generator exactly at m_0 = 0; there the family also contains
z = e^{I theta} e^{I Gamma theta'}, a different phase on each chirality half (by UB's computation, opposite
right-unit phases on the halves are one I_4 phase: a chiral rotation of one wedge). These states are pure,
stationary, charge-invariant and thermal on each wedge; on the horizon the fibre symbol carries z_+ and z_- on
the two halves and is the null vacuum only at z_+ = z_- = 1. HA's clause (vi) survives (it uses the stored
uniqueness on the horizon), but the wording fix HB asks for should read "every unitary in the commutant of the
wedge generator other than the identity", and should say that at m_0 = 0 this includes chiral phases, which are
gauge-invariant for the right unit and not for left I_4 (two-units (v)). Not checked by computation.

### B3. (HHI-D) crosses two forms of the Dirac field; two-units clause (iii) is the dictionary
Ids: two-units (clause (iii)); double-wedge (statement (HHI-D)); synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields.
Acts: HA.
LOOKED UP for the forms, ARGUED for the use. double-wedge builds omega_* on the even field with right I sigma_3,
by left multiplications and displacements. The Hadamard chain that (HHI-D) refers to writes its bulk kernels on
bispinor values with the right unit x -> x I_4 (UA's table: the parametrix and scaling results; kind (c), correct
for every mass). two-units (iii) is the map psi -> psi (1 - gamma_0)(1 + sigma_3)/2 between the two, carrying the
even equation to (R_{I_4} D + m_0) Psi = 0 and right I sigma_3 to right I_4. So (HHI-D) is well posed only through
that map, and a Dirac version of the Calderon-projector argument would be written on the bispinor side. Two
consequences for HA's residue: state (HHI-D) with a reference to two-units (iii); and note that the Wick rotation
of the Kruskal gauge must continue the Killing parameter with the right unit. The geometric candidate, the
dual-plane rotor e^{-I_4 sigma theta/2} (the reading UA flags in
synthesis.boost-evolution-on-generators-is-one-unitary-group (iv)), is left multiplication by I_4 and by
two-units (i) is the right-unit continuation on one chirality half and its inverse on the other. At the full
period both give -1, so HA's antiperiod argument is unaffected; at the half period (the cross block) they differ
by Gamma, which is exactly why the factor in HA's cross block is forced to be the right unit for m_0 > 0.

### B4. A gauged X decides both the sixteenth component and the neutral-singlet bit by the triangle sums
Ids: chiral-first-order (KB, R1 and R4); op.order-four-anomaly-and-sixteen;
synthesis.neutral-singlet-bit-decided-by-gauge-algebra-leaving-u5 (clause (iii));
synthesis.order-four-elements-with-square-the-grading-and-the-majorana-element.
Acts: KB.
COMPUTED here from the stored charges (components (n,k) with Y = (3n - 2k)/6, X = 5 - 2N, N = n + k):
(tr X, tr X^3, tr X^2 Y, tr X Y^2) = (0, 0, 0, 0) on the sixteen with the empty state as the singlet;
(-5, -125, 0, 0) on fifteen; (-10, -250, 0, 0) with the full state as the singlet (the vacuum-swapped halving).
KB's R4 statement "no perturbative condition distinguishes sixteen from fifteen" is true for the twelve stored
generators and false as soon as X (equivalently B - L) is adjoined, and X is number-conserving, so this happens
inside u(5). Stored already: U(1)_X is anomaly-free on the sixteen (standard-model.under-s-composites-state-space-spinor;
the abelian sums in rungs.imported-results-t12-used-registration). Not stored: that the same sums separate the two
halvings. The stored dichotomy (iii) says the Standard Model algebra with B - L or N adjoined does not fix the
bit; that is a statement about commutation, with "anomaly-free" defined there as agreement with the grading on
the charged states. With anomaly freedom required of the adjoined generator itself the bit is fixed, and N alone
cannot be gauged at all (its trace is 40 or 45, never zero). For op.order-four this bears on attack item 5 (the
trichotomy): the branch "the gauge group contains omega and already forces the singlet" holds for a stage
Standard Model + U(1)_X inside u(5) by the triangle sums, not only for stages leaving u(5) by multiplet structure.
The stored signed count of omega (0 modulo 16 on sixteen, 1 on fifteen) and tr X = -5 on fifteen are the discrete
and the continuous face of the same missing state; that the first is the reduction of the second is ARGUED only
(the modulo-16 statement stays unimported). Suggested action: KB adds the three rows to R4 from its own script
(one extra generator), corrects the R4 sentence, and writes one line for the open-problem record; no new entity.

### B5. The axial term of the first-order residual is the chirality of the unit audit
Ids: chiral-first-order (clauses (i), (iv)); two-units (clause (ii));
synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing (UB's patch).
Acts: KB, UB.
LOOKED UP. chiral-first-order works in Cl(2,3) with e = -I_4 I_5 and the central unit -I_5, so left
multiplication by e is L_{I_4} times the unit. two-units has Gamma = L_{I_4} R_{I sigma_3}, the same operator with
the unit written on the right. So KB's term -(m + m') A Pi(e), the Goldstone relation mu P = {M, A}, the
transversality defect -8 a^2 m^2 and UA's "Gamma carries m_0 to -m_0" (and UB's "left I_4 anticommutes with the
mass part") are one fact read at tree level, at one loop and on the one-particle space. Two actions. KB: one
sentence in chiral-first-order naming the correspondence (the unit is central -I_5 there, right I sigma_3 on the
even field, right I_4 on the bispinor ideal; two-units (iii)). UB: the record's grep was run before this run's
entities were filed. Reading the unit sentences of the nine new entities: double-wedge and de-sitter-patch are
compliant (B1); chiral-first-order uses a central unit and I_4 only inside e (kind (b)); self-energy has no hit;
the W entities use I only as the duality of the Maxwell field. So no new (a), but the audit's count should say
the nine were read, and conventions.md "Where the unit stands" could name the central -I_5 of the odd extension
as the third presentation when it is sharpened.

### B6. The charged centre and the Cauchy horizon: scope (already in WA's file) and one technique
Ids: charged-residue (clause (i)); killing-module;
synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon;
synthesis.charged-vaidya-cauchy-horizon-tractor-threshold;
synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon.
Acts: WA; WB as WA's attacker.
Scope (LOOKED UP; WA recorded it after its own lookup): for q < M^2 the collar on which the centre is a wall of
type (0,3)|(0,4) lies wholly beyond the inner horizon, which the stored results treat as generically singular
(blue-shift threshold on charged Vaidya; the state-independent stress divergence; the Dafermos import says its
integrability condition fails for exact Reissner-Nordstrom data, so the exact field is the non-generic case). The
wall is reached only for exactly static fields or without horizons (q > M^2, or negative mass). This belongs in
the proposed record text and under decision 3; WB should press it as the attack on "admitted as a wall of the
series".
Technique (ARGUED from two stored statements, not computed): WA lists the tractor-level limit as not done because
the Schouten map grows like s^-2. The stored scale-slot theorem says the scale of null tractor transport obeys
sigma'' = (k . Sch(k)) sigma and that nothing else of the Schouten map enters. By charged-residue (i) the source
is (q/r^4) sigma a sigma, which is -a on the plane of gamma_0, gamma_1; for a radial null k this gives a multiple
of k, so k . Sch(k) = 0 identically (the Lambda and trace parts are multiples of k too). Hence along radial null
free fall the scale slot is affine and has finite limits at the charged centre, although the Schouten map
diverges. This is the statement charged-Vaidya makes near r_- ("a bounded multiple of the tangent"), continued to
r = 0. It gives WA a tractor-level statement at no cost, and a candidate selection principle to set beside (K):
bounded along radial null free fall, which exists at a charged centre where rain does not. Whether it selects the
same module as (K) is open; a quick comparison is worth a paragraph, not an entity.

### B7. The twisted spinor bundles on L^5(4) are the order-eight structure the order-four result records as absent
Ids: stable-rungs (clause (2)); synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen (clause (v)).
Acts: WB (one line under "Unexpected links"); low priority.
LOOKED UP. The stored result says L^5(4) is not spin and carries no order-four structure with either flat real
line, "the rotor lift of the quarter turn in three planes has fourth power -1, an order-eight structure".
stable-rungs (2) twists the rotor action by the right factor W_c, which for N = 3 contains the eighth root
2^{-1/2}(1 - B_1); the product has order four on both spinor halves. So WB's four flat bundles are that
order-eight structure made into honest bundles by an eighth-root right phase (the spin-c reading, labelled). The
two results should cite each other. For op.order-four-anomaly-and-sixteen this is a lead only: a count on
L^5(4) would need an internal element of order eight whose square is omega (exp(-pi I X/4) exists in U(1)_X), and
nothing stored or computed says such a count constrains anything. Do not file.

## Rejected, with reason

1. KB R4, second item (the only gauge-invariant mass form is the neutral singlet's, and omega forbids it) as a
   new link to op.order-four: already stored. The order-four entity has "every mass form on the sixteen
   anticommutes with omega" and the X charge -10 of the Majorana element. KB's count is a confirmation from the
   mass-form side; keep it as a remark, as KB did.
2. The unit audit as a source of a counter-model in H: none. Every H statement read is true for the class it
   names; the restricted null vacuum is the same state for both units (two-units (iv)).
3. HA's restriction formula (null vacuum iff beta kappa = 2 pi) applied to a second horizon, against the stored
   Cauchy-horizon stress divergence and HB's open item on Schwarzschild-de Sitter: suggestive (one period cannot
   serve two surface gravities), but double-wedge is proved on the Kruskal field only, and passing from the two
   horizon restrictions to the common static region needs the step HB names (horizon data are not a large
   subalgebra). Not a lookup; a possible target for a later run under op.which-capacity.
4. KB's gap (the gauge-gravitational coefficient is a trace count only) against cluster H: no stored H result
   supplies a gauge-gravitational triangle; no link.
5. KA's hypothesis (Sh) against anything in H, W or U: none found beyond KB's own attack.
6. WB's stable criterion applied to WA's wall: the charged-centre wall has cross-section a line times a sphere
   with trivial dying line; the rung count is one. No content.
7. WA's Killing length l against HB's Killing norm on the static patch (both normalise by the Killing field): a
   resemblance. The centre is l -> 0, a horizon is l -> infinity, and (K) is not defined at a horizon.
8. The Dirac field near the charged centre (is a boundary condition needed at a timelike wall of type
   (0,3)|(0,4); does the completion's sign rule select one): needs a self-adjointness statement the store does
   not hold and I did not look up. Named only.
9. The I in WA's Maxwell field F = (e + I g) sigma / r^2 as a unit-audit item: it is the duality of the field
   bivector, no Dirac field is present. Kind (b).

## Not reread at the end
KA's and WB's findings files had not changed since their plan stage (13:58 and 14:02) when this was written;
their entities were read in the store instead. WA's file was complete at 14:11 and is reflected above.
