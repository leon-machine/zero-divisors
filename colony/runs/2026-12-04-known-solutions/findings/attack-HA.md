# Attack HA (constructive), cluster H: the horizon state from the Hadamard condition

Targets: op.r-premises-external, op.null-positivity-curved-horizons. Assignment: make (H_E) a theorem
given the Hadamard condition as a named hypothesis (or (HD)), stationarity for the eternal hole and the
collapse route for collapse holes; discharge (G) as a stored result, by proof; import what is needed.

## State of the store at the start (direct lookups)
- (H_E) v2 is a postulate. Eternal hole: (H0) Killing flow = carrier's boost is an argued hypothesis (the
  stored computation sits in a result whose cone holds (N+)); (H2) stationarity is asserted; (H3)(d) is "a
  conditional, no gravitational field on a neighbourhood of the bifurcation surface being stored".
- Collapse: carried-between-sheets theorem gives the double limit per channel given (Had), (G), (S), (A).
  (G) has three assertions: (G1) the conclusion of (HS)(b), stated in a gauge with h(x0) = 1, holds in every
  displacement gauge; (G2) the generator field does not depend on the rotation gauge ("Lambda_k Phi goes to
  Lambda_{RkR~}(R Phi), same flux density"); (G3) between the Painleve-Gullstrand and static gauges of the
  exterior the induced map on profiles does not depend on the radius.
- (HD) reaches collapse holes (through the propagation Fact) and does not reach the eternal hole.

## Routes
R1 (the problem's own). Prove (G) directly; construct a gravitational field on one flat chart that is
   smooth and invertible on a neighbourhood of the bifurcation sphere (Kruskal-type gauge), compute the
   Killing flow on the horizon generators there, and assemble (H_E) from the stored eternal-hole theorem
   (form (d)) and the stored collapse theorem. Delivers: (H_E) for the Dirac field as a theorem given
   "Killing-invariant gauge-invariant quasi-free Hadamard state" (eternal) or (Had), (S), (A) (collapse).
   Needs: nothing outside the store except standard covariance of the Hadamard condition. Fails if H1 fires.
R2 (import route). Take the standard theorems as Facts: Kay-Wald (stored, scalar), existence of the
   Hartle-Hawking-Israel state (Sanders 2015; Gerard 2021, scalar; from memory, to verify), Fredenhagen-Haag
   1990 (collapse, scalar). Delivers the standard statement, but for the scalar field and not on the store's
   carrier (generator CAR algebra of the Dirac field). Useful as non-vacuity (existence) and as prior art.
R3 (own). State the generator field invariantly: on a null direction k the canonical component is the class
   of psi modulo the kernel of left multiplication by k, with the flux form q_k(psi) = J_psi . k; every
   projector t k / (2 t.k) picks a representative. Gauge covariance is then structural, and the only analytic
   point is that "null vacuum plus bounded" is stable under smooth fibre isometries.
Choice: R1 carried by R3 for (G), with R2 used only for existence (non-vacuity) and provenance.

## Kill conditions (registered before computing)
- H1 (RUN.md): the standard results need a hypothesis the store cannot supply (a global Kruskal extension,
  smoothness the fields lack). Then the residue is that hypothesis.
- KG: (G) is false or unprovable if (a) the conclusion of (HS)(b) is tied to one trivialisation of the fibre
  along the generator and is not stable under a smooth change of it, or (b) the map between the canonical
  components in the Painleve-Gullstrand and static gauges depends on the radius.
- KE: no gauge of the Schwarzschild field on one flat chart is smooth and invertible on a neighbourhood of
  the bifurcation sphere; or the Killing flow there does not act on a generator as the weight-1/2 dilation
  of an affine parameter about the edge with trivial action on the fibre.
- KV: no Killing-invariant Hadamard state of the Dirac field on the extended field is known to exist
  (then the eternal theorem is a uniqueness statement only, and that is said).

(Results below are filled in as they are obtained.)

## Continuation (second HA agent, Claude Opus 5.5, after the first stopped at its usage limit)
Plan above judged sound and continued. The draft check for (G) (store/claims/synthesis.gauge-covariance-of-the-
generator-field-and-of-the-hadamard-scaling-limit/check.py) runs clean (5 functions). Work order:
1. Entity 1: (G) proved (R3), entity.md and proof-main.tex written around the existing check.
2. Entity 2: the eternal hole in a Kruskal-type gauge on one flat chart near the bifurcation sphere (KE),
   (H0) computed there with no premise in the cone, and (H$_E$) assembled as a theorem given the Hadamard
   hypothesis (form (d)) and stationarity; the collapse case assembled from the stored collapse theorem with
   (G) now discharged (residue (Had), (S), (A)).
3. Literature: verify Kay-Wald 1991 (stored Fact), and the existence literature for an HHI-type state of the
   Dirac field (KV) before deciding any import.

## Results so far (labelled)
- (G) PROVED: entity synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit (v1,
  status proved). Clauses: (i) class generator field E_k = even/ker(k.), norm half the flux density, both stored
  projectors are representatives (computed); (ii) rotation gauge = smooth fibre unitary (computed); (iii)
  displacement leaves the class field unchanged, hb(x0) = 1 by an affine displacement (computed); (iv) HS(b) in
  every gauge (proved, from (iii) and the covariance of the Hadamard condition); (v) the form W0 + bounded +
  smooth is stable under C^1 fibre unitaries (computed); (vi) PG/static: radial boost acts as the identity on
  flux-normalised profiles at every radius (computed at two radii); (vii) covariance of the Dirac operator
  (computed). KG not fired. lint 0/0, checkone 6/6; mutants running.
- KE NOT FIRED (worked out, check being written): the whole Kruskal extension (r > 0) sits on ONE flat chart in
  GTG, labels t = T, rho = rho_0 exp(X/rho_0), angles; hb^{-1} = sqrt(F) on (e_t, rho_0/rho e_rho), r/rho on the
  sphere; smooth and invertible on flat spacetime minus the origin worldline. The store's "the whole generator
  through the edge lies beyond one flat chart" is not so in this gauge. The Killing flow is a displacement
  followed by a radial-boost rotation gauge; on U = 0 it acts on the class generator field exactly as the
  weight-1/2 dilation beta_t, trivially on K: (H0) with no premise in the cone.
- New (argued, being written into entity 2): the CAR of the generator field on the WHOLE horizon U = 0 follows
  from the local CAR at the edge (HS(b)) and the Killing flow, which dilates any compactly supported profile into
  the edge; so the flux trace of U = 0 is isometric and the restricted state is a state of the carrier.
- KV FIRED IN PART: no rigorous existence of a Killing-invariant Hadamard state of the Dirac field across the
  bifurcation sphere found. Looked up: Sanders 2015 (arXiv:1310.5537, LMP, scalar field only, existence of HHI
  state, Hadamard); Gerard-Hafner-Wrochna arXiv:2008.10995 (Unruh state, massless Dirac, slowly rotating Kerr,
  Hadamard on exterior union interior; not across the bifurcation sphere; relevant to collapse, HB's side);
  Pinamonti-Sanders-Verch arXiv:1806.02124 (no-go, KMS vs microlocal where Killing field spacelike). So the
  eternal theorem is conditional on (Had-K) + (Stat), existence for Dirac open.

## Filed entities (status, gates in the section "Gates")
1. synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit v1, proved. (G) of both
   stored collapse theorems is its clauses (ii), (iv), (v), (vi). PROVED (proof) and COMPUTED (6 exact checks).
2. synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge v1, proved (a conditional
   theorem, hypotheses (Had-K), (Stat) named in title and statement). Clauses: (i) the Kruskal field on one flat
   chart (computed; the exterior identification argued from the metric reading plus the rotor lift); (ii) Killing
   flow = displacement + radial-boost gauge change (computed); (iii) (H0) premise-free (computed); (iv) the CAR of
   the class generator field on the whole horizon U = 0, from the local CAR at the edge transported by the Killing
   flow (proved); (v) (H_E) for the eternal hole given (Had-K) and (Stat), hence the null vacuum on N and KMS at
   8 pi M outside (proved, by the stored eternal theorem); (vi) collapse holes: (H_E) in the scope-(2) reading
   given (Had), (S), (A) only (assembly).
No imported entities created (none needed: the stored imported Facts suffice; the existence literature is
scalar-only or does not cover the bifurcation sphere, so nothing to import for KV).

## Kill conditions
- KG: not fired. KE: not fired (stronger than asked: one chart for the whole r > 0 region). KV: fired in part
  (existence of a stationary Hadamard Dirac state across the bifurcation sphere unknown; scalar case Sanders 2015).
- H1 (RUN.md): not fired for the eternal-hole geometry (the global Kruskal extension is now a stored field and
  all smoothness is supplied); for collapse holes the residue is (S), (A) (HB's side) and (Had).

## Unexpected links
- The CAR on the whole Killing horizon (clause (iv) of entity 2) is an (Iso) result obtained by symmetry: the
  Killing flow dilates every profile into the edge, where the local CAR (causal-propagator theorem (ii) via HS(b))
  holds. HB needs (Iso) on the ingoing sheets of a collapse hole for its lower bound; the argument does not
  transfer there, because the sheets carry no symmetry that dilates profiles into a point where the local CAR
  is known, and a collapse hole has no bifurcation sphere. Recorded as a lead only.
- Entity 1 clause (i): the store's two projector conventions (n k/2 and e_0 k/(2 k.e_0)) and the norm of the
  restriction theorem's Step 2 (implicitly (k.e_0) times the e_0-norm) are one object, the class field with norm
  half the flux density. Relevant to every entity that writes V_Lambda.
- HB plans to import Gerard-Stoskopf (existence of pure Hadamard states of Dirac fields on globally hyperbolic
  spin spacetimes): that gives (Had-K) without (Stat) on the Kruskal field; it does not give (Stat).

## Proposed text for the open-problem record (op.r-premises-external, an addition to "known")
(4 December, known solutions.) The standard solution is now in the store for the eternal hole, for the Dirac
field, as a conditional theorem: in a Kruskal gauge that puts the whole extended Schwarzschild field (r > 0) on
one flat chart, the Killing flow is a displacement composed with a radial boost of the rotation gauge and acts on
the horizon's generator field exactly as the carrier's boost, so (H0) holds with no premise; the generator
anticommutation relations at the bifurcation sphere spread along the whole horizon; and for every stationary
gauge-invariant quasi-free Hadamard state the boundary-mode state satisfies (H_E), hence is the null vacuum on
the horizon and the continuum I-state at 8 pi M outside
(\claimref{synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge}). The gauge
hypothesis (G) of the collapse route is a theorem
(\claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}), so for collapse
holes the premise in the scaling-limit reading rests on (Had), (S), (A). What remains for the eternal hole is the
state: that the series' state is stationary and Hadamard near the bifurcation sphere, and (not found in the
literature for the Dirac field) that such a state exists; for the scalar field existence is Sanders' theorem.

## What would make the target premise a theorem (the maintainer's change, exactly)
(H_E) is a premise about the series' state, so it becomes a theorem only given a premise of the same kind. The
exact change: (H_E) v3 keeps status postulate but its scope (1) reads "for the eternal hole, (H0) is a theorem
(entity 2 (iii)) and (H2), (H3) hold for the restriction of every state with (Had-K) and (Stat) (entity 2 (v))",
and scope (2) drops (G). If Leon adopts (HD) in a form that reaches the eternal hole (the series' state on the
Kruskal field is gauge-invariant quasi-free Hadamard near the bifurcation sphere) together with a stationarity
premise (the late-time state of the eternal hole is invariant under the Killing flow), then (H_E) for the eternal
hole is derived from those two (entity 2 (v)) and can be retired to a theorem for that case; (HD) alone does not
suffice (it gives no stationarity, and a Hadamard state need not be stationary). Optionally, hypothesis (E0) of
synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge is discharged by
entity 2 (iii) (a pin added in a restatement).

## Decisions for Leon
1. Whether hypothesis (G) is deleted from synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-
   hole and synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets (version 2 of
   each, pinning entity 1). Recommendation: yes.
2. Whether (H_E) v3 is restated as above (scope (1): eternal hole traded for (Had-K) + (Stat); remove "the whole
   generator lies beyond one flat chart"; scope (2): drop (G)). Recommendation: yes.
3. Whether to adopt a stationarity premise for the eternal hole's late-time state (with (HD) extended to the
   Kruskal field), which would make (H_E) on the eternal hole a theorem. Recommendation: not yet; the existence of
   such a Dirac state is not established (KV), and the eternal hole is an idealisation; keep (H_E) as the premise
   with its content now stated as these two hypotheses.
4. Whether the Kruskal field (entity 2 (i)) is stored as an object for reuse. Recommendation: yes, it is the only
   stored field covering a bifurcation surface.
5. Imports: none created. Literature cited as prior art and looked up this session: Sanders 2015 (arXiv:1310.5537),
   Gerard-Hafner-Wrochna (arXiv:2008.10995), Pinamonti-Sanders-Verch (arXiv:1806.02124). Cited from memory, not
   imported: Kruskal 1960, Szekeres 1960, Hawking-Ellis 1973 Sec. 5.5 (global hyperbolicity), LDG1998 (spinor
   gauge laws, rederived), Hormander Thm 8.2.4.

## Gates (lock 0)
- entity 1: lint 0 errors 0 warnings; checkone 6/6; mutants all ok (W413 on the displacement check fixed by
  pinning one computed instance); check4 0 errors, 0 findings, exit 0.
- entity 2: lint 0/0; checkone 5/5; mutants all ok after pinning exact fingerprints (sums of the computed values)
  in four checks (first run gave W413 on four); check4 0 errors, 0 findings, exit 0.
Status: done; nothing left running.
