---
id: synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
kind: claim
version: 1
title: 'Premise (TT) from locality given positive-norm free-field states: reduced, not derived'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, gauge-fields, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-13-tt-top-down
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-13-tt-top-down
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.locality-of-the-attached-free-fields-fixes-their-statistics@5
  - synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source@1
  - field-theory.fock-space-maxwell-modes@5
  - field-theory.imported-statistics-no-go-palatial-algebra@2
  - synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_degree_four_sum_of_the_two_free_directions_is_built_from_the_photon_sum
- kind: check
  ref: check.py::check_locality_at_degree_four_selects_the_commutator_when_the_norm_is_positive
- kind: check
  ref: check.py::check_number_bracket_with_a_vacuum_gives_the_polynomial_form_only_for_the_commutator
- kind: check
  ref: check.py::check_invariant_forms_on_the_two_free_directions_are_one_symmetric_and_one_antisymmetric
- kind: check
  ref: check.py::check_helicity_two_wave_keeps_one_exponential_in_the_riemann_silberstein_form
lineage:
  motivated_by:
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - field-theory.twistor-attachment
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem. The result is a reduction and not a
    derivation: the premise follows from a hypothesis, (AF), that is itself not stored in any form; (AF) implies the
    premise, and the premise implies (AF) only when supplemented by its field operator (clause (vi)), so (AF) is
    strictly stronger than the premise as stored. The past cones of the premises hold seventeen stored postulates
    (the four foundation postulates, the Krein-form premise, and twelve through the burst-ratio clause of the
    first-order theorem), all entered through clauses not used here; Premise (TT) is in no past cone. The
    locality step (clause (ii)) and the exchange sign (clause (viii)) are cited from the every-degree theorem,
    clauses (ii) and (iv); what is this result's own in clause (ii) is the degree-four sum as a product of two
    photon sums. What the
    result removes is every choice inside the premise except the existence of states and one real constant: the
    commutator, the polynomial representation, one mode over span{1, I_4} per null momentum, the helicity
    assignment and the form on the two directions are forced. Premise (TT) is not among the premises of this
    result and is not in the past cone of any of them (cone tool, 13 December 2026); it is named in the levels as
    the statement that is reduced. No assumes edge is added: (AF) is a hypothesis in the statement. The status
    proved refers to the conditional theorem and its clauses (i) to (vi) as labelled; clause (vii) is a statement
    about the store at that date and clause (viii) is argued. Decisions for the maintainer: (1) whether (TT)
    keeps its present wording or is restated as (AF) for the gravitational field, which would make the pair, the
    polynomials and the helicities consequences and leave existence, positivity and locality as what is posited;
    (2) whether one premise is wanted that covers the photon as well, since the photon's pair is a stored
    construction with no premise edge and the statistics theorem takes positive norm and the two-part form as
    hypotheses for it too; (3) whether to import the theorem that a local field of positive energy and positive
    norm obeying a free equation has a number bracket (Jost and Schroer; Pohlmeyer for zero mass; cited from
    memory, statement and scope to be checked against the sources, and not known to me in a form covering a
    curvature field of helicity two), which would replace the two-part form in (AF1) by the weaker statement that
    the curvature is an operator field on such a space. The exchange sign used in clause (viii) is clause (iv) of the every-degree theorem for one mode; that the
    mode of (AF) has such a generator is the further hypothesis, and no proved clause uses it. The value of the one constant is not
    computed: it is fixed in the standard account by the coupling to sources, which the premise does not include
    (its limit (f)).
---

## formal
Conventions of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum} (the curvature theorem), of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints} (the stored first-order theorem) of Theorem \claimref{synthesis.locality-of-the-attached-free-fields-fixes-their-statistics} (the stored statistics theorem) and of Theorem \claimref{synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source} (the every-degree theorem): $\Cl(1,3)$ with $(+,-,-,-)$, the unit $I_{4}$, the pairing $\hp{A}{B} = \br{AB}_{0} + \br{AB}_{4}$ of bivectors, the first-order curvature $\mathcal{R}_{k}[h](B) = -\tfrac12\,k \wedge h(B \cdot k)$ of the gravitational gauge field of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields} about $\hb = \id$, $\Omega = 0$, the two transverse trace-free maps $n_{+}, n_{\times}$ spanning $N_{k}$ at a nonzero null $k$, and the line $L_{k}$ of the curvature theorem, generated over $\mathrm{span}\{1, I_{4}\}$ by $w_{k} = \hp{f_{k}}{\,\cdot\,}f_{k}$ with $f_{k} = k \wedge m$, $m$ a unit spacelike vector orthogonal to $k$ ($f_{k}$ is fixed by $k$ up to a factor $e^{I_{4}\varphi}$). $C_{+}$ is the forward null cone with its invariant measure $d\mu$, $f(\xi) = 1/Q(\xi)$, $D_{+}$ the massless two-point function of Fact \claimref{synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem}(i) (imported), $[X, Y]_{\eta} = XY + \eta YX$ for $\eta = \pm 1$, and $\Pi(k)[A, B]$ the photon's polarisation sum of the stored statistics theorem, a quadratic polynomial in $k$.

\emph{Hypothesis (AF), an attached free field of positive norm for the free part of the first-order gravitational gauge field. It is not a stored result, not a stored imported Fact and not a stored premise for any field.}
\begin{enumerate}
\item[(AF1)] \emph{(States, and a free field on them.)} There are a space over $\mathrm{span}\{1, I_{4}\}$ with a nondegenerate Hermitian form $\ip{\cdot}{\cdot}$, a vector $\Omega$ with $\ip{\Omega}{\Omega} = 1$, and for each $k \in C_{+}$ elements $a(k)$, $b(k)$ acting on it with adjoints $a(k)^{*}$, $b(k)^{*}$, such that the first-order curvature of the free part of the field is
\[
W(x) = \int_{C_{+}} d\mu(k)\,\bigl[e^{-I_{4}k \cdot x}\,a(k)\,u_{k} + e^{+I_{4}k \cdot x}\,b(k)^{*}\,v_{k}\bigr] ,
\]
with $u_{k}, v_{k}$ maps of bivectors, and $W$ solves the free first-order equations. The elements obey $[a(k), a(k')^{*}]_{\eta} = \varepsilon_{a}\,\delta(k, k')$ and $[b(k), b(k')^{*}]_{\eta} = \varepsilon_{b}\,\delta(k, k')$ with one sign $\eta$ and signs $\varepsilon_{a}, \varepsilon_{b} = \pm 1$, every other bracket $[\cdot, \cdot]_{\eta}$ among the $a$, $b$ and between an $a$ and a $b^{*}$ vanishing; $a(k)\Omega = b(k)\Omega = 0$; and the vectors obtained from $\Omega$ by the $a^{*}$, $b^{*}$ span the space.
\item[(AF2)] \emph{(Positive norm.)} The form is positive definite (so $\varepsilon_{a} = \varepsilon_{b} = 1$).
\item[(AF3)] \emph{(Locality.)} For all bivectors $A, B, C, D$ the bracket $[\cdot, \cdot]_{\eta}$ of $\hp{A}{W(x)B}$ with $\hp{C}{W(y)D}$ and with its adjoint vanishes when $Q(x - y) < 0$.
\item[(AF4)] \emph{(Covariance.)} $u_{k} = N\,w_{k}$ and $v_{k} = N'\,w_{k}$ with numbers $N, N'$ of $\mathrm{span}\{1, I_{4}\}$, not both zero, that do not depend on $k$ (by the curvature theorem, clause (iv), $u_{k}$ and $v_{k}$ lie in $L_{k}$ in any case; by clause (iv) below, constancy of $|N|$ and $|N'|$ is what invariance under the restricted Lorentz group gives).
\end{enumerate}
\begin{enumerate}
\item[(i)] \emph{(The polarisation sum of the two directions has degree four; proved.)} On the null cone, for bivectors $A, B, C, D$,
\[
P_{4}(k)[A, B; C, D] := \sum_{n \in \{n_{+}, n_{\times}\}}\br{A\,\mathcal{R}_{k}[n](B)}_{0}\,\br{C\,\mathcal{R}_{k}[n](D)}_{0} = \tfrac14\bigl[\Pi[A, C]\,\Pi[B, D] + \Pi[A, D]\,\Pi[B, C] - \Pi[A, B]\,\Pi[C, D]\bigr] ,
\]
which also equals $\tfrac14\bigl[\Pi[A, C]\,\Pi[B, D] - \Pi[A, I_{4}C]\,\Pi[B, I_{4}D]\bigr]$, the scalar part of $\tfrac14\,\Pi_{I}[A, C]\,\Pi_{I}[B, D]$ with $\Pi_{I}[A, C] = \Pi[A, C] + I_{4}\,\Pi[A, I_{4}C]$. So it is the restriction of a polynomial homogeneous of degree $4$ in $k$, and $P_{4}(-k) = P_{4}(k)$. For $z = \hp{f_{k}}{A}\hp{f_{k}}{B}$ and $z' = \hp{f_{k}}{C}\hp{f_{k}}{D}$, $z\bar z' = \Pi_{I}[A, C]\,\Pi_{I}[B, D]$: the sum for helicity two is the product of two sums of the photon.
\item[(ii)] \emph{(Locality fixes the bracket, given the signs of the norms; proved, given the imported two-point function; the case of degree four of clause (ii) of the every-degree theorem.)} Assume (AF1) and (AF4). By (i) the field $\hp{A}{W(x)B}$ is a free field of the two-part form of the every-degree theorem, with the one sum $\Pi_{I}[A, C]\,\Pi_{I}[B, D]$ of degree $d = 4$ on both parts and the weights $w_{1} = \varepsilon_{a}|N|^{2}$, $w_{2} = \varepsilon_{b}|N'|^{2}$ (or with the two parts exchanged, if $N = 0$). Its scalar part $4P_{4}$ does not vanish identically on the null cone, so by clauses (i) and (ii) of that theorem, applied to the scalar part and to the part along $I_{4}$, the bracket of $\hp{A}{W(x)B}$ with the adjoint of $\hp{C}{W(y)D}$ at spacelike $\xi = x - y$ is
\[
-\frac{1}{4\pi^{2}}\,\bigl(\varepsilon_{a}|N|^{2} + \eta\,\varepsilon_{b}|N'|^{2}\bigr)\,\bigl(\Pi_{I}[A, C]\,\Pi_{I}[B, D]\bigr)(\partial)\,f(\xi) ,
\]
with $P_{4}(\partial)f$ a nonzero rational function on the spacelike set (an instance: for $A = B = C = D = e_{0}e_{1}$ its value at $\xi = e_{1} + 2e_{2} + 3e_{3}$ is $-59/16807$). Hence $W$ is local if and only if $|N'| = |N|$ and $\eta = -\varepsilon_{a}\varepsilon_{b}$, and the cases (a) to (d) of that clause apply: both exponentials are present with equal weight; with norms of one sign on the two parts the bracket is the commutator, with opposite signs the anticommutator; and locality does not see the common sign. With (AF2), $\varepsilon_{a} = \varepsilon_{b} = 1$ and $\eta = -1$: the commutator. So the positive norm cannot be dropped from the hypothesis, and locality does not supply it.
\item[(iii)] \emph{(The pair is represented on polynomials; proved.)} Let $a$, $a^{*}$ be adjoint for a nondegenerate Hermitian form, $[a, a^{*}]_{\eta} = \varepsilon = \pm 1$, $a\Omega = 0$, $\ip{\Omega}{\Omega} = 1$. If $\eta = -1$ then $\ip{a^{*n}\Omega}{a^{*n'}\Omega} = \varepsilon^{n}\,n!\,\delta_{nn'}$, which is a positive form exactly for $\varepsilon = 1$ (for $\varepsilon = -1$ it is the indefinite form of clause (iv) of the every-degree theorem); and for $\varepsilon = 1$ the map $z^{n} \mapsto a^{*n}\Omega$ is an isomorphism of the polynomials in $z$ with the form $\ip{z^{n}}{z^{n'}} = n!\,\delta_{nn'}$ onto the span of these vectors that carries $\partial/\partial z$ to $a$ and $z$ to $a^{*}$: the representation of Fact \claimref{field-theory.imported-statistics-no-go-palatial-algebra} and of Proposition \claimref{field-theory.fock-space-maxwell-modes}(1). If $\eta = +1$ then $a^{*2}\Omega$ has norm zero.
\item[(iv)] \emph{(The form and the bracket on the two directions, from the rotors fixing $k$; proved.)} On the real plane $N_{k}$ taken modulo displacements, equivalently on $L_{k}$, the real bilinear forms invariant under the rotors fixing $k$ are $p\,\ip{\cdot}{\cdot} + q\,\omega$, with $\ip{\cdot}{\cdot}$ the stored pairing ($\ip{n_{+}}{n_{+}} = \ip{n_{\times}}{n_{\times}} = 2$, $\ip{n_{+}}{n_{\times}} = 0$) and $\omega$ the antisymmetric form with $\omega(n_{+}, n_{\times}) = 1$; the real-linear maps commuting with those rotors are $p + qJ$ with $J$ the action of $I_{4}$ on $L_{k}$. So: an invariant positive form on the mode at $k$ is unique up to one positive number; if Hermitian elements $q(\epsilon)$, real-linear in $\epsilon \in N_{k}$ and covariant under the rotors fixing $k$, have brackets that are numbers, then $[q(\epsilon), q(\epsilon')] = I_{4}\,s\,\omega(\epsilon, \epsilon')$ for one real $s$, and for $s \neq 0$ the element $a = (2|s|)^{-1/2}\bigl(q(n_{+}) + \mathrm{sgn}(s)\,I_{4}\,q(n_{\times})\bigr)$ has $[a, a^{*}] = 1$: the canonical pair on the two directions is the only invariant commutator bracket on them, up to $s$; and a complex structure on the mode that commutes with those rotors is $\pm$ the action of $I_{4}$. Across momenta, among forms diagonal in the momentum (as invariance under translations requires): a family of forms $\varrho(k)\,|\alpha|^{2}$ on the elements $\alpha\,w_{k}$ of the lines $L_{k}$, $k \in C_{+}$, is invariant under the restricted Lorentz group if and only if $\varrho$ is constant. One real constant is left for the whole field.
\item[(v)] \emph{(The field operator; proved under (AF).)} Under (AF1) to (AF4), after absorbing phases in $a(k)$, $b(k)$,
\[
W(x)(B) = N\int_{C_{+}} d\mu(k)\,\hp{f_{k}}{B}\,f_{k}\,\bigl[e^{-I_{4}k \cdot x}\,a_{+}(k) + e^{+I_{4}k \cdot x}\,a_{-}(k)^{*}\bigr], \qquad [a_{\pm}(k), a_{\pm}(k')^{*}] = \delta(k, k') ,
\]
the Riemann-Silberstein form of Proposition \claimref{field-theory.fock-space-maxwell-modes}(4) with the photon's mode $X$ replaced by $\hp{X}{\,\cdot\,}X$: helicity $+2$ annihilated, helicity $-2$ created. The classical wave $n_{+}\cos(k \cdot x) + \zeta\,n_{\times}\sin(k \cdot x)$, $\zeta = \pm 1$, has curvature $-\mathcal{R}_{k}[n_{+}]\,e^{\zeta\sigma I_{4}k \cdot x}$, a single exponential ($\sigma$ the sign of the curvature theorem, clause (v)).
\item[(vi)] \emph{(The conditional theorem; proved.)} Assume the stored results named above, the imported two-point function, and (AF1) to (AF4). Then $\eta = -1$; each $a(k)$ and each $b(k)$, with its adjoint, is a canonical pair represented on polynomials with the form $n!\,\delta$; and there is one such mode over $\mathrm{span}\{1, I_{4}\}$ for each nonzero null momentum ($a(k)$ at $k$, $b(k)$ at $-k$), on the line of the first-order curvature of $n_{+}$. This is the statement of Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, called (TT). So (AF) implies (TT). The converse does not hold as (TT) is stored: (TT) states no field operator, no measure across momenta and no locality of the curvature (its limits (e), (f)). It holds once (TT) is supplemented: the pairs of (TT) with the field operator of (v) satisfy (AF1) to (AF4).
\item[(vii)] \emph{(Verdict: reduced, not derived; a statement about the store on 13 December 2026.)} No premise of this result has (TT) in its past cone. Every hypothesis of (vi) other than (AF) is a stored proved result or a stored imported Fact. Their past cones contain seventeen stored postulates, entered through clauses of the first-order theorem and of the attachment that this result does not use (the four foundation postulates through the tower limit; the Krein-form premise through the pair-production rate; twelve through the burst ratio); no clause used here rests on them, and (TT) is not among them. (AF) is neither, and it is not a postulate the store holds for another field: the photon's pair is a stored construction with no premise, and the stored statistics theorem takes the two-part form and the positive norm as hypotheses of its statement for the scalar, the spinor and the photon. So (TT) is \emph{reduced} to (AF) and \emph{not derived}. Clause by clause: that the bracket is the commutator and not the anticommutator ((AF1) admits only these two, with values normalised to $\pm 1$), that the representation is on polynomials with $n!\,\delta$, that there is one mode over $\mathrm{span}\{1, I_{4}\}$ per null momentum on the line of the curvature of $n_{+}$, and that helicity $+2$ is annihilated and $-2$ created, are assumed in (TT), or left by it to be taken over from the photon (the helicity assignment, its limit (f)), and are consequences here (the third with no hypothesis on states); that the free part has states at all, with a positive norm, is assumed in (TT) and in (AF) alike; locality of the curvature, covariance and a vector annihilated by the positive-frequency parts are assumed in (AF) and are not in the statement of (TT), though they hold for (TT) with the field operator of (v). So (AF) is strictly stronger than (TT) as stored: it asserts more about the field (locality, covariance, a cyclic vector annihilated by the positive-frequency parts, the two-part form), and given those it leaves no choice that (TT) makes. On the existence of states of positive norm the two are the same.
\item[(viii)] \emph{(What clause (iv) of the stored first-order theorem supplies; argued.)} That clause says that the stored bilinear $B$ of two conserved sources at null $k$ is $\tfrac12\ip{\mathcal{T}_{1}}{n_{+}}\ip{\mathcal{T}_{2}}{n_{+}} + \tfrac12\ip{\mathcal{T}_{1}}{n_{\times}}\ip{\mathcal{T}_{2}}{n_{\times}}$, a positive multiple of the invariant symmetric form of (iv) on the dual of the two directions. It is a statement about the classical first-order interaction and contains no space of states, so it does not supply (AF2). It supplies a sign under a further hypothesis: if the mode of (AF) couples to conserved sources through the stored response and its exchange reproduces the stored first-order interaction (hypotheses (R) and (U) of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}, which are not premises of the store), then the norms are positive: for one mode with a self-adjoint generator and a real coupling the exchange between two sources has the sign of the form (clause (iv) of the every-degree theorem, proved). A second route gives the sign and also the constant: if the form on the one-quantum vectors of the mode at $k$ is taken to be the energy form of the stored wave, as hypothesis (E) of Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy} does for the photon, then by clause (vii) of Theorem \claimref{synthesis.second-order-stress-of-the-first-order-gravitational-field} the stress of one wave is $\tfrac{1}{32\pi G}\ip{h'}{h'}\,(a \cdot k)\,k$ in the exponential parametrisation (in the others it differs by a second derivative in the phase), a positive multiple of the invariant symmetric form of (iv), so the form is positive and its constant is tied to $G$. Either way a hypothesis beyond the stored clauses is needed; neither is a premise of the store.
\end{enumerate}
\emph{Reading (argued).} The series holds, for every helicity, a positive-energy module of its conformal storey (Proposition \claimref{field-theory.twistor-attachment}), and by the curvature theorem the free part of its first-order gravitational field is a field of helicity two with one line per null momentum. The present result says what follows if that free part has states in the way the stored free fields do: nothing is left to choose except one constant. It does not say that the free part has states. The existence clause is the same for the photon, whose pair the store constructs and does not derive; one premise saying that the free fields the series holds on flat spacetime are attached free fields of positive norm would carry the photon's pair and this one together, and is not stored. Nothing in clauses (i) to (iv) is special to helicity two beyond the degree of the sum: for an even degree the same argument gives a commutator, for an odd one an anticommutator, at any helicity; what makes this the gravitational field's pair is the curvature theorem, clauses (v) and (vi). The result does not make the pair a presentation of the one relation of Theorem \claimref{one-relation.two-presentations}: that theorem concerns the anticommutator, and no floor of the tower holds a pair with $[a, a^{*}] = 1$ (Proposition \claimref{field-theory.no-canonical-commutation-relations-tower}); the pair stays, like the photon's, a pair on polynomials outside the tower. First order only: the field $W$ lives on the flat background, where the attachment is defined; beyond first order nothing is asserted.

## technical
The stored first-order gravitational field has, where it is free, one line over $\mathrm{span}\{1, I_{4}\}$ at each nonzero null momentum, the curvature line of the two transverse trace-free directions (the curvature theorem). This result asks what a field with states on that line must look like, and compares the answer with Premise (TT).

The hypothesis, (AF), is the form the stored statistics theorem takes for the scalar, the spinor and the photon: a space of states with a positive definite form and a vector annihilated by the positive-frequency parts; the curvature as a sum of a part with $a(k)e^{-I_{4}k\cdot x}$ and a part with $b(k)^{*}e^{+I_{4}k\cdot x}$, with brackets that are numbers of one unknown sign; locality; constant weights.

Given (AF): the polarisation sum of the two directions is a quartic polynomial on the cone, the product of two of the photon's sums, so it is even; applied to $1/Q$ it does not vanish at spacelike separation ($-59/16807$ at one rational point); hence, by the every-degree theorem at degree four, the field is local exactly when the bracket is the commutator and the two parts have equal weight. A commutator with a vector annihilated by $a$ is the polynomial representation with $\ip{z^{n}}{z^{n'}} = n!\,\delta$. The rotors that fix $k$ leave exactly one symmetric and one antisymmetric invariant form on the two directions, so the positive form and the canonical bracket are each unique up to a constant, and Lorentz invariance makes the constant the same at every momentum. The field operator is the stored photon's with the mode replaced by its square. That is (TT), and conversely (TT) with this field operator satisfies (AF).

Locality fixes the bracket only relative to the signs of the norms: equal weights always; the commutator when the two parts create vectors with norms of one sign, the anticommutator when of opposite signs; and it does not see the common sign, so positivity is a separate clause of the hypothesis. Clause (iv) of the stored first-order theorem, the two squares on the cone, is about the classical interaction of sources and gives the sign of the norm only if the mode is further assumed to reproduce that interaction through the stored response, or if the form of states is assumed to be the stored energy form of the wave, which also ties the constant to $G$.

Verdict: reduced, not derived. (AF) is not stored for any field. It implies (TT); (TT) implies it only when supplemented by the field operator, so (AF) is strictly stronger than (TT) as stored. What is gained is that, once locality, covariance and a cyclic vacuum are required of the free part, (TT) contains no choice beyond the existence of states of positive norm and one constant.

The locality step is the case of degree four of the every-degree theorem; what is specific to this result is the sum itself, as a product of two photon sums on the stored curvature line. Ledger: transport-absent. The argument is Pauli's for free fields at degree four and the uniqueness of the Fock representation, carried out in the spacetime algebra on the stored first-order curvature; the series contributes the objects (the stored line, the stored photon sum) and the comparison with its own premise.

## lay
The series assumes, for weak gravitational fields, that the two wave components of gravity which matter does not fix have quantum states of their own, built in the same way as the states of light. That assumption, called (TT), was adopted by decision and not derived. This result asks how much of it can be derived.

The answer is: none of it outright, but almost all of its details. Suppose that those two components have quantum states with positive probabilities, that they behave as a free wave whose quanta are made and removed in the standard way, that the description is the same in every frame, and that measurements far apart cannot disturb one another faster than light. Then the rest of (TT) follows. The states must be built with the rule used for light and not the rule used for electrons; they must be the standard ladder of zero, one, two and more quanta; there is exactly one kind of quantum for each momentum and each sense of rotation; and the only number left free is an overall scale.

What cannot be derived is the supposition itself, that the components have quantum states with positive probabilities. If negative probabilities were allowed, the other rule would also be consistent. So the assumption (TT) is replaced by another that leaves less to choice but asks for more, and it is not removed. The same is true of light in the series: its states are constructed, not derived.

The result concerns weak fields only.

## one-liner
Reduced, not derived: given the stored first-order field, the stored statistics theorem and the imported massless two-point function, Premise (TT) follows from the one hypothesis (AF) that the free part of the first-order gravitational gauge field is an attached free field of positive norm (states with a positive definite form and a vector annihilated by the positive-frequency parts, number brackets of one unknown sign, locality, constant weights): the degree-four polarisation sum of the two transverse trace-free directions is the product of two photon sums, so locality forces the commutator and not the anticommutator, with equal weights (the case of degree four of the stored every-degree theorem), the commutator with that vector gives the polynomial representation with $n!\,\delta$, and the rotors fixing $k$ leave one positive form and one canonical bracket on the two directions up to one constant; (AF) is not stored for any field and is strictly stronger than (TT) as stored (it implies (TT), and is implied by it only when (TT) is supplemented by its field operator); locality does not supply the positive norm (with norms of opposite signs on the two parts the local bracket is the anticommutator, and the common sign drops out), and clause (iv) of the stored first-order theorem gives only a sign, under a further hypothesis.
