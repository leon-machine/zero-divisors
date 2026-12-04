# bridges (run 2026-12-04-top-problems)

Read: every findings/attack-*.md at about 09:45 (SA, SB, TA final; KA near final; HA, HB, TB, KB plans only,
"Results: to be filled"), and, for the four whose findings were still plans, the entity.md of what they had
filed in store/claims (not the checks). Lookups: store/conventions.md (the unit principle), the formal levels
of (H_E)@1, (Q)@3, (P)@2, the window reading@1, the stored spin-statistics results, the boundary-tameness
note; past and future cones on stored uses/assumes edges (work/bridge/cones.py, q2.py, graph.json).
Labels: STORE (read off a stored statement), COUNTED (cone script), ARGUED (two or three lines, not checked).
Nothing here is a proof. No store file was touched.

Entities filed by the attackers when read (11):
- SA synthesis.univalence-of-killing-stationary-states-of-the-generator-modes
- SB synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics
- HA synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
- HB synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
- HB synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
- TA synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class
- TB synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order
- TB synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces
- KA synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy
- KB synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order
- KB synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops

## Links sent

### L1. Evenness has two derivations; the home is SA's, and together they empty clause (H1)
Entities: SA's univalence entity; HB's synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-
among-all-states. Attackers: SA, HB (HA for the last sentence).
SA gets evenness from (H0), (H2) alone, for every state, on the whole generator or the half. HB gets the whole
state (null vacuum, hence gauge-invariant, quasi-free, even) from (H0), (H2) and (H3) in forms (a), (c) or the
normality form, with no class assumed. Consistent (STORE): HB's counter-state omega_mix on the half is
stationary and even, as SA requires, and not quasi-free, so evenness really is the weaker conclusion. Home for
(P): SA's entity (fewer hypotheses, survives any change to (H3)). Home for "the class is a conclusion": HB's.
Neither pins the other and neither has a postulate in its past cone (COUNTED), so no circle arises when (P)
is made to assume (H_E). The joint consequence neither file states: (H1) is needed only in form (d) of (H3)
(HB says its proof does not cover (d), because the stored restriction theorem assumes the class), and form (d)
is exactly where HA's collapse theorem lives (its hypothesis (Had) is "gauge-invariant quasi-free Hadamard").
So (H1) cannot simply be deleted: it moves inside form (d). HB's other entity (the split of (Q), clause (i))
still says "quasi-freeness is inherited from clause (H1)"; after HB's own first entity that sentence should
read "from (H1), or from (H0), (H2), (H3)(a)/(c) by [the first entity]".

### L2. SA's time-mean bound plus HA's sheet transport: (P) on a collapse hole for every state
Entities: SA's univalence entity, clause (ii); HA's collapse entity, clause (v). Attackers: SA, HA.
ARGUED. HA(v) is a state-free operator bound: the mode with profile F on the sheet N_{c+tau} differs from the
mode on N_c with profile D_{e^{-kappa tau}} F by at most C(rho_0)||F||. On the single sheet N_c the dilated
copies of an exterior profile supported in [a, b] have disjoint supports once |tau - tau'| > ln(b/a)/kappa,
so they anticommute exactly and SA(ii) applies there to the dilation group, with no dynamics and for any
state. Hence for every state of the Dirac field (no Hadamard condition, no quasi-freeness, no stationarity)
the Killing-time mean over [0, T] of the one-point function of the mode on N_{c+tau} is at most
(C(rho_0) + 2 sqrt(tau_0/T)) ||F||, and C is O(eps^{1/2}) for modes scaled into the crossing. So the odd
one-point part vanishes in the double limit whatever the state; the Hadamard hypothesis is needed for the
even part (the null vacuum), not for (P). Two things to check before anyone writes it: that F -> psi_N(F) is
isometric on exterior profiles (the stored flux contraction is only a contraction), and the extension from one
mode to odd polynomials (products of HA's bounds). Also: SA's proposed record text says "still open: whether
the late-time limit exists for holes formed by collapse"; HA's entity answers that (it exists for modes scaled
into the crossing given (S), (A), (G), (Had); at fixed distance the remainder does not decay), and SA's mean
bound needs no limit at all. SA's sentence should be replaced accordingly.

### L3. The atom's gauge U(1): J and I_4 are not rival readings on the atom
Entities: synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom (stored); SA's entity, clause
(vi)(d); SB's entity, clauses (ii), (iii) and link 1; the window reading, clause (W2). Attackers: SB, SA, HB.
STORE (store/conventions.md, the unit principle, U2): J sigma = +I_4 with sigma = e_0 e_1 the atom's plane,
K = sigma/2, and the phase flow is Ad(e^{J t K}). So e^{J theta K} = e^{I_4 theta/2}: the gauge transformation
v -> e^{-J theta} v, v* -> e^{+J theta} v* is conjugation by the duality rotor e^{I_4 theta/2}, and at
theta = pi it is Ad(I_4), conjugation by the volume element, which is the grading (I_4 anticommutes with
vectors). The same map is the one-sided transverse turn by 2 theta on v (SB's reading), because J commutes
with the ladders. So on the atom SB's decision 5 ("transverse rotation or duality rotation") is not a choice:
they are one automorphism, written two-sided with I_4 and one-sided with J. This agrees with SA (vi)(a) (the
grading is conjugation by the volume element, never by R_2pi) and with SB (iii). What stays open is only the
continuum side: there the unit is I_4 on even values (massless) and the right unit for the massive Dirac
field (HA's channel equation carries I sigma_3 and gamma_0 on the right), and a rotation about the generator
acts on values from the left; the two coincide only on eigenmodes. So hypothesis (Rot) stays a hypothesis on
K, as SA says, and the last sentence of SA (vi)(d) ("under (W2) it is not the reading of the continuum side")
can be sharpened to "(W2) is the identity J sigma = I_4 read on the ladders; it carries the two-sided form,
not the one-sided one". With L1: under (H0), (H2), (H3) gauge invariance is a conclusion (HB), so on the atom
"axial symmetry about the generator" in SB's sense would be a conclusion too, not an extra input.

### L4. One datum, read by SA as a group through the grading and by HB as an image sum
Entities: SA's entity, clause (vi)(c); HB's split-of-(Q) entity, clauses (ii) to (iv); stored
synthesis.half-integer-weight-array-carries-half-ln2. Attackers: SA, HB.
STORE. "The phase flow at real Killing time L is the grading" holds exactly when every weight lies in
(2 pi/L)(Z + 1/2); with L = 2 pi/kappa that is SA's third group through alpha and HB's datum
(L, phase) = (2 pi/kappa, -1), and it is the sentence of (Q)@3 "the Killing flow at one modular period is the
parity automorphism". HB shows the datum is not in (H_E): the exterior state fixes the numbers kappa(k + 1/2)
only as relaxation rates (antiperiodicity in I_4-time, which holds at either offset, as (Q)@3 itself says),
and reading them as real weights gives the sea, not the Gibbs state. SA's link 2 says the same from the
other side: on the continuum no real Killing time implements the grading. Consequences: (a) SA's third group
is available only given the weight clause of (Q); since (Q) takes its marginals from (P), deriving (P) from
that group would be circular, and SA (vi)(c) should say the group exists "given the weight clause of (Q)".
SA's main theorem does not use it. (b) Home of the datum: HB's entity. (c) SA's clause allows any odd
multiples of kappa/2; "each once, evenly spaced" is extra (the affine law of the stored split of (Q)).

### L5. Ghost statistics: three stored or filed statements and one grading identity
Entities: synthesis.locality-of-the-attached-free-fields-fixes-their-statistics (stored, clause 2);
synthesis.interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-
number (stored, assumes (KF)); KA's entity clauses (3), (4); KB's ghost entity clause (ii); SB's entity
clauses (ii), (iii). Attackers: KA, KB, SB, SA.
STORE and ARGUED. The chain now closes without spin: covariance and the photon's energy force an indefinite
form (KA 3); with an indefinite form a CAR scalar is local (stored: permitted); nilpotency of the
second-quantised charge forces the ghost pair to anticommute (KB ii: required); and no rotation weight can
supply or forbid it, since under the adjoint action every operator has integer weight (SB ii). The stored
interacting result already states the reconciliation: the Bose-Fermi grading equals U(2 pi) on fields of even
ghost count. So on the physical space (ghost number zero) the grading of (P) and univalence agree, and the
mismatch is confined to quartets. Three follow-ups: (a) KA's hypothesis (G) assumes the ghost modes odd; its
one-quantum step is linear algebra and does not use parity, and KB (ii) then forces odd parity, so "odd" can
leave (G) once the two are cross-cited (KA noted this; neither entity can pin the other yet). (b) KA's
route-R3 table lists the stored interacting spin-statistics result as reached by the free statement, but KA's
maintainer change, item 3, repoints only two assumes edges; that result's edge to (KF) is the third
candidate (its use of (KF) is the free Feynman-gauge form). (c) Scope note for SA: its bound uses the
Cauchy-Schwarz inequality of a positive state, so it does not extend to a Krein-space functional; if gauge
modes ever enter the labels K, (P) is to be posed on the cohomology. Nothing stored puts them there.

### L6. Three filed entities hold given the premise they examine (past cones)
Attackers: SB, KB, TB (and KA, TA for the remedy).
COUNTED. (a) Both KB entities pin synthesis.quartet-homotopy-...@4 (and one pins the self-adjoint-charge
result @4); those carry assumes edges to (KF), so both KB entities have (KF) in the past cone, and also
sheaf.tameness and standard-model.slot-module-hypothesis (paths: quartet-homotopy -> self-adjoint-brst ->
positive-structure-is-twistor-form -> one-relation.spacetime-manifold-vacuum-lines ->
sheaf.one-sided-completion -> sheaf.tameness; quartet-homotopy -> linear-rung-field -> ... -> hyp-s). The
extraction notes say "the premise is not a premise of this result", which is true of the argument and false
of the graph. KA avoided this by proving the homotopy lemma inside its entity. Remedy: KA's item 3 (drop or
repoint the two assumes edges) clears (KF); TA's re-kind clears tameness; or KB proves the needed lemma
inline. (b) SB's entity pins synthesis.slot-module-light-ray-arrays-are-weyl-components and so has (P),
(H_E), (Q), the window reading and the slot-module hypothesis itself in its past cone (path through
synthesis.residue-from-mode-entropy and through hyp-s). SB's findings call reading (W) "a named hypothesis";
if so, name it and drop the pin, otherwise a no-go on a route to the slot clause is recorded as holding given
the slot hypothesis and three thermal premises. (c) TB's Kerr entity has tameness in the past cone through
interior.unipotency-across-kerr-family (TB says so; TA's re-kind makes TB's decision (2) unnecessary).
The other eight filed entities have no postulate in the past cone.

### L7. TA's doubling and TB's Kerr annuli fit; TB's faces are the counter-example that makes (X) necessary
Entities: TA's doubling entity, clauses (1), (2); TB's Kerr entity, clauses (ii), (iii). Attackers: TA, TB.
STORE. On each open annulus TB exhibits a frame in which the Gram is diag(sigma, -rho/sigma, -1, -1), smooth
in rho on both sides: TA's hypothesis (X) holds there, so the doubling theorem applies as stated and gives
the two-sided tame wall, with the Schwarzschild sign on cos psi > 0. On the faces det = -rho has a simple
zero while the corank is two: TB (iii) notes that the determinant criterion needs entries smooth in the
function in which the zero is counted. TA's setting (B) does require Gram matrices smooth in (s, x), so there
is no contradiction, but TB's faces are the exact example showing the smoothness clause cannot be dropped
from TA's clause (1) or from the stored criterion; each entity should cite the other on this. This is inside
cluster T; it is listed because it settles collision C5(c) below.

### L8. The wall data at E do not see Lambda, the horizon does: an atom-side reason for HB's fired H2
Entities: TA's entity, clause (3c) (with stored dark-energy.cosmological-constant-does-not-change-residue);
HB's split-of-(Q) entity, clause on independence of the weights. Attackers: TA, HB, SA.
ARGUED. TA (3c): radical, induced form, delta, residue and rescaled limit at E are those of Schwarzschild for
every Lambda and every smooth mass function with the same n_0 (Lambda enters at order r^3). The atom's
ladders come from the completion at E, so the atom is the same object for all these fields, while the surface
gravity of the hole's horizon changes with Lambda and a second horizon with another surface gravity appears.
So no datum of the wall can fix the weights in units of kappa, nor say which horizon the window reading reads
the ladders on: both come only through the window reading and the weight clause. This supports HB's result
that the weights are a choice, from the T side, and it is the precise form of SA's decision 3 (the
cosmological horizon needs its own analogue of (H_E); nothing at E supplies it). TA's own sentence under
"Unexpected links" ("any edge statement of cluster H that uses only the wall data at E") needs care: the edge
of (H_E) is the edge point u = 0 of the horizon's generators, not the exceptional set E at r = 0, and by TA
(3a) the horizon is corank zero. No filed H result uses wall data at E.

### L9. HA's theorem and the window modes of (W1): the scaling keeps the window
Entities: HA's collapse entity, clauses (v), (vi); the window reading (W1), (W4); HB's split entity.
Attackers: HA, HB.
ARGUED. The dilation D_eps commutes with the one-particle Killing generator h (it is e^{I_4 h ln(eps)/kappa}
up to convention), so it maps each spectral window to itself: a window mode scaled into the crossing is a
window mode of the same window, with the same effective weight. HA's theorem is stated for profiles of
compact support inside rho_0; a window mode (bounded Killing-frequency support) is never compactly supported
in U, but the L^2 mass of D_eps f outside any fixed neighbourhood of the horizon tends to zero, and the mode
operator is norm continuous, so the double limit extends to window modes with an added tail term. Result:
for a collapse hole, (R) on the atom's ladders holds for the window family read in the scaling limit, and
HB's analysis of the weights is unchanged (the windows are dilation invariant). At fixed distance the
occupation of a window mode is not the Fermi value (HA: the remainder does not decay; late ingoing data
enter). The wording of (W3) ("the state of the generators' modes, whatever that state is") therefore needs
"in the limit of modes scaled into the crossing" for collapse holes, which is HA's decision (1) seen from the
window side.

### L10. One stored collapse field would serve both HA and TA
Attackers: HA, TA. ARGUED, small. HA's hypotheses (S), (A) and TA's remark that a Painleve-Gullstrand field
with a mass function M(t, r) smooth and positive at r = 0 stays boundary-tame at the centre are both
statements about a collapse field the store does not hold as an object (grep of store/objects: none). If the
maintainer stores one (the Painleve-Gullstrand class with a time-dependent mass function), HA's (S) and (A)
become checkable for it and TA's instance becomes a named row. The two results do not otherwise interact:
see R2.

### L11. A lead for removing the class from form (d) as well (low confidence, literature from memory)
Attackers: HA, HB. ARGUED, FROM MEMORY. For a state whose two-point function has the Hadamard form, the
truncated n-point functions for n > 2 are smooth (Sanders 2010, cited from memory, not looked up; stated
there for generalised free fields). Smooth truncated functions scale to zero under the weight-1/2 dilation,
so the scaling limit at the crossing would be quasi-free without assuming it, and HA's (Had) could drop
"quasi-free" (gauge invariance of the limit then following as in HB's first entity). If this holds, (H1)
leaves (H_E) in every form. Not tested; it is a literature import and a decision for Leon if pursued.

## Rejected links

- R1. Gauge invariance in (H1) against gauge fields in (KF). Different notions: (H1) is the global U(1) of the
  CAR algebra, (KF) concerns the vector potential. No filed result connects them. The horizon's Maxwell
  channels are written on field strengths (stored horizon-channel result), which by KA (1) carry a positive
  form, so no Krein form is needed at the horizon.
- R2. HA's double limit against TA's and TB's collar and wall results. Disjoint loci (1 < rho < rho_1
  against r -> 0); TA (3a) shows horizons are corank zero in the Painleve-Gullstrand gauge, so no tame-wall
  theorem acts where HA works. The singular behaviour of HA's static-gauge variables at the horizon
  (W -> 0, the factor f^{1/4}) is a gauge artefact covered by HA's hypothesis (G), not a degeneration of the
  cometric. Only L8 and L10 survive from this pair.
- R3. KB's zero-momentum rank drop against zero-frequency horizon modes. A horizon mode of zero Killing
  frequency still has a nonzero null momentum along the generator; KB (iv)(b) is about k = 0. No link.
- R4. KA's cohomology k-perp/k (two transverse polarisations) against the "two-dimensional" horizon channels.
  The stored channels are two-dimensional in (t, r_*) per partial wave, not in polarisation. Name only.
- R5. Slot statistics from (P) or from the boundary modes (S with H). SB (iii): the floor's grading is
  Ad(P_F), not a rotor of the base; (P) concerns the grading of the boundary modes' CAR algebra. No transfer.
  The only S-H contact of SB's entity is the inherited past cone (L6 b).
- R6. Krein quartet in the induced Einstein-Hilbert coefficient against the wall counterterm (K with T). Both
  sit in the tameness cone (65 of the 82 entities of (KF)'s cone do, COUNTED), but through inheritance only;
  no clause of either cluster's filed results uses the other.
- R7. SA (vii) (observables on disjoint modes commute iff one is even) as a derivation of ghost parity. It is
  the same graded-commutation algebra as KB (ii) but KB's content is nilpotency of the charge, not locality.
  Covered by L5; nothing further.
- R8. TA's doubling as a route to a far side of the horizon's edge for (H_E) (the whole generator against
  the exterior half). Tempting by analogy (HB: the half alone does not give quasi-freeness, the whole does;
  TA: nothing on the physical side depends on the extension). The analogy fails where it matters: HB's
  statements do depend on the far half (the cross-edge block), TA's physical-side conclusions do not.

## Collisions between maintainer changes proposed by different attackers

- C1. synthesis.premise-boundary-state-regular-at-the-edge (H_E)@1. HB: remove (H1) (for forms (a), (c) and
  the normality form). HA: restate scope (2) so that for collapse holes the premise is HA's theorem given
  (Had), (G), (S), (A), and split the assumes edge of (R)@5 by case. SA: (P)@3 assumes (H_E)@1, using only
  (H0), (H2). These collide on the version and on (H1): HA's route needs the class inside (Had), HB's deletes
  it. Compatible as ONE version 2: (H1) becomes a hypothesis of form (d) only; scope (2) cites HA; SA's
  derivation pins @2. See L1, L11.
- C2. singularity.p-univalence. SA: proved, assuming (H_E) and the window reading. HB (decision 3 of its
  first entity): (P) follows from (H0), (H2), (H3). Same direction, different hypotheses; take SA's.
- C3. singularity.q-joint-quasi-freeness-s-wave. HB: restate as a theorem given (H_E), the window reading
  and one new postulate for the weight clause, and correct the sentence "adopted as a consequence of". SA
  (link 2): the sentence on the parity automorphism at one period is a property of the discretisation.
  Compatible (L4): that sentence is the new postulate. Order matters: (Q) cites (P); do (P) first.
- C4. synthesis.krein-form-premise... (KF)@3 and the two stored free-charge results. KA: (K1), (K2) and the
  free sentence of (K4) leave the premise as "forced"; drop or repoint the assumes edges of the
  self-adjoint-charge and quartet-homotopy results. KB: the premise should say (K2) is a choice of
  presentation for free fields and needed from second order; positivity leaves (K4); both stored results get
  "nonzero null momentum" and a Reading sentence. "Forced" (KA, given (G)) and "a choice of presentation"
  (KB i) are both true and must appear together or the premise text will contradict one of the entities.
  Both ask for a new version of the same two stored entities with different edits: one version each, merged.
  KB's entities pin those results @4 and will need re-pinning after the merge (L6 a).
- C5. sheaf.tameness and its records. (a) TA: re-kind to an object with a new id and a tombstone. 43 store
  files cite \claimref{sheaf.tameness} in text (COUNTED), TB's two new entities and TA's own among them; a
  new id means repointing all of them. (b) TB decision (2) (cut the edge that makes every Kerr result hold
  given tameness) is unnecessary if (a) lands. (c) TA decision 7 and TB decision (3) both ask for a standing
  statement of how "first order" is read (TA: first order in r, order two in u = sqrt(r), entries smooth in
  the defining function; TB: first order in the defining function with entries smooth in its square root).
  These are the same convention said from two ends (L7); one sentence in note.sheaf.boundary-tameness-stated
  serves both, and that note is also where TA wants its clause (2) cited. (d) TA's proposed record text and
  its case table say of the Kerr ring "a pole, not a radical; not a wall" (the stored sentence). TB's Kerr
  entity corrects exactly that sentence for the corank-one profile (two tame annuli, corank two on the
  faces). TA's text must be amended before it is used. (e) TA (3c) and TB (ii)(a) prove the same instance
  (neutral massive centre with Lambda) in two gauges; both attackers recommend keeping both.
- C6. op.r-premises-external. HA and HB (first entity) both file against it and both propose text; SA's
  proposed new record for (P) carries a "still open" sentence that HA's result overtakes (L2).
- C7. Overlap, not conflict: SA (vi)(a) and SB (ii), (iii) state the same fact (the turn by 2 pi is the
  identity under the adjoint action; the grading is conjugation by a volume element). Cross-cite after
  acceptance; L3 gives the atom's instance (Ad(I_4)).
- C8. Literature from memory used by two attackers each: Bratteli and Robinson vol. 2 section 5.2 (SA:
  Example 5.2.21; HB: uniqueness of a Fock state, irreducibility); Duetsch and Fredenhagen 1999 (KA, KB).
  One look-up each; the keys BR2 and DutschFredenhagen1999 exist in store/references.yaml.
- C9. Labels. SA (pr.p-univalence) and TA (pr.tameness) each found that their extraction.open_problem label
  resolves to nothing. It is general: eleven pr.* labels on 21 entities, none in store/open_problems.yaml
  (COUNTED). One decision for all (create premise-target records, or drop the field), not two.

## What TA's re-kind does to everything else (COUNTED on stored edges)

Future cone of sheaf.tameness: 318 on my count (TA 315, RUN.md 324). Of the other targets' cones, the part
inside the tameness cone: (P) 123 of 186; (H_E) 103 of 171; (Q) 105 of 138; (KF) 65 of 82; slot module 144 of
280. 81 entities have tameness as their ONLY postulate and become premise-free. After the re-kind the
ranking of targets by cone is: slot module 280, (P) 186, (H_E) and the window reading 171 each, (Q) 138, (KF)
82. No filed result of S, H or K uses tameness in an argument; the effect on them is bookkeeping only (L6).
The re-kind is a change of kind, not of strength, as TA says; its soundness rests on TA's reading that no
dependant is applied to a non-tame degeneration (kill condition T1 not fired), which TB's two entities
support for the charged centre and the Kerr ring ("no stored result applies one there"). A referee should
spot-check TA's rows 5, 7 and 12 (compactness, two-sidedness, the shadow-wall wording).

## Synthesis: per target premise, the smallest maintainer change the filed results support

1. sheaf.tameness. Change the kind to a definition and move the 22 assumes edges to `about` (TA steps 1, 2).
   Smallest form: keep the id if the tooling allows a definition under it (43 text citations); otherwise
   tombstone. Accepting the doubling entity and pointing the boundary-tameness note at it is separate and
   optional for the re-kind. Not supported: any claim that the physical degenerations are tame beyond the
   stored instances plus TA (3) (Painleve-Gullstrand class, Lambda of either sign). Charged centre and Kerr
   faces are not tame (TB) and are not used.
2. standard-model.slot-module-hypothesis (fermionic-slots clause). No change to the premise. Append SB's
   paragraph to op.hypothesis-s (the spin route is closed; statistics stays a consequence of (G) and CPT
   closure). SB's entity should first drop or justify the pin that puts the hypothesis in its own past cone.
3. singularity.p-univalence. Version 3, status proved, one derivation using SA's entity and assuming (H_E)
   (clauses (H0), (H2) only) and the window reading ((W1), (W3)), statement scoped to stationary and
   late-time states. This costs nothing for the 8 direct dependants already in (H_E)'s cone (144 of the 186
   cone entities). For the other 4 direct dependants (descent-lift.imported-descent-modes-univalence-
   supplied-class, singularity.ascended-marginals-are-diagonal, synthesis.de-sitter-temperature-frozen-point-
   norm, synthesis.de-sitter-temperature-mirror-and-status; 42 cone entities) the swap would replace one
   postulate by two that do not fit them (wrong horizon, or no horizon): they need a scoped namesake
   postulate ("the supplied class is even"), which is what (P) is for them today. Collapse holes: L2 suggests
   the same conclusion without (Had), not yet written.
4. synthesis.premise-boundary-state-regular-at-the-edge (H_E). Version 2: (H1) is no longer a standing
   clause; it is a hypothesis of form (d) of (H3) only (HB's first entity, clauses (i), (iii)). Scope (2):
   for holes formed by collapse the premise, read on modes scaled into the crossing, is HA's theorem given
   (Had), (G), (S), (A). The premise does not become a theorem: (H0), (H2), (H3) remain for the eternal hole;
   for collapse it is traded for (Had) plus the gauge-covariance hypothesis (G), which the store asserts and
   holds no result for, and two hypotheses on the collapse field. HB's strength remark stands: the edge
   condition is as strong as before.
5. singularity.q-joint-quasi-freeness-s-wave. The state clause is a theorem given (H_E) and the window
   reading (HB's split entity, clause (i), an assembly of stored clauses). The weight clause is independent
   of those hypotheses (kill condition H2 fired) and is exactly one datum: the array's phase flow at real
   Killing time 2 pi/kappa is the grading (L4). Smallest change: version 4 with the two clauses separated,
   the first marked derived, the second kept as the premise's whole content, and the sentence "adopted as a
   consequence of" corrected. Moving the weight clause to a postulate of its own, so that (Q) becomes proved
   given it, is the cleaner form and is maintainer-only. 50 of (Q)'s 138 cone entities lie outside (H_E)'s
   cone (3 of its 9 direct dependants: dark-energy.imported-s-wave-current-algebra,
   hawking.imported-s-wave-bosonic-sector, singularity.bosonisation-bridge-s-wave-sector); for them the
   restated (Q) adds (H_E) and the window reading, so check those three before choosing the cleaner form.
6. synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (KF). Version 4: (K1), (K2) and
   the free sentence of (K4) leave the premise for free fields (KA: forced given covariance, gauge exactness
   and the stored photon's energy; KB (i): the ghost pair is optional for free fields; KB (ii): its odd
   parity is forced, so "odd" need not be assumed). Positivity leaves (K4) as a separate item (KB's rank and
   deformation entity; KA's independent derivation agrees): what stays premised is (K3) and the existence,
   order by order, of a nilpotent Krein-self-adjoint charge commuting with the scattering operator, with
   covariant propagators in loops. Edges: the self-adjoint-charge and quartet-homotopy results stop assuming
   (KF) (repoint to KA's entity); the stored interacting spin-statistics result is a third candidate (L5 b).
   The loop results keep their edges, to the narrower premise. Do the edge change before accepting KB's two
   entities, or they are recorded as holding given the premise they dissect (L6 a).

Order that avoids rework: tameness re-kind; (KF) split and edges, then KB's pins; (H_E)@2; (P)@3 pinning
(H_E)@2; (Q)@4 pinning (P)@3; records last (C6, C9).
