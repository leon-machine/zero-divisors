---
id: dark-matter.premise-frozen-phase-sector-decomposition
kind: claim
version: 1
title: 'Premise: the frozen-phase sector decomposition'
status: postulate
region: dark-matter
subject: dark-matter
tags: [superselection, premises-p1-p5, ledger-audit]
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
about:
- obj.dark-matter.frozen-phase-operators
lineage:
  motivated_by:
  - dark-matter.superselected-hence-dark-exactly-stable
  - dark-matter.p1-single-frozen-point
  - dark-matter.residue-soldered-invariant-not-algebraic-one
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 5. The hypothesis was stated in the definition obj.dark-matter.frozen-phase-operators (its text says it is stated as a hypothesis and carried as one), and an object''s about links are not logical, so no result''s premises showed it. The definition is kept as the definition of a frozen-phase local operator; the hypothesis is this premise. An assumes edge is added from dark-matter.superselected-hence-dark-exactly-stable.'
---

## formal
\emph{Premise (sector decomposition).} The state space of the frozen phase is the direct sum over residues $r$ of sectors, the $r$-th a module over the soldered algebra $(A_{r}, V_{r})$ of tower $r$ (Theorem \claimref{dark-matter.residue-soldered-invariant-not-algebraic-one}), and a frozen-phase local operator is a section of one tower's soldered Clifford bundle: built, fibrewise, from that tower's soldering by Clifford multiplication and the connection it defines, with gravity entering every sector only through the stress-energy coupling of the one shared metric (Premise \claimref{dark-matter.p1-single-frozen-point}). This is the hypothesis stated in Definition \claimref{obj.dark-matter.frozen-phase-operators}.

\emph{What it does.} Under it the tower charge is superselected away from walls, because no local operator joins two residues (Theorem \claimref{dark-matter.superselected-hence-dark-exactly-stable}, step 1). The absence of a non-gravitational portal between towers, kinetic mixing included, is therefore a consequence of what the premise admits as a local operator, and is not derived from a dynamics: an operator built from two towers' solderings at once is excluded by the premise, not by a theorem.

\emph{Standing.} It is the operational reading of the single frozen point, assumed. \emph{Refutation.} It is refuted by a stored local operator of the frozen phase that is built from more than one tower's soldering and is not excluded by a stated principle, or by an observed non-gravitational interaction of dark matter with ordinary matter.

## technical
The frozen phase's state space is a direct sum of sectors, one for each residue, each a module over its tower's soldered algebra, and a local operator is built from one tower's soldering only; gravity enters every sector through the shared metric alone. The definition of frozen-phase local operators states this as a hypothesis, and a definition appears in no result's premises.

Under it no local operator joins two residues, so the tower charge is superselected and no non-gravitational portal exists. That conclusion follows from what counts as a local operator, not from a dynamics. The result on exact dark stability now assumes this premise.

## lay
The series treats each tower as its own sealed sector: every allowed local operation is built from a single tower's structure, and towers feel one another only through gravity. That is why its dark matter cannot interact with ordinary matter in any other way. This sealing is an assumption about what counts as an allowed operation. It was written into a definition; it is now stated as a premise, so the results on exact darkness and stability show that they rest on it.

## one-liner
Premise: the frozen phase's state space is a direct sum of per-residue sectors, and a local operator is built from one tower's soldering only, gravity entering through the shared metric; the absence of any non-gravitational portal follows from this choice of local operators, not from a dynamics.
