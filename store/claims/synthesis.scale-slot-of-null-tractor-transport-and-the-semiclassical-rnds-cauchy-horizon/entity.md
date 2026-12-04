---
id: synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon
kind: claim
version: 1
title: 'Scale slot of null tractor transport, and the RNdS Cauchy horizon given (SC)'
status: proved
region: synthesis
subject: interior
tags: [tractors, horizons, null-directions, limits]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to bring the standard Cauchy-horizon results into the graph and to test the records against them)
- name: Claude Fable 5.2
  role: proposal (the routes and kill conditions of the adversarial attack, before the usage limit)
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
  - interior.imported-tractor-connection@3
  - synthesis.gtg-tractor-gauge-field-reproduces-tractor-connection@1
  - synthesis.imported-gtg-dictionary@2
  - synthesis.tractor-transport-weak-null-crossing@5
  - synthesis.crossing-transport-tipler-threshold-sharp@5
  - synthesis.charged-vaidya-cauchy-horizon-tractor-threshold@2
  - synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_scale_slot_obeys_the_null_jacobi_equation
- kind: check
  ref: check.py::check_scale_equation_profiles
- kind: check
  ref: check.py::check_rnds_radial_null_rays_have_zero_null_null_schouten
- kind: check
  ref: check.py::check_quantum_term_dominates_every_classical_exponential_tail
lineage:
  motivated_by:
  - synthesis.crossing-transport-tipler-threshold-sharp
  - synthesis.charged-vaidya-cauchy-horizon-tractor-threshold
  - synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon
extraction:
  open_problem: op.cauchy-horizon-transport
  note: >-
    Filed against op.cauchy-horizon-transport, from the question whether the records' Cauchy-horizon claims
    survive the instability results of the literature. Two findings. First, a structural one: along a null
    free-fall worldline the scale slot of tractor transport obeys a closed scalar equation whose coefficient is
    the single number q = k . Sch(k), so its fate at a crossing (the trichotomy of the stored sharp threshold
    result) needs neither the pure-radiation hypothesis of that result nor the integrable remainder, the
    parallel conormal or the continuous D-transport of the stored crossing theorem; the scale component and
    k . mu do not depend on the D-parallel frame. Second, an application: the exact Reissner-Nordstrom-de Sitter
    field has q = 0 along radial null rays (classical case (a)), and under the named hypothesis (SC), the
    null-null component of the semiclassical field equation along the background ray, the imported stress
    C/V^2 of Hollands, Wald and Zahn puts the crossing in case (c) for every Hadamard state when C is nonzero,
    and dominates every classical exponential tail of the stored charged Vaidya result, including the tails with
    beta > 1/2 for which that result gives a unique transport. Kill conditions registered before computing, none
    fired: (K1) sigma'' = q sigma fails as an identity of the stored transport generator for a Schouten value
    that is not pure radiation; (K2) the classical RNdS value of q on radial null rays is not zero; (K3) (SC)
    cannot be stated without fixing a backreacted field (it is stated as a hypothesis on the field along the
    ray, and whether a solution of the semiclassical equations meets it is not claimed). What is not settled:
    timelike crossing curves (the scale equation picks up -Q(k) rho and does not close); the middle and bottom
    slots without the stored hypotheses; whether a backreacted field exists that meets (SC); Kerr and
    Kerr-de Sitter (the imported Fact is for RNdS only; quantum fluxes at the inner horizon of Kerr are in the
    literature, not imported). Literature looked up for this entity on 4 December 2026 (abstract pages read
    through a summarising fetch): arXiv:1912.06047 (Hollands, Wald, Zahn), abstract confirming the form C/V^2
    along a radial null geodesic crossing the Cauchy horizon transversally, V affine, C state-independent and
    generically nonzero, and the authors' reading that this suffices to make the horizon a strong curvature
    singularity; the Fact itself was imported and checked on 1 November 2026. Prior art, not premises: the
    equation sigma'' = P(k, k) sigma for the scale of a parallel tractor along a null geodesic is the standard
    projective-parameter equation of null geodesics in conformal geometry (cited from memory); the classical
    instability literature (Luk and Oh, arXiv:1702.05715, Theorem 5.5; Cameron and Sbierski, arXiv:2609.05167)
    bears on the classical branch and is recorded with the open problem, not used here. Decisions for the
    maintainer: (1) whether (SC) stays a hypothesis local to this result (it is kept local; no assumes edge is
    declared); (2) whether the open problem's text records that the beta > 1/2 uniqueness branch of the charged
    Vaidya result is classical only. Remark (a link with the stored area-radius result, cited by mention and not pinned): for any spherically symmetric field meeting (SC), the area radius obeys r'' = q r on the radial ray (Raychaudhuri; clause (ii) of synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon), so by clause (ii)(c) here r has no finite positive limit at s_c, and for C > 0 with exact inverse-square behaviour r tends to 0. So a backreacted spherical field meeting (SC) has no Cauchy horizon of positive area along that ray: its crossing is into a Tipler-strong singularity, in line with the reading of Hollands, Wald and Zahn. This bears on (K3) and on whether the RNdS Cauchy horizon is the right name under (SC) (argued). Remark (the deposit chain, cited by mention, not pinned, so that no postulate enters the cone): the Hadamard deposit premise (synthesis.hadamard-deposit-premise) already stops at any Cauchy horizon; clause (iv) shows that, given (SC) and C nonzero, tractor transport stops there too for every Hadamard scalar state, so the deposit chain and the transport stop together. The imported Fact is for a scalar field, C is generically (not always) nonzero, and (SC) is a named hypothesis. Ledger: transport-absent.
---

## formal
Let $(\hb, \Omega)$ be a gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) with derived metric $g$, and let $\gamma : [s_{0}, s_{c}) \to M$ be a null worldline of $D$-parallel velocity (a null geodesic of $g$) with affine parameter $s$, physical tangent $k = \hb^{-1}(\gamma')$, $Q(k) = 0$. Write the tractor transport along $\gamma$ (the transport of the $\Cl(2,4)$ gauge field of Theorem \claimref{synthesis.gtg-tractor-gauge-field-reproduces-tractor-connection}, in the splitting of $g$, Fact \claimref{interior.imported-tractor-connection}) on tractors $V = \sigma\nInf + \mu + \rho\nO$ as in Proposition \claimref{synthesis.tractor-transport-weak-null-crossing}, and put
\[
q(s) := k\cdot\Sch(k), \qquad t := s_{c} - s,
\]
the null-null value of the Schouten map along $\gamma$. Then:
\begin{enumerate}
\item \emph{(The scale equation.)} For every parallel tractor, $\sigma' = k\cdot\mu$ and $\sigma'' = q\,\sigma$ on $[s_{0}, s_{c})$, whatever the other components of $\Sch(k)$ are; every solution of $y'' = qy$ is the scale component of a parallel tractor. In the notation of the stored crossing theorem, $\Sch(k) = S\nu n + R$ with $R\cdot k = 0$ (for example $R$ a multiple of $k$) gives $q = \nu^{2}S$: the solutions $y$ of its removal equation are exactly the scale components of parallel tractors. For a timelike tangent the equation is $\sigma'' = q\sigma - Q(k)\rho$ and does not close.
\item \emph{(The trichotomy from $q$ alone.)} Suppose $q$ has a fixed sign on some $[s_{1}, s_{c})$. (a) If $\int^{s_{c}}|q|\,ds < \infty$, then $\sigma$ and $k\cdot\mu$ have finite limits at $s_{c}$ for every parallel tractor. (b) If $\int^{s_{c}} t\,|q|\,ds < \infty$, then $\sigma$ has a finite limit $\sigma(s_{c})$ for every parallel tractor and $V \mapsto \sigma(s_{c})$ is a nonzero linear form; if moreover $\int^{s_{c}}|q|\,ds = \infty$, then $k\cdot\mu$ is unbounded on every parallel tractor with $\sigma(s_{c}) \neq 0$, so the parallel tractors with $k\cdot\mu$ bounded lie in the hyperplane $\sigma(s_{c}) = 0$. (c) If $\int^{s_{c}} t\,|q|\,ds = \infty$, no parallel tractor has a scale component with a finite nonzero limit at $s_{c}$; if $q \ge 0$, some parallel tractor has $\sigma \to +\infty$. None of these uses a parallel null conormal, an integrable remainder of $\Sch(k)$, continuity of $D$-transport across $s_{c}$ or the absence of a surface layer; $\sigma$ and $k\cdot\mu$ do not depend on the $D$-parallel frame.
\item \emph{(Inverse-square profiles.)} If $t^{2}q \to -\kappa$ with $\kappa \neq 0$, case (c) holds. If $q = -\kappa t^{-2}$ exactly: for $\kappa > 0$ every parallel tractor has $\sigma \to 0$ (the solutions are $t^{e_{1}}, t^{e_{2}}$ with $0 < e_{1}, e_{2} < 1$ for $\kappa < \tfrac14$, $t^{1/2}, t^{1/2}\log t$ for $\kappa = \tfrac14$, and $t^{1/2}\cos(\omega\log t)$, $t^{1/2}\sin(\omega\log t)$ with $\omega^{2} = \kappa - \tfrac14$ for $\kappa > \tfrac14$); for $\kappa < 0$, $\sigma$ is unbounded off a line of solutions.
\item \emph{(The Reissner-Nordstr\"om-de Sitter crossing, classically and given (SC).)} Let the derived metric be that of a charged hole with cosmological constant $\Lambda$ (the field of Proposition \claimref{synthesis.charged-vaidya-cauchy-horizon-tractor-threshold} with $m$ constant), and $\gamma$ a radial null free-fall worldline crossing the Cauchy horizon transversally at $s_{c}$. Classically $\Sch(k) = (\tfrac{\Lambda}{6} - \tfrac{e^{2}}{2r^{4}})k$, so $q = 0$, $\sigma'' = 0$, and case (a) holds. \emph{Hypothesis (SC):} $\gamma$, its affine parameter and its $D$-parallel frame are those of a gravitational field whose Schouten map satisfies, along $\gamma$, $k\cdot\Sch(k) = k\cdot\Sch_{\mathrm{RNdS}}(k) - 4\pi\langle T(k, k)\rangle_{\omega}$, the null-null component of the semiclassical field equation (store sign, $\Ric(k, k) = -8\pi T(k, k)$, units $G = \hbar = c = 1$), with $\langle T\rangle_{\omega}$ the renormalised stress of a free real scalar field in a Hadamard state $\omega$ of the Reissner-Nordstr\"om-de Sitter field. Given (SC), Fact \claimref{synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon} gives $t^{2}q \to -4\pi C$ with $C$ independent of $\omega$, and if $C \neq 0$ case (c) holds in every Hadamard state: no parallel tractor has a scale component with a finite nonzero limit at the Cauchy horizon (for exact inverse-square behaviour, every scale component tends to zero when $C > 0$). Every exponential tail of the stored charged Vaidya result has $q = S$ comparable to $t^{2\beta - 2}$, hence $\int t|q| < \infty$ and $t^{2}q \to 0$ for every $\beta > 0$: a classical tail never reaches case (c), and a term with $C \neq 0$ is larger near $s_{c}$ for every $\beta$, including the tails with $\beta > \tfrac12$ for which that result gives a unique transport. \emph{Beyond one flat chart.} The Cauchy horizon and the crossing are read on the manifold assembled from the derived metric's charts, as in the stored crossing results; the statements are about the approach side $[s_{0}, s_{c})$.
\end{enumerate}

## technical
Tractor transport along a light ray has three slots. The top one, the scale $\sigma$, turns out to obey a closed second-order equation of its own along any null free-fall worldline: $\sigma'' = q\sigma$, where $q = k\cdot\Sch(k)$ is the null-null value of the Schouten map. Nothing else of the Schouten map enters, because the other components reach the scale slot only through $\rho Q(k)$, which vanishes on a null tangent. This is the Jacobi-type equation of the stored crossing theorem's removal step, so its solutions are exactly the scale components of parallel tractors. The trichotomy of the stored sharp threshold result then holds for the scale slot with no pure-radiation hypothesis, no integrable remainder, no parallel conormal and no continuity of Levi-Civita transport: if $\int|q|$ is finite, $\sigma$ and $k\cdot\mu$ have limits; if only the Tipler-type integral $\int t|q|$ is finite, $\sigma$ has a limit but $k\cdot\mu$ blows up unless $\sigma$ tends to zero; if the Tipler-type integral diverges, no scale component has a finite nonzero limit. An inverse-square profile $q \sim -\kappa t^{-2}$ is always in the last case. On the exact Reissner-Nordstr\"om-de Sitter field radial null rays have $q = 0$, so classically the scale slot crosses the Cauchy horizon without trouble. The imported result of Hollands, Wald and Zahn says that a quantum scalar field in any Hadamard state has $\langle T_{VV}\rangle \sim C/V^{2}$ along such a ray, with $C$ state-independent and generically nonzero. Under the stated hypothesis (SC), that this stress enters the null-null component of the field equation along the ray, $q \sim -4\pi C t^{-2}$, and the crossing is in the last case whatever the state. A classical exponential tail of the stored charged Vaidya result is always weaker, $t^{2}q \to 0$, so the uniqueness that result finds for tails with $\beta > \tfrac12$ is a classical statement; given (SC), the semiclassical term is larger near the horizon at every $\beta$ (the semiclassical term on the Vaidya field itself is not claimed). Whether a solution of the semiclassical equations meets (SC) is not claimed. The checks verify the scale identity in $\Cl(2,4)$ for Schouten values that are not pure radiation, the Euler exponents and profile integrals, and the Schouten values on radial null rays, exactly.

## lay
Inside a charged black hole there is an inner horizon. The programme carries its structure across such horizons by tractor transport, which has three parts. This result shows that the top part, the overall scale, follows a simple equation of its own along any light ray, controlled by a single number measuring how strongly matter focuses the ray. That makes its fate at the horizon easy to read off, without the extra conditions the earlier results needed. For a charged hole in a universe with a positive cosmological constant, the classical geometry leaves this part untouched. But quantum fields in any regular state pile up energy at that horizon at a rate growing like the inverse square of the distance to it, a known result. If that energy is allowed to act on the geometry along the ray, the scale part can no longer be carried across with a finite nonzero value, whatever the quantum state. This beats every classical tail of infalling radiation, including the ones for which the transport was found to cross uniquely. So that uniqueness is a classical statement; whether it survives the quantum term on that field is not decided here.

## one-liner
Along any null free-fall worldline the scale slot of tractor transport obeys $\sigma'' = (k\cdot\Sch(k))\,\sigma$ alone, so its fate at a crossing follows from $k\cdot\Sch(k)$; given hypothesis (SC), the Hadamard stress $C/V^{2}$ puts the Reissner-Nordstr\"om-de Sitter Cauchy horizon past the Tipler threshold for every state when $C \neq 0$, larger near the horizon than every classical exponential tail of the charged Vaidya result.
