---
id: synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit
kind: claim
version: 1
title: 'Gauge covariance of the generator field and of the Hadamard scaling limit'
status: proved
region: synthesis
subject: thermality
tags: [horizons, car-algebra, null-directions, gauge-fields, thermal-premises]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, route and first draft of the check
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.hadamard-scaling-limit-premise@9
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@5
  - synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces@7
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-microlocal-hadamard-condition@2
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@4
  - synthesis.null-vacuum-on-a-horizon-generator@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_projectors_of_a_null_direction_pick_representatives_of_one_class
- kind: check
  ref: check.py::check_rotation_gauge_moves_canonical_components_by_a_flux_isometry
- kind: check
  ref: check.py::check_radial_boost_fixes_the_flux_normalised_component_and_relates_the_two_exterior_gauges
- kind: check
  ref: check.py::check_displacement_gauge_keeps_physical_vectors_and_reaches_the_identity_at_a_point
- kind: check
  ref: check.py::check_fibre_isometry_changes_the_null_vacuum_by_a_bounded_kernel
- kind: check
  ref: check.py::check_rotation_gauge_is_a_symmetry_of_the_spinor_derivative_and_the_dirac_operator
lineage:
  motivated_by:
  - synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
  - synthesis.premise-boundary-state-regular-at-the-edge
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, for the hypothesis (G) that two stored collapse theorems carry
    (synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole, its (G); and
    synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets, its (G), which adds
    the rotation gauge), and which scope (2) of (H_E) version 2 lists as asserted by the store with no result
    to pin. Route: state the generator field invariantly, as the class of the spinor modulo the kernel of left
    multiplication by the null tangent, with the norm one half of the flux density; every stored projector
    then picks a representative, the displacement gauge does not touch the class field, and the rotation gauge
    moves it by a field of fibre unitaries. The only analytic step is that the form "null vacuum plus a bounded
    kernel plus a smooth kernel" is stable under fibre unitaries of class C^1 along the generators. Kill
    condition registered before computing (KG): (G) is false or unprovable if the conclusion of clause (b) of
    the scaling-limit theorem is tied to one trivialisation of the fibre and is not stable under a smooth change
    of it, or if the map between the canonical components of the Painleve-Gullstrand and static gauges depends
    on the radius. Not fired: clauses (iv), (v) and (vi). What is weaker than a naive reading, stated plainly:
    (1) "does not depend on the rotation gauge" holds for the class field up to the fibre unitary of clause
    (ii), which is the identity on radial null directions under radial boosts (clause (vi)) and is not the
    identity in general (a rotation about the tangent acts on the fibre as a phase); (2) clause (iv) is the
    whole of (G1) and needs no rotation-gauge argument, because a displacement alone reaches the identity at
    the point whatever the rotation gauge; clause (v) is what lets the conclusion be carried to a gauge that is
    not defined at the point, the static gauge at the crossing being the case used. A notational point found in
    the course of this, not a defect of any statement: the stored generator field is written with two
    projectors, one half of n k (n null, n.k = 1) and e_0 k / (2 k.e_0); they are different idempotents with one
    kernel, and the norm on their ranges in which the flux identity of the restriction theorem holds is one
    half of the flux density, (k.e_0) times the e_0-norm on the second; clause (i) records that both give the
    same field. Near entries, none a duplicate: the restriction theorem and the cancellation theorem state their
    results in one gauge and say in a note that they are gauge-covariant; no stored result proves it. Prior art,
    not premises, cited from memory and not looked up for this entry: the gauge transformation laws of the
    Dirac field in gauge theory gravity, A. Lasenby, C. Doran and S. Gull, 1998 (reference LDG1998, the
    definition's provenance), which clause (vi) of this entry rederives in the form used; the covariance of
    the wave front set under diffeomorphisms (L. Hormander, Vol. I, Thm. 8.2.4, already cited by the
    scaling-limit theorem). Decisions for the maintainer: (1) whether hypothesis (G) is removed from the two
    collapse theorems with a pin to this entry (a restatement of each, version 2), and scope (2) of (H_E)
    reworded accordingly; (3) store-wide, the unit of the massive even (Hestenes) Dirac field: left (equal on even values to right) multiplication by I_4 maps solutions of mass m_0 to solutions of mass -m_0, and psi e^{I_4 theta} is not a symmetry for m_0 > 0; the pinned scaling-limit theorem, the restriction and cancellation theorems and the Dimock Fact read that field's numbers in span{1, I_4}; either those statements restrict their I_4 reading to m_0 = 0, or the conventions record that on the even massive field the unit is the right factor I sigma_3 (this entry is written so that either choice leaves it valid: every map in it is a left multiplication or a displacement); (2) whether the restriction and cancellation theorems gain a note that their
    projector is a representative of the class field of clause (i) here. Ledger: transport-absent (the pinned
    results bring the foundation postulates into the past cone; none is used in the argument).
---

## formal
Units $\hbar = c = 1$. \emph{Setting.} $(\hb, \Omega)$ is a gravitational field on four-dimensional flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric is smooth and globally hyperbolic on a region $\mathcal{O}$ of its invertible region (Fact \claimref{synthesis.imported-gtg-dictionary}); $\psi$ is the free Dirac field of mass $m_{0} \ge 0$, an even multivector field solving $D\psi\,I\sigma_{3} = m_{0}\psi e_{0}$, $D = \hb^{T}(\partial_{a})D_{a}$, $D_{a}\psi = a\cdot\nabla\psi + \tfrac12\Omega(a)\psi$; $J_{X} = Xe_{0}\tilde X$ is the current of an even $X$, and $X^{\dagger} = e_{0}\tilde Xe_{0}$. $\mathcal{H} \subset \mathcal{O}$ is a null hypersurface generated by affinely parametrised null geodesics $u \mapsto X(u, y)$, in the scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}, with future-pointing physical tangent $k = \hb^{-1}(\partial_{u}X)$ and area density $a$. For a vector $t$ with $t\cdot k \neq 0$ put $P(t, k) = tk/(2\,t\cdot k)$, acting by left multiplication; the stored canonical projectors are $\tfrac12 nk = P(n, k)$ ($n$ null, $n\cdot k = 1$; Theorem \claimref{synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces}) and $\Lambda_{k} = P(e_{0}, k)$ (Theorem \claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car}, Step 1). \emph{Gauge changes} (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}(e), with their action on the spinor): a rotation gauge change by a smooth rotor field $U$ sends $\hb^{-1}(a) \mapsto U\hb^{-1}(a)\tilde U$, $\Omega(a) \mapsto U\Omega(a)\tilde U - 2(a\cdot\nabla U)\tilde U$, $\psi \mapsto U\psi$; a displacement $x \mapsto f(x)$ sends $\hb(a; x) \mapsto \underline{f}^{-1}(\hb(a; f(x)))$, $\Omega(a; x) \mapsto \Omega(\underline{f}(a); f(x))$, $\psi(x) \mapsto \psi(f(x))$. The one-particle space's unit is the unit of the pinned Theorem (HS); every map in this entry is a left multiplication or a displacement and commutes with any right unit. For $m_{0} > 0$ left (equivalently, on even values, right) multiplication by $I_{4}$ does not preserve the solutions (it reverses the sign of $m_{0}$); the unit that does is right multiplication by $I\sigma_{3}$, which commutes with every $P(t, k)$ and every rotor; at $m_{0} = 0$ left $I_{4}$ is also a unit.
\begin{enumerate}
\item[(i)] \emph{(The class generator field; proved, computed.)} Let $\ker_{k} = \{X \text{ even} : kX = 0\}$ and $E_{k}$ the quotient of the even multivectors by $\ker_{k}$, with $\|[X]\|_{k}^{2} = \tfrac12 J_{X}\cdot k$. For every $t$ with $t\cdot k \neq 0$, $P(t, k)$ is idempotent with kernel $\ker_{k}$, $kP(t, k) = k$ and $P(t, k)P(t', k) = P(t, k)$; so $P(t, k)X$ is a representative of $[X]$, and $P(t, k)$ maps the range of $P(t', k)$ onto the range of $P(t, k)$ with inverse $P(t', k)$. $J_{X}\cdot k = J_{P(t,k)X}\cdot k = 2(k\cdot e_{0})\langle(\Lambda_{k}X)^{\dagger}\Lambda_{k}X\rangle_{0} \ge 0$, with equality only on $\ker_{k}$; so $\|\cdot\|_{k}$ is a norm, $E_{k}$ is a complex Hilbert space of dimension two (the unit acts on the right and commutes with every $P(t, k)$; at $m_{0} = 0$ left $I_{4}$, which commutes with the even $P(t, k)$, is also a unit), and the stored generator fields $\sqrt{2a}\,\tfrac12 nk\,\psi$ and $\sqrt{2a}\,\Lambda_{k}\psi$ are two representatives of one $E_{k}$-valued field, the \emph{class generator field} $\psi_{\mathcal{H}} = \sqrt{2a}\,[\psi]$, whose squared norm integrates to the flux: $\int 2a\,\|[\Phi]\|_{k}^{2}\,du\,d^{2}y = \int (J_{\Phi}\cdot k)\,a\,du\,d^{2}y$. It depends on no choice of projector or null partner.
\item[(ii)] \emph{(Rotation gauge; proved, computed.)} Under a rotation gauge change by $U$ the derived metric, the generators, $u$ and $a$ are unchanged, $k \mapsto k' = Uk\tilde U$, $J_{\psi} \mapsto UJ_{\psi}\tilde U$, and $[X] \mapsto [UX]$ is a well-defined isometry, linear over the unit of the field, $T_{U}: E_{k} \to E_{k'}$. So the class generator field goes to $T_{U}\psi_{\mathcal{H}}$, with $T_{U}(u, y)$ a smooth field of fibre unitaries, and the canonical anticommutation relations of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}(b) are preserved. On representatives $P(Ut\tilde U, k')U = UP(t, k)$, and with the background vector $e_{0}$ of both gauges $\Lambda_{k'}U\Lambda_{k} = \Lambda_{k'}U$, with $(k'\cdot e_{0})\langle(\Lambda_{k'}UX)^{\dagger}\Lambda_{k'}UX\rangle_{0} = (k\cdot e_{0})\langle(\Lambda_{k}X)^{\dagger}\Lambda_{k}X\rangle_{0}$.
\item[(iii)] \emph{(Displacement gauge; proved, computed.)} Under a displacement the physical vector over a label displacement $a$ at $x$ is the old physical vector over $\underline{f}(a)$ at $f(x)$, the derived metric is pulled back, and the value of $\psi$ at a point is unchanged; so the generators, $u$, $a$, $k$ and the class generator field are the same: $\psi'_{\mathcal{H}}(u, y) = \psi_{\mathcal{H}}(u, y)$. For every $x_{0}$ of the invertible region the displacement $f(x) = x_{0} + \hb(x_{0})(x - x_{0})$ gives $\hb'(x_{0}) = 1$, whatever $\Omega$.
\item[(iv)] \emph{(Clause (b) of the scaling-limit theorem in every gauge; proved.)} Let $\omega$ be a gauge-invariant quasi-free Hadamard state of $\psi$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b)). In every gauge, with no condition on $\hb$ or $\Omega$ at $x_{0} \in \mathcal{H}$, the conclusion of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}(b) holds for the class generator field of that gauge: $W^{+}_{\mathcal{H},\omega} = W_{0}\otimes\id_{K} + r + D^{\omega}_{0,0}$ with $r$ bounded, uniformly for transverse profiles bounded in $C^{4}$ with support in a fixed compact set, and $D^{\omega}_{0,0}$ smooth; the generator scaling limit at $x_{0}$ is the null vacuum $\omega_{0}$, $W_{0}(u, u') = \tfrac{I_{4}}{2\pi}(u - u' + I_{4}0)^{-1}$. In particular this holds in the Painlev\'e-Gullstrand gauge of the Schwarzschild field, where $\hb = 1 - \beta P$ is not the identity at the crossing.
\item[(v)] \emph{(Stability under fibre unitaries; proved, computed.)} Let $T(u, y)$ be a field of unitaries of the fibre, of class $C^{1}$ in $u$ and smooth in $y$, on a compact piece. Then $T(u, y)\,W_{0}(u, v)\,T(v, y)^{*} - W_{0}(u, v) = \tfrac{I_{4}}{2\pi}\,(T(u, y)T(v, y)^{*} - 1)/(u - v)$ is bounded by $\sup|\partial_{u}T|/(2\pi)$, and after the generator dilation into a point with weight $\tfrac12$ on each field it is at most $\lambda\sup|\partial_{u}T|/(2\pi)$ at scale $\lambda$. So a two-point function of the form of (iv) keeps that form under $T$, with the same scaling limit; the conclusion of (iv) can be carried from one gauge to another by (ii) without being derived again, including to a gauge not defined at $x_{0}$, on the part of $\mathcal{H}$ where it is defined, provided $T$ there extends to a $C^{1}$ field up to $x_{0}$ (as in (vi), where $T$ is the identity).
\item[(vi)] \emph{(The Painlev\'e-Gullstrand and static gauges; proved, computed at two radii.)} On the exterior of the Schwarzschild field the static gauge is reached from the Painlev\'e-Gullstrand gauge, $\hb^{-1}(a) = a + \beta(a\cdot e_{t})e_{r}$, $\beta = (2M/r)^{1/2}$, by the displacement of the time label along $d/dr$ at fixed static time, $e_{r} + (\beta/f)e_{t}$, $f = 1 - \beta^{2}$, and the rotation gauge change by the radial boost of velocity $\beta$, which takes the frame to $\mathrm{diag}(f^{1/2}, f^{-1/2})$. On a radial null direction $k$ the boost $R$ gives $Rk\tilde R = \mu k$ with $\mu > 0$, commutes with $\Lambda_{k}$, and acts on its range as multiplication by $c > 0$ with $c^{2}\mu = 1$: on the flux-normalised representative $(k\cdot e_{0})^{1/2}\Lambda_{k}X$ the map $T_{R}$ is the identity, at every radius. So on the exterior part of an ingoing sheet the static-gauge class generator field is the Painlev\'e-Gullstrand one with the same flux-normalised representative, and the induced map on profiles is the identity, independent of the radius.
\item[(vii)] \emph{(Covariance of the field equation; proved, computed.)} The two gauge actions on $\psi$ intertwine the spinor derivatives, $D'_{a}(U\psi) = UD_{a}\psi$ and $D'_{a}(\psi\circ f)(x) = (D_{\underline{f}(a)}\psi)(f(x))$, and the Dirac operators, so solutions go to solutions; the flux of the current through every hypersurface is unchanged, so each gauge change is a unitary map of the one-particle spaces that identifies the two field algebras, and it carries gauge-invariant quasi-free Hadamard states to such states.
\end{enumerate}
\emph{Consequence.} Hypothesis (G) of Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole} is clause (iv); hypothesis (G) of Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets} is clauses (ii), (iv) and (vi), with (v) in the case of (vi). Neither is a hypothesis any longer: those theorems hold with (G) deleted. \emph{What is not claimed.} (1) That the class generator field is the same in every rotation gauge: it moves by the fibre unitary of (ii), which is the identity only in cases such as (vi). (2) Anything beyond the scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}: a smooth globally hyperbolic derived metric, the free Dirac field, gauge-invariant quasi-free Hadamard states. (3) That any state of the world is Hadamard. Transport-absent.

## technical
Proof sketch. (i) $kP(t, k) = k$ since $k^{2} = 0$; $P(t, k)P(t', k) = tk\,t'k/(4\,t\cdot k\;t'\cdot k)$ and $kt'k = 2(t'\cdot k)k$. $J_{X}\cdot k = \langle e_{0}\tilde XkX\rangle_{0}$ and $kX = kPX$, $\tilde Xk = (kX)^{\sim}$, so the flux density depends on the class only; the identity with $\Lambda_{k}$ is Step 1 of the restriction theorem's proof. (ii) $U\ker_{k} = \ker_{k'}$ because $k'UX = UkX$, and $J_{UX}\cdot k' = (UJ_{X}\tilde U)\cdot(Uk\tilde U) = J_{X}\cdot k$. (iii) Definition (e) and the chain rule. (iv) Displace to $\hb'(x_{0}) = 1$ by (iii); by (vii) the state stays gauge-invariant quasi-free Hadamard (the wave front set of the pulled-back two-point distribution is the pulled-back set, and the null geodesics of the pulled-back metric are the pulled-back ones); apply the stored theorem there; carry the conclusion back unchanged by (iii). (v) $T(u)T(v)^{*} - 1 = (T(u) - T(v))T(v)^{*}$ and the mean value inequality. (vi) An exact boost computation; the static frame is read off from the Killing vector $e_{t} + \beta e_{r}$ and the radial label direction. (vii) $D'_{a}(U\psi) = (a\cdot\nabla U)\psi + Ua\cdot\nabla\psi + \tfrac12(U\Omega\tilde U - 2(a\cdot\nabla U)\tilde U)U\psi = UD_{a}\psi$, and $\hb^{T}(e^{\mu}) \mapsto U\hb^{T}(e^{\mu})\tilde U$.

The checks verify (i) on five null directions and four choices of $t$, (ii) on four rotors, (iii) on two fields and two displacements, (iv)'s algebraic part, (v) on three phase fields at four pairs of points and two scales, (vi) at the radii with $\beta = 15/17$ and $40/41$, and (vii) on three rational rotor paths with the exact derivative, all in exact arithmetic.

## lay
Near a black hole's horizon the store describes the quantum field of an electron-type particle by what it does along the light rays that make up the horizon. To write that down one has to make choices: of coordinates, and of how to orient a reference frame at each point. Several stored theorems, including the one saying that a physically reasonable state looks like the vacuum at very short distances along the horizon, were proved with one particular choice, and two theorems about black holes formed by collapse needed them with another choice. Until now the store simply assumed that the choice does not matter.

This entry proves it. The light-ray field is written in a form that makes no choice at all, every previous choice picks out one version of it, changing coordinates leaves it exactly as it was, and turning the frames changes it only by a smooth rotation at each point, which cannot affect the short-distance statement. In the case the collapse theorems use, the two standard descriptions of the region outside a black hole, the rotation does nothing at all. So the assumption is removed from those theorems.

## one-liner
The generator field of a null hypersurface is the class of the Dirac spinor modulo the kernel of its null tangent, with norm half the flux density; displacements leave it unchanged and rotation gauges move it by smooth fibre unitaries, which keep the null-vacuum-plus-bounded form, so the stored Hadamard scaling limit holds in every gauge and the radial boost between the Painlev\'e-Gullstrand and static gauges acts as the identity on flux-normalised profiles: hypothesis (G) of the two stored collapse theorems is a theorem.
