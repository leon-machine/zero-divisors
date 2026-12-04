---
id: synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness
kind: claim
version: 1
title: 'The spherical harmonics of the two-sphere, derived with their completeness'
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
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_fischer_pairing_makes_multiplication_by_q_adjoint_to_the_laplacian
- kind: check
  ref: check.py::check_harmonic_space_of_degree_m_has_dimension_2m_plus_1
- kind: check
  ref: check.py::check_sphere_mean_is_the_iterated_laplacian_over_odd_factorial
- kind: check
  ref: check.py::check_harmonics_of_different_degree_are_orthogonal_on_the_sphere
- kind: check
  ref: check.py::check_restricted_polynomials_to_degree_m_are_the_harmonics_to_degree_m
lineage:
  motivated_by:
  - synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional
  - synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres
  - synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials
extraction:
  open_problem: op.helicity-per-boundary-mode
  note: >-
    Derives, in the real geometric algebra of three dimensions and without importing it, the content of the standard theorem
    (S. Axler, P. Bourdon and W. Ramey, Harmonic
    Function Theory, 2nd ed., Prop. 5.8, Prop. 5.9, Thm. 5.12, in its case n = 3 for real functions) as the store
    uses it: in synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon@1, clause (v) (expansion
    of a smooth horizon datum in real harmonics, 2l + 1 per degree, with Parseval) and clause (vii) (expansion of
    smooth functions on the sphere), and as the scalar half of the input (C1) cited from memory by
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2. Route: the Fischer
    pairing p(grad)q, for which multiplication by Q(x) is adjoint to the Laplacian, gives the split of the
    homogeneous polynomials and the dimension 2m + 1 by linear algebra alone; the sphere mean of a homogeneous
    polynomial of degree 2j is (grad^2)^j p/(2j+1)! (proved from the divergence theorem on the ball), which turns
    orthogonality on the sphere into a statement about the Fischer pairing; completeness is proved in the proof
    text from the Weierstrass approximation theorem (proved there with a Landau kernel) and the density of
    continuous functions in L2 of the area measure (proved there from the regularity of a finite Borel measure on
    a metric space). Analytic background used and not reproved: the divergence theorem on a ball, integration in
    polar form, and the construction of the Lebesgue integral (simple functions are dense in L2). Nothing is
    imported and no premise is used. Kill conditions registered before computing, none fired: (DH1) the Fischer
    split or dim H_m = 2m + 1 fails for some m <= 7; (DH2) the iterated-Laplacian sphere mean disagrees with the
    monomial moments, or harmonics of different degree fail to be orthogonal. Prior art, cited from memory and not
    looked up: E. Fischer (1917) for the pairing; P. Pizzetti (1909) for the sphere mean; E. Landau (1908) for the
    kernel proof of the Weierstrass theorem. Related stored results, not premises:
    synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres (at n = 2 the multiplicity 2l + 1 and
    eigenvalue l(l + 1), without completeness) and synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials
    (the monogenic Fischer decomposition, in another dimension). Decisions for the maintainer: (1) repoint clause (v) and the scalar
    expansions of clause (vii) of synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon from
    the imported Fact to this result, and the scalar part of (C1) of
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional likewise, and the reference to the
    imported Fact for (C1) in the note of synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two; (2) whether the
    imported Fact is then kept as prior art or retired. Ledger: transport-absent.
---

## formal
Let $x = x_{1}e_{1} + x_{2}e_{2} + x_{3}e_{3}$ be the position vector of $\Cl(3,0)$, $\nabla = e_{1}\partial_{1} + e_{2}\partial_{2} + e_{3}\partial_{3}$ its vector derivative, $\nabla^{2} = \nabla\nabla$ the Laplacian and $E = x \cdot \nabla$; $Q(x) = x^{2}$. Let $\mathcal{P}_{m}$ be the real homogeneous polynomials of degree $m$ in the components of $x$, $\mathcal{H}_{m} = \{p \in \mathcal{P}_{m} : \nabla^{2}p = 0\}$, and for $p, q \in \mathcal{P}_{m}$ let $\langle p, q\rangle_{F} = p(\nabla)q$ (the Fischer pairing: each $x_{i}$ in $p$ replaced by $\partial_{i}$). Let $S^{2} = \{x : Q(x) = 1\}$ with its area measure $\sigma$ ($\sigma(A) = 3\,\mathrm{vol}\{tx : 0 < t \le 1,\ x \in A\}$, $\sigma(S^{2}) = 4\pi$), and $\mathrm{av}(f) = \tfrac{1}{4\pi}\int_{S^{2}} f\,d\sigma$.
\begin{enumerate}
\item[(i)] \emph{(The Fischer split; proved.)} $\langle\cdot,\cdot\rangle_{F}$ is symmetric and positive definite on $\mathcal{P}_{m}$, and $\langle Q(x)p, q\rangle_{F} = \langle p, \nabla^{2}q\rangle_{F}$ for $p \in \mathcal{P}_{m-2}$, $q \in \mathcal{P}_{m}$. Hence $\mathcal{P}_{m} = \mathcal{H}_{m} \oplus Q(x)\mathcal{P}_{m-2}$, orthogonally for the Fischer pairing; $\nabla^{2}$ maps $\mathcal{P}_{m}$ onto $\mathcal{P}_{m-2}$; $\dim\mathcal{H}_{m} = 2m + 1$; and $\mathcal{P}_{m} = \bigoplus_{k \le m/2}Q(x)^{k}\mathcal{H}_{m-2k}$.
\item[(ii)] \emph{(Restriction to the sphere; proved.)} Restriction to $S^{2}$ is injective on $\mathcal{H}_{m}$; write $\mathcal{H}_{m}(S^{2})$ for the restrictions, of dimension $2m + 1$. The restrictions of the polynomials of degree at most $m$ are exactly $\bigoplus_{\ell \le m}\mathcal{H}_{\ell}(S^{2})$, of dimension $(m + 1)^{2}$. Each rotation $x \mapsto Rx\tilde R$ ($R\tilde R = 1$) maps every $\mathcal{H}_{\ell}$ onto itself.
\item[(iii)] \emph{(The sphere mean; proved.)} For $p \in \mathcal{P}_{2j}$, $\mathrm{av}(p) = (\nabla^{2})^{j}p/(2j + 1)!$, and $\mathrm{av}(p) = 0$ for $p$ of odd degree; in particular $\mathrm{av}(x_{1}^{a_{1}}x_{2}^{a_{2}}x_{3}^{a_{3}}) = \prod_{i}(a_{i} - 1)!!/(a_{1} + a_{2} + a_{3} + 1)!!$ when every $a_{i}$ is even.
\item[(iv)] \emph{(Orthogonality; proved.)} If $p \in \mathcal{P}_{k}$, $q \in \mathcal{H}_{m}$ and $k < m$, then $\int_{S^{2}}pq\,d\sigma = 0$. So $\mathcal{H}_{\ell}(S^{2})$ and $\mathcal{H}_{\ell'}(S^{2})$ are orthogonal in $L^{2}(S^{2}, \sigma)$ for $\ell \ne \ell'$, and the sum in (ii) is orthogonal.
\item[(v)] \emph{(Completeness; proved.)} The finite sums of spherical harmonics are dense in the continuous functions on $S^{2}$ for the supremum norm, and in the real space $L^{2}(S^{2}, \sigma)$. Hence $L^{2}(S^{2}, \sigma)$ is the Hilbert direct sum of the $\mathcal{H}_{\ell}(S^{2})$, $\ell = 0, 1, 2, \dots$: every $f \in L^{2}$ is the $L^{2}$-convergent sum of its orthogonal projections $f_{\ell} \in \mathcal{H}_{\ell}(S^{2})$, and $\int f^{2}\,d\sigma = \sum_{\ell}\int f_{\ell}^{2}\,d\sigma$.
\end{enumerate}
This is the content of the standard theorem (S. Axler, P. Bourdon and W. Ramey, Harmonic Function Theory, Prop. 5.8, Prop. 5.9 and Thm. 5.12, in the case $n = 3$, for real functions), derived here without import. Transport-absent.

## technical
The spherical harmonics of degree $m$ are the harmonic homogeneous polynomials of degree $m$ in the components of the position vector, restricted to the unit sphere. Pairing two polynomials by letting one act on the other as a differential operator (the Fischer pairing) is a positive inner product for which multiplication by $Q(x) = x^{2}$ and the Laplacian $\nabla^{2} = \nabla\nabla$ are adjoint; so the harmonic polynomials are the orthogonal complement of the multiples of $Q(x)$, every homogeneous polynomial is a harmonic one plus $Q(x)$ times one of lower degree, and the harmonics of degree $m$ form a space of dimension $2m + 1$, by linear algebra alone. On the sphere $Q(x) = 1$, so every polynomial restricts to a finite sum of harmonics. The mean over the sphere of a homogeneous polynomial of degree $2j$ is $(\nabla^{2})^{j}p/(2j + 1)!$, which makes the sphere's inner product on polynomials algebraic and gives the orthogonality of harmonics of different degrees from the Fischer split. Besides the sphere-mean formula (divergence theorem and polar integration), the analytic step is completeness, which follows from the Weierstrass approximation theorem and the density of continuous functions among square-integrable ones, both proved in the proof. Transport-absent: this is classical harmonic analysis written in the vector algebra of space.

## lay
Patterns on a sphere can be built from a standard list of simple patterns, the spherical harmonics, with $2m + 1$ independent patterns at each level of complexity $m$, patterns of different levels never overlapping, and the list complete. The store had taken this textbook theorem from a book. Here it is proved directly, mostly by algebra with the position vector: the counting comes from a pairing of polynomials in which multiplying by the squared distance and taking the Laplacian undo each other, the non-overlap from that pairing together with a formula for averages over the sphere, and the completeness from a short argument from calculus.

## one-liner
The harmonic homogeneous polynomials of degree $\ell$ split off the polynomials orthogonally for the Fischer pairing, have dimension $2\ell + 1$, are orthogonal on the sphere, and their restrictions are complete in $L^{2}(S^{2})$: derived, not imported.
