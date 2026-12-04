# attack-CB (cluster C, angle B: cross-pollinating and adversarial)

Targets: op.kerr-ring, op.cauchy-horizon-transport, op.generic-weighted-limit.
Status of this file: PRE-REGISTRATION (written before any computation or literature lookup). Updated below as work proceeds.

## Orientation (direct lookups done)
- Records read in full: op.kerr-ring, op.cauchy-horizon-transport, op.generic-weighted-limit.
- Stored entities read: interior.filtration-cauchy-horizon-read-literature v7, interior.imported-mass-inflation-stability v3,
  synthesis.tractor-transport-weak-null-crossing v5, synthesis.crossing-transport-tipler-threshold-sharp v5,
  synthesis.charged-vaidya-cauchy-horizon-tractor-threshold, the Hollands-Wald-Zahn import.

## Routes (op.cauchy-horizon-transport)
R1 (the record's own first attack item, sharpened). Spherically symmetric Einstein-Maxwell-scalar field. In double-null
   labels the parallel frame along an outgoing radial null ray is explicit and needs only continuity of r and of the
   lapse function, not integrable Christoffel symbols. The Schouten map along the ray is (d phi/ds)^2 times a rank-one
   null piece plus a remainder; Raychaudhuri (r'' = -r phi'^2 in the affine parameter) should give the Tipler condition
   for free and turn the L^1 condition into "dr/ds bounded", that is, "the Hawking mass stays bounded along the ray".
   Delivers: tractor transport across the horizon along such a ray is unique iff there is no mass inflation on it;
   with the rigorous generic blow-up theorem imported, the generic case is the nilpotent-slot divergence with
   Levi-Civita transport surviving. Needs: (a) a verified literature statement of generic blow-up in the right form
   (an integral of (d_V phi)^2 in a coordinate where the metric is continuous, or blow-up of the Hawking mass);
   (b) boundedness of d_u phi and integrability of d_V phi along the ray for the remainder. Fails if (a) is only C^2
   inextendibility without the integral statement, or if (b) is not in the source.
R2 (from another subject: the quantum stress import). Hollands-Wald-Zahn give <T_VV> ~ C/V^2 in the affine parameter:
   exactly the edge profile of the sharp-threshold theorem (clause 3), the Tipler-strong case (c). Delivers at most an
   argued reading (an expectation value is not a classical Schouten map; sign of C decides crushed/unbounded). Not filed
   unless R1 dies.
R3 (own, adversarial). Audit every stored Cauchy-horizon statement against the rigorous literature as actually stated:
   Dafermos-Luk (is C^0 stability conditional on exterior stability?), Luk-Oh (is "Christoffel symbols not L^2" what is
   proved, or C^2 inextendibility?), the "L^1_loc Christoffel" remark attributed to Dafermos from memory, the
   Cameron-Sbierski preprint id, one-ended collapse (Van de Moortel: breakdown of weak null singularities), Lambda > 0
   and AdS cases where the instability results go the other way (Cardoso et al; Kehle), Sbierski's linearised Kerr
   instability and Lipschitz inextendibility. Delivers corrections to records and Facts as decisions for Leon.

Choice: R1 as the filed result if its literature inputs verify; R3 in parallel (it is the assigned attack). R2 as a note.

## Kill conditions (registered before computing)
- C1 (the run's): a stored result about the Cauchy horizon assumes a regularity the rigorous results refute.
  Operational form: for each stored hypothesis ("continuous derived metric", "D-transport extends continuously",
  "no surface layer", "Schouten rank-one null plus integrable remainder", "finite Tipler integral") find whether the
  rigorous generic result contradicts it in the class the record names. Fired if any one is contradicted generically.
- K-R1a: the Schouten remainder R along the outgoing ray is not integrable in the generic class (then the stored
  crossing theorem does not apply and R1 is dead as a theorem).
- K-R1b: the verified source does not give non-integrability of (d phi/ds)^2 (or mass blow-up) for a generic class;
  then R1 is filed only as the conditional equivalence, with the generic clause a named hypothesis.
- K-R1c: my equivalence "L^1 iff dr/ds bounded iff Hawking mass bounded" fails an exact test on an explicit field
  (to be tested on charged Vaidya-type or self-similar exact data before filing).
- K-ring: under generic perturbation the ring is not in the maximal development at all (the whole future boundary is
  the Cauchy horizon in the two-ended case); then the op.kerr-ring results are statements about the exact Kerr
  extension only, and the record's "Kerr is the generic astrophysical hole" motivation does not reach the ring.

## Routes (op.kerr-ring, op.generic-weighted-limit): adversarial reading only, see R3 and K-ring; leads listed under
"Unexpected links" as found.

(sections "Unexpected links", "Proposed text for the open-problem record", "What would make the target premise a
theorem", "Decisions for Leon" follow at the end, filled in as results arrive)

## Update 1 (continuation, Claude Opus 5.5; the pre-registration above was drafted on Claude Fable 5.2)

### Literature verified this session (WebFetch)
- Luk-Oh I, arXiv:1702.05715 (Ann. of Math. 190 (2019)). Abstract: C^2 formulation of SCC for two-ended EMS data
  in spherical symmetry, under an L^2-averaged polynomial lower bound of the scalar field along each event horizon.
  Body: Theorem 5.1 (C^0 extension in (u,V), CH+ = {V = 1}; pointwise bounds |d_v phi| <= C v^{-s},
  |d_u phi| <= C|u|^{-s} near CH, with s > 2 in Thms 5.4, 5.5); Theorem 5.5: Omega^2, r, phi extend continuously to
  CH+_1 minus its endpoint, and under the lower bound (5.15) on H+_1, for each u < u_{CH+_1},
  int_0^1 (d_V phi)^2/Omega^2 dV = infinity (5.18) and lim_{V->1} d_V r/Omega^2 = -infinity (5.19); Theorem 5.7:
  C^2 future-inextendible. Remark 1.10: the paper does NOT prove Hawking-mass blow-up (Dafermos's Thm 1.9 does,
  under a pointwise lower bound). Appendix C: in their C^0 extension the Christoffel symbols fail to be L^p_loc for
  every p > 1 (from the paper's own outline; Appendix C itself not read: the fetch truncated).
- Cameron-Sbierski, arXiv:2609.05167 (7 Sep 2026). Thm 1.1: blow-up of int inf_u |d_v r|^s excludes strongly
  spherically symmetric C^0 cap W^{1,s}_loc extensions, s > 1; Lemma 1.2: pointwise blow-up of d_v r (with
  d_u r < -c) excludes C^{0,1}_loc ones; Cor 4.1 (Reissner-Nordstrom-Vaidya), Cor 4.2 (DLO = Dafermos-Luk-Oh
  spacetimes, sketch). Intro: Dafermos's extension has Christoffel symbols in L^1_loc and in no L^s_loc, s > 1; "the
  Hawking mass remains uniformly bounded at the weak null singularity of the Reissner-Nordstrom-Vaidya spacetime";
  for DLO, d_u r extends continuously with d_u r < 0; Luk-Oh's C^2 result is not restricted to spherically symmetric
  extensions; Sbierski strengthened it to C^{0,1}; no L^2-Christoffel inextendibility was known before them.
- Dafermos-Luk, arXiv:1710.01722: from interior data near Kerr, the maximal Cauchy evolution extends across a
  non-trivial piece of Cauchy horizon with C^0 metric; conditional on Kerr exterior stability for the full
  problem; the abstract says nothing about the two-ended global boundary. So K-ring is NOT settled by this abstract.
- Hollands-Wald-Zahn, arXiv:1912.06047: T_VV ~ C/V^2 along a radial null geodesic crossing the RNdS Cauchy horizon
  transversally, V affine, C state-independent, generically nonzero; "sufficient to turn the Cauchy horizon into a
  strong curvature singularity" (their reading). Already imported in the store
  (synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon@1).

### Attack findings so far (adversarial, on the records and on CA's plan)
A1 (record misreading, op.cauchy-horizon-transport "known"). "The L^1 threshold matches the optimal extendibility
   class of weak null singularities: ... Christoffel symbols in L^1_loc" conflates two L^1 conditions: the tractor
   threshold is L^1 of the SCHOUTEN tensor along the curve (one derivative above the connection), the extendibility
   class is L^1 of the CHRISTOFFEL symbols. In spherical symmetry, along an outgoing radial null ray, Raychaudhuri gives
   r'' = Sch(k,k) r (store sign), so int|Sch(k,k)| ds < infinity iff dr/ds has a finite limit iff d_V r/Omega^2 stays
   bounded: the tractor threshold is the LIPSCHITZ threshold of the area radius along the ray (Cameron-Sbierski's
   Lemma 1.2 class), not the L^1-Christoffel class. Dafermos's L^1 extensions are generically on the failing side
   (Luk-Oh (5.19)). (argued, short computation; verified literature)
A2 (against CA's R2 "unique iff Hawking mass bounded"). The step from "dr/ds bounded" to "Hawking mass bounded" uses
   1 - 2m/r + e^2/r^2 = -4 d_u r d_V r/Omega^2 and needs d_u r bounded away from 0 at the crossing. Counter-model
   in the store already: the charged Vaidya field (synthesis.charged-vaidya-cauchy-horizon-tractor-threshold@2) has
   bounded Hawking mass m(v) -> m_inf, yet for Price tails m' ~ v^{-p} its clause (4) gives F = infinity, transport
   non-unique (and Cameron-Sbierski state the RNV Hawking mass stays bounded). On the RNV Cauchy horizon r = r_-
   is constant, so d_u r = 0 there. So the Hawking-mass reading is false in general; true where d_u r < -c (DLO, per
   Cameron-Sbierski). Also: Luk-Oh do NOT prove mass inflation (their Remark 1.10); the generic input is (5.18)/(5.19),
   which is directly int|Sch(k,k)| ds = infinity, no mass statement needed. (computed from stored results; verified)
A3 (filtration entity interior.filtration-cauchy-horizon-read-literature v7, clause 2): "connection-level structure,
   the rotation-gauge field Omega ... and the tractor connection alike, generically fails: proved in spherical
   symmetry". Overstated for Omega: Dafermos's extension has Christoffel symbols in L^1_loc (Cameron-Sbierski intro),
   and along outgoing radial null rays the D-parallel frame is explicit, {Omega^{-2} d_V (up to constant), d_u,
   r^{-1} e_A}, continuous whenever Omega and r are continuous and positive (Luk-Oh Thm 5.5): Levi-Civita
   TRANSPORT extends; only L^p, p > 1, integrability of the components fails. The tractor transport fails (A1). So
   the imports give a strict separation (Levi-Civita transport survives, tractor transport does not), which the
   entity says is "not among the imports". Correction for Leon (restatement of clause 2), not filed (cannot edit).
A4 (Fact interior.imported-mass-inflation-stability v3 (ii')): "generically its Christoffel symbols fail to be locally
   square-integrable", attributed to Luk-Oh. Supported for Luk-Oh's own C^0 extension (their Appendix C, from their
   outline) and for every strongly spherically symmetric extension only by Cameron-Sbierski 2026; for arbitrary
   extensions it is Christodoulou's formulation, open (Cameron-Sbierski: no L^2-level result was available before
   them). Decision for Leon: add Cameron-Sbierski to provenance and scope (ii') to spherically symmetric extensions.
A5 (kill condition C1, run's). Not fired classically: no stored Cauchy-horizon theorem assumes, in the generic class,
   a regularity Luk-Oh refute; the crossing theorems are conditional and their approach-side hypotheses (continuous
   D-transport, Tipler finiteness: r -> r_CH > 0, remainder integrable: s > 2 gives d_V phi in L^1 and d_u phi bounded)
   hold in the DLO class; what fails there is exactly int|S| (the divergent branch). It fires SEMICLASSICALLY for the
   stored uniqueness branch: the charged Vaidya clause (4) with Lambda > 0, beta > 1/2 (unique transport) assumes the
   classical Schouten profile t^{2beta-2}; the Hadamard stress C/V^2 of Hollands-Wald-Zahn dominates it at every beta
   and is Tipler-strong. See the filed entity below.

### Choice of the filed result (changed from the pre-registration, to avoid duplicating CA)
CA's R2 (area radius solves the removal equation, the DLO class by import) is my old R1: CA files it. CB files instead:
  synthesis.scale-slot-of-tractor-transport-on-null-crossings-and-the-semiclassical-rnds-horizon (working id)
  (1) along ANY null free-fall worldline of ANY gravitational field the scale slot obeys sigma'' = Sch(k,k) sigma,
      with no hypothesis on the other components of Sch(k) (the sharp theorem needs pure radiation, R = 0, the
      crossing theorem an integrable remainder);
  (2) the trichotomy for sigma from Sch(k,k) alone;
  (3) on the RNdS radial null crossing, under the named hypothesis (SC) (the null-null component of the semiclassical
      field equation along the background ray), with the stored HWZ Fact: Sch(k,k) ~ -4 pi C/V^2, case (c), the
      scale slot of no parallel tractor has a finite nonzero limit, whatever the classical tail; the classical
      background has Sch(k,k) = 0 exactly along radial null rays (Vaidya clause (1) with m' = 0).
Kill conditions for this entity (registered before computing):
  K-CB1: sigma'' = Sch(k,k) sigma fails as a row identity of the stored transport matrix for a non-pure-radiation
         Sch(k) (then (1) is false and only the sharp theorem's R = 0 case stands);
  K-CB2: the classical RNdS Sch(k,k) along a radial null ray is not zero (then (3) must compare two terms);
  K-CB3: (SC) cannot be stated without fixing the backreacted field (then (3) is filed as argued only, or dropped).
No new imports needed (HWZ already stored).

## Update 2: what was established and filed
Filed: store/claims/synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon (v1,
status proved, transport-absent, open_problem op.cauchy-horizon-transport). No new imports.
- (i) PROVED + computed (exact, Cl(2,4)): along any null free-fall worldline of any field, sigma' = k.mu and
  sigma'' = q sigma, q = k.Sch(k), with no hypothesis on the rest of Sch(k); the removal equation's solutions are
  exactly the scale components of parallel tractors (when R.k = 0, as in every stored spherical instance). For
  timelike tangents sigma'' = q sigma - Q(k) rho (not closed). K-CB1 not fired.
- (ii) PROVED: trichotomy for sigma from q alone (no parallel conormal, no integrable remainder, no continuity of
  D-transport, no surface-layer hypothesis; sigma and k.mu are frame-independent).
- (iii) PROVED: t^2 q -> -kappa != 0 gives case (c); exact Euler solutions.
- (iv) PROVED given the stored HWZ Fact and the named hypothesis (SC): classical RNdS radial null rays have q = 0
  exactly (K-CB2 not fired); under (SC) t^2 q -> -4 pi C, case (c) for every Hadamard state when C != 0, and every
  classical exponential tail of the stored charged Vaidya result (t^2 q ~ t^{2 beta} -> 0) is dominated, including
  the beta > 1/2 uniqueness branch. K-CB3: (SC) stated as a hypothesis on the field along the ray; existence of a
  backreacted solution meeting it NOT claimed.
Gates (lock /tmp/gate-1.lock): tp.lint 0 errors 0 warnings; tp.checkone 4/4 pass; check4 0 errors 0 findings
(after pinning computed values to clear an initial W413); tp.mutants: every function "ok" (1 to 3 of 8 sampled
perturbations survive, all in sample data on which the identities hold for every value).

## Attack on CA (read attack-CA.md at midpoint and before filing; CA filed
## synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon and the import
## synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry)
- No duplication: CA's entity is the area radius as removal function and the Dafermos-class crossing; mine is the
  scale slot for arbitrary fields and the semiclassical RNdS branch. They compose: by CB (i), CA's (ii) says the
  area radius r is the scale component of a parallel tractor along the outgoing ray, and CA's (v)(2) is CB (ii)
  applied to sigma = r.
- CA-1 (scope of the Hawking-mass equivalence, clause (v)(3) and one-liner). Correct inside Dafermos's class because
  the imported clause (b) gives l(r) a finite negative limit. It is false outside it: the stored charged Vaidya field
  has bounded Hawking mass while Price tails give F = infinity (non-unique transport); Cameron-Sbierski
  (arXiv:2609.05167) state the RNV Hawking mass stays bounded; there l(r) -> 0 at the horizon (r = r_- on it). The
  one-liner's "transport is unique iff the Hawking mass stays bounded on the ray" should keep "on Dafermos's
  scalar-field Cauchy horizon" attached (it does now); a referee should check the lay level does not generalise it.
- CA-2 (genericity, clause (vi)). CA's failure branch rests on Dafermos's pointwise lower bound (Fact (d)). The generic
  input is in Luk-Oh I (arXiv:1702.05715), Theorem 5.5, (5.18): for each u < u_CH, int_0^1 (d_V phi)^2/Omega^2 dV =
  infinity under the L^2-averaged lower bound (5.15) on the event horizon, which Luk-Oh II shows is generic; with
  Omega continuous and positive that is CA's condition (4) failing, so (1) to (4) fail on every such ray WITHOUT any
  mass-inflation statement (Luk-Oh's Remark 1.10 says they do not prove Hawking-mass blow-up). Suggested fix (CA's or
  the maintainer's): import Luk-Oh I Theorem 5.1 (C^0 extension, bounds with s > 2) and Theorem 5.5 as one Fact and
  add the generic clause. CA's own note (line 90-91 of its entity) already flags the averaged-versus-pointwise gap.
- CA-3 (minor). Clause (vi)'s continuation hypotheses are on the far side and are not constructed (CA says so). With
  CB (ii) the scale-slot statement of the failure branch needs none of them.

## Unexpected links
- Cluster H to cluster C: synthesis.hadamard-deposit-premise (HD) gives a Hadamard state "on every later field ...
  up to any Cauchy horizon"; with the stored HWZ Fact and CB (iv), a Hadamard deposit's own semiclassical stress (under
  (SC)) stops the scale slot of the transport at an RNdS Cauchy horizon whatever the deposited state. So the deposit
  chain and the transport cannot both be continued across that horizon semiclassically.
- The tractor threshold along outgoing radial rays is the Lipschitz threshold of the area radius (r' bounded), the
  class of Cameron-Sbierski's Lemma 1.2, not the L^1-Christoffel class of Dafermos's extensions (finding A1).
- Ringstrom, The Bianchi IX attractor (arXiv:gr-qc/0006035, Ann. Henri Poincare 2 (2001); abstract read): generic
  Bianchi IX solutions approach the closure of the vacuum type II orbits, and for every class A spacetime except the
  vacuum Taub type some curvature invariant is unbounded along incomplete inextendible causal geodesics. This
  supports the op.generic-weighted-limit record's argued dichotomy (curvature blow-up against a Taub-NUT Cauchy
  horizon) for vacuum Bianchi IX; CA owns that record; the alpha-limit statement CA's KC-G1 needs is not in the
  abstract (unverified).
- Kerr: quantum fluxes at the inner horizon of Kerr (Zilberman, Casals, Ori, Ottewill and others, from memory, NOT
  looked up) would give the Kerr analogue of CB (iv); and in vacuum q = k.Sch(k) = (Lambda/6) Q(k) = 0, so classically
  the scale slot never sees the Kerr Cauchy horizon (consistent with clause (4) of the crossing theorem).

## Kill conditions
- C1 (run's): NOT fired classically (A5 above). Fired semiclassically, conditionally on (SC), against the beta > 1/2
  uniqueness branch of synthesis.charged-vaidya-cauchy-horizon-tractor-threshold (Lambda > 0 reading): that branch
  holds only for the classical Schouten profile.
- K-R1a/b/c (pre-registered for my old R1, now CA's route): K-R1a not fired (remainder integrable in Dafermos's class,
  CA's (v); in Luk-Oh's class by their s > 2 bounds); K-R1b not fired for Luk-Oh (5.18) (it is exactly the
  non-integrability); K-R1c FIRED in its general form: "L^1 iff Hawking mass bounded" fails on the stored charged
  Vaidya field (A2/CA-1); it holds only where l(r) has a finite nonzero limit.
- K-ring: undecided. The Dafermos-Luk abstract (arXiv:1710.01722, read) gives a C^0 extension across a non-trivial
  piece of Cauchy horizon from interior data, conditional on exterior stability for the full problem, and says
  nothing about the global two-ended boundary; whether the whole boundary is null for two-ended perturbations (so the
  ring is never in the maximal development) is cited from memory only. The record's argued reading (ring invariants
  are statements about exact Kerr's maximal extension) stands as argued; C^0 extensions beyond a Cauchy horizon are
  not unique, which is enough for that reading.
- K-CB1, K-CB2, K-CB3: not fired (see Update 2).

## Proposed text for the open-problem record (op.cauchy-horizon-transport, to append to "known")
"(4 December.) The scale slot needs none of the crossing hypotheses: along any null free-fall worldline the scale
component of a parallel tractor obeys sigma'' = (k . Sch(k)) sigma, so the trichotomy of the sharp threshold result
holds for it from the one number k . Sch(k) (\claimref{synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon}).
On exact Reissner-Nordstrom-de Sitter radial null rays k . Sch(k) = 0; under the stated hypothesis (SC), the
null-null component of the semiclassical field equation, the Hadamard stress C/V^2 of
\claimref{synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon}
puts the crossing past the Tipler-type threshold for every Hadamard state when C is nonzero, and dominates every
classical exponential tail, so the uniqueness branch beta > 1/2 of
\claimref{synthesis.charged-vaidya-cauchy-horizon-tractor-threshold} is classical only. Correction to the sentence on
the L^1 threshold: the tractor threshold is L^1 of the Schouten map along the curve; along outgoing radial rays it is
boundedness of dr/ds, the Lipschitz class of the area radius (no strongly spherically symmetric C^{0,1} extension when
d_V r blows up pointwise, Cameron and Sbierski, arXiv:2609.05167, Lemma 1.2), one derivative above the
L^1_loc-Christoffel class of Dafermos's extensions, which are generically on the failing side (Luk and Oh,
arXiv:1702.05715, Theorem 5.5, (5.18)-(5.19))."
Also (op.kerr-ring "known", last argued reading): keep as argued; replace "is known to extend only with a continuous
metric" by "is known, from interior data and conditionally on exterior stability, to extend across a non-trivial
piece of Cauchy horizon with a continuous metric (Dafermos and Luk, arXiv:1710.01722, abstract read)".

## What would make the target premise a theorem (the maintainer's change, exactly)
No postulate is targeted by cluster C. For the open problem's success clause in spherical symmetry the remaining
step is an import: Luk-Oh I (arXiv:1702.05715) Theorems 5.1 and 5.5 as one Fact (C^0 extension in (u, V) with Omega,
r, phi continuous and positive, bounds |d_v phi| <= C v^-s, |d_u phi| <= C|u|^-s with s > 2, and (5.18), (5.19) for
every u < u_CH under (5.15)), after which CA's clause (v) equivalence plus (5.18) gives "for generic two-ended
spherical EMS data, tractor transport along every outgoing radial light ray near i+ diverges in the g_1 slot along the
conormal", with no mass-inflation hypothesis. (Appendix C/Prop C.1 of Luk-Oh were not read; Theorem 5.5 was read
through a summarising fetch of the PDF body.)

## Decisions for Leon
1. Hypothesis (SC) of the filed entity: keep it local to the result (recommended; no assumes edge, no postulate).
2. Record op.cauchy-horizon-transport: adopt the proposed text above, including the correction of the "L^1 threshold
   matches the optimal extendibility class" sentence (recommended: it conflates L^1 of the Schouten map with L^1 of
   the Christoffel symbols).
3. interior.filtration-cauchy-horizon-read-literature v7, clause 2 (restatement, maintainer's): "connection-level
   structure, the rotation-gauge field Omega ... generically fails: proved in spherical symmetry" is overstated for
   Omega. Dafermos's extension has Christoffel symbols in L^1_loc (Cameron-Sbierski intro) and CA's clause (v) shows
   D-transport along outgoing radial rays extends continuously; what fails is L^p, p > 1, integrability of the
   components and tractor transport. Recommended restatement: "the L^p_loc (p > 1) integrability of the rotation-gauge
   field fails generically while Levi-Civita transport along radial light rays extends; tractor transport fails
   along them (the divergence in the g_1 slot)": the strict separation the clause says is not among the imports.
4. interior.imported-mass-inflation-stability v3 (ii'): add Cameron and Sbierski (arXiv:2609.05167, Cor 4.2) to the
   provenance of "Christoffel symbols fail to be locally square-integrable" and scope it to strongly spherically
   symmetric extensions (Luk-Oh prove C^2 inextendibility for all extensions and the L^p failure for their own
   extension; Sbierski strengthened C^2 to C^{0,1}; the L^2 statement for arbitrary extensions is Christodoulou's
   formulation, open). Recommended.
5. Import of Luk-Oh I Theorems 5.1 and 5.5 (see the previous section) for the generic clause of CA's entity: CB did
   not import it (CA's import budget and entity); recommended as a maintainer import or CA fix-round item.
6. Cited from memory, not imported: Dafermos-Luk's two-ended global boundary statement; Kerr inner-horizon quantum
   fluxes; the projective-parameter equation of null geodesics in conformal geometry (prior art for CB (i)).
