---
id: synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state
kind: claim
version: 1
title: 'Carrier clauses of (H$_{E}$) and (P) on the generators of the de Sitter static patch'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, univalence, cosmological-constant]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-promising
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
- obj.synthesis.cosmological-horizon-boundary-modes
derivations:
- name: main
  uses:
  - synthesis.univalence-of-killing-stationary-states-of-the-generator-modes@1
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@2
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  - synthesis.hadamard-scaling-limit-premise@9
  - synthesis.de-sitter-horizon-translation-is-conformal-null-rotation@4
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes@6
  - synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian@6
  - synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness@1
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@4
  - synthesis.imported-microlocal-hadamard-condition@2
  - hawking.imported-quasi-free-states-car-algebra@2
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@5
  - synthesis.imported-gtg-dictionary@2
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_static_flow_is_a_background_boost_with_a_constant_rotor_gauge_change
- kind: check
  ref: check.py::check_static_flow_acts_on_the_horizon_generator_field_as_the_boost
- kind: check
  ref: check.py::check_killing_norm_is_at_most_one_with_equality_on_the_free_fall_orbit
- kind: check
  ref: check.py::check_conformal_vacuum_weights_and_the_null_vacuum_in_the_physical_parameter
- kind: check
  ref: check.py::check_dilation_separates_odd_elements_and_finite_chains_do_not_give_evenness
lineage:
  motivated_by:
  - synthesis.premise-univalence-outside-the-edge-premise
  - singularity.p-univalence
  - synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
  - synthesis.r-lambda-regularity-cosmological-horizon
  - synthesis.premise-boundary-state-regular-at-the-edge
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, whose record carries the scope of the univalence premise (P) and the
    eternal-hole case of (H_E). The scoped premise synthesis.premise-univalence-outside-the-edge-premise says its
    clause (a), evenness on the cosmological horizon, would become a theorem under an analogue of clauses (H0), (H2)
    of the edge premise and of the window reading for the cosmological horizon's generators, none of which was
    stored. This entry supplies the analogue of (H0) as a theorem and of (H2), (H3) as consequences of the two
    standard hypotheses on the state, and states what is then left. Route: the store already holds the de Sitter
    field on one flat chart as a pure dilation of the background, with the horizon of a static patch a background
    null plane whose generators lie in the chart for all values of their parameter
    (synthesis.de-sitter-horizon-translation-is-conformal-null-rotation); there the static flow is a background
    boost with a constant rotor, and the steps of the Kruskal-gauge theorem for the eternal hole go through with
    shorter computations. Kill conditions registered before computing. (1) The static patch needs a datum the
    stored premises leave free (a choice of observer, the tube-point scale, a pre-ascent state): not fired for
    these three. The dilation law and the rate H are the same for every static patch (the field's symmetries
    carry one to another); the tube-point scale enters only as the orbit on which the Killing field has unit
    norm, which is fixed by the field (it is the free-fall orbit, where the norm is maximal); no pre-ascent state
    enters, and at mass zero the conformal vacuum is invariant under the flows of all patches with horizon
    through the origin at once. Fired in a restricted form: the finitely many boundary modes of the cosmological
    horizon (their number and weights are left free by their definition) are tied to the generators only by a
    window reading, which is not stored for this horizon and which no clause here supplies; it is named as
    Hypothesis (W_Lambda). (2) (H0) fails on the de Sitter horizon: not fired; sigma is constant on generators,
    the flow fixes the transverse labels and acts on the fibre by the weight e^{Ht/2} exactly. (3) At mass zero
    the conformal vacuum on a generator is not the null vacuum in the physical parameter: not fired; the physical
    parameter is a constant multiple of the background one on each generator, so no Schwarzian term arises
    (consistent with clause (iii) of the Weyl-flat theorem, which finds the Schwarzian to vanish exactly on de
    Sitter and flat fields). (4) The carrier state is not defined for positive mass: not fired; the argument of
    the Kruskal-gauge theorem (local anticommutation relations at the edge, carried by the flow) applies. What is
    weaker than a naive reading, stated plainly: this is not a derivation of the state of the series' modes at
    the cosmological horizon. Clause (v) proves evenness for every flow-invariant state of the Dirac field and for
    all time means, on the generators; clause (vi) trades the continuum content of (R_Lambda) for the two standard
    hypotheses (Had-Lambda) and (Stat); clause (vii) shows that a state with both exists at mass zero, inside the
    store, which the eternal hole still lacks. The step from the generators to the finitely many tower copies of
    the completed pair is a reading and stays a hypothesis. For positive mass the existence of a state with both
    hypotheses is prior art and is not imported: the spinor Bunch-Davies state; C. Dappiaggi, F. Finster,
    S. Murro and E. Radici, The fermionic signature operator in de Sitter spacetime, arXiv:1902.09144 (looked up
    on 9 December 2026 through a summarising fetch of the abstract and the text: the fermionic projector state of
    the massive Dirac field in the closed slicing is quasi-free and pure (their Theorem 2.7), invariant under
    continuous isometries (their Lemma 2.6), and by their Proposition 4.5 coincides with the spinor Bunch-Davies
    state, whose Hadamard form is taken there from B. Allen and C. Lutken, 1986, cited from memory); the Hadamard
    property is not a numbered theorem of that paper, which is why it is not imported. Cited from memory and not
    looked up: G. Gibbons and S. Hawking, 1977, for the temperature; the classical theorem on asymptotically
    abelian graded systems behind the pinned univalence theorem. No novelty is claimed for the physics: that the
    de Sitter-invariant state is thermal at H/2pi in a static patch is standard. What is new to the store: the
    carrier-level clauses for this horizon as theorems, existence at mass zero from stored results, and the exact
    residue of the scoped univalence premise. Decisions for the maintainer: (1) whether clause (a) of
    synthesis.premise-univalence-outside-the-edge-premise is reworded to the residue of clause (viii): a window
    reading (W_Lambda) for the cosmological horizon together with flow invariance of the state (or the reading
    alone, if the state is taken as a Killing-time mean), with clause (b) unchanged; (2) whether a window reading
    for the cosmological horizon is adopted as a premise (it is a new postulate, with a unit clause relating the
    boundary-mode algebra's unit to the carrier's); (3) whether (R_Lambda) then becomes a theorem given
    (Had-Lambda), (Stat) and that reading, as (R) version 5 is for a hole; (4) whether the spinor Bunch-Davies
    state is imported as a Fact after its source is read in full. Ledger: transport-absent (the pinned results
    bring the foundation postulates into the past cone; none is used).
---

## formal
Units $\hbar = c = 1$; $H > 0$, $\Lambda = 3H^{2}$. \emph{The field.} On flat spacetime, the vectors of $\Cl(1,3)$ with their fixed product, let $\sigma(x) = 1 - \tfrac14 H^{2}Q(x)$ and $\mathcal{D} = \{\sigma > 0\}$, and let $(\hb, \Omega)$ be the de Sitter gravitational field of Theorem \claimref{synthesis.de-sitter-horizon-translation-is-conformal-null-rotation}: $\hb(a) = \sigma a$, $\Omega(a) = -(a\wedge\nabla\sigma)/\sigma$ on $\mathcal{D}$ (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}; derived metric $\sigma^{-2}$ times the flat one, a reading). Let $n$ be a future null vector, $m$ null with $\ip{n}{m} = 1$, $y$ the part of $x$ orthogonal to both, $N = \{x : \ip{x}{n} = 0\} = \{y + s\,n\}$, its edge $\Sigma = \{s = 0\}$, and $\mathcal{W} = \{\ip{x}{n} < 0 < \ip{x}{m}\}$ the wedge whose future horizon is the half $s > 0$ of $N$. On $N$ put $\lambda = s/\sigma(y)$. $\psi$ is the free Dirac field of mass $m_{0} \ge 0$ on the field over $\mathcal{D}$ (Fact \claimref{synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field}), an even multivector field, and $\psi_{N}$ the class generator field of $N$ (Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}(i)) in the parameter $\lambda$, with multiplicity space $K = L^{2}(\R^{2}, d^{2}y)\otimes E_{n}$. The carrier is $\CAR(L^{2}(\R, d\lambda)\otimes K)$ (Definition \claimref{obj.hawking.continuum-mode-space}) with the boost $\beta_{t}(\psi(\lambda)) = e^{Ht/2}\psi(e^{Ht}\lambda)$ and the null vacuum $\omega_{0}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}); for $m_{0} > 0$ its symbols are read with the right unit $I\sigma_{3}$ on $E_{n}$, and for $m_{0} = 0$ either unit; the null vacuum is the same state for both (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(iv)). Hypotheses on a state $\omega$ of the field, none of which names a temperature, a period or a KMS condition:
\begin{itemize}
\item[(Had-$\Lambda$)] $\omega$ is gauge-invariant (for the charge phase of the field, right multiplication by $e^{I\sigma_{3}\theta}$; at $m_{0} = 0$ also for $e^{I_{4}\theta}$) and quasi-free, and its two-point functions have the Hadamard form on a neighbourhood of $\Sigma$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b));
\item[(Stat)] $\omega\circ\alpha_{t} = \omega$ for all $t$, with $\alpha_{t}$ the static flow of clause (ii).
\end{itemize}
\begin{enumerate}
\item[(i)] \emph{(The region; proved.)} $\hb$ is smooth and invertible on $\mathcal{D}$, the region between the two sheets of the hyperboloid $Q(x) = 4/H^{2}$. The derived metric is globally hyperbolic on $\mathcal{D}$ with Cauchy surface $\{\ip{x}{e_{0}} = 0\}$. $\mathcal{D}$ contains $\mathcal{W}$, where $\sigma > 1$, and the whole of $N$, each generator for all $s \in \R$, where $\sigma = 1 + \tfrac14 H^{2}|y|^{2}$ is constant along each generator. Every background Lorentz rotor leaves $\sigma$ unchanged, so every null plane through the origin is such a horizon.
\item[(ii)] \emph{(The static flow is a background boost with a constant rotor; proved, computed.)} For $t \in \R$ let $U_{t} = \exp(\tfrac12 Ht\,B)$ with $B$ the unit bivector of the plane of $n$ and $m$ oriented so that $U_{t}n\tilde U_{t} = e^{Ht}n$, and $f_{t}(x) = U_{t}x\tilde U_{t}$. Then $\hb^{-1}(\underline{f}_{t}(a); f_{t}(x)) = U_{t}\,\hb^{-1}(a; x)\,\tilde U_{t}$ and likewise for $\Omega$: the displaced field is the rotation gauge change of the field by the constant rotor $U_{t}$, so $(f_{t}, \tilde U_{t})$ is a symmetry of $(\hb, \Omega)$, and $\alpha_{t}\psi(x) = \tilde U_{t}\psi(f_{t}(x))$ is a one-parameter group of automorphisms of the field algebra. Its Killing field $\xi = H\bigl(\ip{x}{m}\,n - \ip{x}{n}\,m\bigr)$ is future-directed in $\mathcal{W}$; on the orbit through a point of $\mathcal{W}$ with $y = 0$ and $Q(x) = -\rho^{2}$ its physical norm is $H\rho/\sigma = 1 - (1 - \tfrac12 H\rho)^{2}/\sigma \le 1$, with equality exactly at $H\rho = 2$, the orbit in free fall (the acceleration of the orbit is $\rho^{-2}(1 - \tfrac14 H^{2}\rho^{2})\,x$; compare Theorem \claimref{synthesis.de-sitter-field-fixes-the-observer-tube-point}(iii), (iv), not used). So $t$ is the static time of the free-fall observer of the patch, $\mathcal{W}$ is its static patch, and no scale other than $H$ enters.
\item[(iii)] \emph{((H0) for the cosmological horizon; proved, computed.)} On each generator of $N$ the parameter $\lambda$ is affine, with physical tangent $\hb^{-1}(dx/d\lambda) = n$ on every generator (Theorem \claimref{synthesis.de-sitter-horizon-translation-is-conformal-null-rotation}(ii)). $f_{t}$ fixes $y$ and maps $\lambda$ to $e^{Ht}\lambda$; on $N$, $\xi = H\lambda\,dx/d\lambda$, so the surface gravity is $H$. $\tilde U_{t}nU_{t} = e^{-Ht}n$, and $\tilde U_{t}$ acts on the fibre $E_{n}$ as multiplication by $e^{Ht/2}$. Hence
\[
\alpha_{t}(\psi_{N}(\lambda, y)) = e^{Ht/2}\,\psi_{N}(e^{Ht}\lambda, y) = \beta_{t}(\psi_{N}(\lambda, y)),
\]
exactly, on every mode: the static flow maps each generator to itself, acts trivially on $K$, and acts on the generator field as the carrier's boost with $\kappa = H$. This is clause (H0) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} and hypothesis (E0) of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}, for the cosmological horizon, with no premise.
\item[(iv)] \emph{(The horizon carries the carrier; proved.)} The flux trace of $N$ is isometric: $\{\psi_{N}(F), \psi_{N}(G)^{*}\} = \langle G, F\rangle$ for all profiles in $L^{2}(\R, d\lambda)\otimes K$. The anticommutation relation of clause (b) of that theorem does not depend on the state. So for every state $\omega$ of the field, $\omega_{N} = \omega\circ\psi_{N}$ is a state of the carrier, gauge-invariant and quasi-free when $\omega$ is.
\item[(v)] \emph{((P) on the generators; proved, for every state.)} Let $\omega$ be any state of the field algebra; no class, no Hadamard condition and no mass condition is assumed. (a) If $\omega\circ\alpha_{\delta} = \omega$ for one $\delta \neq 0$, then $\omega_{N}$ is even: every product of an odd number of the $\psi_{N}(F)$, $\psi_{N}(G)^{*}$ has expectation zero, on the carrier and on the algebra $\CAR(L^{2}(\R_{+}, d\lambda)\otimes K)$ of the half $s > 0$. (b) Without invariance: for every odd element $A$ of the carrier localised in $\{a \le |\lambda| \le b\}$, $0 < a < b$, and every $T \ge \tau = H^{-1}\ln(b/a)$, the mean of $\omega(\alpha_{t}(A))$ over a static time $T$ is at most $2\|A\|\sqrt{\tau/T}$ in modulus; every limit point of the static-time means of $\omega_{N}$ and every late-time limit is even (Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}(ii), (iii), with (iii) here).
\item[(vi)] \emph{((H$_{E}$) and the continuum form of (R$_{\Lambda}$); proved, given (Had-$\Lambda$) and (Stat).)} If $\omega$ satisfies (Had-$\Lambda$) and (Stat), then $\omega_{N}$ satisfies (H0), (H2), (H3) in form (d), hence (c), and (H1) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge}; so $\omega_{N} = \omega_{0}$ on every generator, and its restriction to the half $s > 0$, the future horizon of $\mathcal{W}$, is the continuum I-state at $\beta = 2\pi/H$ for the static flow: jointly KMS, even, and the unique KMS state at that $\beta$ (Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(i), (ii)). This is the temperature $H/2\pi$ of Gibbons and Hawking \cite{GibbonsHawking1977cosmo}, in the static time of the free-fall observer, with the $2\pi$ coming from the Mellin symbol of the null vacuum. On every family of window modes of that half the gluing relation that Premise \claimref{synthesis.r-lambda-regularity-cosmological-horizon} words on its ladders holds at $p = 2\pi/H$, with the carrier's unit and the effective weights of the window theorem (clause (iii) of that theorem); these are window ladders of the continuum, not the tower copies of the completed pair on which that premise is worded. All states with (Had-$\Lambda$) and (Stat) have the same restriction to $N$.
\item[(vii)] \emph{(Such a state exists at $m_{0} = 0$; proved.)} For the massless field, $\psi = \sigma^{3/2}\chi$ with $\chi$ the massless field of the flat background ($D\psi = \sigma^{5/2}\nabla\chi$; Fact \claimref{synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness}(b)), and the conformal vacuum $\omega_{c}$, the state that is the flat vacuum of $\chi$ restricted to $\mathcal{D}$, is gauge-invariant, quasi-free and Hadamard on all of $\mathcal{D}$ (Theorem \claimref{synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian}(i)), and it is invariant under $\alpha_{t}$ for the static flow of every null plane through the origin at once. So (Had-$\Lambda$) and (Stat) hold together, and clause (vi) is not vacuous. Directly: its restriction to $N$ is the null vacuum in $\lambda$, the powers of $\sigma$ cancelling ($\lambda$ is a constant multiple of the background parameter on each generator, so no Schwarzian term arises). For $m_{0} > 0$ the existence of a state with both hypotheses is not proved here; it is prior art (the spinor Bunch-Davies state), not imported, and for $m_{0} > 0$ clause (vi) is conditional on it. Clause (v) needs no existence statement.
\item[(viii)] \emph{(What is left of the scoped univalence premise; proved given the named reading.)} Let $(v_{j}, v_{j}^{*})$, $j \in J$, be boundary modes of the cosmological horizon (Definition \claimref{obj.synthesis.cosmological-horizon-boundary-modes}). Hypothesis (W$_{\Lambda}$), a reading and not a theorem, the analogue of clauses (W1), (W3) of Premise \claimref{synthesis.premise-window-reading-of-the-atom-ladders}: the ladders are read as ladders $\{a(f_{j}), a^{*}(f_{j})\}$ of orthonormal vectors $f_{j} \in L^{2}(\R_{+}, d\lambda)\otimes K$, and the state on their algebra is the restriction of $\omega_{N}$. Given (W$_{\Lambda}$), and either invariance of the field's state under $\alpha_{\delta}$ for one $\delta \neq 0$ or that $\omega_{N}$ is a limit point of static-time means, the state of the boundary modes is even. So clause (a) of Premise \claimref{synthesis.premise-univalence-outside-the-edge-premise}, for the modes of a Dirac field on the de Sitter field, is no stronger than (W$_{\Lambda}$) with flow invariance; its clause (b) (a state at one time, a finite mode algebra taken alone) is untouched, and by clause (v) of Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes} it cannot be reached this way. The definition of the boundary modes fixes neither $|J|$ nor the weights $\omega_{j}$, and nothing in (i) to (vii) fixes the $f_{j}$: the reading is the one datum left free. The same statement holds for the mirror tower's modes at this horizon if they are read, in the same way, on the generator field of a Dirac field on the same gravitational field (argued: the mirror's field is not constructed here).
\end{enumerate}
\emph{What is not obtained.} (1) That the series' state at the cosmological horizon satisfies (Had-$\Lambda$) and (Stat): (H$_{E}$)'s content for this horizon is traded for the two standard hypotheses, not derived from a principle of the series. (2) The reading (W$_{\Lambda}$), and with it the ladder wording of (R$_{\Lambda}$) on the tower copies of the completed pair, whose algebra has its own unit $\hat{I}$, not identified with the carrier's. (3) Existence for $m_{0} > 0$ (prior art, above). (4) Fields other than the free Dirac field. (5) The Schwarzschild-de Sitter field, whose static region has two horizons of different surface gravities and is outside this result. Transport-absent: the argument uses the anticommutation relations, the dilation law of a boost and the conformal flatness of the field, and nothing of the transport, the completion or the conformal spinors; it is recovery of standard physics and not evidence for the programme.

\emph{Beyond one flat chart.} $\mathcal{D}$ is the part of de Sitter space that is not in the closed causal future or past of one point (the antipode of the origin); the rest of de Sitter space, the static patches whose horizons do not pass through the origin, and the action of the full de Sitter group need further charts. Every clause above is on $\mathcal{D}$.

## technical
The store holds the de Sitter field on one flat chart as a pure dilation of the background, $\hb(a) = \sigma a$. In that gauge the horizon of a static patch is a background null plane through the origin, every one of its generators lies in the chart for all values of its parameter, and the patch's time flow is a background boost with a constant rotor. This is the situation the Kruskal gauge was built to produce for the eternal hole, and the same steps go through.

The proof has four parts. First, geometry: $\sigma$ is Lorentz invariant, so the boost with its rotor is a symmetry of the field; on the null plane $\sigma$ is constant along generators, the physical affine parameter is $\lambda = s/\sigma$, and the boost multiplies it by $e^{Ht}$ while acting on the two-dimensional fibre of the generator field by $e^{Ht/2}$. The Killing time is normalised on the free-fall orbit, where the Killing field's norm is largest; this gives $\kappa = H$ and involves no other scale. Second, the anticommutation relations of the generator field hold near the edge by the stored scaling-limit theorem and are carried along the whole plane by the flow, so every state of the Dirac field induces a state on the continuum mode space of the horizon. Third, two stored theorems are applied to that state: every state invariant under the dilation is even, with a rate for time means of arbitrary states; and a stationary state whose remainder against the null vacuum is bounded at the edge is the null vacuum, whose exterior half is thermal at $2\pi/\kappa$. Fourth, existence: at mass zero the field is conformally covariant, and the flat vacuum transplanted by the conformal factor is Hadamard and boost invariant; its restriction to the plane is computed directly and is the null vacuum.

What remains of the scoped univalence premise for the cosmological horizon is therefore a reading, of the same kind as the window reading for a hole: that the finitely many boundary modes are modes on the exterior half of the generators in the restricted state. The number of modes and their weights are free in their definition, and no theorem places them on the generators.

## lay
The series assumed, as a separate premise, that the modes on the horizon of an expanding universe never mix an even with an odd number of fermions, because the argument that proves this for black holes had not been set up there. This result sets it up. The universe with a cosmological constant can be drawn on a single flat chart in which an observer's horizon is a flat sheet of light rays and the observer's time acts as a stretch of those rays about one line. The black-hole argument then applies word for word: a state that does not change under the stretch gives zero average to every odd quantity, and so do the long-time averages of any state. If the state is also smooth at the line where the stretch has its fixed points, it is forced to be the vacuum of the light rays, which the observer sees as heat at the temperature Gibbons and Hawking found. For massless particles such a state is shown to exist. What is still an assumption is smaller than before: that the handful of abstract modes the series attaches to this horizon are modes on those light rays.

## one-liner
In the dilation gauge of the de Sitter field a static patch's flow acts on the horizon's generator field as the boost with $\kappa = H$, so every flow-invariant state of the Dirac field is even there and, given (Had-$\Lambda$) and (Stat), is the null vacuum with exterior half KMS at $2\pi/H$; at mass zero the conformal vacuum is such a state, and the scoped univalence premise for this horizon reduces to a window reading (W$_{\Lambda}$).
