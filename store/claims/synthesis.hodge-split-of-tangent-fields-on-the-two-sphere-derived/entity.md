---
id: synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived
kind: claim
version: 1
title: 'The Hodge split of tangent fields on the two-sphere, derived'
status: proved
region: synthesis
subject: thermality
tags: [classical-theorem, mode-counting]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question whether the imported harmonic-analysis Facts can be derived in geometric algebra instead of imported)
- name: Claude Opus 5.5
  role: proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
derivations:
- name: main
  uses:
  - synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_surface_operators_do_not_depend_on_the_extension
- kind: check
  ref: check.py::check_sphere_laplacian_is_the_angular_part_of_grad_squared
- kind: check
  ref: check.py::check_quarter_turn_exchanges_divergence_and_curl
- kind: check
  ref: check.py::check_green_identities_and_channel_norms
- kind: check
  ref: check.py::check_degree_minus_one_extension_of_a_tangent_field
- kind: check
  ref: check.py::check_no_nonzero_polynomial_tangent_field_has_zero_divergence_and_curl
- kind: check
  ref: check.py::check_polynomial_tangent_fields_split_into_gradient_and_quarter_turned_gradient
- kind: check
  ref: check.py::check_orthonormal_sum_of_squares_is_constant_and_gradient_norm
lineage:
  motivated_by:
  - synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional
  - synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres
extraction:
  open_problem: op.helicity-per-boundary-mode
  note: >-
    Derives, in the real geometric algebra of three dimensions and without importing it, the content of the standard theorem
    (F. W. Warner, Foundations of Differentiable Manifolds and Lie
    Groups, 6.8 and 6.11) as the store uses it, on the two-sphere for one-forms read as tangent fields: in
    synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon@1, clause (vii) (every smooth tangent
    field is grad_S p + *grad_S q, no harmonic one-forms, and the normalised gradient and quarter-turned gradient
    channels are an orthonormal basis of the square-integrable tangent fields), and as the input (C2) cited from
    memory by synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2. Route: the
    surface derivative, divergence and curl are the grade-0 and grade-3 parts of the vector derivative of any
    extension, the quarter turn is right multiplication by the tangent-plane bivector I3 x, and it exchanges
    divergence and curl; the absence of harmonic tangent fields is proved without simple connectivity, by showing
    that the degree -1 homogeneous extension of a divergence-free curl-free tangent field has zero vector
    derivative, hence harmonic components, which the polar form of the Laplacian (k(k+1) = 0 at k = -1) forces to
    be constant; the split of polynomial tangent fields is then algebra (solve Delta_S on each H_l), the smooth
    split follows from the rapid decay of harmonic coefficients with a pointwise bound from the rotation-invariant
    sum of squares, and the orthonormal basis from the completeness of the scalar harmonics. Related stored result, not a premise: synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres
    (at n = 2 the exact and co-exact eigenvalues l(l + 1), without completeness or the absence of harmonic one-forms).
    Premise: the derived
    synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1 (no import). Analytic
    background used and not reproved: the divergence theorem on a ball and on a spherical shell, integration in
    polar form, the rotation invariance of sigma (from that of volume), termwise differentiation of uniformly
    convergent series. Not derived: Warner's theorem on a general
    compact manifold and in every degree; on the two-sphere the degrees 0 and 2 reduce to clause (v)'s statement
    for functions, which is included. Kill conditions registered before computing, none fired: (DH3) the curl of
    the degree -1 extension keeps an x^b term, or a nonzero polynomial tangent field with zero div_S and curl_S
    exists; (DH4) some polynomial tangent field is not grad_S p + *grad_S q with polynomial p, q; (DH5) the store's
    users need a clause these routes cannot reach. Decisions for the maintainer: (1) repoint clause (vii) of
    synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (Hodge split, no harmonic one-forms,
    orthonormal basis) and (C2) of synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional
    to this result, and the corresponding reference in the note of
    synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two; (2) whether the imported Fact is then kept as prior art or retired. Ledger: transport-absent.
---

## formal
With the notation of Theorem \claimref{synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness} ($x$, $\nabla$, $E = x \cdot \nabla$, $\mathcal{H}_{\ell}$, $S^{2}$, $\sigma$) and $I_{3} = e_{1}e_{2}e_{3}$, a \emph{tangent field} on $S^{2}$ is a vector-valued function $b$ with $x \cdot b = 0$. For a smooth function $f$ and a smooth tangent field $b$ on $S^{2}$, with smooth extensions $F$ and $B$ to a neighbourhood, define on $S^{2}$
\[
\nabla_{S}f = x \cdot (x \wedge \nabla F), \quad \mathrm{div}_{S}\,b = \langle\nabla B\rangle_{0} - x \cdot ((x \cdot \nabla)B), \quad x \wedge (\nabla \wedge B) = (\mathrm{curl}_{S}\,b)\,I_{3}, \quad \star b = b \cdot (I_{3}x),
\]
and $\Delta_{S}f = \mathrm{div}_{S}\nabla_{S}f$.
\begin{enumerate}
\item[(i)] \emph{(Surface operators; proved.)} $\nabla_{S}f$, $\mathrm{div}_{S}\,b$ and $\mathrm{curl}_{S}\,b$ do not depend on the extensions; $\Delta_{S}f = \nabla^{2}F - E^{2}F - EF$ on $S^{2}$; $\star b = b\,(I_{3}x)$ is the rotation of $b$ by a right angle in the tangent plane, with $\star\star b = -b$; $\mathrm{curl}_{S}\,b = -\mathrm{div}_{S}\star b$; $\mathrm{curl}_{S}\nabla_{S}f = 0$, $\mathrm{div}_{S}\star\nabla_{S}f = 0$, $\mathrm{curl}_{S}\star\nabla_{S}f = \Delta_{S}f$; and $\Delta_{S}Y = -\ell(\ell + 1)Y$ for $Y \in \mathcal{H}_{\ell}$.
\item[(ii)] \emph{(Green; proved.)} $\int_{S^{2}}\mathrm{div}_{S}\,b\,d\sigma = 0$ and $\int_{S^{2}}(\nabla_{S}f) \cdot b\,d\sigma = -\int_{S^{2}}f\,\mathrm{div}_{S}\,b\,d\sigma$; so $\int(\nabla_{S}f) \cdot (\star\nabla_{S}g)\,d\sigma = 0$, and for $Y \in \mathcal{H}_{\ell}$, $Y' \in \mathcal{H}_{\ell'}$, $\int(\nabla_{S}Y) \cdot (\nabla_{S}Y')\,d\sigma = \int(\star\nabla_{S}Y) \cdot (\star\nabla_{S}Y')\,d\sigma = \ell(\ell + 1)\int YY'\,d\sigma$.
\item[(iii)] \emph{(No harmonic tangent fields; proved.)} A smooth tangent field with $\mathrm{div}_{S}\,b = 0$ and $\mathrm{curl}_{S}\,b = 0$ is zero.
\item[(iv)] \emph{(The split of polynomial fields; proved.)} If the components of a tangent field $b$ are restrictions of polynomials of degree at most $N$, then $b = \nabla_{S}p + \star\nabla_{S}q$ for unique $p, q \in \bigoplus_{1 \le \ell \le N+1}\mathcal{H}_{\ell}(S^{2})$, namely $p = -\sum_{\ell}(\mathrm{div}_{S}\,b)_{\ell}/(\ell(\ell + 1))$ and $q = -\sum_{\ell}(\mathrm{curl}_{S}\,b)_{\ell}/(\ell(\ell + 1))$, with $(\cdot)_{\ell}$ the component in $\mathcal{H}_{\ell}(S^{2})$.
\item[(v)] \emph{(The smooth split; proved.)} Every smooth tangent field is $\nabla_{S}p + \star\nabla_{S}q$ with $p, q$ smooth, unique up to additive constants, and the two parts are orthogonal in $L^{2}$; every smooth function of mean zero is $\Delta_{S}g$ for a smooth $g$.
\item[(vi)] \emph{(The channel basis; proved.)} For $\ell \ge 1$ let $\{Y_{\ell m}\}_{m}$ be a basis of $\mathcal{H}_{\ell}(S^{2})$ orthonormal for $\int\cdot\,d\sigma$. The fields $(\ell(\ell + 1))^{-1/2}\nabla_{S}Y_{\ell m}$ and $(\ell(\ell + 1))^{-1/2}\star\nabla_{S}Y_{\ell m}$, $\ell \ge 1$, are an orthonormal basis of the real Hilbert space of square-integrable tangent fields on $S^{2}$, with inner product $\int a \cdot b\,d\sigma$.
\end{enumerate}
This is the content of the Hodge decomposition theorem (F. W. Warner, Foundations of Differentiable Manifolds and Lie Groups, 6.8 and 6.11) that the store uses (degree one on the two-sphere, where the exact forms are the $\nabla_{S}p$, the co-exact forms the $\star\nabla_{S}q$ and the harmonic forms vanish), derived here without import. Transport-absent.

## technical
On the unit sphere the surface gradient, divergence and curl are read off the vector derivative of any extension: the gradient is the tangential projection $x \cdot (x \wedge \nabla F)$, the divergence the scalar part of $\nabla B$ less its radial derivative, and the curl the $I_{3}$ coefficient of $x \wedge \nabla \wedge B$. The quarter turn $\star b = b\,I_{3}x$ is multiplication by the tangent plane's bivector, which squares to $-1$; it turns divergence into minus curl. A tangent field with no divergence and no curl vanishes: extended homogeneously of degree $-1$ off the sphere it has zero vector derivative in space, so its components are harmonic, and the polar form of the Laplacian at degree $-1$ leaves only the sphere's Laplacian, which forces them to be constant; a constant field tangent everywhere is zero. With the Laplacian acting as $-\ell(\ell + 1)$ on the harmonics of degree $\ell$, every polynomial tangent field is then exactly a gradient plus a quarter-turned gradient of finite sums of harmonics, every smooth one is too with smooth potentials (the harmonic coefficients of smooth functions decay fast enough to sum with all derivatives), and the normalised gradient and quarter-turned gradient channels form an orthonormal basis of the square-integrable tangent fields, with norms $\ell(\ell + 1)$ before normalisation. These are the even-parity and odd-parity vector partial waves. Transport-absent.

## lay
A flow pattern drawn on a sphere splits in exactly one way into a part that runs downhill on some landscape and a part that circulates around peaks, with nothing left over, because a sphere has no holes. The store had taken this from a textbook theorem about general curved spaces. Here it is proved directly for the sphere, by algebra with the position vector and the sphere's own rotation in each tangent plane, and the downhill and circulating pieces of each spherical pattern are shown to give a complete list of the vector patterns on the sphere, the ones that light near a black hole is broken into.

## one-liner
On the two-sphere every smooth tangent field is $\nabla_{S}p + \star\nabla_{S}q$ with $p, q$ smooth and unique up to constants, $\star b = b\,I_{3}x$, there are no harmonic tangent fields, and the normalised channels $\nabla_{S}Y_{\ell m}$, $\star\nabla_{S}Y_{\ell m}$ are an orthonormal basis of the square-integrable tangent fields: derived, not imported.
