---
id: synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon
kind: claim
version: 1
title: 'The area radius as removal function at the spherical scalar-field Cauchy horizon'
status: proved
region: synthesis
subject: interior
tags: [tractors, horizons, limits, null-directions]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal (the route through the focusing equation of the radial light rays)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.tractor-transport-weak-null-crossing@5
  - synthesis.crossing-transport-tipler-threshold-sharp@5
  - interior.imported-tractor-connection@3
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry@1
  - synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_store_sign
- kind: check
  ref: check.py::check_radial_frame_parallel
- kind: check
  ref: check.py::check_schouten_split
- kind: check
  ref: check.py::check_area_radius_solves_removal
- kind: check
  ref: check.py::check_hawking_mass_identity
- kind: check
  ref: check.py::check_wave_identity
- kind: check
  ref: check.py::check_matter_components
- kind: check
  ref: check.py::check_integral_identities
- kind: check
  ref: check.py::check_profile_bookkeeping
- kind: check
  ref: check.py::check_label_invariance
lineage:
  motivated_by:
  - synthesis.charged-vaidya-cauchy-horizon-tractor-threshold
  - interior.imported-mass-inflation-stability
  - interior.filtration-cauchy-horizon-read-literature
extraction:
  open_problem: op.cauchy-horizon-transport
  flags:
  - 'beyond one flat chart: the Cauchy horizon as the future boundary of the maximal development and the extension of the field to it'
  note: >-
    Filed against op.cauchy-horizon-transport, attack item 1 (the spherically symmetric Einstein-Maxwell-scalar
    Cauchy horizon with Price-law tails meets the hypotheses of the weak null crossing theorem). Route: the
    removal equation y'' = nu^2 S y of synthesis.tractor-transport-weak-null-crossing is, along an outgoing
    radial null free-fall worldline of any spherically symmetric field, solved by the area radius itself
    (clause (ii), the focusing equation of the radial light rays read through the angular Jacobi field r e_x),
    so the stored theorem's gauge function is f = r'/r and the decay rates of the literature are not needed:
    the Tipler condition is automatic once r has a positive limit, and the L^1 condition is boundedness of the
    Hawking mass on the ray (given Dafermos's condition (141)). The literature enters only through the imported Facts
    synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon (arXiv
    1702.05715 v2 and the journal page) and
    synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry (looked up this session:
    arXiv gr-qc/0307013 v3 and the publisher record; theorem numbers of the arXiv version). Kill conditions
    registered before computing, none fired: (KC1) a component of R not integrable along the ray under the
    imported hypotheses (it is integrable: R = P(k, l) k with P(k, l) = -(8 pi/3) phi' l(phi) - e^2/(2 r^4),
    phi' integrable by bounded variation, l(phi) bounded by the wave equation); (KC2) r failing the removal
    equation with the store's sign or coefficient (it solves it exactly, check_area_radius_solves_removal);
    (KC3) the source not supplying a positive limit of r and bounded variation of phi (it supplies both). The
    run's kill condition on regularity (a stored Cauchy-horizon result assuming a regularity that the rigorous
    results refute) is not fired for the hypotheses tested here: continuity of D-transport along outgoing
    radial rays up to the horizon follows from the continuous extension alone (clause (v)), so it is not in
    tension with the C^2 inextendibility of Luk and Oh or with the absence of extensions with Christoffel
    symbols in L^s, s > 1 (Cameron and Sbierski, as recorded in the open problem), which concern the field on
    open sets and not transport along these curves. What is NOT settled: the continuation across the horizon
    (clause (vi) is conditional on one, and none is constructed; for the far side the source gives only a
    continuous extension, not one smooth beyond with finite Tipler integral and no surface layer); crossing
    curves other than outgoing radial light rays (timelike and non-radial curves, where the Schouten map has
    components the radial symmetry does not remove); genericity is reached only through the averaged lower bound
    of clause (vii), and there only for the failure of (1), (2) and (4); the slot and mass statements of (v)
    to (vii) also need Dafermos's condition (141), which the sources prove only under his pointwise lower bound
    (footnote 22 of Dafermos 2005; for Reissner-Nordstrom data (141) fails and d_u r tends to 0), and whether
    the averaged bound implies (141) is not settled here; the averaged bound's genericity is the second paper of Luk and Oh (arXiv:1702.05716, abstract checked,
    not imported), and clause (vii) combines two Facts whose data are both characteristic data on the event
    horizon near timelike infinity, asking the field to satisfy the hypotheses of both; one-ended collapse, Lambda > 0, charged scalar fields; Kerr (vacuum: S = 0, the
    question is the Levi-Civita one, clause (4) of the crossing theorem). Readings, argued and not part of the
    proof: the gauge function is f = (2m - r)/(2 r^2 l(r)), so the bottom-slot divergence of the stored theorem
    is the Hawking mass itself, and the lost datum of the crossing is mass inflation read in the tractor; the
    test (v)(4) is the H^1 form of strong cosmic censorship of Christodoulou restricted to one ray, and
    Luk and Oh's (5.18), int (d_V phi)^2/Upsilon dV = infinity on every ray of the first Cauchy horizon of
    two-ended data, is that test failing ray by ray (clause (c) of their Fact, not used in the proof, which
    uses their local clause (b)); so on the generic spherical Cauchy horizon tractor transport survives at
    most modulo one nilpotent direction, and on the rays near timelike infinity the Hawking mass, which Luk
    and Oh do not show to blow up, is unbounded by clause (vii) wherever (141) holds as well. Prior art,
    not premises: the focusing equation and the double-null form of the Einstein-Maxwell-scalar system are
    classical (Christodoulou; Dafermos 2005, Section 2, read this session); Poisson and Israel (1990) and Ori
    (1991) for mass inflation, as recorded in interior.imported-mass-inflation-stability. No novelty is claimed
    for clauses (i) to (iv), which are standard identities in the series' variables; what is new to the store
    is the identification of the removal function with the area radius and the verification of the crossing
    hypotheses on the scalar-field Cauchy horizon. Decisions for the maintainer: (1) whether the open problem's
    attack item 1 is marked answered on the approach side for outgoing radial rays, with the residue the
    continuation and the non-radial curves; (2) whether the two imported Facts are accepted (Leon accepts imports), or folded
    into interior.imported-mass-inflation-stability as new clauses;
    (3) whether the reading f = (2m - r)/(2 r^2 l(r)) should be added to the crossing theorem's note;
    (4) Dafermos's condition (141) (int kappa dv < infinity on the outgoing rays) is a hypothesis of (v) and of
    the mass and slot statements of (vii), named in the statement; whether the averaged lower bound implies it is
    an open residue. Regularity: the derived metric is assumed C^2 (not smooth); the crossing theorem's proof
    uses only a continuous Schouten map on the approach side, so C^2 suffices. Ledger:
    transport-absent (the mathematics is the focusing equation and the imported theorems; the tractor
    statements are the stored crossing theorem applied).
---

## formal
Let $(\hb, \Omega)$ be a spherically symmetric gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric reads, in background labels $(u, v, x, y)$ (a reading, Fact \claimref{synthesis.imported-gtg-dictionary}), as
\[
g = \Upsilon\,du\,dv - r^{2}q\,(dx^{2} + dy^{2}), \qquad q = \frac{4}{(1 + x^{2} + y^{2})^{2}},
\]
signature $(1,3)$, with $\Upsilon > 0$ and $r > 0$ of class $C^{2}$ in $(u, v)$. Let $\gamma$ be an outgoing radial null free-fall worldline $u = u_{0}$, with affine parameter $s$, $ds = \Upsilon\,dv/c$ for a constant $c > 0$, and primes for $d/ds$. Let $k = \hb^{-1}(\gamma')$ be its physical tangent and $l$ the physical vector of the background vector $(2/c)\,\partial_{u}$ (in components $k = (c/\Upsilon)\,\partial_{v}$, $l = (2/c)\,\partial_{u}$), and for a scalar $\psi$ write $l(\psi) = l \cdot \hb^{T}(\nabla\psi)$. In the notation of Proposition \claimref{synthesis.tractor-transport-weak-null-crossing}, with the tractor transport of Fact \claimref{interior.imported-tractor-connection} in the splitting of $g$:
\begin{enumerate}
\item[(i)] \emph{(The parallel frame; proved.)} $k$ and $l$ are null with $k \cdot l = 1$, and $k$, $l$ and the two unit angular physical vectors are $D$-parallel along $\gamma$. So $n := l$ is a $D$-parallel null vector, the conormal of the hypersurfaces $v = \text{const}$ (the covector $(\Upsilon/c)\,dv$), with $\nu = n \cdot k = 1$, and on physical vectors
\[
\Sch(k) = S\,\nu\,n + R, \qquad S = k \cdot \Sch(k), \qquad R = \bigl(l \cdot \Sch(k)\bigr)\,k,
\]
with no component along the sphere.
\item[(ii)] \emph{(The area radius is a removal function; proved.)} Along $\gamma$, $r'' = S\,r$. So $y = r$ solves the removal equation $y'' = \nu^{2}S\,y$ of the cited Proposition, with gauge function $f = r'/r$, half the expansion of the outgoing radial light rays, and wherever $S \le 0$ on $[s_{0}, s_{1}]$,
\[
\int_{s_{0}}^{s_{1}}|S|\,r\,ds = r'(s_{0}) - r'(s_{1}), \qquad \int_{s_{0}}^{s_{1}}(s_{1} - s)\,|S|\,r\,ds = r(s_{0}) + r'(s_{0})(s_{1} - s_{0}) - r(s_{1}).
\]
\item[(iii)] \emph{(The Hawking mass; proved.)} With $m$ the Hawking mass, $1 - 2m/r = -Q(\hb^{T}(\nabla r))$, one has $1 - 2m/r = -2\,r'\,l(r)$.
\item[(iv)] \emph{(Einstein-Maxwell-scalar matter; proved.)} If the field equation $\mathcal{G}(a) = -8\pi T(a)$ holds with $T$ the stress of a spherically symmetric Maxwell field of charge $e$ (the one which alone gives the Reissner-Nordstrom field of charge $e$) and of a real massless scalar field $\phi$, $T_{\phi}(a) = (a \cdot D\phi)\,D\phi - \tfrac12\,a\,Q(D\phi)$, $D\phi = \hb^{T}(\nabla\phi)$, then
\[
S = -4\pi\,\phi'^{2} \le 0, \qquad l \cdot \Sch(k) = -\tfrac{8\pi}{3}\,\phi'\,l(\phi) - \frac{e^{2}}{2r^{4}},
\]
and if $\phi$ obeys the wave equation, $\bigl(r\,l(\phi)\bigr)' = -\,l(r)\,\phi'$.
\item[(v)] \emph{(The approach to the Cauchy horizon; proved, given the imported Fact.)} Under the hypotheses of Fact \claimref{synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry} with $p > 1$ and its condition (141) (automatic under the lower bound of its clause (d)), there is $U > 0$ such that for every $u_{0} \in (0, U)$, in the label $V$ of its clause (a): $\gamma$ reaches the Cauchy horizon $V = \bar V$ at a finite affine parameter $s_{c}$; $r$ has a limit $r_{c} > 0$; the frame of (i) has a continuous limit there in the labels $(u, V, x, y)$, so $D$-transport along $\gamma$ extends continuously to $s_{c}$; $\phi'$ is integrable and $l(\phi)$ is bounded on $[s_{0}, s_{c})$, so $R$ has integrable components in that frame; $S \le 0$; and the Tipler-type integral $\int_{s_{0}}^{s_{c}}(s_{c} - s)|S|\,ds$ is finite. Every hypothesis of the cited Proposition that concerns the approach side therefore holds. Moreover the following are equivalent: (1) $\int_{s_{0}}^{s_{c}}|S|\,ds < \infty$; (2) $r'$ has a finite limit at $s_{c}$; (3) the Hawking mass is bounded along $\gamma$; (4) $\partial_{V}\phi$ is square-integrable in $V$ along $\gamma$. If they hold, the transport coefficient $A$ is integrable up to $s_{c}$ and every parallel tractor has a limit there. If they fail, $f = r'/r = (2m - r)/(2r^{2}\,l(r))$ is unbounded, and in the splitting of $g$ a parallel tractor has bounded components up to $s_{c}$ only if $\sigma(s_{c}) = 0$ and $\ip{n}{\mu(s_{c})} = 0$: the divergence is in the $\mathfrak g_{1}$ slot along $n$.
\item[(vi)] \emph{(Under mass inflation; proved, given the imported Fact.)} If moreover the lower bound of clause (d) of the Fact holds, then for every $u_{0} \in (0, U)$ the Hawking mass tends to infinity along $\gamma$, (1) to (4) fail, and the divergence is in the $\mathfrak g_{1}$ slot along $n$. If the field is continued across $V = \bar V$ with continuous derived metric, $D$-transport along $\gamma$ continuous across, smooth on the far side, with no surface layer, and on the far side $\Sch(k) = S\nu n + R$ with $R$ integrable and finite Tipler-type integral, then tractor transport across the Cauchy horizon along $\gamma$ exists and is defined exactly modulo $\exp(\R N_{n})$. No such continuation is constructed here.
\item[(vii)] \emph{(Under the averaged lower bound; proved, given the imported Facts.)} If the field satisfies the hypotheses of clause (b) of Fact \claimref{synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon}, then along every outgoing radial ray in the region of that clause $r' \to -\infty$ at the Cauchy horizon and $\int^{s_c}|S|\,ds = \infty$, so (1), (2) and (4) fail. If the field also satisfies the hypotheses of (v), including (141), then on every such ray in the region of (v) the divergence is in the $\mathfrak g_1$ slot along $n$, the Hawking mass tends to infinity along $\gamma$, and the crossing statement of (vi) holds. The pointwise lower bound is replaced by (141); the sources prove (141) only under the pointwise bound, and whether the averaged bound implies it is not settled.
\end{enumerate}

## technical
The open problem asks whether the tractor transport of the completion survives the crossing of a perturbed Cauchy horizon, for a named class of perturbations, and in which slot it fails. The class here is Dafermos's: a spherical charged black hole fed by a scalar field with Price-law decay on the event horizon. The key observation is geometric and holds for every spherically symmetric gravitational field: along an outgoing radial light ray, the radial null vectors and the unit angular vectors are parallel, the Schouten map applied to the tangent has one part along the conormal and one along the tangent itself, and the focusing equation of the radial rays says that the area radius $r$ solves exactly the removal equation $y'' = \nu^{2}Sy$ that the stored crossing theorem uses to absorb the divergence. So the stored theorem's change of splitting is by $f = r'/r$, half the expansion of the outgoing light rays, and the two integrals of its hypotheses become geometric: the Tipler-type integral is finite as soon as the radius has a positive limit, and the integral of $|S|$ is finite exactly when $r'$ stays bounded, which by the identity $1 - 2m/r = -2r'\,l(r)$ is boundedness of the Hawking mass on the ray. For scalar-field matter $S = -4\pi\phi'^{2}$, so the same test is square-integrability of the field's advanced derivative along the ray. Dafermos's theorems, under his integrability condition (141) on the outgoing rays (implied by his lower bound, failing for exact Reissner-Nordstrom data), supply the rest: the ray reaches the horizon at finite affine parameter, the radius has a positive limit, the radial parallel frame extends continuously (no integrable Christoffel symbols are needed), the field has bounded variation so the remaining part of the Schouten map is integrable, and under a pointwise lower bound on the event horizon the Hawking mass blows up on every ray. Luk and Oh's theorem gives the failure under an averaged lower bound (generic by their second paper, arXiv:1702.05716, not imported): the advanced derivative of the radius divided by the conformal factor tends to minus infinity on every ray near timelike infinity, which is $r' \to -\infty$, so the integral of $|S|$ diverges and, with Dafermos's negative limit of the derivative of the radius along the horizon's generators, available under his condition (141), the Hawking mass is unbounded on those rays. Then the transport reaches the horizon with its divergence confined to the bottom slot along the conormal, the gauge function being proportional to the Hawking mass, and across any continuation of the stated kind it is defined modulo one nilpotent direction. The exact checks compute the curvature of the double-null form from second-order jets at five rational points and verify the frame, the splitting of the Schouten map, the identity $r'' = Sr$, the mass identity, the wave-equation identity and the matter components, with integral identities and exponent bookkeeping on exact profiles.

## lay
Inside a charged black hole, radiation that keeps falling in piles up at the inner horizon, and the mass measured there grows without bound. The series has a theorem saying when its basic way of carrying geometric information along a path survives crossing such a surface: it survives up to one lost number, provided two integrals of the tidal stress behave. This result shows that, along light rays heading out through the inner horizon of a spherical charged hole, both integrals are governed by the size of the spheres the ray passes through: the first is always finite, and the second is finite exactly when the mass stays finite. Using Dafermos's mathematical theorems on such holes, the conditions of the theorem all hold on the way in, provided a technical integrability condition that he proves when the radiation fades slowly enough, and when the mass blows up, as it does for slowly fading radiation, the lost number is exactly the one the theory predicted, and it grows with the mass. What happens beyond the inner horizon is not decided here.

## one-liner
Along an outgoing radial light ray of a spherically symmetric field the area radius solves the removal equation ($r'' = Sr$), so on Dafermos's scalar-field Cauchy horizon (given his integrability condition on kappa) every approach-side crossing hypothesis holds, parallel tractors have limits iff the Hawking mass stays bounded on the ray, and under mass inflation, or Luk and Oh's averaged lower bound with that condition, the divergence is only in the nilpotent slot along the conormal.
