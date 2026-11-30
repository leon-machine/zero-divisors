---
id: synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
kind: claim
version: 1
title: 'Closure of the first-order gravitational constraints with matter, at second order'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, quantum-gravity]
proposed_by:
  kind: ai
  session: 2026-11-30-three-biggest
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question, the route by closure of the constraints, the three decisions asked of it, the kill conditions, the instruction to work from the stored results and to state everything in geometric algebra)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-three-biggest
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction@1
  - synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators@1
  - synthesis.second-order-stress-of-the-first-order-gravitational-field@1
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - synthesis.imported-maxwell-stress-spacetime-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_first_order_constraints_are_the_stored_components_and_their_field_parts_commute
- kind: check
  ref: check.py::check_scalar_field_densities_obey_the_equal_time_relations
- kind: check
  ref: check.py::check_maxwell_densities_obey_the_equal_time_relations_on_source_free_fields
- kind: check
  ref: check.py::check_closure_fails_with_matter_alone
- kind: check
  ref: check.py::check_closure_at_the_first_nontrivial_order_has_a_nine_dimensional_solution_space
- kind: check
  ref: check.py::check_normal_form_one_constant_and_the_response_to_the_whole_stress
- kind: check
  ref: check.py::check_two_kinds_of_matter_close_only_with_one_coupling
- kind: check
  ref: check.py::check_forced_potential_is_the_time_time_component_of_the_stored_einstein_map_on_static_fields
- kind: check
  ref: check.py::check_forced_kinetic_term_is_the_time_time_component_of_the_stored_einstein_map
- kind: check
  ref: check.py::check_forced_vector_terms_are_the_time_space_components_of_the_stored_einstein_map
- kind: check
  ref: check.py::check_squares_of_the_first_order_curvature_drop_out_of_every_bracket
- kind: check
  ref: check.py::check_null_energy_of_the_shear_closes_along_a_generator_only_with_the_stored_constant
- kind: check
  ref: check.py::check_without_matter_closure_does_not_tie_the_kinetic_term_to_the_potential
lineage:
  motivated_by:
  - synthesis.second-order-stress-of-the-first-order-gravitational-field
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins
  - synthesis.premise-canonical-pair-on-the-two-null-directions
extraction:
  open_problem: op.einstein-from-the-field-theory
  flags:
  - 'beyond one flat chart: the generator closed to a period in the computed instance of clause (ix), the setting of clause (vii) of the stored null-plane theorem'
  note: >-
    Filed against op.einstein-from-the-field-theory, on the route named there as one algebra holding the
    gravitational and matter fields whose consistency conditions are the field equations. The algebra taken is
    the one the stored lattice model already has in its variant with variables of the field's own: the
    first-order field in the gauge of a frame as a canonical pair of symmetric maps of space, the four
    first-order constraints, and matter. Consistency is read as: every bracket of two constraints is a
    combination of constraints. Route: the brackets are computed at the first order at which they are not
    numbers, where they involve the terms of the constraints quadratic in the field and the terms in which the
    field multiplies the matter's stress, and nothing cubic; this is what the statement calls second order.
    The matter enters only through the equal-time relations of its energy density, momentum density and
    stress, which are proved here for the scalar field and for the Maxwell field of the stored stress map.
    Everything is an exact finite computation: a local functional linear in the fields and bilinear in two
    test functions is a polynomial in two momenta for each field component, and the closure conditions on an
    ansatz of 44 coefficients are a homogeneous linear system over the rationals, of rank 35. Kill conditions
    registered before computing: closure holds for a family of self-sources or with none; the stored matter
    fails the equal-time relations; the canonical form does not reproduce the stored first-order map; closure
    demands nothing; closure cannot be met; the solution space is larger than the redefinitions or misses the
    stored quadratic part; the normalisation of the field's own term is free; every clause already follows
    from the first-order results without a bracket. Outcome: closure fails with matter alone and can be met;
    within the ansatz of at most two derivatives the solution is unique up to seven redefinitions and one
    constant, and is the time components of the stored Einstein map through second order; the first
    registered condition fires outside that ansatz, where squares of the first-order curvature are free at
    this order; the last fires in part, since the statement that the space part of the stress is a source of
    the first-order field already follows from hypothesis (CON) taken in every frame, with no bracket. What
    the result does NOT settle: it does not derive condition (Q) of the stored field-equation theorem (the
    bound on derivatives is assumed as (LOC2), and clause (viii) shows closure cannot supply it at this
    order); it does not go beyond the order stated (the cubic terms of the constraints, hence the six
    second-order equations that are not constraints, are not reached, except through the remark on every
    frame in the Reading); it does not fix Newton's constant or the cosmological term; it assumes canonical
    variables on all six components of the field, which is more than Premise (TT); matter with spin is not
    covered and no stress map of the Dirac field is stored in the form used here; the brackets are classical,
    and the terms that are numbers in the matter's operator relations are not treated. The count of
    hypotheses does not fall against the stored field-equation theorem: its conditions (C) and (Q) are
    exchanged for (CAN), (CON), (LOC2) and closure, with (DS) proved for the stored spinless matter. Added after review: clause (viii)(f) (without matter the kinetic term and the potential close
    independently, so the one constant comes from matter that carries momentum and stress) was found by the
    reviewer of this entry and is computed in the check; the reviewer also found that the check asserted
    the relation alpha beta = -g where it should derive it from the matter's bracket of two energy
    densities, which is corrected; and the reviewer recomputed the count on an engine of its own (rank 35 in
    44) and on a wider ansatz that adds the algebraic couplings of pi to the matter's densities and four
    parity-odd terms (54 unknowns, rank 44, the one further direction a density that vanishes identically):
    no new solution. That wider computation is the reviewer's and is not in the check here. The ansatz as
    filed has no coupling of pi to the matter and no coupling with derivatives to the matter. Near
    entries, none a duplicate: the stored second-order stress result assumes the matter's conservation law in
    the field and fixes the flat divergence of the self-source only; the stored lattice model has commuting
    constraints and matter at rest; no stored result computes a bracket of the constraints with matter that
    carries momentum. Decisions for the maintainer: (1) whether the open problem records the result with an
    attack item for the next order (the cubic terms) and one for matter with spin; (2) whether the theorem of
    Farkas and Martinec (closure alone, for a generator quadratic and ultralocal in the momentum with any
    potential, gives Einstein's or the ultralocal algebra) and that of Hojman, Kuchar and Teitelboim are to be
    imported as Facts, which would carry the result to every order on their scope; (3) whether (CAN), (CON),
    (DS), (LOC2) and closure stay hypotheses local to this result (they are kept local, and no assumes edge is
    declared); (4) whether the polynomial-symbol engine of check.py moves into the toolkit; (5) whether limit
    (f) of Premise (TT) and the Reading of the stored null-plane theorem cite clause (v) here for the
    normalisation of the pair; (6) the two papers that carry the mechanism (Teitelboim 1973; Hojman, Kuchar
    and Teitelboim 1976) are to be read before acceptance. Prior art, not premises. Read for this entity on 30 November 2026 through
    summarising fetches of the arXiv and publisher pages (abstracts; for the first also the body of the arXiv
    text, through such a fetch, not directly): S. Farkas and E. J. Martinec, arXiv:1002.4449 (reference
    FarkasMartinec2011; journal volume and article number from memory); R. M. Wald, Phys. Rev. D 33 (1986)
    (reference Wald1986; abstract only; last page from memory); S. Deser, arXiv:gr-qc/0411023 (reference
    Deser1970, stored; abstract only). Cited from memory and not read: P. A. M. Dirac (1962) and J. Schwinger
    (1962, 1963) for the equal-time relations of the stress densities as the condition for a relativistic
    theory; C. Teitelboim (1973) and S. A. Hojman, K. Kuchar and C. Teitelboim (1976), which carry the
    mechanism used here (the algebra of the constraints and the derivation of the gravitational
    super-Hamiltonian from it) and whose abstracts were searched for and not obtained, so they are to be read
    before acceptance; R. Arnowitt, S. Deser and
    C. W. Misner (1962) and B. S. De Witt (1967) for the canonical form of the constraints; D. G. Boulware
    and S. Deser (1967) for the terms that are numbers in the operator relations of the stress densities. No
    novelty is claimed for the mechanism, which is theirs; what is new to the store is the computation at
    this order in the series' variables with matter, the failure with matter alone, the relation between the
    bracket of the pair and the response of matter, the identification with the stored quadratic part, and
    the exact checks. Ledger: transport-absent.
---

## formal
Units $\hbar = c = 1$, $\Cl(1,3)$ with frame $e_{0}, e_{1}, e_{2}, e_{3}$, $Q(e_{0}) = 1$, $Q(e_{i}) = -1$, and the gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) at first and second order about the flat field; its field equation (clause (f)) is not assumed anywhere. Notation of Theorems \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}, \claimref{synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction} and \claimref{synthesis.second-order-stress-of-the-first-order-gravitational-field}: the first-order Einstein map $\mathcal{E}[h]$ of a field $h$ of symmetric maps, $\Pi[h] = \tfrac12(h - \id\,\tr h)$, the expansion $\mathcal{G}_{\varepsilon} = \varepsilon\,\mathcal{G}^{(1)}[H_{1}] + \varepsilon^{2}\,\mathcal{G}^{(2)}[H_{1}] + O(\varepsilon^{3})$ of the Einstein map of $\hb_{\varepsilon} = \id + \varepsilon H_{1}$, and $t = \mathcal{G}^{(2)}[H_{1}]/8\pi G$.

\emph{Setting.} Fix the frame's time direction $e_{0}$ and a plane $\Sigma$: $e_{0} \cdot x = \text{const}$, with $\partial_{i} = e_{i} \cdot \nabla$ and $\Delta = \sum_{i}\partial_{i}^{2}$. In the gauge $h(e_{0}) = 0$ of the stored lattice theorem the first-order field is a field $h$ of symmetric maps of the three space directions; its components in the frame are $h_{ij} = -e_{i} \cdot h(e_{j})$, so that $h(e_{j}) = \sum_{i}h_{ij}e_{i}$ and the derived metric on space directions is $-(\delta_{ij} + h_{ij})$ at first order. $\pi$ is a second field of symmetric maps of the space directions, with components $\pi_{ij}$; $\ip{h}{\pi} = \sum_{ij}h_{ij}\pi_{ij}$ is the stored pairing and $\tau = \tr h = \sum_{i}h_{ii}$. Repeated space indices are summed. Put
\[
R[h] = \partial_{i}\partial_{j}h_{ij} - \Delta\tau, \qquad (\mathsf{D}\pi)_{a} = 2\,\partial_{j}\pi_{aj}, \qquad \mathsf{K}(\pi) = \ip{\pi}{\pi} - \tfrac12(\tr\pi)^{2} .
\]
For a stress map $T$ (a field of symmetric maps of the vectors) the densities on $\Sigma$ are the energy density $\mathcal{E}_{T} = e_{0} \cdot T(e_{0})$, the momentum density $\mathcal{P}_{a} = e_{a} \cdot T(e_{0})$ and the stress $S_{ab} = e_{a} \cdot T(e_{b})$, with $\ip{h}{S} = \sum h_{ab}S_{ab}$. A density $X$ smeared with a test function $N$ of compact support on $\Sigma$ is $X[N] = \int_{\Sigma}N\,X$; for a test vector field $\xi = \xi^{a}e_{a}$ of space, $\mathcal{P}[\xi] = \int_{\Sigma}\xi^{a}\mathcal{P}_{a} = \int_{\Sigma}\xi \cdot T(e_{0})$ and $(\mathsf{D}\pi)[\xi] = \int_{\Sigma}\xi^{a}(\mathsf{D}\pi)_{a}$; for a field $\Theta^{ab}$, $S[\Theta] = \int_{\Sigma}\Theta^{ab}S_{ab}$. For two test vector fields $[\eta, \xi]^{a} = \eta^{b}\partial_{b}\xi^{a} - \xi^{b}\partial_{b}\eta^{a}$, and $N\partial M - M\partial N$ is the test vector field with components $N\partial_{a}M - M\partial_{a}N$.

\emph{Hypotheses.} (CAN) \emph{Canonical variables.} $h$ and $\pi$ on $\Sigma$ have the bracket $\{h_{ij}(x), \pi_{kl}(y)\} = \gamma\,\tfrac12(\delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk})\,\delta(x - y)$ with a constant $\gamma \neq 0$, and commute with the matter, which has a bracket of its own. This is the field of the stored lattice theorem in its variant with variables of its own, in the continuum; it is more than Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, which posits a pair on the two free directions only. (CON) \emph{The constraints at lowest order} are $C_{0} = R[h] - g\,\mathcal{E}_{T}$ and $C_{a} = (\mathsf{D}\pi)_{a} - g\,\mathcal{P}_{a}$ with a constant $g$; by (i) below, with $g = 16\pi G$ and $\pi = \Pi[\partial_{0}h]$ they are $-2$ times the four components along $e_{0}$ of the stored first-order equation $\mathcal{E}[h] + 8\pi G\,T = 0$. (DS) \emph{The equal-time relations of the matter:} under the matter's bracket
\[
\{\mathcal{E}_{T}[N], \mathcal{E}_{T}[M]\} = \mathcal{P}[N\partial M - M\partial N], \qquad \{\mathcal{E}_{T}[N], \mathcal{P}[\xi]\} = -\mathcal{E}_{T}[\xi^{a}\partial_{a}N] + S[N\partial_{a}\xi^{b}], \qquad \{\mathcal{P}[\eta], \mathcal{P}[\xi]\} = \mathcal{P}[[\eta, \xi]] .
\]
(LOC2) \emph{The terms admitted.} $C_{0} = R[h] + W - g\,(\mathcal{E}_{T} + c_{1}\ip{h}{S} + c_{2}\,\tau\,S_{kk} + c_{3}\,\tau\,\mathcal{E}_{T})$ and $C_{a} = (\mathsf{D}\pi)_{a} + V_{a} - g\,\beta\,(\mathcal{P}_{a} + d_{1}h_{ab}\mathcal{P}_{b} + d_{2}\,\tau\,\mathcal{P}_{a})$, where $W$ is any combination with constant coefficients of the nineteen densities quadratic in $(h, \pi)$ that are invariant under the rotations of space and have at most two derivatives, $\pi$ counted as one: $\pi_{ij}\pi_{ij}$, $(\tr\pi)^{2}$; $\pi_{ij}h_{ij}$, $\tr\pi\,\tau$; $\pi_{ij}\epsilon_{ikl}\partial_{k}h_{lj}$, $\partial_{k}\pi_{ij}\epsilon_{ikl}h_{lj}$; $h_{ij}h_{ij}$, $\tau^{2}$; $h_{ij}\epsilon_{ikl}\partial_{k}h_{lj}$; $\partial_{k}h_{ij}\partial_{k}h_{ij}$, $\partial_{k}h_{ij}\partial_{i}h_{kj}$, $\partial_{i}h_{ij}\partial_{k}h_{kj}$, $\partial_{i}h_{ij}\partial_{j}\tau$, $\partial_{k}\tau\partial_{k}\tau$; $h_{ij}\Delta h_{ij}$, $h_{ij}\partial_{i}\partial_{k}h_{kj}$, $h_{ij}\partial_{i}\partial_{j}\tau$, $\tau\,\partial_{i}\partial_{j}h_{ij}$, $\tau\Delta\tau$; and $V_{a}$ is any combination of the thirteen vector densities bilinear in $(h, \pi)$ with one derivative or none: $\pi_{jk}\partial_{a}h_{jk}$, $\pi_{jk}\partial_{j}h_{ka}$, $\pi_{aj}\partial_{k}h_{jk}$, $\pi_{aj}\partial_{j}\tau$, $\tr\pi\,\partial_{a}\tau$, $\tr\pi\,\partial_{j}h_{aj}$, the six with the derivative on $\pi$ instead, and $\epsilon_{ajk}\pi_{jl}h_{lk}$. (The lists are contractions written in the components of the frame; $\beta$ allows for the scale of $\pi$, which (CON) fixes at $\beta = 1$.) The ansatz admits no coupling of $\pi$ to the matter's densities and no coupling of the field to the matter with derivatives, of the field or of the densities; the matter's densities enter multiplied by $h$ only. (FC) \emph{Closure.} Through the first order at which the brackets are not numbers, that is, the part of each bracket linear in $(h, \pi)$ and in the matter's densities, each bracket of two smeared constraints is a sum of the lowest-order constraints of (CON) smeared with expressions bilinear in the two test functions and their derivatives, with constant coefficients, covariant under the rotations of space. By the count of derivatives of (LOC2) such an expression has at most one derivative, and the matter's relations remove four of the ten possible terms at once (proof), leaving
\[
\{C_{0}[N], C_{0}[M]\} = \alpha\,C[N\partial M - M\partial N], \qquad \{C_{0}[N], C[\xi]\} = C_{0}[a\,\xi^{b}\partial_{b}N + b\,N\partial_{b}\xi^{b}], \qquad \{C[\xi], C[\eta]\} = C[w],
\]
$w^{k} = c_{a}(\xi^{j}\partial_{j}\eta^{k} - \eta^{j}\partial_{j}\xi^{k}) + c_{b}(\xi^{j}\partial_{k}\eta^{j} - \eta^{j}\partial_{k}\xi^{j}) + c_{c}(\xi^{k}\partial_{j}\eta^{j} - \eta^{k}\partial_{j}\xi^{j})$, with constants $\alpha, a, b, c_{a}, c_{b}, c_{c}$ that are not prescribed. In all there are $44$ unknown constants: nineteen in $W$, thirteen in $V$, $c_{1}, c_{2}, c_{3}, d_{1}, d_{2}$, $\beta$ and these six.
\begin{enumerate}
\item[(i)] \emph{(The first-order constraints; proved from the stored theorems.)} For a field $h$ of symmetric maps with $h(e_{0}) = 0$, $R[h] = -2\,e_{0} \cdot \mathcal{E}[h](e_{0})$ and $(\mathsf{D}\,\Pi[\partial_{0}h])_{a} = -2\,e_{a} \cdot \mathcal{E}[h](e_{0})$: the position-space form of clause (1) of the stored lattice theorem, the four equations of clause (v) of the first-order theorem. Under (CAN), $\{R[N], (\mathsf{D}\pi)[\xi]\} = 0$, and $R$ with $R$ and $\mathsf{D}\pi$ with $\mathsf{D}\pi$ commute trivially: the field parts of the four first-order constraints commute, the continuum form of clause (2) of that theorem.
\item[(ii)] \emph{(The matter obeys (DS); proved for the scalar field and the Maxwell field.)} For the scalar field with the stress map $T(a) = (a \cdot \nabla\phi)\nabla\phi - a\,\mathcal{L}$ of Theorem \claimref{synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel}(v), $\mathcal{L} = \tfrac12 Q(\nabla\phi) - \tfrac12 m^{2}\phi^{2}$, and the bracket $\{\phi(x), \varpi(y)\} = \delta(x - y)$, $\varpi = \partial_{0}\phi$: $\mathcal{E}_{T} = \tfrac12\varpi^{2} + \tfrac12\partial_{k}\phi\,\partial_{k}\phi + \tfrac12 m^{2}\phi^{2}$, $\mathcal{P}_{a} = \varpi\,\partial_{a}\phi$, $S_{ab} = \partial_{a}\phi\,\partial_{b}\phi + \delta_{ab}\mathcal{L}$, and the three relations of (DS) hold identically. For the Maxwell field with the stored stress map $T(a) = -\tfrac12 FaF$ (Fact \claimref{synthesis.imported-maxwell-stress-spacetime-algebra}, imported), $F = E_{a}\sigma_{a} + I_{4}B_{a}\sigma_{a}$ with $\sigma_{a} = e_{a}e_{0}$, and the bracket $\{E_{a}(x), B_{b}(y)\} = -\epsilon_{abc}\,\partial_{c}\delta(x - y)$, under which $\mathcal{E}_{T}[1]$ generates the Maxwell equations without source: $\mathcal{E}_{T} = \tfrac12(E_{a}E_{a} + B_{a}B_{a})$, $\mathcal{P}_{a} = -\epsilon_{abc}E_{b}B_{c}$, $S_{ab} = -E_{a}E_{b} - B_{a}B_{b} + \delta_{ab}\mathcal{E}_{T}$; the first relation of (DS) holds identically, and the second and third hold on the fields with $\partial_{a}E_{a} = \partial_{a}B_{a} = 0$ (off that surface they fail by terms that carry the two divergences). The relations are those of the classical brackets.
\item[(iii)] \emph{(With matter alone closure fails; proved.)} If nothing is added to (CON) ($W = 0$, $V = 0$, no coupling of $h$ to the matter), then by (i) and (DS)
\[
\{C_{0}[N], C_{0}[M]\} = g^{2}\,\mathcal{P}[N\partial M - M\partial N], \quad \{C_{0}[N], C[\xi]\} = g^{2}\bigl(-\mathcal{E}_{T}[\xi^{a}\partial_{a}N] + S[N\partial_{a}\xi^{b}]\bigr), \quad \{C[\eta], C[\xi]\} = g^{2}\,\mathcal{P}[[\eta, \xi]] ,
\]
and no choice of the constants of (FC) makes these combinations of the constraints: the linear conditions force $\alpha = \beta = 0$, against $\alpha\beta = -g$. On the surface $C_{0} = C_{a} = 0$ the first bracket is $g\,(\mathsf{D}\pi)[N\partial M - M\partial N]$, which vanishes for all $N, M$ only where $\partial_{j}\pi_{aj} = 0$, that is, where the matter's momentum density vanishes. The same holds if terms quadratic in the field are admitted but no coupling of $h$ to the matter. For matter at rest with no stress the three right sides vanish and nothing is asked, which is the case of the stored lattice theorem.
\item[(iv)] \emph{(What closure allows; proved, the ranks computed exactly.)} Under (CAN), (CON), (DS) and (LOC2), the conditions (FC) are $\alpha\beta = -g$ together with a homogeneous linear system in the $44$ constants, of rank $35$. Its nine-dimensional solution space is spanned by: (a) four changes of variable $h \mapsto h + q(h)$, with $\pi$ moved so that the bracket is kept, $q = hh,\ \tau h,\ \id\ip{h}{h},\ \id\,\tau^{2}$; (b) three rescalings of the constraints, $C_{0} \mapsto (1 + \mu\tau)C_{0}$, $C_{a} \mapsto (1 + \mu\tau)C_{a}$, $C_{a} \mapsto C_{a} + \mu\,h_{ab}C_{b}$; (c) the \emph{kinetic direction} $W = \mathsf{K}(\pi)$ with $\alpha = \gamma$; (d) the \emph{response direction} of (v), proportional to $\beta$. In every solution the terms without derivatives ($h_{ij}h_{ij}$, $\tau^{2}$, $\pi_{ij}h_{ij}$, $\tr\pi\,\tau$), the four terms odd under reflection and the coupling $c_{2}$ of $\tau$ to the trace of the stress vanish.
\item[(v)] \emph{(Normal form and one constant; proved, with the linear algebra computed exactly.)} With the redefinitions (a), (b) removed and $\beta = 1$ as (CON) has it, the solution is unique: with $s = g/\gamma$,
\[
C_{0} = R[h] + s\bigl(-\mathsf{K}(\pi) + U(h)\bigr) - g\bigl(\mathcal{E}_{T} - \tfrac{s}{2}\ip{h}{S}\bigr), \qquad C_{a} = (\mathsf{D}\pi)_{a} + s\,V^{\circ}_{a} - g\,\mathcal{P}_{a},
\]
\[
V^{\circ}_{a} = 2h_{aj}\partial_{k}\pi_{jk} + 2\pi_{jk}\partial_{j}h_{ka} - \pi_{jk}\partial_{a}h_{jk},
\]
\[
U(h) = \tfrac34\partial_{k}h_{ij}\partial_{k}h_{ij} - \tfrac12\partial_{k}h_{ij}\partial_{i}h_{kj} - \partial_{i}h_{ij}\partial_{k}h_{kj} + \partial_{i}h_{ij}\partial_{j}\tau - \tfrac14\partial_{k}\tau\partial_{k}\tau + h_{ij}\Delta h_{ij} - 2h_{ij}\partial_{i}\partial_{k}h_{kj} + h_{ij}\partial_{i}\partial_{j}\tau + \tfrac12\tau\,\partial_{i}\partial_{j}h_{ij} - \tfrac12\tau\Delta\tau ,
\]
and the densities $\mathcal{C}_{\mu} = -C_{\mu}/g$ obey, through this order, the matter's relations without the stress term: $\{\mathcal{C}_{0}[N], \mathcal{C}_{0}[M]\} = \mathcal{C}[N\partial M - M\partial N]$, $\{\mathcal{C}_{0}[N], \mathcal{C}[\xi]\} = -\mathcal{C}_{0}[\xi^{a}\partial_{a}N]$, $\{\mathcal{C}[\eta], \mathcal{C}[\xi]\} = \mathcal{C}[[\eta, \xi]]$. So: the matter's energy density must respond to the field through its whole space stress, $\mathcal{E}_{T} \mapsto \mathcal{E}_{T} - \tfrac{s}{2}\ip{h}{S}$, and not through its trace; the term quadratic in $\pi$ has the form $\mathsf{K}$ and no other; and its coefficient, the potential's, that of $V^{\circ}$ and the response are one and the same number $s$. No other multiple of $\mathsf{K}$, of the response or of $U$ closes. The family in $s$ is one theory: in the variables $\tilde h = s\,h$, $\tilde\pi = s\,\pi$ it is the case $s = 1$ with $g$ and $\gamma$ both replaced by $s\,g$. Hence, if $h$ is normalised as the first-order part of the derived metric in the sense that the matter responds to it as in the stored clause (v) of the Weyl-flat theorem (first-order response $-\tfrac12\ip{h}{T}$, which on space directions is the term $-\tfrac12\ip{h}{S}$ here), then $s = 1$ and
\[
\gamma = g = 16\pi G :
\]
the bracket of the field's own pair is fixed by the constant with which the matter enters the constraints, the value of the stored symplectic current $\omega/16\pi G$ (clause (vi) of Theorem \claimref{synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators}), obtained there from a functional and here from closure. With unit lapse the forced terms generate the stored first-order equations: $\partial_{0}h = \{h, -C_{0}[1]/g\} = 2(\pi - \tfrac12\id\,\tr\pi)$ and $\delta\!\int U/\delta h = -G[h]$ with $G$ the map of the stored lattice theorem in the continuum.
\item[(vi)] \emph{(Two kinds of matter; proved.)} Let a second kind of matter, with densities obeying (DS) and commuting with the first, enter as $C_{0} \ni -g\,(c\,\mathcal{E}' + r\,\ip{h}{S'})$ and $C_{a} \ni -g\,c'\,\mathcal{P}'_{a}$. Closure holds exactly when $c^{2} = c'$, $c'^{2} = c'$, $c\,c' = c$ and $r = -\tfrac{s}{2}c\,c'$: $c = c' = 1$ with the response of (v); or the kind does not enter; or $c = -1$, $c' = 1$, $r = \tfrac{s}{2}$, which is a kind of negative energy density: the triple $(-\mathcal{E}', \mathcal{P}', -S')$ obeys (DS) as well, and it is that triple entering with weight one. So every kind of matter enters with the same weight or not at all, the weight being counted on a triple that obeys (DS); unequal couplings do not close.
\item[(vii)] \emph{(The forced terms are the time components of the Einstein map; proved by an exact finite computation, given covariance under the rotations and reflections of space.)} Let $H_{1}$ be a field of symmetric maps with $H_{1}(e_{0}) = 0$, depending on all four labels, and $\hb_{\varepsilon} = \id + \varepsilon H_{1}$ with $\Omega_{\varepsilon}$ from the torsion equation; then $\hb_{\varepsilon}(e_{0}) = e_{0}$. Let $\delta_{ij} + h_{ij}$ be the components of the positive form $-\hb_{\varepsilon}^{-1}(e_{i}) \cdot \hb_{\varepsilon}^{-1}(e_{j})$ (the derived metric on space directions with the sign changed), $\mathsf{d}$ the determinant of $\hb_{\varepsilon}^{-1}$ on the space directions, $K_{ij} = \tfrac12\partial_{0}h_{ij}$, and $\pi = \mathsf{d}\,(\tilde K - \tilde\gamma\,\tr(\tilde\gamma K))$ with $\tilde\gamma$ the inverse of $\delta + h$ and $\tilde K = \tilde\gamma K\tilde\gamma$. Then $h = -2\varepsilon H_{1} + 3\varepsilon^{2}H_{1}H_{1} + O(\varepsilon^{3})$, $\mathsf{d} = 1 - \varepsilon\,\tr H_{1} + O(\varepsilon^{2})$, and, with the terms of (v) at $s = 1$,
\[
R[h] - \mathsf{K}(\pi) + U(h) = -2\,\mathsf{d}\;e_{0} \cdot \mathcal{G}_{\varepsilon}(e_{0}) + O(\varepsilon^{3}), \qquad (\mathsf{D}\pi)_{a} + V^{\circ}_{a} = -2\,\mathsf{d}\;\hb_{\varepsilon}^{-1}(e_{a}) \cdot \mathcal{G}_{\varepsilon}(e_{0}) + O(\varepsilon^{3}) .
\]
In particular on a first-order solution, $\mathcal{G}^{(1)}[H_{1}] = 0$, with $h_{1} = -2H_{1}$ and $\pi_{1} = \Pi[\partial_{0}h_{1}]$,
\[
-\mathsf{K}(\pi_{1}) + U(h_{1}) + R[3H_{1}H_{1}] = -16\pi G\;e_{0} \cdot t(e_{0}), \qquad \text{and the second-order part of } (\mathsf{D}\pi)_{a} + V^{\circ}_{a} \text{ is } -16\pi G\;e_{a} \cdot t(e_{0}) :
\]
the terms that closure forces are the time components of the stored $t$, in the parametrisation in which the derived metric is the variable (the term $R[3H_{1}H_{1}]$ is the first-order map of a quadratic field, the freedom of clause (iv) of the stored second-order theorem). With the matter of (v) at $s = 1$, the equations $C_{0} = 0$, $C_{a} = 0$ are, through second order, the four components along $e_{0}$ of $\mathcal{G} = -8\pi G\,T$, provided the matter's parts are its densities in the field: $\mathsf{d}\;e_{0} \cdot T(e_{0}) = \mathcal{E}_{T} - \tfrac12\ip{h}{S}$ at first order and $\mathsf{d}\;\hb^{-1}(e_{a}) \cdot T(e_{0}) = \mathcal{P}_{a}$ in the matter's canonical variables. Both are proved for the minimally coupled scalar field; for other matter, the Maxwell field included, they are argued from the stored response (clause (v) of the Weyl-flat theorem) and not shown here.
\item[(viii)] \emph{(What closure at this order leaves free; (a) to (c) proved, (d) and (e) argued, (f) computed.)} (a) One constant: $g$, that is $G$; closure is homogeneous in it. (b) The seven redefinitions of (iv). (c) Outside (LOC2): every quadratic density built from the first-order Ricci map of the space metric $\delta + h$ and from the symmetrised curl of $\pi - \tfrac12\id\,\tr\pi$ is unchanged by the flows of all four first-order constraints, so it can be added to $W$ with any coefficient without changing any bracket at this order: closure at this order does not bound the number of derivatives. (d) The cosmological term is excluded by (CON), which takes the flat field as the solution without matter, not by closure. (e) Nothing is said of the cubic terms of the constraints. (f) \emph{Without matter the normal form is not selected.} With no matter the closure conditions have rank $29$ in the $38$ remaining constants, and the kinetic direction and the potential with its transport terms close independently: $C_{0} = R[h] - \lambda\,\mathsf{K}(\pi) + \mu\,U(h)$, $C_{a} = (\mathsf{D}\pi)_{a} + \mu\,V^{\circ}_{a}$ closes for all $\lambda, \mu$ at this order, the kinetic term alone included. The single number $s$ of (v) comes only from matter that carries momentum and stress, through $\alpha\beta = -g$ and $a = g\beta$.
\item[(ix)] \emph{(On a null plane; proved, with an instance computed.)} With the stored form $\varpi$ and null energy density $u = \ip{\sigma}{\sigma}/8\pi G$ of the two components on a null plane (clause (vi) of the stored null-plane theorem), and $u[f] = \int_{N}f\,u\,d\lambda\,d^{2}y$ for a function $f$ on the plane with compact support along the generators: $u[f]$ generates $h^{TT} \mapsto f\,\partial_{n}h^{TT}$ and
\[
\{u[f], u[g]\} = u[f\,\partial_{n}g - g\,\partial_{n}f] ,
\]
while a density $\mu\,u$ obeys this relation only for $\mu = 1$. A scalar field's null energy density $n \cdot T(n) = (\partial_{n}\phi)^{2}$ obeys the same relation under the flux of its own symplectic current through the plane. So the combination $u + n \cdot T(n)$, which, given the field equation along the generators, stands in the stored focusing equation as $-8\pi G\,(u + n \cdot T(n))$, obeys it, and with any other constant in front of $\ip{\sigma}{\sigma}$ it does not: on a null plane the term that focuses is the generator of the reparametrisations of the generators, exactly for the stored constant of the form. This is a normalisation identity and not independent evidence for the constant: the density whose bracket closes with unit coefficient is the generator of translations along the generators for the stored form, and the constant of that form was fixed there by hypothesis (N). Computed on the closed generator of clause (vii) of that theorem with its bracket of the modes, for one component and trigonometric data.
\end{enumerate}
\emph{Prior art.} That the equal-time relations of the energy and momentum densities are the condition for a field theory to be relativistic is due to P. A. M. Dirac and J. Schwinger (1962, 1963); that the constraints of the gravitational field obey relations of this form, and that those relations with a canonical pair of the space metric and its momentum determine the gravitational part, is due to C. Teitelboim (1973) and S. A. Hojman, K. Kuchar and C. Teitelboim (1976). These two carry the mechanism used here. \cite{FarkasMartinec2011} obtain the same without assuming the form of the algebra, for a generator quadratic and ultralocal in the momentum with an arbitrary potential, and to every order: the closing algebras are Einstein's and the ultralocal one. \cite{Wald1986} finds, for a field of spin two with equations from an action, that consistency allows the unchanged first-order gauge invariance or general covariance, and that coupling to the stress of matter excludes the first in the cases treated; \cite{Deser1970} derives the self-coupling from the first-order theory and its conserved currents. What is done here is the first nontrivial order only, in the series' variables, with the matter's relations proved for the stored stress maps, the constants left free and determined, and the identification with the stored quadratic part.

\emph{Reading (argued).} \emph{What is derived and what is assumed.} Given canonical variables for the whole first-order field (CAN), the four first-order constraints with the matter's energy and momentum densities as their sources (CON), and at most two derivatives (LOC2), the requirement that the constraints stay constraints under one another's flows cannot be met by matter that carries momentum unless the constraints gain terms quadratic in the field and a coupling of the field to the matter's stress; and those terms are then the time components of Einstein's equation at second order, with one constant. The matter's own structure enters only through (DS), which is proved for the stored scalar and Maxwell stress maps. Nothing of clause (f) of the Definition is used, and the matter's conservation law in the field, hypothesis (M2) of the stored second-order theorem, is not assumed: the matter's response to the field comes out. \emph{What a bracket is not needed for.} If (CON) is asked in every frame, the first-order equation $\mathcal{E}[h] + 8\pi G\,T = 0$ follows in all its components with no bracket, since a symmetric map $X$ with $u \cdot X(u) = 0$ for every unit timelike $u$ vanishes; so the statement that the space part of the stress is a source of the first-order field is contained in (CON) with covariance. What the brackets add is the second order: the response of the matter (that what the field acts on acts back with the same number), the form and coefficient of the field's own quadratic terms, the exclusion of unequal couplings, and the structure constants, which are not put in but come out equal to those of the matter's relations. By the same remark, if clause (vii) holds in every frame the full second-order equation $\mathcal{G}^{(1)}[H_{2}] = -8\pi G\,(T_{2} + t)$ follows; that step needs the hypotheses in every frame and is not carried out. \emph{The stored conditions (C) and (Q).} Condition (C) of Theorem \claimref{synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins} is not derived as stated; at the order reached it is replaced by (CON), (DS) and closure. Condition (Q) is not derived: its bound on derivatives is assumed here as (LOC2), and (viii)(c) shows that closure at this order cannot supply it. Within (LOC2) the linearity in the curvature that (Q) assumes is not needed at this order. The count of hypotheses does not fall. \emph{Premise (TT).} The pair that the premise posits is the part of $(h, \pi)$ on the two free directions; (v) gives its bracket the value $16\pi G$ once $h$ is the field the matter responds to, which is the normalisation that limit (f) of the premise leaves open and that the stored null-plane theorem computes from a functional. The premise's limit (d), that beyond first order the constraints do not commute, is made exact: the normal form closes with matter or without, but without matter closure at this order does not select it: $C_{0} = R - \lambda\mathsf{K} + \mu U$ closes for all $\lambda$, $\mu$ (computed, (viii)(f)), and the single constant comes from matter that carries momentum and stress, through $\alpha\beta = -g$ and $a = g\beta$. \emph{Circularity.} The gauge structure of the Definition enters through (CON) at first order only; the relations among the constraints at the next order are not assumed, and without matter the unchanged commuting relations are not excluded by anything here. It is the matter's relations that force the others. \emph{Beside the result on the source of the field.} The result filed with this one, ``The source of the gravitational field: what the helicity-two mode fixes, and four models'', shows by exact models that the clause that the whole stress is the source, and the condition that the equation is affine in the curvature, do not follow from covariance, conservation and Premise (TT). The two results agree, hypothesis by hypothesis. (CON) supplies the first-order source clause that the other shows independent: its model with a scalar admixture has other time components of the source, and (CON) in every frame is that clause at first order; it is assumed here, not derived. (CAN) with closure of constraints that contain the matter's energy plays the part of that result's hypothesis of one generator, and derives the response which that result assumes. Its model with unequal couplings is excluded here by (vi); the solution $c = -1$ of (vi) is not that model at $c = -1$. (CON), whose first-order constraints are the stored ones, excludes its model with a massive mode, and (LOC2) its self-source with higher derivatives; (viii)(c) is the same freedom seen from this side. Neither result derives the source clause or the bound on derivatives. \emph{Limits.} The first order at which the brackets are not numbers, and no further. Classical brackets: under the rule that replaces the bracket by a commutator with the unit $I_{4}$ (the hypothesis of clause (vii) of the stored null-plane theorem) a bracket of a linear with a quadratic expression has no ordering term, but the matter's operator relations carry terms that are numbers (Fact \claimref{synthesis.imported-schwinger-term-and-mattis-lieb-density-algebra} for the currents; for the stress densities from memory), and these are not treated. Matter without spin, as in the stored theorems; the Maxwell relations hold on the fields without charge. Test functions of compact support, so no statement about the fluxes at infinity. Beyond one flat chart: the closed generator of the computed instance of (ix).

## technical
The store holds the first-order gravitational field in the gauge of a frame as a symmetric map of the three space directions with a momentum, four constraints and six equations of second order, and it holds this only for matter at rest, where the constraints commute. This result couples matter that moves.

The matter enters through three densities on a plane of constant time: energy, momentum and stress. For local relativistic matter these obey three equal-time relations: two energy densities bracket to the momentum density, energy with momentum to the energy density and the stress, two momentum densities to the momentum density. They are proved here for the scalar field and, on fields without divergence, for the Maxwell field in the stored form of its stress map; the Dirac field is not treated, the store holding no stress map for it in this form. The brackets are classical.

Put the matter's energy and momentum densities into the four first-order constraints, as the stored first-order equation does. The field parts of the constraints commute, the matter parts do not, so the brackets of the constraints are the matter's momentum density and stress. These are not combinations of the constraints. So with matter alone the constraints are not preserved by one another's flows, unless the matter has no momentum and no stress.

Now admit every term quadratic in the field with at most two derivatives, and the algebraic couplings of $h$ (none of $\pi$) to the matter's densities listed in (LOC2): 44 constants in all, the constants of the algebra among them. The closure conditions are a linear system, solved exactly. Up to seven redefinitions the solution is unique. It consists of the term quadratic in the momentum in the one admissible form, a potential of ten terms, the terms that make the momentum constraints displace the field, and a coupling of the field to the matter's whole stress. One number multiplies all of them, and it is the ratio of the matter's coupling constant to the bracket of the field's own variables. If the field is the one the matter responds to in the stored way, that bracket is $16\pi G$.

The forced terms are then compared with the stored Einstein map, computed from the gauge fields through second order: they are its components along the time direction, exactly. On first-order solutions they are the time components of the stored second-order stress of the field.

What closure does not do is also exact. Squares of the first-order curvature can be added without changing any bracket at this order, so closure does not bound the number of derivatives. The constant itself is free. The cubic terms are not reached. A second kind of matter must enter with the same weight or not at all (the remaining solution is matter of negative energy density entering with weight one). Without matter the kinetic term and the potential close independently, so the one constant is forced only by matter that carries momentum and stress.

On a null plane the corresponding statement is that the null energy density of the shear obeys the relation of a generator of reparametrisations along the generators only for the stored constant of the symplectic form.

Ledger: transport-absent. This is the canonical form of the self-coupling argument for the gravitational field at its first order, stated in the series' variables with exact checks.

## lay
Einstein's theory can be written as a set of conditions that must hold at each moment, called constraints, together with rules for how things change in time. In the simplest approximation of weak gravity there are four such conditions. They tie the gravitational field to the energy and the momentum of matter.

A set of conditions is only usable if it is consistent with itself: imposing one must not undo another. For weak gravity without moving matter the four conditions are consistent. This result asks what happens when the matter moves.

The answer has three parts. First, with moving matter the four conditions of the simplest approximation contradict one another. The contradiction is exactly the momentum and the internal stress of the matter.

Second, given moving matter and at most two derivatives, the contradiction can be repaired, and essentially in one way. The conditions must gain extra terms: the energy and momentum of the gravitational field itself, and a term by which gravity acts back on the matter through its stress. The strength of each extra term is fixed by the strength with which matter produces gravity. The repaired conditions are four of the ten equations of Einstein's theory at the next level of approximation. Two different kinds of matter must also produce gravity with the same strength, or not at all. Without matter the conditions are consistent for a whole family of extra terms; it is the moving matter that singles one out.

The calculation rests on stated assumptions: that the whole weak field, not only its two wave components, has variables of its own of the kind used in mechanics; that the four conditions of the simplest approximation hold with the matter's energy and momentum in them; and that the matter is of the ordinary relativistic kind, which is proved here for a scalar field and for light, and not examined for particles with spin. The calculation is classical: the quantum form of the matter's relations, which carries extra constant terms, is not treated.

Third, the repair is unique only if one assumes that the equations contain no more than two derivatives. Without that assumption other terms could be added at this level. So consistency alone does not give Einstein's theory here; with that assumption and those above it gives four of Einstein's equations, and only at this level of approximation.

The mechanism was found in the 1960s and 1970s by Dirac, Schwinger, Teitelboim, Hojman and Kuchar. What is new here is the calculation in this series' terms, done exactly, and its link to the earlier results of the series.

## one-liner
Given canonical variables $(h, \pi)$ for the first-order field in the gauge of a frame, the four first-order constraints with the matter's energy and momentum densities as sources, the matter's equal-time relations (proved for the scalar stress map and, on fields without divergence, for the Maxwell one; the Dirac field is not treated) and terms with at most two derivatives, all classical brackets, first nontrivial order only: the constraints do not close with matter alone unless its momentum density and stress vanish; closure at the first order at which the brackets are not numbers is a linear system of rank $35$ in $44$ constants whose solution, up to seven redefinitions, is unique, $C_{0} = R[h] + s(-\ip{\pi}{\pi} + \tfrac12(\tr\pi)^{2} + U(h)) - g(\mathcal{E}_{T} - \tfrac{s}{2}\ip{h}{S})$ with $s = g/\gamma$, so the matter responds through its whole stress, unequal couplings fail (without matter the kinetic term and the potential close independently, and nothing ties them), and the bracket of the pair is $\gamma = 16\pi G$ when $h$ is the field the matter responds to; the forced terms are $-2\,\mathsf{d}\,e_{0} \cdot \mathcal{G}(e_{0})$ and $-2\,\mathsf{d}\,\hb^{-1}(e_{a}) \cdot \mathcal{G}(e_{0})$ of the stored Einstein map through second order (the time components of the stored $t$ on solutions); squares of the first-order curvature drop out of every bracket at this order, so closure there does not bound the derivatives, and the cubic terms are not reached.
