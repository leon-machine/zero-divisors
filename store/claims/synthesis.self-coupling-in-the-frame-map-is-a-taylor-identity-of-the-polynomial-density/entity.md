---
id: synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density
kind: claim
version: 1
title: 'Self-coupling in the frame map: Taylor identity of a polynomial density, not a derivation'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-14-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-14-daily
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
  ref: check.py::check_adjugate_identity_and_polynomial_form_of_the_density
- kind: check
  ref: check.py::check_parts_by_degree_and_the_frame_derivative_rule
- kind: check
  ref: check.py::check_frame_derivative_of_the_density_is_the_einstein_map
- kind: check
  ref: check.py::check_frame_derivative_of_the_divergence_part_is_identically_conserved
- kind: check
  ref: check.py::check_einstein_map_agrees_with_the_library_on_a_polynomial_field
lineage:
  motivated_by:
  - synthesis.second-order-stress-of-the-first-order-gravitational-field
  - synthesis.field-space-premise-parallel-frozen-point
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins
  - synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against the attack item of 24 November 2026 of the problem (the self-coupling iteration carried out in
    Gauge Theory Gravity). The iteration is carried out and closes after two steps in the frame map; it is a
    Taylor identity of a polynomial density and saves no premise. Verdict by the criterion registered before the
    computation: reduced, not derived. The hypotheses the iteration needs, none of them a stored result: (BG)
    the background frame and the field enter the density only through their sum; (ST1) the density is started
    with its divergence part, whose frame derivative is the first-order equation, and the source is chosen as
    the frame derivative and not as another stress differing by an identically conserved term; (L2) no term
    beyond first derivatives of Omega and its square; (M) matter enters through the frame map. The density
    itself, $\det(\hb)^{-1}\mathcal{R}/2$, is the standard one of Gauge Theory Gravity (Lasenby, Doran and Gull
    1998, from memory); it is used here as the function whose expansion is studied and is not a premise for
    Einstein's equations in the store. Literature, prior art only, read in this session through the abstract
    pages and summaries of the full texts, not verbatim: Deser, Gen. Rel. Grav. 1 (1970) 9
    (arXiv:gr-qc/0411023, abstract); Deser, arXiv:0910.2975 (abstract and summary of the full text: first-order
    variables are the deviation of the contravariant metric density and the affinity, the stress is taken by
    the Belinfante prescription with an auxiliary metric, the cubic term ends the iteration because it holds no
    background metric and no derivative, identically conserved sources are removable by a shift of the field);
    Padmanabhan, arXiv:gr-qc/0409089 (abstract and summary: the iteration cannot produce the divergence part of
    the action, the tensor coupled at lowest order is not the conventional stress, Deser's start includes a
    chosen divergence); Butcher, Hobson and Lasenby, arXiv:0906.0926 (abstract: the stress of the Fierz-Pauli
    action does not give the second-order term, another action for the free field does). The status proved
    refers to clauses (i) to (vi); the reading in clause (vi) is argued; clause (vii) is a statement about the
    store on 14 December 2026, with the comparison with (FS) argued. Not recomputed here: the second-order
    expansion with jets; clause (v) follows from the identity (iv), which is checked at arbitrary rational
    points. The only premise is the stored definition of the gravitational field; the stored result on the
    second-order stress is not a premise: the quadratic part of the Einstein map is defined in the setting, and
    the remark in clause (v) compares with that result's statement at version 1. Since that stress is defined as
    a quadratic part of the Einstein map, a test of its agreement with the self-source, registered before the
    computation, could not have failed as worded; the clause says so. No assumes edge is added.
---

## formal
\emph{Setting.} Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}: flat spacetime $\Cl(1,3)$ with frame $e_{\mu}$, reciprocal $e^{\mu}$ and pseudoscalar $I$; a gravitational field $(\hb, \Omega)$ on its invertible region; the field strength $R(a \wedge b) = a \cdot \nabla\,\Omega(b) - b \cdot \nabla\,\Omega(a) + \Omega(a) \times \Omega(b) = R_{d}(a \wedge b) + R_{q}(a \wedge b)$ (the part linear in the first derivatives of $\Omega$ and the part quadratic in $\Omega$); $\mathcal{R}(B) = -R(\hb(B))$, its scalar $\mathcal{R}$ and Einstein map $\mathcal{G}$. In clauses (i) to (iv) $\Omega$ and its derivatives are arbitrary: the torsion equation is not assumed. For a smooth field $H_{1}$ of linear maps of the vectors, $\mathcal{G}^{(1)}[H_{1}]$ and $\mathcal{G}^{(2)}_{1}[H_{1}]$ are the coefficients of $\varepsilon$ and of $\varepsilon^{2}$ of the Einstein map of the field $\hb^{-1} = \id - \varepsilon H_{1}$ with $\Omega$ from the torsion equation (clause (f) of the Definition); $\mathcal{G}^{(2)}_{1}[H_{1}]$ is \emph{the quadratic part of the Einstein map in the frame map}, and a \emph{first-order solution} is an $H_{1}$ with $\mathcal{G}^{(1)}[H_{1}] = 0$. The \emph{frame map} is $e = \hb^{-1}$, with adjoint $e^{T}$; maps act on multivectors as outermorphisms. The \emph{density} is $\mathcal{L} = \det(\hb)^{-1}\,\mathcal{R}/2$. For linear maps $M, N$ of the vectors and a bivector $Y = \tfrac12\sum Y^{\mu\nu}e_{\mu} \wedge e_{\nu}$ put $P_{M,N}(Y) = \tfrac14\sum Y^{\mu\nu}\bigl(M^{T}(e_{\mu}) \wedge N^{T}(e_{\nu}) + N^{T}(e_{\mu}) \wedge M^{T}(e_{\nu})\bigr)$ and, for a linear map $F$ of bivectors,
\[
\mathcal{B}(M, N; F) = -\tfrac12\sum_{a,b}(e^{a} \wedge e^{b}) \cdot F\bigl(P_{M,N}((e_{b} \wedge e_{a})I)\,I^{-1}\bigr) ,
\]
symmetric and bilinear in $(M, N)$ and linear in $F$.
\begin{enumerate}
\item[(i)] \emph{(Adjugate identity; proved.)} For an invertible linear map $e$ of the vectors and every multivector $A$, $\det(e)\,e^{-1}(A) = e^{T}(AI)\,I^{-1}$. So for a bivector $B$, $\det(\hb)^{-1}\hb(B) = e^{T}(BI)\,I^{-1}$, which is quadratic in $e$.
\item[(ii)] \emph{(The density is a polynomial; proved.)} $\mathcal{L} = \mathcal{B}(e, e; R)$: of degree two in the frame map, of degree one in the first derivatives of $\Omega$ and at most two in $\Omega$, with no inverse and no determinant.
\item[(iii)] \emph{(Four parts and the frame derivative rule; proved.)} Let $e_{0}$ be a constant invertible map (the background frame; $e_{0} = \id$ in the store) and $e = e_{0} + f$. By degree in $(f, \Omega)$, $\mathcal{L} = L_{1} + L_{2} + L_{3} + L_{4}$ with
\[
L_{1} = \mathcal{B}(e_{0}, e_{0}; R_{d}),\quad L_{2} = 2\mathcal{B}(e_{0}, f; R_{d}) + \mathcal{B}(e_{0}, e_{0}; R_{q}),\quad L_{3} = \mathcal{B}(f, f; R_{d}) + 2\mathcal{B}(e_{0}, f; R_{q}),\quad L_{4} = \mathcal{B}(f, f; R_{q}) ,
\]
and no part of any other degree. $L_{1}$ is a divergence. Writing $\partial_{e_{0}}L(\delta)$ and $\partial_{f}L(\delta)$ for the derivatives in the direction of a map $\delta$ at fixed $\Omega$,
\[
\partial_{f}L_{1} = 0,\qquad \partial_{e_{0}}L_{n} = \partial_{f}L_{n+1}\ (n = 1, 2, 3),\qquad \partial_{e_{0}}L_{4} = 0 :
\]
the $f$-equation of each order has as its source the frame derivative of the order before, the first-order equation is the frame derivative of the divergence $L_{1}$, and the iteration stops after two steps. Conversely a polynomial in $(e_{0}, f, \Omega, \nabla\Omega)$ whose parts satisfy $\partial_{e_{0}}L_{n} = \partial_{f}L_{n+1}$ for all $n$ depends on $e_{0}$ and $f$ only through $e_{0} + f$. So the rule is Taylor's theorem for a function of $e_{0} + f$, and it holds for every such function.
\item[(iv)] \emph{(The frame derivative is the Einstein map; proved.)} At fixed $\Omega$, for every map $\delta$,
\[
\partial_{e}\mathcal{L}(\delta) = 2\mathcal{B}(e, \delta; R) = -\det(e)\sum_{b} e^{b} \cdot \mathcal{G}\bigl(\delta(\hb(e_{b}))\bigr) ,
\]
for arbitrary $\Omega$ (the map $\mathcal{G}$ is then not symmetric in general).
\item[(v)] \emph{(Second order: the quadratic part of the Einstein map; proved from (iv).)} Let $e = \id + \varepsilon f_{1}$, that is $\hb^{-1} = \id - \varepsilon H_{1}$ with $H_{1} = -f_{1}$, and let $\Omega = \varepsilon\Omega_{1} + \varepsilon^{2}\Omega_{2} + \dots$ solve the torsion equation. If $H_{1}$ is a first-order solution then for every $\delta$
\[
\sum_{b} e^{b} \cdot \mathcal{G}^{(2)}_{1}[H_{1}]\bigl(\delta(e_{b})\bigr) = -\,\partial_{e_{0}}L_{2}(\delta)\big|_{(f_{1}, \Omega_{1})} - 2\mathcal{B}\bigl(\id, \delta; R_{d}[\Omega_{2}]\bigr) ,
\]
and off solutions the right side has the further term $-\sum_{b} e^{b} \cdot \mathcal{G}^{(1)}[H_{1}]\bigl(\tr(f_{1})\,\delta(e_{b}) - \delta(f_{1}(e_{b}))\bigr)$. The term $2\mathcal{B}(\id, \delta; R_{d}[\Omega])$ has identically vanishing flat divergence for every field $\Omega$: with $\delta_{a}^{\mu}$ the map $e_{\mu} \mapsto e_{a}$, $\sum_{\mu}\partial_{\mu}\,2\mathcal{B}(\id, \delta_{a}^{\mu}; R_{d}[\Omega]) = 0$. So the quadratic part $\mathcal{G}^{(2)}_{1}[H_{1}]$ is, on first-order solutions, minus the frame derivative of the free density at fixed $(f_{1}, \Omega_{1})$, up to an identically conserved term (the frame derivative of the divergence part on the quadratic part of $\Omega$). \emph{Remark (comparison with the stored statement, read at version 1; not a premise).} Theorem \claimref{synthesis.second-order-stress-of-the-first-order-gravitational-field} takes $\hb = \id + \varepsilon H_{1}$ (its parametrisation $r = 0$), writes $\mathcal{G}^{(2)}[H_{1}]$ for the coefficient of $\varepsilon^{2}$ there, defines the second-order stress $t = \mathcal{G}^{(2)}[H_{1}]/8\pi G$, and states in its clause (iv) that the quadratic part at $r = 1$ is $\mathcal{G}^{(2)}[H_{1}] + \mathcal{G}^{(1)}[H_{1}H_{1}]$, the $\mathcal{G}^{(2)}_{1}[H_{1}]$ of the present setting. So the stored stress ($r = 0$) and the quadratic part at any other $r$ differ from the frame derivative in addition by $\mathcal{G}^{(1)}$ of a local quadratic field. Since the stored stress is defined as the quadratic part of the Einstein map, this agreement follows from the identity (iv) and is not an independent test of self-coupling.
\item[(vi)] \emph{(What the rule does not fix; the instance and the statement for the variable $\hb$ proved, the reading argued.)} The free part $L_{1} + L_{2}$ at $e_{0} = \id$ does not determine its frame derivative: $L_{2} + \mu\,(\tr e_{0} - 4)\,\mathcal{B}(e_{0}, e_{0}; R_{q})$ equals $L_{2}$ at $e_{0} = \id$ for every $(f, \Omega)$ and has the frame derivative $\partial_{e_{0}}L_{2}(\delta) + \mu\,\tr(\delta)\,\mathcal{B}(\id, \id; R_{q})$ there, which gives the cubic part $L_{3} + \mu\,\tr(f)\,\mathcal{B}(\id, \id; R_{q})$. What selects the stored extension is hypothesis (BG) below. In the variable $\hb = \id + H$ the same density is not a polynomial and the same rule does not stop: on $H = s\,\id$, $\mathcal{L} = (1 + s)^{-2}\,\mathcal{L}|_{s = 0}$, which has terms of every degree in $s$ where $\mathcal{L}|_{s = 0} \neq 0$.
\item[(vii)] \emph{(Verdict: reduced, not derived; a statement about the store on 14 December 2026.)} Self-coupling in the frame map yields the density $\mathcal{L}$, and with it the vanishing of the Einstein map by (iv), from the free part $L_{1} + L_{2}$ only under these hypotheses, none of which is a stored proved result or a stored imported Fact: (BG) the background frame and the field enter the density only through their sum $e_{0} + f$; (ST1) the free part includes the divergence $L_{1}$, and the source of each order is the frame derivative of the order before and not another stress differing from it by an identically conserved term; (L2) the density holds no term beyond first derivatives of $\Omega$ and its square; (M) matter enters through the frame map, so that its source is the frame derivative of its density. Given (BG) the rule is an identity and adds nothing: the content is the function of $e_{0} + f$ that is expanded. Against the conditions of the stored routes: (BG) is the statement that field and background enter only through their sum; it is not a reading of Premise \claimref{synthesis.field-space-premise-parallel-frozen-point}, and neither implies the other ((FS) restricts the varied connection by a parallel tractor, (BG) the dependence of the density on the background frame; argued); (L2) is the bound on derivatives, (Q$'$) of the record of op.einstein-from-the-field-theory, a re-split of condition (Q) of Theorem \claimref{synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins}, in the form of a density; (M) is (C$'$), the whole conserved stress as source (condition (C)), in the form of a coupling; (ST1) is a rule among stresses that differ by identically conserved terms, which the stored theorems do not need. No premise is saved.
\end{enumerate}

## technical
The gravitational density of Gauge Theory Gravity, $\det(\hb)^{-1}\mathcal{R}/2$, is written with the frame map $e = \hb^{-1}$. The adjugate identity $\det(e)\,e^{-1}(A) = e^{T}(AI)I^{-1}$ removes the determinant and the inverse: the density is quadratic in $e$, linear in the first derivatives of $\Omega$ and quadratic in $\Omega$.

With $e = e_{0} + f$ it has four parts by degree in $(f, \Omega)$. The first is a divergence. The second is the free first-order theory in first-order form. Since everything depends on $e_{0} + f$, the derivative of each part with respect to the background frame equals the derivative of the next with respect to $f$. This is the self-coupling rule: the source in the equation of each order is the frame derivative of the order before. The first-order equation itself is the frame derivative of the divergence. The fourth part does not contain the background frame, so the rule stops after two steps; in the variable $\hb$ it would not stop.

At fixed $\Omega$ the frame derivative of the whole density is $-\det(e)$ times the Einstein map, contracted with the variation. Expanding this identity to second order: the quadratic part of the Einstein map, in the parametrisation in which $\hb^{-1}$ is linear in the first-order field, is minus the frame derivative of the free density, up to a term that is conserved identically for any $\Omega$. The stored second-order stress is defined as that quadratic part in another parametrisation and differs by the first-order Einstein map of a local quadratic field; so its agreement with the self-source is automatic and is not a test of self-coupling.

The rule is Taylor's theorem and holds for every function of $e_{0} + f$. The free part on flat spacetime does not determine its own frame derivative: a second extension with the same free part gives another cubic part. So the iteration derives Einstein's equations only given that the background frame and the field enter through their sum, that the divergence is kept, that derivatives are bounded and that matter enters through the frame map. The bound on derivatives and the coupling of matter are the conditions of the stored routes in another form; the first hypothesis is not a reading of the field-space premise; and there is one more rule, about identically conserved terms. Verdict: reduced, not derived.

Ledger: transport-absent. This is the standard first-order form of general relativity in the variables of Gauge Theory Gravity on flat spacetime; the completion is not used.

## lay
One old idea for deriving Einstein's theory of gravity starts from the theory of weak gravitational waves and asks gravity to act on its own energy. Repeating the step is supposed to rebuild the full theory. The series had named this route and never carried it out.

Here it is carried out in the series' description of gravity, where gravity is a pair of fields on flat spacetime. In suitable variables the full theory is a polynomial with four parts, and each part is obtained from the one before by the self-action step. The step is needed only twice. The energy that the series had already computed for weak waves is defined as the second-order part of Einstein's equations, so it agrees with what the step produces, up to a kind of term that never affects conservation; the agreement is automatic and tests nothing, and a test of it that was set before the computation could not have failed as it was worded.

But the step turns out to be ordinary calculus in disguise: it works for any theory in which the background and the field appear only added together. It does not select Einstein's theory. To get Einstein's theory one must still assume the things the series' other routes assume. So the route is completed and it does not remove an assumption.

## one-liner
Reduced, not derived: with the frame map $e = \hb^{-1}$ the density $\det(\hb)^{-1}\mathcal{R}/2$ is a polynomial, quadratic in $e$ and of degree at most two in $\Omega$ (adjugate identity $\det(e)e^{-1}(A) = e^{T}(AI)I^{-1}$); for $e = e_{0} + f$ its parts of degree one to four in $(f, \Omega)$ satisfy $\partial_{e_{0}}L_{n} = \partial_{f}L_{n+1}$, so self-coupling to the frame derivative closes after two steps, the first-order equation being the frame derivative of a divergence; the frame derivative of the density is $-\det(e)$ times the contracted Einstein map, so the quadratic part of the Einstein map in the frame map (the quadratic part of the stored Einstein map at $r = 1$) is minus the frame derivative of the free density up to an identically conserved term, an agreement that is automatic; the rule is Taylor's theorem for any function of $e_{0} + f$ and gives Einstein's equations only under the hypotheses that field and background enter through their sum, that the divergence part and this choice of stress are kept, that derivatives are bounded and that matter enters through the frame map.
