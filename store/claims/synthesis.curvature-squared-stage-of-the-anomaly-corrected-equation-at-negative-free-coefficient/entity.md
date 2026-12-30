---
id: synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient
kind: claim
version: 1
title: Curvature-squared stage of the anomaly-corrected equation at negative free coefficient
status: proved
region: synthesis
subject: quantum-fields
tags: [curvature-and-field-equations, recovers-known-physics, undetermined-input, confronted-with-data]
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
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  - synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources@1
  - synthesis.imported-planck-2018-lcdm-parameters@3
  proof: proof-main.tex
quantities:
- quantity.reduced-planck-mass@1
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_free_term_in_the_hubble_rate_and_the_stable_sign
- kind: check
  ref: check.py::check_square_root_variable_and_the_lyapunov_function
- kind: check
  ref: check.py::check_stage_identity_barriers_and_efold_bounds
- kind: check
  ref: check.py::check_oscillating_phase_amplitude_law_and_mean_expansion
- kind: check
  ref: check.py::check_spectrum_under_sr_by_the_stored_criterion_and_the_coefficient_from_the_stored_amplitude
lineage:
  motivated_by:
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall
  - synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Wording only, version kept: a dated paragraph at the technical level; the formal level, the proof and the checks are untouched. Leon Butler''s decision of 30 December 2026: the stored reading of the rung doublets'' curvature couplings is the conformal point (the four-couplings result, version 2), in place of the tree-level value 0. Where the formal level and the note say that the doublets at their stored tree-level coupling fall outside hypothesis (A), that describes the store before 30 December 2026: at the adopted reading they lie inside (A) at tree level, and the content departs from (A) only through interactions and masses. No clause changes.'
  open_problem: op.descent-state-and-spectrum
  note: >-
    Filed against the item "Not done: the solutions with a nonzero free coefficient b beyond their power-law
    origins" of the stored trace-anomaly result and the item "a state of the conformal factor" left uncovered by
    the band-data result. Everything here is standard physics: the stage is the curvature-squared stage of
    Starobinsky (1980), its spectrum is that of Mukhanov and Chibisov (1981) and Starobinsky (1983). Nothing is
    claimed as new except the statements about the store: that the stored equation has the stage for the sign
    of b in the first range of its clause (iv), that the root of its clause (v) is not used, that under (A)
    the radiation term is not fed by the equation (proved) and the stage then does not join a radiation field
    (argued), and what the stored amplitude then fixes. Hypotheses (A)
    and (E) are those of the stored result, unchanged, and are not stored premises; (SR) is a hypothesis of
    this result only and nothing is imported. Sources. READ on the web (the ar5iv copy, through a tool that
    answers questions about the page; the PDF was not seen): A. De Felice and S. Tsujikawa, f(R) theories,
    Living Rev. Relativity 13 (2010) 3, arXiv:1002.4928, Eqs. (2.13), (3.9) to (3.14), (3.31), (3.33), (7.37),
    (7.38), (7.50), (7.52), (7.58), (7.59), (7.69) to (7.73); its signature is (-,+,+,+) and its scalar is
    6(2H^2 + dH/dt), the store's sign on the Robertson-Walker field; it writes the amplitude as
    (N^2/(3 pi))(M/m_pl)^2 with the non-reduced mass, which is N^2 M^2/(24 pi^2) in reduced Planck units.
    FROM MEMORY, not read: A. A. Starobinsky, Phys. Lett. B 91 (1980) 99; V. F. Mukhanov and G. V. Chibisov,
    JETP Lett. 33 (1981) 532; A. A. Starobinsky, Sov. Astron. Lett. 9 (1983) 302; A. Vilenkin, Phys. Rev. D 32
    (1985) 2511; M. V. Fischetti, J. B. Hartle and B. L. Hu, Phys. Rev. D 20 (1979) 1757; P. Anderson, Phys.
    Rev. D 28 (1983) 271 (bibliographic data from memory, to be checked before any import). None of these
    references is in store/references.yaml. Numerical statements obtained in floating point and quoted as
    such in the Reading (after the stage), with no check behind them: the end of the stage at H = 0.386 M, the constant -1.1437,
    and the fall of the radiation share in a sample solution with C > 0. Cited in the Reading by reference
    only, with no uses edge: the slice result, the band-data result, the premise (TT), the red-tilt ledger's
    rule for a match as recorded on the open problem, and the result on a decay through the shared metric filed
    in the same session. Searches of the store before filing (literal, over claims, notes, objects, predictions):
    "Starobinsky" two entities (the stored trace-anomaly result, and the audited scale relations, which cites
    the de Sitter root from memory); "scalaron", "slow roll", "slow-roll", "quasi de Sitter", "e-folds between",
    "oscillating scalar curvature", "decay of the curvature" none; so the store held no stage of slowly
    decreasing Hubble rate before this result. Not done: the perturbed field equation with the free term in
    the store's language, so that (SR) remains a hypothesis; the corrections of relative order 1/N_0 to the
    spectrum; the solutions for H of order the reduced Planck mass, where the term in alpha matters; whether
    a power-law origin of the stored clause (iv) connects to a stage; an error bound for the averaged
    oscillating phase; the fluctuations that the light doublets at the stored tree-level coupling would acquire
    during the stage (isocurvature, modulated decay); Weyl-curved fields. The postulates in the derived holds-given (thirty; twenty-two through the
    stored trace-anomaly result's pins of the content count and of the ceiling, eight more through the
    red-tilt criterion) come in through whole-entity pins; clauses (i) to (iv) use none of them, clause (v)
    uses only the form (E) and clause (i) of the criterion, clause (vi) uses the stored content through alpha.
    Transport-absent.
---

## formal
Units, gauge field, sign conventions and hypotheses are those of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}: $\hbar = c = 1$, $\bar{M}_{P}^{-2} = 8\pi G$, the spatially flat Robertson-Walker gauge field $\hb^{-1}(\gamma_{0}) = \gamma_{0}$, $\hb^{-1}(\gamma_{i}) = a(t)\gamma_{i}$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), $H = \dot a/a$, scalar $\mathcal{R} = 6(\dot H + 2H^{2})$ in the store's sign, and its two named hypotheses, neither a stored premise: (A), the content is free and conformally covariant in a Hadamard, homogeneous and isotropic state, with trace $\alpha\mathcal{E} + b\,\Box\mathcal{R}$ of its expected stress on Weyl-flat fields, $\mathcal{E} = 24H^{2}(\dot H + H^{2})$, $\Box\mathcal{R} = \ddot{\mathcal{R}} + 3H\dot{\mathcal{R}}$; (E), the whole expected stress is the source of the field equation. By its clause (iii) the equation on $\gamma_{0}$ is
\[
3\bar{M}_{P}^{2}H^{2} = \frac{C}{a^{4}} + 6\alpha H^{4} + b\Bigl(H\dot{\mathcal{R}} - \tfrac{1}{12}\mathcal{R}^{2} + H^{2}\mathcal{R}\Bigr), \qquad (\star)
\]
with $C \ge 0$ a constant of the state, $\alpha > 0$ fixed by the content that (A) counts ($\alpha = 127/(720\pi^{2})$ for the content stored there, one tower's) and $b$ the coefficient the renormalisation leaves free. A third named hypothesis is used in clauses (v) and (vi) only:
\begin{itemize}
\item[(SR)] \emph{(The spectrum of the stage; prior art, read, not derived here and not imported.)} (a) A first-order scalar perturbation of a stage of clause (iii) has one mode of its own, the comoving curvature perturbation $\zeta_{k}$ at comoving momentum $k$, with $\ddot\zeta_{k} + \bigl(3H + \dot Q/Q\bigr)\dot\zeta_{k} + (k/a)^{2}\zeta_{k} = 0$, where $Q = 3\bar{M}_{P}^{2}\dot F^{2}/\bigl(2F(H + \dot F/(2F))^{2}\bigr)$ and $F = 1 + \mathcal{R}/(3M^{2})$; the two transverse trace-free modes obey the same equation with $F$ in place of $Q$. (b) Each of these modes is a canonical pair in its adiabatic vacuum before it leaves the Hubble length, normalised by the weight of its equation ($a^{3}Q$ for $\zeta_{k}$; the source's normalisation for the transverse modes), so that after it leaves $\Delta^{2}_{\zeta}(k) = H^{2}/(4\pi^{2}Q)$ and $\Delta^{2}_{t}(k) = 2H^{2}/(\pi^{2}\bar{M}_{P}^{2}F)$, evaluated when $k = aH$, to leading order in $M^{2}/H^{2}$ (De Felice and Tsujikawa 2010, Eqs. (7.37), (7.38), (7.50), (7.52), (7.58); first obtained by Mukhanov and Chibisov 1981 and Starobinsky 1983, from memory). Part (a) presupposes a field equation for perturbed fields that contains the free term, which (A) and (E) do not supply: the source obtains it from an action whose density is proportional to $\mathcal{R} + \mathcal{R}^{2}/(6M^{2})$. Part (b) posits states on the scalar direction of the gravitational gauge field.
\end{itemize}
\begin{enumerate}
\item[(i)] \emph{(The free term and the stable sign; proved given (A) and (E).)} $H\dot{\mathcal{R}} - \tfrac{1}{12}\mathcal{R}^{2} + H^{2}\mathcal{R} = 6H\ddot H + 18H^{2}\dot H - 3\dot H^{2}$. The trace of the field equation is $\bar{M}_{P}^{2}\mathcal{R} = \alpha\mathcal{E} + b\,\Box\mathcal{R}$, and about the flat field $H = 0$, where $\mathcal{E}$ and $3H\dot{\mathcal{R}}$ are of second order, it is $b\,\ddot{\mathcal{R}} = \bar{M}_{P}^{2}\mathcal{R}$. For $b < 0$ the scalar oscillates with frequency $M = \bar{M}_{P}/\sqrt{|b|}$; for $b > 0$ it grows at the rate $\bar{M}_{P}/\sqrt{b}$. The stable sign $b < 0$ is the first of the two ranges of clause (iv) of the cited theorem, with balancing exponent between $\tfrac12 - \alpha/(12|b|)$ and $\tfrac12$. From here on $b = -\bar{M}_{P}^{2}/M^{2}$.
\item[(ii)] \emph{(The square-root variable; proved given (A) and (E).)} For a smooth $w$ with $w^{2} = H$, $(\star)$ multiplied by $M^{2}/(3\bar{M}_{P}^{2})$ is $4w^{3}$ times
\[
\ddot w + 3w^{2}\dot w + \frac{M^{2}}{4}\,w\Bigl(1 - \frac{2\alpha w^{4}}{\bar{M}_{P}^{2}}\Bigr) = \frac{M^{2}C}{12\bar{M}_{P}^{2}a^{4}w^{3}} .
\]
At $\alpha = 0$, $C = 0$ this is an oscillator of frequency $M/2$ with the friction $3H\dot w$, and $L = \tfrac12\dot w^{2} + \tfrac18M^{2}w^{2} = \dot H^{2}/(8H) + M^{2}H/8$ obeys $\dot L = -3w^{2}\dot w^{2} = -\tfrac34\dot H^{2} \le 0$: every solution with $H \ge 0$ (the variable $w$ does not represent $H < 0$) is bounded for later times and tends to the flat field. For $\alpha > 0$ and $C = 0$ the function $L_{\alpha} = L - \alpha M^{2}w^{6}/(12\bar{M}_{P}^{2})$ has the same derivative $-3w^{2}\dot w^{2}$, and the stability is local: its potential turns over at $w^{4} = \bar{M}_{P}^{2}/(2\alpha)$, the root of clause (v) of the cited theorem, and the conclusion holds for the solutions that start below that root with $L_{\alpha} < M^{2}\bar{M}_{P}/(12\sqrt{2\alpha})$. For $b = +\bar{M}_{P}^{2}/\mu^{2}$ the linear term is $-\tfrac14\mu^{2}w$ and the flat field is a saddle, with growth of $w$ at the rate $\mu/2$.
\item[(iii)] \emph{(The stage; proved given (A) and (E).)} Put $u = \dot H + M^{2}/6$. Wherever $H > 0$, $(\star)$ is
\[
\dot u + 3Hu = \frac{\dot H^{2}}{2H} + \frac{\alpha M^{2}H^{3}}{\bar{M}_{P}^{2}} + \frac{M^{2}C}{6\bar{M}_{P}^{2}a^{4}H} ,
\]
whose right side is positive. Let $H_{0} > H_{1} > 0$, $a_{0} > 0$ and
\[
\epsilon_{*} = \frac{M^{2}}{216H_{1}^{2}} + \frac{\alpha H_{0}^{2}}{3\bar{M}_{P}^{2}} + \frac{C}{18\bar{M}_{P}^{2}a_{0}^{4}H_{1}^{2}} < \epsilon < \frac16 .
\]
Every solution with $a(t_{0}) = a_{0}$, $H(t_{0}) = H_{0}$ and $0 \le u(t_{0}) \le \epsilon M^{2}$ reaches $H_{1}$ at a finite time $t_{1}$, and on $[t_{0}, t_{1}]$
\[
-\frac{M^{2}}{6} \le \dot H \le -\frac{(1 - 6\epsilon)M^{2}}{6}, \qquad \frac{3(H_{0}^{2} - H_{1}^{2})}{M^{2}} \le \ln\frac{a(t_{1})}{a(t_{0})} \le \frac{3(H_{0}^{2} - H_{1}^{2})}{(1 - 6\epsilon)M^{2}} ,
\]
so $H(t)$ lies between $H_{0} - \tfrac16M^{2}(t - t_{0})$ and $H_{0} - \tfrac16(1 - 6\epsilon)M^{2}(t - t_{0})$, and $a(t) = a_{0}\exp\bigl(H_{0}(t - t_{0}) - \tfrac{1}{12}M^{2}(t - t_{0})^{2}\bigr)$ up to a factor between $1$ and $\exp\bigl(\tfrac12\epsilon M^{2}(t - t_{0})^{2}\bigr)$. At $\alpha = 0$, $C = 0$ and $H_{1}^{2} > \tfrac{3}{100}M^{2}$, a solution with $0 \le u(t_{0}) \le M^{4}/(200H_{0}^{2})$ has $0 \le u \le M^{4}/(200H^{2})$ on $[t_{0}, t_{1}]$ and
\[
\ln\frac{a(t_{1})}{a(t_{0})} \le \frac{3(H_{0}^{2} - H_{1}^{2})}{M^{2}} + \frac{9}{100}\ln\frac{H_{0}^{2} - \tfrac{3}{100}M^{2}}{H_{1}^{2} - \tfrac{3}{100}M^{2}} ;
\]
between $H_{0}^{2} = 21M^{2}$ and $H_{1} = M$ the number of e-folds is then between $60$ and $60.28$. This sharp count is proved at $\alpha = 0$, $C = 0$ only: for the stored $\alpha$ the general band gives $60$ to $60/(1 - 6\epsilon)$ (to $61.9$ at $\epsilon = \tfrac{1}{200}$), and the sharp barrier with $\alpha > 0$ is not proved. The data of a stage are $(a_{0}, H_{0}, \dot H(t_{0}), C)$ in an open set; they are free initial data, which nothing in the series supplies; the root $H^{2} = \bar{M}_{P}^{2}/(2\alpha)$ of clause (v) of the cited theorem is not used.
\item[(iv)] \emph{(The radiation term; proved given (A) and (E).)} Under (A) the constant $C$ is a constant of the state (clause (iii) of the cited theorem: the state-dependent part of the stress of free conformally covariant content is conserved by itself), and $(\star)$ has no other state-dependent term. So along every solution the radiation term is $C/a^{4}$ with the same $C$: across a stage of $N$ e-folds it falls by exactly $e^{-4N}$, and no term of $(\star)$ feeds it afterwards, whatever the scalar curvature does. What then follows the stage is in the Reading, argued.
\item[(v)] \emph{(The spectrum; computed given (A), (E) and (SR).)} On a stage write $N_{0} = 3H^{2}/M^{2}$, which decreases by one per e-fold to leading order. Then $F = (4H^{2}/M^{2})\bigl(1 + 1/(2N_{0})\bigr)$ up to $2u/M^{2}$, and $Q = 2\bar{M}_{P}^{2}/N_{0}$ up to a relative correction of order $1/N_{0}$. In minus the conformal time the equation of $\zeta_{k}$ is, over a few e-folds, the stored form (E) of Theorem \claimref{synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources} with $(f, \kappa, P) = (-3 - 2/N_{0}, 0, 0)$ up to order $N_{0}^{-2}$; it is not exactly of that form, because $N_{0}$ varies. By its clause (i), $\nu = \tfrac32 + 1/N_{0}$, the spectrum is red ($f^{2} > 9$) and
\[
n_{s} - 1 = -\frac{2}{N_{0}}, \qquad \Delta^{2}_{\zeta} = \frac{N_{0}^{2}M^{2}}{24\pi^{2}\bar{M}_{P}^{2}} = \frac{N_{0}^{2}}{24\pi^{2}|b|}, \qquad r = \frac{\Delta^{2}_{t}}{\Delta^{2}_{\zeta}} = \frac{12}{N_{0}^{2}}, \qquad \frac{dn_{s}}{d\ln k} = -\frac{2}{N_{0}^{2}} ,
\]
each with $N_{0}$ taken when the mode leaves the Hubble length and up to a relative correction of order $1/N_{0}$, not computed. The index is inside the stored three-sigma window of that clause exactly for $2/0.0477 \le N_{0} \le 2/0.0225$, that is from $41.93$ to $88.88$.
\item[(vi)] \emph{(The coefficient from the stored amplitude; computed given (A), (E) and (SR).)} With $A_{s} = (2.100 \pm 0.030) \times 10^{-9}$ at the pivot (Fact \claimref{synthesis.imported-planck-2018-lcdm-parameters}), $|b| = N_{0}^{2}/(24\pi^{2}A_{s})$: $5.03 \times 10^{9}$, $5.86 \times 10^{9}$ and $7.24 \times 10^{9}$ at $N_{0} = 50$, $54$, $60$, each $\pm 1.4\%$ from the amplitude. At $N_{0} = 54$: $M = \bar{M}_{P}/\sqrt{|b|}$ between $3.17$ and $3.19 \times 10^{13}$ GeV, the Hubble rate when the pivot leaves between $1.34$ and $1.36 \times 10^{14}$ GeV, $n_{s} = \tfrac{26}{27} = 0.9630$, $r = \tfrac{1}{243} = 0.0041$, running $-\tfrac{1}{1458}$. The share of the term in $\alpha$ in the density there is $x = 2\alpha H^{2}/\bar{M}_{P}^{2} = \tfrac{127}{45}A_{s}/N_{0} = 1.10 \times 10^{-10}$, and $1.28 \times 10^{-10}$ at the start of sixty e-folds. The value of $N_{0}$ at the pivot is not fixed by this result: it depends on what follows the stage.
\end{enumerate}
\emph{Reading (argued).} \emph{The origin of the stage.} The stage needs no solution above it: sixty e-folds begin at $H_{0} = 4.6\,M$, about $1.5 \times 10^{14}$ GeV, where the term in $\alpha$ is of relative size $10^{-10}$, so the de Sitter root at $5.3\,\bar{M}_{P}$ plays no part. No stored wall or origin supplies the data $(H_{0}, \dot H(t_{0}))$: the tame wall is what the cited theorem removes, and its power-law origin for $b < 0$ has an exponent just below $\tfrac12$, a decelerating field on which $\mathcal{R}$ is small, with no shown connection to a stage. Followed back along the slow curve, $H$ grows without a bound in this result. The start of the stage is free initial data, which nothing in the series supplies. \emph{After the stage (argued by first-order averaging, with no error bound; its coefficients are checked exactly; the three numbers are from floating-point integration).} At $\alpha = 0$, $C = 0$ the slow decrease ends by itself: $-\dot H = H^{2}$ is reached at $H = 0.386\,M$. For $Mt \gg 1$ the solution is $w = A\cos(\tfrac12Mt + \varphi)$ up to terms of order $A^{3}$, with $\dot A = -\tfrac38A^{3}$, $A^{2} = 4/(3t)$, so $H = \tfrac{4}{3t}\cos^{2}(\tfrac12Mt + \varphi)$ and $\mathcal{R} = -\tfrac{4M}{t}\sin(Mt + 2\varphi)$, with mean $H = 2/(3t)$: the mean expansion is $a \propto t^{2/3}$ and the mean of $3\bar{M}_{P}^{2}H^{2}$ is $2\bar{M}_{P}^{2}/t^{2}$, falling as $a^{-3}$. Along the solution that leaves a stage at $H_{k}$, with $N_{0} = 3H_{k}^{2}/M^{2}$, $\ln\bigl(a(t)/a_{k}\bigr) = N_{0} + \tfrac16\ln(H_{k}/M) + c + \tfrac23\ln(Mt)$ up to terms that vanish for large $Mt$, with $c = -1.1437$ (between $-1.1440$ and $-1.1430$ for $H_{k}$ between $3M$ and $6M$). \emph{The join.} By (iv) nothing in $(\star)$ feeds the radiation term, and $C/a^{4}$ falls faster than $a^{-3}$, so on the averaged solution its share of the density falls as $1/a$ and the oscillating phase persists: under (A) and (E) alone the stage is not followed by the radiation field, and it is followed by it only if the content departs from (A) (a field that is not conformally covariant, or interactions). This is argued, not proved: it rests on the averaged solution. The cited theorem already notes that the doublets at their stored tree-level curvature coupling fall outside (A). \emph{The slice.} If the event at which the radiation field begins is read as the descent, its slice is, outside the Hubble length and to leading order, a slice of uniform expansion, the reading (UE) of \claimref{synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit}; the deposit on it is not white: its contrast is fixed by $\zeta$ through that result's constraint, $\delta = \tfrac23X^{-2}\zeta$ to leading order, with index $4 + (n_{s} - 1)$. So none of the three stored readings of a white deposit applies, and the stage supplies the datum that \claimref{synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope} leaves free, the growing amplitude of the descent. \emph{The price.} The coefficient $b$ is one new free number, fitted to the amplitude, and its sign is chosen by stability; by the rule recorded on the open problem the route then counts only through the further numbers of (v), once $N_{0}$ is fixed without a second choice. Part (b) of (SR) is not covered by Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, which posits states on the two transverse trace-free directions at first order and nothing more. The constant $\alpha$ counts one tower's content, and a decay of the scalar curvature acts through the gauge field that the towers share (\claimref{synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits}). \emph{The postulates in the past cone.} The postulates that the build lists as holding this result (thirty of them, the field-space premise, the local-horizon premise and Hypothesis (U) among them) enter through the pins of the two cited theorems as whole entities (the content count and the ceiling behind the stored equation's numbers, the stored rows of the ledger behind the criterion). Clauses (i) to (iv) use none of them: they hold for every $\alpha \ge 0$. Clause (v) uses only the form (E) and the index of the criterion's clause (i), and clause (vi) uses the stored content through the value of $\alpha$. The stage is the curvature-squared stage of Starobinsky; the transport principle does not enter any step. Transport-absent.

## technical
The stored equation for the expanding gauge field with the trace anomaly as part of its source has one coefficient, $b$, that the renormalisation leaves free, and the stored result treated only $b = 0$ and the power-law origins. For one sign of $b$, the negative one in the store's convention, the flat field is stable: the scalar curvature then obeys the equation of an oscillator of frequency $M = \bar{M}_{P}/\sqrt{|b|}$. For that sign the equation has solutions on which the Hubble rate falls slowly and linearly in time, $\dot H = -M^{2}/6$, for as long as $H$ is above $M$; the proof is a trapping region for $\dot H + M^{2}/6$, valid with the anomaly term and with radiation present, and it gives the number of e-folds between two values of $H$ as $3(H_{0}^{2} - H_{1}^{2})/M^{2}$ within explicit bounds. Sixty e-folds need a start at $H = 4.6\,M$; the de Sitter solution of the anomaly term alone, five reduced Planck masses, is not involved. No stored result supplies the start of the stage; it is free initial data. With exactly conformal free content, as the stored hypothesis (A) has it, the radiation term of the equation is fixed by a constant of the state and nothing in the equation feeds it (proved). What follows the stage is argued, by averaging: the slow decrease ends by itself in an oscillation of the curvature whose mean expansion is that of dust, and since radiation dilutes faster than that, the stage does not join the radiation field unless the content departs from (A). Given the literature's formulas for the perturbations of the stage, entered as hypothesis (SR), the stored criterion for a red spectrum gives the index $-2/N_{0}$, and the amplitude, the tensor ratio and the running follow as functions of $N_{0} = 3H^{2}/M^{2}$ at the exit of the mode. The stored amplitude then fixes $|b|$ near $5.9 \times 10^{9}$ for $N_{0} = 54$. This is the curvature-squared stage of Starobinsky and the spectrum of Mukhanov, Chibisov and Starobinsky, stated for the stored equation: one fitted number, a hypothesis on a state of the scalar direction of the gravitational gauge field that the store does not posit, and no use of the transport principle. Transport-absent.

(30 December 2026.) By Leon Butler's decision of 30 December 2026 the stored reading of the rung doublets' curvature couplings is the conformal point, the coupling to the Hermitian norm equal to $\tfrac16$ and the three other invariant couplings zero (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, clause (vii) and its paragraph on the stored reading; a reading adopted by decision, not a derivation). Where the formal level speaks of the doublets at their stored tree-level curvature coupling it means the value $0$, the stored reading until that date. At the adopted reading the doublets are conformally coupled at tree level and so lie inside hypothesis (A), like the Weyl fields and the vectors. The stored content then departs from (A) only through its interactions and masses, and whether the stage is followed by a radiation field rests on those alone (the decay channels through the anomaly of the gauge couplings and through fermion masses of the companion result on the end of the stage; argued there, with a rate bracket that is not derived). No clause of this result changes.

## lay
The series has an equation for how the early universe expands when the unavoidable quantum corrections of its matter are included. That equation contains one number the theory does not fix. If the number is negative and large, the equation allows a period in which the expansion rate falls very slowly, so that space grows enormously, and the period stops by itself. This is a well-known mechanism from 1980, found here inside the series' own equation, not a new one and not a consequence of the series' founding principle. What is established: the period exists for the sign that keeps empty space stable, it needs a starting condition far below the Planck scale, which nothing in the series supplies, and with the idealised matter of the stored equation nothing in the equation feeds heat, so that, as far as an averaged calculation shows, it would not hand over to a hot universe and something beyond that idealisation is needed. If the standard account of quantum ripples during such a period is granted as an assumption, the measured strength of the ripples fixes the free number, about six billion, and the tilt of the ripples follows from how long the period lasted after the observed scales formed.

## one-liner
Given (A) and (E) of the stored trace-anomaly equation, the flat field is stable exactly for $b < 0$ and for that sign there is a stage with $-M^{2}/6 \le \dot H \le -(1 - 6\epsilon)M^{2}/6$, $M = \bar{M}_{P}/\sqrt{|b|}$, sixty e-folds from $H = 4.6M$ (its start free data, which nothing in the series supplies), and under (A) the radiation term $C/a^{4}$ has $C$ constant, so no term of the equation feeds it (that the stage then ends in an oscillation of mean law $a \propto t^{2/3}$ and does not join the radiation field is argued); given the literature's spectrum (SR), $n_{s} - 1 = -2/N_{0}$, $r = 12/N_{0}^{2}$ and the stored amplitude gives $|b| = N_{0}^{2}/(24\pi^{2}A_{s}) = 5.86 \times 10^{9}$ at $N_{0} = 54$ (the curvature-squared stage of Starobinsky; transport-absent).
