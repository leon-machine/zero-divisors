---
id: synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field
kind: claim
version: 1
title: 'Curvature couplings of the linear rung field and its normal pair as a gravitational scalar'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, symmetry-breaking]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to derive that the pair is the only gravitational variable or to show the clause independent by a model built from the series' own objects)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - synthesis.first-order-field-with-one-scalar-mixing-in-two-frames@1
  - synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum@5
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_invariant_quadratic_forms_of_the_rung_summand_are_four
- kind: check
  ref: check.py::check_gradient_of_the_coupling_at_the_family_point_has_three_directions
- kind: check
  ref: check.py::check_pure_d_term_leaves_the_normal_pair_without_a_mass_and_the_cone_removes_it
- kind: check
  ref: check.py::check_system_with_the_rung_scalars_is_symmetric_and_its_null_kernel_counts_the_massless_ones
- kind: check
  ref: check.py::check_exchange_between_conserved_sources_gains_a_trace_term
- kind: check
  ref: check.py::check_null_momentum_residue_holds_the_massless_mixings_of_the_pure_d_term
lineage:
  motivated_by:
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.first-order-field-with-one-scalar-mixing-in-two-frames
  - synthesis.premise-canonical-pair-on-the-two-null-directions
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, on its attack item of 30 November 2026 (second run):
    derive that the pair of gauge fields is the only gravitational variable, equivalently that conserved
    sources exchange no state at null momentum besides the two free directions of Premise (TT), or show the
    clause independent. The stored independence models (model A of the four-models result and the two-frame
    result) add a scalar from outside; the question here is whether a field the store already holds is such
    a scalar. It is, on stated conditions, and the result is meant as that negative statement. Three stored
    facts are put together. First, the store carries the curvature coupling of the rung field as one number
    per real scalar (the open datum xi_R), which is a multiple of the invariant N; but the invariant real
    quadratic forms of the rung summand are four, N, m, Re Q and Im Q (clause (i)), so the invariant
    curvature couplings are a four-parameter family, and the store fixes none of the four. Second, at the
    physical family point Re Q and Im Q are linear in the normal pair (stored: the normal pair is the pair
    of directions that change Q at first order), so the couplings to Re Q and Im Q mix the normal pair with
    the first-order field (clause (ii)). Third, the stored linear-field result states that for the pure
    D-term the normal pair is massless. Hence in the pure D-term linear field with a curvature coupling to
    Re Q or Im Q the exchange between conserved sources at null momentum has a third term, with an exact
    coefficient (clause (vi)): the stored model A realised by the series' own field. What is proved:
    clauses (i) to (vi), each an identity of the stored rung invariants or of the first-order maps at a
    momentum, checked exactly. What is assumed and named: hypothesis (M), the form of the first-order
    system of several scalars with curvature coupling function F about a constant value (the stored
    two-frame system for each real direction, with f0 = 1 - F and mixings half the gradient of F); it is
    the identification that the stored two-frame Reading argues from the standard action (from memory),
    taken here as the definition of the model; and hypothesis (V), that the potential vanishes at the
    family point (a constant added to the potential, an invariant of the allowed kind). What is NOT shown:
    that the series' field is massless beyond tree level (no symmetry of the pure D-term protects the
    normal pair, so a loop mass is expected; argued, not computed); that the couplings to Re Q and Im Q are
    nonzero (they are open data, as xi_R is); anything beyond first order. What removes the model, each a
    statement the store does not hold as a premise: the constrained field (on the cone Q = 0 or the lift
    locus the normal pair is absent, clause (iii)); vanishing couplings to Re Q and Im Q (clause (i); a tuning, since
    the phase of alpha alone that would force it is broken by the stored family couplings, see below); a mass for both directions of the
    normal pair (free data of the stored potential). Kill conditions registered before computing and their
    outcome: that the counter-model needs an object not among the series' objects (did not fire: the linear
    rung field, its stored invariants and D-term, and a curvature coupling of the kind the store carries);
    that the gradient of every invariant quadratic vanishes on the massless directions (did not fire); that
    the massless directions are gauge or removed by the vacuum condition (did not fire); that the exchange
    at null momentum stays the stored bilinear (did not fire unless both couplings vanish). Candour on
    physics: the model is not offered as physics. The stored D-term result excludes the pure D-term at tree
    level against the measured masses, a neutral scalar without a mass and with Yukawa couplings is
    excluded by observation, and for the weak-scale value in units of the reduced Planck mass the
    coefficient is of order 1e-32 times the squared couplings. The point is logical. Under (M) and (V), at tree
    level and first order, the model meets Premise (TT) and the stored first-order results pinned here, so
    these do not imply the clause; that no other stored premise excludes it is argued, not checked. The pure
    D-term it uses is excluded by a stored result against the measured masses (the stored D-term result,
    clause (3)), so the model is a member of the stored family of actions and not of the part of it that
    the store keeps as physical. The object that shows it is one of the series' own. Beyond tree level
    (reported by a companion result of the same session,
    synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings, not a premise
    here, no edge declared): the one-loop terms move the action off the pure D-term surface, and the number
    that runs is the mean squared mass of the normal pair in units of 4N*, with slope
    (2 M_W^4 + M_Z^4)/(pi^2 v^2) per unit logarithm of the scale from the gauge and scalar loops (leading
    logarithm; finite parts and the pole mass not computed). So the normal pair is without a mass at one
    scale at most and the counter-model is a tree-level one: it needs one renormalised number tuned for
    each member of the pair. The same result finds that with both family couplings present the phase of
    alpha alone is not a symmetry of the stored content, so the vanishing of the couplings to Re Q and Im Q
    would be a tuning and not a symmetry statement. A second companion result,
    synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole (not a
    premise here, no edge declared), derives the system of hypothesis (M) from one symmetric form,
    displacement invariance and at most two derivatives, for a general kinetic matrix and mass matrix;
    clauses (iv) to (vi) here are its case of a unit kinetic matrix and diagonal masses, its coefficient at
    null momentum equals beta_0 here, and its criterion (no third state exactly when the mixing vector lies
    in the range of the mass matrix) is what clause (vi) shows on the rung field. Kept here beyond that
    result: clauses (i) to (iii), the shells, the bound on beta_0 and the model. Notation: zeta here is the
    level of the D-term (the stored letter), not a kinetic matrix; beta_0 is -1/6 of the beta of the stored
    model A, so 0 <= beta_0 < 1/6 is the stored -1 < beta <= 0; with both family couplings the kinetic form
    is not the unit one and clauses (iv) to (vi) do not cover that case. Decisions for the
    maintainer: (1) whether the open datum xi_R of the stored induced-gravity results is to be restated as
    four numbers (the couplings to N, m, Re Q, Im Q), of which the stored weights 1 - 6 xi_R use the first
    only; (2) whether the clause is to be recorded for the constrained rung field (where it holds at null
    momentum whatever the couplings, the one mixing scalar having a mass) or for the linear field (where it
    needs the mixing vector to lie in the range of the mass matrix: masses for the normal pair, or vanishing
    couplings to Re Q and Im Q); (3)
    whether the stored note that records the rung field as the elementary linear field is to carry this
    consequence; (4) no assumes edge is declared. Prior art, not premises, from memory and not read: Brans
    and Dicke 1961 for a scalar beside the field; the general curvature coupling matrix of a scalar
    multiplet is standard in the literature on Higgs inflation with two doublets. No novelty is claimed
    beyond the statement for the series' field. Ledger: transport-absent.
---

## formal
Units $\hbar = c = 1$ and $8\pi G = 1$. \emph{Rung side}, in the setting of \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus} and \claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum}: the linear rung field with values $c = \sum_{a}(\alpha_{a}v_{a} + \beta_{a}w_{a})$ in the complexified rung summand, coefficients in $\mathrm{span}\{1, I_{4}\}$, eight real coordinates $x_{1}, \dots, x_{8}$ (the parts of $\alpha_{1}, \alpha_{2}, \beta_{1}, \beta_{2}$ along $1$ and $I_{4}$) with kinetic term $\tfrac12\sum_{k}(\partial x_{k})^{2}$; $Q(c) = \alpha^{\mathsf T}\beta$, $\mathsf{N} = \tfrac12(|\alpha|^{2} + |\beta|^{2})$, $m = \tfrac12(|\alpha|^{2} - |\beta|^{2})$; the slot mixing $U(2)$; the D-term potential $V_{D}$; the family point $c_{0}$: $\alpha = 0$, $\beta = (-\lambda, 0)$ on the cone $Q = 0$; the \emph{normal pair}, the two directions of $\alpha_{1}$. Write $\operatorname{Re}Q$, $\operatorname{Im}Q$ for the parts of $Q$ along $1$ and $I_{4}$. \emph{Gravity side}, a gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) at first order, in the conventions of \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}: a symmetric map $h$ of the vectors of $\Cl(1,3)$, $\ip{h_{1}}{h_{2}} = \sum_{a}h_{1}(e_{a}) \cdot h_{2}(e^{a})$, the first-order curvature scalar $\mathcal{R}_{p}[h]$ and Einstein map $\mathcal{G}_{p}[h]$ at a momentum $p$, $P_{p}(a) = (a \cdot p)\,p$, $C_{p} = Q(p)\,\id - P_{p}$, conserved sources $T$ ($T(p) = 0$) and $B(T_{1}, T_{2}) = \ip{T_{1}}{T_{2}} - \tfrac12\tr T_{1}\tr T_{2}$.

\emph{Hypotheses, none a premise of the store.} A \emph{curvature coupling} is a real quadratic form $F$ on the rung summand invariant under $U(2)$. (M) \emph{The model}: about a constant value $c_{0}$ that is a critical point of the potential $V$, the first-order equations of the gravitational field and of the real fluctuations $\chi_{i}$ along orthonormal eigendirections of the Hessian of $V$ with eigenvalues $\mu_{i}$, the gauge directions left out, are
\[
f_{0}\,\mathcal{G}_{p}[h] + 2\Bigl(\sum_{i}c_{i}\chi_{i}\Bigr)C_{p} = T, \qquad (Q(p) - \mu_{i})\,\chi_{i} + c_{i}\,\mathcal{R}_{p}[h] = j_{i},
\]
with $f_{0} = 1 - F(c_{0})$ and $c_{i} = \tfrac12\,\partial_{i}F(c_{0})$: the system of \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}(i) for each direction, with the constants its Reading gives for a real scalar of curvature coupling $\xi$ ($F = \xi\phi^{2}$). The model is at tree level and first order. Here $\zeta$ is the level of the D-term and (M) names the model. (V) $V(c_{0}) = 0$ and $f_{0} > 0$; for the pure D-term $V$ is $V_{D}$ less its value at $c_{0}$, a constant, so that the flat field with the constant value $c_{0}$ solves the equations at zeroth order.

\begin{enumerate}
\item[(i)] \emph{(Four couplings; proved.)} The curvature couplings form a real space of dimension $4$: $F = 2(\xi_{N}\mathsf{N} + \xi_{m}m + \xi_{8}\operatorname{Re}Q + \xi_{9}\operatorname{Im}Q)$. A single coupling $\xi_{R}$ per real scalar is $\xi_{N} = \xi_{R}$, $\xi_{m} = \xi_{8} = \xi_{9} = 0$. The phase $\alpha \mapsto e^{\theta I_{4}}\alpha$ with $\beta$ fixed, which keeps the invariants $\mathsf{N}$, $m$, $|Q|$ of $V_{D}$, keeps $F$ exactly when $\xi_{8} = \xi_{9} = 0$.
\item[(ii)] \emph{(Three mixing directions; proved.)} At $c_{0}$, $F(c_{0}) = (\xi_{N} - \xi_{m})\lambda^{2}$ and the gradient of $F$ is $-2\lambda\,\xi_{8}$ along the $1$-part of $\alpha_{1}$, $-2\lambda\,\xi_{9}$ along its $I_{4}$-part, $-2\lambda(\xi_{N} - \xi_{m})$ along the $1$-part of $\beta_{1}$ (the neutral rung unit), and zero along the other five coordinates; it is orthogonal to the gauge orbit through $c_{0}$, which has dimension $3$. So under (M) the mixings are $c_{H'} = -\lambda\xi_{8}$, $c_{A'} = -\lambda\xi_{9}$ on the normal pair, $c_{h} = -\lambda(\xi_{N} - \xi_{m})$ on the neutral unit, none on the charged pair or the gauge directions, and $f_{0} = 1 - (\xi_{N} - \xi_{m})\lambda^{2}$.
\item[(iii)] \emph{(Where the normal pair has no mass, and where it is absent; proved.)} For the pure D-term at the level that makes $c_{0}$ critical, $(g^{2} + g'^{2})\lambda^{2} + 4g'^{2}\zeta = 0$, the Hessian of $V_{D}$ at $c_{0}$ has rank $3$ (the neutral unit at $M_{Z}^{2}$, the charged pair at $M_{W}^{2}$) and its kernel, of dimension $5$, is the gauge orbit and the normal pair (\claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum}(2)). The cone $Q = 0$ has at $c_{0}$ the tangent space $d\alpha_{1} = 0$: the constrained field has no normal pair, and on the cone, as on the lift locus, $\operatorname{Re}Q$ and $\operatorname{Im}Q$ are constants, so there $\xi_{8}$, $\xi_{9}$ only shift $f_{0}$.
\item[(iv)] \emph{(The system; proved under (M).)} For any mixings and masses the system is symmetric for the pairing $\ip{h_{1}}{h_{2}} + 2\sum_{i}\chi_{1i}\chi_{2i}$, vanishes on the displacements and has conserved values. Its kernel is the displacements off the cone and off the shells $Q(p) = \mu_{i}$, $f_{0} + 6Q(p)S_{p} = 0$ with $S_{p}$ as in (v) (dimension $4$); at null momentum it has dimension $6 + n_{0}$, with $n_{0}$ the number of scalars with $\mu_{i} = 0$: the displacements, the two free directions of \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}, and for each such scalar the pair $\chi_{i} = 1$, $h = (2c_{i}/f_{0})\,\id$.
\item[(v)] \emph{(The exchange; proved under (M).)} For conserved $T$, $T_{1}$, scalar sources zero and $Q(p)$ off zero and off the shells, with $S_{p} = \sum_{i}c_{i}^{2}/(Q(p) - \mu_{i})$,
\[
\tfrac12\ip{T_{1}}{h} = \frac{B(T_{1}, T) + \beta_{p}\tr T_{1}\tr T}{f_{0}\,Q(p)}, \qquad \beta_{p} = \frac{Q(p)\,S_{p}}{f_{0} + 6\,Q(p)\,S_{p}} ,
\]
which for one mixing scalar is the value of \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames}(iii).
\item[(vi)] \emph{(At null momentum; proved under (M), (V); a tree-level statement.)} $\beta_{p} - \beta_{0}$ is $Q(p)$ times a function regular at $Q(p) = 0$, where
\[
\beta_{0} = \frac{\sigma_{0}^{2}}{f_{0} + 6\sigma_{0}^{2}}, \qquad \sigma_{0}^{2} = \sum_{\mu_{i} = 0}c_{i}^{2}, \qquad 0 \le \beta_{0} < \tfrac16 .
\]
So the exchange between conserved sources has at null momentum the pole with residue $(B(T_{1}, T) + \beta_{0}\tr T_{1}\tr T)/f_{0}$. For the linear rung field with the pure D-term, $\sigma_{0}^{2} = \lambda^{2}(\xi_{8}^{2} + \xi_{9}^{2})$: the residue is the bilinear of the two free directions exactly when $\xi_{8} = \xi_{9} = 0$, and otherwise it is that of model A of \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}. When every mixing scalar has a mass, in particular for the constrained field with $m_{h} \neq 0$, $\beta_{0} = 0$ whatever the four couplings.
\end{enumerate}

\emph{Reading (argued).} The clause in question is that conserved sources exchange at null momentum only the two free directions of Premise (TT) (\claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}). Under (M) and (V), at tree level and first order, the model meets Premise (TT) and the stored first-order results pinned here, so these do not imply the clause; that no other stored premise excludes it is argued, not checked. The model is the linear rung field with the stored pure D-term and a curvature coupling to $\operatorname{Re}Q$ or $\operatorname{Im}Q$: it keeps the two free directions and adds a third exchanged state, and nothing stored fixes $\xi_{8}$, $\xi_{9}$ or the masses of the normal pair. The counter-model uses no object from outside the store. It is a tree-level model only and is not offered as physics: the stored D-term result excludes the pure D-term against the measured masses; no symmetry of $V_{D}$ protects the normal pair's vanishing mass, and a companion one-loop result named in the note finds that the mean squared mass of the normal pair runs with the scale already from the gauge and scalar loops, so the pair is without a mass at one scale at most (leading logarithm; not computed here); and with a mass the model has no state at null momentum and departs from the stored equation only at the range of that mass, as in clause (v) of the two-frame result. What would make the pole form of the clause hold at first order for the rung field, under (M), (V) and the hypotheses (S), (D), (L) of the classification of mixing fields, is one of: the constrained field in place of the linear one; $\xi_{8} = \xi_{9} = 0$, which is a tuning and not a symmetry statement when both family couplings of the stored content are present (they break the phase of $\alpha$ alone; companion result, named in the note); masses for both directions of the normal pair, which is the generic case beyond tree level. In one phrase: the mixing vector lies in the range of the mass matrix.

## technical
The store's routes to Einstein's equation all need one clause that none supplies: the two gauge fields are the only gravitational variable, or in its first-order form, sources that conserve their stress exchange nothing at null momentum but the two free directions of the first-order field. The stored models that show the clause independent add a scalar field from outside. This result asks whether the series already contains such a scalar, and finds that it does on stated conditions, at tree level.

The series' rung field, in its linear form, has eight real components. The store has so far given it one curvature coupling, the same for each component. But the symmetry of the rung field allows four quadratic invariants, not one, so there are four curvature couplings. Two of them, the couplings to the two parts of the rung square $Q$, are linear at the vacuum in exactly the two components the store calls the normal pair, and so they mix the normal pair with the first-order gravitational field. The stored spectrum says that with the pure D-term potential the normal pair has no mass. Put together: in that case conserved sources exchange a third state at null momentum, coupled to the traces of their stresses with an exact coefficient $\sigma_{0}^{2}/(f_{0} + 6\sigma_{0}^{2})$, between $0$ and $\tfrac16$. This is the stored scalar-admixture model, now made from a stored field.

The result is a statement of independence, not physics. The pure D-term is already excluded at tree level by the stored masses, a massless neutral scalar with Yukawa couplings is excluded by observation, nothing protects the vanishing mass against loops (a companion one-loop result finds that it runs, so the model holds at tree level only), and the size of the effect for the weak scale is of order $10^{-32}$. With a mass the third state is gone from null momentum. The constrained form of the rung field has no normal pair at all, and there the clause holds at null momentum whatever the couplings. So, at first order and in its pole form, the clause for the rung field is decided by three data the store leaves open: linear or constrained field, the two couplings, and the masses of the normal pair.

Hypothesis (M), the form of the mixed system for a scalar with a curvature coupling, is the stored two-frame system with the constants its Reading gives; it is taken here as the definition of the model.

Ledger: transport-absent. Standard scalar-tensor theory of a multiplet at first order, applied to the series' field with exact checks.

## lay
Einstein's theory says gravity is one field and nothing else. The series has tried to derive that and keeps meeting the same missing step: a proof that no second field shares the work of gravity. Earlier results showed the step cannot be proved from general principles by inventing a second field and checking that nothing forbids it.

This result shows something sharper: no new field is needed, only two coupling numbers that the series has not fixed. One of the series' own fields, the one that gives particles their masses, has two components that could do it. This uses the standard form of how such a field couples to gravity at the simplest level, recalled and taken as the model's definition, not derived in the series. Whether they do depends on three things the series has not fixed: which of two forms of that field is the true one, whether two particular numbers (how strongly those components feel the gravitational field strength) are zero, and whether those components have a mass. In the simplest stored version they have no mass, at the simplest level of approximation only (the next level of approximation gives them one), and then, if the two numbers are not zero, gravity would have a third kind of wave besides the usual two.

Nobody should expect this in nature: the simplest version is already ruled out by measured masses, and the effect would be immeasurably small. The value of the result is that it names what has to be settled about this one field, at the simplest level, before that step can hold for it.

## one-liner
At tree level, under the first-order model (M) with $V(c_{0}) = 0$, $f_{0} > 0$ (V): the linear rung field has four invariant curvature couplings, $F = 2(\xi_{N}\mathsf{N} + \xi_{m}m + \xi_{8}\operatorname{Re}Q + \xi_{9}\operatorname{Im}Q)$; at the family point $\xi_{8}$, $\xi_{9}$ mix the normal pair with the first-order field, and for the pure D-term, where the normal pair has no mass, conserved sources exchange at null momentum $(B(T_{1}, T) + \beta_{0}\tr T_{1}\tr T)/f_{0}$ with $\beta_{0} = \sigma_{0}^{2}/(f_{0} + 6\sigma_{0}^{2})$, $\sigma_{0}^{2} = \lambda^{2}(\xi_{8}^{2} + \xi_{9}^{2})$; the constrained field has no such state.
