---
id: synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states
kind: claim
version: 1
title: 'Stationary states regular at the edge: the null vacuum among all states'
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
  role: direction (the request that the most built-upon premises be turned into theorems by any sound route, standard physics included, and the question of what in Premise (Q) is then a theorem)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.stationary-generator-states-and-the-edge-scaling@2
  - synthesis.local-normality-at-the-edge-gives-the-null-ground-state@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_two_point_function_of_a_fock_state_fixes_the_state
- kind: check
  ref: check.py::check_graded_commutant_of_all_modes_is_the_scalars
- kind: check
  ref: check.py::check_thermal_two_point_function_does_not_give_quasi_freeness_on_the_half
- kind: check
  ref: check.py::check_mixture_across_the_edge_is_stationary_and_not_quasi_free
- kind: check
  ref: check.py::check_homogeneous_remainder_has_the_same_weight_on_every_dyadic_square
lineage:
  motivated_by:
  - synthesis.premise-boundary-state-regular-at-the-edge
  - singularity.q-joint-quasi-freeness-s-wave
  - singularity.p-univalence
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed for the request of 4 December 2026 that the most built-upon premises be turned into theorems by
    any sound route. The target is the quasi-free clause of Premise (Q) and the class clause (H1) of Premise
    (H_E). What was stored: within gauge-invariant quasi-free states, boost stationarity and a local condition
    at the edge single out the null vacuum (the stored edge theorems, all of which assume the class). What is
    added: the class is not needed. Among all states of the generator algebra, stationarity and the
    two-point form of the edge condition, or stationarity and normality to the null vacuum on one interval
    containing the edge, give the null vacuum, so gauge invariance, quasi-freeness and evenness are
    conclusions. On the exterior half alone the two-point condition does not give quasi-freeness (an explicit
    stationary state with exactly the thermal two-point function that is not quasi-free), and normality
    near the edge does. Kill conditions registered before computing: that quasi-freeness fail on some
    family of ladders under the hypotheses (did not fire); that the result be only clause (H1) restated
    (did not fire: no clause on the class is assumed; the cost is stated in the Reading: the edge
    condition is as strong as before, and form (d) of (H3), the Hadamard form, is not covered because
    the stored restriction theorem behind it assumes the class). Decisions for the maintainer: (1) clause
    (H1) of Premise (H_E) follows from (H2) and (H3) in forms (a), (c) and in the normality form, and cannot
    simply be deleted: form (d) of (H3), the Hadamard form, which is the form the route for holes formed by
    collapse uses, is not covered, and there quasi-freeness still comes from the hypothesis on the bulk
    state, not from this result. The recommended change is that (H1) become a hypothesis of form (d) only
    and a stated consequence in the other forms. An untested lead for form (d), from the literature and
    cited from memory: truncated n-point functions of a state with Hadamard two-point function are smooth
    for n above 2, and smooth truncated functions scale to zero under the weight one half dilation; (2) whether to import as Facts, with provenance, the two classical results proved
    inline here: uniqueness of a Fock state given its two-point function, and irreducibility of the Fock
    representation (both in Bratteli and Robinson, volume 2, section 5.2, cited from memory); (3) Premise
    (P) on the generators' modes then follows from (H0), (H2), (H3) and is not an independent input there;
    the home of the derivation of (P) is the result filed alongside
    (synthesis.univalence-of-killing-stationary-states-of-the-generator-modes), which obtains evenness from
    (H0) and (H2) alone, for every state, and so survives any change to (H3); this result gives the whole
    state and needs the edge condition, and the state of (iv)(a) is stationary and even and not quasi-free,
    so evenness is the weaker conclusion. Neither result pins the other. No new postulate or imported
    entity is created and no assumes edge is added. Transport-absent.
---

## formal
Units $\hbar = c = 1$; numbers are read in $\mathrm{span}\{1, I_{4}\}$. Take the carrier of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge}: $\mathfrak{A} = \CAR(\mathfrak{h})$, $\mathfrak{h} = L^{2}(\R, du)\otimes K$, the continuum mode space (Definition \claimref{obj.hawking.continuum-mode-space}) of the generators of a horizon with an edge at $u = 0$; the boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$, $\kappa > 0$; the null vacuum $\omega_{0}$, the gauge-invariant quasi-free state with symbol the projection $S = \chi_{(-\infty,0)}(P)\otimes\id_{K}$ and kernel $W_{0}(u, v) = \tfrac{I_{4}}{2\pi}(u - v + I_{4}0)^{-1}\otimes\id_{K}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(ii)), invariant under $\beta_{t}$ (Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}(i), (ii)). For an interval $J$ write $\mathfrak{A}(J) = \CAR(L^{2}(J)\otimes K)$, and $\mathfrak{A}_{+} = \mathfrak{A}((0, \infty))$ for the algebra of the exterior half. Let $(\pi_{0}, \mathcal{H}_{0}, \Omega)$ be the representation of $\mathfrak{A}$ given by $\omega_{0}$. In this statement a \emph{state} is any positive normalised linear functional: it is not assumed quasi-free, gauge-invariant or even. For a state $\omega$ on $\mathfrak{A}$ put $W_{\omega}(u, v) = \omega(\psi^{*}(v)\psi(u))$ and $R_{\omega} = W_{\omega} - W_{0}$. A state $\omega$ on an algebra containing $\mathfrak{A}(J)$ is \emph{normal to $\omega_{0}$ on $J$} if there is a density matrix $\varrho$ on $\mathcal{H}_{0}$ with $\omega(A) = \operatorname{Tr}(\varrho\,\pi_{0}(A))$ for all $A \in \mathfrak{A}(J)$; this holds in particular if the restrictions of $\omega$ and $\omega_{0}$ to $\mathfrak{A}(J)$ are quasi-equivalent, the local normality of Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}.
\begin{enumerate}
\item[(i)] \emph{(Whole generator, the two-point form; proved.)} Let $\omega$ be a state on $\mathfrak{A}$ with $\omega\circ\beta_{t} = \omega$ for all $t$, and suppose that on a neighbourhood of the edge the remainder $R_{\omega}$ is, in each $K$-component, a square-integrable kernel or a bounded function (forms (a) and (c) of clause (H3) of the premise, read for the two-point function of an arbitrary state). Then $\omega = \omega_{0}$. In particular $\omega$ is gauge-invariant, quasi-free, even and pure.
\item[(ii)] \emph{(The algebra at the edge; proved.)} $\bigcap_{\delta > 0}\pi_{0}(\mathfrak{A}((-\delta, \delta)))'' = \bigcap_{\delta > 0}\pi_{0}(\mathfrak{A}((0, \delta)))'' = \mathrm{span}\{1, I_{4}\}\cdot 1$.
\item[(iii)] \emph{(The normality form, on the whole generator and on the exterior half; proved.)} (a) Let $\omega$ be a state on $\mathfrak{A}$ with $\omega\circ\beta_{t} = \omega$ for all $t$ that is normal to $\omega_{0}$ on $(-\epsilon, \epsilon)$ for some $\epsilon > 0$. Then $\omega = \omega_{0}$. (b) Let $\omega$ be a state on $\mathfrak{A}_{+}$ with $\omega\circ\beta_{t} = \omega$ for all $t$ that is normal to $\omega_{0}$ on $(0, \epsilon)$ for some $\epsilon > 0$. Then $\omega$ is the restriction of $\omega_{0}$ to $\mathfrak{A}_{+}$, the continuum I-state at $\beta = 2\pi/\kappa$ for the boost (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)): gauge-invariant, quasi-free, even, and jointly KMS at that period. No kernel condition and no condition on the class enters; the period is not in the hypotheses.
\item[(iv)] \emph{(What cannot be dropped; proved.)} (a) \emph{On the exterior half the two-point form does not give quasi-freeness.} With $h$ the one-particle boost generator on the half and $m = (1 + e^{2\pi h/\kappa})^{-1}$ the symbol of the I-state, let $\omega_{\pm}$ be the gauge-invariant quasi-free states on $\mathfrak{A}_{+}$ with symbols $m \pm m(1 - m)$. The state $\omega_{\mathrm{mix}} = \tfrac12(\omega_{+} + \omega_{-})$ is invariant under the boost, gauge-invariant and even, has exactly the two-point function of the I-state (so its remainder against $W_{0}$ vanishes on the half), and is not quasi-free: for orthonormal $f, g$ with $E(I)f = f$, $E(I')g = g$ on disjoint spectral sets of $h$, its truncated four-point function is
\[
\omega_{\mathrm{mix}}\bigl(a^{*}(f)a(f)\,a^{*}(g)a(g)\bigr) - n_{f}n_{g} = d_{f}\,d_{g}, \qquad d_{f} = \ip{f}{m(1 - m)f} > 0 ,
\]
with $n_{f} = \ip{f}{mf}$. By (iii)(b) it is not normal to $\omega_{0}$ on any $(0, \epsilon)$, and by (i) it is not the restriction of a stationary state of the whole generator whose remainder is square integrable or bounded at the edge. So on the half-generator algebra the equivalences of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(iv)(a) need the class, or the normality form. (b) \emph{Without the edge condition.} For $0 < \lambda < 1$ the mixture $\lambda\omega_{0} + (1 - \lambda)\omega_{1}^{\times}$ with the product $\omega_{1}^{\times}$ of the two half I-states (Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}(iii)) is stationary, gauge-invariant and even, has the thermal state at $2\pi/\kappa$ on each half, and is not quasi-free: for $f$ supported in $u > 0$ and $g$ in $u < 0$ its truncated four-point function is $-\lambda(1 - \lambda)\,|W_{0}(f, g)|^{2}$, with $W_{0}(f, g) = \omega_{0}(a^{*}(f)a(g))$. It fails every form of the edge condition used here. (c) \emph{Without stationarity.} Every vector state of $\pi_{0}$ is normal to $\omega_{0}$ on every interval; $\Omega$ is the only one that is stationary, and for a unit $f$ in the range of $1 - S$ the vector $2^{-1/2}(\Omega + \pi_{0}(a^{*}(f))\Omega)$ gives a state that is neither even nor quasi-free.
\item[(v)] \emph{(Clause (H1) of the premise; proved, a corollary.)} In Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge}, with clause (H3) in form (a), in form (c), or as normality to $\omega_{0}$ on an interval containing the edge, clause (H1) (the state is gauge-invariant and quasi-free) follows from (H2) and (H3). Form (b) and form (d) are not covered: form (d) rests on a stored restriction theorem that assumes the class.
\end{enumerate}
\emph{Reading (argued).} The stored edge theorems characterise the null vacuum within stationary gauge-invariant quasi-free states. Here the class is a conclusion: a boost-stationary state of the generators' modes that is regular at the edge, in the two-point form or in the normality form, is the null vacuum, and the state of the exterior modes is then gauge-invariant, quasi-free and even. So the quasi-free clause of Premise \claimref{singularity.q-joint-quasi-freeness-s-wave} on ladders of window modes, and Premise \claimref{singularity.p-univalence} on the generators' modes, are not inputs beside (H0), (H2) and (H3) (evenness alone follows already from (H0) and (H2), for every state, by Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}, which is the derivation of (P) with the fewest hypotheses): with the window reading (\claimref{synthesis.premise-window-reading-of-the-atom-ladders}) and disjoint windows, the joint state is the quasi-free Gibbs product (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(ii)). What this does not change: the edge condition is as strong as it was (on the exterior it singles out one state, as the thermal statement does); stationarity is an invariance that a hole formed by collapse has only in a late-time limit; and by (iv)(a) a derivation that reaches only the exterior two-point function of the late-time state, without the class or normality near the edge, does not give quasi-freeness. Mechanism of (iii): the boost contracts every interval about the edge into the edge, where the algebra is trivial by (ii), so a state that is normal near the edge and invariant sees only the vacuum expectation. This is the standard argument that a dilation-invariant locally normal state is the vacuum (scaling limits in the sense of Haag, Narnhofer and Stein, Fact \claimref{synthesis.imported-haag-local-normality}(b), cited there; the argument is given in full in the proof and uses no imported result). Transport-absent: nothing here uses the transport, the completion or the conformal spinors.

## technical
The stored theorems that derive the horizon's thermal state from stationarity and regularity at the edge all assume that the state is gauge-invariant and quasi-free. This result removes that assumption. For an arbitrary state of the generators' mode algebra: if it is invariant under the boost and its two-point function differs from the null vacuum's by a kernel that is square integrable or bounded near the edge, the difference is homogeneous of degree minus one and so vanishes, and a state with the two-point function of a Fock state is that Fock state, because the two-point function already says which operators annihilate it (both steps are classical). So the state is the null vacuum, and it is quasi-free, gauge-invariant and even as a consequence.

A second form needs no kernel. If the state is invariant under the boost and is given by a density matrix of the vacuum representation on the algebra of one interval containing the edge, then it is the null vacuum: the boost contracts the interval into the edge, the intersection of the interval algebras at the edge contains only scalars (anything in it commutes or anticommutes with every mode supported away from the edge, and those modes act irreducibly), so the contracted observable tends weakly to its vacuum expectation. The same argument works on the exterior half alone, where it gives the thermal state at $2\pi/\kappa$ with quasi-freeness and evenness as conclusions.

The hypotheses are needed. On the exterior half alone, the mixture of the two quasi-free states with symbols $m \pm m(1 - m)$ is stationary, even and gauge-invariant and has exactly the thermal two-point function, yet it is correlated between modes: the two-point function does not fix the state there. Without the edge condition, mixtures of the null vacuum with the product of the two half-thermal states are stationary and not quasi-free. Without stationarity, every vector of the vacuum representation is normal. The cost is unchanged: regularity at the edge is as strong an input as before; only the clause on the class is saved.

## lay
Earlier results showed that a steady state of the horizon's modes which is smooth at the horizon's edge must be one particular state, the one that looks thermal from outside at the Hawking temperature. They assumed in advance that the state was of the simplest kind, with no correlations beyond those between pairs. This result shows that assumption is not needed: steadiness and smoothness at the edge already force that one state, and the simple structure comes out as a conclusion. The reason is that the flow which keeps the state steady squeezes any region around the edge down into the edge itself, where nothing but plain numbers survives. The smoothness condition is still an assumption, and it is as strong as before.

## one-liner
Among all states of the generators' modes, boost stationarity with the two-point edge condition, or with normality to the null vacuum near the edge, gives the null vacuum, so gauge invariance, quasi-freeness and evenness are conclusions; on the exterior half alone the thermal two-point function does not give quasi-freeness and normality near the edge does.
