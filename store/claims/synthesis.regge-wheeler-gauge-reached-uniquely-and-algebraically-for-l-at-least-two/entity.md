---
id: synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two
kind: claim
version: 1
title: 'Reaching the Regge-Wheeler gauge on gravity channels with l at least two'
status: proved
region: synthesis
subject: thermality
tags: [boundary-modes, schwarzschild, gauge-fields, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, routes and kill conditions, and the first draft of the check
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proof, completion of the check (the invariance clause) and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - pairing.imported-schwarzschild-connection-curvature@7
  - synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional@2
  - synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_first_order_ricci_vectors_of_a_pure_gauge_field_vanish
- kind: check
  ref: check.py::check_rotation_removing_the_antisymmetric_part_is_half_the_reciprocal_wedge
- kind: check
  ref: check.py::check_even_parity_channel_functions_under_a_displacement_of_the_channel
- kind: check
  ref: check.py::check_odd_parity_channel_functions_under_a_displacement_of_the_channel
- kind: check
  ref: check.py::check_even_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation
- kind: check
  ref: check.py::check_odd_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation
- kind: check
  ref: check.py::check_low_multipoles_trace_free_harmonic_vanishes_and_leftover_displacements_are_counted
- kind: check
  ref: check.py::check_representative_functions_are_invariant_under_every_displacement_of_the_channel
lineage:
  motivated_by:
  - hawking.joint-j3-s-wave-reduction
  - synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional
  - synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Dated note at the technical level, the formal level and the version kept: the completeness facts cited from memory are now stored theorems. Leon''s decision of 30 December 2026.'
  open_problem: op.helicity-per-boundary-mode
  note: >-
    Filed against op.helicity-per-boundary-mode. The channel-reduction clause of joint J3 for spin 2 is derived
    in the store for both parities on oscillating channels with l >= 2, given two classical facts cited from
    memory in synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional: (C1) the
    completeness of the tensor harmonics with the sufficiency of the axisymmetric representative, and (C2) the
    reachability of the Regge-Wheeler gauge for l >= 2 by a first-order displacement and a local rotation. This
    entity proves (C2) in Gauge Theory Gravity, for a field already written in channel form, with explicit and
    unique gauge changes: given (C1), (C2) holds channel by channel and for every finite sum of channels; for
    the full field it holds given also the convergence of the summed displacement. It is a statement on
    r > 2M: the displacement has the factor 1/f and is not uniform up to the horizon, while the gauge-invariant
    closed forms of clause (6) are what the near-horizon limit can use. Route: the first order of
    clause (e) of the stored definition; the rotation gauge is pointwise algebra (16 = 10 + 6), and the
    displacement acts on the metric change by the Lie derivative of the derived metric, so the seven even and
    three odd channel functions change by the stated formulas and the gauge is reached by solving three (one)
    algebraic equations. Kill conditions registered before computing, none of which fired: (KJB1) the gauge
    change needs a differential equation solved for l >= 2 (it does not: a, b, c and Lambda are algebraic in the
    channel functions and their first derivatives); (KJB2) the displacement is not unique in the channel (it is:
    the map (a, b, c) -> (dj0, dj1, dG) is triangular with diagonal f, -1/f, 2 and dh2 = -r^2 Lambda); (KJB3) the
    stored representative is not reached by one rotation after the displacement (it is, but not by the rotation
    (1/2) g^mu ^ k_mu: the stored even representative is not the symmetric field of its own metric change, its
    wedge being (H1 P/2) gamma_0 gamma_1, so the reaching rotation is (1/2) g^mu ^ (k_mu - k^RW_mu)). The
    condition l >= 2 is sharp: the trace-free angular harmonic vanishes identically on a nonzero solution of the
    Legendre equation exactly for P constant (L = 0) and P proportional to cos theta (L = 2), the regular
    harmonics l = 0, 1 (clause (7)); the hypothesis of (4), (5) is that it is not identically zero. What the result does NOT settle: (C1) itself
    (completeness of the even- and odd-parity tensor harmonics on the sphere for symmetric fields, the absence of
    transverse trace-free tensors on the sphere, and the reduction from (l, m) to the axisymmetric form); the
    convergence of the sum over channels; the current-boson identification and the partial-wave lift of J3,
    which this entity does not touch. Decisions for the maintainer: (1) whether the even-parity clause of J3 is
    now dropped (premise version 5), the channel reduction for spin 2 resting on (C1) and, for the full field,
    on the convergence of the summed displacement; and whether (C2) of the linearised-field entity is marked
    "proved given (C1), channel by channel", with that convergence left open; (2) whether (C1) is
    imported as a Fact: it was not imported here, because no source looked up in this session stated the
    completeness in words (Martel and Poisson 2005 state orthogonality of the harmonics, section III, and
    Thorne 1980, Rev. Mod. Phys. 52, 299, section II.E, orthonormality and the unitarity of the change of basis;
    completeness is cited from memory, for example from Regge and Wheeler 1957 and Zerilli 1970, J. Math. Phys.
    11, 2203, neither read). The spherical-harmonic and Hodge decompositions of the sphere, derived in the store
    (synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness,
    synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived), reduce (C1), apart from the reduction to the axisymmetric
    form, to one fact: the sphere carries no nonzero transverse trace-free symmetric 2-tensor (argued; cited
    from memory as the absence of holomorphic quadratic differentials on the sphere). They are not pinned here; (3) whether the stored entity on the linearised field records a dated note that
    (C2) is proved here. Prior art, not premises, looked up on 4 December 2026 (arXiv gr-qc/0502028, the text
    read through a summarising fetch): K. Martel and E. Poisson, 2005 (reference MartelPoisson2005, appended),
    section IV.A, eqs. (4.6) to (4.9), give the even-parity gauge changes, and section V.A, eqs. (5.5), (5.6),
    the odd-parity ones, with the sentences that for l >= 2 "one can always choose a gauge" with j_a = 0 = G,
    respectively h_2 = 0, and section VIII treats l = 0, 1 with other gauge conditions; their changes agree with
    clause (3) here after their trace-free angular harmonic, their lowered gauge vector and their signature are
    translated (checked by hand for dj1, dG and dK). Regge and Wheeler 1957 (reference ReggeWheeler1957) is the
    origin of the gauge, cited from memory. No novelty is claimed: what is new to the store is the statement in
    the series' variables with the rotation gauge included, the observation that the stored representative needs
    a rotation of its own, uniqueness, the gauge-invariant closed forms, and the exact checks. Ledger:
    transport-absent.
---

## formal
Let $(\hb, \Omega)$ be the Schwarzschild field in the static gauge of Fact \claimref{pairing.imported-schwarzschild-connection-curvature} on $r > 2M$, $f = 1 - 2M/r$, in the notation of Theorem \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional}: physical vectors $g_{\mu} = \hb^{-1}(e_{\mu})$ with $g_{t} = \sqrt f\,\gamma_{0}$, $g_{r} = \gamma_{1}/\sqrt f$, $g_{\vartheta} = r\gamma_{2}$, $g_{\varphi} = r\sin\vartheta\,\gamma_{3}$, reciprocals $g^{\mu}$ (\claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}). A first-order field is $g_{\mu} \mapsto g_{\mu} + \epsilon k_{\mu}$, $\epsilon^{2} = 0$, with $\Omega_{1}$ fixed by the torsion equation; its metric change is $h_{\mu\nu} = g_{\mu} \cdot k_{\nu} + g_{\nu} \cdot k_{\mu}$. The first-order gauge changes of clause (e) of the definition are, for a displacement along $\xi = \xi^{\nu}e_{\nu}$ and a rotation by a bivector field $B$,
\[
k_{\mu} \mapsto k_{\mu} + \xi^{\nu}\partial_{\nu}g_{\mu} + (\partial_{\mu}\xi^{\nu})\,g_{\nu}, \qquad k_{\mu} \mapsto k_{\mu} + g_{\mu} \cdot B .
\]
Let $L$ be a separation constant and $P(\vartheta) \neq 0$ a solution of $P'' + \cot\vartheta\,P' + LP = 0$, $S := \sin\vartheta\,P'$. An \emph{even channel field} is one whose metric change has $h_{tt} = -fH_{0}P$, $h_{tr} = -H_{1}P$, $h_{rr} = -H_{2}P/f$, $h_{t\vartheta} = j_{0}P'$, $h_{r\vartheta} = j_{1}P'$, $h_{\vartheta\vartheta} = -r^{2}(KP + GP'')$, $h_{\varphi\varphi} = -r^{2}\sin^{2}\vartheta\,(KP + G\cot\vartheta\,P')$ and no other components, with seven functions $H_{0}, H_{1}, H_{2}, j_{0}, j_{1}, K, G$ of $(t, r)$; an \emph{odd channel field} one with $h_{t\varphi} = h_{0}S$, $h_{r\varphi} = h_{1}S$, $h_{\vartheta\varphi} = h_{2}(S' - 2\cot\vartheta\,S)$ and no other components. The Regge-Wheeler representatives $k^{\mathrm{RW}}$ are the stored ones: even, $k_{t} = P(-\tfrac12\sqrt f H_{0}\gamma_{0} + \sqrt f H_{1}\gamma_{1})$, $k_{r} = \tfrac12 f^{-1/2}H_{2}P\gamma_{1}$, $k_{\vartheta} = \tfrac12 rKP\gamma_{2}$, $k_{\varphi} = \tfrac12 r\sin\vartheta\,KP\gamma_{3}$; odd, $k_{\varphi} = S(f^{-1/2}h_{0}\gamma_{0} - f^{1/2}h_{1}\gamma_{1})$, the other $k_{\mu}$ zero.
\begin{enumerate}
\item \emph{(Pure gauge; proved.)} The first-order Ricci vectors of both gauge changes vanish on the exterior, for every $\xi$ and $B$.
\item \emph{(The rotation gauge; proved.)} $g^{\mu} \wedge (g_{\mu} \cdot B) = 2B$, so $B \mapsto (g_{\mu} \cdot B)_{\mu}$ is injective, and its image is exactly the first-order fields with zero metric change. Every first-order field is $k_{\mu} = \tfrac12 h_{\nu\mu}\,g^{\nu} + g_{\mu} \cdot B$ with $B = \tfrac12 g^{\mu} \wedge k_{\mu}$, uniquely; two fields with the same metric change differ by the one rotation $\tfrac12 g^{\mu} \wedge (k_{\mu} - k'_{\mu})$.
\item \emph{(Changes of the channel functions; proved.)} The displacement $\xi = aP\,e_{t} + bP\,e_{r} + cP'\,e_{\vartheta}$, $a, b, c$ functions of $(t, r)$, carries an even channel field to one with
\[
\delta H_{0} = -\tfrac{f'}{f}b - 2\partial_{t}a,\quad \delta H_{1} = -f\partial_{r}a + \tfrac1f\partial_{t}b,\quad \delta H_{2} = -\tfrac{f'}{f}b + 2\partial_{r}b,\quad \delta j_{0} = fa - r^{2}\partial_{t}c,\quad \delta j_{1} = -\tfrac bf - r^{2}\partial_{r}c,\quad \delta K = \tfrac{2b}{r},\quad \delta G = 2c ,
\]
and $\xi = \Lambda\,(P'/\sin\vartheta)\,e_{\varphi}$ carries an odd channel field to one with $\delta h_{0} = -r^{2}\partial_{t}\Lambda$, $\delta h_{1} = -r^{2}\partial_{r}\Lambda$, $\delta h_{2} = -r^{2}\Lambda$.
\item \emph{(Even parity, the gauge reached; proved.)} Let $P'' - \cot\vartheta\,P'$ be not identically zero (by (7): every $L$ other than $0, 2$, and every nonconstant $P$ at $L = 0$ or non-multiple of $\cos\vartheta$ at $L = 2$). For every even channel field $k$, in any rotation gauge, the displacement with
\[
c = -\tfrac12 G, \qquad b = f\bigl(j_{1} + \tfrac12 r^{2}\partial_{r}G\bigr), \qquad a = -\tfrac1f\bigl(j_{0} + \tfrac12 r^{2}\partial_{t}G\bigr),
\]
followed by the rotation $B = \tfrac12 g^{\mu} \wedge (k'_{\mu} - k^{\mathrm{RW}}_{\mu})$, $k'$ the displaced field, carries $k$ to the stored even representative with
\begin{align*}
H_{0}^{\mathrm{RW}} &= H_{0} - f'\bigl(j_{1} + \tfrac12 r^{2}\partial_{r}G\bigr) + \tfrac1f\bigl(2\partial_{t}j_{0} + r^{2}\partial_{t}^{2}G\bigr), &
H_{1}^{\mathrm{RW}} &= H_{1} + f\,\partial_{r}\Bigl(\tfrac1f\bigl(j_{0} + \tfrac12 r^{2}\partial_{t}G\bigr)\Bigr) + \partial_{t}j_{1} + \tfrac12 r^{2}\partial_{t}\partial_{r}G, \\
H_{2}^{\mathrm{RW}} &= H_{2} - f'\bigl(j_{1} + \tfrac12 r^{2}\partial_{r}G\bigr) + 2\partial_{r}\Bigl(f\bigl(j_{1} + \tfrac12 r^{2}\partial_{r}G\bigr)\Bigr), &
K^{\mathrm{RW}} &= K + \tfrac{2f}{r}\bigl(j_{1} + \tfrac12 r^{2}\partial_{r}G\bigr).
\end{align*}
No equation is solved: the gauge change and the four functions are algebraic in the channel functions and their derivatives of order at most two. The displacement is the only displacement of the channel that does this, and the rotation is unique. The representative is not the symmetric field of its metric change: $\tfrac12 g^{\mu} \wedge k^{\mathrm{RW}}_{\mu} = \tfrac12 H_{1}P\,\gamma_{0}\gamma_{1}$.
\item \emph{(Odd parity, the gauge reached; proved.)} Let $P'' - \cot\vartheta\,P'$ be not identically zero (by (7): every $L$ other than $0, 2$, and every nonconstant $P$ at $L = 0$ or non-multiple of $\cos\vartheta$ at $L = 2$). For every odd channel field, $\Lambda = h_{2}/r^{2}$ followed by one rotation gives the stored odd representative with $h_{0}^{\mathrm{RW}} = h_{0} - \partial_{t}h_{2}$ and $h_{1}^{\mathrm{RW}} = h_{1} - \partial_{r}h_{2} + \tfrac2r h_{2}$; the displacement and the rotation are unique.
\item \emph{(Gauge-invariant functions; proved.)} The four closed forms of (4) and the two of (5) are unchanged by every displacement of the channel and every rotation; so are the master functions of Theorems \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional} and \claimref{synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations} evaluated on them.
\item \emph{(The low multipoles; proved.)} On a nonzero solution of the Legendre equation, $P'' - \cot\vartheta\,P'$ vanishes identically exactly when $P$ is constant ($L = 0$) or $P$ is a multiple of $\cos\vartheta$ ($L = 2$); otherwise $P'' - \cot\vartheta\,P'$, and hence $P'$, is a nonzero function, which (3) to (5) use. In particular the second-kind solutions at $L = 0$ and $L = 2$ have $P'' - \cot\vartheta\,P' \neq 0$, so the condition $L \notin \{0, 2\}$ is sufficient, not necessary. The vanishing cases are the regular harmonics $\ell = 0$ and $\ell = 1$. There $G$ (even, $\ell = 1$: only $K - G$ is defined) and $h_{2}$ (odd, $\ell = 1$) do not exist, and displacements are left over that keep the representative's form: at $\ell = 1$ one function in each parity ($c$ with $a = r^{2}\partial_{t}c/f$, $b = -fr^{2}\partial_{r}c$; and $\Lambda$), at $\ell = 0$ two ($a$ and $b$). At $\ell \geq 2$ the counts are $16 = 10 + 6$, $10 = 7 + 3$, $7 - 3 = 4$, $3 - 1 = 2$.
\end{enumerate}
\emph{Consequence.} Given the classical fact (C1) of Theorem \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional} (every linearised field is a sum of even and odd channel fields over $(\ell, m)$, and the axisymmetric form of each channel suffices), the fact (C2) of that theorem holds channel by channel and for every finite sum of channels, by the displacements and rotation of (4) and (5); for the full field it holds given also the convergence of the summed displacement. This holds on $r > 2M$: the gauge change is not uniform up to the horizon (the displacement of (4) has the factor $1/f$), while the gauge-invariant closed forms of (6) are what the near-horizon limit can use. So the channel reduction for spin $2$ in joint J3 (\claimref{hawking.joint-j3-s-wave-reduction}), on oscillating channels with $\ell \geq 2$ in the static frame, rests on (C1) and, for the full field, on the convergence of the summed displacement. (C1) is cited from memory and not proved here; the current-boson identification and the partial-wave lift of J3 are not touched. The result is transport-absent.

## technical
The store derives the near-horizon reduction of the linearised gravitational field to two-dimensional channels for both parities, $\ell \geq 2$, on oscillating channels, in the Regge-Wheeler gauge. It rested on two classical facts cited from memory: (C1) completeness of the tensor harmonics, and (C2) that every linearised field can be carried to the Regge-Wheeler gauge. This result proves (C2) in Gauge Theory Gravity for fields already decomposed into channels: so, given (C1), (C2) holds channel by channel and for every finite sum of channels; for the full field it holds given also the convergence of the summed displacement, and it is a statement on $r > 2M$, the gauge change not being uniform up to the horizon. A linearised field changes the sixteen components of the physical vectors; six of them are a local rotation of the frame, removed uniquely by $B = \tfrac12 g^{\mu} \wedge (k_{\mu} - k^{\mathrm{RW}}_{\mu})$, and the other ten are the metric change. A first-order displacement changes the metric by its Lie derivative, which moves the seven even channel functions and the three odd ones by explicit amounts. Setting $G$, $j_{0}$, $j_{1}$ (even) and $h_{2}$ (odd) to zero is three, respectively one, algebraic equations for the displacement, with a unique solution as soon as the trace-free angular harmonic $P'' - \cot\vartheta\,P'$ is not identically zero, which on a nonzero solution of the Legendre equation fails exactly for $P$ constant ($L = 0$) and $P$ proportional to $\cos\vartheta$ ($L = 2$), the regular harmonics $\ell = 0, 1$. The functions of the gauge reached are closed forms in the original ones, hence gauge invariant, so the master functions of the stored channel theorems are gauge-invariant functions of the channel. One point is specific to the frame language: the stored even representative is not the symmetric field of its metric change, so the rotation that reaches it is not the one that symmetrises the field. With this, the spin-2 channel reduction of joint J3 rests on (C1) and, for the full field, on the convergence of the summed displacement; the result does not import (C1), and it does not touch the current-boson identification or the partial-wave lift. Prior art: Regge and Wheeler (1957), cited from memory; Martel and Poisson (2005, sections IV.A and V.A), whose gauge formulas agree with clause (3). Transport-absent.

(30 December 2026.) By now the completeness of the tensor harmonics, the harmonic part of the fact (C1) cited from memory above and at the formal level, is a theorem of the store, clauses (iv) to (vii) of \claimref{synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness}. Its covariance clause, that the first-order equations about the static hole do not depend on $m$ and mix neither degrees nor parities, is argued there and not proved, so what rests on (C1) now rests on that clause alone.

## lay
A small ripple in the gravity of a black hole can be described in many equivalent ways, because relabelling the points of spacetime, or turning the little reference frames attached to each point, changes the description without changing the ripple. Physicists since Regge and Wheeler in 1957 have used one particular description in which the ripple is simplest. The series used that simple description to show that each ripple, near the black hole's horizon, behaves like a wave on a line, and it had assumed, without proof, that every ripple can be put into that simple form.

This result proves it for each angular pattern separately, and for any finite sum of them, in the series' own language for gravity, outside the horizon. Turning the frames is fixed by plain algebra at each point. Relabelling the points is fixed by solving three simple equations, with no differential equation to integrate, and there is only one way to do it. The leftover quantities do not depend on the description at all, so the waves near the horizon are genuine features of the ripple. The method needs the ripple's angular pattern to be at least quadrupolar: for the simplest patterns (spherical and dipole) the simple form does not exist, and indeed those patterns carry no waves.

Two things are still not proved here: that every ripple is a sum of these angular patterns (taken from the textbooks), and that for an infinite sum the relabellings add up to a sensible one. The relabelling also grows without bound at the horizon itself, so near the horizon it is the description-independent quantities that should be used. Nothing here is new to physics; what is new is that the series no longer assumes this step.

## one-liner
For an even or odd gravity channel with $\ell \geq 2$ on the Schwarzschild exterior, one algebraic displacement ($c = -G/2$, $b = f(j_{1} + \tfrac12 r^{2}\partial_{r}G)$, $a = -(j_{0} + \tfrac12 r^{2}\partial_{t}G)/f$; odd $\Lambda = h_{2}/r^{2}$) and one rotation reach the stored Regge-Wheeler representative, uniquely and with gauge-invariant closed forms, on $r > 2M$; so, given (C1), (C2) holds channel by channel and for every finite sum of channels; for the full field it holds given also the convergence of the summed displacement.
