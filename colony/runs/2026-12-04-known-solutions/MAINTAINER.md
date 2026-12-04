# Maintainer pass after run 2026-12-04-known-solutions (acting for Leon)

LAB = /home/claude/phys-graph (branch run/2026-12-04-known-solutions). Two maintainer agents, disjoint
ownership: M1 (horizon, weights, J3; owns store/open_problems.yaml) and M2 (gauge fields, Cauchy horizon,
conventions). Edit store/ directly. No git changes, no spawning, no killing processes, no tp repin / lock /
build / six-layer check. Read first: CONTRIBUTING.md, store/conventions.md, RUN.md, every verify/*.md,
findings/bridges.md, findings/fixes-*.md and the attackers' "What would make the target premise a theorem"
and "Proposed text for the open-problem record" sections. The run's new entities are final (do not change
their content except where this brief says).

## Leon's decisions (4 December 2026)
- D1. (H_E) v3: eternal hole traded for (Had-K) + (Stat) (HA's eternal entity); collapse holes on the smooth
  Vaidya field for all channels given only the Hadamard condition (HB's entity, which now pins HA's gauge-
  covariance entity); (G) proved and dropped.
- D2. (K3) retired from (KF).
- D3. J3 v5: its only content is the realisation of each field channel by a harmonic combination of
  boundary-mode densities (JA's isomorphism, neutral sector; JB's spin-2 reduction proved given (C1)).
  (Q)'s weight clause reworded as an identification of the counted array (referees' wording: "the
  identification of the horizon's counted modes with the self-dual array remains premise content").
- D4. Imports: RETIRE synthesis.imported-spherical-harmonic-decomposition-of-the-sphere and
  synthesis.imported-hodge-decomposition-theorem (replaced by the derived entities
  synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness and
  synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived). These two imports are new on this
  branch and never merged: delete their folders after repointing every pin and claimref; no tombstone.
  ACCEPT as imported Facts: Hurth (loops and all orders; its first-order and second-order tree content is
  derived), Gerard-Stoskopf, Dafermos (with (141)), Luk-Oh.
- D5. For the massive Dirac field in the even Hestenes form the complex unit is right multiplication by
  I sigma_3, not I_4 (which flips the sign of the mass); I_4 also serves at m = 0. Record it in
  store/conventions.md and open a consistency problem to audit the affected results.

## Rules (both)
- Changing an existing entity: version + 1, keep every file, add `extraction.maintainer_pass_2026_12_04_ks`
  {by: maintainer-2026-12-04, date: '2026-12-04', note: one sentence}, a credit entry (Claude Opus 5.5,
  maintainer pass, version <new>, source maintainer pass 2026-12-04), and the amendments entry the tooling
  requires (see CONTRIBUTING.md; kind restatement or correction as appropriate).
- After changing a check: flock /tmp/gate-<0|1>.lock python3 colony/runcheck.py <folder>/check.py, then
  check4. M1 lock 0, M2 lock 1.
- House style; no agent, run or method names in store text.
- At the end: flock /tmp/gate-<n>.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author
  leon 2>&1 | tail -60; fix errors on your entities; report the rest.
- Write colony/runs/2026-12-04-known-solutions/maintainer-<M1|M2>.md (changes old -> new, holds_given of each
  changed premise, not done and why). Reply with its summary.

## M1 (lock 0)
1. Repoint synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon to the two derived
   sphere entities (pins, claimrefs, premise() ids in check.py), then delete the two import folders (D4).
   Add a dated note to synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional that
   (C1, scalar half) and (C2) are now proved by those entities and the Regge-Wheeler entity (given (C1) for
   tensors), (C1) remaining only for spinor harmonics. Same note on the Regge-Wheeler-related stored theorem
   if JB's findings name one.
2. Collapse theorems v2: synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole and
   synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets drop (G) and pin the
   gauge-covariance entity @1.
3. (H_E) synthesis.premise-boundary-state-regular-at-the-edge v3 per D1 (status postulate; content shrinks to
   the Hadamard conditions; remove the "beyond one flat chart" sentence for Schwarzschild, citing the Kruskal
   gauge clause; (E0) discharged).
4. J3 hawking.joint-j3-s-wave-reduction v5 per D3. (Q) singularity.q-joint-quasi-freeness-s-wave v5: weight
   clause reworded per D3 (no content change), citing WA's entity.
5. store/open_problems.yaml: dated 4 December paragraphs (merging the attackers' proposed text with the
   referees' corrections) on op.r-premises-external, op.null-positivity-curved-horizons,
   op.residue-killing-weights, op.counted-mode-energy, op.helicity-per-boundary-mode; AND, after M2 finishes
   (wait for colony/runs/2026-12-04-known-solutions/maintainer-M2.md to exist, checking every few minutes; if
   it has not appeared within 40 minutes, list it as not done), apply the record text M2 lists there for
   op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation, op.cauchy-horizon-transport,
   op.kerr-ring and the new consistency problem. Keep statuses unless a success clause is met (say why).

## M2 (lock 1)
1. (KF) synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields v5: retire (K3) (D2); cite the
   zero-momentum entity, the gauge-change entity, the Hurth Fact and the Yang-Mills tree entity for what they
   cover; what remains is the existence of the interacting charge with covariant photon lines in loops for the
   series' matter content (chiral couplings, scalars, curved backgrounds, the adiabatic limit). Add a note to
   the stored one-loop QED result citing the zero-momentum entity (a note, not a pin, to avoid a cycle).
2. synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order v2:
   pin the tree-tensor entity in place of hypothesis (T) (check that the tree-tensor entity's cone is clean).
3. Cauchy horizon: interior.imported-mass-inflation-stability gets a cross-reference to the Luk-Oh Fact and
   Cameron-Sbierski in provenance if verified by the referee reports (CB A4); restate clause 2 of
   interior.filtration-cauchy-horizon-read-literature per CB A3 if CB's findings give the text; fill the doi of
   the LukOh2019a key in store/references.yaml (10.4007/annals.2019.190.1.1).
4. store/conventions.md (D5): in "Where the unit stands", record that for the massive Dirac field in the even
   form the complex unit is right multiplication by I sigma_3 (I_4 flips the sign of the mass; I_4 also serves
   at m = 0), with the gauge-covariance entity as the stored computation. Do not edit the affected results.
5. Write into maintainer-M2.md, for M1 to apply (do NOT edit store/open_problems.yaml yourself): record text
   for op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation, op.cauchy-horizon-transport (with
   CB's L^1 correction and CA's open residue: does Luk-Oh's averaged bound imply Dafermos's (141)?),
   op.kerr-ring (Dafermos-Luk wording), and a NEW record op.massive-dirac-unit-audit (kind consistency,
   difficulty tractable, status open): audit the stored results that read numbers with I_4 on the massive
   Dirac field (the Hadamard scaling-limit theorem, the restriction and cancellation theorems, the Dimock
   Fact, and any others a grep finds) and restate them with the right unit.
