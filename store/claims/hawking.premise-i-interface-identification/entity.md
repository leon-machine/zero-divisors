---
id: hawking.premise-i-interface-identification
kind: claim
version: 2
title: 'Premise (I): the interface identification'
status: postulate
region: hawking
subject: thermality
tags: [thermal-premises, radiation-spectrum]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T07, deposited version
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: the clause on late ingoing quanta added'
  version: 2
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 2
  kind: restatement
  defect: 'the premise stated only that horizon occupancies are carried outward; the flux formula it supports also needs the late ingoing modes to be empty, which a stored theorem had identified and the premise had never stated'
review: typed
locators:
  paper: T07
  number: within Asm 5.4
  label: ''
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 7: the clause on late ingoing quanta, which the flux formula needs, stated. Version 1 -> 2. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 7: the clause on late ingoing quanta, which the flux formula needs, stated. The lay level restated: Leon''s decision of 24 December 2026 (assumption audit), item 7: the clause on late ingoing quanta, which the flux formula needs, stated. The one-liner level restated: Leon''s decision of 24 December 2026 (assumption audit), item 7: the clause on late ingoing quanta, which the flux formula needs, stated.'
  env: named premise inside an assembly
  repair:
    notes:
    - 'created after review: a named non-theorem joint, stated inside the assembly'
  typing:
    by: ai-typing-pass
    note: Postulate; no edges to review.
---

## formal
\emph{Premise (I), the interface identification.} It has two clauses.
\begin{enumerate}
\item[(a)] \emph{(Carriage.)} The horizon-sector state feeds the exterior modes in the standard way, i.e.\ the occupancy of each near-horizon channel is carried to the corresponding asymptotic channel by the exterior propagation.
\item[(b)] \emph{(No late ingoing quanta.)} The late-time modes that enter the exterior from past null infinity are unoccupied, and are uncorrelated with the horizon channels.
\end{enumerate}
\emph{Why clause (b) is part of the premise.} An asymptotic outgoing mode is a mixture of a horizon channel and an ingoing channel reflected by the barrier, and its occupancy is $Tn_{1} + (1 - T)n_{2}$, with $T$ the transmission coefficient, $n_{1}$ the horizon occupancy and $n_{2}$ the ingoing one (Theorem \claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}(iii)). The flux formula $\Gamma n$ of Proposition \claimref{hawking.greybody-inheritance-under-interface-premise} is the case $n_{2} = 0$. Clause (a) does not fix $n_{2}$, and the regularity of the state at the horizon does not fix it either (the Reading of that theorem): in the state that is thermal on the whole exterior, $n_{2} = n_{1}$ and the net flux vanishes. Clause (b) was not stated before 28 December 2026.

\emph{Standing.} For a black hole formed by collapse from a state that is the vacuum at past null infinity, clause (b) is a property of the initial state and clause (a) is a statement of scattering theory, proved in published cases (for the Dirac field in the collapse of a rotating charged star to a Kerr-Newman hole, H\"afner 2009, arXiv:math/0612501, not yet imported). For the eternal hole, clause (b) is a choice of state. \emph{Refutation.} The premise is refuted for a stored state whose late ingoing modes are shown to be occupied.

## technical
Premise (I) has two clauses. (a) The occupancy of each near-horizon channel is carried by the exterior propagation to the corresponding asymptotic channel. (b) The late-time modes entering from past null infinity are unoccupied and uncorrelated with the horizon channels.

Clause (b) is needed because an outgoing mode at infinity mixes a horizon channel with an ingoing channel reflected by the barrier; its occupancy is the transmission coefficient times the horizon occupancy plus the reflection coefficient times the ingoing one. The stored flux formula is the case of empty ingoing modes. Neither clause (a) nor regularity at the horizon fixes the ingoing occupancy, and in the state thermal on the whole exterior the net flux is zero. For a hole formed by collapse from the vacuum, (b) is a property of the initial state; for the eternal hole it is a choice.

## lay
This premise assumes two things. First, whatever the horizon state puts into each outgoing channel is carried out to distant observers in the ordinary way. Second, nothing is coming in from far away at late times. The second is needed because part of what a distant observer sees is incoming radiation reflected back by the hole's surroundings; if the incoming radiation were as hot as the hole, the hole would not lose energy at all. Both are assumptions, not theorems of the framework.

## one-liner
Premise (I): the occupancy of each near-horizon channel is carried to the corresponding asymptotic channel by the exterior propagation, and the late ingoing modes are unoccupied; the second clause is what makes the flux the transmission coefficient times the horizon occupancy.
