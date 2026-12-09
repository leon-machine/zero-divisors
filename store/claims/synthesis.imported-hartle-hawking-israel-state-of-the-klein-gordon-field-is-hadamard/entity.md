---
id: synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard
kind: claim
version: 1
title: 'Imported: the Hartle-Hawking-Israel state of the Klein-Gordon field (Sanders; Gerard)'
status: imported
region: synthesis
subject: thermality
tags: [horizons, hawking-temperature, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal and drafting
  source: run 2026-12-09-promising
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
imported_from:
- citation: 'C. Gérard, On the Hartle-Hawking-Israel states for spacetimes with static bifurcate Killing horizons, arXiv:1608.06739 (2016; version 4, 2018).'
  key: Gerard2016HHI
  locator: 'Theorem 7.5 (existence, purity, Hadamard property, uniqueness of the extension); Proposition 7.4 (uniqueness); Subsects. 2.1, 2.2, 2.4 (hypotheses: the triple (M, g, V), the wedge reflection, the mass function, eqs. (2.4), (2.5)); Sect. 6 (the double KMS state); Subsect. 7.1 (the extended metric is smooth exactly at beta = 2 pi/kappa)'
- citation: 'K. Sanders, On the construction of Hartle-Hawking-Israel states across a static bifurcate Killing horizon, Lett. Math. Phys. 105 (2015), 575--640; arXiv:1310.5537.'
  key: Sanders2015
  doi: 10.1007/s11005-015-0745-2
  locator: 'Def. 2.2, Def. 2.6, Thm. 3.5, Thm. 5.3 (as cited by Gérard; not read)'
extraction:
  open_problem: op.r-premises-external
  note: >-
    Imported so that the store holds what the literature reaches on the existence of a stationary Hadamard state
    across a bifurcate Killing horizon: the Klein-Gordon field, not the Dirac field. It is the scalar counterpart
    of statement (HHI-D) of the double-wedge result for the Dirac field, and is not used as a premise of any
    stored result. Looked up on 9 December 2026: the arXiv record https://arxiv.org/abs/1608.06739 (author, title,
    abstract: Sanders' construction revisited, a short proof of the Hadamard property by Calderon projectors and
    pseudodifferential calculus; version 4 of January 2018; no journal reference on the record) and the arXiv
    text https://arxiv.org/pdf/1608.06739, read through a summarising fetch for Theorem 7.5 (the covariances
    lambda^+ = q composed with D_ext, lambda^- = lambda^+ - q, with D_ext the Calderon projector of the extended
    Wick-rotated operator for the surface Sigma and q the charge form, are the Cauchy surface covariances of a
    quasi-free state omega_HHI of the free Klein-Gordon field on M; omega_HHI is a pure Hadamard state and the
    unique extension to M of the double beta-KMS state whose spacetime covariances map compactly supported smooth
    functions continuously into smooth functions; credited in the source to Sanders), Proposition 7.4
    (uniqueness), Subsect. 2.1 (globally hyperbolic (M, g), complete Killing field V, bifurcation surface
    B = {V = 0} a compact orientable submanifold of codimension two, assumed connected, a Cauchy surface Sigma
    containing B to which V is orthogonal), Subsect. 2.2 (the wedge reflection: an involution, an isometry of the
    two wedges reversing the time orientation, fixing B pointwise and preserving V), Subsect. 2.4 (the mass
    function smooth, real, invariant under V and the reflection, and bounded below by a positive constant, eq.
    (2.5), a stronger condition than Sanders' positivity), Sect. 6 (the double KMS state as the extension of the
    wedge KMS state, after Kay), and Subsect. 7.1 (beta = 2 pi/kappa is the period at which the rotated metric is
    smooth); the field is the complex Klein-Gordon field in the charged formalism, with the neutral field
    related to it in Subsect. 3.1.2; the text does not mention Dirac fields. The theorem number, the hypotheses
    and the conclusions are as reported by that fetch; the proofs were not read. Sanders' paper was looked up in
    the run of 4 December 2026 (abstract only) and is listed as the origin of the construction; its theorem
    numbers are quoted from Gérard's citations. A journal page of Gérard's paper (Rev. Roumaine Math. Pures Appl.
    64 (2019), no. 2-3) appeared in a search result and was not opened; it is not given as the reference. Also
    looked up the same day: B. Kay, arXiv:2308.14517 (stored key Kay2023), which presents the Kay-Wald, Sanders
    and Gérard results for the Klein-Gordon field and reports, for the Dirac field, only a
    Hartle-Hawking-Israel-like construction on a Kerr background with its Hadamard property unknown. Restated by
    U4; the quoted statement contains no imaginary unit. Invariance of the state under the Killing flow is stated
    in the source's introduction and is not an item of Theorem 7.5; it is recorded below as such.
  source_formal: 'Theorem 7.5. Let $\lambda^{+}_{\mathrm{HHI}} = q\circ D_{\mathrm{ext}}$, $\lambda^{-}_{\mathrm{HHI}} = \lambda^{+}_{\mathrm{HHI}} - q$, with $D_{\mathrm{ext}}$ the Calder\''on projector for $(K_{\mathrm{ext}}, \Sigma)$ and $q$ the charge. Then (1) $\lambda^{\pm}_{\mathrm{HHI}}$ are the Cauchy surface covariances on $\Sigma$ of a quasi-free state $\omega_{\mathrm{HHI}}$ for the free Klein-Gordon field on $M$; (2) $\omega_{\mathrm{HHI}}$ is a pure Hadamard state and is the unique extension to $M$ of the double $\beta$-KMS state $\omega_{\beta}$ such that its spacetime covariances map $C_{c}^{\infty}(M)$ continuously into $C^{\infty}(M)$. (Paraphrased from the summary of the text; hypotheses in Subsects. 2.1, 2.2, 2.4; $\beta = 2\pi/\kappa$.)'
---

## formal
Let $(\hb, \Omega)$ be a gravitational field on four-dimensional flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), read on several charts where its global structure needs them, whose derived metric $g$ is globally hyperbolic on a region $M$, with: a complete Killing field $V$ of $g$ whose zero set $B$ (the bifurcation surface) is a compact, connected, orientable surface of codimension two; a Cauchy surface $\Sigma$ containing $B$ to which $V$ is orthogonal (the static case); constant surface gravity $\kappa > 0$ on the horizon; and a wedge reflection, an involution of $M$ that is an isometry of the two wedges, reverses the time orientation, fixes $B$ pointwise and preserves $V$. Let $\phi$ be the free Klein-Gordon field on $M$ with a smooth real mass function that is invariant under $V$ and the reflection and bounded below by a positive constant. Then (Sanders; G\'erard, Theorem 7.5), with $\beta = 2\pi/\kappa$:
\begin{enumerate}
\item[(a)] the double $\beta$-KMS state of the two wedges (the extension, by the reflection, of the state that is KMS at $\beta$ for the flow of $V$ on one wedge) extends to a quasi-free state $\omega_{\mathrm{HHI}}$ of $\phi$ on $M$, whose Cauchy surface covariances on $\Sigma$ are given by the Calder\'on projector, for $\Sigma$, of the operator obtained by Wick rotation of the Killing time and extension across $B$ (the rotated metric is smooth across $B$ exactly at this $\beta$);
\item[(b)] $\omega_{\mathrm{HHI}}$ is pure and is a Hadamard state (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(a));
\item[(c)] it is the only quasi-free extension of the double $\beta$-KMS state to $M$ whose spacetime covariances map compactly supported smooth functions continuously into smooth functions (G\'erard, Proposition 7.4).
\end{enumerate}
The source's introduction describes the state as invariant under the flow of $V$; this is not an item of the theorem. \emph{Not part of this Fact:} any field other than the Klein-Gordon field (the source does not treat the Dirac field, and a review of 2023 by B. Kay reports no such theorem for it); horizons that are stationary and not static; a mass function vanishing somewhere, in particular the massless field; that the stored Kruskal field of Theorem \claimref{synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge} meets the hypotheses (a reading, argued: its region $r > 0$ with $\Sigma = \{T = 0\}$, the Killing flow of that theorem and the reflection $X \mapsto -X$ is the standard example). \emph{Provenance:} \cite{Gerard2016HHI}, Theorem 7.5, Proposition 7.4; \cite{Sanders2015}. \emph{Beyond one flat chart.} Global hyperbolicity, the Cauchy surface and the reflection are global.

## technical
For the scalar field on a static black-hole geometry with two exteriors joined at a bifurcation surface, the thermal state at the Hawking temperature in one exterior, paired with its mirror image in the other, extends to a state on the whole geometry that is pure and has the short-distance behaviour of the vacuum everywhere, the bifurcation surface included. Sanders proved the extension and the Hadamard property; G\'erard gave a shorter proof in which the state's data on the time-symmetric surface are the Calder\'on projector of the Wick-rotated wave operator, a pseudodifferential operator whose form gives the Hadamard property. The mass must be bounded away from zero. Taken from the literature; the Dirac field is not covered.

## lay
For the simplest kind of quantum field around an eternal black hole, mathematicians have proved that the state which looks thermal at the Hawking temperature from outside exists as a state on the whole extended geometry and is well behaved at short distances everywhere, including where the horizons cross. The proof turns time into an angle and solves a problem on the resulting smooth space. This is taken from the literature. The same has not been proved for electron-type fields.

## one-liner
For the Klein-Gordon field with mass bounded below, on a globally hyperbolic region with a static bifurcate Killing horizon and a wedge reflection, the double KMS state at $2\pi/\kappa$ extends to a pure quasi-free Hadamard state given on the time-symmetric Cauchy surface by the Calder\'on projector of the Wick-rotated operator, unique among quasi-free extensions with smoothing covariances (Sanders 2015; G\'erard 2016, Theorem 7.5); the Dirac field is not covered.
