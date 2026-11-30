---
id: synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g
kind: claim
version: 1
title: 'The audited scale relations under the rescaling that moves N at fixed G'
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
  role: direction (the question, the route by a rescaling and exact models, the requirement of a mechanical audit with an exactly stated scope, the kill conditions)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-three-biggest
review: draft
derivations:
- name: main
  uses:
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.rung-field-on-the-lift-locus@5
  - synthesis.imported-einstein-cartan-matter-coupling@1
  - standard-model.imported-frozen-point-dictionary@9
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_every_audited_monomial_relation_holds_in_three_exact_models
- kind: check
  ref: check.py::check_scalings_preserving_the_monomial_relations_move_n_the_level_and_the_majorana_scale_independently
- kind: check
  ref: check.py::check_vacuum_at_one_level_for_every_h_is_source_free_with_one_constant_and_the_weak_scale_relation
- kind: check
  ref: check.py::check_stored_formulas_not_carried_to_themselves_by_the_rescaling
- kind: check
  ref: check.py::check_anomaly_corrected_de_sitter_rate_with_lambda_restored_bounds_n_below_and_fixes_nothing
- kind: check
  ref: check.py::check_whole_horizon_counts_restrict_the_rescaling_to_ratios_of_whole_numbers
lineage:
  motivated_by:
  - synthesis.number-n-registered-free-input
  - synthesis.rung-unit-second-free-number
  - synthesis.majorana-scale-free-input
  - synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations
extraction:
  open_problem: op.the-number-n
  note: >-
    Filed against op.the-number-n (attack items "Freedom" and "Freedom by two models, for N and v/H together"),
    with op.rung-unit. It replaces the pattern search behind
    synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations (45 claims, 40 of the 74 postulates, 28
    of them by symbol search, notes not searched) by a mechanical audit, and that result's two models by a family
    with a rescaling. THE AUDITED SET, exactly. Store at commit d8e9b50 (the entities filed alongside are excluded); scripts and outputs kept with the proposal's working files (symbols.py, audit.py,
    relations_extract.py, formulas_extract.py, sort_formulas.py and their outputs; the sha256 of the texts read is
    in audit_summary.txt). (a) Every entity.md and proof file under claims, objects, notes, predictions,
    quantities and questions was read by the script: 2477 entities. Six symbol classes are matched by regular
    expressions on the LaTeX (the cosmological constant and the de Sitter radius; the Hubble or de Sitter rate;
    Newton's constant; the Planck mass; N and its values; the horizon entropy and counts): 748 entities match
    somewhere, 664 at formal level, 312 have a cosmological class together with G, M_P, N or a count at formal
    level (audit_list.md). (b) All 74 entities of status postulate are listed with their classes
    (audit_postulates.tsv) and sorted into those that name a value or a relation among values (23), those that
    name a state, a class of states or a fact about the deposit or the history (19), and the rest (36), two
    letters counted twice (postulate_sorting.md): 26 have a class at formal level; the formal level of 13 was
    read in full, every symbol context of 13 more, and the one-liner of all 74. (c) Every formula with a relation
    sign in the formal level of an entity with a cosmological class: 1685 formulas in 411 entities (formulas.md),
    of which the 1504 that themselves carry a cosmological class are sorted (formulas_sorted.md) into: the table
    and its rewritings (381), relations with a sum that clause (iii) treats (244), the field equation with a free
    source (158), record values (84), formulas in Lambda or H alone with chart data or a free solution parameter
    (503), other uses of the letters (127), and the seven of clause (iv). The sorting rules are heuristic between
    the last four classes; the unique forms of the first two, of the record values and of the seven were read one
    by one; the 788 formulas of the three classes sorted by heuristic (158, 503, 127) were not. (d) 661 sentences in 206 entities in which a cosmological symbol occurs with G, M_P, N or a count
    (relations_candidates.md): searched and sampled, not read one by one. NOT COVERED: proofs, technical and lay
    levels beyond the symbol listing; sentences that state a relation in words with no formula and none of the
    listed phrases; consequences that two stored statements imply jointly and none writes (one is known, the
    vacuum value of the rung potential as a source, which enters here as hypothesis (V0) and is the subject of a
    result filed alongside this one); loop corrections to the rung potential; the record. Premises: the uses list holds only what the proofs rely on (the D-term theorem, the lift locus, the
    frame equation, the frozen-point dictionary, and the anomaly result for clause (v)); the stored results whose
    formulas are audited in the table and in clause (iv) are cited in the text with no edge, since listing a
    relation is not resting on it. Kill
    conditions registered before computing: a stored relation not carried to itself (did not fire on any relation
    the store asserts: clause (iv) lists what the test found and how each is stored); an inequality (fired on
    the relation of clause (v), which is not stored: a lower bound of order one under hypotheses that are not
    premises; the result filed alongside derives an upper bound on the record's number from the stored frame
    equation and vacuum value under sign conditions on the added invariant, a joint consequence this audit did
    not find); a whole-number condition (no stored statement asserts one; the stored object makes the count the
    size of a finite set, and clause (vi) says what follows if the count theorem is taken exactly). What is weaker
    than the title may suggest: the completeness of the table is argued on the audit, not proved; the models are
    models of the premises and of the stored tree-level relations, not of the record (the pure D-term branch has
    m_h = M_Z and a charged pair at M_W, which the record excludes); hypothesis (V0) is a tuning of one constant,
    the tree-level form of the cosmological-constant problem, and is not removed; clause (ii) is linear algebra
    on a table transcribed by hand from the stored statements, and for the level and the Majorana scale its
    conclusion is immediate (each enters one row); the family at fixed constants of the action exists only in
    the pure D-term branch (for any other added invariant the constant of (V0) moves with H); most of the 93
    evaluations of the first check confirm a definition against the relation that restates it, the parts that
    test something being the norms computed in Cl(3,5), the minima along the lift family, the vacuum value and
    the ranks. Overlap: clauses (i) and (iii) extend clauses (i)
    to (iii) of the stored freedom result (same frames A and B, here at kappa = 0 with the constant, with a third
    model, the Majorana scale and whole horizon counts); the invariance of the smallness monomials is that
    result's and synthesis.smallness-monomials-exact-hierarchy-casimir's. The closed form of the pure D-term vacuum value is stated once, in clause (iii) of
    the result filed alongside (a text reference, not a premise: that entity is not merged); the check here
    still computes the value in the models. New to the store: the table as one
    exponent matrix with its rank, the source-free family at one set of constants of the action, clause (iv) as
    a test with its three hits, clause (v) with Lambda restored, clause (vi). Decisions for the maintainer: (1)
    whether Premise synthesis.number-n-registered-free-input is to say which rate its N is defined from (the
    frozen point's norm, as its text has it) and to name hypothesis (V0) or the constant of the rung potential
    as a further input; (2) whether the six conjectured claims on N are restated on this result (texts proposed
    in the run's findings file); (3) whether the whole-number reading of the horizon count is adopted (then N
    is registered on a discrete set), rejected, or left open; (4) whether the anomaly bound of clause (v) is
    worth a line in the open problem's attack item of 24 November, which it makes exact; (5) no assumes edge is
    declared and (V0) stays a hypothesis local to this result. Literature, prior art and not premises: the
    de Sitter root of the anomaly-corrected equation is A. A. Starobinsky's (1980), cited from memory as in the
    stored result; the transcendence of ln 2 (F. Lindemann, 1882) is cited from memory and used only to say that
    two conventions' counts are not both whole; dimensional analysis as the invariance of monomial relations is
    classical (E. Buckingham, 1914, from memory). Ledger: transport-absent (gravity's two constants, the area
    law, the rung field's stored action; the frozen point enters through its norm and the lift locus only).
---

## formal
Units $\hbar = c = 1$, $G = M_{P}^{-2}$. Let $I$ be the frozen point with $Q(I) = H^{2} > 0$, $\Lambda = 3H^{2}$, and $N = M_{P}/H$ the number of Premise \claimref{synthesis.number-n-registered-free-input}, defined, as there, from the frozen point's norm. Three registered scales are considered together: $N$, the D-term level $\xi$ of Premise \claimref{synthesis.rung-unit-second-free-number} (with $m^{*} = c\,\xi$, $c = g'^{2}/(g^{2} + g'^{2})$ in the pure D-term action) and the Majorana scale $M_{R}$ of Premise \claimref{synthesis.majorana-scale-free-input}.

\emph{The family.} For $H > 0$, $\xi > 0$, $M_{R} > 0$ and couplings $g, g'$ let $\mathcal{M}(H, \xi, M_{R})$ consist of: the de Sitter gravitational field on flat spacetime with $\mathcal{R}(B) = H^{2}B$; the frozen point $I_{\Lambda}$ of Fact \claimref{standard-model.imported-frozen-point-dictionary}; the rung field of Theorem \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus} on the null-lift locus $Q(c) = -H^{2}$ with potential $V_{D} + w_{0}$ (its clause (4) with a constant added invariant) at the frame $\lambda_{H}$ with $m(\lambda_{H}) = m^{*}$; the horizon quantities given by the stored definitions; and the Majorana scale $M_{R}$. Hypothesis, named and not a stored premise:
\begin{itemize}
\item[(V0)] the constant is $w_{0} = -V_{D}(c_{\lambda_{H}})$, so that the potential vanishes at the vacuum and the frame equation $\mathcal{G}(a) + \Lambda a = -8\pi G\,T(a)$ of Fact \claimref{synthesis.imported-einstein-cartan-matter-coupling} holds on the de Sitter field with $T = 0$: the de Sitter rate is then the frozen point's norm, which is what the stored identification of $H$ with the rate of the record supposes.
\end{itemize}
\emph{The rescaling.} $R_{s}$, $s > 0$, is the map $\mathcal{M}(H, \xi, M_{R}) \mapsto \mathcal{M}(sH, \xi, M_{R})$ at fixed $G$, $g$, $g'$.

\emph{The table.} $\mathcal{T}$ is the following list of 31 relations, each a monomial in the named quantities equal to a number: $G\Lambda N^{2} = 3$; $\Lambda = 3H^{2}$; $Q(I) = H^{2}$; $Q(c) = -H^{2}$; $GM_{P}^{2} = 1$; $N^{2}H^{2} = M_{P}^{2}$ (Theorem \claimref{synthesis.smallness-monomials-exact-hierarchy-casimir}, Theorem \claimref{synthesis.rung-field-on-the-lift-locus}); $A_{\Lambda}H^{2} = 4\pi$; $S_{\Lambda} = A_{\Lambda}/4G$ (Fact \claimref{synthesis.imported-gibbons-hawking-entropy}); $S_{\Lambda} = \pi N^{2}$ (Theorem \claimref{synthesis.de-sitter-entropy-pi-n-squared}); $|J| = \pi N^{2}/\ln 2$, $|J|\ln 2 = S_{\Lambda}$, and $|J| = \pi N^{2}$ in the one-nat convention (Theorem \claimref{synthesis.de-sitter-mode-count}); $T_{\Lambda}^{2} = Q(I)/4\pi^{2}$; $\beta T_{\Lambda} = 1$ (Theorem \claimref{synthesis.de-sitter-temperature-frozen-point-norm}); $\rho^{2}\Lambda = 12$ for the tube point (Theorem \claimref{synthesis.de-sitter-field-fixes-the-observer-tube-point}); $\ell^{2}\Lambda = 3$; $\alpha\Lambda = -\tfrac34$ and the entropy shift $-\pi N^{2}$ at Euler characteristic two (Theorem \claimref{synthesis.euler-term-horizon-entropy-shift}); $I_{\mathrm{EH}} = -\pi N^{2}$ (Theorem \claimref{synthesis.promoted-norm-weyl-clock-flat-weight}); $\rho_{\Lambda} = \Lambda/8\pi G$ (Proposition \claimref{dark-energy.vacuum-region-registration-condition}); $|\alpha|N^{2} = 16\pi$ (Theorem \claimref{synthesis.frozen-point-action-is-bf-transport-broken-by-the-blade-i-wedge-x}); $Gv^{2}N^{2} = (v/H)^{2}$; $(v/H)^{2} = (v/M_{P})^{2}N^{2}$; $\mu^{2}/H^{2} = (\mu/M_{P})^{2}N^{2}$ for a mass $\mu$; $M_{W}^{2} = g^{2}v^{2}/4$; $m^{*} = c\,\xi$; $Q^{2} = \epsilon^{2}N^{2}$ for the stored charge (Proposition \claimref{dark-matter.stored-asymmetry-charge-not-number}); $P_{\Phi} = 2\lambda/(\pi N^{2})$ (Theorem \claimref{synthesis.holographic-thermal-fluctuations-fall-short-in-the-descent-window}(iii)); the light rays $2\pi N^{2}/(c_{a}\ln 2)$ at $c_{a}$ arrays per ray (Theorem \claimref{synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping}); $m_{3}M_{R}$ unchanged by the stored scaling of the Majorana coupling, the Dirac mass terms fixed (Theorem \claimref{synthesis.majorana-scale-free-on-pati-salam-route}); and $\Lambda/M_{P}^{2} = 3/N^{2}$ (Theorem \claimref{synthesis.promoted-norm-one-global-pair}(v)).
\begin{enumerate}
\item[(i)] \emph{(The family exists and satisfies the table; proved, with three exact models.)} For every $H > 0$, $\xi > 0$, $M_{R} > 0$ the frame $\lambda_{H}^{2} = \sqrt{m^{*2} + H^{4}} - m^{*}$ is the minimum of $V_{D}$ on the locus, $\mathcal{M}(H, \xi, M_{R})$ is defined, and every relation of $\mathcal{T}$ holds in it. The triple $(N, \xi G, M_{R}^{2}G)$ takes every value in $(0, \infty)^{3}$ on the family, and $(N, v/H)$ every value with $N > 0$, $v/H > \sqrt2$, since $(v/H)^{4} = 4\bigl(1 + c^{2}\xi^{2}/H^{4}\bigr)$. In the models $A$ ($H = 48$, $\lambda = 32$), $B$ ($H = 63$, $\lambda = 49$) and $C$ ($H = 48$, $\lambda = 24$), with $g = \tfrac23$, $g' = \tfrac12$ and $G = (\pi/\ln 2)/1008^{2}$: $A$ and $B$ have one level, $\xi = \tfrac{52000}{9}$, one Majorana scale, and $N^{2} = 441\ln 2/\pi$ against $256\ln 2/\pi$; $A$ and $C$ have one $N$ and the levels $\tfrac{52000}{9}$ and $12000$; $(v/H)^{2}$ is $\tfrac{97}{36}$, $\tfrac{8962}{3969}$, $\tfrac{17}{4}$.
\item[(ii)] \emph{(The scalings of the table; proved by exact linear algebra.)} In the 38 quantities of $\mathcal{T}$ (each through its square) the exponent matrix of the 31 relations has rank 28, so the scalings $x_{i} \mapsto t^{r_{i}}x_{i}$ that carry every relation of $\mathcal{T}$ to itself form a space of dimension 10. It contains the change of unit and the leading-order form of $R_{s}$: weight $-1$ on $N$; $-2$ on $S_{\Lambda}$, on both counts $|J|$, on the horizon area in Planck areas, on $I_{\mathrm{EH}}$, on $Q^{2}$, on $(v/H)^{2}$ and on each $\mu^{2}/H^{2}$; $+1$ on $H$ and $T_{\Lambda}$; $0$ on $G$, $\xi$, $M_{R}$, $\epsilon$, $v/M_{P}$ and $\mu/M_{P}$. With $G$ pinned, the exponents of $N$, $\xi$ and $M_{R}$ remain independent on that space (the rank rises from 29 to 32 when the three are adjoined), while $S_{\Lambda}$, $|J|$ and $H$ are tied to $N$ (rank 30 in each case). Hence no relation $N^{a}(\xi G)^{b}(M_{R}^{2}G)^{c} = \mathrm{const}$ with $(a, b, c) \neq 0$ is a monomial consequence of $\mathcal{T}$. The independence of $\xi$ and $M_{R}$ is immediate, since each enters one relation of the table with a quantity that enters no other ($m^{*}$ for $\xi$; $m_{3}$ and the Dirac datum for $M_{R}$); their connection to the scales is the relation with a sum of (iii), and the freedom there is shown by the family of (i), not by the rank. The rank is exact and adds little: the content of the result is the exact family of (i) and (iii).
\item[(iii)] \emph{(The relations with a sum; proved.)} On the family: $\mathsf{N}^{*2} = m^{*2} + H^{4}$ and $(v/M_{P})^{4} = 4c^{2}(\xi G)^{2} + 4N^{-4}$ (Theorem \claimref{synthesis.constant-d-term-level-fixes-weak-scale-against-planck-under-promotion}), so $R_{s}$ moves $v/M_{P}$ by the relative order $(H/v)^{4}$ and is a scaling of $v$ only to that order; the weight of a mass $\mu$ obeys $\nu^{2} = (\mu/M_{P})^{2}N^{2} - \tfrac94$, a function of the table's monomial; and the vacuum value $V_{D}(c_{\lambda_{H}})$ of the pure D-term potential does not contain $H$: on the boundary $V_{D}$ is a function of $m$ and the level alone, and $m^{*}$ depends on the level and the couplings only (its closed form is stated in clause (iii) of the result \claimref{synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential}, filed alongside, and is not repeated here). So under (V0) one constant $w_{0}$ serves every $H$ at a given level: $R_{s}$ acts at fixed constants of the action $(G, g, g', \xi, w_{0})$, and the family in $H$ is a family of solutions of one action. With the added invariant $\kappa\mathsf{N}^{2}$ of the stored models the vacuum value moves by $\kappa(H'^{4} - H^{4})$ between two members, so there the constant must move with $H$ ($\tfrac15(63^{4} - 48^{4}) = 2088909$ between the two stored models). For any added invariant $W(\mathsf{N})$, with $V^{*}$ the vacuum value and $Q = H^{2}$ the norm, $dV^{*}/dQ = W'(\mathsf{N}^{*})\,Q/\mathsf{N}^{*}$, so one constant serves an interval of norms only if $W'$ vanishes along the vacuum there, which forces $m_{h} = M_{Z}$ and $m_{\pm} = M_{W}$ at tree level, the spectrum the record excludes; on any $W$ giving another tree spectrum, (V0) needs a constant that moves with $H$, and the family in $H$ is a family of actions, not of solutions of one action.
\item[(iv)] \emph{(What the rescaling does not carry to itself; computed.)} Among the stored formulas of the audited set, three are not carried to themselves by $R_{s}$, and each is stored as not a relation of the series: the tie $M^{2} = k^{2}\bigl(v^{4}/(2H^{2}) - H^{2}\bigr)$ of a Majorana vev to the rung frame, excluded by the record (Theorem \claimref{synthesis.majorana-scale-not-carried-by-rung-frame-boost}; at one Majorana scale it would need $k^{2} = \tfrac{1125000}{6817}$ in $A$ and $\tfrac{3969000000}{24405761}$ in $B$); the relation $m_{h}^{3} \sim M_{P}^{2}H$, of weight $-2$, a failed route (Proposition \claimref{families.why-kinematic-attacks-had-fail}); and the de Sitter root $H^{2} = \bar{M}_{P}^{2}/(2\alpha)$ of the anomaly-corrected equation with $\Lambda$ neglected, $N^{2} = 16\pi\alpha = 127/(45\pi)$ for the stored content, under the hypotheses (A) and (E) of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}, which are not premises. Two further stored formulas name a scale by convention or by a reading the store rejects: the cut-off $\Lambda_{\max} = M_{P}^{2}$ of the Liouville fraction, and the product law $m_{u}m_{d} = \Lambda/3$ of the reading through $c$ (\claimref{standard-model.one-vev-vector-relations-breaking-pattern}, where it is not the series' reading), which as a statement about the two components of $c$ is the lift locus and holds in every member of the family.
\item[(v)] \emph{(The anomaly-corrected rate with $\Lambda$ restored; computed, given (A), (E) and $b = 0$ of that Theorem.)} With $\Lambda$ kept, a de Sitter rate $H_{p}$ of the anomaly-corrected equation obeys $x(1 - x) = y$, $x = 2\alpha H_{p}^{2}/\bar{M}_{P}^{2}$, $y = 16\pi\alpha/N^{2}$. Real rates exist exactly for $N^{2} \ge 64\pi\alpha$, that is $N^{2} \ge 508/(45\pi)$ at $\alpha = 127/(720\pi^{2})$; the rate joined to $\Lambda \to 0$ is $x = y + y^{2} + O(y^{3})$, so $H_{p}^{2} = H^{2}(1 + y + O(y^{2}))$. The corrected equation bounds $N$ below by a number of order one and fixes no value.
\item[(vi)] \emph{(Whole counts.)} No stored statement asserts that a horizon count is a whole number. The stored Definition \claimref{obj.synthesis.cosmological-horizon-boundary-modes} makes $|J|$ the size of a finite set, and Theorem \claimref{synthesis.de-sitter-mode-count}(ii) equates it, under its hypothesis, with $4\pi\kappa_{c}N^{2}$. If both are taken exactly in the capacity convention, $N^{2} = n\ln 2/\pi$ with $n$ a positive whole number: $N$ ranges over a discrete unbounded set, $R_{s}$ is restricted to $s^{2} = n/n'$, and every $n$ occurs on the family ($n = 441$ and $256$ in $A$ and $B$). The one-nat count of the same model is $n\ln 2$, so the two conventions' counts are not both whole (argued from the irrationality of $\ln 2$, imported and not checked).
\item[(vii)] \emph{(Scope; argued.)} That $\mathcal{T}$, the relations of (iii) and the formulas of (iv) contain every stored relation between a cosmological scale ($\Lambda$, $H$, $N$, the horizon entropy or a horizon count) and Newton's constant, the Planck mass or a registered matter scale is argued, on the audit described in the extraction note: a mechanical listing of every stored text in which the symbols occur, with the unique forms of the table and of the relations with a sum, the record values and the seven of clause (iv) read one by one; the field equation with a free source (158 formulas), formulas in $\Lambda$ or $H$ alone (503) and other uses of the letters (127) sorted by heuristic rules and not read one by one; 13 of the 74 postulates read in full at formal level, 13 more at every symbol context, the rest by one-liner. It does not cover relations stated in words alone, proofs, or consequences that two stored statements imply and neither writes. One such consequence exists and was not found by the audit: the vacuum value of the rung potential as a source of the frame equation (the result cited in (iii)), whose two statements lie in the class sorted by heuristic; the limit is real.
\end{enumerate}
\emph{Conclusion.} Proved, for the relations listed: every relation of $\mathcal{T}$ and of (iii) holds on a family on which $N$, $\xi G$ and $M_{R}^{2}G$ vary independently, given (V0), at tree level, in the pure D-term branch. Argued, on the audit: no audited stored formula fixes $N$ or makes it a function of another registered number; the bounds found (clause (v), and the upper bound of \claimref{synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential}(iii)) rest on hypotheses that are not premises; the refutation condition of Premise \claimref{synthesis.number-n-registered-free-input} is met by no formula of the audited set, and the same holds for the level (as Theorem \claimref{synthesis.d-term-level-free-at-fixed-n} has it at fixed $N$). The statement is about $N$ as the stored texts define it, from the frozen point's norm; that this is the rate of the record is hypothesis (V0).

## technical
The result replaces a search by pattern with an audit that a script can repeat, and two models with a family and a rescaling. The script lists every stored text in which the cosmological constant, the Hubble rate, Newton's constant, the Planck mass, the number $N$ or a horizon count occurs (748 of 2477 entities), all 74 postulates with a sorting into those that name a value, those that name a state and the rest, and every formula of the entities concerned (1685). From these a table of 31 monomial relations is drawn, to which the audited formulas about $N$ that were read reduce, apart from four kinds of relation with a sum, which are treated one by one.

The family is the de Sitter field of rate $H$ with the stored pure D-term rung action at its vacuum, at a fixed level, fixed couplings and a fixed Majorana scale. Moving $H$ at fixed $G$ moves $N$, and with it, by the table, the horizon entropy, both horizon counts, the stored charge of a tower, $v/H$ and every mass in Hubble units, each with the weight the table gives; it leaves the level, the Majorana scale and every tree mass ratio alone and moves $v/M_{P}$ by the relative order $(H/v)^{4}$. The exponent matrix of the table has rank 28 in 38 quantities, and with $G$ pinned the exponents of $N$, the level and the Majorana scale stay independent, so no monomial relation among the three follows from the table. For the level and the Majorana scale that is immediate, since each enters one relation of the table with a quantity that enters no other; their connection to the scales is the relation with a sum, and the freedom there is shown by the exact family, not by the rank. Three exact models with whole horizon counts are exhibited.

One hypothesis is named. The stored texts define $N$ from the frozen point's norm and take its value from the record, which supposes that the rung potential contributes no source at its vacuum. In the pure D-term action the vacuum value of the potential does not depend on $H$, so a single constant removes it for every $H$ at a given level, and the rescaling acts at fixed constants of the action. That is special to this branch: for any added invariant the vacuum value changes with the norm at the rate $W'(\mathsf{N}^{*})Q/\mathsf{N}^{*}$, so one constant serves a range of $H$ only where $W'$ vanishes along the vacuum, which gives the tree spectrum $m_{h} = M_{Z}$, $m_{\pm} = M_{W}$ that the record excludes; on every other added invariant, the stored $\kappa\mathsf{N}^{2}$ included, the constant must move with $H$ and the family is a family of actions.

The test has teeth: three stored formulas fail it, a tie of the Majorana scale to the rung frame, the relation $m_{h}^{3} \sim M_{P}^{2}H$ and the de Sitter root of the anomaly-corrected equation, and each is stored as excluded by the record, as a failed route, or under hypotheses that are not premises. With $\Lambda$ restored the anomaly-corrected equation gives a lower bound $N^{2} \ge 508/(45\pi)$ and no value; the result filed alongside gives an upper bound on the record's number under sign conditions on the added invariant. Both bounds rest on hypotheses that are not premises. If the horizon count is taken to be a whole number, as the stored definition of the modes suggests and no stored statement says, $N$ is free on a discrete set.

What is proved concerns the listed relations. That the list is complete is argued on the audit, whose reach is this: the formulas of the table, of the relations with a sum, the record values and the seven that fail or are conventions were read one by one in their unique forms; 788 further formulas (the field equation with a free source, formulas in $\Lambda$ or $H$ alone, other uses of the letters) were sorted by heuristic rules and not read one by one; 13 of the 74 postulates were read in full. Relations in words alone, proofs, and joint consequences that no stored statement writes are not covered, and one joint consequence, the vacuum value as a source, was missed by the audit and found by the result filed alongside.

## lay
The theory has one enormous number it does not explain: the ratio of the Planck mass to the scale set by the cosmological constant, about ten to the sixty-one. An earlier entry argued, from a search by keyword, that nothing in the theory's stored results secretly fixes it. This entry redoes that with a script that lists every place in the stored texts where the relevant symbols appear, and every formula there, so that the claim has a definite scope.

From that list comes a table of thirty-one formulas in which the big number appears. A whole family of toy universes is then written down (which, like the earlier toy models, have a Higgs-like particle exactly as heavy as the Z, which observation excludes), identical in the strength of gravity, in the constant that sets the weak scale, in every coupling and in the heavy neutrino scale, and differing only in the cosmological constant. Every formula of the table holds in every member, and the big number is different in each. Three members are worked out exactly. The quantities that move with the big number are the ones the table says must: the entropy of the cosmic horizon, the count of its modes, and every mass measured in Hubble units.

Three stored formulas would have fixed the number. Each is already recorded as ruled out by observation, as a failed attempt, or as depending on assumptions the theory does not make. One caveat is spelled out: the toy universes need one constant in the potential of the Higgs-like field to be chosen so that the vacuum has no energy of its own, which is the familiar cosmological-constant tuning, and only in this simplest version of the potential does one choice of that constant work for every member. Two limits on the number did turn up, a lower one here and an upper one in a companion entry, both resting on assumptions the theory does not make. And the list covers formulas, not every sentence, and most of the formulas outside the table were sorted by rule and not read one at a time: that nothing among the audited formulas fixes the number is an argued conclusion with those stated limits, and a companion entry found one relevant consequence that the list missed.

## one-liner
A mechanical audit of every stored text containing $\Lambda$, $H$, $G$, $M_{P}$, $N$ or a horizon count (748 of 2477 entities, all 74 postulates, 1685 formulas) yields a table of 31 monomial relations, all of which hold on a family of de Sitter fields with the pure D-term rung vacuum on which $N$, the level $\xi G$ and the Majorana scale vary independently (exponent matrix of rank 28 in 38 quantities; three exact models), given that one constant makes the vacuum source-free (one constant for every $H$ only in the pure D-term branch, which the record excludes); three stored formulas fail the rescaling and each is stored as excluded, failed or conditional; that no stored formula fixes $N$ is proved for the listed relations and argued for the other audited formal-level formulas (proofs, statements in words and joint consequences not covered); the two bounds found rest on hypotheses that are not premises.
