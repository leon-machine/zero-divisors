---
id: synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
kind: claim
version: 1
title: 'The split of (Q) under the edge premise and the window reading'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, car-algebra, modular-theory, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that the most built-upon premises be turned into theorems by any sound route, the question of what in Premise (Q) is a theorem and what a choice, and the kill condition that the weights are a choice of window family)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@1
  - synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1
  - synthesis.null-vacuum-on-a-horizon-generator@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_joint_state_on_window_ladders_is_the_quasi_free_product
- kind: check
  ref: check.py::check_relaxation_rates_of_the_exterior_kernel_are_the_half_integers
- kind: check
  ref: check.py::check_offset_of_the_rates_is_the_boost_weight
- kind: check
  ref: check.py::check_rates_read_as_real_weights_give_the_filled_sea_and_not_the_gibbs_state
- kind: check
  ref: check.py::check_tuned_two_band_modes_meet_any_weight_inside_a_window
lineage:
  motivated_by:
  - singularity.q-joint-quasi-freeness-s-wave
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.premise-window-reading-of-the-atom-ladders
  - synthesis.q-splits-maximum-entropy-affine-weights
  - synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages
  - synthesis.half-integer-weight-array-carries-half-ln2
extraction:
  open_problem: op.residue-killing-weights
  note: >-
    Filed for the request of 4 December 2026, on Premise (Q) (singularity.q-joint-quasi-freeness-s-wave,
    version 3), after Premise (R) became a theorem given Premise (H_E) and the window reading. Kill
    condition registered before computing: the weights kappa(k + 1/2) are a choice of window family and
    not a consequence. It fired, and the result says which choice. What was already stored and is not
    claimed: that window ladders of the continuum I-state carry the Gibbs product state at effective weights
    and that prescribed weights are met by tuned modes (the window theorem, clauses (ii) and (v)(c)); that
    the array of (Q) is the fibre at twist one half and window length one of the continuum under the
    one-window flow, selected by hand (the twist-integral theorem, clause (i)); that the two free data of
    the weight clause are the offset class (the flow at the recurrence time the identity or the parity
    automorphism) and the slope, set by (Q) to the value at which the recurrence time equals the KMS period
    (the stored split of (Q), clause (iv)); clause (iv) here restates that datum in Killing time and
    adds the identity; that the weights are the
    fermionic Matsubara frequencies (a remark in the half-integer result). What is added: (1) one statement
    of what of (Q) is a theorem given (H_E) and the window reading (everything except the values of the
    weights), with the independence of the weight clause at the level of those hypotheses and an explicit
    tuning formula; (2) the sense in which the offset one half follows from the boost weight one half: the
    numbers kappa(k + 1/2), each once, are the relaxation rates of the exterior two-point function in
    Killing time, fixed by (H_E) with no choice, and for boost weight s the offset is s; (3) that an
    identification of the array's real-time function with the exterior function at imaginary Killing
    separation for all times forces the array's filled sea, with occupations 0 and 1, not the Gibbs state;
    version 3 of (Q) identifies only the value at one period (the sign -1), which is compatible with the
    Gibbs state and which it already records as a decision, so its reading cannot be strengthened from one
    period to all times, and within it the weight clause remains a choice; (4) the exact datum the weight clause adds: the array's function is the sum of
    the exterior state's function over real Killing-time translates by a length L with a phase, and (Q)
    version 3 is L = 2 pi/kappa with the phase -1. Decisions for the maintainer: (a) decided on 4 December 2026: (Q) is restated, its state
    clause marked derived from this result and its premise content only the weight clause (the phase flow
    at Killing time 2 pi/kappa acts as the grading); the Reading is written consistently with that;
    (b) optionally add to (Q) a pointer that the one-period identification cannot be extended to all times
    (clause (iii)); (c) the classical facts used with proofs or as textbook
    statements here (Poisson summation for a function analytic in a strip, the integral of e^{-xz}/(1 +
    e^{-bx}), uniqueness of the Laplace transform) are cited from memory and could be imported as Facts.
    No new postulate or imported entity is created and no assumes edge is added. Transport-absent in the
    argument (the pinned window theorem brings the four foundation postulates into the past cone; none is
    used).
---

## formal
Units $\hbar = c = 1$; numbers are read in $\mathrm{span}\{1, I_{4}\}$. \emph{Hypotheses, named.} (1) Premise (H$_{E}$), \claimref{synthesis.premise-boundary-state-regular-at-the-edge}: the state of the boundary modes is the restriction to the exterior half $u > 0$ of a state $\omega$ on $\CAR(L^{2}(\R, du)\otimes K)$ (Definition \claimref{obj.hawking.continuum-mode-space}) satisfying (H0) to (H3) there; by Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(i), (ii), $\omega$ is the null vacuum $\omega_{0}$ and the exterior state is the continuum I-state at $\beta = 2\pi/\kappa$ for the boost, with one-particle generator $h$ and symbol $m(h)$, $m(x) = (1 + e^{\beta x})^{-1}$. (2) The window reading, \claimref{synthesis.premise-window-reading-of-the-atom-ladders}, clauses (W1) to (W4). Premise (Q) (\claimref{singularity.q-joint-quasi-freeness-s-wave}, version 3) has a state clause (the joint state of the array is the gauge-invariant quasi-free state with diagonal symbol $n_{k} = (e^{\beta\omega_{k}} + 1)^{-1}$, jointly KMS at $\beta$) and a weight clause ($\omega_{k} = \kappa(k + \tfrac12)$, $k \in \Z$).

\emph{Notation.} On the exterior half put $\chi(s) = \kappa^{1/2}e^{\kappa s/2}\psi(e^{\kappa s})$, $s \in \R$ the Killing time along the generator: $\{\chi(s), \chi^{*}(s')\} = \delta(s - s')$ and $\beta_{t}(\chi(s)) = \chi(s + t)$. Let
\[
g(\sigma) = \frac{\kappa}{2\pi}\,\frac{1}{2\sinh(\kappa\sigma/2)} ,
\]
a meromorphic function of $\sigma \in \mathrm{span}\{1, I_{4}\}$. For $\delta \in [0, 1)$ and $r > 0$ let $\mathcal{A}(\delta, r)$ be the array with weights $\omega_{k} = \tfrac{\kappa}{r}(k + \delta)$, $k \in \Z$, and $L = r\beta$ (the arrays of Theorem \claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}); for a gauge-invariant state $\nu$ of an array with diagonal symbol $n_{k} = \nu(c_{k}^{*}c_{k})$ put $C_{\nu}(z) = \sum_{k \in \Z}(1 - n_{k})\,e^{-\omega_{k}z}$ where the series converges absolutely; for real $t$ and the phase flow $c_{k} \mapsto e^{-I_{4}t\omega_{k}}c_{k}$, $C_{\nu}(a + I_{4}t)$ is the sum over $k$ of $\nu(c_{k}(t)c_{k}^{*})$ damped by $e^{-\omega_{k}a}$.
\begin{enumerate}
\item[(i)] \emph{(The state clause; proved, an assembly of stored clauses.)} Given (H$_{E}$) and (W1) to (W3): for every orthonormal family $(f_{k})$ of exterior modes the state of the algebra of the ladders $\{a(f_{k}), a^{*}(f_{k})\}$ is gauge-invariant, quasi-free and even, with symbol $N_{kl} = \ip{f_{l}}{m(h)f_{k}}$, so every correlation function factorises by Wick's rule. If the $f_{k}$ are window modes of pairwise disjoint windows, $N$ is diagonal, the state is the product of its marginals, each marginal satisfies the relation of Premise (R) at $p = 2\pi/\kappa$, and with the weights of (W4) the joint state is the unique KMS state at $\beta = 2\pi/\kappa$ of the ladders' phase flow (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(ii)). So the state clause of (Q), with $\omega_{k}$ the weights of (W4), is a theorem given the two hypotheses. Quasi-freeness is inherited from clause (H1) of (H$_{E}$), or from (H0), (H2) and (H3) in forms (a), (c) by Theorem \claimref{synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states} ((H1) itself follows from (H2) and (H3) in forms (a), (c) and in the normality form, by that result; not for form (d)); the product form and the diagonal symbol are derived, from stationarity and the disjointness of the windows.
\item[(ii)] \emph{(The numbers $\kappa(k + \tfrac12)$ are the relaxation rates of the exterior state; proved.)} $\omega_{0}(\chi^{*}(s')\chi(s)) = I_{4}\,g(s - s' + I_{4}0)$ and $\omega_{0}(\chi(s)\chi^{*}(s')) = -I_{4}\,g(s - s' - I_{4}0)$. For $\operatorname{Re}\sigma > 0$
\[
g(\sigma) = \frac{\kappa}{2\pi}\sum_{k \ge 0}e^{-\kappa(k + \frac12)\sigma}, \qquad g(-\sigma) = -g(\sigma), \qquad g\bigl(\sigma + \tfrac{2\pi}{\kappa}I_{4}\bigr) = -g(\sigma) ,
\]
and the measure $\sum_{k \ge 0}\delta_{\kappa(k + 1/2)}$ is the only locally finite measure on $[0, \infty)$ whose Laplace transform is $\tfrac{2\pi}{\kappa}g$ on a half-line. On the circle $\sigma = a + I_{4}\theta/\kappa$, $a > 0$, the function has the Fourier modes $e^{-I_{4}(k + \frac12)\theta}$, $k \ge 0$, and no others. For a kernel of boost weight $s > 0$, $(u - v)^{-2s}$ with the weight $s$ per leg, the same computation gives $\kappa^{2s}(2\sinh(\kappa\sigma/2))^{-2s} = \kappa^{2s}\sum_{k \ge 0}\binom{k + 2s - 1}{k}e^{-\kappa(k + s)\sigma}$ and the multiplier $e^{-2\pi I_{4}s}$ under $\sigma \mapsto \sigma + \tfrac{2\pi}{\kappa}I_{4}$: the offset of the rates is the boost weight, and at $s = \tfrac12$, the weight at which the boost preserves the anticommutator (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(i)), every rate occurs once. So the set $\{\kappa(k + \tfrac12)\}$, its offset and its multiplicities are fixed by (H$_{E}$) with no choice: as the rates at which the exterior correlation decays in real Killing time, equivalently as its frequencies around the period $2\pi/\kappa$ of imaginary Killing time.
\item[(iii)] \emph{(Read as real weights, the rates give the filled sea; proved.)} On the array $\mathcal{A}(\tfrac12, 1)$, whose weights are those of (Q), a gauge-invariant state $\nu$ with diagonal symbol satisfies $C_{\nu}(z) = \tfrac{2\pi}{\kappa}g(z)$ for all $\operatorname{Re}z > 0$ if and only if $n_{k} = 1$ for $k < 0$ and $n_{k} = 0$ for $k \ge 0$: the filled sea, the ground state of the array's flow, with every occupation $0$ or $1$. For the Gibbs state at $\beta$ the series $C_{\nu}$ converges only for $0 < \operatorname{Re}z < \beta$ and is the function of (iv), which is not $\tfrac{2\pi}{\kappa}g$. So an identification of the array's real-time function with the exterior function at imaginary Killing separation for all times forces the filled sea. (Q) version 3 identifies only the value at one period (the sign $-1$), which is compatible with the Gibbs state and which version 3 already records as a decision. So the version 3 reading cannot be strengthened from one period to all times; within it the weight clause remains a choice.
\item[(iv)] \emph{(What the weight clause adds; proved given the classical Poisson summation formula and Euler's integral, cited from memory, not stored.)} For the Gibbs state at $\beta = 2\pi/\kappa$ of $\mathcal{A}(\delta, r)$ and $0 < \operatorname{Re}z < \beta$,
\[
\sum_{k \in \Z}\frac{e^{-\omega_{k}z}}{1 + e^{-\beta\omega_{k}}} \;=\; I_{4}\,L\sum_{m \in \Z}e^{2\pi I_{4}m\delta}\,g\bigl(I_{4}z - mL\bigr), \qquad L = r\beta ,
\]
the term $m = 0$ being the exterior state's own function $\int_{\R}e^{-xz}(1 + e^{-\beta x})^{-1}dx = 2\pi I_{4}\,g(I_{4}z)$ times $L/2\pi$. So the array's function is the sum of the exterior state's function over its translates by the real Killing time $mL$, with the phase $e^{2\pi I_{4}m\delta}$; the function of (H$_{E}$)'s state has no such recurrence, $|g(s + I_{4}a)| \to 0$ as $|s| \to \infty$. The weight clause of (Q) version 3 is the pair $(L, e^{2\pi I_{4}\delta}) = (2\pi/\kappa, -1)$, and version 2 is $(2\pi/\kappa, +1)$ (the two free data of the stored split of (Q), Theorem \claimref{synthesis.q-splits-maximum-entropy-affine-weights}(iv), in Killing-time form; the identity is new here, the datum is not).
\item[(v)] \emph{(Independence of the weight clause; proved, an assembly of stored clauses with an explicit two-band formula.)} Let $(I_{k})$ be pairwise disjoint bounded intervals and $\varpi_{k}$ a point of the interior of $I_{k}$. Given (H$_{E}$), there are window modes $f_{k}$ of the windows $I_{k}$ for which (W1) to (W4) hold with $\omega_{k} = \varpi_{k}$ exactly, and then the state clause of (Q), Premise (P) on the ladders and the relation of Premise (R) on each ladder all hold (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(ii), (v)(c)). In the two-band form: with $y = e^{\beta x}$, a mode with spectral weight $p$ at $y = Ta$ and $1 - p$ at $y = Tb$, $0 < a < e < b$, $T > 0$, has the occupation of the sharp weight $y = Te$ exactly when
\[
p = \frac{(b - e)(1 + Ta)}{(b - a)(1 + Te)} \in (0, 1) .
\]
In particular on the windows $[\kappa k, \kappa(k + 1))$ there are families with $\omega_{k} = \kappa(k + \delta)$ for every $\delta \in (0, 1)$, among them $\delta = \tfrac12$, and on windows of another length families with any other spacing. So the weight clause of (Q) is independent of (H$_{E}$), the window reading, (P), (R) and the state clause together: the hypotheses hold for every one of these families and the weight clause for one of them. The tuning uses $T = e^{\beta\kappa k}$, that is the period. Independence is relative to the hypotheses listed. With the stored requirements that the currents be normal modes of the flow and that the particle-hole map commute with it (the split of (Q), clauses (ii), (iv)) the freedom is the offset class in $\{0, \tfrac12\}$ and the slope.
\end{enumerate}
\emph{Reading (argued).} Given (H$_{E}$) and the window reading, Premise (Q) is the conjunction of a theorem, (i), and one choice. The choice is not the set of numbers $\kappa(k + \tfrac12)$, which (H$_{E}$) fixes by (ii) with the offset equal to the boost weight; it is the decision to carry them as real Killing weights of a thermally occupied array. By (iv) that decision is the pair (recurrence length of real Killing time, sign at one recurrence) $= (2\pi/\kappa, -1)$, which the exterior state does not have; by (v) it is, in the window reading, a choice of the family of window modes among families that satisfy every other hypothesis; and by (iii) the identification of the array's real time with the continuum's imaginary Killing time, taken for all times, gives the sea and not the thermal occupations, so this reading cannot be carried beyond the one-period sign that (Q) version 3 records as a decision. The stored statements that the array is a fibre of the continuum selected by hand, at the fixed point of the exchange of the two periods (Theorems \claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}(i), \claimref{synthesis.half-integer-weight-array-carries-half-ln2}), say the same in the frequency domain; (iv) is its form in Killing time. \emph{The remaining premise.} With (Q) restated so that its state clause is derived from (i) and its premise content is the weight clause alone, that content is: the phase flow of the s-wave array at Killing time $2\pi/\kappa$ acts as the grading. This holds exactly when every weight lies in $\kappa(\Z + \tfrac12)$, in every state of the array, and it is the datum $(L, \text{sign}) = (2\pi/\kappa, -1)$ of (iv); that the weights are evenly spaced, each once, is the affine law of the stored split of (Q) (its clauses (ii), (iv)), which the grading condition alone does not give. In the window reading it selects, among the families of (v), those whose effective weights are $\kappa(k + \tfrac12)$. On the continuum no real Killing time implements the grading, and the group generated by the flow at one period and the grading is available only given this clause (Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}, where the same datum appears from the side of (P)). This is a change of kind for the weight clause, not of strength. Results that use (Q) only through the state clause at whatever weights the modes have (the product form, evenness, the relation of (R) per mode) hold given (H$_{E}$) and the window reading alone; results that use the values $\kappa(k + \tfrac12)$ (the entropy $\tfrac12\ln 2$ of one array, the count of two arrays per registered mode) rest on the choice. By Theorem \claimref{synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states} clause (H1) of (H$_{E}$) is itself a consequence of (H2) and (H3) in the two-point and normality forms, so the quasi-freeness inherited in (i) is then not a hypothesis either. \emph{Two further remarks (argued).} For a hole formed by collapse, the dilation that scales modes into the crossing commutes with the one-particle Killing generator, so it maps each spectral window to itself and keeps effective weights; (i) to (v) then hold for window families read in the limit of modes scaled into the crossing (Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}, with a tail term for window modes, which are not compactly supported), and at a fixed distance the occupation of a window mode is not the Fermi value. And no datum of the wall at the exceptional set fixes the weights in units of $\kappa$: the radical, induced form and residue there are those of the Schwarzschild field for every cosmological constant (Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}), while the surface gravity changes with it, so the weights reach the atom's ladders only through the window reading and the weight clause. Transport-absent in the argument: thermal field theory of a free chiral Fermi field on a half-line; nothing of the transport, the completion or the conformal spinors is used (the pinned window theorem brings the four foundation postulates into the past cone; none is used).

## technical
After Premise (R) was derived from the edge premise (H$_{E}$) and the window reading, this result settles what remains of Premise (Q). Its state clause is a theorem given those two hypotheses: the exterior state is the restriction of the null vacuum, a quasi-free state, so its restriction to any family of ladders is quasi-free, and on ladders of disjoint spectral windows it is the uncorrelated Gibbs product at the Hawking temperature, each mode at its effective weight.

The weight clause is not a theorem, and the result says exactly what it adds. The numbers $\kappa(k + \tfrac12)$ themselves are fixed by the state: the exterior two-point function in Killing time is $1/(2\sinh(\kappa\sigma/2))$, the sum over $k \ge 0$ of $e^{-\kappa(k + 1/2)\sigma}$, so they are its relaxation rates, each occurring once, and for a field of boost weight $s$ the offset would be $s$. But they are rates of decay in real Killing time, or frequencies in imaginary time. If the array's real-time function is identified with the exterior function at imaginary Killing separation for all times, the array's state is forced to be its filled sea at zero temperature, not the thermal state; version 3 of (Q) identifies only the sign at one period, which is compatible with the thermal state and is recorded there as a decision, so that reading cannot be extended to all times. The thermal array of (Q) is something else: its function is the exterior state's function summed over translates in real Killing time by one thermal period with alternating signs, a recurrence that the exterior state does not have. In the window reading the same choice appears as the choice of window modes: tuned families exist with any weights inside any disjoint windows, all satisfying (H$_{E}$), (P), (R) and the state clause, and the family with weights $\kappa(k + \tfrac12)$ is one of them. So the registered kill condition fired: the weights are a choice, the pair (recurrence length, sign) $= (2\pi/\kappa, -1)$, which is the stored pair of free data (offset class and slope) in Killing-time form, and as a premise reads: the array's phase flow at Killing time $2\pi/\kappa$ acts as the grading.

## lay
One of the series' assumptions says two things about the horizon's modes: that they are uncorrelated and thermal, and that their energies are equally spaced, half a step away from zero. After the previous work the first part no longer needs to be assumed: it follows from the horizon's state being steady and smooth at its edge. The second part still has to be assumed, and this result pins down what is being assumed. The half-step numbers themselves do come out of the smooth state, but as rates at which correlations die away, not as energies of vibration. Treating them as energies of a thermal set of modes amounts to making time along the horizon repeat after one thermal period with a change of sign, which the smooth state does not do.

## one-liner
Given the edge premise and the window reading, the state clause of (Q) is a theorem and the weight clause is independent: the numbers $\kappa(k + \tfrac12)$ are the relaxation rates of the exterior state, with offset the boost weight, and carrying them as real weights of a thermal array is the choice of a recurrence $2\pi/\kappa$ of real Killing time with sign $-1$.
