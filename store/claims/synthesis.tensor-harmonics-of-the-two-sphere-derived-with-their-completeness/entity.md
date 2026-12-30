---
id: synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness
kind: claim
version: 1
title: 'The tensor harmonics of the two-sphere, derived with their completeness'
status: proved
region: synthesis
subject: thermality
tags: [classical-theorem, mode-counting]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question whether the harmonic-analysis facts that joint J3 still cites from memory can be derived in geometric algebra from what is stored)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
derivations:
- name: main
  uses:
  - synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1
  - synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_surface_operators_on_trace_free_symmetric_fields
- kind: check
  ref: check.py::check_tensor_harmonics_have_divergence_a_multiple_of_the_vector_harmonics
- kind: check
  ref: check.py::check_tensor_harmonic_norms_and_orthogonality
- kind: check
  ref: check.py::check_green_identity_and_no_degree_one_part_in_the_divergence
- kind: check
  ref: check.py::check_no_transverse_trace_free_polynomial_field
- kind: check
  ref: check.py::check_polynomial_trace_free_fields_are_sums_of_tensor_harmonics
- kind: check
  ref: check.py::check_axisymmetric_harmonic_is_unique_and_its_rotations_span
lineage:
  motivated_by:
  - synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional
  - synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations
  - synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two
  - hawking.joint-j3-s-wave-reduction
extraction:
  open_problem: op.helicity-per-boundary-mode
  note: >-
    Derives, in the real geometric algebra of three dimensions and without import, the fact that the store cites
    from memory as (C1) in synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional@2
    (and through it in synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations
    and synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two): symmetric fields on
    the sphere decompose into even- and odd-parity tensor harmonics, complete in l and m, and the axisymmetric
    representative of each degree suffices. Route: a trace-free tangential symmetric field is a linear map from
    constant vectors c to tangent fields h(c), so the stored surface divergence, curl and quarter turn of tangent
    fields act on it value by value. The stored split of tangent fields is applied twice: once to the divergence
    of h, which the tensor harmonics Z_Y and *Z_Y match because div_S Z_Y = -(l-1)(l+2) grad_S Y; and once to each
    h(c), where a trace-free h with zero divergence gives a tangent field with zero divergence and zero curl,
    which the stored result kills. So the absence of transverse trace-free fields on the sphere, which the
    open-problem record lists as argued and cited from memory, is a corollary of clause (iii) of the stored Hodge
    result, with no Weitzenbock identity and no count of holomorphic differentials. Completeness in L2 follows
    from the stored density of polynomials, the smooth split from the stored rapid decay of harmonic
    coefficients. The clause on the axisymmetric representative is proved in its harmonic-analysis part (the
    harmonics of degree l invariant about an axis form a line, their rotated copies span H_l, and the
    constructions commute with rotations); its use for the linearised equations needs their covariance under
    rotations about the centre, which is argued from the gauge freedoms of the stored definition of a
    gravitational field and is not proved here; that the two parities do not mix needs covariance under
    reflections as well, or the stored closed forms, and is argued. No premise of the series and no import. Analytic background
    used and not reproved, all of it already background of the two premises: the divergence theorem on a ball and
    a shell, the rotation invariance of the area measure, termwise differentiation of uniformly convergent
    series. Kill conditions registered before computing, none fired: (TH1) div_S Z_Y is not
    -(l-1)(l+2) grad_S Y on some harmonic of degree at most 4; (TH2) a nonzero polynomial trace-free tangential
    symmetric field of low degree has zero divergence, or is not Z_p + *Z_q; (TH3) completeness needs an analytic
    fact the store does not hold; (TH4) the store's use of (C1) needs a clause this route does not reach (it
    does: the rotation covariance of the linearised equations, named above). Prior art, cited from memory and not
    looked up: T. Regge and J. A. Wheeler (1957) and F. J. Zerilli (1970) for the tensor harmonics; J. W. York
    (1973) for the transverse trace-free decomposition; the vanishing of transverse trace-free fields on the
    sphere is usually obtained from the absence of holomorphic quadratic differentials in genus zero.
    Decisions for the maintainer: (1) repoint (C1) of the three spin-2 results to this result by dated notes, the
    covariance clause stated as argued; (2) reword joint J3 where it says that (C1) is cited; (3) the convergence
    of the summed Regge-Wheeler displacement stays open and is not touched here. Ledger: transport-absent.
---

## formal
Notation of Theorems \claimref{synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness} and \claimref{synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived}: $x$, $\nabla$, $E = x \cdot \nabla$, $\mathcal{H}_{\ell}$, $S^{2}$, $\sigma$; $P(a) = x \cdot (x \wedge a)$ the tangential projection on $S^{2}$; $\nabla_{S}$, $\mathrm{div}_{S}$, $\mathrm{curl}_{S}$, $\Delta_{S}$ and the quarter turn $\star b = b\,(I_{3}x)$ of tangent fields. A \emph{tangential symmetric field} on $S^{2}$ is a function $h$ on $S^{2}$ whose value at $x$ is a linear map $c \mapsto h(c)$ of the vectors of $\Cl(3,0)$ with $x \cdot h(c) = 0$, $h(x) = 0$ and $a \cdot h(b) = b \cdot h(a)$; it is smooth when the $e_{j} \cdot h(e_{i})$ are. Put $\tr h = \sum_{i}e_{i} \cdot h(e_{i})$, $\langle h, k\rangle = \sum_{i}h(e_{i}) \cdot k(e_{i})$, and for smooth $h$ and a smooth function $f$
\[
\mathrm{div}_{S}\,h = \sum_{i}e_{i}\,\mathrm{div}_{S}(h(e_{i})) + x\,\tr h, \qquad (\star h)(c) = \star(h(c)), \qquad \mathrm{Hess}_{S}f\,(c) = P\bigl((P(c) \cdot \nabla)G\bigr), \qquad Z_{f} = 2\,\mathrm{Hess}_{S}f - (\Delta_{S}f)\,P,
\]
with $G$ a smooth extension of $\nabla_{S}f$. Let $c_{\ell} = 2(\ell - 1)\ell(\ell + 1)(\ell + 2)$.
\begin{enumerate}
\item[(i)] \emph{(The operators; proved.)} $\mathrm{div}_{S}\,h$ is a tangent field, and $\mathrm{div}_{S}(h(c)) = c \cdot \mathrm{div}_{S}\,h - (c \cdot x)\tr h$ for a constant vector $c$. $\mathrm{Hess}_{S}f$ does not depend on the extension and is a tangential symmetric field of trace $\Delta_{S}f$; $Z_{f}$ is trace-free. If $h$ is trace-free, then $\star h$ is a trace-free tangential symmetric field, $(\star h)(c) = -h(\star P(c))$, $\star\star h = -h$, $\langle\star h, \star k\rangle = \langle h, k\rangle$, $\langle h, \star k\rangle = -\langle\star h, k\rangle$, and $\mathrm{div}_{S}(\star h) = \star\,\mathrm{div}_{S}\,h$.
\item[(ii)] \emph{(Green; proved.)} For $h$ smooth and trace-free and $f$ smooth, $\int_{S^{2}}\langle h, Z_{f}\rangle\,d\sigma = -2\int_{S^{2}}(\mathrm{div}_{S}\,h) \cdot \nabla_{S}f\,d\sigma$ and $\int_{S^{2}}\langle h, \star Z_{f}\rangle\,d\sigma = -2\int_{S^{2}}(\mathrm{div}_{S}\,h) \cdot \star\nabla_{S}f\,d\sigma$; and $\int_{S^{2}}(\mathrm{div}_{S}\,h) \cdot \nabla_{S}Y\,d\sigma = \int_{S^{2}}(\mathrm{div}_{S}\,h) \cdot \star\nabla_{S}Y\,d\sigma = 0$ for $Y \in \mathcal{H}_{1}$.
\item[(iii)] \emph{(Tensor harmonics; proved.)} For $Y \in \mathcal{H}_{\ell}$, $Z_{Y}(c) = 2P\bigl((P(c) \cdot \nabla)\nabla Y\bigr) + \ell(\ell - 1)\,Y\,P(c)$, which vanishes for $\ell \le 1$, and
\[
\mathrm{div}_{S}\,Z_{Y} = -(\ell - 1)(\ell + 2)\,\nabla_{S}Y, \qquad \mathrm{div}_{S}\,\star Z_{Y} = -(\ell - 1)(\ell + 2)\,\star\nabla_{S}Y .
\]
For $Y \in \mathcal{H}_{\ell}$, $Y' \in \mathcal{H}_{\ell'}$: $\int\langle Z_{Y}, Z_{Y'}\rangle\,d\sigma = \int\langle\star Z_{Y}, \star Z_{Y'}\rangle\,d\sigma = c_{\ell}\int YY'\,d\sigma$ and $\int\langle Z_{Y}, \star Z_{Y'}\rangle\,d\sigma = 0$.
\item[(iv)] \emph{(No transverse trace-free fields; proved.)} A smooth trace-free tangential symmetric field with $\mathrm{div}_{S}\,h = 0$ is zero: for every constant $c$ the tangent field $h(c)$ has $\mathrm{div}_{S}(h(c)) = c \cdot \mathrm{div}_{S}\,h = 0$ and $\mathrm{curl}_{S}(h(c)) = -c \cdot \star\,\mathrm{div}_{S}\,h = 0$, so it vanishes by clause (iii) of the cited theorem on tangent fields.
\item[(v)] \emph{(Polynomial fields; proved.)} If the components of a trace-free tangential symmetric field $h$ are restrictions of polynomials of degree at most $N$, then $h = Z_{p} + \star Z_{q}$ for unique $p, q \in \bigoplus_{2 \le \ell \le N + 2}\mathcal{H}_{\ell}(S^{2})$: with $\mathrm{div}_{S}\,h = \nabla_{S}a + \star\nabla_{S}b$ the split of the cited theorem, $p = -\sum_{\ell \ge 2}a_{\ell}/((\ell - 1)(\ell + 2))$ and $q = -\sum_{\ell \ge 2}b_{\ell}/((\ell - 1)(\ell + 2))$, the components of $a$, $b$ in $\mathcal{H}_{1}(S^{2})$ being zero.
\item[(vi)] \emph{(The smooth split; proved.)} Every smooth trace-free tangential symmetric field is $Z_{p} + \star Z_{q}$ with $p, q$ smooth, unique up to the addition of members of $\mathcal{H}_{0}(S^{2}) \oplus \mathcal{H}_{1}(S^{2})$, and the two parts are orthogonal in $L^{2}$.
\item[(vii)] \emph{(The channel basis; proved.)} For $\ell \ge 2$ let $\{Y_{\ell m}\}_{m}$ be a basis of $\mathcal{H}_{\ell}(S^{2})$ orthonormal for $\int\cdot\,d\sigma$. The fields $c_{\ell}^{-1/2}Z_{Y_{\ell m}}$ and $c_{\ell}^{-1/2}\star Z_{Y_{\ell m}}$, $\ell \ge 2$, are an orthonormal basis of the real Hilbert space of square-integrable trace-free tangential symmetric fields, with inner product $\int\langle h, k\rangle\,d\sigma$. A square-integrable tangential symmetric field is $\tfrac12(\tr h)P$ plus a trace-free one, orthogonally; and a square-integrable symmetric field $H$ of linear maps of the vectors is, uniquely and orthogonally, $H(c) = s\,(c \cdot x)\,x + (c \cdot x)\,b + (c \cdot b)\,x + \tfrac12 t\,P(c) + h(c)$ with $s$, $t$ functions, $b$ a tangent field and $h$ trace-free, tangential and symmetric. So a symmetric field on the sphere has, for each $\ell \ge 2$ and $m$, three even-parity functions ($s$, $t$ and the gradient part of $b$) and one even-parity tensor channel $Z_{Y_{\ell m}}$, and one odd-parity vector channel and one odd-parity tensor channel $\star Z_{Y_{\ell m}}$; with the components of a spacetime symmetric field along time (one function, and one vector field of space, which on the sphere is a function and a tangent field) the count per $(\ell, m)$ is seven even-parity and three odd-parity coefficients.
\item[(viii)] \emph{(The axisymmetric representative; the harmonic analysis proved, its use argued.)} The members of $\mathcal{H}_{\ell}$ invariant under the rotations about $e_{3}$ form a line, spanned by the $\mathsf{Z}_{\ell}$ with $\int Y\mathsf{Z}_{\ell}\,d\sigma = Y(e_{3})$ for all $Y \in \mathcal{H}_{\ell}$, and every $Y \in \mathcal{H}_{\ell}$ is a finite sum of rotated copies $x \mapsto \mathsf{Z}_{\ell}(\tilde{R}xR)$, $R$ rotors. For a rotor $R$ and $Y^{R}(x) = Y(\tilde{R}xR)$: $\nabla_{S}Y^{R}(x) = R\,(\nabla_{S}Y)(\tilde{R}xR)\,\tilde{R}$, $\star\nabla_{S}Y^{R}(x) = R\,(\star\nabla_{S}Y)(\tilde{R}xR)\,\tilde{R}$, $Z_{Y^{R}}(c)(x) = R\,Z_{Y}(\tilde{R}cR)(\tilde{R}xR)\,\tilde{R}$, and likewise for $\star Z$. Hence a channel field built from $Y \in \mathcal{H}_{\ell}$ with given coefficient functions of the other variables is a finite sum of rotated copies of the channel field built from $\mathsf{Z}_{\ell}$ with the same coefficient functions. \emph{Reading (argued).} The field equations of a gravitational field are covariant under displacements and rotation-gauge changes (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}, (e) and (f)), and the static Schwarzschild field is carried to itself by a rotation of flat space about the centre followed by the matching rotation gauge; so the first-order equations of a channel hold for $Y$ if they hold for $\mathsf{Z}_{\ell}$ with the same coefficient functions. That is the clause of (C1) that the radial equations do not depend on $m$. The use of (C1) needs also that each channel part of a solution is itself a solution. That the equations do not couple different degrees follows from the same covariance; that they do not couple the two parities needs covariance under reflections as well, since rotations do not separate $Z_{Y}$ from $\star Z_{Y}$, which transform alike, or the stored closed forms of the two parities (argued). None of these covariance statements is proved here.
\end{enumerate}
Clauses (iv) to (vii) are the completeness of the tensor harmonics: the fact (C1) of Theorem \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional}, in its harmonic-analysis content; that the channels and the two parities do not mix in the first-order equations, and that the radial equations do not depend on $m$, stay argued. This is classical (T. Regge and J. A. Wheeler; F. J. Zerilli; J. W. York; cited from memory), derived here without import. The analytic inputs are those of the two cited theorems. Transport-absent.

## technical
A symmetric trace-free field on the sphere, the angular part of a gravitational wave, is handled as a linear map that sends each constant vector $c$ of space to a tangent field $h(c)$. The stored surface operators of tangent fields then act on it value by value: its divergence is $\sum_{i}e_{i}\,\mathrm{div}_{S}(h(e_{i}))$ plus a trace term, and its quarter turn is the quarter turn of each $h(c)$. For a trace-free field the quarter turn is again symmetric and trace-free, because a symmetric trace-free map of a plane is a combination of reflections $a \mapsto uau$ and these anticommute with the plane's bivector; and the divergence of the quarter-turned field is the quarter turn of the divergence.

The tensor harmonics are $Z_{Y} = 2\,\mathrm{Hess}_{S}Y - (\Delta_{S}Y)P$ and $\star Z_{Y}$, for $Y$ a spherical harmonic of degree $\ell \ge 2$. A short computation with homogeneous polynomials gives $\mathrm{div}_{S}Z_{Y} = -(\ell - 1)(\ell + 2)\nabla_{S}Y$, a multiple of the vector harmonic that vanishes only at $\ell = 1$, and Green's identity then gives the norms $2(\ell - 1)\ell(\ell + 1)(\ell + 2)$ and the orthogonality of the two parities.

The stored split of tangent fields is used twice. First on the divergence of a given $h$: it is a gradient plus a quarter-turned gradient, with no part of degree one, so a combination of tensor harmonics has the same divergence. Second on the remainder, which is trace-free with zero divergence: each of its values on a constant vector is a tangent field with zero divergence and, through the quarter turn, zero curl, and the stored theorem says such a field vanishes. So the sphere has no transverse trace-free fields, and every polynomial, smooth or square-integrable trace-free field is a sum of tensor harmonics. With the stored expansions of functions and tangent fields this gives the full list of channels of a symmetric field: seven even-parity and three odd-parity coefficients for each $\ell \ge 2$ and $m$.

That the radial equations do not depend on $m$ rests on two things. The harmonic analysis is proved here: the harmonics of degree $\ell$ symmetric about an axis form a line, their rotated copies span all harmonics of that degree, and the constructions commute with rotations. The physics, that the first-order equations about the static hole are carried to themselves by rotations, so that they neither depend on $m$ nor couple different degrees, is argued from the gauge covariance of the stored definition and is not proved in this result; that they do not couple the two parities needs reflections as well, which rotations do not supply, and is argued too. Transport-absent.

## lay
A gravitational wave near a black hole is described, on each sphere around the hole, by a pattern of stretching and squeezing: at each point a direction of stretch and a strength. Such patterns can be built from a standard list, the tensor harmonics, two families for each of the spherical harmonics from the second level up, and the store had quoted from memory that the list is complete. Here that is proved from two results the store already holds: the complete list of ordinary patterns, and the fact that every flow on a sphere is a downhill part plus a circulating part. The key step is that a stretching pattern with no net pull anywhere must vanish on a sphere. It follows in three lines: probing the pattern with any fixed direction in space gives a flow with no sources and no circulation, and the store already proves that such a flow on a sphere is zero.

## one-liner
Trace-free symmetric tangential fields on the two-sphere, as maps from constant vectors to tangent fields: $Z_{Y} = 2\,\mathrm{Hess}_{S}Y - (\Delta_{S}Y)P$ has $\mathrm{div}_{S}Z_{Y} = -(\ell - 1)(\ell + 2)\nabla_{S}Y$ and norm $2(\ell - 1)\ell(\ell + 1)(\ell + 2)$; a transverse trace-free field vanishes, by the stored absence of harmonic tangent fields applied to each $h(c)$; so $Z_{Y_{\ell m}}$, $\star Z_{Y_{\ell m}}$, $\ell \ge 2$, are an orthogonal basis: the harmonic-analysis part of (C1) derived; its covariance clause (no dependence on $m$, no mixing of channels or parities) argued.
