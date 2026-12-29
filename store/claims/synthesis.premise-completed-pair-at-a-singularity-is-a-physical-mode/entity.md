---
id: synthesis.premise-completed-pair-at-a-singularity-is-a-physical-mode
kind: claim
version: 1
title: 'Premise (T$_{\mathrm{sing}}$): the completed pair at a singularity is a physical mode'
status: postulate
region: synthesis
subject: singularity
tags: [boundary-modes, transport-algorithm, ledger-audit]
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
- obj.hawking.boundary-mode-algebra-windows-boost-dynamics
lineage:
  motivated_by:
  - transport.transport-principle
  - sheaf.one-sided-completion-singularity
  - hawking.i-state
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 1. The assumption audit of 24 December found that no postulate stated the physical reading of the transport principle: the transport roots are proved claims, and the reading entered through the collar data of sheaf.one-sided-completion-singularity and a sentence in the definition obj.hawking.boundary-mode-algebra-windows-boost-dynamics. This premise states the part of the reading that concerns the singular boundary. An assumes edge is added from hawking.i-state.'
---

## formal
\emph{Premise (T$_{\mathrm{sing}}$).} Where the gravitational gauge field fails to invert, the transport principle (Theorem \claimref{transport.transport-principle}) adjoins a hyperbolic plane, one direction of square $+1$ and one of square $-1$, and over the singular boundary the one-sided completion carries a ladder pair $k, k^{*}$ with $kk^{*} + k^{*}k = 1$ and $k^{2} = (k^{*})^{2} = 0$ (Theorem \claimref{sheaf.one-sided-completion-singularity}). The premise is that this pair is a physical fermionic mode: the boundary modes of Definition \claimref{obj.hawking.boundary-mode-algebra-windows-boost-dynamics}, one ladder pair for each point of the blown-up singular boundary, are degrees of freedom of the hole, they carry a state, and the algebra they generate, with its boost dynamics, is the algebra on which the hole's thermal state, its entropy count and its information balance are computed.

\emph{What is not a theorem.} The transport principle and the one-sided completion are results of algebra: a failed division has a unique minimal totalisation, and it can be performed at the Schwarzschild singularity with chosen collar data. That the totalised description is the physical one at a singularity is an interpretive step. The definition of the boundary-mode algebra makes that step and flags it, and a definition appears in no result's premises; before 28 December 2026 no postulate of the store stated it.

\emph{What tests it.} The premise is tested only by results in which the adjoined pair does work that a regular quantum field on the exterior does not do. Results that recover the Hawking temperature under the edge, window and quasi-freeness premises do not test it, since any state regular on a horizon gives the same temperature. It is refuted if a prediction that needs the boundary modes as degrees of freedom of the hole, and not only a regular exterior state, fails.

\emph{Where it is counted.} The I-state (Theorem \claimref{hawking.i-state}) is the first result that puts a state on the boundary-mode algebra; since 28 December 2026 it carries an assumes edge to this premise, so every result in its future cone holds given it.

## technical
The transport principle adjoins a hyperbolic plane where the gravitational gauge field fails to invert, and the one-sided completion carries a ladder pair over the singular boundary. This premise states the reading the series gives that pair: it is a physical fermionic mode, the boundary modes are degrees of freedom of the hole and carry a state, and their algebra with its boost dynamics is where the thermal state, the entropy count and the information balance are computed.

The principle and the completion are algebra; that the totalised description is physical at a singularity is an interpretive step, made in the definition of the boundary-mode algebra and until now stated by no postulate. The premise is tested only where the adjoined pair does work that a regular exterior field does not; recovering the Hawking temperature does not test it. The I-state carries the assumes edge, so its future cone holds given the premise.

## lay
Where the equations of gravity break down, the series repairs the algebra by adding two new directions, and the repair produces a pair of operators that behave like a single switch that is on or off. The series reads that switch as a real physical thing: a degree of freedom of the black hole that can hold a state. The repair itself is mathematics and is proved. That the repaired description is what nature does at a singularity is an assumption, and this entry states it so that every result built on it shows it. Getting the right black-hole temperature does not test the assumption, because any well-behaved state near a horizon gives that temperature.

## one-liner
Premise (T$_{\mathrm{sing}}$): the ladder pair that the one-sided completion carries over a singular boundary is a physical fermionic mode, a degree of freedom of the hole carrying a state; the transport principle is algebra and does not assert this, and the I-state and its future cone hold given it.
