---
id: synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free
kind: claim
version: 1
title: 'Path independence with one generator: the momentum constraint and what it leaves free'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, quantum-gravity]
proposed_by:
  kind: ai
  session: 2026-11-30-einstein-routes
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question whether path independence with one generator gives the source clause, the three decisions asked of it, the kill conditions, the instruction to work from the stored results and to state everything in geometric algebra)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-einstein-routes
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - synthesis.imported-maxwell-stress-spacetime-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_matter_in_the_field_has_the_inverse_derived_metric_as_structure_function
- kind: check
  ref: check.py::check_structure_function_of_scalar_matter_is_the_product_of_its_two_coefficient_fields
- kind: check
  ref: check.py::check_mismatch_on_the_momentum_fixes_the_cubic_terms_and_is_the_momentum_generator
- kind: check
  ref: check.py::check_mismatch_identity_tests_each_coefficient_of_the_potential_and_detects_a_divergence
- kind: check
  ref: check.py::check_unit_lapse_evolution_keeps_the_momentum_generator_without_forcing_it_to_vanish
- kind: check
  ref: check.py::check_a_scalar_second_variable_passes_and_changes_the_exchange
lineage:
  motivated_by:
  - synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, on the clause that the whole stress of matter is the
    source at first order. The stored closure result assumes the four first-order constraints with the
    matter's energy and momentum densities in them, hypothesis (CON), and derives the response of matter. This
    result asks whether (CON) can be a consequence: of the requirement that the evolution of every variable
    between two slices does not depend on the slices passed through, with one generator of the deformations
    of a slice for the field and the matter. Route: the mismatch between two normal deformations taken in the
    two orders, after the tangential deformation that the geometry of slices prescribes, is computed on the
    momentum of the field; its matter part needs only the stored response and is an identity between flows of
    the stored matter; its field part is a polynomial identity in three momenta, computed for the forced
    quadratic terms of the stored closure result with four unknown cubic terms. Kill conditions registered
    before computing: the matter's generators in the field have a structure function that does not depend on
    the field; the mismatch on the momentum is zero or a number; one generator at unit lapse already forces
    the constraints, so that path independence is idle; a family of generators with a free function of a
    second variable has the same structure function; path independence is not a reading of a stored object;
    the stored matter fields need different structure functions; nothing is computed in the store's
    variables. Outcome: the first, second, third and sixth did not fire; the fourth fired (clause (vi)); the
    fifth fired in part (Reading): the displacement freedom is stored as a freedom of the fields, the
    requirement on a law of evolution in canonical form is not stored, and one generator is not stored. What
    the result does NOT settle: it does not derive the bound on derivatives (the forced quadratic terms used
    in clause (iv) were obtained under the stored hypothesis (LOC2), and the cubic terms are sought among
    those without derivatives); it does not treat the Dirac field; it does not go beyond the first order at
    which the mismatch is not a number; the representation condition (ALG) of clause (iii) is verified only
    on the momentum of the field and only at that order; the cosmological term is excluded by taking the flat
    field as admissible; a coupling of the field's momentum to matter, which a curvature coupling of a
    scalar produces, is excluded by hypothesis (R) and is named there; brackets are classical. The count of
    hypotheses does not fall against the stored closure result: (CON) and closure are exchanged for (R), (ONE),
    (PI) and the field's own generator (Phi), which the store obtains only from the closure result under (CON);
    counting (Phi) the count rises by one, and without (Phi) only clause (ii) is derived. The
    hypothesis (Phi) is named; clause (iv) is not blind to divergences of the potential (no solution with its
    first-derivative form, also found by an independent computation in position space), though a
    three-parameter family of divergence changes with matching cubic terms passes; the energy constraint and the
    identification with the stored scalar admixture are labelled argued. Near entries, none a duplicate: the stored closure result has (CON) as a hypothesis and leaves
    the cubic terms untouched; hypothesis (U) of the stored result on the source of the field is one
    generator for the pair on the two free directions with the source read from the equation of the pair,
    which clause (v) here shows does not reach the four constraints; the stored scalar admixture is the
    non-local form of the model of clause (vi); a result filed in the same session, on the first-order field
    mixed with one scalar in two frames, gives that model's field equations at a momentum, and clause (vi)
    here is the statement about generators in the frame where the velocities are not mixed, so the two are to
    be read together and neither repeats the other. Decisions for the maintainer: (1) whether (PI) and (ONE) stay
    hypotheses local to this result (they are kept local, no assumes edge is declared) or are registered
    beside Premise (TT); (2) whether the open problem records that the source clause is reduced to (R), (ONE)
    and (PI) relative to the pair being the only gravitational variables, and the attack item for the next
    order of closure records that the cubic terms without derivatives are now fixed by clause (iv); (3)
    whether the works of Teitelboim (1973), Kuchar (1974) and Hojman, Kuchar and Teitelboim (1976) are
    imported as Facts, which needs them read; (4) whether the scalar second variable of clause (vi) is to be
    tied to the stored rung field and its open curvature coupling, which is argued in the Reading and not
    computed here. Prior art, not premises. The mechanism is Teitelboim's (the mismatch of two deformations
    and the dependence of the structure functions on the canonical variables force the generators to vanish)
    and the programme is that of Hojman, Kuchar and Teitelboim; neither paper nor Kuchar (1974) was obtained
    (their abstract pages were searched for on 30 November 2026 and not retrieved), so all three are cited
    from memory. Read on that day through a summarising fetch of the arXiv text: I. Kouletsis,
    arXiv:gr-qc/9801019, for its account of them (six postulates of Hojman, Kuchar and Teitelboim: evolution,
    representation of the strong algebra, reshuffling, ultralocality, reversibility, path independence; path
    independence enforces the initial value constraints; the name of the principle is Kuchar's; a flaw in
    Teitelboim's reasoning on constrained systems that weakens the algebra is noted there). Scalar-tensor
    theories (Brans and Dicke 1961): from memory. No novelty is claimed for the mechanism or for the
    scalar-tensor model; what is new to the store is the mismatch computed in the series' variables with the
    stored matter, the identification of the structure function with the stored response, the four cubic
    terms, the unit-lapse control, and the exact checks. Ledger: transport-absent.
---

## formal
Units $\hbar = c = 1$, $\Cl(1,3)$ with frame $e_{0}, e_{1}, e_{2}, e_{3}$, and the gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) at first order about the flat field; its field equation (clause (f)) is not assumed. Setting and notation of Theorem \claimref{synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order} (the closure theorem): the plane $\Sigma$: $e_{0} \cdot x = \text{const}$; the first-order field in the gauge $h(e_{0}) = 0$ as a field $h$ of symmetric maps of the space directions with components $h_{ij}$, $\tau = \tr h$, and a second such field $\pi$; $R[h] = \partial_{i}\partial_{j}h_{ij} - \Delta\tau$, $(\mathsf{D}\pi)_{a} = 2\partial_{j}\pi_{aj}$, $\mathsf{K}(\pi) = \ip{\pi}{\pi} - \tfrac12(\tr\pi)^{2}$; for a stress map $T$ the densities $\mathcal{E}_{T} = e_{0} \cdot T(e_{0})$, $\mathcal{P}_{a} = e_{a} \cdot T(e_{0})$, $S_{ab} = e_{a} \cdot T(e_{b})$; smearing $X[N] = \int_{\Sigma}N X$, $\mathcal{P}[\xi] = \int_{\Sigma}\xi^{a}\mathcal{P}_{a}$, $S[\Theta] = \int_{\Sigma}\Theta^{ab}S_{ab}$, with test functions of compact support. $U(h)$ and $V_{a}$ are the potential and the vector term that the closure theorem forces (its clause (v)), and $g$, $\gamma$, $s = g/\gamma$ its constants. For a test field $\theta$ of symmetric maps of the space directions, $\pi[\theta] = \int_{\Sigma}\theta_{ab}\pi_{ab}$, and for a vector field $v$ of space $\theta(v)$ has components $\theta_{ab}v^{b}$. For two functions $N, M$ write $\zeta_{N,M} = N\partial M - M\partial N$.

\emph{Hypotheses.} (CAN) \emph{Canonical variables}, as in the closure theorem: $\{h_{ij}(x), \pi_{kl}(y)\} = \gamma\,\tfrac12(\delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk})\,\delta(x - y)$, and $(h, \pi)$ commute with the matter. (R) \emph{Response, without the field's momentum.} In the first-order field the matter's generator of a normal deformation with lapse $N$ is $\mathcal{E}^{h}[N] = \mathcal{E}_{T}[N] - \tfrac{s}{2}\ip{h}{S}[N] + O(h^{2})$, the canonical form of the stored response $-\tfrac12\ip{h}{T}$ of Theorem \claimref{synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel}(v) in the scaling of the closure theorem (for the scalar field it is shown in clause (vii) of the closure theorem; for the Maxwell field it is the canonical coupling in the space metric $\delta + s\,h$, argued there), and its generator of a tangential deformation is $\mathcal{P}[\xi]$; neither depends on $\pi$. (ONE) \emph{One generator.} A normal deformation of $\Sigma$ with lapse $N$ and a tangential one with vector field $\xi$ change every variable $F$, of the field or of the matter, by $\{F, H_{0}[N]\}$ and $\{F, H[\xi]\}$, where $H_{0} = \Phi_{0} + \mathcal{E}^{h}$ and $H_{a} = \Phi_{a} + \mathcal{P}_{a}$ with $\Phi_{0}, \Phi_{a}$ local densities in $(h, \pi)$ alone. (PI) \emph{Path independence.} Write $\Gamma^{ab} = \delta^{ab} - s\,h_{ab} + O(h^{2})$ for the inverse of the derived metric (clause (d) of the Definition) on the space directions, up to its sign. For every variable $F$ and all $N, M$ the \emph{mismatch}
\[
\mathsf{M}_{F}(N, M) = \{\{F, H_{0}[N]\}, H_{0}[M]\} - \{\{F, H_{0}[M]\}, H_{0}[N]\} - \int_{\Sigma}\Gamma^{ab}(\zeta_{N,M})_{b}\,\{F, H_{a}\}
\]
vanishes on the data admitted: the two orders of two normal deformations agree after the tangential deformation by $\Gamma(\zeta_{N,M})$, which is the displacement between the two slices reached. (ALG) \emph{Representation,} used in (iii) only: $\{H_{0}[N], H_{0}[M]\} = \int_{\Sigma}\Gamma^{ab}(\zeta_{N,M})_{b}H_{a}$ as functionals. ($\Phi$) \emph{The field's own generator,} used in (iv) and (v) only: $\Phi_{0} = -\tfrac1g\bigl(R[h] - s\,\mathsf{K}(\pi) + s\,U(h) + s^{2}Y\bigr) + \ldots$ and $\Phi_{a} = -\tfrac1g\bigl((\mathsf{D}\pi)_{a} + s\,V_{a}\bigr) + \ldots$, the forced terms of the closure theorem divided by $-g$, with $Y = y_{1}h_{ab}\pi_{ac}\pi_{cb} + y_{2}\,\tau\ip{\pi}{\pi} + y_{3}\ip{h}{\pi}\tr\pi + y_{4}\,\tau(\tr\pi)^{2}$ unknown and the dots standing for terms that do not enter at order one (cubic in $h$, and of higher order). The store obtains these terms only from the closure theorem, under its hypotheses (CON), (LOC2) and (FC); ($\Phi$) takes them as given expressions and does not say that they vanish.

\emph{Orders} as in the closure theorem: $h$, $\pi$ and the matter's densities have order one, the bracket of (CAN) removes one $h$ and one $\pi$, and the matter's bracket of two densities is of order one. The part of order zero of $\mathsf{M}_{\pi[\theta]}$ vanishes identically; the statements below are about its part of order one.

\textbf{Theorem.}
\begin{enumerate}
\item[(i)] \emph{The structure function of the matter is the stored response (proved).} For the scalar field and for the Maxwell field of the stored stress map $T(a) = -\tfrac12 F a F$ (Fact \claimref{synthesis.imported-maxwell-stress-spacetime-algebra}, imported), under the matter's bracket,
\[
\{\mathcal{E}_{T}[N], S[M\theta]\} - \{\mathcal{E}_{T}[M], S[N\theta]\} = 2\,\mathcal{P}[\theta(\zeta_{N,M})]
\]
for every field $\theta$ of symmetric maps. Hence with (R), $\{\mathcal{E}^{h}[N], \mathcal{E}^{h}[M]\} = \mathcal{P}[\Gamma(\zeta_{N,M})] + O(h^{2})$: the matter's generators in the field obey their equal-time relation with the structure function $\delta - s\,h$. For the scalar field with generator $\int N\,\tfrac12\bigl(A\varpi^{2} + B^{ab}\partial_{a}\phi\,\partial_{b}\phi + C m^{2}\phi^{2}\bigr)$, $A$, $C$ functions and $B$ a field of symmetric maps, the bracket of two is $\mathcal{P}[AB(\zeta_{N,M})]$ exactly. A response through the trace of the stress alone, $\theta = \tfrac13\tau\,\id$ for $h$, gives a structure function that is a multiple of the identity.
\item[(ii)] \emph{The matter's part of the mismatch (proved).} Under (CAN), (R) and (ONE), for $\Phi_{0}$ even in $\pi$ and $\Phi_{0}, \Phi_{a}$ otherwise arbitrary,
\[
\mathsf{M}_{\pi[\theta]}(N, M) = s\gamma\,\mathcal{P}[\theta(\zeta_{N,M})] + (\text{a functional of } (h, \pi) \text{ alone}) + (\text{order two}) .
\]
Finite sums of the vector fields $\theta(\zeta_{N,M})$ give every vector field of compact support. So (PI) holds only on data on which the matter's momentum density, whole and with the coefficient $s\gamma$, equals a local expression in the field; if $\Phi_{0} = \Phi_{a} = 0$ it holds only where $\mathcal{P}_{a} = 0$.
\item[(iii)] \emph{The mismatch under (ALG) (proved).} If (ALG) holds, then for every $F$, $\mathsf{M}_{F}(N, M) = \int_{\Sigma}\{F, \Gamma^{ab}\}(\zeta_{N,M})_{b}\,H_{a}$, and $\mathsf{M}_{\pi[\theta]}(N, M) = s\gamma\,H[\theta(\zeta_{N,M})]$ at order one. So (PI) holds exactly on the data with $H_{a} = 0$; the mismatch vanishes identically if $\Gamma$ does not depend on the canonical variables.
\item[(iv)] \emph{The field part, computed (proved by exact finite computation, given ($\Phi$)).} Assume ($\Phi$). Then the field part of $\mathsf{M}_{\pi[\theta]}(N, M)$ equals $-(\mathsf{D}\pi)[\theta(\zeta_{N,M})]$ for all $\theta, N, M$ if and only if
\[
(y_{1}, y_{2}, y_{3}, y_{4}) = (-2, \tfrac12, 1, -\tfrac14), \qquad\text{that is}\qquad \mathsf{K} - s\,Y = (1 - \tfrac{s}{2}\tau)\bigl(\ip{\pi}{\pi} - \tfrac12(\tr\pi)^{2}\bigr) + 2s\,h_{ab}\pi_{ac}\pi_{cb} - s\ip{h}{\pi}\tr\pi ,
\]
the terms through first order in $h$ of $(\det \mathsf{g})^{-1/2}\bigl(\tr(\pi \mathsf{g}\pi \mathsf{g}) - \tfrac12(\tr\pi \mathsf{g})^{2}\bigr)$ for $\mathsf{g} = \id + s\,h$. With these,
\[
\mathsf{M}_{\pi[\theta]}(N, M) = -\,C[\theta(\zeta_{N,M})] + (\text{order two}), \qquad C_{a} = (\mathsf{D}\pi)_{a} - g\,\mathcal{P}_{a} ,
\]
so (PI) on $\pi$ holds exactly where the lowest-order momentum constraint of the closure theorem's hypothesis (CON) holds. For no value of $y$ is the field part another multiple of $(\mathsf{D}\pi)[\theta(\zeta_{N,M})]$ (computed for the multiples $0, \tfrac12, -1, 2$); there is no solution without the tangential term of $\mathsf{M}$, with $V_{a}$ changed in its last coefficient, or with any one of the ten coefficients of $U$ changed by one. The identity is not blind to divergences: with $U$ replaced by the expression in first derivatives of $h$ that differs from it by a divergence, $-\tfrac14\partial_{k}h_{ij}\partial_{k}h_{ij} - \tfrac12\partial_{k}h_{ij}\partial_{i}h_{kj} + \partial_{i}h_{ij}\partial_{k}h_{kj} - \tfrac12\partial_{i}h_{ij}\partial_{j}\tau + \tfrac14\partial_{k}\tau\partial_{k}\tau$, there is no solution, since $N U$ changes by a term in $\partial N$. It does not fix $U$ at each point: $U$ changed by a divergence in a three-parameter family, with matching changes of $y$, also solves it (computed; for example $U + \tfrac12(\tau\Delta\tau + \partial_{k}\tau\,\partial_{k}\tau)$ with $y_{4} = -\tfrac18$), so the values of $y$ above are relative to the form of $U$ in ($\Phi$). Without ($\Phi$) what is derived is (ii).
\item[(v)] \emph{One lapse is not enough (proved, given ($\Phi$)).} With the generators of (iv) and unit lapse only, $\partial_{t}F = \{F, H_{0}[1]\}$, the functions $C_{a}$ are constant in time at lowest order: $\{\mathcal{E}_{T}[1], \mathcal{P}[\xi]\} = S[\partial_{a}\xi^{b}]$ for the scalar and the Maxwell field, and the gradient of $\int_{\Sigma}U$ has no divergence. So data with $C_{a} \neq 0$ evolve consistently under one generator at one lapse, with the six equations of second order sourced by the stress: (ONE) for a single slicing by planes does not give the constraints, and (PI) does.
\item[(vi)] \emph{What it leaves free: a scalar second variable (proved, except the sentence marked argued).} By (i) the generators with coefficient fields $(Af, B, C)$ and $(A, fB, f^{2}C)$ differ and have one structure function, for every function $f$. To first order in a field $\varphi$ that commutes with $(h, \pi)$ and the matter, the generator $\mathcal{E}^{h}[N] + \tfrac{c}{2}\,(\mathcal{E}_{T} - S_{kk})[N\varphi]$ has the bracket of (i) unchanged, for the scalar and the Maxwell field: $\{\mathcal{E}_{T}[N], (\mathcal{E}_{T} - S_{kk})[M\varphi]\} - \{\mathcal{E}_{T}[M], (\mathcal{E}_{T} - S_{kk})[N\varphi]\} = 0$; for the Maxwell field $\mathcal{E}_{T} - S_{kk} = 0$. If $\varphi$ is itself a canonical scalar field entering as matter of the stored kind, with momentum $\varpi_{\varphi}$, the added term has no $\varpi_{\varphi}$ and no $\pi$, so the mismatch on $\pi$ is that of (iv), with $\varphi$ among the matter, and the mismatch on $\varpi_{\varphi}$ has no term from $\Gamma$. The added term is the stored response $-\tfrac12\ip{h}{T}$ to the Weyl-flat field $-c\,\varphi\,\id$ on all four directions, since $\tr T = \mathcal{E}_{T} - S_{kk}$. With the generator $\tfrac12(\varpi_{\varphi}^{2} + \partial_{k}\varphi\,\partial_{k}\varphi)$ for $\varphi$ and $g = 16\pi G$, the energy of two bodies at rest is $1 + 2\sigma$ times Newton's, $\sigma = c^{2}/2g > 0$, and a source whose stress has no trace does not feel $\varphi$: in the stored exchange $\ip{T}{T'} - \tfrac12\tr T\,\tr T'$ two bodies at rest couple with $\tfrac12 + \sigma$ against $\tfrac12$, a null source to a body at rest as before. Here (R), (ONE), (PI) and the conclusion of (iv) hold with $\varphi$ among the matter, its momentum density in $C_{a}$ with the rest; what fails is the source clause for $s\,h - c\,\varphi\,\id$, the field ordinary matter responds to. So the clause is not a counter-model to (iv): it shows that the conclusion concerns $h$, and that ``$h$ is the field ordinary matter responds to'' is a further hypothesis. \emph{(Argued.)} The model is the scalar admixture of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models} at $\beta = -6\sigma$, in local form and with a scalar of positive energy: argued here from bodies at rest and a null source, the check pinning only the static ratio; at every momentum the identification is clause (iv) of the companion result \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}, which also holds the statement in both frames. So (R), (ONE) and (PI) give the source clause for the field ordinary matter responds to only if $(h, \pi)$ are the only gravitational variables.
\end{enumerate}

\emph{Reading (argued).} \emph{What is derived.} The closure theorem assumes that the four expressions $C_{0}, C_{a}$ vanish, with the matter's energy and momentum densities in them, and derives the response. Here the response is assumed and the vanishing derived: the matter's own generators are by (i) generators of deformations in the derived metric, so the displacement between the two slices reached by two normal deformations depends on $h$; $\pi$ does not commute with $h$; so the two orders disagree on $\pi$ by the total generator of tangential deformations, and agree only where it vanishes. The matter's momentum density enters whole because the generator of the matter's tangential deformation is its whole momentum density, and with the coefficient $s\gamma = g$ because the response has the coefficient $s$. The energy half is argued, not proved here: by clause (iv) of the closure theorem the bracket of $C[\xi]$ with $C_{0}[N]$ is $C_{0}$ smeared with $g\,\xi^{a}\partial_{a}N$, so $C_{a} = 0$ is kept by every normal deformation only where $C_{0} = 0$, if (PI) is to hold on the evolved data. The two results together say that, given (CAN), one generator, the field's own generator ($\Phi$), the bound on derivatives and path independence, the source clause in the momentum constraint (in the energy constraint, argued) and the response through the whole stress imply one another. \emph{Is path independence stored?} No. The transport principle concerns division at zero divisors and its completions and says nothing of slicings. Clause (e) of the Definition gives the displacement freedom as a change of the fields; (PI) is the statement that a law of evolution given by a generator is covariant under it, in canonical form: a displacement that fixes the first and last slice changes the slices between. That requirement on a law is the gauge principle of the cited source of the Definition, and it is not a stored clause. (ONE) is not stored either: it may be read (argued) as hypothesis (U) of the theorem on the source of the field carried from the pair on the two free directions to the whole first-order field and to every lapse, though stored (U) is a statement about the mode at null momentum and the reading of its source; without (PI), (ONE) at all lapses only defines the flows, and the content that is proved is (v); at one lapse it gives the source of the six equations of second order and, by (v), not the four constraints. So (PI) and (ONE) are to be counted as hypotheses, one each. \emph{Circularity.} (CON) is not assumed. (ONE) says which expression generates deformations and not that it vanishes, and (v) shows the difference is real. The forced quadratic terms used in (iv) were obtained in the closure theorem under (CON); they enter here as hypothesis ($\Phi$), so the identification of the mismatch with the stored constraint uses (CON) indirectly, through the form of the field's generator. (iv) tests them: every coefficient of $U$ and the last of $V_{a}$ is confirmed by an identity that the closure theorem did not use. \emph{The count.} (CON) and closure are exchanged for (ONE), (PI) and ($\Phi$), with (R), the canonical form of a stored result, in place of the response the closure theorem derives; (CAN) and the bound on derivatives stay. ($\Phi$) is the part of the generator without matter, which the store obtains only from the closure theorem under (CON). Without ($\Phi$), clause (ii) is what is derived: the matter's whole momentum density, with coefficient $g$, equals a local expression in the field on the admitted data. The number of hypotheses does not fall; counting ($\Phi$), it rises by one. What changes is their kind: the source clause is no longer a separate clause about the field equation, it is the response read backwards by a principle about evolution. \emph{What it does not give.} (a) By (vi), nothing about a further gravitational variable: a scalar coupled through the trace of the stress passes, and the stored rung field with a nonzero curvature coupling and a nonzero vacuum value would be such a variable (argued; its curvature coupling brings a coupling of $\tr\pi$ to the scalar's momentum, which (R) excludes; it is computed, as the cross entry of the velocities, in clause (vi) of \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}, and the statement that the source clause is relative to the frame when such a scalar exists belongs to that result, of which the last sentence of (vi) here is one instance). (b) Nothing about the bound on derivatives: (iv) takes the quadratic terms of the closure theorem, which rest on its hypothesis (LOC2), and seeks the cubic terms without derivatives; the squares of the first-order curvature that drop out of the closure theorem's brackets are not tested here. (c) Not the constant $g$, and not the cosmological term. (d) The Dirac field is not treated. \emph{Limits.} Order one of the mismatch, on $\pi$ only: the mismatch on $h$ and on the matter at the next order, and (ALG) as a statement about all variables, are not computed. Classical brackets. The Maxwell relations of (i) and (vi) hold on and off the fields without divergence; that of (v) is checked on them.

## technical
The stored closure result takes the four first-order constraints of gravity, with the energy and momentum densities of matter in them, as a hypothesis, and shows that consistency then forces the way matter responds to the field. This result runs the argument the other way and asks what replaces the hypothesis.

The principle tested is path independence. Data on a slice can be carried to a later slice through different sequences of slices between; the result should not depend on the sequence. Pushing a slice forward by an amount $N$ and then by $M$, or in the other order, reaches two slices that differ by a sideways shift, and the size of the shift is set by the geometry within the slice. If one generator moves both the field and the matter, the two orders differ by a term proportional to that generator of sideways shifts wherever the shift depends on a variable that the generator moves.

Three things are computed exactly. First, for the stored scalar and Maxwell matter the sideways shift is governed by $\delta - s\,h$, the inverse of the derived metric, exactly when the matter responds to the field in the stored way; so the shift does depend on the field. Second, the mismatch of the two orders on the field's momentum has a matter part equal to the matter's whole momentum density, with a fixed coefficient, whatever the field's own generator is. Third, for the field's own generator taken from the closure result, the field part of the mismatch completes this to the stored momentum constraint, and it does so for exactly one choice of the four cubic terms of the form $h\pi\pi$, the ones in the first-order expansion of the kinetic term of the canonical form of Einstein's theory. Every coefficient of the forced potential is confirmed again by this identity.

So, given canonical variables, the stored response, one generator, path independence and the field's own generator taken from the closure result (which obtained it under its constraint hypothesis), the momentum constraint with the whole momentum density of matter follows; the energy constraint with it is argued, by the stored bracket of the two, if path independence is to hold on the evolved data. Without the field's own generator as an input, what is derived is that the matter's whole momentum density equals some local expression in the field. A control shows that path independence does work here: with one generator and a single slicing the momentum constraint's left side is merely constant in time, and need not vanish.

Two limits are exact. A second gravitational variable is not excluded: a scalar coupled to the trace of the stress leaves every identity intact and changes the attraction of bodies at rest relative to the bending of light; it is, by an argument from bodies at rest and light, the stored scalar admixture in local form, and the companion result on one scalar in two frames proves that at every momentum. In that model every hypothesis and the conclusion hold with the scalar counted as matter; what it shows is that the field in the conclusion need not be the field ordinary matter responds to. And the bound on derivatives is not obtained. Path independence and one generator are not stored statements; with the field's own generator they are three hypotheses in place of the closure result's two, so the number of hypotheses of the route rises by one.

## lay
Einstein's theory includes four conditions that hold at every moment and tie the gravitational field to the energy and momentum of matter. An earlier result in this collection assumed those conditions and worked out a consequence. This one asks where the conditions themselves could come from.

The idea tested is simple to state. Take a snapshot of the world on a surface of constant time, and move forward to a later surface. There are many ways to get there, through different stacks of surfaces in between, and the answer should not depend on the way chosen.

Under three assumptions (the field has a position-like and a momentum-like part, matter feels the field in the standard way, and one rule moves both matter and field forward), and taking the field's own part of that rule from the earlier result, which had assumed the four conditions to find it, the calculation shows that the answer does depend on the way chosen, by an amount equal to one of the four conditions. So demanding that it not depend on the way is the same as demanding that condition; that the others follow is argued, not proved here. Without the borrowed part of the rule, the calculation shows only that the momentum of matter must equal some expression in the field. The energy and momentum of matter appear in the conditions whole, because they are what moves matter forward and sideways.

Two cautions come out as clearly. If gravity had a second ingredient, a field with no direction, the same demand would be met by a different theory in which bodies at rest attract each other more strongly, relative to the bending of light, than Einstein's theory predicts. And the demand does not say why the equations involve no more than two rates of change. The demand itself is an added assumption, not something already in the collection, and with the borrowed part of the rule the list of assumptions is one longer than before, not shorter.

## one-liner
Given canonical variables $(h, \pi)$ for the first-order field, the stored response of matter (R) with no coupling to $\pi$, one generator of the deformations of a slice for field and matter (ONE), and path independence of evolution (PI), with the field's own generator taken from the stored closure result (obtained there under its constraint hypothesis), at the first order at which the mismatch of two normal deformations is not a number and on the field's momentum only: the scalar and Maxwell matter have the structure function $\delta - s\,h$; the mismatch on $\pi[\theta]$ is the stored momentum constraint smeared with $\theta(N\partial M - M\partial N)$, the matter's whole momentum density included, for exactly one choice of the four cubic terms $h\pi\pi$; one generator at a single lapse does not force it; a scalar second variable coupled to the trace of the stress passes, with the conclusion then about a field that is not the one ordinary matter responds to (argued to be the stored scalar admixture in local form); the bound on derivatives is not obtained, and (PI) and (ONE) are hypotheses that are not stored; without the field's own generator only the statement about the matter's momentum density is derived, and the count of hypotheses rises by one.
