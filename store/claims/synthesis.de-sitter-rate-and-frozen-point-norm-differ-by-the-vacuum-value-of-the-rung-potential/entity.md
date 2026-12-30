---
id: synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential
kind: claim
version: 3
title: 'De Sitter rate and frozen-point norm differ by the vacuum value of the rung potential'
status: proved
region: synthesis
subject: dark-energy
tags: [the-number-n, undetermined-input, cosmological-constant, finite-models]
proposed_by:
  kind: ai
  session: 2026-11-30-three-biggest
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question whether a stored relation fixes the number N or ties it to another registered number, the instruction to attack the premise and to file a refutation or a null result as it falls)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-three-biggest
- name: Claude Fable 5.2
  role: 'note at the maintainers decisions D1 and D2'
  version: 2
  source: 'maintainer pass 2026-12-28 (assumption audit)'
- name: Leon Butler
  role: 'direction and decision: the conformal point is the stored reading of the rung doublets'' curvature couplings (30 December 2026)'
  version: 3
- name: Claude Fable 5.2
  role: 'drafting of version 3: hypothesis (Min) is no longer the stored reading of the curvature coupling; a dated note says what stands and what is not computed'
  version: 3
  source: 'maintainer pass of 2026-12-30 (run 2026-12-30-decidable)'
amendments:
- version: 3
  kind: restatement
  defect: 'the statement introduced its two hypotheses as each the content of stored statements and called (Min), no term in the field strength, the stored tree-level reading of the rung field''s curvature coupling; by Leon Butler''s decision of 30 December 2026 the stored reading is the conformal point, so (Min) is a named hypothesis that departs from the stored reading and clauses (i) and (vi) are no longer statements at the stored reading'
- version: 2
  kind: restatement
  defect: 'clause (ii) described Premise (N) as it stood before decisions D1 and D2, which have now been made'
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.rung-field-on-the-lift-locus@5
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.d-term-level-free-at-fixed-n@2
  - synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations@1
  - synthesis.imported-einstein-cartan-matter-coupling@1
  - dark-energy.vacuum-region-registration-condition@8
  - synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point@5
  - synthesis.de-sitter-entropy-pi-n-squared@6
  - synthesis.promoted-norm-weyl-clock-flat-weight@7
  - synthesis.promoted-norm-one-global-pair@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_frozen_point_lift_is_null_and_the_family_invariants_come_from_the_product
- kind: check
  ref: check.py::check_vacuum_value_of_the_stored_potential_is_positive_and_is_a_closed_form_in_the_tree_masses
- kind: check
  ref: check.py::check_de_sitter_field_of_the_shifted_rate_solves_the_frame_equation_with_the_vacuum_stress
- kind: check
  ref: check.py::check_two_numbers_in_the_stored_models_and_the_supremum_at_one_action
- kind: check
  ref: check.py::check_record_bound_for_a_nonnegative_added_invariant_and_a_positive_norm
- kind: check
  ref: check.py::check_free_constant_makes_the_two_numbers_independent_and_equal_rates_hold_at_one_norm
- kind: check
  ref: check.py::check_instanton_action_and_clock_density_with_a_vacuum_value
lineage:
  motivated_by:
  - synthesis.number-n-registered-free-input
  - synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations
  - synthesis.einstein-route-makes-n-initial-data
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Version 2 -> 3, at Leon Butler''s decision of 30 December 2026: the stored reading of the rung doublets'' curvature couplings is the conformal point (the four-couplings result, version 2), not the tree-level value 0. Hypothesis (Min) is unchanged as a hypothesis; the sentences that called it the stored reading and both hypotheses the content of stored statements are restated, and a dated note at the end of the formal level says what stands (every clause, as proved given (F) and (Min)), what the adopted reading adds (a term in the field strength with F = v^2/6 at the vacuum, which rescales the gravitational coefficient by a relative amount of order 1e-33 at the record''s sizes and moves the vacuum by a relative order H^2/m_h^2; argued, not computed) and that no stated number moves at the precision given. Proof and checks unchanged. The sentence of the note below that calls (Min) the stored tree-level reading describes the store before 30 December 2026.'
  maintainer_pass:
    by: maintainer-2026-12-29
    date: '2026-12-29'
    note: 'The formal level restated: Leon''s decision of 29 December 2026: decisions D1 and D2 recorded on the result that posed them. Version 1 -> 2.'
  open_problem: op.the-number-n
  note: >-
    Filed against op.the-number-n, from an attempt to refute Premise (N)
    (synthesis.number-n-registered-free-input) by finding a stored relation that the change of Lambda at fixed G
    does not respect. No stored statement writes the relation of clause (ii); two stored statements imply it
    together: the frame equation with matter (the imported Fact, clause (a)) and the value of the stored D-term
    part of the rung potential at the stored vacuum, which is positive, the full value depending on the free
    added invariant W. The two named hypotheses (F) and (Min) are the content of stored statements, pinned as
    premises: the imported Fact with the stored sign of the cosmological term's stress, and the stored
    tree-level reading of the rung field's curvature coupling. Kill conditions registered before computing: (K-V1) the
    route ends if the stored potential vanishes at its vacuum for every level, or a stored statement fixes its
    constant term, or a stored statement removes the pure-trace part of the matter's stress from the frame
    equation or defines the frozen point's norm as the whole constant of the field equation with matter present;
    (K-V2) the route gives a restatement and not a bound if nothing stored restricts the constant of the added
    invariant or the sign of the norm. K-V1 did not fire: the potential at the vacuum is positive for the pure
    D-term and for the stored branch W = kappa N^2, no stored text was found that fixes the constant of W (a
    search of the rung-field entities and their proofs for a constant term, a vacuum value and a normalisation
    of the potential, not an audit), and the stored notes identify H with the rate H_0 sqrt(Omega_Lambda) of
    the record while the stored locus uses the norm. K-V2 fired: the added invariant W is a stored free
    function, its constant is unrestricted, and with it the number of the record is free at every fixed level;
    so the premise's freedom stands, for the number N_dS, and what this result changes is which number is
    registered and how many continuous inputs there are. What the result does NOT show: it does not derive N or
    bound it without a sign condition on W; it is at tree level, for constant fields, with no loop
    contribution to the vacuum value (the stored zero-point sums of
    synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations are not used);
    it does not treat the rung field off its vacuum, a curvature coupling of the rung field, the other scalars
    of the chain, or the epochs before the rung field settled; clause (vi) leaves out the matter term that the
    constrained rung field adds to the multiplier equation (its size is given in the proof); the search behind
    "no stored text fixes the constant" is a search. Near entries, none a duplicate:
    synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations moves the norm at fixed level and
    reads N as M_P over the square root of the norm throughout, which is N_I here;
    synthesis.constant-d-term-level-fixes-weak-scale-against-planck-under-promotion records that the boundary
    form of the potential contains no H and does not evaluate it; dark-energy.vacuum-region-registration-condition
    writes the cosmological term as a stress and treats no matter potential;
    synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall adds the anomalous stress with the
    cosmological constant neglected. Decisions for the maintainer: (1) which number Premise (N) registers: the
    number of the record is N_dS, the number defined in the premise from Q(I) is N_I, and they agree only if
    the vacuum value is zero; (2) whether the constant of the rung potential (equivalently the vacuum value in
    Planck units) is registered as a third continuous input, or the reading "dark energy is the norm of the
    frozen point" is kept as an exact statement, in which case V* = 0 is a condition on the constants of the
    action that under the promotion holds at isolated norms only when the vacuum value depends on the norm
    (clause (v)(b)); (3) the sentences "H is the de
    Sitter rate of Lambda, H^2 = Lambda/3, that is H_0 sqrt(Omega_Lambda)" in the notes of the rung-field
    results and "in the series' terms N^2 = M_P^2/Q(I_Lambda)" in the horizon results hold as written only at
    V* = 0 and would need a qualifier; (4) the stored statements "the conjugate time stands still on the de
    Sitter field" and "the round four-sphere has weight one at every Lambda" are statements about the
    gravitational functional alone and would need the same qualifier (clause (vi)); (5) whether the open
    problem takes an attack item for the vacuum value (a stored structure that fixes the constant of the
    potential would tie N_dS to the level through clause (ii), and that is a route to the premise's
    refutation that the record did not hold). Prior art, not a premise: that the value of a scalar potential
    at its minimum acts as a cosmological term is the tree-level form of the cosmological-constant problem
    (S. Weinberg, "The cosmological constant problem", Rev. Mod. Phys. 61 (1989) 1, cited from memory and not
    read for this entry); no novelty is claimed for it. What is new to the store is the statement in the
    series' variables, the closed form of the vacuum value in the stored tree masses, the two numbers and the
    stored statements each belongs to, the exact models, and clauses (v) and (vi). Ledger: transport-absent
    in mechanism; the lift locus, which puts the norm into the matter sector and so makes the two numbers
    separately defined, is the series' own.
---

## formal
\emph{Setting.} Units $\hbar = c = 1$, $G = M_{P}^{-2}$, $\bar{M}_{P}^{-2} = 8\pi G$. Let $I$ be the frozen point, $Q(I) = \Lambda/3 > 0$, and write $H_{I}^{2} := Q(I)$ for its norm. Take the rung field of Theorem \claimref{synthesis.rung-field-on-the-lift-locus} on the null-lift locus $L = \{Q(c) = -H_{I}^{2}\}$, the rung components $c$ for which $I + c$ is null, with the potential $V = V_{D} + W(\mathsf{N})$ of Theorem \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus}(4): $V_{D}$ the D-term potential with nonzero couplings $g, g'$ and level $\xi \neq 0$, and $W$ a real continuously differentiable function of the Hermitian norm $\mathsf{N}$ (the stored added invariant, on which that theorem puts no further condition). Let $c^{*}$ be a vacuum on the lift family in the sense of that clause, with $m^{*} = m(c^{*})$, $\mathsf{N}^{*} = \sqrt{m^{*2} + H_{I}^{4}}$, tree masses $M_{W}^{2} = \tfrac12 g^{2}\mathsf{N}^{*}$, $M_{Z}^{2} = \tfrac12(g^{2} + g'^{2})\mathsf{N}^{*}$, $m_{\pm}^{2} = M_{W}^{2} + 2W'(\mathsf{N}^{*})$ and $v^{2} = 2\mathsf{N}^{*}$. Gravity is a gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}). Two named hypotheses. (F) is the content of stored statements pinned as premises of this result; (Min) is the form of the stored actions and was the stored reading of the curvature coupling until 30 December 2026 (note at the end):
\begin{itemize}
\item[(F)] \emph{(The frame equation with matter.)} The frame equation is that of Fact \claimref{synthesis.imported-einstein-cartan-matter-coupling}(a), (c): $\mathcal{G}(a) + \Lambda a + 8\pi G\,T(a) = 0$, with $\Lambda = 3Q(I)$ the constant of the frozen-point functional and $T$ the energy-momentum map of the matter functional, in the normalisation in which the cosmological term is the stress $T^{\Lambda}(a) = (\Lambda/8\pi G)\,a$ of Proposition \claimref{dark-energy.vacuum-region-registration-condition}(i); in it the functional $-\rho_{0}\int\det(\hb)^{-1}d^{4}x$ of a constant $\rho_{0}$ has $T(a) = \rho_{0}\,a$.
\item[(Min)] \emph{(Minimal coupling of the rung field.)} The rung field's functional is $\int\bigl[\operatorname{Re}((Dc)^{*}\cdot Dc) - V(c)\bigr]\det(\hb)^{-1}d^{4}x$, the derivative taken along $\hb$, with no term in the field strength of the gravitational field. The stored actions have this form: they give $\xi_{R} = 0$ at tree level (Theorem \claimref{synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point}(ii)). It was the stored reading of the rung field's curvature coupling until 30 December 2026; since then it is a named hypothesis that departs from the stored reading (note at the end).
\end{itemize}
Write $V^{*} = V(c^{*})$ for the value of the potential at the vacuum.
\begin{enumerate}
\item[(i)] \emph{(The vacuum's stress and the de Sitter rate; proved given (F), (Min).)} On the constant configuration $c = c^{*}$ with no gauge field, $T(a) = V^{*}a$. The coupled equations are then solved by the de Sitter field $\mathcal{R}(B) = H_{\mathrm{dS}}^{2}B$ with
\[
H_{\mathrm{dS}}^{2} \;=\; H_{I}^{2} + \frac{8\pi G}{3}\,V^{*} \;=\; H_{I}^{2} + \frac{V^{*}}{3\bar{M}_{P}^{2}},
\]
when the right side is positive, and by the de Sitter field of no other rate; the field whose rate is $H_{I}$ solves them exactly when $V^{*} = 0$.
\item[(ii)] \emph{(Two numbers; the relation proved, the attachment of the record's rate argued.)} Put $N_{I} := M_{P}/H_{I}$ and $N_{\mathrm{dS}} := M_{P}/H_{\mathrm{dS}}$. Then
\[
N_{\mathrm{dS}}^{-2} \;=\; N_{I}^{-2} + \frac{8\pi}{3}\,G^{2}V^{*},
\]
and $N_{\mathrm{dS}} = N_{I}$ exactly when $V^{*} = 0$. The stored statements divide between them. The lift locus, the relation $\mathsf{N}^{*2} = m^{*2} + H_{I}^{4}$, the Stelle-West constraint, the multiplier of the promotion and the Euler coefficient $3/(64\pi G\Lambda)$ carry the norm, so $N_{I}$. The horizon of the vacuum solution, its area $4\pi/H_{\mathrm{dS}}^{2}$, its entropy $\pi N_{\mathrm{dS}}^{2}$ under the area law (Theorem \claimref{synthesis.de-sitter-entropy-pi-n-squared} applied to the field of rate $H_{\mathrm{dS}}$), and the count of its units carry $N_{\mathrm{dS}}$. So does the rate $H_{0}\sqrt{\Omega_{\Lambda}}$ that the record reads from the expansion (argued: a stress $\rho_{0}a$ cannot be told from the cosmological term in the frame equation, so the expansion reads the whole constant). Premise \claimref{synthesis.number-n-registered-free-input} defines $N$ as $N_{I}$ and takes its value from the record, which gives $N_{\mathrm{dS}}$.
\item[(iii)] \emph{(The vacuum value; proved.)} $V^{*} = V_{D}(m^{*}) + W(\mathsf{N}^{*})$ with
\[
V_{D}(m^{*}) \;=\; \tfrac18\bigl(g^{2}m^{*2} + g'^{2}(m^{*} - \xi)^{2}\bigr) \;=\; \frac{m^{*2}}{4\mathsf{N}^{*}}\cdot\frac{m_{\pm}^{4} + M_{W}^{2}(M_{Z}^{2} - M_{W}^{2})}{M_{Z}^{2} - M_{W}^{2}} \;\ge\; \tfrac18 g^{2}m^{*2} \;>\; 0,
\]
which for the pure D-term ($W = 0$) is $g^{2}g'^{2}\xi^{2}/\bigl(8(g^{2} + g'^{2})\bigr)$. So $V^{*} = 0$ requires $W(\mathsf{N}^{*}) = -V_{D}(m^{*}) < 0$. If $W(\mathsf{N}^{*}) \ge 0$ then $H_{\mathrm{dS}}^{2} > \tfrac{8\pi G}{3}V_{D}(m^{*})$; if moreover $m_{\pm} \ge M_{W}$ and $\tfrac{4\pi G}{3}M_{W}^{2}M_{Z}^{2} < M_{Z}^{2} - M_{W}^{2}$, then
\[
N_{\mathrm{dS}}^{2} \;<\; \frac{3\,(M_{Z}^{2} - M_{W}^{2})\,M_{P}^{4}}{\pi\,v^{2}M_{W}^{2}M_{Z}^{2}}.
\]
Computed from the record ($v$, $M_{W}$, $M_{Z}$, $M_{P}$ of the stored quantities): $v^{2}M_{W}^{2}M_{Z}^{2}/\bigl(8(M_{Z}^{2} - M_{W}^{2})\bigr)$, which is the pure D-term value of $V_{D}(m^{*})$ up to the factor $1 - H_{I}^{4}/\mathsf{N}^{*2}$, exceeds $2.19 \times 10^{8}$ GeV$^{4}$ and so $(121\ \mathrm{GeV})^{4}$; it is the floor of $V_{D}(m^{*})$ when $m_{\pm} \ge M_{W}$, and under that condition the bound is $N_{\mathrm{dS}} < 3.5 \times 10^{33}$, against the record's $10^{61}$. Without the condition on $m_{\pm}$ the floor is the unconditional $\tfrac18 g^{2}m^{*2}$, which is $v^{2}M_{W}^{2}/8$ up to the same factor, about $4.9 \times 10^{7}$ GeV$^{4}$, between $(83\ \mathrm{GeV})^{4}$ and $(84\ \mathrm{GeV})^{4}$. With the record's $N_{\mathrm{dS}}$ and a positive norm, $W(\mathsf{N}^{*})$ is therefore negative, and $N_{I}$ lies within a factor of two of $N_{\mathrm{dS}}$ only if $W(\mathsf{N}^{*}) = -V_{D}(m^{*})$ to about one part in $10^{55}$.
\item[(iv)] \emph{(The stored models; proved.)} Take the matter data of the two models of Theorem \claimref{synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations}(ii) ($g = \tfrac23$, $g' = \tfrac12$, $W = \kappa\mathsf{N}^{2}$ with $\kappa = \tfrac15$, $\xi = \tfrac{171808}{9}$, $m^{*} = 2080$; $H_{I} = 48$ and $63$) with $\bar{M}_{P} = 1008$, and write $\bar{N} = \bar{M}_{P}/H$, so that $N^{2} = 8\pi\bar{N}^{2}$. Then $V_{D}(m^{*}) = \tfrac{751841792}{81}$, $V^{*} = \tfrac{4539629056}{405}$ and $\tfrac{5385637201}{405}$, $H_{\mathrm{dS}}^{2} = \tfrac{11128392766}{4822335}$ and $\tfrac{700740946663}{176359680}$, and $\bar{N}_{I}^{2} = 441$, $256$ against $\bar{N}_{\mathrm{dS}}^{2} = \tfrac{2449900494720}{5564196383}$, $\tfrac{179192721899520}{700740946663}$. At these constants of the action $\bar{N}_{\mathrm{dS}}^{2} < \tfrac{69997156992}{229333} < 305221$ for every positive norm, while $\bar{N}_{I}$ takes every positive value: the statement of that theorem, that every pair $(N, \xi G)$ is realised, holds for $N_{I}$ and fails for $N_{\mathrm{dS}}$ in its models once the vacuum's stress is counted.
\item[(v)] \emph{(A free constant, and one action; proved.)} Let $W = w_{0} + \kappa\mathsf{N}^{2}$; the constant $w_{0}$ does not move the vacuum or any tree mass. (a) With $w_{0} = \tfrac{2207716196864}{405}$ at $H_{I} = 48$ and $w_{0} = \tfrac{151398118319}{405}$ at $H_{I} = 63$ the two models of (iv) have the same $H_{\mathrm{dS}}^{2} = 4096$, $\bar{N}_{\mathrm{dS}}^{2} = \tfrac{3969}{16}$, with $\bar{N}_{I}^{2} = 441$ and $256$; with (iv), at one norm the constant moves $N_{\mathrm{dS}}$ alone. So given a free constant of the potential, $N_{\mathrm{dS}}$ and $N_{I}$ are independent, each taking every positive value at every fixed level and couplings. (b) At fixed constants of the action, as under the promotion of Theorem \claimref{synthesis.promoted-norm-one-global-pair}, where the norm varies over the solutions and $w_{0}$, $\kappa$, $\xi$, $g$, $g'$, $G$ do not: $V^{*}(Q) - V^{*}(Q_{0}) = \kappa(Q^{2} - Q_{0}^{2})$ for norms $Q, Q_{0}$, so for $\kappa \neq 0$ the two rates agree at one positive norm at most. With $w_{0} = -\tfrac{4539629056}{405}$ they agree at $H_{I} = 48$ and at $H_{I} = 63$ the vacuum value is $\kappa(63^{4} - 48^{4}) = 2088909$ and $H_{\mathrm{dS}}^{2} = \tfrac{149387197}{37632} \neq 3969$. For $\kappa \ge 0$, $H_{\mathrm{dS}}^{2}$ increases with the norm, so on the solutions of one promoted action $N_{\mathrm{dS}}$ takes every positive value exactly when $V^{*}$ at vanishing norm is not positive, and otherwise the values below $\bigl(3/(8\pi G^{2}V^{*}|_{Q \to 0})\bigr)^{1/2}$ only. For $\kappa = 0$, $V^{*}$ does not depend on the norm, so the two rates agree at every norm (when $w_{0} = -V_{D}(m^{*})$) or at none. For a general twice continuously differentiable $W$, $\partial V^{*}/\partial Q = W'(\mathsf{N}^{*})Q/\mathsf{N}^{*}$ (clause (vi)), so $V^{*}$ vanishes on an interval of norms only if $W' = 0$ along the vacuum there, which forces $W'' = 0$ and the tree spectrum $m_{h} = M_{Z}$, $m_{\pm} = M_{W}$ that the record excludes.
\item[(vi)] \emph{(Two stored statements about the gravitational functional alone; proved given (F), (Min).)} With the frozen-point functional of Theorem \claimref{synthesis.promoted-norm-weyl-clock-flat-weight} at the norm $H_{I}^{2}$ and the matter in its vacuum: the Euclidean action of the round $\Sph^{4}$ of radius $1/H_{\mathrm{dS}}$ is
\[
I[\Sph^{4}] \;=\; \pi\bigl(N_{I}^{2} - N_{\mathrm{dS}}^{2}\bigr) \;=\; 8\pi^{2}\bigl(\bar{N}_{I}^{2} - \bar{N}_{\mathrm{dS}}^{2}\bigr),
\]
zero exactly when $V^{*} = 0$ ($\tfrac{3910110183}{5564196383}$ and $\tfrac{196960446208}{700740946663}$ times $8\pi^{2}$ in the two models of (iv)); and the density of that theorem's clause (iii), $k(E - 24u^{-2})$ with $u = 1/H_{I}^{2}$ and $k = 1/(64\pi G)$, is on the vacuum field the constant $V^{*}(H_{\mathrm{dS}}^{2} + H_{I}^{2})$, zero exactly when $V^{*} = 0$. So the stored statements that the conjugate time stands still on the de Sitter field and that the four-sphere has weight one at every $\Lambda$ under hypothesis (H) of that theorem hold for the gravitational functional alone; with a vacuum value the conjugate time advances in proportion to four-volume, and under (H) the weight is $e^{\pi(N_{\mathrm{dS}}^{2} - N_{I}^{2})}$, below one for $V^{*} > 0$ and above one, without bound as $H_{\mathrm{dS}} \to 0$, for $V^{*} < 0$. The constrained rung field adds to the multiplier equation a matter term, $\partial V^{*}/\partial Q(I) = W'(\mathsf{N}^{*})\,Q(I)/\mathsf{N}^{*}$, since its locus contains the norm; it is not included in the density above.
\end{enumerate}
\emph{Reading (argued).} The store reads dark energy as the norm of the frozen point and registers one number for it. With the stored rung potential and the stored frame equation these are two numbers, joined by clause (ii) through the vacuum value, which the stored texts leave free through the constant of $W$. Three positions are open and the store has not chosen: (a) the registered input is $N_{\mathrm{dS}}$, the norm $Q(I)$ is a further datum that enters observables only through $H_{I}^{4}/\mathsf{N}^{*2}$, below $10^{-176}$ at the record's sizes if $H_{I}$ is of the order of $H_{\mathrm{dS}}$, and the reading of dark energy as the norm is dropped as an exact statement; (b) the reading is kept exactly, and then $V^{*} = 0$ is a relation among the level, the couplings, the added invariant and the norm, which under the promotion holds at isolated norms whenever the vacuum value depends on the norm ($W'(\mathsf{N}^{*}) \neq 0$; for $W = w_{0} + \kappa\mathsf{N}^{2}$, $\kappa \neq 0$), and at every norm only in the pure D-term branch with a tuned constant, which the record excludes; on that position $N$ would be a function of the constants of the action, $w_{0}$ among them, itself a free constant, the opposite of what the premise registers (no value follows: the relation needs the constants of $W$, which are not stored, and at the record's sizes it is a cancellation to one part in $10^{55}$ in the vacuum value); (c) the constant of the potential is registered as a third continuous input beside $N$ and $\xi G$. On none of them is $N$ derived, and the freedom of the premise stands for $N_{\mathrm{dS}}$ given a free constant. The prediction $w = -1$ is not touched: the vacuum value is constant.

\emph{Scope.} Tree level, constant fields, the matter in the stored vacuum of the rung field. The zero-point sums of the content, the other scalars of the chain, a curvature coupling of the rung field and the epochs before the rung field settled are not treated. Transport-absent in mechanism: that a potential's value at its minimum gravitates as a cosmological term is standard; the series' own part is the lift locus, which puts the norm into the matter sector and makes the two numbers separately defined.

\emph{Note (decisions, 29 December 2026).} The sentence of (ii) that Premise (N) defines $N$ as $N_{I}$ and takes its value from the record describes that premise before 29 December 2026. By Leon Butler's decisions of that date, Premise \claimref{synthesis.number-n-registered-free-input} registers $N_{\mathrm{dS}}$, and the constant of the rung potential is a registered free input (stored neighbour synthesis.rung-potential-constant-registered-free-input; mentioned, not used), so that the cancellation $V^{*} = 0$ is not asserted and the statements of (vi) are conditional on it.

\emph{Note (decision of 30 December 2026: hypothesis (Min)).} By Leon Butler's decision of 30 December 2026 the stored reading of the rung field's curvature couplings is the conformal point, the coupling to $\mathsf{N}$ equal to $\tfrac16$ and the three other invariant couplings zero (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, clause (vii) and its paragraph on the stored reading; a reading adopted by decision, not a derivation). Hypothesis (Min) is therefore no longer the stored reading. It stays a named hypothesis of this result, and every clause stands as proved given (F) and (Min). What the adopted reading adds is not computed here. With it the functional has a term in the scalar of the field strength with coefficient function $F = \tfrac13\mathsf{N}$, equal to $v^{2}/6$ at the vacuum; in the first-order model of that result this multiplies the gravitational coefficient by $f_{0} = 1 - v^{2}/(6\bar{M}_{P}^{2})$, a relative change of order $10^{-33}$ at the record's sizes, and on a field of rate $H$ it moves the vacuum by a relative amount of order $H^{2}/m_{h}^{2}$ (both argued, not computed). So the exact statements of (i) and (vi), among them that the two rates agree exactly when $V^{*} = 0$, are statements under (Min), and at the stored reading they are expected to hold up to corrections of those orders (argued); no stated number of this result moves at the precision given. The sentence of the Scope that a curvature coupling of the rung field is not treated stands, and now it names the stored reading.

## technical
The store defines the large number $N$ from the norm of the frozen point, $H^{2} = \Lambda/3 = Q(I)$, and takes its value, about $10^{61}$, from the measured expansion. The same norm fixes the locus on which the rung field lives. This result asks what rate the stored equations give when the rung field sits in its stored vacuum and its stress is put into the stored frame equation.

The stored D-term potential is a sum of squares that cannot both vanish at a nonzero level, so its value at the vacuum is positive; in terms of the tree masses it is $(m^{*2}/4\mathsf{N}^{*})(m_{\pm}^{4} + M_{W}^{2}(M_{Z}^{2} - M_{W}^{2}))/(M_{Z}^{2} - M_{W}^{2})$, at least $(121\ \mathrm{GeV})^{4}$ from the record if the charged pair is at least as heavy as the $W$ ($m_{\pm} \ge M_{W}$), and at least $\tfrac18 g^{2}m^{*2}$, above $(83\ \mathrm{GeV})^{4}$, without that condition. A constant field with potential value $V^{*}$ has the stress $V^{*}a$, the same form as the cosmological term, so the vacuum solution is the de Sitter field of rate $H_{\mathrm{dS}}^{2} = H_{I}^{2} + 8\pi G V^{*}/3$. The number read from the horizon's area and from its entropy, and (argued, since such a stress cannot be told from the cosmological term) from the expansion, is $N_{\mathrm{dS}} = M_{P}/H_{\mathrm{dS}}$; the number that the locus, the tree masses and the promotion's multiplier carry is $N_{I} = M_{P}/H_{I}$. They coincide only if the vacuum value is zero, which needs the added invariant $W$ to be negative at the vacuum and equal to minus the D-term value.

In the two exact models of the stored freedom result, with the reduced Planck mass set to $1008$, the reduced numbers are $441$ and $256$ for the norm and $440.297\ldots$ and $255.718\ldots$ for the rate (exact fractions in the formal statement), and at those constants the second is bounded by about $305221$ whatever the norm. The stored claim that every pair $(N, \xi G)$ occurs is true of $N_{I}$. For $N_{\mathrm{dS}}$ it becomes true again once the constant of $W$ is free: two models are given with one rate and two norms. At fixed constants of the action, as under the promotion, the two rates agree at one norm at most when $W = w_{0} + \kappa\mathsf{N}^{2}$ with $\kappa \neq 0$, at every norm or none when $W$ is a constant, and on an interval of norms only if the tree spectrum is that of the pure D-term, $m_{h} = M_{Z}$ and $m_{\pm} = M_{W}$, which the record excludes. With a nonnegative added invariant at the vacuum, a positive norm and $m_{\pm} \ge M_{W}$, the record's weak-scale values bound $N_{\mathrm{dS}}$ below $3.5 \times 10^{33}$.

Two stored statements about the conjugate time and the instanton weight hold for the gravitational functional alone: with a vacuum value the stored clock density on the de Sitter vacuum is $V^{*}(H_{\mathrm{dS}}^{2} + H_{I}^{2})$, so the clock runs with four-volume, and the four-sphere's action is $\pi(N_{I}^{2} - N_{\mathrm{dS}}^{2})$ instead of zero.

Nothing here derives $N$. The result is that the premise registers one number where the stored structure has two and a free constant between them, and the Reading lists the three positions the store can take. The mechanism is the tree-level cosmological-constant problem and is not new; the statement in the series' variables, the closed form, the models and the two corrections are.

Ledger: transport-absent in mechanism.

(30 December 2026.) The result assumes that the rung field's action has no term in the gravitational field strength, which was the series' reading of that field's curvature coupling when the result was written. By Leon Butler's decision of 30 December 2026 the series reads the coupling at the conformal point instead. The assumption is kept here as a named hypothesis; with the adopted reading the gravitational coefficient is rescaled by about one part in $10^{33}$ and the vacuum shifts by a relative amount of order $H^{2}/m_{h}^{2}$ (argued, not computed), so the clauses are expected to hold up to corrections of that size and no stated number moves.

## lay
The framework has one very large number, N, which says how small the cosmological constant is next to the Planck scale. It is defined from the length of a special vector, the frozen point, and its value is taken from the measured acceleration of the universe.

This entry points out that those are two different things once the framework's own Higgs-like field is included. That field has a potential energy even in its resting state, and the framework's stored formula for it gives a part that is positive whatever else the potential contains: at least the fourth power of about 83 GeV, and of about 120 GeV if the charged scalar the framework predicts is no lighter than the W boson. The framework allows a further term that could cancel it. Resting energy of this kind acts on the expansion exactly as a cosmological constant does. So the measured acceleration is set by the frozen point's length plus this resting energy, not by the length alone (an argument: the two cannot be told apart in the equation).

The consequence is a matter of bookkeeping, but a real one. There are two large numbers where the framework's register has one: the number seen in the sky and the number that the frozen point's length gives. They are equal only if the resting energy is cancelled exactly by a further term in the potential, which the framework allows but does not fix. With the measured values the cancellation would have to hold to about one part in ten to the fifty-five. This is the old cosmological-constant problem, arriving here in the framework's own terms.

Nothing in this entry predicts the value of N. It shows that the framework must either count one more adjustable number, or stop saying that dark energy is exactly the frozen point's length, or accept that the cancellation is a condition tying N to its other constants. Exact small models illustrate each case.

## one-liner
Given the stored frame equation with matter (F) and a minimally coupled rung field (Min): the vacuum of the stored rung potential has the stress $V^{*}a$, so the vacuum solution is the de Sitter field of rate $H_{\mathrm{dS}}^{2} = Q(I) + \tfrac{8\pi G}{3}V^{*}$ and the number of the record (attached to $H_{\mathrm{dS}}$ by an argued step), $N_{\mathrm{dS}} = M_{P}/H_{\mathrm{dS}}$, differs from $N_{I} = M_{P}/\sqrt{Q(I)}$ of Premise (N) by $N_{\mathrm{dS}}^{-2} = N_{I}^{-2} + \tfrac{8\pi}{3}G^{2}V^{*}$; the D-term part of $V^{*}$ is positive, $(m^{*2}/4\mathsf{N}^{*})(m_{\pm}^{4} + M_{W}^{2}(M_{Z}^{2} - M_{W}^{2}))/(M_{Z}^{2} - M_{W}^{2})$, at least $\tfrac18 g^{2}m^{*2}$ (above $(83\ \mathrm{GeV})^{4}$ from the record) and above $(121\ \mathrm{GeV})^{4}$ if $m_{\pm} \ge M_{W}$, so equality needs the added invariant to cancel it (to one part in $10^{55}$ at the record's sizes) and with $m_{\pm} \ge M_{W}$, a nonnegative added invariant and positive norm $N_{\mathrm{dS}} < 3.5 \times 10^{33}$; with a free constant of the potential the two numbers are independent and both free, at fixed constants of the action they agree at one norm at most when $W = w_{0} + \kappa\mathsf{N}^{2}$ with $\kappa \neq 0$, at every norm or none when $\kappa = 0$, and on an interval of norms only if $m_{h} = M_{Z}$ and $m_{\pm} = M_{W}$ at tree level, and the stored statements that the conjugate time stands still on the de Sitter field and that the four-sphere has weight one hold only at $V^{*} = 0$.
