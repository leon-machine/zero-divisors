---
id: dark-matter.premise-mirror-deposit-thermal-in-conserved-charges
kind: claim
version: 2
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
- name: Leon Butler
  role: 'direction and decision: the flavour convention of the sensitivities, and no claim below the scope'
  version: 2
  source: 'decisions of 30 December 2026'
- name: Claude Fable 5.2
  role: 'drafting: supporting paragraphs restated (stored source of the slopes, their flavour convention, the argued range in place of 1.7e-3, the sentence on no claim below the scope)'
  version: 2
  source: 'maintainer pass 2026-12-30 (decisions of 30 December 2026)'
amendments:
- version: 2
  kind: restatement
  defect: 'the supporting calculation in the formal level said that below a temperature ratio of about 1.7e-3 the mirror converts nothing; that figure was the first-order form of the charge term used outside its range, and the range found is 1.3 to 1.5e-3 for any conversion and 1.78 to 1.83e-3 for an unbroken phase, both argued. The two sensitivities were quoted without their flavour convention, and the text did not say what the series claims below the scope. The premise itself, its scope value of about 2e-3 and its refutation clause are unchanged'
review: draft
lineage:
  motivated_by:
  - dark-matter.mirror-share-assembled
  - dark-matter.mirror-tower-copy-one
  - dark-matter.stored-asymmetry-charge-not-number
  - synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio
extraction:
  maintainer_pass_2:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Version 1 -> 2 (the formal level changed in its supporting paragraphs only); the premise, its scope value and its refutation clause are unchanged, so results that assume it need their pin moved and no change of content. Leon Butler''s decisions of 30 December 2026: (a) the store''s convention for the two sensitivities is separately conserved lepton flavours (7821/6734 and 1221/922), with the equilibrated-flavour values 869/994 and 407/406 named beside them; the convention is adopted, not derived. (b) Below the scope the series makes no claim. The supporting paragraph now cites synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term for the stationarity and the slopes, and the figure "below about 1.7e-3 no conversion at all" is replaced by the range found, labelled argued: an unbroken phase only above 1.78 to 1.83e-3, any conversion only above 1.3 to 1.5e-3. The earlier 1.7e-3 was the first-order form of the charge term used at v/T of 1.2 to 1.5, outside its range. The lay level said that for a colder mirror the conversion does not happen at all; it now says that nothing is claimed there. The share intervals 0.93 to 1.08, 0.67 to 1.31 and 1.002 to 1.018 remain from the unstored calculation of 24 December 2026.'
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'New postulate, registered at Leon''s decision of 24 December 2026 (assumption audit), item 9. It replaces Hypothesis (equal conversion), which stood inside three proved results (dark-matter.mirror-tower-copy-one, dark-matter.mirror-share-one-how-fragile, dark-matter.mirror-share-assembled) and was registered nowhere, by the statement about the deposit that carries it, with its scope in the mirror temperature ratio. The sensitivity coefficients and the scope boundary are from the calculation of 24 December 2026 (checked by a second model), which is quoted and not stored. Assumes edges are added from the three results.'
---

## formal
\emph{Premise (thermal deposit).} At the onset of the anomalous weak process in the mirror tower, the state the descent has deposited there is the equilibrium state of the mirror's full reaction network at the inherited value of $B - L$ and vanishing densities of the gauge charges: every charge that is conserved in the mirror only because one of its reactions is slower than the expansion (the right-handed electron number, and at lower mirror temperatures the right-handed up and down numbers) has the value that the full equilibrium assigns to it, and no other. \emph{Scope.} The mirror temperature ratio $\xi = T'/T$ lies above about $2 \times 10^{-3}$, so that the mirror has a phase of unbroken weak symmetry in which the anomalous weak process acts, and its asymmetries are small against its temperature ($\eta/\xi^{3}$ below $0.08$), so that densities respond linearly.

\emph{What it is for.} The inherited charge is the total $B - L$ (Premise \claimref{synthesis.matter-asymmetry-registered-free-input}), and the copy equates the two towers' $B - L$, not their baryon number. The mirror share $f_{2} = 1$ (Theorem \claimref{dark-matter.mirror-share-assembled}) needs equal conversion, that the mirror's ratio of baryon number to $B - L$ equals this tower's, which was a hypothesis of three stored results and no registered premise. Under this premise equal conversion holds at linear order within one phase, whichever of the mirror's Dirac pairings are out of equilibrium: the full equilibrium state has no affinity for any reaction, so it is stationary under any subset of them (proof of Theorem \claimref{dark-matter.mirror-tower-copy-one}, last paragraph). The hypothesis of equal conversion is thereby a statement about the state of the deposit, with a scope in temperature, and not a statement that holds at every mirror temperature.

\emph{Why it is a premise.} In this tower every Dirac pairing equilibrates before the freeze-out, so the conversion coefficient does not depend on how the descent distributed the charge (hypothesis (T) of \claimref{synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio}). In a mirror colder than this tower the pairings relax more slowly against the expansion, which this tower's energy sets, and the lightest of them do not equilibrate before the mirror's freeze-out for $\xi$ below about $0.08$; the mirror's baryon number then remembers the deposit. No stored result fixes the deposit's distribution.

\emph{Calculation behind the scope and the sensitivity (stored in part since 30 December 2026).} The stationarity used above and the two sensitivities are proved in \claimref{synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term}, clauses (i) and (ii). With the right-handed electron number departing from its full-equilibrium value by $y_{e}$ per unit $B - L$ and its pairing out of equilibrium, $f_{2} = 1 + \tfrac{7821}{6734}\,y_{e}$ in the unbroken phase and $1 + \tfrac{1221}{922}\,y_{e}$ in the broken one. These are the values for separately conserved lepton flavours, with $y_{e}$ measured from the full-equilibrium value at the deposit's own flavour charges; that is the store's convention (decision of 30 December 2026; adopted, not derived). If the lepton flavours equilibrate among themselves the two slopes are $\tfrac{869}{994}$ and $\tfrac{407}{406}$. From the calculation of 24 December 2026 (checked by a second model, not stored as a result): for deposits with equal lepton flavours the share lies between $0.93$ and $1.08$ over the scope, and between $0.67$ and $1.31$ with unequal flavours; for a deposit obeying the premise it is $1.002$ to $1.018$, the excess over one being the effect of the mirror's freeze-out lying at a different point of the crossover.

\emph{Below the scope (argued; no claim).} With the charge term of the doublet's potential (clauses (iii) and (iv) of the same result, under its named hypotheses) and with literature values of the doublet's thermal mass, its quartic coupling and the entropy count, cited from memory and not stored, the mirror has a phase of unbroken weak symmetry only for $\xi$ above $1.78$ to $1.83 \times 10^{-3}$, and the anomalous weak process acts at all only for $\xi$ above $1.3$ to $1.5 \times 10^{-3}$. Both figures are argued: they lie outside linear response and need an effective-potential calculation before they are stored (\texttt{op.matter-asymmetry-origin}). Below the scope the series makes no claim about the mirror's conversion or its share (decision of 30 December 2026); where no conversion takes place the mirror's baryon number is the deposit's, which no stored result fixes. \emph{Note.} Until 30 December 2026 this paragraph read ``below about $1.7 \times 10^{-3}$ no conversion at all''. That figure came from the first-order form of the charge term, used at $v/T$ of $1.2$ to $1.5$, outside its range; with the exact form it is $1.3$ to $1.5 \times 10^{-3}$.

\emph{Refutation.} The premise is refuted by a stored model of the descent whose deposit in the mirror carries a right-handed electron number differing from the full-equilibrium value by more than a few percent of $B - L$, or, for the mirror share, by a determination that $\xi$ lies below the scope.

## technical
When the anomalous weak process starts to act in the mirror tower, the state deposited there is the equilibrium state of the mirror's full reaction network at the inherited $B - L$: the charges that are conserved in the mirror only because a reaction is too slow, above all the right-handed electron number, have their full-equilibrium values. The scope is a mirror temperature ratio above about $2 \times 10^{-3}$, where the mirror has a phase of unbroken weak symmetry and responds linearly.

Under the premise the mirror converts $B - L$ to baryon number with this tower's coefficient at linear order within one phase, whatever is decoupled, because the full equilibrium state is stationary under any subset of reactions. That is the hypothesis of equal conversion, which the mirror share of one needs and which was not registered. It is a premise because a cold mirror's lightest Dirac pairings do not equilibrate before its freeze-out, so its baryon number remembers how the descent distributed the charge, and nothing stored fixes that. The sensitivity is a stored result since 30 December 2026: the share moves by $\tfrac{7821}{6734}$ (unbroken phase) or $\tfrac{1221}{922}$ (broken phase) times the departure of the right-handed electron number per unit $B - L$, about $1.16$ and $1.32$, for separately conserved lepton flavours, which is the store's convention. Below the scope the series makes no claim; estimates, labelled argued, put the loss of the unbroken phase at a ratio of $1.78$ to $1.83 \times 10^{-3}$ and the end of any conversion at $1.3$ to $1.5 \times 10^{-3}$.

## lay
Both worlds inherit the same excess of baryons minus leptons. To get the same amount of ordinary matter, baryons must end up as the same fraction of that excess in the mirror world as in ours. In our world the hot early plasma had time to share the excess out among all kinds of particle before the fraction was fixed, so the starting distribution did not matter. A cold mirror world did not have that time: some of its particle kinds never caught up, so its fraction remembers how the excess was first handed out. This entry assumes it was handed out as heat would spread it. With that assumption the fractions agree, provided the mirror world is not colder than about two thousandths of our temperature. For a colder mirror nothing is claimed: estimates put the end of the conversion somewhat lower, near one and a half thousandths, but they are estimates and not results.

## one-liner
Premise: the descent's deposit in the mirror is the full-equilibrium state at the inherited $B - L$ (no charge conserved only by a slow reaction departs from it), for a mirror temperature ratio above about $2 \times 10^{-3}$, below which the series makes no claim; under it the mirror converts $B - L$ to baryon number as this tower does, which the mirror share of one needs.
