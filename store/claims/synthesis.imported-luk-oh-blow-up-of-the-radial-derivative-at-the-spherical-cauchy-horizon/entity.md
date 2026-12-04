---
id: synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon
kind: claim
version: 1
title: 'Imported: ray-wise blow-up at the spherical Cauchy horizon (Luk and Oh 2019)'
status: imported
region: synthesis
subject: interior
tags: [classical-theorem, horizons, curvature-and-field-equations]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
imported_from:
- citation: J. Luk and S.-J. Oh, Strong cosmic censorship in spherical symmetry for two-ended asymptotically flat initial data I. The interior of the black hole region, Ann. of Math. (2) 190 (2019), 1--111; arXiv:1702.05715.
  key: LukOh2019a
  doi: 10.4007/annals.2019.190.1.1
  locator: 'Theorems 5.1, 5.4 and 5.5, with (5.15) to (5.19), of arXiv v2'
extraction:
  open_problem: op.cauchy-horizon-transport
  note: >-
    Imported for clause (vii) of the spherical crossing result filed alongside
    (synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon). The existing Fact
    interior.imported-mass-inflation-stability cites the same paper for its clause (ii') in a qualitative form
    ("Christoffel symbols generically fail to be locally square-integrable"); this Fact states the ray-wise
    conclusions (5.16) to (5.19), which that clause does not, so it is not a duplicate. Cross-reference: clause
    (ii') of interior.imported-mass-inflation-stability states, for two-ended data, continuity across the Cauchy
    horizon and generic failure of L^2_loc Christoffel symbols (parts I and II together); clause (b) here is
    local near i^+ with no counterpart there, and (c)'s continuity and (5.18) overlap the ingredients of (ii').
    The hypothesis (5.15) is kept explicit here; its genericity is part II, not imported. The maintainer may fold
    (b) and (c) into that Fact as a clause (ii''), keeping (5.15) explicit. Theorem 5.1's bound on d_u(r - r_RN)
    gives no sign for d_u r at the Cauchy horizon, since d_u r_RN -> 0 there; this is why (5.17), which is
    (mu - 1)/(4|nu|) -> infinity, does not by itself give mu -> infinity. The reference key LukOh2019a has
    doi null in references.yaml; the doi above is confirmed (maintainer to fill). Looked up on 4 December 2026: the arXiv abstract page of 1702.05715
    (the C^2 formulation of strong cosmic censorship for two-ended data under an L^2-averaged polynomial lower
    bound on each event horizon, weaker than the pointwise bound of Dafermos; genericity of the bound in part II,
    arXiv:1702.05716); the journal page at annals.math.princeton.edu (vol. 190, issue 1, 1-111, 2019, doi
    10.4007/annals.2019.190.1.1); and the PDF of arXiv v2, read through a summarising fetch, for Theorem 5.1
    (stability of the Cauchy horizon, s > 1), Theorem 5.4 (blow-up, s > 2 and (5.15), conclusions (5.16) and
    (5.17)), Theorem 5.5 ((5.18) and (5.19) on the whole first Cauchy horizon of two-ended data) and Remark 1.10
    (the paper does not prove blow-up of the Hawking mass). Not confirmed: the exact admissible range of the
    exponent in (5.15) beyond what review confirmed (the source's non-integer exponent is alpha', with
    alpha_0 := ceil(alpha') in [3, 4s - 2); (5.15) uses v^alpha' and (5.16) uses log_+^alpha_0), the
    gauge conditions of Theorem 5.1 beyond those quoted, and whether the theorem numbers agree with the journal
    version. Normalisation: the source's metric is -(Omega^2/2)(du dV + dV du) + r^2 (round sphere) in signature
    (-,+,+,+), so its Omega^2 is Upsilon of the store's form Upsilon du dV - r^2 q (dx^2 + dy^2); the conclusions
    are invariant under rescaling the scalar field and under relabelling v.
  source_formal: |-
    Theorem 5.1: fix M, e, s with 0 < |e| < M and s > 1; characteristic data on C_{-infinity} (the event horizon
    H+) approaching a subextremal Reissner-Nordstrom event horizon, |phi| + |d_v phi| <= E v^-s there (5.12), and on C_1 with (5.14) |d_U phi|(U, 1) <= E.
    Then in coordinates (u, V) near CH+ (with the Reissner-Nordstrom metric -(Omega_RN,CH^2/2)(du dV + dV du) + r_RN^2
    dsigma) one can attach the null boundary CH+ := {V = 1} such that the metric extends continuously to CH+, and
    for u < u_s: |d_v phi| + |d_v(r - r_RN)| + |d_v(log Omega - log Omega_RN)| <= C v^-s, with bounds C|u|^-s on the
    u-derivatives for u + v >= A. Theorem 5.4: assume Theorem 5.1 holds with s > 2 and, for a non-integer alpha' with
    alpha_0 := ceil(alpha') in [3, 4s - 2), (5.15) int_1^infinity v^alpha' (d_v phi_{C_-infinity})^2(v) dv = infinity. Then, after taking u_s
    more negative if necessary, for all u < u_s, (5.16) int log_+^alpha_0(1/Omega) (d_v phi)^2 (u, v) dv = infinity, and
    there is u_lambda < u_s such that for every u < u_lambda, (5.17) lim_{v -> infinity} lambda/Omega^2 (u, v) =
    -infinity, lambda = d_v r. Theorem 5.5 (two-ended data): Omega^2(u, V), r(u, V) and phi(u, V) extend continuously to
    CH+_1 minus its endpoint, {-infinity < u < u_CH+_1, V = 1}, and if (5.15) holds on H+_1 then for every
    u in (-infinity, u_CH+_1), (5.18) int_0^1 (d_V phi)^2/Omega^2 (u, V) dV = infinity and (5.19)
    lim_{V -> 1} (d_V r)/Omega^2 (u, V) = -infinity.
  flags:
  - 'beyond one flat chart: the Cauchy horizon of the maximal development and the extension of the field to it'
---

## formal
Let $(\hb, \Omega)$ be a spherically symmetric gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) solving the Einstein-Maxwell-scalar equations (real massless scalar field $\phi$, charge $e$), whose derived metric reads, in background labels $(u, V, x, y)$ (a reading, Fact \claimref{synthesis.imported-gtg-dictionary}), as $g = \Upsilon\,du\,dV - r^{2}q\,(dx^{2} + dy^{2})$, $q = 4/(1 + x^{2} + y^{2})^{2}$, signature $(1,3)$. Let the data be characteristic data on the event horizon approaching a subextremal Reissner-Nordstrom event horizon ($0 < |e| < M$) with $|\phi| + |\partial_{v}\phi| \le C v^{-s}$ there, and on an ingoing null segment, with $\partial_{U}\phi$ bounded there.
\begin{enumerate}
\item[(a)] \emph{(Continuous extension; Theorem 5.1.)} If $s > 1$, in labels $(u, V)$ the null boundary $\{V = 1\}$, the Cauchy horizon, can be attached near timelike infinity ($u < u_{s}$) so that the derived metric extends continuously to it, with $\Upsilon > 0$ on it (the source bounds $\log\Omega - \log\Omega_{\mathrm{RN}}$), with $|\partial_{v}\phi| \le C v^{-s}$ there in the event-horizon label $v$.
\item[(b)] \emph{(Blow-up along rays near timelike infinity; Theorem 5.4.)} If $s > 2$ and the averaged lower bound $\int_{1}^{\infty} v^{\alpha'}(\partial_{v}\phi)^{2}\,dv = \infty$ holds on the event horizon for a non-integer $\alpha'$ with $\lceil\alpha'\rceil \in [3, 4s - 2)$ (the source's (5.15)), then there is $u_{\lambda}$ such that for every outgoing radial ray $u = u_{0} < u_{\lambda}$, $\partial_{v}r/\Upsilon \to -\infty$ as the ray approaches the Cauchy horizon; the ratio is independent of the advanced label.
\item[(c)] \emph{(The whole first Cauchy horizon, two-ended data; Theorem 5.5.)} For the maximal development of admissible two-ended Cauchy data (the source's definition, with $\omega_{0} > 2$), $\Upsilon$, $r$ and $\phi$ extend continuously to the first Cauchy horizon minus its endpoint, and under the lower bound of (b) on the first event horizon, for every outgoing ray reaching it, $\int(\partial_{V}\phi)^{2}/\Upsilon\,dV = \infty$ and $\partial_{V}r/\Upsilon \to -\infty$.
\end{enumerate}
The source does not prove blow-up of the Hawking mass (its Remark 1.10): its bounds give no sign for $\partial_{u}r$ at the Cauchy horizon, where $\partial_{u}r$ tends to zero for Reissner-Nordstrom, and $\partial_{v}r/\Upsilon \to -\infty$, which is $(\mu - 1)/(4|\partial_{u}r|) \to \infty$ with $\mu = 2m/r$, holds if $\mu \to \infty$ or if $\partial_{u}r \to 0$. \emph{Beyond one flat chart:} the Cauchy horizon is the future boundary of the maximal development, read on the derived metric's charts. \emph{Provenance:} \cite{LukOh2019a}, Theorems 5.1, 5.4 and 5.5.

## technical
Luk and Oh's interior theorems for a spherical charged black hole fed by a scalar field. With Price-law decay on the event horizon the Cauchy horizon can be attached and the metric extends continuously to it; if the decay is not too fast in an averaged sense (an integral of the squared advanced derivative of the field against a power of the advanced time diverges, a condition they show to be generic in their second paper), then along every outgoing radial light ray near timelike infinity the advanced derivative of the area radius, divided by the conformal factor, tends to minus infinity at the Cauchy horizon, and for two-ended data the same holds on the whole first Cauchy horizon together with the divergence of the integral of the squared advanced derivative of the field. They do not prove that the Hawking mass blows up. In Gauge Theory Gravity these are statements about the gravitational field on its region of definition and the limits of its derived metric; the Cauchy horizon needs more than one flat chart.

## lay
For a spherical charged black hole fed by radiation that fades slowly but not too slowly, Luk and Oh proved that the inner horizon, although the geometry stays continuous up to it, is singular in a precise sense along every light ray that reaches it: the rate at which the spheres shrink along the ray becomes infinite. Such fading is generic. This is taken from the literature.

## one-liner
For spherical Einstein-Maxwell-scalar data with Price-law decay ($s > 2$) and an averaged lower bound on the event horizon, $\partial_{v}r/\Upsilon \to -\infty$ along every outgoing radial ray near $i^{+}$ at the Cauchy horizon, and for two-ended data on the whole first Cauchy horizon (Luk and Oh 2019).
