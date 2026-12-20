---
id: synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-dilutes-earlier-deposits
kind: claim
version: 1
title: 'Decay through the shared metric: equal shares for a mirror copy, earlier deposits diluted'
status: proved
region: synthesis
subject: dark-matter
tags: [mirror-sector, no-go, matter-asymmetry, confronted-with-data]
proposed_by:
  kind: ai
  session: 2026-12-20-anomaly-stage
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-20-anomaly-stage
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - dark-matter.mirror-tower-copy-one@11
  - dark-matter.superselected-hence-dark-exactly-stable@5
  - dark-matter.open-channels-their-costs@7
  - synthesis.mirror-temperature-measures-deposit-under-r@3
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  proof: proof-main.tex
quantities:
- quantity.reduced-planck-mass@1
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_share_lemma_for_decoupled_radiation_sectors
- kind: check
  ref: check.py::check_mirror_share_and_the_stored_cap
- kind: check
  ref: check.py::check_dilution_of_a_charge_deposited_on_the_stage
lineage:
  motivated_by:
  - pred.no-dark-radiation
  - synthesis.cold-mirror-needs-non-equilibrium-descent
  - synthesis.matter-asymmetry-registered-free-input
extraction:
  open_problem: op.descent-state-and-spectrum
  note: >-
    Filed against the problem as an obstruction that the series' own stored results put in the way of any
    mechanism for the primordial spectrum with an exit of de Sitter type, the instance in view being the stage of
    slowly decreasing Hubble rate that the stored anomaly-corrected equation has for a large negative free
    coefficient (the curvature-squared stage of Starobinsky 1980, cited from memory, standard physics). Hypotheses
    (St), (G), (T), (Q), (O) and the common ceiling coupling are named hypotheses of this result; no assumes edge
    is declared, and whether (G) follows from clause (P1a) of the single-frozen-point premise as stored or is a
    further premise is a reading for the maintainer. The common ceiling coupling premise and the registered
    matter asymmetry are stored postulates, named in the statement and cited by reference with no edge. Prior
    art, from memory and not read: that a sector with the same content and couplings is reheated equally by an
    agent that does not distinguish the sectors is the reheating problem of mirror and shadow matter (E. W. Kolb,
    D. Seckel and M. S. Turner 1985; H. M. Hodges 1993; Z. Berezhiani, A. Dolgov and R. N. Mohapatra 1996, who
    cure it with an agent coupled unequally to the two sectors); that a de Sitter-type stage dilutes any earlier
    charge is as old as the stage itself. No novelty is claimed beyond the statement for the series' stored
    towers and the two numbers. The decay-rate formulas that clause (iii) quotes for illustration are those of
    D. Gorbunov and A. Panin, arXiv:1009.2448, Eq. (7), and D. Gorbunov and A. Tokareva, arXiv:1212.4466, Eqs.
    (8) and (9), read through summaries of the arXiv record and of the ar5iv page and not in the published
    text; no clause depends on them. The inputs of clause (iv) (a Hubble rate on the stage at most 1.5 x 10^14
    GeV, at its end at least 10^13 GeV, a temperature between 10^8 and 10^10 GeV at the start of the radiation
    field) are the ranges that the standard spectrum and decay formulas give for that stage with the stored
    amplitude; they are inputs here, held as literals in the check, and the bound is stated as a formula for
    other values. Not done: the shares of the odd towers, which the store's lack of a coupling rule for them
    leaves free; a decay that is not slow compared with the oscillation (the lemma covers it only if the two
    towers' rates stay equal functions); interacting carriers of the charge in clause (iv).
---

## formal
Units $\hbar = c = 1$, $\bar{M}_{P}^{-2} = 8\pi G$. Let $(\hb, \Omega)$ be the spatially flat Robertson-Walker gauge field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), $\hb^{-1}(\gamma_{0}) = \gamma_{0}$, $\hb^{-1}(\gamma_{i}) = a(t)\gamma_{i}$, $H = \dot a/a > 0$, the one gauge field that every tower shares (clause (P1a) of Premise \claimref{dark-matter.p1-single-frozen-point}). Named hypotheses, none of them a stored premise unless that is said:
\begin{itemize}
\item[(St)] \emph{(A stage ended by a decay through the gauge field.)} On an interval ending at $t_{e}$ the field expands, $a(t_{e})/a(t) = e^{N(t)}$, and the field equation contracted with $\gamma_{0}$ reads $3\bar{M}_{P}^{2}H^{2} = \rho$, with $\rho$ the whole density that sources the field (hypothesis (E) of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}, whose clause (iii) gives $\rho$). From $t_{e}$ on a homogeneous source of density $\rho_{\sigma}(t) \ge 0$ that is no tower's field loses energy to the contents of the towers. The instance in view is the oscillating scalar $\mathcal{R}$ that a negative free coefficient $b$ of that theorem adds to the gauge field.
\item[(G)] \emph{(The sourcing rule applied to the decay.)} Tower $r$ receives energy at the rate $\Gamma_{r}\rho_{\sigma}$ per unit volume, where $\Gamma_{r} = \gamma_{c}(t, \rho_{r})$ depends on the time, on the tower's own density $\rho_{r}$ and on the tower only through its content and the parameters of its dynamics $c$; $\gamma_{c}$ is locally Lipschitz in $\rho_{r}$.
\item[(T)] \emph{(Decoupled radiation.)} What a tower receives stays in that tower (the tower charge is superselected and the gauge field is the only channel, Proposition \claimref{dark-matter.superselected-hence-dark-exactly-stable}), is relativistic and comes to equilibrium within the tower. So $\tfrac{d}{dt}(a^{4}\rho_{r}) = \Gamma_{r}\,a^{4}\rho_{\sigma}$.
\item[(CC)] \emph{(Common ceiling coupling; a stored postulate, \claimref{synthesis.common-ceiling-coupling-premise}.)} The mirror tower and this one share one ceiling and equal parameters of the copied dynamics there.
\end{itemize}
\begin{enumerate}
\item[(i)] \emph{(The share lemma; proved given (T).)} If $\Gamma_{1} = \kappa\,\Gamma_{2}$ with $\kappa$ constant, then $a^{4}(\rho_{1} - \kappa\rho_{2})$ is constant in time, for every $a(t)$, every $\rho_{\sigma}(t)$ and every time dependence of the rates. With both towers empty at $t_{e}$, $\rho_{1} = \kappa\rho_{2}$ at every later time; with unequal contents at $t_{e}$ the difference $\rho_{1} - \kappa\rho_{2}$ falls as $a^{-4}$.
\item[(ii)] \emph{(The mirror receives an equal share; proved given (St), (G), (T), (CC).)} By Theorem \claimref{dark-matter.mirror-tower-copy-one}(i), (iii) with (CC) the mirror tower's content and the parameters of its dynamics equal this tower's. If the two towers hold equal densities at $t_{e}$ (both empty, or whatever a stage of $N$ e-folds leaves, which is below $e^{-4N}$ of what it started with), then $\rho' = \rho$ at every later time, whatever the channel of the decay and whatever $a$ and $\rho_{\sigma}$ are. With equal contents $g' = g$, so the temperature ratio is $\xi = T'/T = 1$ and, the copy sharing this tower's later history, $\Delta\Neff = 7.447\,\xi^{4} = 7.447$ at recombination (between $7.447$ and $7.448$; Proposition \claimref{dark-matter.open-channels-their-costs}), above the stored cap $0.3$ by a factor between $24.8$ and $24.9$ (and above a looser cap of $0.5$ by a factor between $14.8$ and $14.9$). In the terms of Proposition \claimref{synthesis.mirror-temperature-measures-deposit-under-r}(ii), the decay gives the mirror the same energy per unit charge as this tower, $\varepsilon = 3/(4Y_{B})$, between $8.6 \times 10^{9}$ and $8.7 \times 10^{9}$, against that Proposition's window $\varepsilon < 3.5 \times 10^{8}$.
\item[(iii)] \emph{(What a cold mirror would need; computed.)} By (i), with $g' = g$, the cap $\Delta\Neff < 0.3$ holds exactly when the two rates have ratio $\Gamma'/\Gamma < 0.3/7.447$, between $0.04028$ and $0.04029$ ($\xi < 0.448$); for a looser cap of $0.5$ the ratio is between $0.0671$ and $0.0672$ ($\xi < 0.51$). A rate that is quadratic in a coupling of the tower (the gauge couplings for a decay through the trace anomaly of the couplings; the factor $1 - 6\xi_{R}$ for a decay into scalars of curvature coupling $\xi_{R}$) meets the cap only if that coupling of the mirror is below $0.2008$ of this tower's, against (CC), which makes them equal.
\item[(iv)] \emph{(A charge deposited on the stage is diluted; the bound proved given (St), (Q), the second form given (O) too; the numbers computed.)} Let a conserved number be carried by free massless fermions of $g_{d}$ species, each carrier holding at most one unit, with carriers of density $n_{d}$ at a time of the stage when the Hubble rate is $H_{d}$ and $N_{d}$ e-folds remain, and assume (Q): the carriers hold no more than the density of the stage, $\rho_{F} \le 3\bar{M}_{P}^{2}H_{d}^{2}$ (which holds when the other terms of $\rho$ are not negative). Then $n_{d} \le n_{\max} = \bigl(g_{d}/6\pi^{2}\bigr)^{1/4}\bigl(4\bar{M}_{P}^{2}H_{d}^{2}\bigr)^{3/4}$, and where the radiation field begins, at temperature $T$ with entropy density $s = \tfrac{2\pi^{2}}{45}gT^{3}$, the number per unit entropy is
\[
Y \;\le\; \frac{n_{\max}\,e^{-3N_{d}}}{s}, \qquad\text{and, given (O),}\qquad Y \;\le\; n_{\max}\,e^{-3N_{d}}\,\frac{T}{4\bar{M}_{P}^{2}H_{e}^{2}},
\]
where (O) is the hypothesis that between the end of the stage, at Hubble rate $H_{e}$, and the start of the radiation field the volume grows at least by the ratio of the two densities, $3\bar{M}_{P}^{2}H_{e}^{2}$ to $\tfrac{\pi^{2}}{30}gT^{4}$ (a mean density falling no faster than $a^{-3}$). With $g = 116$ (Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}(vi)), $g_{d} = 48$, $H_{d} \le 1.5 \times 10^{14}$ GeV and the record's $Y \ge 8.7 \times 10^{-11}$: the first bound with $T \ge 10^{8}$ GeV gives $N_{d} < 26$ (the bound on $3N_{d}$ is between $77$ and $78$); the second with $T \le 10^{10}$ GeV and $H_{e} \ge 10^{13}$ GeV gives $N_{d} < 5$ (between $13$ and $14$).
\end{enumerate}
\emph{Reading (argued).} The stored account of the towers' temperatures rests on two sentences: after the descent a dark tower can be heated only through the gauge field, and what the descent itself deposited in it is a datum, not a computation (Proposition \claimref{dark-matter.superselected-hence-dark-exactly-stable}, step 3, and the seeding results built on it). A stage as in (St) changes both. The decay that ends it is an exchange through the gauge field that lasts as long as the decay does, and by (ii) it is a computation whose answer for the mirror is $\xi = 1$: the stored cold mirror, and with it the registered $\Delta\Neff \approx 0$ (\claimref{pred.no-dark-radiation}), cannot be kept together with a decay of this kind in which the towers' fields are present, unless a parameter of the mirror's dynamics differs from this tower's, against (CC) and the copy. The scope of the indifference premise (labels, not states) does not bear on this: it left $\xi$ free as a datum, and here $\xi$ is fixed by the dynamics. The exchange-symmetric mixture of two unequal products is not what a decay produces either, each quantum of the source choosing its tower independently. What remains is that the towers' fields are not present during the decay, so that the start of the radiation field is again a deposit with free data; then nothing about that start is computed from the decay, its temperature included. By (iv) the event that deposits the registered charge (Premise \claimref{synthesis.matter-asymmetry-registered-free-input}: inherited, not generated) cannot precede the end of such a stage by more than a few e-folds, while the observed scales leave the Hubble length some fifty e-folds before the end (the standard figure for a stage that accounts for the record, from memory, used in no proof here); so that event is not at the origin of a stage of this kind. Both statements hold for any agent that is no tower's field and for any stage with (St), not only for the instance in view. Transport-absent as a mechanism (the lemma and the dilution are standard); the obstruction to the mirror exists only because the series derives the mirror as a copy on the reversal orbit and superselects the tower charge.

## technical
Suppose the hot phase of the universe begins not as a deposit with free data but as the decay of something that belongs to the gravitational field itself, such as the oscillating scalar curvature that ends a curvature-squared stage of nearly constant Hubble rate. The towers of the series share one gravitational gauge field and exchange nothing else, so such a decay feeds every tower whose fields are present. A short lemma gives the split: sectors that only receive, and whose energy dilutes as radiation, hold energies in the ratio of their rates at all times, whatever the expansion and however the source evolves. The mirror tower is, by the series' copy theorem and the common ceiling coupling premise, the same theory as this tower; its rate is therefore the same function, its share is equal, and it comes out as hot as this tower: the number of extra relativistic species is $7.447$, some twenty-five times the cap the store uses. Keeping the mirror cold would need its rate below about four percent of this tower's, which for a rate quadratic in a coupling means a mirror coupling below a fifth of ours, against the premise that makes the mirror's share of the dark matter equal to one. Separately, a stage of this kind dilutes whatever was there before it: counting the energy a degenerate gas of the charge carriers would need, a conserved number deposited some e-folds before the end of the stage (twenty-six or more without any assumption on the phase after the stage, five or more with the standard one) cannot amount to the baryon number of the record. So in a history with such a stage the event that deposits the inherited charge sits at the end of the stage, not at its origin, and the event that sets the towers' temperatures is the decay unless the towers' fields first appear after it. Both points are standard physics applied to the series' stored structures; the transport principle is not used.

## lay
The series holds that our world has a twin, a mirror world with the same particles and forces, which interacts with ours only through gravity, and that this twin is cold: otherwise its light would show up in the afterglow of the early universe as extra radiation, which is not seen. One well-known way to explain the pattern of that afterglow is a brief period of very fast expansion driven by gravity itself, which ends when the energy stored in the gravitational field turns into hot particles. Gravity is exactly the one thing the twin shares with us. This result shows that the conversion would then heat the twin as much as it heats us, because by the series' own theorems the twin is the same theory with the same numbers, and the extra radiation would be about twenty-five times more than the data allow. It also shows that such a period of fast expansion thins out anything that was put in before it, including the small excess of matter over antimatter that the series treats as inherited from the beginning: that excess would have to be put in at the very end of the fast expansion, not at the start. Neither point is new physics. They are costs that the series' own assumptions attach to this explanation of the afterglow.

## one-liner
If the radiation field begins by the decay, through the one shared gravitational gauge field, of a source that is no tower's field (hypotheses (St), (G), (T)), then by the copy theorem with the common ceiling coupling the mirror tower receives the same energy as this one at all times, $\xi = 1$ and $\Delta\Neff = 7.447$ against the stored cap $0.3$ (a cold mirror needs a rate ratio below $0.0403$); and a conserved fermion number deposited $26$ or more e-folds before the end of the preceding stage, or $5$ or more given a mean density falling as $a^{-3}$ after it, cannot be the record's $8.7 \times 10^{-11}$ per unit entropy.
