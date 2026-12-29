---
id: dark-tower-matter.h2-identification
kind: claim
version: 2
title: 'Premise H2: gauge algebras as hierarchy automorphisms'
status: postulate
region: dark-tower-matter
subject: dark-matter
tags: [dark-tower-premises, gauge-fields]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: 'authorship disclosure of T14c, the series'' standard disclaimer'
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: the premise extended to dimension four, where the stored theorem computes the automorphism algebra only'
  version: 2
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 2
  kind: restatement
  defect: 'the premise was stated as extending to the other towers an identification that the Standard-Model paper makes in dimension four, but in dimension four the identification of the automorphism algebra with the gauge algebra is itself assumed and was registered nowhere, so results using the Standard Model algebra as a gauge algebra showed no premise for it'
review: typed
locators:
  paper: T14c
  number: Premise 2.11
  label: prem:H2
  line: 189
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leons decision of 24 December 2026 (assumption audit, item 2): the premise is stated for every tower, this one included. Version 1 -> 2. The technical level restated: Leons decision of 24 December 2026 (assumption audit, item 2): the premise is stated for every tower, this one included. The lay level restated: Leons decision of 24 December 2026 (assumption audit, item 2): the premise is stated for every tower, this one included. The one-liner level restated: Leons decision of 24 December 2026 (assumption audit, item 2): the premise is stated for every tower, this one included.'
  env: premise
  context_refs:
  - standard-model.four-dimensions-forces-converse
  - standard-model.gauge-algebra-minimal-massive-composite
  typing:
    by: ai-typing-pass
    note: 'Postulate; no edges. Its four-dimensional instance is the Standard-Model paper''s gauge-algebra
      theorem (in the store as standard-model.gauge-algebra-minimal-massive-composite), which this premise
      extends to every tower. Levels pass: levels written from scratch, keeping every condition and level
      qualifier of the formal statement.'
---

## formal
The gauge algebra of a tower's matter is the automorphism algebra of its minimal massive hierarchy, constituent slots tensor pair slots, as T12's Theorem 4.1 identifies it in dimension four, at observation level \cite[Thm.~4.1, Prop.~4.3]{ButlerT12}.

\emph{Note (the premise includes this tower, 28 December 2026).} The identification is a premise in dimension four as well. Theorem \claimref{standard-model.gauge-algebra-minimal-massive-composite} computes the automorphism algebra of the minimal massive hierarchy, $\su(2) \oplus \su(3) \oplus \uu(1)$; that this algebra is the algebra of the gauge fields acting on matter is not argued there, and no stored result forces the automorphisms of a hierarchy to be local symmetries. The premise therefore reads: in every tower, the residue-six tower of ordinary matter included, the gauge algebra of the tower's matter is the automorphism algebra of its minimal massive hierarchy. Since this date the theorem carries an assumes edge to this premise, so every result that uses the Standard Model algebra as a gauge algebra holds given it.

## technical
H2 identifies the gauge algebra of a tower's matter with the automorphism algebra of its minimal massive hierarchy, the constituent slots tensored with the pair slots. This is how the Standard-Model paper identifies the gauge algebra in dimension four, at observation level; here it is taken as a premise in every tower, this one included: the Standard-Model paper computes the automorphism algebra in dimension four and does not show that the automorphisms are gauge symmetries, so the same identification is assumed there.

## lay
This is an assumption, not a result: the forces acting on a tower's matter are taken to be the symmetries of its smallest composite that can have mass. In our own tower the Standard-Model paper finds that these symmetries match the observed forces, but it does not show that a symmetry of this kind must be a force, so the assumption is made for our tower as well as for the others.

## one-liner
Premise H2: a tower's gauge algebra is the automorphism algebra of its minimal massive hierarchy, constituent slots tensor pair slots, in every tower, dimension four included, where the automorphism algebra is computed and its reading as the gauge algebra is this premise.
