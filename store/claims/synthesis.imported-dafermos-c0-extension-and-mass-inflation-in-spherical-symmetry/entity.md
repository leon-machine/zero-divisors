---
id: synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry
kind: claim
version: 1
title: 'Imported: continuous extension and mass inflation in spherical symmetry (Dafermos 2005)'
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
- citation: 'M. Dafermos, The interior of charged black holes and the problem of uniqueness in general relativity, Comm. Pure Appl. Math. 58 (2005), 445--504; arXiv:gr-qc/0307013.'
  key: Dafermos2005
  doi: 10.1002/cpa.20071
  locator: 'Theorems 1.1, 1.2, 11.1 and 12.4, equations (141), (142), (148) and (149), Section 11 (condition (141)) and footnote 22 of the arXiv version v3'
extraction:
  open_problem: op.cauchy-horizon-transport
  note: >-
    Imported for the spherical Einstein-Maxwell-scalar crossing result filed alongside
    (synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon), which needs the
    regularity and the mass blow-up along individual outgoing radial light rays, in a form the existing Fact
    interior.imported-mass-inflation-stability (Poisson-Israel; Dafermos-Luk; Luk-Oh; Ori) does not state: that
    Fact has no ray-wise statement, no bounded-variation estimate and no limit of d_u r. Not a duplicate of it;
    the two overlap only in the qualitative words "C^0 extension" and "mass inflation". Looked up on
    4 December 2026: the arXiv abstract page of gr-qc/0307013 (abstract: Price-law decay on the initial outgoing
    characteristic; continuous extension of the metric to the future boundary; Hawking mass blowing up along
    it, so no C^1 extension); the publication record at collaborate.princeton.edu (Comm. Pure Appl. Math. 58,
    issue 4, 445-504, April 2005, doi 10.1002/cpa.20071); and the PDF of arXiv v3, read through a summarising
    fetch, for the statements of Theorems 1.1, 1.2 (Introduction), 11.1 (C^0 extension, on the region G(U_5)),
    12.4 (mass inflation, for 0 < u < U_4, under (149)), the limit (142) of nu = d_u r at the Cauchy horizon with
    a negative upper bound, the bounded-variation estimate (148) for theta = r d_v phi, and the notation and
    null structure equations (16)-(20) of Section 2. Scope correction (version 1, after review): clauses (a) to (c) are proved in the
    source only under its condition (141), int kappa dv < infinity on the outgoing rays (Section 11 treats the
    case where (141) fails separately and omits its proof; (142), the bound -A(u) <= nu(u, Vbar) <= -a(u) < 0
    with constants locally uniform in u, and (148) are derived under (141); Theorem 11.1 says the C^0 metric can
    be chosen non-degenerate if (141) holds). Footnote 22: the hypotheses of the mass-inflation theorem imply
    (141). Reissner-Nordstrom data (phi = 0) satisfy every other hypothesis with any p > 1, and there (141) fails
    (kappa = 1) and nu tends to 0 along every outgoing ray, so the negative limit of (b) fails without (141). U is
    min(U_4, U_5) of the source ((d) is stated on (0, U_4), (a) to (c) on (0, U_5)). Not confirmed: the theorem
    numbering of the journal version (the numbers are those of arXiv v3); whether the source states r > 0 on
    the closure in words (it states continuity of r and the limit r_- at i^+, from which positivity near
    i^+ follows, as used in the dependent result's proof). Normalisation: the source writes the field equation
    as R - R g/2 = 2T in signature (-,+,+,+) with metric -Omega^2 du dv + r^2 (round sphere); with the store's
    G(a) = -8 pi T(a) in signature (1,3) its scalar field is 2 sqrt(pi) phi and its Omega^2 is Upsilon here;
    every statement below is invariant under that rescaling. Cited from memory, not imported: Dafermos,
    Ann. of Math. 158 (2003), 875-928 (the small-data precursor, named as reference [22] in the source); the
    genericity of the pointwise lower bound (149) is not imported (Luk and Oh, arXiv:1702.05715, abstract
    checked, prove C^2 inextendibility under an L^2-averaged lower bound and genericity in part II; that is not
    the hypothesis (149)).
  source_formal: |-
    (Notation of the source, Section 2: g = -Omega^2 du dv + r^2 gamma_{S^2}; nu = d_u r, lambda = d_v r,
    zeta = r d_u phi, theta = r d_v phi, m = (r/2)(1 - g(grad r, grad r)), mu = 2m/r, varpi = m + e^2/(2r),
    kappa = -Omega^2/(4 nu), kappa (1 - mu) = lambda; equations (16)-(20) include d_v varpi = theta^2/(2 kappa),
    d_u theta = -zeta lambda / r, d_v zeta = -theta nu / r.) Theorem 1.1: fix 0 < e < varpi_+, C > 0, p > 1/2,
    r_+ = varpi_+ + sqrt(varpi_+^2 - e^2), r_0 < r_+. On C_out = {0} x [V, infinity), r and phi C^2 with
    r >= r_0 > 0, d_v r >= 0, r -> r_+, |d_v phi| <= C v^-p, varpi(v) = varpi_+ - (1/2) int_v^infinity r^2 (d_v phi)^2,
    d_v r = 1 - 2 varpi/r + e^2/r^2; on C_in = [0, u_0) x {V}, r and phi C^2 with d_u r = -1, |d_u phi| <= Cbar.
    Then the maximal development G of the Einstein-Maxwell-scalar system with these data has r -> r_- =
    varpi_+ - sqrt(varpi_+^2 - e^2) along CH+ towards i^+, and if p > 1, r, phi and the metric extend continuously
    to G u CH+. Theorem 11.1 (p > 1): there is a C^0 metric and C^0 functions r, phi on the extension; if (141)
    holds, the metric can be chosen non-degenerate. Section 11, in the case (141) int kappa(u, v) dv < infinity for
    0 < u < U_5 (the proof of the other case is omitted): with v rescaled so that kappa(U_4, v) = 1, v ranges over
    [V, Vbar); (142) nu(u, Vbar) = lim nu(u, v) exists with A(u) < nu(u, Vbar) < -a(u) < 0 (constants locally
    uniform in u, the first read as -A(u)); r is continuous on (0, U_5) x [V, Vbar]; (148) int^Vbar |theta|(u, vbar)
    dvbar -> 0 uniformly in u on compact subsets of (0, U_5). Footnote 22: if the conditions of the theorem of
    the next section (mass inflation) hold, then (141) necessarily holds. Theorem 1.2 / 12.4: if moreover (149) |theta(0, v)| >= c v^-ptilde for v > V_1 with
    3p > ptilde > p > 1/2, then varpi blows up identically in the limit on CH+ for 0 < u < U_4; the extensions
    of Theorem 1.1 then cannot have C^1 metric.
  flags:
  - 'beyond one flat chart: the future boundary of the maximal development and the extension of the field to it'
---

## formal
Let $(\hb, \Omega)$ be a spherically symmetric gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric reads, in background labels $(u, v, x, y)$ (a reading, Fact \claimref{synthesis.imported-gtg-dictionary}), as $g = \Upsilon\,du\,dv - r^{2}q\,(dx^{2} + dy^{2})$, $q = 4/(1 + x^{2} + y^{2})^{2}$, signature $(1,3)$, $\Upsilon > 0$, $r > 0$, with a spherically symmetric Maxwell field of charge $e$ and a real massless scalar field $\phi$ solving the Einstein-Maxwell-scalar equations (field equation $\mathcal{G}(a) = -8\pi T(a)$, $T$ the sum of the Maxwell stress and $T_{\phi}(a) = (a \cdot D\phi)\,D\phi - \tfrac12\,a\,Q(D\phi)$, $D\phi = \hb^{T}(\nabla\phi)$). Write $\nu = \partial_{u}r$, $\lambda = \partial_{v}r$, $\zeta = r\,\partial_{u}\phi$, $\theta = r\,\partial_{v}\phi$, $m$ the Hawking mass, $1 - 2m/r = -Q(\hb^{T}(\nabla r)) = -4\lambda\nu/\Upsilon$, and $\varpi = m + e^{2}/(2r)$. Take characteristic data on $C_{\mathrm{out}} = \{u = 0,\ v \ge V_{0}\}$ and $C_{\mathrm{in}} = \{v = V_{0},\ 0 \le u < u_{0}\}$, of class $C^{2}$, with $0 < e < \varpi_{+}$; on $C_{\mathrm{out}}$: $r \ge r_{0} > 0$, $\lambda \ge 0$, $r \to r_{+} = \varpi_{+} + (\varpi_{+}^{2} - e^{2})^{1/2}$, $\lambda = 1 - 2\varpi/r + e^{2}/r^{2}$ and $|\partial_{v}\phi| \le C v^{-p}$; on $C_{\mathrm{in}}$: $\nu = -1$ and $|\partial_{u}\phi|$ bounded. Put $r_{-} = \varpi_{+} - (\varpi_{+}^{2} - e^{2})^{1/2} > 0$ and $\kappa = -\Upsilon/(4\nu)$. If $p > 1$, and if (141) holds, i.e. $\int_{V_{0}}^{\infty}\kappa(u, v)\,dv < \infty$ for $0 < u < U$ (independent of the labels: $\kappa\,dv$ is invariant under $v \mapsto V$ and $\kappa$ under $u \mapsto u'$), then, for $U > 0$ small enough, on the development over $(0, U)$:
\begin{enumerate}
\item[(a)] \emph{(Continuous extension.)} After a change of the label $v$ to a label $V$ of finite range $[V_{0}', \bar V)$ (and $\Upsilon$ to $\Upsilon\,dv/dV$), the functions $r$, $\phi$ and $\Upsilon$ extend continuously to $\{V = \bar V\}$, the Cauchy horizon, with $\Upsilon > 0$ there, and $r(u, \bar V) \to r_{-}$ as $u \to 0$.
\item[(b)] \emph{(The derivative of the radius along the horizon's generators.)} For each $u$, $\nu(u, V)$ has a limit $\nu(u, \bar V)$ as $V \to \bar V$, with $-A(u) \le \nu(u, \bar V) \le -a(u) < 0$ and $A$, $a$ locally uniform in $u$.
\item[(c)] \emph{(Bounded variation along outgoing rays.)} $\int^{\bar V}|\theta|(u, V)\,dV$ is finite, and its tail beyond $V$ tends to zero as $V \to \bar V$, uniformly for $u$ in compact subsets of $(0, U)$.
\item[(d)] \emph{(Mass inflation.)} If moreover $|\theta(0, v)| \ge c\,v^{-\tilde p}$ for large $v$, with $3p > \tilde p > p$, then $\varpi(u, V) \to \infty$ as $V \to \bar V$ for every $u \in (0, U)$; no spherically symmetric extension through the Cauchy horizon, of the kind in (a), has a derived metric of class $C^{1}$. The lower bound implies (141) (the source's footnote 22), so (a) to (c) hold under it.
\end{enumerate}
Without (141) the source gives only continuity of $r$, $\phi$ and the metric (Theorem 1.1) and omits the proof; for Reissner-Nordstrom data (141) fails and $\nu(u, \bar V) = 0$.
\emph{Beyond one flat chart:} the Cauchy horizon is the future boundary of the maximal development of the data, and the extension of the field to it is read on the derived metric's charts. \emph{Provenance:} \cite{Dafermos2005}, Theorems 1.1 and 11.1 with (142) and (148) for (a) to (c), Theorems 1.2 and 12.4 for (d).

## technical
Dafermos's theorems on the interior of a charged black hole fed by a scalar field, in spherical symmetry, from data on a piece of the event horizon (where the field decays like an inverse power of the advanced time, the decay Price's law predicts) and an ingoing null segment. When the decay power exceeds one and an integrability condition on the outgoing rays holds (the source's (141), implied by the lower bound below and failing for exact Reissner-Nordstrom data), the solution near timelike infinity reaches a Cauchy horizon at a finite value of a rescaled advanced label; the area radius, the scalar field and the conformal factor of the derived metric extend continuously to it, with a positive conformal factor and a radius tending to the inner Reissner-Nordstrom radius towards timelike infinity; the derivative of the radius along the horizon's generators has a finite negative limit on each outgoing ray; and the scalar field has bounded variation along each outgoing ray. If in addition the field on the event horizon obeys a pointwise lower bound of inverse-power form, the renormalised Hawking mass tends to infinity along every outgoing ray (mass inflation), so no extension is continuously differentiable. In Gauge Theory Gravity these are statements about the gravitational field on the region where it is defined and about the limits of its derived metric; the Cauchy horizon itself needs more than one flat chart.

## lay
Inside a charged black hole that formed from collapse, radiation keeps falling in for ever, fading slowly. Dafermos proved what this does to the inner horizon in the simplest model, a spherical hole fed by a scalar field. The geometry stays continuous up to the inner horizon, so an observer reaches it in finite time, but the mass measured inside the hole grows without bound there, provided the infalling radiation does not fade too fast. This is taken from the literature.

## one-liner
For the spherical Einstein-Maxwell-scalar field with Price-law data on the event horizon ($p > 1$), the metric, radius and field extend continuously to the Cauchy horizon near $i^{+}$; given (141) (implied by the lower bound) the conformal factor stays positive, $\partial_{u}r$ has a finite negative limit and $\phi$ has bounded variation on each outgoing ray, and under a pointwise lower bound the Hawking mass blows up on every ray (Dafermos 2005).
