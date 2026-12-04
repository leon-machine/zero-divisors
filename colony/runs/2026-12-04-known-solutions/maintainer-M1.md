# Maintainer M1, run 2026-12-04-known-solutions (horizon, weights, J3; open_problems.yaml)

Lock 0 throughout. No git changes, no spawning, no repin/lock/build/six-layer check. Store edited in place.

## Summary
- D4 done: the current-boson entity is repointed (pins, claimrefs, `premise()` ids) to the two derived sphere
  entities; every other store mention of the two imports (the two derived entities' formal text and lineage, the
  Regge-Wheeler note) is turned into a citation of the derived results or of the source by name; the folders
  `synthesis.imported-spherical-harmonic-decomposition-of-the-sphere` and `synthesis.imported-hodge-decomposition-theorem`
  are deleted (no tombstone; grep of the store finds no remaining reference). Dated extraction notes added to the
  two horizon-channel theorems (statement unchanged, no version change).
- D1 done: both stored collapse theorems are at v2 without (G), pinning the gauge-covariance entity @1; (H_E) is v3,
  status postulate, its content now the Hadamard conditions ((Had-K)+(Stat) eternal; (Had) collapse), the carrier
  clauses (H0)-(H3) kept verbatim as their consequences, "beyond one flat chart" withdrawn (Kruskal gauge clause
  cited), (E0) discharged, (G) dropped, collapse case all channels and the smooth Vaidya field.
- D3 done: J3 v5 (only content: the realisation of each bosonic field channel by an orthonormal harmonic
  combination of boundary-mode densities; even-parity spin-2 clause dropped); (Q) v5 (weight clause worded as the
  identification of the counted array with the self-dual array, referees' wording, no content change, citing WA's
  entity (iii), (i), (ii)).
- open_problems.yaml: dated 4 December paragraphs on all five M1 records, and M2's text applied to the four M2
  records plus the new record op.massive-dirac-unit-audit (M2's file appeared at 13:59, within the window).
  No status changed: no success clause is met (reasons below).
- Checks: runcheck 9/9 (current-boson), 6/6 (hadamard-state v2), 5/5 (collapse Dirac modes v2); check4 0 errors on
  all three; tp.lint 0 errors on every entity touched; full `tp check --layers 1,2,3 --author leon`: 0 errors,
  4 warnings, none on an entity this pass changed.

## Changes, old -> new

### 1. D4 repointing and deletion
- `synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon` (new on this branch, v1 kept):
  uses `synthesis.imported-spherical-harmonic-decomposition-of-the-sphere@1`, `synthesis.imported-hodge-decomposition-theorem@1`
  -> `synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1`,
  `synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1`. Formal (v) "proved given Fact ..." -> "proved",
  completeness cited as SH-derived (v); (vii) "proved given the two Facts and hypothesis (M)" -> "proved given
  hypothesis (M)", split and channel basis cited as Hodge-derived (iii), (v), (vi). Technical: "imported" ->
  "derived in the store". Proof (v) cites SH-derived (v) (with (i), (ii), (iv)); proof (vii)'s own
  simple-connectivity and closed-span paragraphs replaced by citations of Hodge-derived (i), (ii), (iii), (v), (vi).
  check.py: `SH`, `HODGE` constants now the derived ids. Note: import paragraph rewritten, decision (3) recorded as
  done; `extraction.maintainer_pass_2026_12_04_ks` added. Also renamed a permutation index `i` -> `a` in one proof
  sentence (cycle-sum lemma) because the GA-language scan read `\sigma^{-1}(1) = i` as a bare imaginary unit (W222);
  wording only. runcheck 9/9 PASS, check4 0 errors, lint clean.
- `synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness`,
  `synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived` (new, v1 kept): the import id removed from
  lineage; "This is the content of Fact \claimref{import}" -> "the content of the standard theorem (Axler, Bourdon
  and Ramey, Prop. 5.8, 5.9, Thm. 5.12 / Warner 6.8, 6.11)"; the same in the notes. No other change.
- `synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two` (new, v1 kept): note's mention of
  the two imports -> the two derived entities.
- Deleted folders: `store/claims/synthesis.imported-spherical-harmonic-decomposition-of-the-sphere/`,
  `store/claims/synthesis.imported-hodge-decomposition-theorem/`. Their reference keys (AxlerBourdonRamey2001,
  Warner1983) stay in references.yaml (not touched; M2's file).
- `synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional` (v2 kept): dated note in
  `extraction.maintainer_pass_2026_12_04_ks`: scalar half of (C1) proved by SH-derived (v), (C2) by Hodge-derived
  (iii), (v), (vi); spin-2 analogue of (C2) proved channel by channel given tensor (C1) (Regge-Wheeler entity, r > 2M);
  only the spinor half of (C1) (= (SH)) stays cited (orthogonality proved, HB (i)). No pin added.
- `synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional` (v2 kept; the
  Regge-Wheeler-related stored theorem JB names): dated note: (C2) proved by the Regge-Wheeler entity, given (C1),
  channel by channel and for every finite sum; full field needs convergence of the summed displacement; scope r > 2M;
  (C1) remains, reducing (argued) to the absence of TT 2-tensors on S^2. No pin added.

### 2. Collapse theorems v2 (D1)
- `synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole` v1 -> v2, restatement. (G) paragraph
  -> "Gauge." sentence citing gauge-covariance (iv) ("in version 1 this was a hypothesis, (G)"); (ii), (iii-a),
  (iii-b) "under (Had) and (G)" -> "under (Had)"; technical, one-liner and proof (two places) likewise. Pin
  `synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1` added; `premise()` call in
  `check_schwarzian_of_the_kruskal_parameter_at_the_crossing_is_finite`. Credit (Claude Opus 5.5, v2), amendment
  (restatement), maintainer note. runcheck 6/6, check4 0 errors.
- `synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets` v1 -> v2, restatement.
  Hypothesis (G) -> "Gauge." sentence citing gauge-covariance (ii), (iii), (iv), (vi) with (v) in that case;
  (v) "Assume (S), (A), (G)" -> "(S), (A)"; (vi) -> "(S), (A), (Had)"; what it gives for (H_E), not-claimed (3),
  lay and one-liner without (G); proof (ii), (v), (vi) cite the theorem. Pins: gauge-covariance@1 added,
  hadamard-state repinned @1 -> @2 (its clause (ii) under (Had) alone). `premise()` added in
  `check_flux_through_an_ingoing_sheet_is_the_norm_of_the_outgoing_mover`. runcheck 5/5, check4 0 errors.
  Not changed (not in the brief): clause (v)'s phrase "an operator norm, the same for every state", which RH fixed
  in HB's sibling entity.

### 3. (H_E) `synthesis.premise-boundary-state-regular-at-the-edge` v2 -> v3, restatement, status postulate
- Title -> "(H$_{E}$): a regular boundary-mode state at the edge, from the Hadamard conditions".
- New "The premise (since version 3)": the series' Dirac state satisfies (1) eternal hole: (Had-K) and (Stat) of HA's
  entity, boundary-mode state = exterior restriction of omega_N; (2) collapse: (Had) before the collapse, read on modes
  scaled into the crossing; gauge invariance for the charge phase. No temperature/period/KMS.
- (H0)-(H3), (H1) kept verbatim, relabelled "the clauses on the carrier", consequences of the premise and the form the
  dependants use. (H0) bullet: theorem with no premise for the eternal hole (HA (iii)), (E0) discharged.
- Scope (1): Kruskal gauge puts the whole r > 0 field and every generator on one flat chart (HA (i)); the "beyond one
  flat chart" sentence withdrawn for Schwarzschild; consequences via HA (iii)-(v) and the eternal theorem (i), (ii);
  existence of a Dirac state with (Had-K)+(Stat) not shown (vacuous if none; (Had-K) alone from Gerard-Stoskopf on a
  globally hyperbolic Kruskal extension, cited from memory; scalar: Kay-Wald Fact (a), not used).
- Scope (2): all channels given (S), (A) (HB (ii), (iii) with collapse v2); (G) dropped; smooth Vaidya with
  v_1 - v_0 < 4M: premise is the Hadamard condition alone (HB (v)); fixed distance, channel-uniform operator norm, and
  (S), (A) on other fields not obtained.
- Strength, What it is not, Refutation condition, technical, lay, one-liner rewritten to match. Lineage + HA, HB, GC.
  Credit, amendment v3, maintainer note.

### 4. J3 and (Q) (D3)
- `hawking.joint-j3-s-wave-reduction` v4 -> v5, restatement. Title -> "Joint J3: field channels realised by
  boundary-mode densities (modelling)". Formal: premise = realisation of each partial-wave channel (l >= |s|) of each
  massless bosonic field on the Schwarzschild horizon by an orthonormal harmonic combination of the boundary-mode
  densities (one system, not two isomorphic ones), its only content. "What is proved": (i) isomorphism (current-boson
  (i)-(vii); Maxwell given (M); Dirac split given (SH), (viii)); (ii) lift completeness (SH-derived, Hodge-derived);
  (iii) channel reductions of all spins, even-parity spin 2 given (C1) and (C2), (C2) proved channel by channel given
  (C1); the channel-reduction clause dropped. "Scope": neutral sector, charge lattice (argued), rotated fermion
  channels, spin-2 flux form not stored (premise asserts the realisation there without a proved isomorphism), not one
  array tower per helicity channel (capacity sentence kept), state attached argued via (H_E) v3. Old 18 November
  formal/technical/lay notes replaced (history in extraction). Credit, amendment v5, maintainer note.
- `singularity.q-joint-quasi-freeness-s-wave` v4 -> v5, restatement (formal text changed; content unchanged). Title ->
  "(Q): the counted array is the self-dual array (joint quasi-freeness derived)". Weight clause opens: "the
  identification of the counted array: the horizon's counted modes, the s-wave array, are the self-dual array: every
  real weight ... a Matsubara frequency of its own KMS state at 2 pi/kappa", with the v4 phase-flow sentence and
  real-time antiperiodicity as equivalent forms (WA (iii)); "not a consequence of the KMS condition ... (WA (i), (ii)).
  It can be restated as the defining property of the counted array, but the identification ... remains premise
  content." Affine reading adds "the real spectrum is the Matsubara set, each value once". Technical, lay, one-liner
  aligned; everything else unchanged. Credit, amendment v5, maintainer note.

### 5. store/open_problems.yaml
- op.r-premises-external: known += "(4 December 2026, the standard solutions.)" (HA+HB merged with RH corrections:
  (G) a theorem; unit right I sigma_3 for m > 0, pointing to op.massive-dirac-unit-audit; Kruskal chart; KMS on the
  exterior half of the horizon only, not the Kay-Wald exterior statement; existence open, Gerard-Stoskopf (sketch)
  for (Had-K) alone, Kay-Wald (a) for scalar (bridges L10); all-channel graph-norm bound; smooth Vaidya, v_1 - v_0 < 4M
  sufficient; Haefner compared as prior art, not imported; (H_E) v3; what remains). Attack item "Met in the scaling
  limit" += what is now done/left. Entities += GC, HA, HB. Source appended. Status reformulated kept.
- op.null-positivity-curved-horizons: known += paragraph (HA (iv), (v): positivity given (Had-K)+(Stat); existence
  open). Entities += HA. Source appended. Status reformulated kept.
- op.residue-killing-weights: known += merged WA+WB paragraph (K6) in the identification wording (K5, D3) and with
  R2 F2 / RWJ restrictions (Lambda != 0 only without Ricci-squared terms; value use only at alpha = 0). Entities +=
  WA, WB. Source appended. Status reformulated kept.
- op.counted-mode-energy: known += WB paragraph (label function = S_W read backwards given (EM); alpha = -3/(4 Lambda)
  wording per RWJ). Entities += WB. Source appended. Status partial kept.
- op.helicity-per-boundary-mode: statement's last sentences restated (what remains of J3 v5); known += merged JA+JB
  paragraph with the imports replaced by the derived entities and JB's (C2) restricted to channel-by-channel/finite
  sums given (C1), r > 2M; first attack item: stale "stay premise" sentence replaced by a dated done/left list
  ((C1) tensor, (SH) with DH's Fischer lead, (M), convergence, spin-2 flux form). Entities += CB, SH, HO, RW. Source
  appended. Status partial kept.
- M2's texts applied verbatim (from maintainer-M2.md, "Record text for M1"): op.qft-non-abelian-gauge-fields (known
  append; three attack items appended; 4 entities; source), op.qft-loops-and-renormalisation (last sentence of the
  existing 4 December paragraph replaced; known append; first attack item's sentence replaced; Krein item appended;
  2 entities; source), op.cauchy-horizon-transport (first sentence, the L^1-threshold sentence (CB's correction) and
  the Dafermos-Luk sentence replaced; known append with CA's open residue on (141); first attack item replaced;
  4 entities; source), op.kerr-ring (Dafermos-Luk wording replaced; known append), and the NEW record
  op.massive-dirac-unit-audit (kind consistency, difficulty tractable, status open), inserted at the end of the
  quantum-fields block. Edited double-quoted attack items were re-emitted as folded `>-` blocks (same text plus the
  appended text) so that their claimrefs are legal YAML. All statuses kept, as M2 recommends.
- File parses; all ids unique; every claimref and entity id in the file resolves (checked by script).

## holds_given of each changed premise
- (H_E) v3: a postulate (holds given itself). Its content is now the Hadamard conditions on the series' Dirac state:
  (Had-K) and (Stat) for the eternal hole; (Had) before the collapse for collapse holes (plus (S), (A) on collapse
  fields other than the smooth Vaidya family, which are hypotheses on the field, not on the state). Dependants:
  singularity.p-univalence v3 and singularity.r-regularity-fixed-locus v5 assume it @2 and use (H0), (H2), (H3);
  those hold under v3 (exactly for the eternal hole, in the scaling limit for collapse holes, as in v2), so their
  assumes edges can move to @3 after that re-check (not moved: no repin in this pass).
- J3 v5: a postulate; content the realisation (one system, not two isomorphic ones) on the neutral sector, for
  bosonic channels; for spin 2 without a proved isomorphism (flux form not stored). Cited, not assumed: (M) argued,
  (SH) and tensor (C1) from memory. Dependants assume @4: hawking.helicity-lift-joints-itemised,
  synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet,
  synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature. The two collapse results use
  the per-ray geometric-optics reduction, which v5 does not assume; they need re-checking before any repin.
- (Q) v5: a postulate; content unchanged (the weight clause alone; state clause a theorem given (H_E) and the window
  reading). Dependants pin @3 (3) and @4 (9); the change is wording of the same content, so a repin is a formality
  in substance, though the tooling classes it as a restatement (the formal text changed).
- The changed theorems (hadamard-state v2, collapse Dirac modes v2, current-boson v1): past cones (labcli cone) hold
  only the four foundation postulates (continuum completion, minimal non-commutativity, superposition over the
  integers, the bit), none used in the argument; no (H_E), (HD), J3 or (Q) in any cone. The two derived sphere
  entities have empty cones.

## Status of the records (no success clause met)
- op.r-premises-external / op.null-positivity-curved-horizons: success needs a principle of the series; the new
  results rest on standard Hadamard (and stationarity) hypotheses.
- op.residue-killing-weights: the count unit is not derived (standard Matsubara and Wald objects are blind to it).
- op.counted-mode-energy: (EM) remains.
- op.helicity-per-boundary-mode: "J3 proved at the horizon" not met; the realisation remains premise.
- M2's four records: statuses kept per M2's stated reasons; new record status open.

## Not done, deviations, and why
- Version kept at 1 for the new entities edited here (current-boson, the two derived sphere entities, Regge-Wheeler):
  they are new on this branch and never merged; their edits are the repointing the brief orders. Only a maintainer
  note was added to current-boson.
- Horizon-channel notes are extraction notes, not formal-level notes, so no version bump and no repin churn of the
  results that pin those theorems @2; the formal levels still say "(C1), (C2) cited from memory and not in the
  store", which a later wording/version pass may update.
- Credit: per the brief, one Claude Opus 5.5 maintainer-pass entry per new version; no separate Leon decision entry
  (earlier passes added one; add if wanted).
- Stale pins left (new entities, "final"): synthesis.h-e-on-the-eternal-hole-... pins collapse-Dirac-modes @1;
  synthesis.collapse-hole-transport-bound-over-all-channels-... pins hadamard-state @1 and collapse-Dirac-modes @1.
  Both say (G) is discharged, consistent with the v2s; tp check does not flag them. Repin at acceptance.
- Not touched (outside the brief): the eternal entity's clause (vi) (finite channels, now superseded by HB; it
  already cross-references); RH's store-wide "beyond one flat chart" review of other entities (only (H_E)'s sentence
  was withdrawn); RH decision 1 / D5 audit (now op.massive-dirac-unit-audit, M2's text).

## Full check (flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon)
0 errors, 4 warnings, 127 info (I213 subject-neighbour notes, I126, I305). Warnings, none on an entity changed in
this pass, reported not fixed (new entities declared final):
- W215 synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field: proof never
  \claimref's its pin synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional.
- W215 synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge: proof never \claimref's
  synthesis.null-vacuum-on-a-horizon-generator.
- W215 synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon (M2's area):
  never cites synthesis.crossing-transport-tipler-threshold-sharp.
- W209 synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two: uses
  obj.synthesis.gtg-flat-spacetime-gauge-fields (an object belongs in `about`).
The W222 on current-boson seen in the first full run was fixed (index rename above).
