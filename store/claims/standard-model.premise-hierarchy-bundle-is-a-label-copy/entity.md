---
id: standard-model.premise-hierarchy-bundle-is-a-label-copy
kind: claim
version: 1
title: 'Premise: the hierarchy bundle, a label copy of the slot and pair spaces'
status: postulate
region: standard-model
subject: standard-model
tags: [gauge-fields, ledger-audit]
proposed_by:
  kind: ai
  session: maintainer-2026-12-28
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal and drafting
  source: 'maintainer pass 2026-12-28 (assumption audit)'
review: draft
lineage:
  motivated_by:
  - standard-model.connection-forced
  - standard-model.pair-mixing-not-colour
  - standard-model.gauge-algebra-minimal-massive-composite
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 6. The label copy was stated in standard-model.pair-mixing-not-colour (iii) and as the opening hypothesis of standard-model.connection-forced, a proved result with no assumes edge; no postulate stated it. An assumes edge is added from standard-model.connection-forced. The three placements of the copy (this bundle, Hypothesis (R), clause (a) of the slot-module premise) are recorded as not proved equivalent.'
---

## formal
\emph{Premise (label copy).} Matter fields over the invertible region are sections of $\mathcal{S} \otimes \mathcal{H}$, where $\mathcal{S}$ is the conformal spinor bundle (Fact \claimref{standard-model.imported-tractor-bundle-spinor-bundle-their}) and $\mathcal{H}$, the hierarchy bundle, is a second complex vector bundle of rank six whose fibre carries the factorisation $\C^{2} \otimes \C^{3}$ and its Hermitian structure. The factor $\C^{3}$ is a copy of the pair space $W$ of the conformal spinor and the factor $\C^{2}$ a copy of the slot space of a two-spinor composite, carried alongside $\mathcal{S}$ as labels: the gauge algebra $\su(2) \oplus \su(3) \oplus \uu(1)$ of Theorem \claimref{standard-model.gauge-algebra-minimal-massive-composite} acts on $\mathcal{H}$ and trivially on $\mathcal{S}$, so that it commutes with the conformal connection.

\emph{Why it is a premise.} The pair mixing $U(3)$ of the conformal spinor's own three modes is neither a subgroup of the conformal group nor an internal symmetry: no non-scalar operator on the conformal spinor's Fock space commutes with the conformal algebra (Theorem \claimref{standard-model.pair-mixing-not-colour}, (i) and (ii)). Colour therefore cannot act on the spinor's own pairs, and the store places it on a copy. That a copy exists, that it is a separate tensor factor, and that the matter fields carry it, are assumed: the result that forces the form of the connection (Theorem \claimref{standard-model.connection-forced}) begins from sections of $\mathcal{S} \otimes \mathcal{H}$ and does not derive that bundle. The copy is also placed differently in different entries (a bundle alongside the spinor bundle here; the rung module of Hypothesis \claimref{rungs.hyp-r-rung-reading}; the pair system of clause (a) of Premise \claimref{standard-model.slot-module-hypothesis}), and no stored result proves these placements equivalent.

\emph{Standing.} With Premise \claimref{dark-tower-matter.h2-identification} this is what the gauge theory of the series adds to the algebra: the first says the automorphism algebra of the hierarchy is the gauge algebra, this one says what bundle it acts on. \emph{Refutation.} It is refuted by a stored derivation of the internal quantum numbers on the conformal spinor's own modes, compatible with the conformal algebra, or by a proof that no placement of the copy is consistent with both Hypothesis \claimref{rungs.hyp-r-rung-reading} and the slot-module premise.

## technical
Matter fields are sections of the conformal spinor bundle tensored with a second bundle of rank six, the hierarchy bundle, whose fibre is a copy of the slot space tensored with a copy of the pair space. The gauge algebra acts on that copy and not on the conformal spinor, so it commutes with the conformal connection.

The copy is needed because the mixing of the conformal spinor's own three pairs is not an internal symmetry, which is a stored theorem. That a copy exists as a separate tensor factor carried by matter is assumed; the theorem that forces the connection starts from it. The copy is placed in three ways across the store, and their equivalence is not proved. The connection result now assumes this premise.

## lay
The strong force needs three colours, and the series finds the number three in the structure of its basic spinor. But a stored theorem shows that the spinor's own three-fold structure cannot be colour, because rotating it would also change the particle's momentum. The series therefore attaches a separate copy of that structure to each matter field, as a set of labels, and lets the forces act on the copy. Attaching the copy is an assumption. It was written into the opening line of a theorem; it is now stated as a premise, so the results on the forces show that they rest on it.

## one-liner
Premise: matter fields are sections of the conformal spinor bundle tensored with a rank-six hierarchy bundle, a label copy of the slot and pair spaces on which the gauge algebra acts; the conformal spinor's own pair mixing is provably not internal, so the copy is assumed, not derived.
