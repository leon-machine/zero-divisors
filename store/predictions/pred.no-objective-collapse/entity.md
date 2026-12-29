---
id: pred.no-objective-collapse
kind: prediction
version: 3
title: No objective-collapse signature
status: live
subject: one-relation
tags: [live-prediction, measurement-and-records]
region: programme
proposed_by:
  kind: extraction
  session: full-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T16, deposited version
- name: Claude Fable 5.2
  role: 'note at the maintainers decision: the withdrawn settling predictions stance and observable carried here'
  version: 3
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 3
  kind: restatement
  defect: 'a separate prediction with no derivation restated one clause of this one; it is withdrawn and its observable is recorded here'
review: typed
kill_condition:
  threshold: One confirmed collapse signature
  data_source: Collapse-model tests
  registered: 2026-08 (T17 stance table, row 12)
observations:
- date: 2026-01
  dataset: XENONnT; nanoparticle interferometry
  result: No collapse signature. XENONnT bounds Markovian CSL at lambda/rC^2 below 3.0e-3 per second per
    square metre (90%), excluding the originally proposed CSL range; sodium-cluster interferometry above
    170,000 amu shows full quantum behaviour. Only a detection would decide the prediction.
  verdict: consistent
  source: XENON, arXiv:2506.05507 (2025); Pedalino et al., Nature (2025)
- date: 2026-08
  dataset: Collapse-model tests
  result: 'Collapse-model tests: null to date.'
  verdict: consistent
  source: T17 stance table, row 12
- date: 2026-10
  dataset: 'XENONnT spontaneous radiation; Gran Sasso review (row carried from the withdrawn pred.no-gravitational-settling)'
  result: 'XENONnT gives R0 above 4.5e-10 m (95%), superseding the Majorana Demonstrators 2.5e-10 m; parameter-free Markovian Diosi-Penrose is excluded. Penroses lifetime criterion on its own, coloured-noise and dissipative variants are not excluded, and no second-scale superposition test exists yet.'
  verdict: consistent
  source: 'XENON, arXiv:2506.05507 (2025); Curceanu, Bortolotti, Diosi, Manti and Piscicchia, arXiv:2610.35608 (2026)'
locators:
  paper: T16
  number: T17 stance 12
  label: tab:stances
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 27: pred.no-gravitational-settling withdrawn in favour of pred.no-objective-collapse. Version 2 -> 3.'
  maintainer_pass_pin_review:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Pin review: one-relation.record-chain-votes-measurement-without-collapse repinned 6 -> 7 after reviewing its B3 restatement (it now assumes the postulate one-relation.recorded-sectors-superselected-premise where it cited Remark rem:recording; the conclusion is unchanged); the use here holds as cited.'
  small_findings_pass:
    by: ai-small-findings-pass
    date: 2026-10-22
    finding: VALUES L8
    open_problem: op.small-findings
    note: 'One-liner now says the prediction rests on the record-chain account and its premises (including irreversible recording, indifference and Hypothesis (S); the full list is the derived holds_given), as the technical and lay levels already do.'
  env: table row
  source: T17 tab:stances
  typing:
    by: ai-typing-pass
    note: 'Basis edge to the record-chain proposition kept; kill condition untouched. Levels pass: the
      formal is unconditional; the lay level now says, as the technical does, that the prediction rests
      on the record-chain account under its premises.'
derivations:
- name: basis
  uses:
  - one-relation.record-chain-votes-measurement-without-collapse@10
---

## formal
No objective-collapse signature: no spontaneous-localisation noise, no gravitationally induced collapse.

\emph{Note (28 December 2026).} This prediction now also carries the stance registered on 12 October 2026 as a separate prediction and withdrawn as a separate id on 28 December 2026: gravity does not by itself end a superposition of masses, the joint state evolving unitarily. Its observable, kept here: no loss of coherence in a superposed mass that is attributable to gravity beyond environmental, time-dilation, horizon, gravitational-wave background, Newtonian-noise and emitted-radiation decoherence, in superpositions of the scale proposed for tests of gravity-mediated entanglement held coherent for $1$ to $2.5$ s. That stance had no derivation in the store: it is the unitarity clause (P-ii) of Premise \claimref{synthesis.premise-element-reading-and-premises-of-the-entangling-phase} restated, and it excludes gravitational collapse models without testing the series against standard quantum mechanics.

## technical
The prediction is that no objective-collapse signature will be found at any sensitivity: no spontaneous-localisation noise and no gravitationally induced collapse. It rests on the record-chain account of measurement, under its premises, in which all branches are occupied and a collapse mechanism would be the uncaused selector the framework forbids. Null results are consistent with it, and one confirmed collapse signature refutes it together with the counting argument behind it.

## lay
Some proposed theories say quantum superpositions collapse on their own, perhaps because of gravity, and these would leave tiny detectable traces such as extra random noise. This framework predicts that no such traces exist at any level of sensitivity. The prediction rests on the framework's account of measurement, under that account's premises. Experiments so far have found none, and a single confirmed detection would refute the prediction together with the argument behind it.

## one-liner
Under the record-chain account of measurement and its premises, including irreversible recording, indifference and Hypothesis (S), no objective-collapse signature, neither spontaneous-localisation noise nor gravitationally induced collapse, will be found at any sensitivity.
