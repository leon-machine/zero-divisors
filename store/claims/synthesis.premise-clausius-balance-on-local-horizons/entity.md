---
id: synthesis.premise-clausius-balance-on-local-horizons
kind: claim
version: 1
title: 'Premise (Cl): the Clausius balance on local horizons, with the whole stress as source'
status: postulate
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, horizons, thermal-premises, ledger-audit]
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
  - synthesis.einstein-equations-from-c-loc-and-clausius
  - synthesis.c-loc-local-horizon-premise
  - synthesis.imported-jacobson-clausius-1995
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 4. Hypothesis (H1) of synthesis.einstein-equations-from-c-loc-and-clausius was stated inside the theorem, whose only assumes edge was to (C_loc); it carries the Clausius balance and the clause that the whole stress is the source (recorded on 2 November 2026 as a clause, not a postulate). An assumes edge is added from that theorem; its statement is unchanged.'
---

## formal
\emph{Premise (Cl).} Let $(\hb, \Omega)$ be a gravitational field on four-dimensional flat spacetime and $U$ a connected open part of its invertible region, with matter described there by a real symmetric linear map $a \mapsto T(a)$ on physical vectors. For every $p \in U$, every future physically null $k$ at $p$ and every small patch of the local Rindler horizon $\mathcal{H}_{p,k}$ of Premise \claimref{synthesis.c-loc-local-horizon-premise}, the boost energy of the matter crossing the patch,
\[
\delta Q \;=\; \int \chi \cdot T(k)\,d\lambda\,d\mathcal{A},
\]
with $\chi$ the approximate boost Killing field of the patch, equals $T_{\chi}\,\delta S$, where $T_{\chi}$ is the temperature in the time of $\chi$ and $\delta S$ is the change of the horizon's entropy alone, read as differences. This is hypothesis (H1) of Theorem \claimref{synthesis.einstein-equations-from-c-loc-and-clausius}, taken from Jacobson's argument (Fact \claimref{synthesis.imported-jacobson-clausius-1995}).

\emph{What it contains that the local-horizon premise does not.} Premise \claimref{synthesis.c-loc-local-horizon-premise} gives the entropy of a cut and the temperature of the selected state. It does not say that heat and entropy balance on a patch, and it does not say what the heat is. This premise says both: (a) the balance holds, patch by patch, at leading order; (b) the heat is the boost energy of the whole stress $T$, trace-free part included, so that the whole stress is the source of the gravitational field.

\emph{Standing.} With the local-horizon premise it yields $\mathcal{R}(a) + 8\pi G_{\mathrm{cl}}\,T(a) = (\Lambda + 4\pi G_{\mathrm{cl}}\,\tau)\,a$ on $U$ (the theorem above), so it carries as much of the weight of Einstein's equations on that route as the local-horizon premise does. It is a thermodynamic postulate about the gravitational field and is derived from nothing in the store. Hypotheses (H2) to (H4) of the theorem (the thin patch, a conserved $C^{1}$ stress, four dimensions) are regularity and setting and stay with the theorem. \emph{Refutation.} It is refuted by a stored derivation of the field equations in which the source differs from the whole stress, or by a stored state for which the balance fails on a patch at leading order.

## technical
On every small patch of every local Rindler horizon, the boost energy of the matter crossing the patch equals the temperature times the change of the horizon's entropy. This is Jacobson's Clausius relation, hypothesis (H1) of the stored derivation of Einstein's equations from the local-horizon premise.

The local-horizon premise supplies the entropy of a cut and the temperature. It does not supply the balance, nor the statement that the heat is the boost energy of the whole stress. This premise supplies both, so on that route it carries as much weight as the local-horizon premise, and until 28 December 2026 it stood inside the theorem's statement and in no result's premises. The remaining hypotheses (thin patch, conserved stress, four dimensions) stay with the theorem.

## lay
One stored route to Einstein's equations treats every small piece of a horizon like a thermodynamic system: the energy that flows through it equals its temperature times its change in entropy. An earlier premise supplies the entropy and the temperature. This entry states the remaining assumption, the balance itself, together with the statement that all of the matter's energy and stress counts as the heat. It is an assumption taken from Jacobson's 1995 argument, and the series does not derive it.

## one-liner
Premise (Cl): on every patch of every local Rindler horizon the boost energy of the whole stress crossing it equals the temperature times the change of the horizon's entropy; it is hypothesis (H1) of the stored Clausius route to Einstein's equations, which the local-horizon premise does not supply.
