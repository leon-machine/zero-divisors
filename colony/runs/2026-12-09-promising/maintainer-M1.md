# Maintainer M1 (gate lock 0), run 2026-12-09-promising: horizon state, unit audit, conventions

Read: MAINTAINER.md, DECISIONS.md (D1 to D4), CONTRIBUTING.md, RUN.md, store/conventions.md ("The imaginary units",
"Where the unit stands"), verify/RH.md, RU.md, RK.md, RW.md, findings/bridges.md, every findings/fixes-*.md, the
record proposals and maintainer lists of attack-HA/HB/UA/UB.md, and maintainer-M2.md. The nine new entities were
not touched. Old folders saved at /home/claude/scratch/M1/backup/ (also conventions.md and open_problems.yaml).

## 1. Patches applied (each diffed against the store: version = stored + 1, every stored file kept, no
## orig-proof-main.tex in any of them, credit list kept as a prefix, one amendments entry per version)

| id (synthesis.) | old -> new | source | holds_given (now) |
|---|---|---|---|
| bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes | 5 -> 6 | UA; pins two-units@1 with premise() | none |
| dirac-causal-propagator-...-on-every-geodesic-null-hypersurface | 5 -> 6 | UA; pins two-units@1 with premise() | none |
| hadamard-scaling-limit-premise | 8 -> 9 | UA; pins two-units@1 with premise() | none |
| imported-dimock-dirac-car-algebra-on-a-gravitational-field | 3 -> 4 | UA | none |
| dirac-states-restrict-to-null-hypersurfaces-...-generator-car | 4 -> 5 | UA (one sentence, cites two-units in text) | none |
| field-strength-cancels-...-on-null-hypersurfaces | 6 -> 7 | UA (same) | none |
| hadamard-dirac-states-scale-...-gravitational-field | 6 -> 7 | UA (same) | none |
| hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole | 2 -> 3 | UA (same) | none |
| collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets | 2 -> 3 | UA (same) | none |
| hadamard-deposit-premise (postulate) | 4 -> 5 | UA (same); maintainer: sentence shortened as fixes-UA suggested (no generator field or null vacuum in this premise; "for a massless field", clauses (ii), (iii)) | none |
| h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge | 1 -> 2 | UA (clause (iv), two-units@1 pinned, premise()) + HA's clause (v) wording merged, see below | none |
| imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex | 2 -> 3 | UB | none |
| imported-physical-colour-angle-and-its-shift-under-quark-rephasing | 1 -> 2 | UB; maintainer: bare "the source writes e^{+-i alpha/2}" removed from clause (ii) (W222; the source form is already in source_formal) | none |
| massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard | 5 -> 6 | UB; maintainer: amendments reordered (v5 entry before v6) | scrambling.indifference-structural-premise-series; standard-model.slot-module-hypothesis (unchanged, no edge added) |
| r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge | 1 -> 2 | UB | none |
| spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard | 3 -> 4 | UB | 7 postulates, unchanged (no edge added) |
| premise-boundary-state-regular-at-the-edge (H_E, postulate) | 3 -> 4 | HA's merged patch (D1); UB's superseded draft NOT applied; maintainer: the two version-4 amendments entries merged into one (defect covers both, evidence the double-wedge horizon check; the "(as patched in this run)" evidence dropped), `by: run-...` normalised, the two notes say "adopted at Leon's decision of 9 December 2026" instead of DRAFT | itself a postulate; no assumes edge changed |
| premise-univalence-outside-the-edge-premise (postulate) | 1 -> 2 | HB (D4), as drafted | itself a postulate; no assumes edge changed |

holds_given computed with tp.derive.conditions on the store after the pass; no change adds or removes an assumes
edge, and two-units (the only new pin) assumes nothing, so no holds_given moved.

Pins of two-units cited only by \claimref: not added where no check uses it (the six one-sentence UA patches,
r-on-the-eternal-hole v2 and spin-product v4, whose checks compute the identities themselves, and the two
postulates). The three UA derived patches and h-e carry the pin with a premise() call.

### h-e version 2 (one version, D1 + D3)
UA's clause (iv) restatement kept; added from attack-HA section 5 as corrected by fixes-HA and verify/RH: clause (v)
ends with "The conclusion is realised by a state of the bulk field: the double-wedge state omega_* ... so every
carrier clause of (H_E) holds for its restriction; within the double-wedge states it is the only one that can
satisfy (Had-K) ...; whether omega_* satisfies (Had-K) is statement (HHI-D) ..., proved for Klein-Gordon only
(Fact imported-hartle-hawking-israel)". "What is not obtained (1)", technical, lay and one-liner last sentences
follow. The double-wedge theorem is cited in text, not pinned (it pins h-e: a pin would be a cycle). One amendments
entry (restatement) covering both; credit: Fable 5.2 role extended (patch entry, not yet stored), Claude Opus 5.5
maintainer pass v2; extraction.maintainer_pass_2026_12_09 added. At the coordinator's request (W215) the proof of
(iv) now cites two-units by \claimref (one sentence on the carrier unit).

Gates (flock /tmp/gate-0.lock): runcheck on all twelve applied entities with a check.py: every function PASS.
check4 on all eighteen folders: 0 errors each, check result pass (none for the six without a check); findings
only I405 (declared-untouched premises excused in coverage.yaml, as before). lint on h-e and colour-angle after
the W215/W222 fixes: 0 errors, 0 warnings.

## 2. store/conventions.md, "Where the unit stands"
"They are not identified; the store relates them only on massless modes ..." replaced by the ideal identity: with
q = (1 + sigma_3)/2, w = (1 + gamma_0)q, psi -> psi w is a bijection of the even field onto Cl(1,3)q commuting
with left multiplications, (psi I sigma_3)w = (psi w)I_4, so the right unit x I_4 of the stored bispinor kernels is
right I sigma_3 on the even field, every mass, sign of the stored line S(k) = (k - m)^{-1}; minus it on
Cl(1,3)(1 - sigma_3)/2 (two-units (iii)); plus one sentence: left I_4 is a chirality-type element, L_{I_4} =
-Gamma R_{I sigma_3}, reversing the mass, so gauge-invariant classes for the two units differ at every mass
(two-units (ii), (v); massless-frequency-sign (ii) kept for massless modes). The later sentence "Stored results
... are listed for audit" now says the audit was completed on 9 December with no conclusion changed.

## 3. store/open_problems.yaml (dated 9 December paragraphs)
- op.massive-dirac-unit-audit: known (audit closed: 243 read; 17 restated with right I sigma_3, listed by claimref,
  none by restriction to m = 0; 226 unchanged; no conclusion fails; the two-units relation; attack item 3 rerun
  after the patches: only the three entities filed on 9 December lie outside the sorted list, all using the right
  unit); entities + two-units; **status open -> settled** (schema has it; success clause met in its first form).
  Left in open_problems.yaml; moving it to open_problems_settled.yaml was done in October only at Leon's request.
- op.r-premises-external: known (double-wedge state, the larger phase family and what the horizons fix, (HHI-D) as
  residue, scalar HHI import, (H_E) v4, h-e v2; cosmological horizon and the scoped premise v2); one attack item
  ((HHI-D) by the Dirac Calderon route, test on de Sitter at m = 0; the span question); entities + double-wedge,
  de Sitter, HHI import. Status unchanged (reformulated).
- op.null-positivity-curved-horizons: known (state condition met on both horizons by the double-wedge state's
  restriction, existence not derivation; (H_E) v4; de Sitter at m = 0); entities + 2. Status unchanged.
- op.positivity-of-values: known (what the scoped premise now carries on de Sitter: clause (a) reduced to
  (W_Lambda) with flow invariance or a time mean; (b) unchanged); entities + de Sitter. Status unchanged.
- M2's record text applied as written: op.qft-non-abelian-gauge-fields (two in-place edits, four paragraphs,
  attack item 1 appended, entities + 2), op.qft-loops-and-renormalisation (paragraph, entity), op.charged-centre
  (sentence "The charge is a parameter..." deleted, paragraph, attack items replaced, entities + 2),
  op.wall-class-invariant (paragraph, attack item 5 rewritten, "(definite sides)", entity),
  op.order-four-anomaly-and-sixteen (one line). Statuses unchanged.
YAML parses (43 records).

## 4. End check
`flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`:
0 errors, 0 warnings, 128 info (I213 subject-neighbour notes, I126, I305). Log: /home/claude/scratch/M1/check123.log.

Stale pins for the orchestrator's repin: 63 pins on the 15 raised ids, full list in
/home/claude/scratch/M1/stale_pins.txt (bulk-hadamard @5: 9; dirac-states-restrict @4: 7; field-strength @6: 5;
scaling-limit @8: 5; dimock @3: 11; r-on-the-eternal-hole @1: 5; premise-univalence @1: 5; (H_E) @3: 4;
hadamard-dirac-states-scale @6: 3; collapse-hole-dirac-modes @2: 2; hadamard-state-gives @2: 2; instantaneous
vacuum @5: 2; dirac-causal @5: 1; haefner-nicolas @2: 1; h-e @1: 1 (the double-wedge entity)). Restatements of
(H_E) (weaker on the eternal branch) and of the scoped univalence premise (v1's clause (a) follows from v2's): the
dependants keep what they used; every unit restatement leaves conclusions unchanged.

## 5. Not done, and why
- op.charged-centre status: left open. M2 proposes settled (success clause met by the Killing-bounded result plus
  D2); the orchestrator puts it to Leon.
- op.wall-class-invariant `success` sharpening (M2's optional sentence): left for the orchestrator.
- RH's optional rename of the de Sitter entity's id to match its new title: not done (new entities are final).
- Optional pointers (HA item 4, scope note of n-plus-null-ground-state; UA decision 5, a sentence in the generator
  results that use left I_4 geometrically; UB decision 2, a dated note in (N+)): not in the brief.
- No git, no repin, no lock, no build, no full check.
