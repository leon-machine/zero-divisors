---
id: synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r
kind: claim
version: 1
title: End of the curvature-squared stage for the stored content and Premise (R)
status: conjectured
region: synthesis
subject: dark-energy
tags: [neutrino-premises, confronted-with-data, undetermined-input]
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
  - synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient@1
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  - synthesis.imported-planck-2018-lcdm-parameters@3
  note: 'the status is conjectured, so no proof is attached: the computation behind each clause, with what is exact arithmetic and what rests on floating-point constants or on a bracket that is not derived, is kept in proof-main.tex as a record'
quantities:
- quantity.reduced-planck-mass@1
- quantity.cmb-temperature@1
- quantity.boltzmann-constant@1
- quantity.megaparsec@1
- quantity.reduced-planck-constant-times-c@1
checked_by:
- kind: check
  ref: check.py::check_decay_rate_of_the_stored_content_under_dr
- kind: check
  ref: check.py::check_temperature_against_the_stored_cap_in_each_reading
- kind: check
  ref: check.py::check_pivot_value_of_n0_from_the_matching_equation
- kind: check
  ref: check.py::check_predicted_numbers_against_the_stored_record
lineage:
  motivated_by:
  - neutrino.r-descent-reheats-below-lower-heavy
  - synthesis.untuned-fit-caps-lightest-heavy-neutrino
extraction:
  open_problem: op.descent-state-and-spectrum
  note: >-
    A costed standard mechanism, not a mechanism of the series: every step is the literature's reheating after
    the curvature-squared stage, applied to the stored content and set against the stored Premise (R). The
    result assumes neither Premise (R) nor the stored cap: the cap 7.3e8 GeV and the premise are compared with,
    cited by reference with no uses edge and no assumes edge (the cap from
    synthesis.untuned-fit-caps-lightest-heavy-neutrino at version 2, which rests on Premise (EW) and a
    representative untuned fit and assumes Premise (R); the tree-level coupling xi = 0 from
    synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt at version 1), and the
    check holds the cap as a literal. Status conjectured: clause (iii) rests on two floating-point constants,
    clause (vi) on a bracket that is not derived, and the stage result's account of what follows the stage is
    argued. The postulates of the derived holds-given enter through whole-entity pins; of them this result uses
    the stored content (eight scalar components, g = 116), which holds given the content postulates of that cone.
    Hypotheses (A), (E), (SR) are those of the stage result; (DR) is a hypothesis of this result only; nothing
    is imported. Sources. READ on the web (ar5iv copies, through a tool that answers questions about the page;
    the PDFs were not seen): D. Gorbunov and A. Panin, Scalaron the mighty: producing dark matter and baryon
    asymmetry at reheating, arXiv:1009.2448, Eqs. (1), (7), (8), (9), (10) (reduced Planck mass; rate into a
    pair of light scalars mu^3/(192 pi M_P^2), into a fermion pair mu m^2/(48 pi M_P^2); T_reh = 4.5e-2
    g^(-1/4) (N_s mu^3/M_P)^(1/2), 3.1e9 GeV for four scalars and g = 106.75, defined where the two densities
    are equal); D. Gorbunov and A. Tokareva, R^2-inflation with conformal SM Higgs field, arXiv:1212.4466,
    Eqs. (8), (9), (10), (11), (19), (20) and Table 1 (rate through the anomaly b^2 alpha^2 N_adj mu^3/(768
    pi^3 M_P^2) with couplings at mu/2 and coefficients 41/6, -19/6, -7; the bracket's second term 4 (1 - 6
    xi)^2 for one doublet; T_reh = 1.4e8 GeV for a conformal doublet, "only by factor of 20" below the minimal
    case, which is s = 0.0082; the page also says the width is "about 140 times lower", which does not fit its
    own two temperatures; the bracket 0.0070 to 0.029 for s covers both); the HTML page of arXiv:2511.06640v2
    (Starobinsky inflation and the latest CMB data) for the value n_s = 0.9743 +- 0.0034 that it attributes to
    the ACT DR6 data, and for its own statement that the tension with the model is at about the two-sigma
    level when the model is fitted directly. FROM MEMORY, not read: Ya. B. Zeldovich and A. A. Starobinsky
    (1977) and A. Vilenkin (1985) for the production of particles by the oscillating curvature; G. F. Giudice,
    E. W. Kolb and A. Riotto (2001) for the temperature before the end of reheating; the ACT DR6 papers
    themselves. None of these is in store/references.yaml. The value n_s = 0.9743 +- 0.0034 is not a stored
    Fact and is used only as an exposure. Numerical inputs obtained in floating point, entered in the check as
    rational brackets and not derived exactly: the constant c of the stage result's Reading (bracket
    -1.1440 to -1.1430) and the constant c_R of the two-fluid transfer (1.1063; bracket 1.105 to 1.108). The
    anomaly factor s for the stored content (two doublets) is estimated from memory at 0.008, inside the
    bracket; it is not computed from stored couplings. The cone of Premise (R) quoted in the Reading was read
    with the cone tool at limit 5000 on 20 December 2026. Not done: the thermalisation of the decay products
    and the production of heavy neutrinos before H = Gamma (the Reading gives the size only); the decay with
    the second doublet's flat directions displaced; the fluctuations of the light doublets during the stage
    (isocurvature, modulated decay); the next order in 1/N_0 of the index (about -0.001, from Gorbunov and
    Tokareva's Eq. (19), not derived here); the share of the decay that goes to other towers, which is the
    subject of the result on a decay through the shared metric filed in the same session and is not used
    here. Transport-absent.
---

## formal
Setting, units and notation are those of Theorem \claimref{synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient}: the spatially flat Robertson-Walker gauge field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), the equation $(\star)$ of that theorem under its hypotheses (A) and (E) with $b = -\bar{M}_{P}^{2}/M^{2}$, its hypothesis (SR), and $N_{0} = 3H_{k}^{2}/M^{2}$ for the mode that leaves the Hubble length at $H_{k}$. By its clause (iv), under (A) no term of the equation feeds the radiation term, and by its Reading (argued) the oscillating phase that follows the stage then persists. One further named hypothesis, of this result only:
\begin{itemize}
\item[(DR)] \emph{(The decay; prior art, read, not derived here and not imported.)} The density $\rho_{o} = 3\bar{M}_{P}^{2}\bar H^{2}$ of the oscillating phase, $\bar H$ its mean Hubble rate ($\rho_{o} = \tfrac43\bar{M}_{P}^{2}/t^{2}$ when it is alone: the dust density of the mean law $a \propto t^{2/3}$, not the mean of $3\bar{M}_{P}^{2}H^{2}$, which is $2\bar{M}_{P}^{2}/t^{2}$), is transferred to radiation of density $\rho_{r}$ at a constant rate $\Gamma$: $\dot\rho_{o} + 3H\rho_{o} = -\Gamma\rho_{o}$, $\dot\rho_{r} + 4H\rho_{r} = \Gamma\rho_{o}$, $3\bar{M}_{P}^{2}H^{2} = \rho_{o} + \rho_{r}$, and the radiation thermalises. With $\Gamma_{1} = M^{3}/(192\pi\bar{M}_{P}^{2})$ the channels are: (DR1) each real scalar field component of mass far below $M$ and curvature coupling $\xi$ contributes $(1 - 6\xi)^{2}\Gamma_{1}$ (Gorbunov and Panin, arXiv:1009.2448, Eq. (7), at $\xi = 0$; Gorbunov and Tokareva, arXiv:1212.4466, Eq. (9)); (DR2) the gauge vectors contribute $s\,\Gamma_{1}$ through the anomaly of their couplings, $s = \sum_{i}b_{i}^{2}\alpha_{i}^{2}N_{i}/(4\pi^{2})$ with the couplings at $M/2$, taken in the bracket $0.0070 \le s \le 0.029$ (the second source, Eq. (8)); the bracket is not derived: it spans two mutually inconsistent statements of that one source as read (its interval $|\xi - \tfrac16| < 0.007$ and its two temperatures give $0.0071$ and $0.0082$, its sentence that the width is about $140$ times lower gives $0.029$) and an estimate from memory, $0.008$; (DR3) a Dirac fermion of mass $m < M/2$ contributes $Mm^{2}/(48\pi\bar{M}_{P}^{2})$ (the first source, Eq. (8)). Each channel lies outside (A): (DR1) at $\xi \ne \tfrac16$ needs a field that is not conformally covariant, (DR2) interactions, (DR3) a mass.
\end{itemize}
\emph{How the hypotheses are split.} (A) and (DR) cannot hold of the same content at the same time, so each clause says which it uses. \emph{During the stage} the equation $(\star)$ and its hypotheses (A), (E) are used, with the departures of (DR) neglected there; this is argued, not proved: the rates of (DR) are below $10^{-12}$ of the Hubble rate of the stage ($\Gamma/H_{k} = 5 \times 10^{-13}$ in (i)), and the term in $\alpha$ is of relative size $10^{-10}$ whichever content it counts. \emph{After the stage} (DR) is used. In clauses (i) to (v) the doublets are at the stored tree-level coupling $\xi = 0$ (\claimref{synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt}: the store records $\xi_{R} = 0$ at tree level for the rung field's doublets), so (A) is meant for the forty-eight Weyl fields and the twelve vectors only ($\alpha = 7/(40\pi^{2})$, clause (ii) of the trace-anomaly theorem) and the doublets enter only through (DR1) and through $g$. In clause (vi) the doublets are conformally coupled, (A) is meant for the free content ($\alpha = 127/(720\pi^{2})$), and the departure is the interaction of (DR2).

\emph{Status of the clauses.} The result is conjectured as a whole. Computed in exact arithmetic given the hypotheses, with $N_{0}$ as a parameter: (i), the formula of (ii), and the comparison of (v) with the cap for every $N_{0}$ from $50$ to $60$. Resting in addition on two constants from floating-point integration, entered as brackets: (iii), and through it the brackets of $N_{0}$ used in (ii), (iv) and (v). Resting on the bracket of (DR2): (vi). The Reading is argued.
\emph{Convention for the temperature.} $T_{r}$ is defined by $\tfrac{\pi^{2}}{30}g\,T_{r}^{4} = 3\bar{M}_{P}^{2}\Gamma^{2}$, the temperature of a radiation field whose Hubble rate is $\Gamma$, with $g = 116$ for the stored content (clause (vi) of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}). The pivot is $k_{*} = 0.05$ Mpc$^{-1}$ and $A_{s} = (2.100 \pm 0.030) \times 10^{-9}$, $n_{s} = 0.9649 \pm 0.0042$ are the stored values (Fact \claimref{synthesis.imported-planck-2018-lcdm-parameters}).
\begin{enumerate}
\item[(i)] \emph{(The rate for the stored content; computed given (DR).)} The stored content has eight real scalar components, of two doublets, at the stored tree-level curvature coupling $\xi = 0$ (the result cited above; clause (ii) of the trace-anomaly theorem notes that they then fall outside (A)). By (DR1), $\Gamma = 8\Gamma_{1} = M^{3}/(24\pi\bar{M}_{P}^{2}) = M/(24\pi|b|)$, between $70$ and $75$ GeV at the $N_{0}$ of (iii), and $M/\Gamma = N_{0}^{2}/(\pi A_{s})$ is $4.4 \times 10^{11}$. Beside it (DR2) adds the fraction $s/8$, about a thousandth, and by (DR3) a fermion of mass $m$ the fraction $\tfrac12(m/M)^{2}$.
\item[(ii)] \emph{(The temperature; computed given (E), (SR), (DR1) and (A) as split above.)} For $n$ scalar components at $\xi = 0$, $(T_{r}/\bar{M}_{P})^{4} = \tfrac{135}{4}\,(n^{2}/g)\,\pi^{2}A_{s}^{3}/N_{0}^{6}$, which is $\tfrac{540}{29}\pi^{2}A_{s}^{3}/N_{0}^{6}$ for the stored content: $T_{r}$ lies between $6.9$ and $7.2 \times 10^{9}$ GeV. In other conventions and counts at $\xi = 0$: at the mean Hubble rate $2/(3t)$ of the oscillating phase at $t = 1/\Gamma$ the factor is $(2/3)^{1/2}$; at equality of the two densities, the published coefficient, it is $0.636$; with four components, as for one doublet, $2^{-1/2}$. The lowest of these readings is above $3.1 \times 10^{9}$ GeV.
\item[(iii)] \emph{(The exit of the pivot; computed with two constants from floating-point integration, not proved.)} With $c$ the constant of the stage theorem's Reading (numerical, between $-1.1440$ and $-1.1430$) and $c_{R} = 1.106$ the late value of $\rho_{r}a^{4}\,\Gamma^{2/3}/(\bar{M}_{P}^{2}K^{4})$ for the transfer of (DR) started on $a = Kt^{2/3}$, the pivot's $N_{0}$ solves
\[
4\Bigl(N_{0} + \tfrac{1}{12}\ln\frac{N_{0}}{3} + c\Bigr) = \ln\biggl[\Bigl(\frac{H_{k}}{k_{*}}\Bigr)^{4}\,\frac{\pi^{2}}{30}\,\frac{g_{s0}^{4/3}}{g^{1/3}}\,\frac{T_{0}^{4}\,\Gamma^{2/3}}{c_{R}\,\bar{M}_{P}^{2}\,M^{8/3}}\biggr],
\]
with $g_{s0} = \tfrac{43}{11}$, $T_{0}$ the present temperature, $k_{*}$ the present physical momentum, and $M$, $H_{k}$, $\Gamma$ functions of $N_{0}$ and $A_{s}$ by the stage theorem and (i). For the stored content at $\xi = 0$: $53.8 < N_{0} < 53.95$ (numerically $53.87$); four components instead of eight lower it by $\tfrac{1}{12}\ln 4 = 0.12$, and the error of $A_{s}$ moves it by $0.006$. So $N_{0}$ is fixed by the content and its couplings with no further choice. Two assumptions are built into the equation: no entropy is released between $T_{r}$ and today, so that $g_{s}a^{3}T^{3}$ is conserved from $g_{s} = 116$ to $\tfrac{43}{11}$; and $g = 116$ and $\Gamma$ are those of one tower, so that with an equal share going to a mirror copy $g$, $\Gamma$ and $N_{0}$ change.
\item[(iv)] \emph{(The numbers against the stored record; computed on the bracket of (iii).)} On $53.5 < N_{0} < 54.3$, which contains the values of (iii) for eight and for four components: $n_{s} = 1 - 2/N_{0}$ between $0.9626$ and $0.9632$, $r$ between $0.0040$ and $0.0042$, running between $-0.00070$ and $-0.00067$, and $|b|$ between $5.75$ and $5.93 \times 10^{9}$ at the central amplitude (between $5.67$ and $6.02 \times 10^{9}$ with its error); at $N_{0} = 53.87$, $n_{s} = 0.9629$, $r = 0.0041$, $|b| = 5.83 \times 10^{9}$, $M = 3.19 \times 10^{13}$ GeV. The index is between $0.40$ and $0.56$ stored standard deviations below the stored $0.9649$, inside $0.9649 \pm 3 \times 0.0042$, and $r$ is below $0.036$. Each prediction has an uncomputed relative correction of order $1/N_{0}$ (for the index about $-0.001$). As an exposure outside the store (not stored; nothing here is imported): at face value, as a single number, the index is $3.2$ to $3.5$ standard deviations below $0.9743 \pm 0.0034$, the value for the combination of Planck, ACT DR6 and DESI data as read on the HTML page of arXiv:2511.06640v2; that source itself reports a tension of about two standard deviations when the model is fitted to the data directly. Both figures belong together.
\item[(v)] \emph{(Against Premise (R); computed, in exact arithmetic for every $N_{0}$ from $50$ to $60$.)} The stored cap on the lower heavy neutrino scale is $7.3 \times 10^{8}$ GeV (\claimref{synthesis.untuned-fit-caps-lightest-heavy-neutrino}: on a representative untuned fit, which rests on Premise (EW), \claimref{standard-model.premise-ew-equal-weight}, and with the lower heavy scale read as that fit's lightest heavy mass). Premise \claimref{neutrino.r-descent-reheats-below-lower-heavy} bounds $T_{\mathrm{desc}}$ by that scale; here $T_{\mathrm{desc}}$ is read as the temperature at which the radiation field begins, $T_{r}$. For the stored content at the stored coupling $T_{r}$ is between $9.4$ and $9.9$ times the cap, and in the lowest reading of (ii) more than $4.2$ times; all are above twice the cap. This does not rest on the numerical constants of (iii): for every $N_{0}$ from $50$ to $60$, $T_{r}$ is between $5.9$ and $7.9 \times 10^{9}$ GeV, $8.1$ to $10.8$ times the cap, and the lowest reading is above $2.6 \times 10^{9}$ GeV, $1.8$ times twice the cap. With the scalar channel alone the cap is met only for $|\xi - \tfrac16| \le \delta$ with $\delta$ between $0.0171$ and $0.0176$. So the stage with the stored content at its stored coupling, the premise and the cap cannot all be kept.
\item[(vi)] \emph{(The reading with conformally coupled doublets; computed given (DR2) and its bracket, which is not derived.)} If the eight components are conformally coupled, as (A) counts them, (DR1) gives nothing and the decay is through (DR2) and (DR3). With (DR2) alone and $0.0070 \le s \le 0.029$: $52.4 < N_{0} < 53.2$, $T_{r}$ between $2.0$ and $4.5 \times 10^{8}$ GeV, that is between $0.27$ and $0.62$ of the cap; $n_{s}$ between $0.9618$ and $0.9625$, at most $0.75$ stored standard deviations below the stored value. In this reading $T_{r}$ is below the cap.
\end{enumerate}
\emph{Reading (argued).} \emph{What gives.} With the stage, one of four things is given up: Premise (R) with $T_{\mathrm{desc}}$ read as $T_{r}$; the stored cap, that is the representative untuned fit under Premise (EW) or the identification of the two papers' scales that the cap rests on; the stored tree-level reading $\xi = 0$ of the doublets' curvature coupling, replaced by a coupling within $0.017$ of $\tfrac16$, which no stored result fixes; or the stage. \emph{The purpose of (R).} Before $H = \Gamma$ the radiation already produced has, if it thermalises at once (argued; thermalisation is not examined), $T = T_{r}\,(4/(15\,\Gamma t))^{1/4}$, falling as $a^{-3/8}$: above $2 \times 10^{12}$ GeV at $Mt = 10$ for $\xi = 0$ and of order $4 \times 10^{11}$ GeV in the reading (vi). So in the reading (vi) the premise's inequality holds for $T_{r}$ while its stated purpose, that no heavy state ever thermalised, is not secured by it: the plasma passes through temperatures hundreds of times the cap. The decay also produces heavy states directly, by (DR3) with a branching $\tfrac12(m/M)^{2}$ at $\xi = 0$, $2.6 \times 10^{-10}$ at the cap. \emph{What depends on (R).} Premise (R) had twelve stored results in its future cone before this result and the one on a decay through the shared metric were filed; the window of temperatures of the stored deposit results under (R) ends at the cap, and $7.0 \times 10^{9}$ GeV lies above it and inside their wider range up to $10^{12}$ GeV. At that temperature the stored reading (UE) of a white thermal deposit (\claimref{synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit}) would exceed $A_{s}$ at the pivot more than tenfold; that row is about a deposit that is white on the slice, and whether the plasma of a local decay has such a term is not examined here. \emph{The free number.} $N_{0}$ is fixed by (iii) once the content and its couplings are; the reading of the coupling moves it by one unit and the index by $0.0008$. The coefficient $b$ stays fitted. \emph{The towers.} The decay acts through the gauge field the towers share; if the fields of a mirror copy are present during the decay it receives an equal share (\claimref{synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits}), which this result does not take into account: $\Gamma$, $T_{r}$ and $N_{0}$ here are for one tower's content. The transport principle enters no step. Transport-absent.

## technical
The stage of slowly decreasing Hubble rate in the stored anomaly-corrected equation ends in an oscillation of the scalar curvature. With exactly conformal free content nothing damps it, so the route to a hot universe depends on how the content departs from that idealisation, and this is entered as a named hypothesis with the literature's rates. The stored content has eight scalar components whose stored tree-level curvature coupling is zero; each takes energy from the oscillation at the rate $M^{3}/(192\pi\bar{M}_{P}^{2})$, and the radiation field begins when the Hubble rate has fallen to the total rate, about $72$ GeV, at a temperature of $7.0 \times 10^{9}$ GeV. Matching the expansion from the exit of the pivot scale through the stage, the oscillating phase and the radiation field to the present fixes the one remaining quantity, $N_{0} = 53.9$, with no choice left, and so the predictions: $n_{s} = 0.963$, tensor ratio $0.0041$, running $-0.0007$, half a standard deviation from the stored index. Against the newer combination of Planck, ACT and DESI data, which the store has not imported, the index is about $3.3$ standard deviations low at face value, and about two when the model is fitted directly, by the one source read. The temperature is nearly ten times the stored cap on the lower heavy neutrino scale, so with the stored content at its stored coupling the mechanism contradicts Premise (R), read as a bound on that temperature and taken with the representative untuned fit under Premise (EW). If the doublets are conformally coupled instead, the decay goes through the anomaly of the gauge couplings, a thousand times slower, and the temperature falls to between $2$ and $4.5 \times 10^{8}$ GeV, below the cap; but the plasma is hotter before the radiation field begins if it thermalises at once (argued), so the premise's purpose is still exposed. The result is conjectured as a whole: the comparison with the cap at the stored coupling is exact arithmetic given the hypotheses, while the value of $N_{0}$ rests on two constants from floating-point integration and the conformal reading on a bracket that is not derived; the temperatures and the count $g = 116$ are for one tower, with no entropy released after the radiation field begins. Everything here is the standard account of reheating after the curvature-squared stage, set against the store's numbers. Transport-absent.

## lay
After the slow period of expansion described in the companion result, the universe is left with a ringing of its own curvature and no heat. Heat appears only if the ringing can shake particles into existence, and it can do so for particles of a kind the series has: its eight Higgs-type field components, in the form the series currently writes them. Using the published rate for this process, the hot universe would begin at about seven billion GeV. That number fixes how long the slow period lasted after today's largest structures were seeded, and with it the predicted tilt of the primordial ripples, which agrees with the Planck satellite's value. But the series also assumes, for its account of the matter-antimatter balance, that the hot universe never exceeded a temperature some ten times lower. So the mechanism, the series' present description of those fields and that assumption cannot all stand. A different description of the fields, in which they do not feel the ringing directly, brings the temperature under the limit, at the cost of a choice the series has not made, and even then the first heat produced is much hotter than the limit for a while, if it settles into a common temperature at once, which is argued and not shown.

## one-liner
Conjectured as a whole (the comparison with the cap is exact given the hypotheses; $N_{0}$ rests on two floating-point constants): given (E), (SR), (A) during the stage and the literature's decay rates (DR) after it, the oscillation that ends the curvature-squared stage heats the stored content, through its eight scalar components at the stored coupling $\xi = 0$, at $\Gamma = M/(24\pi|b|) \approx 72$ GeV, so the radiation field begins at $T_{r} = 7.0 \times 10^{9}$ GeV, the pivot has $N_{0} = 53.9$ with no further choice, $n_{s} = 0.963$ and $r = 0.0041$ (half a stored standard deviation from the stored index), and $T_{r}$ is $9.4$ to $9.9$ times the stored cap $7.3 \times 10^{8}$ GeV (untuned fit under (EW)) on the $T_{\mathrm{desc}}$ of Premise (R), read as $T_{r}$; with conformally coupled doublets the decay through the gauge anomaly gives $2.0$ to $4.5 \times 10^{8}$ GeV, below the cap (standard reheating; transport-absent).
