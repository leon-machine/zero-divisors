# Maintainer M2, run 2026-12-04-known-solutions (gauge fields, Cauchy horizon, conventions)

Lock /tmp/gate-1.lock throughout. No git changes, no repin, no lock, no build. M1's entities and
store/open_problems.yaml not touched. Backups of every edited folder before editing: /home/claude/scratch/M2/*-orig.

## Summary

- (KF) v4 -> v5: (K3) retired (D2); the interacting clause (K4) kept without the regulator sentence, with the
  zero-momentum, gauge-change, Hurth and Yang-Mills tree results cited for what they cover; what stays premised is
  the interacting charge with covariant gauge lines inside loops for the series' matter (chiral couplings, scalar
  matter, gravitational backgrounds, the adiabatic limit). Status postulate kept.
- One-loop QED v5 -> v6 (correction): dated remark in the proof that no clause needs a regulator field, citing the
  zero-momentum entity by mention (no pin). Statement unchanged.
- Ghost-quanta v1 -> v2 (restatement): Hypothesis (T) replaced by a pin of the tree-tensor entity @1. To avoid a
  cycle (E301) the tree-tensor entity (new, unmerged, v1 kept) had to drop its own pin of ghost-quanta. This edits a
  new entity, which the brief did not name: see "Not done as asked / deviations".
- Cauchy horizon: interior.filtration-cauchy-horizon-read-literature v7 -> v8 (restatement of clause 2 per CB A3,
  corrected for RC's (141) point); interior.imported-mass-inflation-stability cross-referenced to the Luk-Oh and
  Dafermos Facts (version kept, see below); Cameron-Sbierski NOT added (no referee verified it); LukOh2019a doi filled.
- store/conventions.md: D5 recorded in "Where the unit stands".
- Record text for M1 below: op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation,
  op.cauchy-horizon-transport, op.kerr-ring, and the NEW op.massive-dirac-unit-audit. Status recommendations: all
  four existing records stay partial (no success clause met; reasons given); the new one is open.
- Full check (layers 1,2,3, --author leon), final run: 0 errors, 4 warnings, none on an entity I changed (W215 on the
  area-radius, collapse-hole-transport-bound and eternal-hole entities; W209 on the Regge-Wheeler entity). Gates on
  every changed entity: lint 0 errors 0 warnings; check4 pass (or "none" for the
  postulate and the imported Fact); runcheck all pass where a check changed; amendment kinds verified against the
  lock digests (tp.amend.findings empty for all five).

## Changes, old -> new

### 1. synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields: v4 -> v5 (restatement)
- Title: "Premise (KF): the interacting BRST charge and regulators on the Krein form" -> "Premise (KF): the
  interacting BRST charge and covariant lines in loops on the Krein form" (88 chars).
- Formal: (K3) moved out of the premise into a "Retired (4 December 2026)" block, saying why (VP entity (ii) for the
  vacuum polarisation; zero-momentum entity (i), (iii), (v), (vii) for the self-energy, vertex, F_2(0) and the unit
  placement, given the covariant line) and what the regulator-free route does not reach (on-shell F_1, Z_2;
  beyond one loop). The premise sentence loses "and their regulator fields"; (K4) loses "the regulator fields
  decoupling as their masses go to infinity". New paragraph "What of (K4) is covered by stored results, and what
  remains": (1) abelian covariant line for one internal photon (gauge-change entity, given the Coulomb-gauge loop
  rules; F_2 xi-independence from zero-momentum (vi)); (2) tree rules (tree-tensor entity; Yang-Mills tree entity);
  (3) the charge (Hurth Fact: YM + vector-coupled Dirac fermions, Feynman gauge, free charge, up to divergences,
  formal series, adiabatic limit not taken; Hollands = clause (v) of the extension Fact, pure YM; QED local algebras
  = clause (iv)); "What remains premised": the charge with covariant gauge lines inside loops for chiral couplings
  (anomaly cancels per generation, cited), the two doublets in the 't Hooft gauge, gauge fields with matter on
  gravitational backgrounds, the adiabatic limit, and the Coulomb-gauge loop rules under (1).
  "What it is for" (b) retired; the "Results that use it" header says (K3) is now only a stated alternative; "What it
  does not give" updated (no regulator needed at one loop; tree rules now stored); new "Note (4 December 2026, the
  regulators retired)"; refutation condition (b) loses "after the regulators are removed ... or on the regulator
  weights".
- Technical, lay, one-liner rewritten to match. Credit (Claude Opus 5.5, v5), amendments v5 restatement,
  extraction.maintainer_pass_2026_12_04_ks added; every earlier credit kept.
- holds_given: [] (it is the postulate). Its dependants keep their assumes pins @4 (13 entities, listed in the
  formal text); they need the repin after a reading against v5 (restatement). The statement they use is narrower
  only by (K3), which none of them now needs except as a stated alternative.

### 2. synthesis.one-loop-qed-in-the-spacetime-algebra: v5 -> v6 (correction)
- proof-main.tex: "Remark (4 December 2026)" appended after "Status of the inputs": clause (2) by the VP entity
  (ii); clauses (3), (4), (5) by the zero-momentum entity (i), (iii), (v), (vii), "cited by mention and not pinned";
  what it does not reach (on-shell F_1, Z_2); Pauli-Villars a stated alternative; (K3) retired at KF v5.
- coverage.yaml: the untouched-premise reason for KF reworded (no longer "negative-weight regulators").
- Statement, checks, pins unchanged (its assumes pin stays KF@4: no repin). Credit v6, amendments v6 correction,
  extraction note.
- holds_given: [synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields] (unchanged: the covariant
  photon line inside the loop). Dependants pinning @5 (correction, repin is a formality):
  interacting-fields-of-causal-perturbation-theory..., electron-positron-to-muon-pairs..., two-loop-qed...,
  triangle-anomaly....

### 3. synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order: v1 -> v2 (restatement)
- derivations.uses += synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density@1.
- Formal (iv): heading "(...; proved for the tensors below, which are the tree tensors under Hypothesis (T).)" ->
  "(...; proved, with the tree tensor of the stored density.)"; the Hypothesis (T) sentence replaced by the setting
  (generators antisymmetric for a positive form, minimally coupled scalar, the density of the tree-tensor theorem),
  the statement that by that theorem (ii) the Born source is the tensor below with lambda = -1 for every gauge
  parameter on shell, and that "this classical source is the quantum tree amplitude is the standard step, not proved
  there"; "the rules give lambda = -1" -> "the stored density gives lambda = -1". Reading, technical, lay, one-liner
  reworded the same way. Proof (iv) opens with the citation.
- check.py: TREE_TENSOR_ID added; premise(TREE_TENSOR_ID) in check_tree_vector_of_a_scalar_line_... .
- runcheck: 4/4 PASS; check4: 0 errors, 0 findings, pass. Past cone: 8 entries, no postulate.
- holds_given: []. Dependants pinning @1: the Yang-Mills tree entity (new, unmerged); repin after reading v2.

### 3a. synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density (new, v1 kept)
- Pin of ghost-quanta@1 dropped (it was a definitional citation: tau_1, tau_2, sigma, P, q^2, which the check builds
  itself); formal now says "the tensors and momenta defined in clause (iv) of Theorem [ghost-quanta] (cited by
  mention for those definitions and not pinned: that result pins this one in place of its Hypothesis (T))";
  extraction.maintainer_pass_2026_12_04_ks says why. check.py: GHOSTS constant and its two premise() calls removed;
  premise(YM_BRST) added to check_coefficients_are_forced_by_the_lagrangian (it uses the stored density's model).
- runcheck 3/3 PASS; check4 pass. Past cone: 4 entries, no postulate, no longer contains ghost-quanta (no cycle).

### 4. interior.filtration-cauchy-horizon-read-literature: v7 -> v8 (restatement, CB A3 with RC's (141))
- derivations.uses += synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon@1
  (no new postulate: same four foundation postulates already in the cone; cone 77 -> 129 entries).
- Formal clause 2: "connection-level structure, the rotation-gauge field Omega ... and the tractor connection alike
  ..., generically fails: proved in spherical symmetry by Fact (ii'), expected for Kerr" -> "connection-level
  structure generically fails to be locally square-integrable: the components of Omega, and with them those of the
  tractor connection ..., which contains them: proved in spherical symmetry by Fact (ii'), expected for Kerr. Along a
  single light ray the two transports separate, by derivative level: on the spherical Einstein-Maxwell-scalar field
  with Dafermos's hypotheses and his condition (141), along every outgoing radial light ray near timelike infinity,
  Levi-Civita transport extends continuously to the Cauchy horizon ..., while under mass inflation, or under Luk and
  Oh's averaged lower bound with (141), parallel tractors diverge there in the nilpotent slot g_1 along the conormal
  ... (area-radius (v), (vi), (vii))." The sentence on "a strict separation ... at fixed derivative level is not
  among the imports" is kept (the separation found is by derivative level along a curve).
  CB's suggested text said "the L^p_loc (p > 1) integrability ... fails"; I kept the imported Fact's L^2 (square-
  integrable) wording, since (ii') imports only that and Cameron-Sbierski is not verified in review.
- Proof (2): "At connection level the two descriptions succeed or fail together ... no separation ... available
  from the imports" -> "In local square-integrability the two descriptions fail together ... Along a single curve
  they separate ..." with the area-radius clauses and the (141) condition.
- Technical, lay, one-liner updated; coverage.yaml: untouched-premise reason for the new pin. Check unchanged.
- lint 0/0; check4 pass. holds_given: []. No pinning dependants.

### 5. interior.imported-mass-inflation-stability: version 3 kept (cross-reference only)
- Technical level: one sentence pointing to synthesis.imported-luk-oh-blow-up-...@ (ray-wise conclusions of Luk-Oh I
  under the explicit averaged lower bound) and to synthesis.imported-dafermos-c0-extension-... (mass inflation under
  a pointwise lower bound). Extraction note maintainer_pass_2026_12_04_ks says this and why Cameron-Sbierski is not
  added.
- Version NOT raised and no credit/amendment entry: the change touches no substantive part (formal, proofs, checks,
  links), and tp.amend refuses a raised version with nothing substantive changed (E606). The brief's "version + 1"
  rule cannot apply to a cross-reference in the technical level; putting it in the formal provenance would have forced
  a "restatement" with no defect to name, and would have made its dependant re-check a non-change.
- holds_given: [] (imported).

### 6. store/references.yaml
- LukOh2019a: doi null -> 10.4007/annals.2019.190.1.1 (confirmed by RC on the Annals page).

### 7. store/conventions.md, "Where the unit stands" (D5)
- Appended a paragraph "The massive Dirac field in the even form (Leon's decision, 4 December 2026)": for
  D psi I sigma_3 = m psi e_0 the complex unit is right multiplication by I sigma_3 (commutes with the Dirac operator,
  the mass term and every left action, so psi e^{I sigma_3 theta} is a symmetry); I_4 (left = right on even values)
  maps mass m to -m, psi e^{I_4 theta} is the chiral rotation, not a symmetry for m > 0; I_4 also serves at m = 0;
  the computation recorded with synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit
  (its note, decision (3), recomputed in review RH item 1); the loop-line rule (unit as a coefficient in front of
  k + m) "concerns the numbers of amplitudes and is not changed by this decision"; affected results not restated,
  listed for audit in op.massive-dirac-unit-audit. No result edited.

## Record text for M1 (store/open_problems.yaml)
The append texts below are raw text (LaTeX as in the file); quote them as the surrounding YAML string requires.

### op.qft-non-abelian-gauge-fields
Append to `known`:
```
(4 December 2026, second entry.) Tree rules: the second-order Born source of a scalar line emitting two gauge quanta, from the stored density (the Yang-Mills term, a covariant gauge fixing and $\tfrac12\langle D\phi, D\phi\rangle - \tfrac{m^{2}}{2}\langle\phi, \phi\rangle$), is the tensor of clause (iv) of \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order} with cubic self-coupling $\lambda = -1$, for every gauge parameter on the mass shell and independent of the invariant form and of the normalisation (\claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}); that clause now pins it in place of its hypothesis (T) (version 2), the identification of the classical Born source with the quantum tree amplitude being the one standard step left. For Yang-Mills with Dirac fermions the first-order coupling is gauge invariant under the free charge exactly when the structure constants are totally antisymmetric and the mass matrix commutes with the generators, and at second order on tree level the free charge closes the Dirac two-quantum vector at self-coupling $-1$ with no contact term and the four-quantum Ward identity holds with the Jacobi identity and the quartic term (\claimref{synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level}). The interacting charge: the stored import of the interacting Yang-Mills charge (clause (v) of \claimref{synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products}, Hollands 2008) is for pure Yang-Mills. For Yang-Mills with Dirac fermions coupled by a vector current, in the Feynman gauge, the time-ordered products of causal perturbation theory can be normalised so that the free charge commutes with each up to divergences at every order, with no regulator (the four-gluon term is generated at second order), and the scattering operator restricted to the physical subspace is unitary up to divergence terms, as formal series with the switching function kept and the adiabatic limit not taken (\claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills}, Hurth 1995); so there the charge of the Krein premise exists in that formal sense, with no terms beyond the free one. For the series' scalar matter (the two doublets) and chiral couplings nothing is imported; the one-loop obstruction with chiral matter is the gauge anomaly, which cancels per generation (\claimref{synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation}). Abelian loops: for one internal photon line the covariant and the stored Coulomb line differ by $(k\cdot a)(c\cdot b) + (c\cdot a)(k\cdot b)$ with $c$ odd in $k$, so the self-energy and the three-point function change by a dressing of the Dirac legs and closed loops by a shift of the loop momentum; the mass shift, $Z_{1} = Z_{2}$ and the two-loop vacuum polarisation (in a shift-invariant scheme) are line independent, and so is $F_{2}(0)$ (with an infrared regulator that keeps the change along the momentum, a Stueckelberg photon mass for the covariant family; argued for the Coulomb line), given the standard loop rules of the Coulomb-gauge theory, a named hypothesis (\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}). Contracting the cubic vertex with its momentum leaves $(p\cdot b)(p\cdot c) - (q\cdot b)(q\cdot c)$ beyond the abelian telescoping (computed, not stored), so the abelian argument does not extend to the stored non-abelian one-loop results. The Krein premise is narrowed again at its version 5 (\claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}): the regulator clause is retired, and what remains premised is the existence of the interacting charge with covariant gauge lines inside loops for the series' matter content (chiral couplings, the two doublets, gauge fields with matter on gravitational backgrounds, the adiabatic limit). Standard physics in the store's language; transport-absent.
```
In `attack`:
- item "The interacting charge: ...", append: `(4 December 2026, second entry.) Reached for Yang-Mills with vector-coupled Dirac fermions, as formal series up to divergence terms and before the adiabatic limit (\claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills}); left: chiral couplings, the two doublets in the 't Hooft gauge, gauge fields with matter on gravitational backgrounds, and the adiabatic limit.`
- item "The abelian covariant propagator inside loops as a theorem (4 December 2026): ...", append: `Done 4 December 2026 for one internal photon line (\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}), given the standard Coulomb-gauge loop rules (a named hypothesis) and, for $F_{2}(0)$, an infrared regulator (argued for the Coulomb line). Left: those loop rules themselves (an import after a lookup, or a hypothesis kept), more than one internal photon line, and the non-abelian case.`
- item "The tree rules of scalar matter in the spacetime algebra (4 December 2026): ...", append: `Done 4 December 2026 (\claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}; clause (iv) of the ghost-quanta result pins it at its version 2). Left: the standard identification of the classical Born source with the quantum tree amplitude.`
`entities` += synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density,
synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level,
synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills,
synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops.
`source`: append `; the tree-rule, Yang-Mills tree, gauge-change and Hurth-import results and Leon's decisions (the Krein premise's regulator clause retired, the Hurth import accepted), 4 December 2026`.
Status: keep partial. The success clause asks for interacting non-abelian gauge fields with a positive physical
space and the scalar sector's BRST included; the scalar sector and chiral matter are not reached, and Hurth's result
is formal and holds up to divergence terms before the adiabatic limit.

### op.qft-loops-and-renormalisation
Append to `known`:
```
(4 December 2026, second entry.) The one-loop self-energy and vertex need no regulator field: subtracting the Taylor terms at zero external momentum at the level of the integrand (first order for the self-energy, zeroth for the vertex) keeps the Ward-Takahashi identity exactly; the subtracted integrands fall as the fifth inverse power of the loop momentum, so off the mass shell (at external momenta where every Feynman-parametrised $\Delta$ is positive) the integrals converge with no regulator field and no cut-off; read under any Lorentz-invariant regularisation the subtraction terms lie in $\mathrm{span}\{1, p\}$ and along $\gamma^{\mu}$, so the pair differs from any other Ward-preserving pair that respects the reflection $v \mapsto \gamma_{0}v\gamma_{0}$ only by $\delta m$ and $Z_{2} = Z_{1}$; $F_{2}(0) = \alpha/(2\pi)$ is unchanged and, at a fixed infrared regulator that keeps the change along the momentum, does not depend on the covariant gauge parameter; and the placement of the unit outside the product on massive lines holds without regulators, the remainder with the unit inside not being a polynomial (\claimref{synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field}, given the covariant photon line inside the loop). On the mass shell with a massless photon the charge form factor keeps its infrared logarithm (and the derivative of the self-energy that of $Z_{2}$); $F_{2}$ does not. With the regulator-free vacuum polarisation, no clause of one-loop electrodynamics uses the Pauli-Villars clause (K3), which is retired at version 5 of the Krein premise (Leon's decision, 4 December 2026); one-loop electrodynamics records this in a dated remark (version 6). Not covered: the on-shell normalisation of $F_{1}$ and $Z_{2}$ (it needs a photon mass, a positive-norm massive vector, not a regulator field); higher loops (overlapping divergences); the identification of the momentum-space pair with an extension of distributions (argued). For one internal photon line, the covariant line inside the loop gives the same mass shift, $Z_{1} = Z_{2}$ and two-loop polarisation as the stored Coulomb line, given the standard Coulomb-gauge loop rules (\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}; see op.qft-non-abelian-gauge-fields).
```
In the existing "(4 December 2026.)" paragraph of `known`, replace its last sentence ("For electrodynamics the first
two would follow from ... ; neither is done.") by:
`For electrodynamics the first two would follow from a stored proof that the covariant and Coulomb-gauge propagators agree inside loops by the Ward identity, or from an import of the causal construction of the interacting charge: the first is done for one internal photon line given the standard Coulomb-gauge loop rules (\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}); the causal construction is imported (clauses (iii) to (v) of \claimref{synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products}, clause (v) being pure Yang-Mills, and \claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills} for Yang-Mills with vector-coupled Dirac fermions); and the regulator clause is retired (second entry below).`
In `attack`:
- first item: replace "F_2(0) and the on-shell conditions with no regulator field, before the Pauli-Villars clause could be retired." by `the on-shell normalisation of F_1 and Z_2 (infrared; it needs a photon mass). F_2(0) and the Ward pair with no regulator field are done (4 December 2026, \claimref{synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field}), and the Pauli-Villars clause of the Krein premise is retired.`
- item "Whether the Krein-form premise can be derived or avoided: ...", append: `(4 December 2026, second entry.) Narrowed again at version 5: the regulator clause is retired; the content left is the interacting charge with covariant gauge lines inside loops for the series' matter content.`
`entities` += synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field,
synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops.
`source`: append `; the zero-momentum subtraction and gauge-change results and Leon's decision retiring the regulator clause of the Krein premise, 4 December 2026`.
Status: keep partial. The success clause asks for renormalisation at two loops in a scheme native to the series with
Ward-preserving extensions proved in the store; the new result is one loop, off shell, in momentum space.

### op.cauchy-horizon-transport
In `known`, replace the first sentence ("Read through the imported Cauchy-horizon results, ... the divergence sits in
the nilpotent slots (\claimref{interior.filtration-cauchy-horizon-read-literature}).") by:
`Read through the imported Cauchy-horizon results, the perturbed Kerr Cauchy horizon is a type-N degeneration with survival ordered by derivative level: point-level structure extends, the connection components generically fail to be square-integrable (proved in spherical symmetry, expected for Kerr), along outgoing radial light rays of the spherical scalar-field hole Levi-Civita transport extends while tractor transport diverges in the nilpotent slot (version 8), and the divergence sits in the nilpotent slots (\claimref{interior.filtration-cauchy-horizon-read-literature}).`
In `known`, replace the sentence beginning "The $L^{1}$ threshold matches the optimal extendibility class of weak null
singularities: ..." (through "abstract checked on 26 October).") by (CB's correction):
`The tractor threshold is $L^{1}$ of the Schouten map along the curve, one derivative above the $L^{1}_{\mathrm{loc}}$-Christoffel class of the extendibility literature: along outgoing radial light rays in spherical symmetry it is boundedness of $dr/ds$, the Lipschitz class of the area radius along the ray (\claimref{synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon}(ii)). Dafermos's continuous extensions have Christoffel symbols in $L^{1}_{\mathrm{loc}}$ (literature, cited from memory) and are generically on the failing side of the tractor threshold (Luk and Oh, \claimref{synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon}(b)); no spherically symmetric continuous extension with Christoffel symbols in $L^{s}_{\mathrm{loc}}$, $s > 1$, exists for the Reissner-Nordstrom-Vaidya field and for small generic spherical Einstein-Maxwell-scalar perturbations of subextremal Reissner-Nordstrom, and none with Lipschitz area radius where $\partial_{V}r$ blows up pointwise (Cameron and Sbierski, arXiv:2609.05167, abstract checked on 26 October; its Lemma 1.2 read on 4 December, not verified in review).`
In `known`, replace "For perturbed Kerr only a continuous extension is known (Dafermos and Luk, literature)" by:
`For perturbed Kerr it is known, from interior data and conditionally on exterior stability, that the field extends across a non-trivial piece of the Cauchy horizon with a continuous metric (Dafermos and Luk, arXiv:1710.01722, abstract read on 4 December)`
Append to `known`:
```
(4 December 2026.) Attack item 1 is answered on the approach side for outgoing radial light rays. Along an outgoing radial null free-fall worldline of any spherically symmetric gravitational field the area radius solves the removal equation, $r'' = Sr$, so the crossing theorem's gauge function is $f = r'/r$, the Tipler-type condition holds whenever $r$ has a positive limit, and the $L^{1}$ condition is boundedness of $r'$ (\claimref{synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon}, clauses (i) to (iv), proved). On Dafermos's Einstein-Maxwell-scalar interior with Price-law data ($p > 1$) and his integrability condition (141) on $\kappa$ (automatic under his pointwise lower bound; Fact \claimref{synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry}), every approach-side hypothesis of the crossing theorem holds on the rays near timelike infinity, continuous Levi-Civita transport included (no integrability of the Christoffel symbols is needed), and every parallel tractor has a limit at the Cauchy horizon exactly when the Hawking mass stays bounded on the ray, equivalently $\partial_{V}\phi$ is square-integrable along it (clause (v)). Under Luk and Oh's averaged lower bound on the event horizon (Fact \claimref{synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon}; generic by their second paper, not imported), $r' \to -\infty$ and the $L^{1}$ condition fails on every such ray; given (141) as well, or under Dafermos's pointwise lower bound, which implies it, the Hawking mass is unbounded and the divergence is in the nilpotent slot $\mathfrak g_{1}$ along the conormal, at the rate $f = (2m - r)/(2r^{2}l(r))$ (clauses (vi), (vii)); across a continuation with continuous $D$-transport, smooth beyond, with no surface layer and finite far-side Tipler integral, transport would be defined exactly modulo $\exp(\mathbb{R}N_{n})$ (no continuation is constructed). The Hawking-mass reading needs $\partial_{u}r$ bounded away from zero at the crossing: on the stored charged Vaidya field the Hawking mass stays bounded while Price tails give non-unique transport, the area radius being constant on its Cauchy horizon. Open residue: whether Luk and Oh's averaged lower bound implies Dafermos's (141), equivalently a negative limit of $\partial_{u}r$ on the Cauchy horizon near timelike infinity; the sources prove (141) only under the pointwise bound. The scale slot needs none of the crossing hypotheses: along any null free-fall worldline the scale component of a parallel tractor obeys $\sigma'' = (k\cdot\Sch(k))\sigma$, so the trichotomy of the sharp threshold result holds for it from that one number (\claimref{synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon}). On exact Reissner-Nordstrom-de Sitter radial null rays $k\cdot\Sch(k) = 0$; under the stated hypothesis (SC), the null-null component of the semiclassical field equation along the ray, the Hadamard stress $C/V^{2}$ of \claimref{synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon} puts the crossing past the Tipler-type threshold for every Hadamard state when $C \neq 0$, larger near the horizon than every classical exponential tail of the charged Vaidya result, so the uniqueness branch $\beta > \tfrac12$ of \claimref{synthesis.charged-vaidya-cauchy-horizon-tractor-threshold} is a classical statement (whether it survives the quantum term on that field is not decided). For a spherical field meeting (SC) the area radius obeys the same equation along the radial ray and has no finite positive limit there (argued). Imported this day: Dafermos 2005 and Luk and Oh 2019 (the Facts above); the imported mass-inflation Fact cross-refers to both.
```
In `attack`, replace the first item by:
`Construct a continuation of Dafermos's or Luk and Oh's extension across the Cauchy horizon meeting the far-side hypotheses (smooth beyond, no surface layer, finite Tipler integral), or show none exists; decide whether Luk and Oh's averaged lower bound implies Dafermos's condition (141); and treat rays away from timelike infinity and non-radial crossing curves, where the Schouten map has components the symmetry does not remove. (The approach side along outgoing radial light rays near timelike infinity is done, 4 December 2026: \claimref{synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon}.)`
`entities` += synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon,
synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon,
synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry,
synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon.
`source` (if the record has one): append `; the area-radius and scale-slot results and the Dafermos and Luk-Oh imports, 4 December 2026`.
Status: keep partial. The success clause asks, for a named class of perturbations, whether tractor transport along
crossing causal curves is integrable and in which slot it fails. What is proved is the approach side along outgoing
radial null rays near timelike infinity only: under Dafermos's pointwise lower bound (a named class, not shown generic)
not integrable, failing in g_1 along the conormal; under the generic averaged bound, not integrable, with the slot
statement needing (141), which is open; no crossing curve other than these rays, no continuation, and Kerr open.

### op.kerr-ring
In `known`, replace "(a perturbed Kerr Cauchy horizon is known to extend only with a continuous metric, that is a
continuous gauge field $\hb$)" by:
`(a perturbed Kerr Cauchy horizon is known, from interior data and conditionally on exterior stability, to extend across a non-trivial piece of the Cauchy horizon with a continuous metric, that is a continuous gauge field $\hb$; Dafermos and Luk, arXiv:1710.01722, abstract read on 4 December)`
Append to `known`:
```
(4 December 2026, the Cauchy horizon.) No new result on the ring. The standard geometry the record uses (the ring, the sheet $r < 0$ and the maximal extension, Boyer-Lindquist and Carter; the entropy, \claimref{synthesis.imported-kerr-surface-gravity-entropy}) answers none of its open questions, which concern the series' construction. Kerr is vacuum, so $k\cdot\Sch(k) = 0$ along every null curve and the scalar-field Cauchy-horizon results of op.cauchy-horizon-transport do not transfer; there the question is Levi-Civita extendibility. The argued reading that the ring's region is not determined by data is supported for spherical charged holes (transport to the Cauchy horizon fixed only modulo $\exp(\mathbb{R}N_{n})$ under mass inflation, \claimref{synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon}(vi)) and stays argued for Kerr. Whether, for two-ended perturbations, the ring lies in the maximal development at all is cited from memory only.
```
Status: keep partial (nothing filed on the ring).

### NEW: op.massive-dirac-unit-audit
```yaml
- id: op.massive-dirac-unit-audit
  title: >-
    The unit of the massive Dirac field in the even form, audited across the stored results
  area: quantum-fields
  kind: consistency
  difficulty: tractable
  status: open
  source: >-
    Leon's decision of 4 December 2026 on the unit of the massive Dirac field in the even form, after the review
    of the gauge-covariance result of that day; recorded in store/conventions.md, "Where the unit stands"
  statement: >-
    For the massive Dirac field written as an even multivector field, $D\psi\,I\sigma_{3} = m\psi e_{0}$, the
    complex unit is right multiplication by $I\sigma_{3}$; $I_{4}$ (left or right multiplication, equal on even
    values) maps solutions of mass $m$ to solutions of mass $-m$, so $\psi e^{I_{4}\theta}$ is the chiral rotation
    and not a symmetry for $m > 0$, and $I_{4}$ serves only at $m = 0$. Audit the stored results that read the
    numbers of that field in $\mathrm{span}\{1, I_{4}\}$ with $m > 0$, and restate each with the right unit, or
    restrict its $I_{4}$ reading to $m = 0$, saying which.
  why: >-
    A result that takes $\psi e^{I_{4}\theta}$ as the phase symmetry of the massive field, or calls its
    one-particle space a Hilbert space over $\mathrm{span}\{1, I_{4}\}$, defines gauge invariance and quasi-free
    states with a map that is not an automorphism of the massive field algebra. Its conclusions may survive with
    the right unit, since every left multiplication commutes with it, but that has to be checked result by result.
  known: >-
    The gauge-covariance result is written so that either unit leaves it valid, every map in it being a left
    multiplication or a displacement
    (\claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}). Candidates,
    found by a grep for results on the Dirac field that name a mass $m_{0}$ and read numbers with $I_{4}$, not yet
    read for this question: the Hadamard scaling-limit theorem
    (\claimref{synthesis.hadamard-scaling-limit-premise}), the restriction theorem
    (\claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car}),
    the cancellation theorem
    (\claimref{synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces}),
    the Dimock Fact (\claimref{synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field}),
    \claimref{synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes},
    \claimref{synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface},
    \claimref{synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field},
    \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel},
    \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole},
    \claimref{synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge} and
    \claimref{synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field}; and
    \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}, which has one
    $I_{4}$. Several of them use $I_{4}$ on the null vacuum kernel $W_{0} = \tfrac{I_{4}}{2\pi}(u - u' +
    I_{4}0)^{-1}$ and on regularising shifts of a time function; whether each also uses $I_{4}$ as the phase or
    the complex structure of the massive field is what the audit decides. On the range of the projector of a null
    direction, left $I_{4}$ and right $I\sigma_{3}$ agree on a real two-dimensional half and are opposite on the
    other (computed in review, not stored).
  attack:
  - >-
    For each candidate, decide whether $I_{4}$ acts on the massive field's values (as a phase, as the complex
    structure of the one-particle space, or in the definition of gauge invariance) or only on the numbers of
    kernels and on regularising shifts; restate the first kind with right multiplication by $I\sigma_{3}$, or
    restrict it to $m = 0$, and record the second kind as unaffected, with a dated note.
  - >-
    Where a result relates the null vacuum kernel's unit to the field's unit, state the relation on the range of
    the null projector (the two units agree on one half and are opposite on the other), and store it as a result
    if a restatement needs it.
  - >-
    After the audit, grep again for $e^{I_{4}\theta}$, $\mathrm{span}\{1, I_{4}\}$ and "gauge-invariant
    quasi-free" in results on the massive Dirac field, so that no reading is missed.
  success: >-
    Every stored result on the massive Dirac field in the even form either reads that field's numbers with right
    multiplication by $I\sigma_{3}$ or restricts its $I_{4}$ reading to $m = 0$, with a note saying which; or a
    stored counter-example showing that a stored conclusion fails with the right unit.
  entities:
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit
  - synthesis.hadamard-scaling-limit-premise
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car
  - synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes
  - synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface
  - synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field
  - synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
  - synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
  - synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field
  - synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard
  added: '2026-12-04'
```
(The block parses as YAML (checked); folded scalars `>-` so that the colons inside the text are safe. `added` is a quoted string, as in the other records.)

## Not done as asked, deviations, and why
1. Tree-tensor entity edited (not named in the brief): pinning it from ghost-quanta v2 while it pinned ghost-quanta@1
   would be a cycle (E301; the graph is by id). Its use of ghost-quanta was definitional only, so its pin and two
   premise() calls were dropped and replaced by a citation by mention; nothing it proves changed. Leon may prefer the
   reverse (keep the tree-tensor pin and cite the tree tensor from ghost-quanta by mention, leaving (T) undischarged
   in the graph).
2. interior.imported-mass-inflation-stability: Cameron-Sbierski not added to the provenance and (ii') not scoped to
   strongly spherically symmetric extensions: RC states the source was "cited from the open problem, not verified by
   me", so the brief's condition (verified by the referee reports) is not met. The cross-reference went into the
   technical level with the version kept (E606 forbids a raised version for a non-substantive change), so there is no
   credit or amendments entry for it.
3. Filtration clause 2: CB's text "L^p_loc (p > 1) integrability fails" softened to the imported Fact's L^2 wording
   (only (ii') is imported; the L^p statement rests on Cameron-Sbierski and on Luk-Oh's Appendix C, neither verified
   in review).
4. No pins moved (no repin): KF@4 is pinned by 13 assumes edges (KF is now v5, restatement); one-loop QED@5 by 4
   entities (v6, correction); ghost-quanta@1 by the Yang-Mills tree entity (v2, restatement). The full check did not
   flag these.
5. Not in the brief, so not done: pinning the gauge-change entity from one-loop QED and two-loop QED (KA's "maintainer's
   change"); restating the regulator-free vacuum polarisation's clause (iii) (KB's step 2); an assumes edge from the
   zero-momentum entity to KF (KB's decision 3); importing the Coulomb-gauge loop rules (C) (KA's decision 3: needs a
   lookup).
6. Hypothesis (C) of the gauge-change entity stays a named hypothesis; KF v5 lists it among what remains.

## Full check (flock /tmp/gate-1.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon)
Final run, after all M2 edits: summary 0 error(s), 4 warning(s), 127 information finding(s). Warnings: W215 (proof
never cites a premise) on synthesis.area-radius-is-the-removal-function-..., synthesis.collapse-hole-transport-bound-...
and synthesis.h-e-on-the-eternal-hole-...; W209 (uses an object) on synthesis.regge-wheeler-gauge-... . None is on an
entity M2 changed (an earlier run also showed W222 on the current-boson entity, gone by the final run). I305: 28
entities touched, 246 claims and 29 documents depend on them.
