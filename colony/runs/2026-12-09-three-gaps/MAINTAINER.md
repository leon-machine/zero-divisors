# Maintainer pass after run 2026-12-09-three-gaps (acting for Leon)

LAB = /home/claude/zero-divisors (branch run/2026-12-09-three-gaps). One maintainer agent (M1, lock 0). Edit store/
directly. No git changes, no spawning, no killing processes, no tp repin / lock / build / full six-layer check.
Read first: CONTRIBUTING.md, store/conventions.md, RUN.md, DECISIONS.md, every verify/*.md, findings/bridges.md,
findings/fixes-*.md, and the attackers' "Proposed text for the open-problem record" and "What the maintainer would
change, exactly" sections in findings/attack-*.md. The run's seven new entities are final: do not change their
content.

## Rules
- Changing an existing entity: version + 1, keep every file, add `extraction.maintainer_pass_2026_12_09b`
  {by: maintainer-2026-12-09, date: '2026-12-09', note: one sentence}, a credit entry (Claude Opus 5.5, maintainer
  pass, version <new>, source maintainer pass 2026-12-09), and the amendments entry the tooling requires.
- After changing a check: flock /tmp/gate-0.lock python3 colony/runcheck.py <folder>/check.py, then check4.
- House style; no agent, run or method names in store text; no em dashes; every claim in GA language.
- At the end: flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon
  2>&1 | tail -60; fix errors on entities you touched; list stale pins for the orchestrator's repin.
- Write colony/runs/2026-12-09-three-gaps/maintainer-M1.md (each change old -> new version; not done and why).
  Reply with its summary in at most 12 lines.

## Work
1. D2, the Born account: restate one-relation.measure-indifference-borns-rule-located (and the corresponding
   sentence of one-relation.record-chain-votes-measurement-without-collapse, if it says weights hold only for a
   state sharp on an atom) so the weights are stated for every state under (P) as mixtures of atom functionals with
   weights in the field, citing synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp
   (clause (ii)); sharpness becomes the special case in which the weight is a single squared-norm ratio; the
   non-uniqueness of the mixture is said; conditioning on records follows that entity's clause on what conditioning
   leaves sharp; (GS) stays a local hypothesis of that entity. Pin the new entity where the restated text uses it
   (check its cone does not create a cycle). Do the same one-sentence update on
   synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional only if its scope
   sentence says physical states must be sharp.
2. Records in store/open_problems.yaml (dated 9 December paragraphs merging attackers' proposed text with the
   referees' corrections; statuses unchanged unless a success clause is met, say why):
   - op.einstein-from-the-field-theory (D1): the clause restated at first order on the stored content as "the rung
     field's curvature-coupling vector lies in the range of its mass matrix"; the gauge principle sorts a further
     variable and excludes none; the clause is independent of the premises checked (tree level, first order); the
     normal pair gets a one-loop mass (leading log) so the clause holds at one loop except at one tuned scale
     (argued from two entities); split "no further gravitational field" from "no further state at null momentum"
     wherever the record says "equivalently"; models B and D are not excluded by the clause.
   - op.curvature-coupling-across-subjects: the linear rung field has four invariant curvature couplings, not one.
   - op.positivity-of-values and op.outcome-selector-premises (D2): sharpness on an atom is purity; the stored
     physical states are not pure; every state is a mixture of atom functionals; what conditioning on a record
     leaves sharp; (GS) independent of the part's values; the Born account restated for all states as mixtures.
   - op.qft-non-abelian-gauge-fields: the broken-phase one-loop Slavnov-Taylor identity of the two doublets
     (hypotheses (R), (Sh), (Y)); the tree point is not the one-loop stationary point on the flat valley.
   - op.qft-bosons-and-the-rung-field (D3): the D-term action is not closed at one loop; k10 / W'' forced
     counterterms; the Yukawa pattern of the two doublets is not fixed by the store (two couplings, phase physical
     only relative to k8, k9, Re Q or Q = -H^2); the matching-scale reading of m_h is argued and adopts nothing.
3. Notes the referees asked for on existing entities, only if quick (version + 1 each): the stored rung-field
   running entity whose clause "branch k4..k7 = 0 is preserved" holds only for one family coupling (EB's finding):
   add the scope sentence.
