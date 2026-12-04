---
id: synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state
kind: claim
version: 1
title: 'The ladder wording of (R) on window modes of the continuum I-state'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, car-algebra, hawking-temperature, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-03-r-theorem
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that Premise (R) be derived as a theorem from premises that carry no temperature, and the instruction that the gap between its ladder wording and the continuum be closed with an exact error statement or stated precisely)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-03-r-theorem
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - hawking.i-state-continuum@5
  - hawking.imported-quasi-free-states-car-algebra@2
  - hawking.imported-ideal-fermi-gas-uniqueness@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_one_ladder_gluing_relation_is_the_fermi_value
- kind: check
  ref: check.py::check_window_ladders_restrict_to_the_gibbs_product_at_the_same_period
- kind: check
  ref: check.py::check_direction_of_the_effective_weight
- kind: check
  ref: check.py::check_constant_of_the_variance_bound
- kind: check
  ref: check.py::check_another_period_moves_the_weight_out_of_the_window
- kind: check
  ref: check.py::check_invariant_state_at_another_period_fails_on_a_window
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.positive-null-energy-gives-r-premises
  - synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages
  - synthesis.point-spectrum-boost-admits-no-half-sided-translations
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, for the request of 3 December 2026 that Premise (R) be derived as
    a theorem from premises that carry no temperature. This entity is the discretisation step only: it takes
    the continuum I-state at a period as given (its hypothesis, a theorem of the store for any self-adjoint
    one-particle generator) and says exactly what of the ladder wording of (R) holds on subalgebras of the
    continuum mode space. It derives no period: the period is that of the I-state it starts from. Which
    horizon state is the I-state is the business of other results (for the eternal hole, the stored chain
    from boost stationarity and a local condition at the edge; for a hole formed by collapse, results filed
    alongside). Past cone: three stored results, no postulate; neither (R) nor (N+) is in it, and they are
    named in lineage only. What was already stored and is not claimed: that the ladder values are recovered
    for modes of vanishing Mellin width (synthesis.positive-null-energy-gives-r-premises (iv)); that no
    one-particle vector of the continuum is a boost eigenvector and that subalgebras on vectors tuned by hand
    can carry the occupations of any array (the twist-integral result, clause (i)); the obstruction to
    half-sided translations on point spectrum. What is added: the untuned statement (every window mode
    carries the ladder wording at the same period, at a weight inside its own window), the joint statement
    on a family of windows as a restriction of the given state, the flow error, the variance bound with its
    constant, the direction of the shift, the interval of periods a window mode admits, and the converse
    within invariant states (clause (vi)), by which the ladder wording with the weight confined to the window
    is equivalent to the continuum statement. Kill conditions
    registered before computing: (D1) the discretisation needs a choice of packet that is itself a period or
    a temperature. It did not fire for clauses (i) to (iv) and (vi), which hold for every unit vector, every family
    of disjoint windows and every width (the effective weight is not chosen: it is the one weight at which
    the gluing relation of (R) holds for the given state and period, and the theorem is that it lies in the
    mode's window); it does fire for clause (v)(c), the exact realisation of prescribed
    weights, whose tuning uses the Fermi function at the period, and the clause says so. (D-own) the claimed
    direction of the shift fails for some symmetric measure: it did not (closed formula); for measures of
    mixed sign that are not symmetric there is no direction, which is clause (iv)(c). Decisions for the
    maintainer: (1) whether the ladders of Premise (R), which are those of the radial atom with unit
    J = e_2 e_3, are to be read as window ladders of the generators' continuum (unit I_4): this reading is
    not in the store, it is the hypothesis under which this theorem delivers the stored wording of (R) from
    a continuum statement, and it carries no period; (2) whether the note in (R) that the ladder wording is
    recovered only for modes of vanishing Mellin width is to be replaced by a pointer to clauses (i) to (iii)
    here (recovered exactly at a weight inside the window, the flow to within the window's width);
    (3) whether the weights of the dependants that take them from (Q) are to be read as effective weights.
    Literature, cited from memory and not premises: the restriction of a quasi-free state to the CAR algebra
    of a subspace is quasi-free with the compressed symbol (Araki 1971; Bratteli and Robinson, Vol. 2,
    Section 5.2); Jensen's inequality; Stone's theorem. No novelty is claimed for any step: the statement is
    elementary spectral theory of the Fermi function. Ledger: transport-absent.
---

## formal
Let $\CAR(\mathfrak{h})$ be the continuum mode space of Definition \claimref{obj.hawking.continuum-mode-space}: $\mathfrak{h}$ a complex Hilbert space with unit $I_{4}$ (numbers are read in $\mathrm{span}\{1, I_{4}\}$), $h$ self-adjoint with spectral measure $E$, $\tau_{t}(a(f)) = a(e^{I_{4}th}f)$. Let $\beta > 0$ and let $\omega_{I}$ be the continuum I-state at $\beta$, the gauge-invariant quasi-free state with symbol $A_{I} = (1 + e^{\beta h})^{-1}$ (Theorem \claimref{hawking.i-state-continuum}, stated there at $\beta = 2\pi/\kappa$ with $\kappa > 0$ arbitrary, that is for any $\beta > 0$); this is the hypothesis, and no other property of the state is used. Write $m(x) = (1 + e^{\beta x})^{-1}$. For a unit vector $f$ let $\mu_{f}(\cdot) = \ip{f}{E(\cdot)f}$ be its spectral measure, a probability measure on $\R$, and
\[
n_{f} = \omega_{I}\big(a^{*}(f)a(f)\big) = \int m\,d\mu_{f}, \qquad \varpi_{f} = \frac{1}{\beta}\ln\frac{1 - n_{f}}{n_{f}} \quad\text{(the \emph{effective weight} of $f$, so that } m(\varpi_{f}) = n_{f}\text{)}.
\]
The \emph{ladder of $f$} is $\{v, v^{*}\}$ with $v = a(f)$: $v^{2} = 0$, $vv^{*} + v^{*}v = 1$; put $K_{f} = v^{*}v - \tfrac12$. The \emph{phase flow of weight $\varpi$} on the ladder is $\alpha^{\varpi}_{t} = \operatorname{Ad}(e^{I_{4}t\varpi K_{f}})$, so $\alpha^{\varpi}_{t}(v) = e^{-I_{4}t\varpi}v$. The \emph{gluing relation at the period $p$} for a state $\omega$ on the ladder and the flow $\alpha^{\varpi}$ is the relation of Premise (R): for $a, b \in \{v, v^{*}\}$, $F_{a,b}(t) = \omega(a\,\alpha^{\varpi}_{t}(b))$ satisfies $F_{a,b}(t + I_{4}p) = \omega(\alpha^{\varpi}_{t}(b)\,a)$. (The stored wording of (R) is on the ladders of the radial atom, with the unit $J = e_{2}e_{3}$; here the ladders are in the continuum mode space and the unit is $I_{4}$. The two are not identified by this result; see the Reading.)
\begin{enumerate}
\item[(i)] \emph{(One mode; proved.)} For every unit vector $f$, the restriction of $\omega_{I}$ to the algebra of the ladder of $f$ is the state with $\omega(v) = 0$ and $\omega(v^{*}v) = n_{f} \in (0, 1)$. It satisfies the gluing relation at the period $\beta$ for the phase flow of weight $\varpi$ if and only if $\varpi = \varpi_{f}$, and it is then the Gibbs state of $\varpi_{f}K_{f}$ at $\beta$. The effective weight lies in the closed convex hull of the support of $\mu_{f}$, and in its interior unless $f$ is an eigenvector of $h$.
\item[(ii)] \emph{(Ladders on windows; proved, an exact restriction.)} Let $(I_{k})$ be pairwise disjoint Borel subsets of $\R$ (the \emph{windows}) and $f_{k}$ unit vectors with $E(I_{k})f_{k} = f_{k}$ (the \emph{window modes}). Then the $a(f_{k})$ satisfy the canonical anticommutation relations and generate a subalgebra $\mathfrak{L} \cong \CAR(\ell^{2})$ of $\CAR(\mathfrak{h})$, and the restriction of $\omega_{I}$ to $\mathfrak{L}$ is the gauge-invariant quasi-free state with the diagonal symbol $\operatorname{diag}(n_{f_{k}})$. It is the I-state at the same $\beta$, hence the unique KMS state at $\beta$, of the phase flow $\alpha_{t}(a(f_{k})) = e^{-I_{4}t\varpi_{k}}a(f_{k})$ with the weights $\varpi_{k} = \varpi_{f_{k}}$, each in the closed convex hull of its window. So the gluing relation of (R) holds on every ladder of $\mathfrak{L}$ at the period $\beta$, the state of $\mathfrak{L}$ is jointly KMS for $\alpha$ and even, and distinct ladders are uncorrelated. Without the window condition two orthogonal modes are in general correlated.
\item[(iii)] \emph{(The flow on a mode; proved, exact bounds.)} For a unit vector $f$ and a real $\varpi$ put $\delta_{f}(\varpi) = \sup\{|x - \varpi| : x \in \operatorname{supp}\mu_{f}\}$; for a window mode and its effective weight, $\delta_{f}(\varpi_{f})$ is at most the diameter of the window. Then for all $t$
\[
\big\|\tau_{t}(a(f)) - \alpha^{\varpi}_{t}(a(f))\big\| \le |t|\,\delta_{f}(\varpi), \qquad \big|\omega_{I}\big(a^{*}(f)\tau_{t}(a(f))\big) - e^{-I_{4}t\varpi}n_{f}\big| \le n_{f}\,|t|\,\delta_{f}(\varpi) .
\]
The period is not approximated: for every unit $f$ the function $F_{f}(t) = \omega_{I}(a^{*}(f)\tau_{t}(a(f))) = \int e^{-I_{4}tx}m(x)\,d\mu_{f}(x)$ of the true flow continues to the strip $0 \le \operatorname{Im} \le \beta$ (in the variable $t + I_{4}s$) and satisfies $F_{f}(t + I_{4}\beta) = \omega_{I}(\tau_{t}(a(f))a^{*}(f))$ exactly, whatever the width of $f$ (Theorem \claimref{hawking.i-state-continuum}). Only the action of the flow on the mode, by a phase, is approximate.
\item[(iv)] \emph{(Effective weight against mean weight; proved.)} Let $f$ have finite mean $\bar x_{f} = \ip{f}{hf}$ and variance $V_{f} = \|(h - \bar x_{f})f\|^{2}$. Then
\[
\big|n_{f} - m(\bar x_{f})\big| \le \frac{\beta^{2}V_{f}}{12\sqrt{3}},
\]
the constant being half of $\sup|m''| = \beta^{2}/(6\sqrt3)$. (a) If $\mu_{f}$ is supported in $[0, \infty)$ then $n_{f} \ge m(\bar x_{f})$ and $0 \le \varpi_{f} \le \bar x_{f}$; if in $(-\infty, 0]$, $\bar x_{f} \le \varpi_{f} \le 0$. (b) If $\mu_{f}$ is symmetric about $\bar x_{f}$, then with $q = e^{\beta\bar x_{f}}$ and $y = e^{\beta(x - \bar x_{f})}$
\[
n_{f} - m(\bar x_{f}) = \int\frac{q\,(q - 1)\,(y - 1)^{2}}{2\,(1 + q)(1 + qy)(y + q)}\,d\mu_{f}(x),
\]
which has the sign of $\bar x_{f}$: again $|\varpi_{f}| \le |\bar x_{f}|$, with equality only if $\bar x_{f} = 0$ or $f$ is an eigenvector. In both cases the mode is occupied as at a weight nearer zero than its mean weight (nearer occupation $\tfrac12$). (c) For measures with support of both signs that are not symmetric there is no direction: with mean weight $\beta^{-1}\ln 2$, the measure with mass $\tfrac14$ at $e^{\beta x} = 128$ and $\tfrac34$ at $\tfrac12$ has $e^{\beta\varpi} = \tfrac{257}{259} < 2$, and the measure with mass $\tfrac14$ at $\tfrac{1}{32}$ and $\tfrac34$ at $8$ has $e^{\beta\varpi} = \tfrac{89}{43} > 2$.
\item[(v)] \emph{(What is not recovered; proved.)} Suppose $h$ has no eigenvectors (as for the boost generator of a half-generator, of Lebesgue spectrum). (a) For no unit $f$ does $\tau_{t}$ act on $a(f)$ by a phase for all $t$, and the effective weight is strictly inside the hull of the support of $\mu_{f}$; in cases (iv)(a) and (iv)(b) with $\bar x_{f} \neq 0$ it differs from the mean weight. (b) The ladder of $f$ with its state satisfies the gluing relation at another period $\beta'$ for the phase flow of weight $(\beta/\beta')\varpi_{f}$, and for no other weight. If the hull of the support of $\mu_{f}$ is $[x_{-}, x_{+}]$ with $0 < x_{-}$, that weight lies in the hull exactly when
\[
\frac{\varpi_{f}}{x_{+}} \le \frac{\beta'}{\beta} \le \frac{\varpi_{f}}{x_{-}},
\]
an interval that contains $1$ and lies in $[x_{-}/x_{+}, x_{+}/x_{-}]$: one window mode fixes the period to within the relative width of its window, and exactly only in the limit of vanishing width. (c) Prescribed weights can be met exactly, by tuning: if $(I_{k})$ are disjoint intervals and $\varpi_{k}$ is a point of $I_{k}$ with $E$ nonzero on both sides of it within $I_{k}$, there are window modes $f_{k}$ with $\varpi_{f_{k}} = \varpi_{k}$, and on their ladders the restriction of $\omega_{I}$ is the Gibbs product state at $\beta$ with exactly these weights. The tuning uses the function $m$, that is the period; it is an existence statement and not a derivation of the period.
\item[(vi)] \emph{(Converse within invariant states; proved.)} Let $\omega$ be a gauge-invariant quasi-free state on $\CAR(\mathfrak{h})$ invariant under $\tau$, and $p > 0$. Suppose that for every bounded interval $I$ and every unit $f$ with $E(I)f = f$ the ladder of $f$ satisfies the gluing relation at the period $p$ for a phase flow whose weight lies in the closed convex hull of $I$. Then $\omega$ is the continuum I-state at $\beta = p$. So within the $\tau$-invariant gauge-invariant quasi-free states the ladder wording on all window modes, with the weight confined to the window, is equivalent to the continuum statement at the same period: nothing is lost in the discretisation, and the confinement of the weight to the window is what carries the content (without it the gluing relation holds on any ladder with $0 < n < 1$, at any period, for one weight). Without invariance the hypothesis does not fix the state: it constrains the symbol only within each window.
\end{enumerate}
\emph{Reading (what is recovered of Premise (R); argued).} Premise \claimref{singularity.r-regularity-fixed-locus} asks that each single-mode marginal satisfy the gluing relation at $p = 2\pi/\kappa$ for a phase flow of weight $\omega_{k}$. Given the continuum I-state at $\beta = 2\pi/\kappa$ on the generators' modes (a hypothesis here), (i) and (ii) deliver that wording, exactly and at exactly that period, on every ladder of window modes, at the mode's effective weight, which is determined by the mode to within its window; (iii) says in what sense the phase flow is the Killing flow there; (v) says that the wording with the Killing flow itself acting by phases holds on no mode, which is the stored statement that the ladder wording is a discretisation (Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iv)), now with the error stated. As a reading, and only as a reading: the results that use (R) through the occupation $n_{k} = (e^{p\omega_{k}} + 1)^{-1}$ of each mode obtain it with $\omega_{k}$ read as the effective weight. This gives nothing for results that take $\omega_{k}$ from Premise (Q): there $n_{k}$ is obtained to within the bound of (iv), or exactly only by the tuning of (v)(c), which uses the period. That the ladders of (R), which belong to the radial atom, are window ladders of the generators' continuum is a reading that this result does not supply; it names no period. The spacing and offset of the weights (the weight clause of Premise (Q)) are not given either: every family of disjoint windows carries the statement, and by (v)(c) every discrete set of weights is met exactly by suitable modes (stored for tuned modes: Theorem \claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}(i)). That stored clause is a second dictionary between ladders and the continuum, complementary to this one: the continuum in the I-state is the direct integral over a twist of arrays in their Gibbs states, and on each spectral fibre the Killing flow is a phase flow exactly, with prescribed weights and no tuning; a fibre is not a subalgebra, while a window ladder is a subalgebra on which the flow is a phase only to within time times width. Transport-absent: nothing here uses the transport, the completion or the conformal spinors; the statement is spectral theory of the Fermi function on a CAR algebra.

## technical
Premise (R) is worded on ladders: one fermionic mode at a time, with the black hole's time flow acting on the mode by a phase, thermal at the period $2\pi/\kappa$. Every route to that temperature from a regularity condition lives instead on the continuum of modes along the horizon's light rays, where the flow has continuous spectrum and no mode is multiplied by a phase. This result states exactly how the two are related, taking the continuum thermal state as given.

Take any normalisable mode. Under the thermal state of the continuum its occupation is the average of the Fermi function over the mode's frequency content, so it equals the Fermi value at one definite frequency inside the range of frequencies the mode contains, its effective weight. With that weight, the single-mode statement of (R) holds exactly, at exactly the same period. On one ladder alone the gluing relation holds at any period for one weight; what carries content is the confinement of that weight to the mode's window. For a family of modes with disjoint frequency ranges (windows) the statement holds jointly: restricted to their ladders, the continuum state is exactly the thermal product state of a phase flow with those weights. What is approximate is only the identification of that phase flow with the true flow on each mode, with error at most the elapsed time multiplied by the window's width; the true flow's own thermal relation holds exactly for every mode with no condition on width.

The effective weight differs from the mode's mean frequency by an amount bounded by an explicit multiple of the variance, and for modes of one-signed or symmetric frequency content it is always nearer zero: a spread mode looks slightly hotter than a sharp one. Conversely a mode's occupation is compatible with other periods as long as the rescaled weight stays inside the mode's window, so one mode determines the period only to within its relative width.

The result derives no temperature and uses no premise of the series beyond the stored theorem on the continuum thermal state. Reading the ladders of (R) as window ladders of the horizon's continuum is a separate step, not in the store.

## lay
The series' assumption about the black hole's temperature is stated for separate "modes", each ticking at one frequency. The derivations of the temperature work on a continuum where no mode has a single frequency. This result connects them: any real mode, which contains a small band of frequencies, is occupied exactly as a single-frequency mode at that temperature would be, for a frequency inside its band. Taken alone, one mode's occupation could be matched to any temperature by choosing the frequency freely; what carries content is that the frequency lies inside the mode's own band. The narrower the band, the more precisely that frequency is known, and the longer the mode keeps ticking like a single-frequency one. Nothing about the temperature itself is derived here; it is taken from the continuum.

## one-liner
Given the continuum I-state at a period, the single-mode wording of (R) holds on every mode at that period at the weight defined by the mode's occupation; the content is that this weight lies inside the mode's spectral window, that disjoint windows give the Gibbs product state, and that the phase flow is within time times width of the true flow.
