---
id: synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness
kind: claim
version: 1
title: 'The spinor harmonics of the two-sphere as restricted monogenics, derived with completeness'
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
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_multivector_valued_harmonics_split_into_monogenics
- kind: check
  ref: check.py::check_bivector_operator_on_monogenics_is_symmetric_with_integer_eigenvalues
- kind: check
  ref: check.py::check_stored_sphere_operator_in_the_constant_frame_is_one_minus_the_bivector_operator
- kind: check
  ref: check.py::check_sphere_operator_eigenvalues_and_multiplicities
- kind: check
  ref: check.py::check_left_multiplication_by_the_position_vector_splits_each_eigenspace_in_halves
lineage:
  motivated_by:
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional
  - synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
  - synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials
  - hawking.joint-j3-s-wave-reduction
extraction:
  open_problem: op.helicity-per-boundary-mode
  note: >-
    Derives, in the real geometric algebra of three dimensions and without import, the fact that the store cites
    from memory as (SH) in synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon@1, clause
    (viii), and as the spinor half of (C1) in
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2: the eigenfields of the
    sphere operator of the Dirac field in the polar-frame gauge span the square-integrable even fields on the
    sphere. Route: in the frame that is constant on flat space the even fields are functions on the sphere with
    values in Cl(3,0), the stored operator is 1 minus the bivector operator x ^ grad after the grade involution
    (an exact identity of first-order operators, verified on every first-order jet), every multivector-valued
    harmonic polynomial of degree k is P + x Q with P, Q monogenic (two lines of algebra), x ^ grad is -k on
    the monogenics of degree k and k + 2 on x times them, and completeness is the stored density of the
    restricted polynomials applied to the eight components. The only analytic fact used is clause (v) of the
    premise (density of the finite sums of spherical harmonics in the continuous and in the square-integrable
    functions), which the store holds as a derived result; besides it, the polar form of the area measure and its
    invariance under rotations, both already background of the two stored harmonic results. No premise of the
    series and no import. Kill conditions registered before computing, none fired: (SM1) carried to the constant
    frame the stored operator is not a function of x ^ grad and algebraic involutions; (SM2) dim M_k differs from
    8(k + 1), or the split or the orthogonality fails for some k <= 3; (SM3) completeness needs an analytic fact
    the store does not hold. What the result does not settle: the Hermitian structure and the complex unit of the
    transverse space K of clause (viii) of the current-boson result are that result's; here the Hilbert space is
    the real one with the pairing of the formal level, and each eigenspace is stable under right multiplication
    by the even elements, so a basis adapted to the unit I sigma_3 exists; the domain on which the eigenfields
    are all the eigenfields is the fields that are continuously differentiable in the constant frame (in the
    polar-frame gauge they change sign under phi -> phi + 2 pi), which the stored statements do not name.
    Prior art, cited from memory and not looked up: the Fischer decomposition into monogenic polynomials and the
    spherical monogenics (R. Delanghe, F. Sommen and V. Soucek, Clifford Algebra and Spinor-Valued Functions,
    1992); the spectrum of the Dirac operator on spheres (R. Camporesi and A. Higuchi, 1996). Related stored
    result, not a premise: synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials
    (the same decomposition in dimension six, with completeness left there as classical background).
    Decisions for the maintainer: (1) repoint (SH) in clause (viii) of
    synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon and the spinor half of (C1) of
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional to this result, by dated
    notes; (2) reword joint J3 where it says that (SH) is cited. Ledger: transport-absent.
---

## formal
Notation of Theorem \claimref{synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness}: $x$ the position vector of $\Cl(3,0)$, $\nabla$ the vector derivative, $E = x \cdot \nabla$, $\mathcal{H}_{k}$ the harmonic homogeneous polynomials of degree $k$, $S^{2}$ the unit sphere with area measure $\sigma$. A \emph{field} is a function with values in $\Cl(3,0)$ (eight real components). For fields let $A^{\dagger}$ be the reverse, $\hat{A}$ the grade involution, $(A, B) = \int_{S^{2}}\langle A^{\dagger}B\rangle_{0}\,d\sigma$, a positive definite pairing, and
\[
(x \wedge \nabla)A := x\,(\nabla A) - EA = \sum_{i < j}e_{i}e_{j}\,(x_{i}\partial_{j} - x_{j}\partial_{i})A .
\]
Let $\mathcal{M}_{k}$ be the fields with polynomial components homogeneous of degree $k$ and $\nabla P = 0$ (the \emph{monogenics} of degree $k$), and $\mathcal{M}_{k}^{+}$, $\mathcal{M}_{k}^{-}$ those with even and with odd values.
\begin{enumerate}
\item[(i)] \emph{(The monogenic split; proved.)} For $P \in \mathcal{M}_{k}$, $\nabla(xP) = (2k + 3)P$. Every field $h$ with components in $\mathcal{H}_{k}$ is $h = P + xQ$ for unique $P \in \mathcal{M}_{k}$, $Q \in \mathcal{M}_{k-1}$, namely $Q = \nabla h/(2k + 1)$ and $P = h - xQ$. The components of the members of $\mathcal{M}_{k}$ and of $x\mathcal{M}_{k}$ are harmonic, of degrees $k$ and $k + 1$. $\dim_{\R}\mathcal{M}_{k} = 8(k + 1)$, $\mathcal{M}_{k} = \mathcal{M}_{k}^{+} \oplus \mathcal{M}_{k}^{-}$ with $4(k + 1)$ dimensions each, and right multiplication by a constant even multivector maps each $\mathcal{M}_{k}^{\pm}$ to itself.
\item[(ii)] \emph{(The bivector operator; proved.)} On the sphere $(x \wedge \nabla)A$ depends only on the values of $A$ on the sphere; $x \wedge \nabla$ is symmetric for the pairing on continuously differentiable fields; and $x \wedge \nabla = -k$ on $\mathcal{M}_{k}$, $x \wedge \nabla = k + 2$ on $x\mathcal{M}_{k}$.
\item[(iii)] \emph{(Orthogonality and completeness; proved.)} Restriction to $S^{2}$ is injective on each $\mathcal{M}_{k}$ and $x\mathcal{M}_{k}$; the restricted spaces $\mathcal{M}_{k}|_{S^{2}}$, $x\mathcal{M}_{k}|_{S^{2}}$, $k = 0, 1, 2, \dots$, are mutually orthogonal for the pairing; the restrictions of the fields with polynomial components of degree at most $m$ are exactly $\bigoplus_{k \le m}\mathcal{M}_{k}|_{S^{2}} \oplus \bigoplus_{k \le m - 1}x\mathcal{M}_{k}|_{S^{2}}$, of dimension $8(m + 1)^{2}$; and their finite sums are dense in the continuous fields for the supremum norm and in the square-integrable fields. Hence the real Hilbert space of square-integrable fields on $S^{2}$ is the Hilbert direct sum of the spaces $\mathcal{M}_{k}|_{S^{2}}$ and $x\mathcal{M}_{k}|_{S^{2}}$, with the expansion and the sum of squares that go with it.
\item[(iv)] \emph{(The stored sphere operator; proved.)} In $\Cl(1,3)$ with frame $\gamma_{a}$, $\sigma_{k} = \gamma_{k}\gamma_{0}$, read the even subalgebra as $\Cl(3,0)$ with $e_{1} = \sigma_{2}$, $e_{2} = \sigma_{3}$, $e_{3} = \sigma_{1}$, so that $\hat{A} = \gamma_{0}A\gamma_{0}$. Let $R(\vartheta, \varphi) = e^{-\varphi\,\sigma_{2}\sigma_{3}/2}\,e^{-\vartheta\,\sigma_{1}\sigma_{2}/2}$, the rotor of the polar frame: $R\sigma_{1}\tilde{R} = x$, $R\sigma_{2}\tilde{R} = \partial_{\vartheta}x$, $R\sigma_{3}\tilde{R} = \partial_{\varphi}x/\sin\vartheta$ with $x = \sin\vartheta\,(\cos\varphi\,e_{1} + \sin\varphi\,e_{2}) + \cos\vartheta\,e_{3}$. For a field $\Psi$ on the sphere let $U\Psi = \tilde{R}\,\Psi(x(\vartheta, \varphi))$ on the chart $0 < \vartheta < \pi$, $0 < \varphi < 2\pi$. Then $U$ is an isometry of the square-integrable fields on $S^{2}$ onto the square-integrable even fields of the chart with the measure $\sin\vartheta\,d\vartheta\,d\varphi$, and for $\Psi$ continuously differentiable the sphere operator $\tilde{T}\Phi = \gamma^{0}\gamma^{1}(K\Phi)\gamma_{0}$, $K = \gamma^{2}(\partial_{\vartheta} + \tfrac12\cot\vartheta) + \gamma^{3}(\sin\vartheta)^{-1}\partial_{\varphi}$, of Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}(2) is
\[
\tilde{T}\,U\Psi = U\bigl((1 - x \wedge \nabla)\hat{\Psi}\bigr) .
\]
\item[(v)] \emph{(Spinor harmonics; proved.)} For $P \in \mathcal{M}_{k}^{\pm}$ the fields $UP$ and $U(xP)$ are eigenfields of $\tilde{T}$ with eigenvalue $\pm(k + 1)$. So $\tilde{T}$ has the eigenvalue $+(k + 1)$ on $U(\mathcal{M}_{k}^{+} \oplus x\mathcal{M}_{k}^{+})$ and $-(k + 1)$ on $U(\mathcal{M}_{k}^{-} \oplus x\mathcal{M}_{k}^{-})$, spaces of real dimension $8(k + 1)$, $k = 0, 1, 2, \dots$; they are mutually orthogonal, each is stable under right multiplication by the even elements of $\Cl(3,0)$ (in particular by $I\sigma_{3} = \sigma_{1}\sigma_{2}$), and their Hilbert direct sum is the space of square-integrable even fields of the chart. Among the fields $U\Psi$ with $\Psi$ continuously differentiable on $S^{2}$ there are no other eigenfields and no other eigenvalues; $0$ is not an eigenvalue.
\item[(vi)] \emph{(The two radial halves; proved.)} Left multiplication by $x$ is a symmetric involution of the fields on $S^{2}$ that commutes with $(1 - x \wedge \nabla)\circ\hat{\ }$ and exchanges $\mathcal{M}_{k}^{\pm}|_{S^{2}}$ with $x\mathcal{M}_{k}^{\pm}|_{S^{2}}$; under $U$ it is left multiplication by $\sigma_{1} = \gamma^{0}\gamma^{1}$. So each half $\{\Phi : \gamma^{0}\gamma^{1}\Phi = \epsilon\Phi\}$, $\epsilon = \pm 1$, of the square-integrable even fields of the chart (the movers of one direction of clause (4) of the cited theorem on channels) is the Hilbert direct sum of the spaces $U\bigl((1 + \epsilon x)\mathcal{M}_{k}^{+}\bigr)$ and $U\bigl((1 + \epsilon x)\mathcal{M}_{k}^{-}\bigr)$, of real dimension $4(k + 1)$ each, on which $\tilde{T} = +(k + 1)$ and $-(k + 1)$.
\end{enumerate}
Clause (v) is the completeness of the spinor harmonics: the fact (SH) of Theorem \claimref{synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon}(viii) and the spinor half of the fact (C1) of Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}, with eigenvalues $\pm(j + \tfrac12)$, $j = k + \tfrac12$. The eigenfields are those regular in the constant frame; in the polar-frame gauge they change sign under $\varphi \to \varphi + 2\pi$, as $R$ does. This is the content of the classical theorems on spherical monogenics and on the spectrum of the Dirac operator of the sphere (R. Delanghe, F. Sommen and V. Soucek; R. Camporesi and A. Higuchi; cited from memory), derived here without import. The analytic input is clause (v) of the cited theorem on spherical harmonics, the polar form of $\sigma$ and its invariance under rotations. Transport-absent.

## technical
The Dirac field near a static hole is expanded in spinor harmonics, the eigenfields of an operator on the sphere that the store writes in the gauge whose frame follows the polar coordinates. That gauge is singular on the polar axis. Rotating back to a frame that is constant on flat space, by the rotor $R$ that carries the fixed frame to the polar frame, turns an even field into an ordinary function on the sphere with values in the algebra of space, and turns the stored operator into $1 - x \wedge \nabla$ applied after the grade involution; $x \wedge \nabla$ is the bivector part of $x\nabla$, built from the rotation generators $x_{i}\partial_{j} - x_{j}\partial_{i}$. Both sides are first-order operators, so the identity is settled by its values on constant and linear fields, which the check computes exactly with trigonometric polynomials of the half angles.

A polynomial field is monogenic when its vector derivative vanishes. If the components of $h$ are harmonic of degree $k$, then $Q = \nabla h/(2k + 1)$ is monogenic because $\nabla^{2}h = 0$, and $P = h - xQ$ is monogenic because $\nabla(xQ) = (2k + 1)Q$; so $h = P + xQ$. On a monogenic of degree $k$, $x\nabla P = 0$ gives $x \wedge \nabla = -k$, and on $xP$ it is $k + 2$. With the grade involution, the stored operator is $+(k + 1)$ on the even-valued monogenics of degree $k$ and on $x$ times them, and $-(k + 1)$ on the odd-valued ones: the spinor harmonics with $j = k + \tfrac12$, $8(k + 1)$ real dimensions for each sign.

Completeness needs no new analysis. The stored theorem on spherical harmonics says that the restrictions of polynomials are dense in the continuous and in the square-integrable functions on the sphere, and that a polynomial of degree at most $m$ restricts to a sum of harmonics of degree at most $m$. Applied to the eight components, every square-integrable field is a limit of finite sums of fields with harmonic components, and each of those is $P + xQ$. Orthogonality of the pieces follows from the symmetry of $x \wedge \nabla$, whose eigenvalues on them are all different. Transport-absent: this is classical Clifford analysis in the algebra of space.

## lay
Near a black hole an electron's wave is broken into standard patterns on a sphere, as sound in a round room is broken into tones. For ordinary waves the patterns are the spherical harmonics, and the store already proves that their list is complete. For electrons the patterns are different, because an electron's wave turns into its negative under a full rotation, and the completeness of that list was quoted from memory. Here it is proved. The electron patterns turn out to be the simplest possible objects in the algebra of space: polynomials whose derivative, taken with the geometric product, vanishes, and the same polynomials multiplied by the position vector. Every pattern on the sphere is a sum of these, because every ordinary polynomial pattern splits into two of them by a two-line calculation, and the completeness of ordinary polynomial patterns is already in the store.

## one-liner
In the constant frame the Dirac field's sphere operator is $(1 - x \wedge \nabla)$ after the grade involution; every multivector-valued harmonic of degree $k$ is $P + xQ$ with $P$, $Q$ monogenic; so the spinor harmonics are the restricted monogenics and $x$ times them, eigenvalues $\pm(k + 1)$ with multiplicity $8(k + 1)$, orthogonal and complete in $L^{2}(S^{2})$ by the stored density of polynomials: (SH) derived, not imported.
