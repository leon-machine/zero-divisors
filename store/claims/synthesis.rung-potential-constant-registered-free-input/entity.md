---
id: synthesis.rung-potential-constant-registered-free-input
kind: claim
version: 1
title: 'Premise (W$_{0}$): the constant of the rung potential is a registered free input'
status: postulate
region: synthesis
subject: dark-energy
tags: [frozen-point, undetermined-input, ledger-audit]
proposed_by:
  kind: ai
  session: maintainer-2026-12-29
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal and drafting
  source: 'maintainer pass 2026-12-29 (assumption audit)'
review: draft
lineage:
  motivated_by:
  - synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential
  - synthesis.number-n-registered-free-input
extraction:
  maintainer_pass:
    by: maintainer-2026-12-29
    date: '2026-12-29'
    note: 'New postulate, registered at Leon''s decision of 29 December 2026 (decision D2 of the run of 30 November 2026: the constant of the rung potential is a registered free input, not a stated condition). It replaces the cancellation premise drafted on this branch on 28 December, which was never merged. The theorem synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential supplies the relation and the clauses quoted; nothing is derived here. Like Premise (N), it is cited and carries no assumes edge from results that use a value of N.'
---

## formal
\emph{Premise (W$_{0}$), the constant of the rung potential as a registered input.} In the setting of Theorem \claimref{synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential}, with its hypotheses (F) and (Min): the constant $w_{0}$ of the added invariant $W$ of the rung potential, equivalently the value $V^{*} = V_{D}(m^{*}) + W(\mathsf{N}^{*})$ of the potential at the vacuum, is \emph{a free number of the series}, not computed from the transport structure, from another premise of the register, or from a dynamics with no further free constant. It moves no vacuum and no tree mass (the theorem, (v)), and it enters only through the relation between the two large numbers: with $N = N_{\mathrm{dS}}$ the number registered by Premise \claimref{synthesis.number-n-registered-free-input} and $\rho_{\Lambda} := 3M_{P}^{4}/(8\pi N^{2})$,
\[
N_{I} \;=\; \frac{N}{\sqrt{1 - V^{*}/\rho_{\Lambda}}},
\]
which is the theorem's relation $N_{\mathrm{dS}}^{-2} = N_{I}^{-2} + \tfrac{8\pi}{3}G^{2}V^{*}$ solved for the frozen point's number.

\emph{The decision.} The run of 30 November 2026 put two decisions to the maintainer: (D1) which number Premise (N) registers, and (D2) whether this constant is a further registered free input or a stated condition $V^{*} = 0$. By Leon Butler's decisions of 29 December 2026, Premise (N) registers $N_{\mathrm{dS}}$ and this constant is a registered free input. The series therefore does not assert the cancellation $V^{*} = 0$.

\emph{What is known of its value.} The record does not value it. The record gives $N_{\mathrm{dS}}$ and the weak-scale quantities, which fix the D-term part, $V_{D}(m^{*}) \ge \tfrac18 g^{2}m^{*2}$, above $(83\ \mathrm{GeV})^{4}$, and not $W(\mathsf{N}^{*})$. A positive norm of the frozen point requires $V^{*} < \rho_{\Lambda}$, that is $W(\mathsf{N}^{*}) < -V_{D}(m^{*}) + \rho_{\Lambda}$: the added invariant is negative at the vacuum and at least as large in size as the D-term, up to $\rho_{\Lambda}$, which is about $10^{-55}$ of the D-term. How far below that it lies is not bounded by this relation. The frozen point's number $N_{I}$ lies within a factor of two of $N$ only if $|V^{*}|$ is at most of the order of $\rho_{\Lambda}$ (the theorem, (iii)). This is the tree-level cosmological-constant problem, located in the store as a registered number and not solved.

\emph{What registering it as free costs.} (a) $N_{I}$, and with it $\Lambda = 3Q(I)$ and the norm $\rho$ of the field-space premise, are not valued by the record: the stored statements that carry the norm (the lift locus, the relation $\mathsf{N}^{*2} = m^{*2} + H_{I}^{4}$, the Stelle-West constraint, the multiplier of the promotion, the Euler coefficient) carry $N_{I}$, and those that carry the horizon, its entropy $\pi N^{2}$ and the expansion rate carry $N_{\mathrm{dS}}$ (the theorem, (ii)). A stored statement that uses the record's $10^{61}$ for a quantity of the first kind holds only for $|V^{*}|$ of order $\rho_{\Lambda}$ or less, and should say so. (b) The two stored statements about the gravitational functional that hold only at $V^{*} = 0$, that the conjugate time stands still on the de Sitter field and that the four-sphere has weight one (the theorem, (vi)), are conditional on $V^{*} = 0$ and are not asserted without it. (c) At fixed constants of the action, as under the promotion, the two rates agree at one norm at most when $W = w_{0} + \kappa\mathsf{N}^{2}$ with $\kappa \neq 0$ (the theorem, (v)). No stored statement is edited on these three accounts by this entry; they are recorded for the open problem \texttt{op.the-number-n}.

\emph{Refutation condition.} The premise is false if $w_{0}$, or $V^{*}$, is derived: computed from the transport structure, from another premise, or from a dynamics with no further free constant; or if it is shown to be a function of another registered number ($N$, the D-term level $\xi G$). A derivation of $V^{*} = 0$ would make the cancellation a theorem and retire this input.

## technical
The constant $w_{0}$ of the added invariant of the rung potential, equivalently the vacuum value $V^{*}$ of that potential, is a free number of the series, registered beside $N$ and the D-term level. It moves no vacuum and no tree mass, and enters only through the relation between the de Sitter number $N$ that Premise (N) registers and the frozen point's number, $N_{I} = N/\sqrt{1 - V^{*}/\rho_{\Lambda}}$ with $\rho_{\Lambda} = 3M_{P}^{4}/(8\pi N^{2})$.

The record does not value it: positivity of the frozen point's norm gives $V^{*} < \rho_{\Lambda}$, so the added invariant is negative and no smaller in size than the D-term, to about one part in $10^{55}$, and the frozen point's number is within a factor of two of $N$ only if $|V^{*}|$ is of order $\rho_{\Lambda}$ or less. Registering it as free, by the decision of 29 December 2026, means the series does not assert $V^{*} = 0$; stored statements that hold only there, or that use the record's value for a quantity carrying the norm, are conditional on it.

## lay
The series has one very large number, read in two ways: from how fast the universe expands, and from the size of a structure in its algebra. A stored result shows these are two numbers, tied together by one constant in the energy of one of the series' fields. On 29 December 2026 it was decided that the number the series takes from observation is the expansion one, and that the constant is a second number put in by hand. Observation does not fix that constant. For the two readings of the large number to agree it would have to cancel another contribution almost exactly, to about one part in ten to the power fifty-five, and nothing observed says that it does. This is the familiar cosmological-constant problem, recorded as an input and not solved.

## one-liner
Premise (W$_{0}$): the constant of the rung potential, equivalently its vacuum value $V^{*}$, is a registered free input beside $N$; it moves no mass and enters only through $N_{I} = N/\sqrt{1 - V^{*}/\rho_{\Lambda}}$, the record does not value it, and the series does not assert the cancellation $V^{*} = 0$ (decision of 29 December 2026).
