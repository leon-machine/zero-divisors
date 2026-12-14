# Maintainer M1 (gate lock 0), run 2026-12-09-three-gaps: Born account, records, one scope note

Read: MAINTAINER.md, DECISIONS.md (D1 to D3), CONTRIBUTING.md (and docs/CONTRIBUTING-rules.md on amendments),
store/conventions.md ("Working with the store"), RUN.md, verify/RE.md, RG.md, RS.md, RS2.md, findings/bridges.md,
every findings/fixes-*.md, and the "Proposed text for the open-problem record", "What the maintainer would change,
exactly" and "Decisions for Leon" sections of attack-EA/EB/GA/GB/SA/SB.md. The seven new entities were not touched.
Backups of every file changed: /home/claude/scratch/M1-3g/backup/ (three entity folders, open_problems.yaml).

## 1. Entities changed (version = stored + 1; every file kept; credit list kept as a prefix plus one Claude Opus 5.5
## entry for the new version; one amendments entry; extraction.maintainer_pass_2026_12_09b added)

| id | old -> new | what |
|---|---|---|
| one-relation.measure-indifference-borns-rule-located | 4 -> 5 (restatement) | D2. Clause (c) restated: every state of (P) is a mixture of at most 2^m atom functionals with weights in k (clause (ii) of the mixtures entity), so its weights are mixtures of squared-norm ratios; the sharp state is the one-atom case (old formula kept); non-uniqueness said (clause (iii) instance), weights the same from every mixture; conditioning on records as in clause (iv) there; (GS) named as local to that entity, not a premise here. Formal intro, (d), Scope (item (1) now "a preferred decomposition"), Level and refutation, technical, lay, one-liner, title (86 chars: "...weights under (P) as mixtures of squared norms"), locator_divergence, proof (new paragraph "Clause (c), every state"). New pin synthesis.mixtures-...@1 (cone checked: it contains neither this entity nor the record chain, no cycle). New check function check_every_state_is_a_mixture_of_atom_functionals_and_conditioning_follows_the_records (premise() on mixtures and born-weights; one-mode state of weight 1/3 as two mixtures, weights of five projectors, first reduction step c = 4/3, lambda = 2/3; two-mode product state 1/3, 1/4 conditioned on n_0 sharp on no atom and a mixture 1/4, 3/4 of the atoms below the record; sharp state 3w_1 + 4w_2 stays sharp, weight 9/25); docstring and coverage.yaml updated. |
| one-relation.record-chain-votes-measurement-without-collapse | 9 -> 10 (restatement) | D2. The branch-weight sentence (formal, technical, lay, one-liner, proof) now follows the Born account v5: mixtures of squared norms for every state, a single squared norm for a sharp state; conditioning per clauses (iv), (v) of the mixtures entity, (GS) local to it; sharpness of system and records still "not shown". Pins: measure-indifference 4 -> 5, mixtures@1 added (no check.py). Arguments, gaps, premises, stance unchanged. |
| synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch | 4 -> 5 (restatement) | Item 3 (EB's finding, RE confirmed). Clause (ii) and the proof: "the running preserves k4 = .. = k7 = 0" scoped to the one family coupling used (on c*, Y_33 neglected); with both couplings it is not preserved, citing the one-loop renormalisation entity clause (iii) by \claimref (not pinned: that entity pins this one, a pin would be a cycle). No check change. |

Not changed: synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional. Its scope
sentence says the theorem "does not say that physical states are sharp on atoms", not that they must be, so the
brief's condition is not met.

Gates (flock /tmp/gate-0.lock): runcheck on the Born check.py: 6/6 PASS (the new function failed once on my own
error, remainder coefficient 2/3 for 1/3, fixed). lint --no-run: 0 errors, 0 warnings on all three. check4: Born
0 errors, check pass (I410, 2 x I405 as before); record chain 0 errors, proof-only; rung quartics 0 errors, check
pass (I405 as before).

## 2. store/open_problems.yaml (dated 9 December 2026 paragraphs; YAML parses, 41 records as before)
- op.einstein-from-the-field-theory (D1): known paragraph merging GA and GB with RG's corrections: gauge principle
  sorts and excludes none; listed maps only (completeness argued); residue (B + rho tr tr)/f0, rank two iff c in
  range(mu); four invariant curvature couplings; model A from a stored field under (M), tree level, first order,
  independent of the premises checked there, other premises argued; pure D-term excluded by the stored masses.
  Second paragraph: the clause restated as "the rung field's curvature-coupling vector lies in the range of its
  mass matrix" (argued, under (Inv)), no premise adopted; normal pair masses 2 lambda^2 (R +- r) with 16 pi^2 R' =
  3/2 g^4 + g^2 g'^2 + 1/2 g'^4, so the clause holds at one loop except at one tuned scale (argued from two
  entities, leading log); working branch heavy by stored bound; the two wordings split; A excluded by the pole
  form, C only by (L) or by no auxiliary scalar, B and D not excluded, so the clause does not suffice. In place:
  "equivalently" in the 30 November attack item replaced by "and, separately," with a dated note; xi_R mentions
  (known, attack item 3) marked "four invariant couplings for the linear field". New attack item (normal-pair
  mass with finite parts, xi_8/xi_9 as tuning not symmetry, degree-three mixings). Entities + GA, GB. Status open.
- op.curvature-coupling-across-subjects: paragraph (four couplings, F = 2(xi_N N + xi_m m + xi_8 Re Q + xi_9 Im Q);
  stored xi_R is the restriction xi_m = xi_8 = xi_9 = 0, no premise imposes it; tree reading 0 = all four zero;
  maintainer's own remark labelled argued: m, Re Q, Im Q are traceless on the eight components, so the stored
  trace weights see xi_N alone; no number changes). Attack item 3 gains a dated sentence. Entities + GB. Status
  reformulated (unchanged).
- op.positivity-of-values (D2): paragraph on the three S entities (mixtures; sharpness = purity, stored physical
  states not pure there, argued; (U) not identified with (GS); resonance scope; (GS) independent of the part's
  values, scope of one subalgebra), then the Born account restated for all states (v5, v10), sharpness no longer
  a condition of the weights. Attack item 4 "Not done: that physical states are sharp" narrowed. Entities + 3.
  Status open: success clause not met ((P) not derived; sharpness for physical states not derived, and fails for
  the stored thermal states, argued).
- op.outcome-selector-premises (D2): one paragraph; (A)'s actuality is formally the sharp condition but (A) asserts
  a datum, not a sharp state (RS H1), so (A) is not decided; symmetric-rung statement with RS H3's correction;
  weights of (P) no longer presuppose a sharp state. Entities + 2. Status open.
- op.qft-non-abelian-gauge-fields: paragraph on the broken-phase identity ((R), (Sh), (Y); every invariant
  potential and stationary point, tadpole explicit; 8 - 8 - 8 + 8; any Yukawa pattern; tree point not the
  one-loop stationary point on the flat valley; (Sh) for chiral loops needs the stored BMHV counterterms). Attack
  item 1 gains "done for the two-point identity". Entities + EA. Status partial.
- op.qft-bosons-and-the-rung-field (D3): paragraph (D-term action not closed; W''/k10 a forced counterterm by
  Leon's decision; odd quartics and bilinear kinetic term with both couplings; the stored branch preservation
  holds for one coupling (rung quartics v5); Yukawa pattern not fixed: four numbers, two after completion, both
  needed, phase of z physical only relative to k8, k9, Re Q or Q = -H^2; normal pair runs; matching-scale reading
  of m_h argued, adopts nothing, no scale). Attack item 1 reworded, item 3 dated note. Entities + EB, EA. Status
  partial.

## 3. End check
`flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`: 0 errors,
4 warnings, 129 info (I213, I126, I305). Log: /home/claude/scratch/M1-3g/check123.log. The 4 warnings are W215
(proof never cites a pinned premise) on four of this run's new entities, which I may not change:
broken-phase (four pins uncited), mixtures (tower.ladder-pairs-satisfy-car-vectors), restrictions (born-weights,
mixtures), sharpness-is-purity (records-of-unbounded-length). None on entities I touched. For the orchestrator.

Stale pins for the orchestrator's repin (2):
- synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings: rung quartics @4 -> @5
  (restatement narrows the branch clause to one coupling; that entity uses clause (ii) at y1 = y2 = 0, unaffected).
- pred.no-objective-collapse (store/predictions): record chain @9 -> @10 (restatement of the weight sentence only;
  the stance is unchanged).
No one else pins the Born account (only the record chain, repinned here).

## 4. Not done, and why
- Notes suggested by attackers but not in this brief: (KF) v6 and the one-loop gauge-field entity citing the
  broken-phase identity; the shortened sentence for op.qft-loops-and-renormalisation (EA); dated note on the
  D-term action entity's Scope (EB 3); note on synthesis.first-order-field-with-one-scalar-mixing-in-two-frames
  (GA); note on synthesis.state-of-a-new-rung-... (SB 3).
- The W215 fixes and the GB/GA cross-citations by \claimref inside the new entities: the entities are final here.
- Decisions left for Leon (not taken): whether clause (U) is read with a wider scope or (GS) becomes a premise;
  status of the fields-that-can-mix entity (proved with argued clause (vii) in the formal list); linear or
  constrained rung field for the gravitational clause; imports of the literature cited from memory.
- op.positivity-of-values `success` still says "a derivation of sharpness on an atom for physical states would
  settle the Born-rule part given (P)"; after D2 that sentence is stronger than needed for the weights. Not
  edited (success texts are Leon's); suggest rewording it to ask for a preferred decomposition or for (GS).
- No git, no repin, no lock, no build, no full check, no mutants.
