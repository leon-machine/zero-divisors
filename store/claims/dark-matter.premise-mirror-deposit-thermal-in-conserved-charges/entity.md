---
id: dark-matter.premise-mirror-deposit-thermal-in-conserved-charges
kind: claim
version: 1
title: 'Premise: the deposit in the mirror is thermal in its conserved charges'
status: postulate
region: dark-matter
subject: dark-matter
tags: [mirror-sector, matter-asymmetry, premises-p1-p5, ledger-audit]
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
  - dark-matter.mirror-share-assembled
  - dark-matter.mirror-tower-copy-one
  - dark-matter.stored-asymmetry-charge-not-number
  - synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 9. It replaces Hypothesis (equal conversion), which stood inside three proved results (dark-matter.mirror-tower-copy-one, dark-matter.mirror-share-one-how-fragile, dark-matter.mirror-share-assembled) and was registered nowhere, by the statement about the deposit that carries it, with its scope in the mirror temperature ratio. The sensitivity coefficients and the scope boundary are from the calculation of 24 December 2026 (checked by a second model), which is quoted and not stored. Assumes edges are added from the three results.'
---

## formal
\emph{Premise (thermal deposit).} At the onset of the anomalous weak process in the mirror tower, the state the descent has deposited there is the equilibrium state of the mirror's full reaction network at the inherited value of $B - L$ and vanishing densities of the gauge charges: every charge that is conserved in the mirror only because one of its reactions is slower than the expansion (the right-handed electron number, and at lower mirror temperatures the right-handed up and down numbers) has the value that the full equilibrium assigns to it, and no other. \emph{Scope.} The mirror temperature ratio $\xi = T'/T$ lies above about $2 \times 10^{-3}$, so that the mirror has a phase of unbroken weak symmetry in which the anomalous weak process acts, and its asymmetries are small against its temperature ($\eta/\xi^{3}$ below $0.08$), so that densities respond linearly.

\emph{What it is for.} The inherited charge is the total $B - L$ (Premise \claimref{synthesis.matter-asymmetry-registered-free-input}), and the copy equates the two towers' $B - L$, not their baryon number. The mirror share $f_{2} = 1$ (Theorem \claimref{dark-matter.mirror-share-assembled}) needs equal conversion, that the mirror's ratio of baryon number to $B - L$ equals this tower's, which was a hypothesis of three stored results and no registered premise. Under this premise equal conversion holds at linear order within one phase, whichever of the mirror's Dirac pairings are out of equilibrium: the full equilibrium state has no affinity for any reaction, so it is stationary under any subset of them (proof of Theorem \claimref{dark-matter.mirror-tower-copy-one}, last paragraph). The hypothesis of equal conversion is thereby a statement about the state of the deposit, with a scope in temperature, and not a statement that holds at every mirror temperature.

\emph{Why it is a premise.} In this tower every Dirac pairing equilibrates before the freeze-out, so the conversion coefficient does not depend on how the descent distributed the charge (hypothesis (T) of \claimref{synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio}). In a mirror colder than this tower the pairings relax more slowly against the expansion, which this tower's energy sets, and the lightest of them do not equilibrate before the mirror's freeze-out for $\xi$ below about $0.08$; the mirror's baryon number then remembers the deposit. No stored result fixes the deposit's distribution.

\emph{Calculation behind the scope and the sensitivity (24 December 2026, checked by a second model, not stored as a result).} With the right-handed electron number departing from its full-equilibrium value by $y_{e}$ per unit $B - L$ and its pairing out of equilibrium, $f_{2} = 1 + \tfrac{7821}{6734}\,y_{e}$ in the unbroken phase and $1 + \tfrac{1221}{922}\,y_{e}$ in the broken one. For deposits with equal lepton flavours the share lies between $0.93$ and $1.08$ over the scope, and between $0.67$ and $1.31$ with unequal flavours; for a deposit obeying the premise it is $1.002$ to $1.018$, the excess over one being the effect of the mirror's freeze-out lying at a different point of the crossover. Below $\xi$ of about $1.8 \times 10^{-3}$ a mean-field estimate finds no phase of unbroken weak symmetry at the mirror's $B - L$, and below about $1.7 \times 10^{-3}$ no conversion at all, so that the mirror's baryon number is the deposit's; that estimate needs an effective-potential calculation before it is stored (\texttt{op.matter-asymmetry-origin}).

\emph{Refutation.} The premise is refuted by a stored model of the descent whose deposit in the mirror carries a right-handed electron number differing from the full-equilibrium value by more than a few percent of $B - L$, or, for the mirror share, by a determination that $\xi$ lies below the scope.

## technical
When the anomalous weak process starts to act in the mirror tower, the state deposited there is the equilibrium state of the mirror's full reaction network at the inherited $B - L$: the charges that are conserved in the mirror only because a reaction is too slow, above all the right-handed electron number, have their full-equilibrium values. The scope is a mirror temperature ratio above about $2 \times 10^{-3}$, where the mirror has a phase of unbroken weak symmetry and responds linearly.

Under the premise the mirror converts $B - L$ to baryon number with this tower's coefficient at linear order within one phase, whatever is decoupled, because the full equilibrium state is stationary under any subset of reactions. That is the hypothesis of equal conversion, which the mirror share of one needs and which was not registered. It is a premise because a cold mirror's lightest Dirac pairings do not equilibrate before its freeze-out, so its baryon number remembers how the descent distributed the charge, and nothing stored fixes that. An unstored calculation gives the sensitivity: the share moves by about $1.2$ to $1.3$ times the departure of the right-handed electron number per unit $B - L$.

## lay
Both worlds inherit the same excess of baryons minus leptons. To get the same amount of ordinary matter, baryons must end up as the same fraction of that excess in the mirror world as in ours. In our world the hot early plasma had time to share the excess out among all kinds of particle before the fraction was fixed, so the starting distribution did not matter. A cold mirror world did not have that time: some of its particle kinds never caught up, so its fraction remembers how the excess was first handed out. This entry assumes it was handed out as heat would spread it. With that assumption the fractions agree, provided the mirror world is not colder than about two thousandths of our temperature. For a colder mirror the conversion does not happen at all, and nothing is claimed.

## one-liner
Premise: the descent's deposit in the mirror is the full-equilibrium state at the inherited $B - L$ (no charge conserved only by a slow reaction departs from it), for a mirror temperature ratio above about $2 \times 10^{-3}$; under it the mirror converts $B - L$ to baryon number as this tower does, which the mirror share of one needs.
