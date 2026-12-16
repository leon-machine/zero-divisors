---
id: synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only
kind: claim
version: 1
title: 'Rotation-covariant delay maps on the profile of a plane-fronted field'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, null-directions]
proposed_by:
  kind: ai
  session: 2026-12-15-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-15-daily
review: draft
derivations:
- name: main
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_a_displacement_changes_the_profile_by_an_affine_function
- kind: check
  ref: check.py::check_rotations_turn_the_free_directions_twice_and_trace_free_maps_four_times
- kind: check
  ref: check.py::check_covariant_maps_exist_only_from_degrees_zero_and_four
- kind: check
  ref: check.py::check_the_fourth_derivative_map_is_covariant_symmetric_and_trace_free
- kind: check
  ref: check.py::check_the_logarithmic_profile_has_eigenvalues_of_both_signs_at_every_sampled_point
lineage:
  motivated_by:
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against the attack item of 30 November of op.einstein-from-the-field-theory (the bound on derivatives
    from the requirement of no signal outside the light cone). Verdict, fixed for every level: model D is
    not excluded; the form of any polarisation dependence of the delay is classified under hypothesis (DL),
    locality included; the coefficient for model D is not computed here; (Q') is not derived. It does not
    compute the delay in any theory and it excludes no model. It proves two things a comparison of delays
    would rest on. First, which part of the delay of a wave of the two
    free directions that crosses a plane-fronted first-order field can depend on its polarisation, given
    that the delay is a linear and local function of the profile that is covariant under rotations of the
    transverse plane (Hypothesis (DL)): a symmetric trace-free map built from the fourth derivatives of the profile, and nothing else.
    Second, what a first-order displacement does to the profile: it adds any affine function of the transverse
    coordinates, so the part of the delay proportional to the profile itself has no sign at one ray that is
    invariant under displacements growing at large distance, while the fourth-derivative part is unchanged;
    with the profile fixed far away the delay relative to a reference impact parameter is invariant. Tests fixed before computing: (1) a
    covariant term with one, two or three derivatives of the profile, which would let a theory with two
    derivatives and no length give a delay that depends on the polarisation; none exists. (2) a displacement
    under which the sign of the common delay against the flat background changes; one exists, for every
    profile, and it grows at large distance. What it does not do: it does not show that the delay in a given theory is a map of this class
    (Hypothesis (DL) of the formal level, with its locality clause, used in the Reading only); it does not
    exclude model D or any other model; it does not compute the coefficient of
    the fourth-derivative term for the stored model D or show that it is not zero; it does not decide which
    cone the requirement of the conventions refers to beyond first order; and it does not derive the bound on
    derivatives. Prior art, not premises, read in this session only through summaries: the pages were
    found by search and a reading tool answered questions about them, so what follows is paraphrase of
    summaries, not quotation, and none of it was checked against the papers' own text. Camanho, Edelstein,
    Maldacena and Zhiboedov, arXiv:1407.5597 (summaries read of: introduction, section 2, section 3 in part,
    and the part of the page that treats four dimensions; not read: the appendices and the rest). The summary
    of the four-dimensional part says that a cubic curvature coupling enters the phase-shift matrix only with
    a flip of helicity and gives its two eigenvalues terms of opposite signs in $1/|b|^{4}$ beside a common
    logarithm, and that the logarithm's infrared length is removed by comparing with the same field far away;
    this was not verified against the paper and is not used; Gao
    and Wald, arXiv:gr-qc/0007021 (summaries read of: abstract, introduction, Theorem 1), whose introduction,
    as summarised, says that a linearised comparison of travel times with flat spacetime is gauge dependent. From memory, not read: that
    the profile of an impulsive plane-fronted wave is defined up to such terms (Aichelburg and Sexl; Dray and
    't Hooft). Ledger: transport-absent (representation theory of the rotations of a plane and one first-order
    displacement; no result of the transport principle is used).
---

## formal
\emph{Setting (self-contained; no stored result is a premise).} $\Cl(1,3)$ with signature $(+,-,-,-)$, a frame $e_{a}$ of the vectors with reciprocal frame $e^{a}$, a nonzero null vector $k$, orthogonal unit spacelike vectors $m_{1}, m_{2}$ orthogonal to $k$ ($Q(m_{i}) = -1$), the transverse plane $P = \mathrm{span}\{m_{1}, m_{2}\}$ with unit bivector $B_{P} = m_{1}m_{2}$, $B_{P}^{2} = -1$, and the two linear maps of the vectors
\[
n_{+}(a) = (a \cdot m_{1})m_{1} - (a \cdot m_{2})m_{2}, \qquad n_{\times}(a) = (a \cdot m_{1})m_{2} + (a \cdot m_{2})m_{1}, \qquad N_{k} = \mathrm{span}\{n_{+}, n_{\times}\} ,
\]
called here the two free directions, with the pairing $\ip{n}{n'} = \sum_{a}n(e_{a}) \cdot n'(e^{a})$ of linear maps of the vectors, for which $\ip{n_{+}}{n_{+}} = \ip{n_{\times}}{n_{\times}} = 2$ and $\ip{n_{+}}{n_{\times}} = 0$ (computed in the proof). A first-order field is a symmetric linear map $h$ of the vectors depending on the point $x$ of flat spacetime, and a displacement is a map $\Delta[\xi](a) = (a \cdot \nabla)\xi + \nabla(a \cdot \xi)$ for a vector field $\xi$. These are the objects of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}, as in its statement: there the same two maps span the directions that the first-order equations of the gravitational gauge field leave free at a null momentum, the pairing is the same, and the displacements at momentum $k$ are $a \mapsto (a \cdot k)\xi + (a \cdot \xi)k$, the maps $\Delta[\xi]$ with the gradient in place of the momentum. That theorem is named for comparison only; no clause below uses it. Put $u = k \cdot x$ and $y_{i} = -m_{i} \cdot x$, so that $m_{i} \cdot \nabla$ is $\partial_{i} = \partial/\partial y_{i}$ on functions of $y_{1}, y_{2}$. A \emph{plane-fronted first-order field} with \emph{profile} $f$ and front function $\chi$ is $h(a) = f(y_{1}, y_{2})\,\chi(u)\,(a \cdot k)\,k$. Let $\rho_{\theta}$ be the rotation of the vectors that fixes the vectors orthogonal to $P$ and has $\rho_{\theta}(m_{1}) = \cos\theta\,m_{1} + \sin\theta\,m_{2}$, $\rho_{\theta}(m_{2}) = \cos\theta\,m_{2} - \sin\theta\,m_{1}$; it acts on functions of $y$ by $(r_{\theta}f)(x) = f(\rho_{\theta}^{-1}x)$ and on linear maps of the vectors by $n \mapsto \rho_{\theta}n\rho_{\theta}^{-1}$. On $N_{k}$ let $J_{N}$ be the linear map with $J_{N}n_{+} = n_{\times}$, $J_{N}n_{\times} = -n_{+}$, and $S_{+}$, $S_{\times}$ the maps with $S_{+}n_{+} = n_{+}$, $S_{+}n_{\times} = -n_{\times}$, $S_{\times}n_{+} = n_{\times}$, $S_{\times}n_{\times} = n_{+}$; symmetric and trace-free refer to the pairing above, for which $n_{+}, n_{\times}$ are orthogonal of equal norm. For $n \in N_{k}$ put $n(\partial) = \nabla \cdot n(\nabla) = \sum_{i,j}(m_{i} \cdot n(m_{j}))\,\partial_{i}\partial_{j}$, so $n_{+}(\partial) = \partial_{1}^{2} - \partial_{2}^{2}$ and $n_{\times}(\partial) = 2\partial_{1}\partial_{2}$, and for a function $f$ of $y$ let $D^{4}f(b)$ be the linear map of $N_{k}$ with
\[
D^{4}f(b)\,n' = \sum_{n \in \{n_{+}, n_{\times}\}}\bigl(n(\partial)\,n'(\partial)f\bigr)(b)\;n ,
\]
with entries $d_{++} = (\partial_{1}^{2} - \partial_{2}^{2})^{2}f$, $d_{+\times} = 2\partial_{1}\partial_{2}(\partial_{1}^{2} - \partial_{2}^{2})f$, $d_{\times\times} = 4\partial_{1}^{2}\partial_{2}^{2}f$ at $b$. $\mathcal{H}$ is the real vector space of harmonic polynomials in $y_{1}, y_{2}$ ($(\partial_{1}^{2} + \partial_{2}^{2})f = 0$) and $\mathcal{H}_{m}$ its part of degree $m$.

\emph{Covariant delay maps.} A \emph{covariant delay map} is a real-linear map $M$ from $\mathcal{H}$ to the real-linear maps of $N_{k}$ with $M[r_{\theta}f] = \rho_{\theta}M[f]\rho_{\theta}^{-1}$ for every $\theta$ (on the right $\rho_{\theta}$ acts on $N_{k}$). \emph{Hypothesis (DL)}, used in the Reading only: in a given theory, at first order in a plane-fronted field and to leading order in the wavelength, a wave of the two free directions that crosses the field at the transverse point $b$ leaves with its front displaced along $k$ by $M[f_{b}]$ applied to its polarisation in $N_{k}$, where $f_{b}(y) = f(y + b)$ is the profile about $b$, harmonic near $b$, and $M$ is a covariant delay map fixed by the theory. Part of (DL) is locality: $M[f_{b}]$ depends on $f$ only through its Taylor expansion at $b$, as the sum of the values of $M$ on its homogeneous harmonic parts (so only on the parts of degree $0$ and $4$), and $M$ does not depend on the front function $\chi$ or on the frequency of the crossing wave except through constants fixed by the theory. (DL) is not derived here for any theory.
\begin{enumerate}
\item[(i)] \emph{(A displacement changes the profile by an affine function; proved.)} Let $\alpha, b_{1}, b_{2}$ be numbers, $\beta = b_{1}m_{1} + b_{2}m_{2}$, $g(x) = \alpha + \beta \cdot x = \alpha - b_{1}y_{1} - b_{2}y_{2}$, and $\chi$ a function of $u$ with $X' = \chi$ and $X_{2}' = X$. For $\xi(x) = g(x)\,X(u)\,k - X_{2}(u)\,\beta$,
\[
\Delta[\xi](a) = 2\,g(x)\,\chi(u)\,(a \cdot k)\,k .
\]
So the plane-fronted fields with front function $\chi$ and profiles $f$ and $f + 2g$ differ by a displacement, for every affine function $2g$ of $y_{1}, y_{2}$. For every $f$ and every $b$ there is therefore a displacement after which the profile vanishes at $b$, or has either sign there; $D^{4}f$ is unchanged. The displacement $\xi$ grows along $k$ behind the front and linearly in the transverse coordinates; it changes the profile at large distance. If the profile's behaviour at large distance is fixed (for a localised source, $-\kappa\log(y_{1}^{2} + y_{2}^{2})$ plus a constant), then among these displacements only a constant remains free, and $f(b) - f(b_{0})$ for a reference point $b_{0}$ is invariant.
\item[(ii)] \emph{(Rotations; proved.)} $\rho_{\theta}n_{+}\rho_{\theta}^{-1} = \cos 2\theta\,n_{+} + \sin 2\theta\,n_{\times}$ and $\rho_{\theta}n_{\times}\rho_{\theta}^{-1} = \cos 2\theta\,n_{\times} - \sin 2\theta\,n_{+}$: on $N_{k}$ the rotation is $\cos 2\theta + \sin 2\theta\,J_{N}$. The linear maps of $N_{k}$ are $\mathrm{span}\{\id, J_{N}\} \oplus \mathrm{span}\{S_{+}, S_{\times}\}$; conjugation by the rotation fixes $\id$ and $J_{N}$ and acts on $S \in \mathrm{span}\{S_{+}, S_{\times}\}$ as $S \mapsto (\cos 4\theta + \sin 4\theta\,J_{N})S$, with $J_{N}S_{+} = S_{\times}$, $J_{N}S_{\times} = -S_{+}$. Every such $S$ is symmetric and trace-free and anticommutes with $J_{N}$. On $\mathcal{H}_{m}$, $m \ge 1$, with basis $p_{m} = \br{z^{m}}_{0}$ and $q_{m}$ defined by $z^{m} = p_{m} + B_{P}q_{m}$, $z = y_{1} + B_{P}y_{2}$: $r_{\theta}p_{m} = \cos m\theta\,p_{m} + \sin m\theta\,q_{m}$ and $r_{\theta}q_{m} = \cos m\theta\,q_{m} - \sin m\theta\,p_{m}$.
\item[(iii)] \emph{(The covariant delay maps; proved; elementary representation theory of the rotations of a plane.)} $f \mapsto D^{4}f(0)$ is a covariant delay map; it vanishes on $\mathcal{H}_{m}$ for $m \neq 4$ and $D^{4}p_{4}(0) = 96\,S_{+}$, $D^{4}q_{4}(0) = 96\,S_{\times}$. The covariant delay maps are exactly the maps
\[
M[f] = f(0)\,(\alpha + \alpha' J_{N}) + (\gamma + \gamma' J_{N})\,D^{4}f(0), \qquad \alpha, \alpha', \gamma, \gamma' \in \R ,
\]
a real vector space of dimension four. In particular every covariant delay map vanishes on the harmonic polynomials that are homogeneous of degree $1$, $2$, $3$ or more than $4$: no covariant term carries one, two or three derivatives of the profile, or more than four.
\item[(iv)] \emph{(The part that depends on the polarisation has both signs; proved.)} For harmonic $f$, $d_{\times\times} = -d_{++}$, so $D^{4}f(b) = d_{++}S_{+} + d_{+\times}S_{\times}$ is symmetric and trace-free, and $d_{++} - B_{P}\,d_{+\times} = 8\,\partial_{z}^{4}f$ with $\partial_{z} = \tfrac12(\partial_{1} - B_{P}\partial_{2})$ acting on functions with values in $\mathrm{span}\{1, B_{P}\}$. For a covariant delay map and a harmonic polynomial $f$ (and, by the locality clause of (DL), which is then a hypothesis, for a profile that is harmonic near $b$), $M[f_{b}] - f(b)(\alpha + \alpha'J_{N}) = (\gamma + \gamma'J_{N})D^{4}f(b)$ is symmetric and trace-free, anticommutes with $J_{N}$, and has the eigenvalues $\pm\bigl((\gamma^{2} + \gamma'^{2})(d_{++}^{2} + d_{+\times}^{2})\bigr)^{1/2}$: one positive and one negative unless it is zero. $M[f_{b}]$ is symmetric for every $f$ exactly when $\alpha' = 0$.
\item[(v)] \emph{(The logarithmic profile; proved.)} For $f = -\kappa\log(y_{1}^{2} + y_{2}^{2})$, harmonic for $y \neq 0$, and $b \neq 0$: $d_{++} - B_{P}\,d_{+\times} = 48\kappa\,z^{-4}$ at $z = b_{1} + B_{P}b_{2}$, so $d_{++}^{2} + d_{+\times}^{2} = (48\kappa)^{2}/(b_{1}^{2} + b_{2}^{2})^{4}$ and $D^{4}f(b)$ has the eigenvalues $\pm 48\kappa/(b_{1}^{2} + b_{2}^{2})^{2}$, nowhere zero.
\end{enumerate}
\emph{Reading (argued).} \emph{Verdict.} Model D is not excluded; the form of any polarisation dependence of the delay is classified under hypothesis (DL), locality included; the coefficient for model D is not computed here; (Q$'$) is not derived. Grant (DL) for a theory. \emph{What can depend on the polarisation.} By (iii) and (iv) the delay is a common part $\alpha f(b)$, a part $\alpha' f(b)J_{N}$ that is not symmetric, and a symmetric trace-free part built from the fourth derivatives of the profile. If the map is symmetric the two polarisations can differ only through the last, and then one of them leaves ahead of the common part and the other behind it by the same amount, at every $b$ where $D^{4}f(b) \neq 0$; for the profile of a point source that is every $b$, by (v). The coefficients $\gamma, \gamma'$ multiply four more derivatives than $\alpha$, so they have the dimension of the fourth power of a length. A theory whose equations carry no length, as the stored first-order equations with a self-source of two derivatives, has $\gamma = \gamma' = 0$ by that count and gives both polarisations the same delay; a self-source with a coupling of dimension length to the fourth, as that of model D of \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}, can have $\gamma \neq 0$, and whether it does is a computation not made here. A published treatment of a cubic curvature coupling in four dimensions was read only through summaries, which report a correction of this form; that was not verified against the paper and nothing here rests on it (see the note). \emph{What a displacement changes.} By (i) the common part $\alpha f(b)$ changes by $\alpha$ times an arbitrary affine function evaluated at $b$ under a first-order displacement, and the trace-free part does not change. So the sign of the common delay of one ray against the cone of the flat background is not invariant under displacements that grow at large distance; with the profile fixed far away, the delay relative to a reference impact parameter is invariant; in four dimensions the vacuum profile of a localised source grows as a logarithm, so there is no representative that vanishes far from the source, and the reference is another impact parameter, not the flat background. The difference of the delays of the two polarisations at one $b$ is invariant, and so is the comparison of each with any wave whose delay is the common part alone. \emph{The requirement of the conventions.} The conventions require that no signal pass outside the light cone and name no cone; their stored grounds are of first order, where the only cone is that of the flat background. Whether, beyond first order, the cone meant is the null cone of the derived metric, which orders the matter's events, or the fastest cone of all fields, is not decided by any stored text, and this result does not decide it. Under either reading nothing here excludes model D or any other model: that would need (DL) for the model, its coefficient $\gamma$, and a reading of the requirement, none of which is established here. \emph{Limits.} (DL), with its locality clause, is assumed; leading order in the wavelength; first order in the plane-fronted field; four dimensions.

## technical
A wave of the two transverse trace-free directions that crosses a plane-fronted first-order gravitational field is delayed. In Einstein's theory the delay is the profile at the impact point, the same for both polarisations (standard, and not proved here); with a further self-source it can depend on the polarisation. This result fixes the form of that dependence from covariance alone, given that the delay is a linear, local, covariant function of the profile (Hypothesis (DL), assumed, locality included), and records what a displacement does to the profile. Verdict: model D is not excluded; the form of any polarisation dependence of the delay is classified under (DL); the coefficient for model D is not computed here; (Q$'$) is not derived.

A rotation of the transverse plane by an angle turns the two free directions by twice the angle. The linear maps of their span are therefore the identity and the generator of its rotations, which the rotation leaves alone, and the symmetric trace-free maps, which it turns by four times the angle. A harmonic polynomial of degree $m$ on the plane turns by $m$ times the angle. A linear map from profiles to maps of the two directions that commutes with the rotations must match these: it sees the value of the profile, through the identity and the generator, and the harmonic part of degree four, through the symmetric trace-free maps, and nothing else. The fourth-derivative map $D^{4}f$, with entries $(\partial_{1}^{2} - \partial_{2}^{2})^{2}f$, $2\partial_{1}\partial_{2}(\partial_{1}^{2} - \partial_{2}^{2})f$ and $4\partial_{1}^{2}\partial_{2}^{2}f$, realises the second, and every covariant map is a combination $f(0)(\alpha + \alpha'J_{N}) + (\gamma + \gamma'J_{N})D^{4}f(0)$. The trace-free part has eigenvalues of both signs whenever it is not zero; for the logarithmic profile of a point source they are $\pm 48\kappa/|b|^{4}$ times the coefficient.

The displacement $\xi = gX(u)k - X_{2}(u)\beta$, with $g$ an affine function whose gradient is the transverse vector $\beta$ and $X$, $X_{2}$ the first and second primitives of the front function, changes the plane-fronted field by $2g\chi(u)(a \cdot k)k$. So, under displacements that grow at large distance, the profile is defined up to an affine function and the common delay at one ray has no invariant sign; with the profile fixed far away only a constant is free and the delay relative to a reference impact parameter is invariant. The trace-free part is invariant in either case.

The check verifies the displacement identity on polynomial fields, the rotation of the free directions and of the maps for the rotation with cosine $3/5$, the dimensions $2, 0, 0, 0, 2, 0, 0, 0, 0$ of the spaces of maps commuting with that rotation from degrees $0$ to $8$, the covariance and the values of $D^{4}$ on degree four, and the eigenvalues for the logarithmic profile at four rational points.

Ledger: transport-absent: no result of the transport principle is used.

## lay
When a gravitational wave passes through the field of a fast-moving mass it is held back a little. In Einstein's theory the hold-up is the same whichever way the wave is polarised. Some proposed modifications of the theory make it depend on the polarisation, and a published argument uses that against such modifications: one polarisation would arrive too early.

This result does not compute the hold-up in any theory and rules out no theory, the series' own alternative model among them. It shows what form a dependence on polarisation must have, using only the symmetry of the situation under turning about the direction of travel. The two polarisations of a gravitational wave turn at twice the rate of an ordinary arrow, so anything that tells them apart must turn at four times the rate, and the only feature of the passing field that does so is a combination of its fourth derivatives. Two consequences follow, if the hold-up depends linearly and locally on the passing field (an assumption, not shown here). A theory with no built-in length scale cannot tell the polarisations apart. And when a theory does tell them apart, one polarisation is always ahead and the other behind by the same amount.

It also shows that the common hold-up of a single ray, compared with travel through empty flat space, has no definite sign unless the field far away is fixed: a change of description that alters the field only far away can shift it either way. Compared with the hold-up at a reference distance, it does have a definite sign. What is free of that ambiguity is the difference between the two polarisations.

## one-liner
A linear map from the profile of a plane-fronted first-order field to the linear maps of the two free directions that is covariant under rotations of the transverse plane is $f(b)(\alpha + \alpha'J_{N})$ plus $(\gamma + \gamma'J_{N})$ times the symmetric trace-free map of fourth derivatives, with eigenvalues of both signs, and a first-order displacement changes the profile by any affine function; that the delay of a crossing wave is such a map, locally in the profile, is a hypothesis (DL), not derived; model D is not excluded, its coefficient is not computed here, and (Q$'$) is not derived.
