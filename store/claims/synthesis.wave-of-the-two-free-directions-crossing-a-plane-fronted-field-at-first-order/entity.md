---
id: synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order
kind: claim
version: 1
title: 'A wave of the two free directions across a plane-fronted field, at first order'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, null-directions]
proposed_by:
  kind: ai
  session: 2026-12-17-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-17-daily
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_first_order_symbol_is_symmetric_and_scales_the_outgoing_free_directions
- kind: check
  ref: check.py::check_einstein_cross_term_is_minus_the_square_of_k_dot_l_times_the_identity
- kind: check
  ref: check.py::check_curvature_squared_cross_term_is_trace_free_on_the_cone_plus_a_front_term
- kind: check
  ref: check.py::check_on_the_cone_displacements_and_rotation_parts_of_either_leg_change_nothing
- kind: check
  ref: check.py::check_off_the_cone_the_plane_fronted_leg_changes_the_pairing_by_a_multiple_of_the_square_of_p
- kind: check
  ref: check.py::check_equation_along_the_front_pole_part_and_the_logarithmic_profile
lineage:
  motivated_by:
  - synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.second-order-stress-of-the-first-order-gravitational-field
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against the attack item of 30 November of op.einstein-from-the-field-theory (the bound on derivatives
    from the requirement of no signal outside the light cone) and the two items its record lists as not done:
    the term of Einstein's theory in the normalisation in which the term of the stored model D was computed,
    and the passage from the term on the cone to a delay. Verdict, fixed for every level: Einstein's cross
    term is computed and is a multiple of the identity of the two free directions; the stored classification
    of delay maps under Hypothesis (DL) is thereby tested in the one theory where the answer is known, and
    passes; the coefficient of model D is a number with its normalisation; the passage to the field behind the
    front is proved at first order in the plane-fronted field under the named hypothesis (NS). Model D is not
    excluded and (Q') is not derived: the requirement of the conventions names no cone beyond first order, a
    first-order change of a wave is read as a displacement of its front only by an argued step, and whether
    the fourth-derivative term is resolvable for a wave of short wavelength behind a thin front is not decided
    here. The setting is self-contained: the stored results on the second-order stress, on the four models,
    on delay maps and on the two free directions are compared with at version 1, 1, 1 and 2 and are not
    premises. The definition of the gravitational field is the stored one. Tests fixed before the computation:
    (1) a trace-free part or a part along J_N in Einstein's term (none); (2) a dependence on first-order
    displacements or rotations of either leg (none on the cone: proved for model D, computed on samples for Einstein's term; off the cone the plane-fronted leg changes the
    pairing by a multiple of Q(p), clause (iv)); (3) the term in the derivative of the front function, and
    constrained components at the same order (the term is a multiple of the identity and of Q(q), and drops
    on the cone; the pairing with the outgoing free directions does not see the constrained components,
    clause (i)); (4) a coefficient of model D that vanishes (it does not); (5) the same computation on inputs
    for which the answer is not the identity (model D's term; a wave leg off the free directions). Not run
    here: a wave of helicity one, a scalar beyond the remark of the Reading, and the stored model C (stored at
    first order only). Prior art,
    not premises: Camanho, Edelstein, Maldacena and Zhiboedov, arXiv:1407.5597, from memory and from the
    summaries recorded with the stored result on delay maps (the eikonal phase of a wave crossing a shock,
    with a cubic curvature term giving the two polarisations terms of opposite signs in the inverse fourth
    power of the impact parameter); nothing of it was read in the session that produced this result and
    nothing is imported. Ledger: transport-absent (the second order of the Einstein map of the stored
    gravitational field and one curvature-squared self-source; no result of the transport principle is used).
---

## formal
\emph{Setting (self-contained; no stored result is a premise).} $\Cl(1,3)$ with signature $(+,-,-,-)$, frame $e_{a}$ with reciprocal frame $e^{a}$, and a gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}, with its Einstein map $\mathcal{G}$ on physical vectors in the store's sign and $\Omega$ fixed by the torsion equation of its clause (f)). Let $k, l$ be null vectors with $k \cdot l \neq 0$, and $m_{1}, m_{2}$ unit spacelike vectors orthogonal to $k$, to $l$ and to each other ($Q(m_{j}) = -1$). Let $q = q_{1}m_{1} + q_{2}m_{2}$, $\lambda$ a number, and
\[
k_{1} = q + \lambda k, \qquad p = l + k_{1}, \qquad Q(p) = Q(q) + 2\lambda\,(k \cdot l), \qquad \lambda_{0} = -\frac{Q(q)}{2\,k \cdot l} ,
\]
so $p$ is null exactly at $\lambda = \lambda_{0}$. Put $m_{j}' = m_{j} - \dfrac{m_{j} \cdot q}{k \cdot l}\,k$; these are orthogonal to $p$ and to $k$ for every $\lambda$. They are the $m_{j}$ carried by the rotor $R_{v} = 1 + \tfrac12 kv$, $v = -q/(k \cdot l)$, which fixes $k$ and carries $l$ to the null vector $p_{0} = l + q + \lambda_{0}k$: $m_{j}' = R_{v}m_{j}\tilde R_{v}$. This is the identification of the free directions at $l$ with those at $p_{0}$ used throughout, by the rotor that fixes the null direction of the plane-fronted field; a statement that a map of the two free directions is a multiple of the identity is relative to it (with another pair of unit vectors at $p_{0}$ the same map is composed with a rotation or a reflection of the pair, and what does not depend on the pair is that its two singular values are equal; computed instance: for $k = e_{0} + e_{3}$, $l = e_{0} - e_{3}$, $q = m_{1} + m_{2}$ and the pair carried instead by the rotation that fixes the timelike vector $e_{0} + \tfrac12 e_{2}$ and carries $l$ to $p_{0}$, Einstein's map is $-(k \cdot l)^{2}$ times the rotation with entries $\tfrac{7}{25}$, $\tfrac{24}{25}$, not a multiple of the identity). A component whose $q$ is not orthogonal to $l$ is of the same form: $q = \tilde q + ck$ with $\tilde q \cdot l = 0$, $c = q \cdot l/k \cdot l$, so $e^{q \cdot x} = e^{\tilde q \cdot x}e^{cu}$, which shifts $\lambda$ by $c$; the $m_{j}$ are taken orthogonal to $l$ by the same shift along $k$. For a vector $x$, $P_{x}(a) = (a \cdot x)\,x$. The two free directions at $l$ and the outgoing ones are
\[
n_{+} = P_{m_{1}} - P_{m_{2}}, \quad n_{\times}(a) = (a \cdot m_{1})m_{2} + (a \cdot m_{2})m_{1}, \qquad n_{+}', n_{\times}' \ \text{the same with } m_{j}' \text{ in place of } m_{j} ,
\]
with the pairing $\ip{A}{B} = \sum_{a}A(e_{a}) \cdot B(e^{a})$ of linear maps of the vectors. For a symmetric map $h$ and a vector $p$ the first-order symbol is
\[
E_{p}[h](a) = \tfrac12\bigl(Q(p)\,h(a) + (a \cdot p)\,p\,\tr h - (a \cdot p)\,h(p) - p\,(a \cdot h(p))\bigr) - \tfrac12\,a\,\bigl(Q(p)\,\tr h - p \cdot h(p)\bigr) ,
\]
the displacements at $p$ are $\Delta_{p}[\xi](a) = (a \cdot p)\,\xi + (a \cdot \xi)\,p$, and the first-order curvature symbol is $\mathcal{R}_{p}[h](B) = -\tfrac12\,p \wedge h(B \cdot p)$.

\emph{Second order.} For smooth fields $H_{1}, H_{2}$ of linear maps of the vectors let $\hb_{\varepsilon} = \id + \varepsilon H_{1} + \varepsilon^{2}H_{2}$ and $\mathcal{G}_{\varepsilon} = \varepsilon\,\mathcal{G}^{(1)}[H_{1}] + \varepsilon^{2}\bigl(\mathcal{G}^{(1)}[H_{2}] + \mathcal{G}^{(2)}[H_{1}]\bigr) + O(\varepsilon^{3})$; to a field $H$ belongs the first-order field $h = -(H + H^{T})$, $H^{T}$ the adjoint. On formal exponentials, $\mathcal{G}^{(1)}[M e^{p \cdot x}] = e^{p \cdot x}\,\mathcal{G}^{(1)}_{p}[M]$ for a constant map $M$, and the part of $\mathcal{G}^{(2)}[M_{s}e^{k_{1} \cdot x} + M_{w}e^{l \cdot x}]$ bilinear in $M_{s}$ and $M_{w}$ is $e^{p \cdot x}\,C^{E}_{p}(M_{s}, M_{w})$. For symmetric maps $h_{s}, h_{w}$ let
\[
a \cdot \Theta_{p}(h_{s}, h_{w})(b) = (p \wedge a) \cdot \bigl(\mathcal{R}_{k_{1}}[h_{s}]\mathcal{R}_{l}[h_{w}] + \mathcal{R}_{l}[h_{w}]\mathcal{R}_{k_{1}}[h_{s}]\bigr)(p \wedge b) .
\]
Two second-order equations are compared: $\mathcal{G}^{(1)}[H_{2}] + \mathcal{G}^{(2)}[H_{1}] + \ell^{4}\,\Theta[h_{1}] = -8\pi G\,T_{2}$, with $\Theta[h]$ the field whose part bilinear in two exponentials is $e^{p \cdot x}\Theta_{p}$; $\ell = 0$ is Einstein's theory, and $\ell \neq 0$, a length, is the model with a self-source quadratic in the first-order curvature (model D of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}, clause (viii), named for comparison).

\emph{The crossing.} A plane-fronted first-order field with profile $f$ and front function $\chi$ is $h(a) = f\,\chi(u)\,(a \cdot k)\,k$, $u = k \cdot x$, $f$ a function of $y_{j} = -m_{j} \cdot x$. Its component with $f = e^{q \cdot x}$ and $\chi = e^{\lambda u}$ is $P_{k}\,e^{k_{1} \cdot x}$. Take $H_{1} = -\tfrac12\bigl(P_{k}\,e^{k_{1} \cdot x} + n_{b}\,e^{l \cdot x}\bigr)$, $b \in \{+, \times\}$, so that $h_{1} = P_{k}\,e^{k_{1} \cdot x} + n_{b}\,e^{l \cdot x}$, and let $H_{sw}\,e^{p \cdot x}$ be the part of $H_{2}$ bilinear in the two, $h_{sw} = -(H_{sw} + H_{sw}^{T})$. \emph{Hypothesis (NS)}: the part of $T_{2}$ bilinear in the two is left out (it is carried by the matter that sources the plane-fronted field). Under (NS) the equation for $H_{sw}$ is $\mathcal{G}^{(1)}_{p}[H_{sw}] = -C_{p}$ with $C_{p} = C^{E}_{p}(-\tfrac12 P_{k}, -\tfrac12 n_{b}) + \ell^{4}\,\Theta_{p}(P_{k}, n_{b})$. Write
\[
M^{E}_{ab} = \ip{n_{a}'}{C^{E}_{p}(-\tfrac12 P_{k}, -\tfrac12 n_{b})}, \qquad M^{D}_{ab} = \ip{n_{a}'}{\Theta_{p}(P_{k}, n_{b})}, \qquad a, b \in \{+, \times\} .
\]
\begin{enumerate}
\item[(i)] \emph{(The components along the outgoing free directions obey a scalar equation; proved, the first identity by an exact verification on a basis.)} $\mathcal{G}^{(1)}_{p}[M] = E_{p}[-(M + M^{T})]$ for every map $M$ and vector $p$. $E_{p}$ is symmetric for the pairing, $\ip{A}{E_{p}[B]} = \ip{E_{p}[A]}{B}$ for symmetric $A, B$, and $E_{p}[n] = \tfrac12 Q(p)\,n$ for every symmetric trace-free $n$ with $n(p) = 0$. The maps $n_{+}'$, $n_{\times}'$ are such maps for every $\lambda$, with $\ip{n_{a}'}{n_{b}'} = 2\delta_{ab}$. Hence for every solution $H_{sw}$,
\[
\tfrac12\,Q(p)\,\ip{n_{a}'}{h_{sw}} = -\bigl(M^{E}_{ab} + \ell^{4}M^{D}_{ab}\bigr) ,
\]
and the left side is unchanged when $h_{sw}$ is changed by a displacement at $p$ or $H_{sw}$ by an antisymmetric map. The components of $h_{sw}$ off the outgoing free directions do not enter.
\item[(ii)] \emph{(Einstein's cross term; proved, by a bound on degrees and an exact verification on ten points.)} With $T_{j}(a) = (a \cdot m_{j})\,k + (a \cdot k)\,m_{j}$ and $C_{b} = C^{E}_{p}(-\tfrac12 P_{k}, -\tfrac12 n_{b})$, for all $q$ and $\lambda$,
\[
\ip{n_{a}}{C_{b}} = -(k \cdot l)^{2}\,\delta_{ab}, \qquad \ip{T_{j}}{C_{b}} = 0, \qquad \ip{P_{k}}{C_{b}} = 0, \qquad\text{hence}\qquad M^{E}_{ab} = -(k \cdot l)^{2}\,\delta_{ab} .
\]
It is a multiple of the identity, with no trace-free part and no antisymmetric part, on the cone and off it, with the free directions identified by the rotor that fixes $k$ as in the setting, and in this representative it does not depend on $\lambda$.
\item[(iii)] \emph{(The curvature-squared cross term; proved likewise.)} With $n_{a}(q, q) = q \cdot n_{a}(q)$, for all $q$ and $\lambda$,
\[
M^{D}_{ab} = -\tfrac12\,(k \cdot l)^{2}\Bigl(n_{a}(q, q)\,n_{b}(q, q) - \tfrac12\,Q(q)^{2}\,\delta_{ab}\Bigr) - \tfrac14\,(k \cdot l)^{2}\,Q(q)\,Q(p)\,\delta_{ab} .
\]
The first term is symmetric and trace-free, the same on the cone and off it; the second is a multiple of the identity that vanishes on the cone and wherever $Q(q) = 0$. $\Theta_{p}(P_{k}, n_{b})$ is a symmetric map that annihilates $p$, for every $\lambda$.
\item[(iv)] \emph{(First-order displacements and rotations; the statement for $\Theta$ proved, the statement for $C^{E}$ computed on the samples of the check.)} $\mathcal{R}_{k_{1}}[\Delta_{k_{1}}[\xi]] = 0$, so $M^{D}$ is unchanged by displacements of either leg at its momentum, and it does not see antisymmetric parts. $M^{E}$ on the cone is unchanged when either leg is changed by a displacement at its momentum, $M \mapsto M - \xi\,(a \cdot k_{1})$ or $M - \xi\,(a \cdot l)$, or by an antisymmetric map. Off the cone a displacement of the wave leg still changes nothing, for these outgoing directions, which annihilate $k$ (for outgoing directions that do not, the change is a multiple of $Q(q)$, since the first-order Einstein map of the plane-fronted leg is $\tfrac12 Q(q)P_{k}$), and such a change of the plane-fronted leg changes $M^{E}$ by $Q(p)$ times a matrix that does not depend on $\lambda$: by (i) that is a change of $h_{sw}$ by a field of the same dependence on $u$ as the front function. So the value on the cone is the invariant (for $\Theta$ proved, for $C^{E}$ on the samples computed), and the absence of $\lambda$ in (ii) is a property of the symmetric representative $-\tfrac12 P_{k}$.
\item[(v)] \emph{(The equation along the front and its solution; proved.)} Let the front function be any smooth $\chi$ that vanishes for $u < 0$, the plane-fronted component being $P_{k}\,\chi(u)\,e^{q \cdot x}$, and write $\ip{n_{a}'}{h_{sw}} = A_{ab}(u)\,e^{(l + q) \cdot x}$. Let $M(\lambda) = M^{E} + \ell^{4}M^{D} = M_{0} + (\lambda - \lambda_{0})\,M_{1}$ with $M_{0} = M(\lambda_{0})$ and $M_{1} = -\tfrac12\,\ell^{4}\,(k \cdot l)^{3}\,Q(q)\,\id$. Then (i) reads $(k \cdot l)\bigl(\tfrac{d}{du} - \lambda_{0}\bigr)A = -M\bigl(\tfrac{d}{du}\bigr)\chi$, and its solution that vanishes for $u < 0$ is
\[
A(u) = -\frac{1}{k \cdot l}\Bigl(M_{0}\,X_{0}(u) + M_{1}\,\chi(u)\Bigr), \qquad X_{0}(u) = \int_{0}^{u}e^{\lambda_{0}(u - u')}\chi(u')\,du' .
\]
The second term vanishes outside the support of $\chi$. If $\chi$ vanishes for $u > w$, then for $u > w$ the components are those of a solution of the first-order equation at the null momentum $p_{0} = l + q + \lambda_{0}k$, $A(u) = -(k \cdot l)^{-1}M_{0}\,\hat\chi\,e^{\lambda_{0}u}$ with $\hat\chi = \int e^{-\lambda_{0}u'}\chi(u')\,du'$: the amplitude behind the front is the pairing on the cone. Explicitly
\[
A(u) = (k \cdot l)\,X_{0}(u)\Bigl(\id + \tfrac{\ell^{4}}{4}\,S(q)\Bigr) + \tfrac{\ell^{4}}{2}\,(k \cdot l)^{2}\,Q(q)\,\chi(u)\,\id, \qquad S(q)_{ab} = 2\,n_{a}(q, q)\,n_{b}(q, q) - Q(q)^{2}\,\delta_{ab} .
\]
\item[(vi)] \emph{(Thin front and the translation along $k$; proved at first order.)} If $\chi \ge 0$ is supported in $[0, w]$ with $X = \int\chi\,du$, then $|\hat\chi - X| \le X\,(e^{|\lambda_{0}|w} - 1)$, which is small when $w\,|Q(q)| \ll 2\,|k \cdot l|$. Since $n_{b}\,e^{l \cdot (x + sk)} = n_{b}\,e^{l \cdot x}\,(1 + s\,k \cdot l + O(s^{2}))$, the wave to second order, $\varepsilon\,n_{b}\,e^{l \cdot x} + \varepsilon^{2}\sum_{a}\tfrac12 A_{ab}\,e^{(l + q) \cdot x}\,n_{a}'$ along the free directions, is at the rear of a thin front the first order in $s$ of the wave translated along $k$ by
\[
s = \varepsilon\,\frac{X}{2}\,\Bigl(\id + \tfrac{\ell^{4}}{4}\,S(q)\Bigr)\,e^{q \cdot x}
\]
applied to its polarisation, with $n_{a}'$ in place of $n_{a}$ (they differ by terms of order $|q|/|k \cdot l|$). The translation does not depend on the scale of $l$.
\item[(vii)] \emph{(Harmonic profiles and the logarithmic one; proved.)} With $\partial_{j} = \partial/\partial y_{j}$, on $f = e^{q \cdot x}$ the operator $n_{a}(\partial) = \sum_{i,j}(m_{i} \cdot n_{a}(m_{j}))\,\partial_{i}\partial_{j}$ is $n_{a}(q, q)$ and $(\partial_{1}^{2} + \partial_{2}^{2})$ is $-Q(q)$, so $S(q)$ is the symbol of $2D^{4} - (\partial_{1}^{2} + \partial_{2}^{2})^{2}\id$, where $D^{4}f$ has entries $n_{a}(\partial)n_{b}(\partial)f$. On a harmonic profile the translation of (vi) is therefore
\[
\varepsilon\,\frac{X}{2}\,\Bigl(f(b)\,\id + \frac{\ell^{4}}{2}\,D^{4}f(b)\Bigr) .
\]
For $f = -\kappa\log(y_{1}^{2} + y_{2}^{2})$ the map $\tfrac12 D^{4}f(b)$ is symmetric and trace-free with eigenvalues $\pm 24\,|\kappa|/|b|^{4}$. So the part that depends on the polarisation equals in size the difference of the common part between $b$ and a reference point $b_{0}$ where $|b|^{4}\,\bigl|\log(|b|/|b_{0}|)\bigr| = 12\,\ell^{4}$. For a profile that is not a polynomial, such as the logarithm, this is the limit $w \to 0$ at fixed $b$, read at the rear of the front; at finite $w$, or at a distance $d$ behind the front, it needs $w, d \ll |k \cdot l|\,|b|^{2}$ and $|b|\,|k \cdot l| \gg 1$ (argued).
\end{enumerate}

\emph{Reading (argued).} \emph{Against Hypothesis (DL).} Theorem \claimref{synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only} classifies the maps from harmonic profiles to maps of the two free directions that are covariant under rotations of the transverse plane: $f(b)(\alpha + \alpha'J_{N}) + (\gamma + \gamma'J_{N})D^{4}f(b)$. Clauses (ii), (iii) and (vii) give, for the first-order translation of a wave behind a thin front, $\alpha = X/2$, $\alpha' = 0$ for Einstein's theory (relative to that identification; to leading order in $|q|/|k \cdot l|$ all natural identifications agree) and in addition $\gamma = X\ell^{4}/4$, $\gamma' = 0$ for the model with $\ell \neq 0$. Einstein's term had to be a multiple of the identity for the classification with (DL) to stand, since Einstein's theory has no length; it is. The translation $X f(b)/2$ is that of a scalar: for $\hb = \id - \tfrac{\varepsilon}{2}f\chi P_{k}$ the derived metric has the exact inverse $a \cdot b - \varepsilon f\chi\,(a \cdot k)(b \cdot k)$, and a scalar wave obeys $\nabla^{2}\phi = \varepsilon f\chi\,(k \cdot \nabla)^{2}\phi$, the equation that (i) and (ii) give for the components of the wave. \emph{Remark on (NS) (the statement for null dust proved in the proof; other sources not examined).} For a source of null dust moving along $k$, with stress $\rho\,(a \cdot v)\,v$, $v = k + \varepsilon v_{w}$, $\rho = \varepsilon\rho_{1} + \varepsilon^{2}\rho_{2}$, the part of $T_{2}$ bilinear in the two legs is $\rho_{1}\bigl((a \cdot v_{w})\,k + (a \cdot k)\,v_{w}\bigr) + \rho_{2}\,(a \cdot k)\,k$, whose pairing with $n_{a}'$ vanishes because $n_{a}'(k) = 0$; so for such a source (NS) costs nothing in clauses (i) and (v) to (vii). (NS) stays the hypothesis of the formal statement for any other source. \emph{What is not shown.} That a first-order change of the wave is a displacement of its front (the sum over orders in $\varepsilon$ is not made); the bilinear part of the matter's stress, left out by (NS); the change of the outgoing polarisations from $n_{a}$ to $n_{a}'$; anything beyond first order in the plane-fronted field. By the stored result the common part has no sign that is invariant under displacements growing at large distance, so only its differences between impact points are compared with the trace-free part. \emph{For the bound on derivatives.} The trace-free part has eigenvalues of both signs wherever $D^{4}f \neq 0$, so for either sign of $\ell^{4}$ one polarisation is translated one way and the other the opposite way, relative to the common part. A requirement of no signal outside a named cone would bear on the model only once three things are supplied: the cone (the conventions name none beyond first order), the step from a first-order translation to a signal, and a regime in which a translation of size $12\,X|\kappa|\,\ell^{4}/|b|^{4}$ ($\kappa < 0$ for a source of positive energy in the store's sign, since $E[f\chi P_{k}] = \tfrac12\nabla^{2}f\,\chi P_{k}$) is resolved by a wave whose wavelength is short against $|b|$ while the first-order treatment holds. None is supplied here. The model is not excluded, and the bound on derivatives is not derived.

## technical
Take a first-order gravitational field that is the sum of one Fourier component of a plane-fronted field, $P_{k}e^{(q + \lambda k) \cdot x}$, and a wave of the two free directions at a null momentum $l$. At second order the two produce a field at $p = l + q + \lambda k$. Three facts make its content along the outgoing free directions computable in closed form. First, the first-order operator is symmetric and multiplies every trace-free map that annihilates $p$ by $Q(p)/2$, so the pairing of the second-order field with the outgoing directions obeys a scalar equation whose right side is the pairing of the cross term, whatever the gauge and whatever the other components do. Second, Einstein's cross term pairs to $-(k \cdot l)^{2}$ times the identity for every $q$ and $\lambda$ (the free directions at $l$ and at the outgoing momentum identified modulo $k$, by the null rotation that fixes $k$; another identification composes the map with a rotation or reflection of the pair, and only the equality of its two singular values is independent of the choice); the cross term of the curvature-squared self-source pairs to a trace-free map quartic in $q$ plus a multiple of $Q(q)Q(p)$. Both are proved by bounding the degree of a polynomial and checking it on enough exact rational points. Third, $Q(p)/2 = (k \cdot l)(\lambda - \lambda_{0})$, so for a general front function the scalar equation is a first-order equation in $u$; its retarded solution is a pole part, whose coefficient is the pairing on the cone, and a part that lives on the front. Behind a thin front the pole part is the first order of a translation of the wave along $k$ by $\tfrac{X}{2}(f(b) + \tfrac{\ell^{4}}{2}D^{4}f(b))$ for a harmonic profile (for a profile that is not a polynomial, such as the logarithm, in the limit of a thin front at fixed $b$, read at the rear of the front; at finite width $w$ or at a distance $d$ behind the front it needs $w, d \ll |k \cdot l|\,|b|^{2}$ and $|b|\,|k \cdot l| \gg 1$, argued). For Einstein's theory this is the translation of a scalar wave, the same for both polarisations. For the model the two polarisations receive in addition opposite translations of size $12X|\kappa|\ell^{4}/|b|^{4}$ on the logarithmic profile. The on-cone pairing of model D's term is unchanged by first-order displacements and rotations of either leg (proved); for Einstein's term this is computed on the samples of the check, where off the cone only the plane-fronted leg changes it, by a multiple of $Q(p)$. The result is conditional on leaving out the bilinear part of the matter's stress (NS) and holds at first order in the plane-fronted field. Ledger: transport-absent.

## lay
A gravitational wave that crosses the field of a fast-moving body comes out shifted along the body's direction of motion, to first order in that field, by the same amount whatever its polarisation. That is what Einstein's theory says, and the store had a classification of what any theory could say under a stated hypothesis about such shifts, but Einstein's own answer had never been run through the same computation as the store's test model, which adds a term built from the square of the curvature. This result does both in one normalisation. Einstein's theory gives one shift for both polarisations, as the classification requires of a theory without a length. The test model adds a shift that is opposite for the two polarisations and falls off as the fourth power of the distance from the body. The result also proves the step from the algebraic term to the wave just behind a thin front of the body's field, to first order in that field, where the change is the first term of a shift; that the front itself is shifted is argued, not proved. The response of the body's own matter to the wave is left out (hypothesis (NS)). It does not rule the test model out: that would need a statement of which cone signals must stay inside, and an argument that the opposite shifts can be observed, and neither is given here.

## one-liner
At first order in a plane-fronted field and under (NS), just behind a thin front with a harmonic profile, a wave of the two free directions changes by the first order of a translation along $k$: by $\tfrac{X}{2}f(b)$ in Einstein's theory and by $\tfrac{X}{2}(f(b) + \tfrac{\ell^{4}}{2}D^{4}f(b))$ in the curvature-squared model, with polarisations identified modulo $k$; the model is not excluded, since no cone beyond first order is named.
