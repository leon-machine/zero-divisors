---
id: scrambling.indifference-structural-premise-series
kind: claim
version: 3
title: Indifference, structural premise of the series
status: postulate
region: scrambling
subject: programme
tags: [indifference]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T08, deposited version
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: the three principles named, with their users'
  version: 3
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 3
  kind: restatement
  defect: 'one unscoped sentence covered three different principles, of which the family use needs the symmetric choice and the sphere use the generic one; a stored theorem shows that the sphere does not follow from symmetry'
review: typed
locators:
  paper: T08
  number: Principle 5.4
  label: prin:indiff
  line: 867
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Dated note at the technical level, the formal level and the version kept: Leon''s decision of 30 December 2026 on the wording, that the parenthesis covers the data of a solution, so that an actual string of rung values, an allocation of rungs to events and an order of events are excluded. No clause of the premise is changed.'
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 16: the three principles the premise is used as, named. Version 2 -> 3. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 16: the three principles the premise is used as, named. The lay level restated: Leon''s decision of 24 December 2026 (assumption audit), item 16: the three principles the premise is used as, named. The one-liner level restated: Leon''s decision of 24 December 2026 (assumption audit), item 16: the three principles the premise is used as, named.'
  typing:
    by: ai-typing-pass
    note: 'Made a postulate: the paper states this as a premise, not a theorem; the derivation, checked_by
      and proof file (which only repeated the statement) were removed and dependants now take it under
      assumes.'
  env: principle
  flags:
  - 'summary principle: derivation is its cited theorems'
---

## formal
The framework forbids uncaused structure: a construction may not carry distinctions (partitions, assignments, orderings) that nothing in the framework determines. \emph{Provenance and level:} this is the structural principle used to order the family faces, applied here at the declared level; it is a premise of the derivation below, not a theorem, and is flagged as such.

\emph{Three principles under one name (28 December 2026).} The stored uses of this premise apply three different principles, and a result that cites the premise uses one of them.
\begin{itemize}
\item[(S)] \emph{Symmetry.} Where a symmetry acts and nothing in the framework breaks it, weights are equal along its orbits and the invariant choice is taken. This is the reading of the families instrument (\claimref{families.imported-indifference-instrument}), which puts the source of the family masses on the democratic line, and of the one-relation instrument (\claimref{one-relation.imported-indifference-instrument}); Premise \claimref{dark-matter.p2-indifference} is its separately registered form on the reversal orbit.
\item[(G)] \emph{Genericity.} Where a choice is made with no preference, the construction is the one such a choice lands on with probability one for the invariant measure class. This is the reading of the sphere theorem (\claimref{scrambling.principality-indifference-sphere}), and through it of the sphere clause of \claimref{dark-energy.imported-walls-sphere-theorem} and step (4) of \claimref{dark-energy.lift-inherits-no-go-steps-itemised}.
\item[(X)] \emph{Indexicality.} Where every sector is occupied, which one is ours has no dynamical answer. This is the clause the one-relation instrument takes from the dark-matter premise.
\end{itemize}
The three are not interchangeable, and none follows from another. Applied to the $\mathfrak{su}(2)$ structures on the matrix algebra of the boundary modes, (S) selects the zero map and not the sphere (Theorem \claimref{synthesis.principality-is-genericity}(i)); applied to the space of the family faces, (G) gives an anisotropic direction almost surely and not the democratic line. The uses do not contradict one another, since their domains differ, but each takes the reading that its domain needs, and a use is conditional on its own clause. A fourth reading, that no invariant block decomposition exists (irreducibility), would give the sphere without a measure; it is not adopted and would be a premise of its own.

## technical
The principle of indifference forbids uncaused structure: a construction may not carry distinctions, such as partitions, assignments or orderings, that nothing in the framework determines. Concretely, if the framework supplies no datum that singles out one partition $n = n_1 + \dots + n_k$ of a set of modes over another, a construction may not rely on such a partition.

It is a premise, not a theorem, applied at the declared level and flagged wherever it is used. It is the principle used to order the family faces, and here it is the premise of the derivation that selects the principal embedding for the boundary modes.

The stored uses apply three different principles under this name. Symmetry: weights are equal along the orbits of an unbroken symmetry and the invariant choice is taken (the family instrument and the democratic line; the dark-matter premise P2 is its registered form on the reversal orbit). Genericity: an unpreferred choice is the one that holds with probability one for the invariant measure class (the sphere theorem and what rests on it). Indexicality: where every sector is occupied, which is ours has no dynamical answer. They are not interchangeable: symmetry applied to the boundary modes' matrix algebra selects the zero map, not the sphere, and genericity applied to the family faces gives an anisotropic direction, not the democratic line. Each use is conditional on its own clause.

\emph{Note (30 December 2026), no clause changed.} The parenthesis ``(partitions, assignments, orderings)'' of the first sentence covers the data of a solution and not only constructions. By that reading, a decision about the wording and not a theorem, three data that nothing in the framework determines are excluded: an actual string of rung values on the tower, an allocation of rungs to events, and an order of events. The selector of measurement outcomes that would read such a string is excluded with them (\claimref{synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs}). The reading was decided for these data; what it means for data that the series holds by a premise of their own, such as the flag (\claimref{dark-matter.premise-flag-as-datum}), was not part of the question.

## lay
This is an assumption, not a result: the theory may not build in distinctions that nothing in it explains. If the theory gives no reason to split things into groups, or to label one of them first, then no construction is allowed to do so. The series uses this rule repeatedly and marks each place where it does. The series in fact uses this rule in three different senses: take the symmetric option when a symmetry is unbroken; take the typical option when a choice is made with no preference; and do not ask why our sector is ours when all sectors are occupied. The three are different assumptions, and they can give different answers to the same question, so each place that uses the rule depends on the sense it uses.

## one-liner
A construction may not carry distinctions that nothing in the framework determines; this is a declared premise of the series, not a theorem. Its stored uses are three different principles (symmetry, genericity, indexicality), and each use is conditional on its own.
