---
id: synthesis.univalence-of-killing-stationary-states-of-the-generator-modes
kind: claim
version: 1
title: 'Univalence of Killing-stationary states of the generator modes, and its scope'
status: proved
region: synthesis
subject: descent
tags: [univalence, grading-and-parity, superselection, car-algebra]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question, the admissible inputs and the kill condition)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.hawking.continuum-mode-space
- obj.singularity.grading-parity-automorphism
derivations:
- name: main
  uses:
  - synthesis.univalence-from-even-stationary-dynamics@5
  - synthesis.univalence-even-extension-split@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_boost_has_weight_one_half_on_values_and_separates_supports
- kind: check
  ref: check.py::check_mean_of_separated_translates_of_an_odd_element
- kind: check
  ref: check.py::check_bound_is_attained_by_a_shift_invariant_state_that_is_not_even
- kind: check
  ref: check.py::check_rotation_by_two_pi_is_minus_one_from_one_side_and_the_identity_from_two
- kind: check
  ref: check.py::check_commuting_elements_on_disjoint_modes_have_an_even_member
lineage:
  motivated_by:
  - singularity.p-univalence
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.premise-window-reading-of-the-atom-ladders
extraction:
  note: >-
    Target: Premise (P), singularity.p-univalence, which has no open-problem record of its own (the two
    earlier results on it carry the label pr.p-univalence). Question asked: can (P) be derived from standard
    inputs that name no temperature (the rotation by 2 pi, locality, cluster decomposition), and what is its
    exact scope. Route taken: on the continuum of the horizon's generators the Killing flow is a dilation of
    the affine parameter, so it carries every local element off its own support in a finite time, and odd
    elements with disjoint supports anticommute. That is the graded form of asymptotic abelianness, and with
    it the classical argument that invariant states of such a system are even goes through with an explicit
    rate and for every state in the time mean. Kill conditions registered before computing: (S1) (P) is
    needed for a state class with no dispersive or locality structure (a finite system): FIRED IN PART, and
    made exact in clause (v): on a finite chain the shift-invariant states reach the value N^(-1/2) on a
    Majorana, and for a state at one time (not stationary, not a time mean) nothing derives (P); what
    replaces it there is clause (vii) with the stored even-extension result. (K1) the anticommutator of an
    odd local element with its boosted copy does not vanish at large times: did not fire (clause (i)). (K2)
    the rate is not sharp: did not fire (the discrete bound is attained for every N). (K3) the theorem needs
    gauge invariance or quasi-freeness somewhere, and so is clause (H1) of (H_E) restated: did not fire; no
    clause uses either. What is weaker than a naive reading: (a) the result is about stationary states and
    time means, not about every state at every time; (b) clause (iv) holds given the window reading of the
    atom's ladders, a postulate, and given that the Killing flow acts on the carrier as the boost; (c) under
    the whole of Premise (H_E) the conclusion was already available in one line, since its clause (H1)
    (gauge invariance) contains evenness: what is new is that stationarity alone suffices and that the time
    mean of any state is even; (d) clause (vi) derives nothing about states from the rotation by 2 pi unless
    the state is invariant under a rotation group, and the statement that every state is invariant under
    the rotation by 2 pi is (P) under another name; (e) cluster decomposition alone does not give (P) (see
    the Reading). Near entries, none a duplicate: synthesis.univalence-from-even-stationary-dynamics treats
    finitely many modes (criterion: no odd resonance; Gibbs states), and its counter-states do not exist on
    the continuum because the boost has no point spectrum on odd elements;
    synthesis.univalence-even-extension-split identifies (P) as the even extension and gives the
    independence models; synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space states graded
    asymptotic abelianness of dynamics with absolutely continuous one-particle spectrum and concludes that
    no element is multiplied by a phase, and does not draw the conclusion on states. Filed alongside: synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states lists evenness among its conclusions under stationarity plus a condition at the edge; by clause (iii)(a) here evenness needs no edge condition, so the two are consistent, that one fixing the state and this one only its parity for a larger class, and they should cite each other (the maintainer's call); synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics states the fact of clause (vi)(a) for the slot operators (the turn by 2 pi is the identity under the adjoint action, the grading is conjugation by a volume element), an overlap and not a conflict; synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets bears on Reading (3). Literature, prior art
    and not a premise: that states invariant under an asymptotically abelian group of graded automorphisms
    of the CAR algebra are even is classical (for lattice translations, Bratteli and Robinson, volume 2,
    Example 5.2.21, cited FROM MEMORY and not looked up in this session; the superselection rule is Wick,
    Wightman and Wigner 1952, stored as singularity.imported-univalence-superselection-rule and not used
    here). No novelty is claimed for clauses (i) to (iii), (vi) or (vii); what is new to the store is the
    statement on the horizon's generators with the boost as the group, the explicit rate with its sharpness,
    and the placement of (P) under it. Decisions for the maintainer: (1) whether Premise (P) becomes a
    proved claim with derivation uses this entity and assumes
    synthesis.premise-boundary-state-regular-at-the-edge@1 (of which only clauses (H0) and (H2) are used)
    and synthesis.premise-window-reading-of-the-atom-ladders@1 (clauses (W1) and (W3)); no assumes edge is
    declared here, the hypotheses being named in clause (iv); (2) whether a weaker postulate than (H_E) is
    to be stated for this purpose alone (stationarity of the exterior state under the Killing flow, or its
    being a late-time limit), so that (P) does not inherit the quasi-free and regularity clauses; (3) the
    cosmological horizon: the results that use (P) with (R_Lambda) need the same two hypotheses posed on
    the generators of that horizon, which the store has not stated; until then (P) stays a premise there;
    (4) whether hypothesis (Rot) of clause (vi), the action of the edge's rotations on the labels K, is to
    be stored as a definition; (5) whether the statement of Premise (Q) should cite clause (vi)(c) for its
    sentence that the Killing flow at one period is the parity automorphism; the sentence is then true of the array's phase flow under the weight clause, not of beta_t; the weight clause stays a premise. Ledger: transport-absent.
  open_problem: pr.p-univalence
---

## formal
Units $\hbar = c = 1$. \emph{The carrier.} $\mathfrak{A} = \CAR(\mathfrak{h})$ with $\mathfrak{h} = L^{2}(\R, du)\otimes K$, the continuum mode space (Definition \claimref{obj.hawking.continuum-mode-space}) of the generators of a horizon with an edge: $u$ the affine parameter of a generator, $u = 0$ at the edge, $K$ any separable Hilbert space of transverse and internal labels, scalars in $\mathrm{span}\{1, I_{4}\}$, $\{a(f), a^{*}(g)\} = \langle f, g\rangle$ and $\{a(f), a(g)\} = 0$. The grading $\alpha$ is the automorphism with $\alpha(a(f)) = -a(f)$ (on the ladders of a completed pair, Definition \claimref{obj.singularity.grading-parity-automorphism}); $\mathfrak{A}^{\pm}$ are its even and odd parts and $x_{\pm} = \tfrac12(x \pm \alpha(x))$. The boost is $\beta_{t}(a(f)) = a(U_{t}f)$ with $(U_{t}f)(u) = e^{-\kappa t/2}f(e^{-\kappa t}u)$, $\kappa > 0$, a unitary group on $\mathfrak{h}$ acting trivially on $K$; on the field it reads $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$, the form of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}. For $0 < a < b$ let $\mathfrak{A}(a, b)$ be the C$^{*}$-subalgebra generated by the $a(f)$ with $f$ supported in $\{a \le |u| \le b\}$, and $\tau = \tau(a, b) = \kappa^{-1}\ln(b/a)$. A state is a positive normalised linear functional. Nothing is assumed of $K$, and no state below is assumed quasi-free or gauge-invariant. Every clause holds word for word on the algebra $\CAR(L^{2}(\R_{+}, du)\otimes K)$ of the exterior half, which $\beta_{t}$ maps to itself.
\begin{enumerate}
\item[(i)] \emph{(Separation; proved.)} $\beta_{t}\mathfrak{A}(a, b) = \mathfrak{A}(e^{\kappa t}a, e^{\kappa t}b)$, and for odd $A, B \in \mathfrak{A}(a, b)$ and $|t| \ge \tau$: $\{B, \beta_{t}(A)\} = 0$.
\item[(ii)] \emph{(Every state is even in the mean of Killing time; proved.)} For every state $\omega$, every odd $A \in \mathfrak{A}(a, b)$, every $t_{0}$ and every $T \ge \tau$,
\[
\Bigl|\frac{1}{T}\int_{t_{0}}^{t_{0} + T}\omega(\beta_{t}(A))\,dt\Bigr|^{2} \;\le\; 2\,\|A\|^{2}\,\frac{2\tau T - \tau^{2}}{T^{2}} \;\le\; \frac{4\,\|A\|^{2}\,\tau}{T},
\]
and for every $\delta$ with $|\delta| \ge \tau$ and every $N \ge 1$, $\bigl|\tfrac{1}{N}\sum_{n = 0}^{N - 1}\omega(\beta_{n\delta}(A))\bigr|^{2} \le 2\|A\|^{2}/N$. For $A = A^{*}$ both bounds hold with half the constant: $\|A\|^{2}(2\tau T - \tau^{2})/T^{2}$ and $\|A\|^{2}/N$.
\item[(iii)] \emph{(Stationary states and late-time states are even; proved.)} (a) If $\omega\circ\beta_{\delta} = \omega$ for one $\delta \neq 0$ (hence for its multiples), then $\omega\circ\alpha = \omega$. (b) For every state $\omega$ and every odd $A \in \mathfrak{A}$, $\tfrac{1}{T}\int_{0}^{T}\omega(\beta_{t}(A))\,dt \to 0$ as $T \to \infty$; so every limit point of the time means $\tfrac1T\int_{0}^{T}\omega\circ\beta_{t}\,dt$ is an even state, and if $\lim_{t \to \infty}\omega(\beta_{t}(A))$ exists for an odd $A$ it is $0$. The same holds for $t \to -\infty$. For an odd element whose localisation contains the edge point $u = 0$, the fixed point of the boost, or reaches to infinity, the boost never separates it from itself and no rate is given: (a) and (b) reach it through the density of the local elements alone.
\item[(iv)] \emph{(Premise (P); proved given two named hypotheses.)} Assume: (St) the state of the boundary modes is the restriction of a state $\omega$ of the exterior half's algebra (or of $\mathfrak{A}$) that is invariant under the Killing flow, the Killing flow acting as $\beta_{t}$ (clauses (H0) and (H2) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge}), or that is a late-time limit in the sense of (iii)(b); (W) clauses (W1) and (W3) of the window reading (Premise \claimref{synthesis.premise-window-reading-of-the-atom-ladders}): the ladders $\{v_{k}, v_{k}^{*}\}$ are read as ladders $\{a(f_{k}), a^{*}(f_{k})\}$ of orthonormal vectors and the state on their algebra is the restriction of $\omega$. Then the state of the boundary modes is even, $\omega\circ\alpha = \omega$ on the algebra of the ladders, which is Premise \claimref{singularity.p-univalence}, with its cross-mode part: every product of an odd number of ladder operators, of one mode or of several, has expectation zero. Clauses (H1) (gauge-invariant, quasi-free) and (H3) (regularity at the edge) of that premise are not used, and neither are (W2) and (W4). Under (H1) the conclusion is immediate, the gauge transformation at angle $\pi$ being $\alpha$; the content here is that stationarity suffices. The stationarity of (St) is under the carrier's flow $\beta_{t}$, not under the atom's phase flow $\alpha_{t}$ on the ladders: $\beta_{t}$ does not map the algebra of the window ladders to itself, and the states of finitely many modes that are stationary under a phase flow and not even ((v)(c)) are, by (iii), not restrictions of $\beta$-stationary states.
\item[(v)] \emph{(Sharpness, and where the derivation stops; proved.)} Let $\mu_{0}, \dots, \mu_{N - 1}$ be the Majorana elements $\mu_{n} = a_{n} + a_{n}^{*}$ of $N$ modes. Then $(\sum_{n}\mu_{n})^{2} = N$, so $\varrho_{N} = 2^{-N}\bigl(1 + N^{-1/2}\sum_{n}\mu_{n}\bigr)$ is a density: a state invariant under every permutation of the modes, the cyclic shift among them, that is not even, with $\omega(\mu_{n}) = N^{-1/2}$ for every $n$, the largest common value any state gives the $\mu_{n}$. Consequently: (a) the discrete bound of (ii) is attained for every $N$: with $f$ a unit vector supported in $\{a \le |u| \le b\}$, $|\delta| \ge \tau$ and $\mu_{n} = \beta_{n\delta}(a(f) + a^{*}(f))$, every extension to $\mathfrak{A}$ of the state $\varrho_{N}$ of the algebra of these $N$ modes gives $\tfrac1N\sum_{n < N}\omega(\beta_{n\delta}(\mu_{0})) = N^{-1/2} = \|\mu_{0}\|N^{-1/2}$; (b) on a finite chain of $N$ modes invariance under the chain's symmetry does not give (P), the defect being exactly $N^{-1/2}$ on a Majorana; (c) on the atom's ladders taken alone with their phase flow, the stationary states are all even exactly when no signed sum of an odd number of weights vanishes (Theorem \claimref{synthesis.univalence-from-even-stationary-dynamics}(3), (4)); (d) a state of $\mathfrak{A}$ at one time, not stationary, need not be even: every density of (a) extends to one, and (ii) bounds its odd expectations only in the mean.
\item[(vi)] \emph{(The rotation by $2\pi$; proved.)} In $\Cl(1,3)$ let $D$ be a unit spatial bivector, $D^{2} = -1$, and $R_{\theta} = \cos(\theta/2) - D\sin(\theta/2)$. Then $R_{\pi} = -D$ and $R_{2\pi} = -1$. (a) On vectors, and on every mode operator that is an element of a Clifford algebra acted on from two sides, among them the ladders $v_{k}$, $v_{k}^{*}$ of the atom, the rotation by $2\pi$ is the identity, and the grading of a window of $n$ modes is conjugation by the volume element of its $2n$ Majorana generators (Theorem \claimref{synthesis.univalence-from-even-stationary-dynamics}(1)), not by $R_{2\pi}$. (b) On values acted on from one side, $\psi \mapsto R_{\theta}\psi$, the law of the spinor field, the rotation by $2\pi$ is $\psi \mapsto -\psi$; the boost has the same character: the rotor $\tfrac13(5 + 4B)$, $B = \gamma_{0}\gamma_{1}$, dilates the null vectors $\gamma_{1} \pm \gamma_{0}$ by $\tfrac19$ and $9$ and multiplies $1 + B$ from the left by $3$, the weight $\tfrac12$ of $\beta_{t}$. Hence, under the hypothesis (Rot) that a one-parameter group $\rho_{\theta}$ of automorphisms of $\mathfrak{A}$ implements the rotations about an axis through this law, so that $\rho_{2\pi} = \alpha$: every state invariant under $\rho_{\theta}$ for all $\theta$ is even, exactly, and the same holds on every finite window that $\rho$ maps to itself; no dispersion is needed. (c) Three one-parameter groups pass through $\alpha$: the gauge group at angle $\pi$; $\rho_{\theta}$ at $2\pi$ under (Rot); and, on an array whose weights are all odd multiples of $\kappa/2$ (the weight clause of Premise \claimref{singularity.q-joint-quasi-freeness-s-wave}, a premise, not derived here), the array's phase flow $\alpha_{t}$ at $t = 2\pi/\kappa$ (Theorem \claimref{synthesis.univalence-from-even-stationary-dynamics}(3)); this is not the carrier's Killing flow, $\beta_{2\pi/\kappa}$ being the dilation by $e^{2\pi}$ and not $\alpha$. Since that premise takes its marginals from (P), the third group cannot serve to derive (P); clause (iv) does not use it. A state invariant under any one of them is even. (d) The statement ``every physical state is invariant under the rotation by $2\pi$'' is, under (Rot), the statement $\omega\circ\alpha = \omega$: it is (P) in other words and derives nothing. (Rot) is a hypothesis: the carrier leaves $K$ abstract and no action of the edge's rotations on it is stored. (Argued.) On the atom the multiplication $v_{k} \mapsto e^{J\theta}v_{k}$ by the transverse unit $J = e_{2}e_{3}$, which commutes with the ladders, has the form of a one-sided action of the rotor of the transverse plane, the gauge angle $\pi$ being the turn by $2\pi$; on the atom this is no second reading: with $\sigma = e_{0}e_{1}$ the atom's plane and $J\sigma = I_{4}$ (the unit principle of the store's conventions), $v \mapsto e^{-J\theta}v$, $v^{*} \mapsto e^{J\theta}v^{*}$ is conjugation by $e^{I_{4}\theta/2}$, at $\theta = \pi$ conjugation by $I_{4}$, which anticommutes with every vector: the grading as conjugation by a volume element, in agreement with (a) (proved, a short computation). What the store does not fix is the continuum side: whether the rotations about a generator act on $K$ from one side. Clause (W2) of the window reading ($J \leftrightarrow I_{4}$) is the identity $J\sigma = I_{4}$ read on the ladders; it carries the two-sided form, not the one-sided one.
\item[(vii)] \emph{(Local observables are even; proved for finite windows.)} Let $\mathfrak{h}_{1} \perp \mathfrak{h}_{2}$ be finite-dimensional subspaces of $\mathfrak{h}$, $X \in \CAR(\mathfrak{h}_{1})$, $Y \in \CAR(\mathfrak{h}_{2})$, and $\operatorname{tr}$ the normalised trace (the scalar part, on the Clifford algebra of the Majorana generators). Then $[X, Y] = 2X_{-}Y_{-}$ and $\operatorname{tr}\bigl((X_{-}Y_{-})^{*}X_{-}Y_{-}\bigr) = \operatorname{tr}(X_{-}^{*}X_{-})\operatorname{tr}(Y_{-}^{*}Y_{-})$, so $X$ and $Y$ commute if and only if one of them is even. Hence, if a set $\mathcal{O}$ of such elements (the observables) satisfies (LO), elements of $\mathcal{O}$ in orthogonal localisations commute, and (Cov), $\mathcal{O}$ is mapped into itself by a Bogoliubov automorphism $\gamma_{V}(a(f)) = a(Vf)$, then every $X \in \mathcal{O}\cap\CAR(\mathfrak{h}_{1})$ with $V\mathfrak{h}_{1} \perp \mathfrak{h}_{1}$ is even. Then (Theorem \claimref{synthesis.univalence-even-extension-split}(i)) a state is fixed on all observables by its restriction to $\mathfrak{A}^{+}$, and (P) selects the one even state with that restriction: where (iii) is not available, on a finite system or for a state at one time, (P) changes no expectation of an observable.
\end{enumerate}
\emph{Reading (argued).} (1) \emph{What kind of derivation this is.} Clauses (i) to (iii) are the classical theorem that states invariant under an asymptotically abelian group of graded automorphisms are even \cite{BR2}, on the horizon's generators with the Killing flow as the group; the inputs are the anticommutation relations of the generator field (locality along a generator) and the dilation law of the boost. On finitely many modes stationarity under an even flow does not imply evenness, by (v)(b), (c), so on the carrier stationarity is not evenness under another name; the implication comes from the dispersion of the boost. (2) \emph{Cluster decomposition alone is not enough.} A state that is a product over disjoint sets of modes can be non-even on one factor and on no more (Theorem \claimref{synthesis.univalence-even-extension-split}(v)); such a state clusters and is not even. Invariance, or a time mean, is the working input; clustering only shows that odd expectations cannot persist along separated translates, which (ii) states with a rate. (3) \emph{Holes formed by collapse.} Their state is not stationary; (iii)(b) applies to its time means and to its late-time limit where that exists, given that the Killing flow acts on the carrier as $\beta_{t}$, the hypothesis (H0), which is stored for the eternal hole. The time mean needs no limit and no condition on the state. The existence of the late-time limit is a separate question, treated for modes scaled into the horizon crossing in \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets} (filed alongside, not used here). (Argued, not proved here.) That result's bound between ingoing sheets is a bound on operators, so combined with (ii) on one sheet it would bound the time mean of the odd one-point function on a collapse hole for every state; two steps are unchecked, that the map from exterior profiles to sheet modes is isometric and not only a contraction, and the passage from one mode to odd polynomials. (4) \emph{Scope.} What is derived is (P) for stationary states, time means and late-time limits of the generators' modes, carried to the atom's ladders by the window reading. For a state at one time, and for a finite system standing alone, (P) is not derived, and by (v) cannot be from invariance; there it is the even extension, with no observable content by (vii). The result is transport-absent: it uses the anticommutation relations and the boost and nothing of the transport, the completion or the conformal spinors.

## technical
The univalence premise (P) asks every physical state of the boundary modes to give zero to every product of an odd number of mode operators. On the continuum of modes of the horizon's generators this is a theorem for stationary states, and it needs no thermal input. The Killing flow dilates the affine parameter of each generator, so after a Killing time $\tau = \kappa^{-1}\ln(b/a)$ it has carried every element localised in $a \le |u| \le b$ off its own support, and odd elements with disjoint supports anticommute. The mean of an odd element over a time $T$ then has an anticommutator with its adjoint of norm at most $4\|A\|^{2}\tau/T$, and the Cauchy-Schwarz inequality gives the same bound for the square of its expectation in any state. So every state invariant under the Killing flow, or under a single boost, is even; for an arbitrary state the time mean of every odd expectation tends to zero at the rate $T^{-1/2}$, and every late-time limit state is even. With the stored window reading (a postulate) of the atom's ladders this is (P), including its cross-mode part, given only that the generators' state is stationary under the Killing flow: quasi-freeness, gauge invariance and regularity at the edge are not used.

The scope is exact. For $N$ separated translates of a Majorana element the bound $N^{-1/2}$ is attained by a state invariant under all permutations of the $N$ modes, so on a finite chain invariance does not give evenness, and a state at one time need not be even. The rotation by $2\pi$ is the grading only for values acted on from one side (the spinor field), not for the atom's ladders, which are acted on from two sides; it gives evenness for states invariant under a rotation group, and the bare assertion that all states are invariant under it is (P) restated. Where no derivation is available, a locality argument takes over: two elements localised on disjoint modes commute only if one of them is even, so local observables that are carried to disjoint regions by a symmetry are even, and (P) is then the choice of the even extension, which no observable detects.

## lay
The series assumed that the physical states of the modes on a black hole's horizon never mix an even with an odd number of fermions. This result proves the assumption for the states that matter most: those that do not change in time, and the long-time averages and late-time limits of any state at all. It does so given two things the series already assumes: that the far-away time acts on the horizon's modes as the stretch described below, and that the modes of the series' 'atom' are read as modes on the horizon (a reading the series adopts, not a theorem).

The reason is simple. Time, as measured far from the hole, acts on the horizon by stretching: it slides everything along each light ray of the horizon, away from where it was. After a short while a quantity that lived on one stretch of the ray lives on a different stretch. Fermion quantities of the odd kind, on different stretches, anticommute: the product in one order is minus the product in the other. Averaging such a quantity over a long time therefore averages many mutually anticommuting pieces, and such an average shrinks like one over the square root of the number of pieces. In a state that does not change in time the average equals the value itself, so the value is zero.

No temperature enters, and nothing further is assumed about the state. The result also says exactly where the argument stops. A finite set of modes has no room to slide, and there the assumption can fail by an amount that is computed exactly. A state caught at a single moment need not obey it either. In those cases a different standard argument applies: the odd quantities cannot be measured at all, because measurable quantities in separate places must commute, so the assumption costs nothing that an experiment could see. The mathematics is classical and uses none of the series' special constructions.

## one-liner
On the continuum mode space of a horizon's generators, odd elements anticommute with their boosts after the Killing time $\kappa^{-1}\ln(b/a)$, so every state has time-averaged odd expectations bounded by $2\|A\|\sqrt{\tau/T}$ and every state invariant under the Killing flow is even; given stationarity of the generators' state (clauses (H0), (H2) of (H$_{E}$)) and clauses (W1), (W3) of the window reading this is Premise (P), while on $N$ modes the invariant state $2^{-N}(1 + N^{-1/2}\sum\mu_{n})$ shows that a finite system does not yield it.
