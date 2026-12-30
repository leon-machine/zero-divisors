---
id: synthesis.first-order-field-with-one-scalar-mixing-in-two-frames
kind: claim
version: 1
title: 'The first-order field mixed with one scalar: one line of mixings and two frames'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields]
proposed_by:
  kind: ai
  session: 2026-11-30-einstein-routes
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to derive the field equations by three named routes and to test each against a counter-model or a circularity)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-einstein-routes
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators@1
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_mixings_of_a_scalar_with_the_field_form_one_line
- kind: check
  ref: check.py::check_system_is_symmetric_conserved_and_keeps_the_two_free_directions
- kind: check
  ref: check.py::check_change_of_frame_removes_the_mixing_and_the_exchange
- kind: check
  ref: check.py::check_without_a_mass_the_first_frame_is_the_stored_scalar_admixture
- kind: check
  ref: check.py::check_with_a_mass_the_first_frame_is_a_fourth_order_equation
- kind: check
  ref: check.py::check_velocities_of_the_field_and_the_scalar_are_mixed_in_the_first_frame
- kind: check
  ref: check.py::check_scalar_part_at_the_conformal_value_is_unchanged_by_a_change_of_scale
lineage:
  motivated_by:
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
  - synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Wording only, version kept: one phrase of the technical level. The rung field''s coupling to the curvature was an open datum when this result was written; by Leon Butler''s decision of 30 December 2026 its stored reading is the conformal point (the four-couplings result, version 2), a reading adopted by decision and not a derivation. The sentences of the note below that call it an open datum describe the store before that date. No clause is affected.'
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, as the test of one question put to every candidate
    principle for the source clause: does a second gravitational variable, a scalar such as the stored rung
    field with its open curvature coupling, give a theory that meets the principle and is not Einstein's?
    The answer at first order is exact and has two halves. There is one line of mixings of a scalar with the
    first-order field (clause (i)), so the model is not a choice; and the mixing is removed by a change of
    frame (clause (iii)), after which the first-order equation is the stored one with the stored source and
    the scalar is coupled to the trace of the other matter's stress. So the model is a counter-model to the
    two conditions of the stored field-equation result only when the frame is fixed beforehand, by requiring
    that the matter respond through the stored response alone, with no coupling of its trace to a scalar. In
    the first frame it is the stored model A without a mass (clause (iv)). With a mass it has the operator
    form of the stored model C with a coefficient that depends on the momentum, and a different strength of
    the added static term (clause (v)): model A is such a field without a mass, model C itself is the
    auxiliary case z = 0 (a scalar block that is a constant), which hypothesis (N) excludes and clause (v)
    states apart; a propagating scalar with a mass gives model C's form with the strength
    2 c^2/(z f0 + 6 c^2) in place of model C's 1/3. The sign convention of mu is that of the stored model C
    (mu > 0 gives the added static term of the same sign as the stored exchange). Kill conditions registered before computing and their
    outcome: that the model is a relabelling of the stored first-order equation with the matter responding
    through the stored response alone (fired in part: it is a relabelling, and the matter then responds to
    the scalar as well, through its trace); that a stored result forces the curvature coupling to vanish
    (did not fire: the store holds it as an open datum, takes minimal coupling as a named hypothesis in the
    de Sitter rate result, and records the value 1/6 for the attachment's helicity-zero module); that the
    departure vanishes below the scalar's mass (fired: with a mass the model does not test a statement made
    below a scale, and without a mass it does). What is proved: clauses (i) to (vii), each an identity of
    the first-order maps at a momentum, checked exactly. What is argued: the identification in the Reading
    of the constants with a scalar of curvature coupling xi and vacuum value v (f0 = 1 - xi v^2, c = xi v,
    z = 1 in units 8 pi G = 1), which rests on the standard action of such a scalar, from memory; clause
    (vii) proves it at the conformal value 1/6 for the scalar's own part, and the stored induced-gravity
    result has the same shift of the constant, its tree term -8 pi xi_R v^2. Scope: first order about the
    flat field and a constant value of the scalar, one scalar, at most two derivatives; nothing is claimed
    beyond first order, where the change of frame is a change of scale of the frame field by a function of
    the scalar (standard, from memory, not proved here). Sizes for the stored content, argued and not in
    the check: with v the weak-scale value and the reduced Planck mass as unit, c^2 is about xi_R^2 times
    1.0e-32, so beta is about -6e-32 xi_R^2 and the range of the added term is the inverse mass of the
    fluctuation; nothing here is observable, and the point is logical. A result on path independence with
    one generator was filed in the same session
    (synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free);
    it states in canonical form that a scalar second variable coupled to the trace of the stress passes its
    test; it is not a premise here and no edge is declared; clause (vi) here says what its hypothesis of no
    coupling to the field's momentum excludes. Decisions for the maintainer: (1) whether the open-problem
    record states the two clauses for a named frame (the frame of the stored definition, in which the
    stored matter is coupled) or up to a change of frame by the matter's scalars, since clause (iii) shows
    the two readings differ exactly when a scalar with a vacuum value has a curvature coupling; (2) whether
    the curvature coupling of the rung field is to be fixed by a premise (the value zero makes the stored
    frame the one of clause (iii); the value 1/6 does not), which is the open datum xi_R of the
    induced-gravity results; (3) whether the stored model A and model C are to cite clauses (iv) and (v)
    here (model A as a scalar without a mass, model C as the auxiliary case), and whether (N) is to be
    relaxed to admit z = 0 so that model C lies inside the hypotheses; (4) whether hypothesis (LOC2) of the stored closure result is
    to say that it excludes a curvature coupling of the matter's scalars in the frame in which it is
    stated (clause (vi)). Prior art, not premises, all from memory and not read: C. Brans and R. H. Dicke,
    1961, for a scalar beside the field; R. H. Dicke, 1962, for the change of units that removes the
    mixing (a later review, arXiv:1108.2911, read in summary on 30 November 2026, credits that paper with
    the second form of the theory); the improved stress of a scalar with curvature coupling 1/6 (Callan,
    Coleman and Jackiw, 1970). No novelty is claimed for any clause; what is new to the store is the
    statement at a momentum in the series' variables, the classification of the mixing, and the placing of
    the stored models A and C and of the open datum against it. Ledger: transport-absent.
---

## formal
Units $\hbar = c = 1$ and $8\pi G = 1$; $\Cl(1,3)$ with frame $e_{0}, \dots, e_{3}$, $Q(e_{0}) = 1$, $Q(e_{j}) = -1$; a gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) at first order, in the conventions of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}: a symmetric linear map $h$ of the vectors, $\ip{h_{1}}{h_{2}} = \sum_{a} h_{1}(e_{a}) \cdot h_{2}(e^{a})$, the stored first-order curvature at a momentum $p$ with scalar $\mathcal{R}_{p}[h]$ and Einstein map $\mathcal{G}_{p}[h]$, the displacements $\Delta_{p}[\xi](a) = (a \cdot p)\,\xi + (a \cdot \xi)\,p$, $P_{p}(a) = (a \cdot p)\,p$, and $C_{p} = Q(p)\,\id - P_{p}$. A conserved source at $p$ is a symmetric map $T$ with $T(p) = 0$; $B(T_{1}, T_{2}) = \ip{T_{1}}{T_{2}} - \tfrac12\tr T_{1}\tr T_{2}$; the stored first-order equation is $\mathcal{G}_{p}[h] = T$ and the stored response of matter to $h$ is $-\tfrac12\ip{h}{T}$ (Theorem \claimref{synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel}(v)).

\emph{Hypotheses, none a premise of the store.} Beside $h$ there is one scalar $\chi$ with a scalar source $j$. (S) \emph{One form}: the first-order equations are $M_{p}(h, \chi) = (T, j)$ for a linear map $M_{p}$ that is symmetric for the pairing $\ip{h_{1}}{h_{2}} + 2\chi_{1}\chi_{2}$. (D) $M_{p}$ vanishes on $(\Delta_{p}[\xi], 0)$ for every $\xi$. (L) The blocks of $M_{p}$ are covariant under the rotors and of degree at most two in $p$; the block from $h$ to maps is $f_{0}\,\mathcal{G}_{p}$ with a number $f_{0} \neq 0$ (this block is assumed, not classified). (N) The numbers $z$ and $\zeta = z + 6c^{2}/f_{0}$ below are not zero.

\begin{enumerate}
\item[(i)] \emph{(One line of mixings; proved. The statement classifies the mixing block only; the block from $h$ to maps is assumed in (L).)} Under (S), (D), (L) there are numbers $c$, $z$, $m^{2}$ with
\[
M_{p}(h, \chi) = \bigl(f_{0}\,\mathcal{G}_{p}[h] + 2c\,C_{p}\,\chi,\ \ z\,(Q(p) - m^{2})\,\chi + c\,\mathcal{R}_{p}[h]\bigr), \qquad \mathcal{R}_{p}[h] = \ip{h}{C_{p}} .
\]
Among the maps $a_{0}\,\id + a_{1}Q(p)\,\id + a_{2}P_{p}$ those that annihilate $p$ at every $p$ are the multiples of $C_{p}$.
\item[(ii)] \emph{(What the system keeps; proved.)} The values of the first component are conserved. Off the cone and off the shell $\zeta\,Q(p) = z\,m^{2}$ the kernel of $M_{p}$ is the displacements, of dimension $4$; on that shell it has dimension $5$; at null momentum it is the displacements and the two free directions of the stored theorem with $\chi = 0$, of dimension $6$ ($7$ when $m^{2} = 0$, where $\chi$ is free).
\item[(iii)] \emph{(Two frames; proved.)} With $h = h' + (2c/f_{0})\,\chi\,\id$ the system is
\[
f_{0}\,\mathcal{G}_{p}[h'] = T, \qquad (\zeta\,Q(p) - z\,m^{2})\,\chi = j + \frac{c}{f_{0}}\tr T ,
\]
the stored first-order equation for $h'$ with constant $1/f_{0}$ and source $T$ alone, and a scalar whose source holds the trace of $T$. The response of a second source is $-\tfrac12\ip{h}{T_{1}} = -\tfrac12\ip{h'}{T_{1}} - (c/f_{0})\,\chi\tr T_{1}$. For $j = 0$ the exchange is
\[
\tfrac12\ip{T_{1}}{h} = \frac{B(T_{1}, T) + \beta_{p}\tr T_{1}\tr T}{f_{0}\,Q(p)}, \qquad \beta_{p} = \frac{c^{2}}{f_{0}\,\zeta}\;\frac{Q(p)}{Q(p) - z\,m^{2}/\zeta} .
\]
\item[(iv)] \emph{(Without a mass; proved.)} For $m^{2} = 0$ and $j = 0$ the field $h$ solves $f_{0}\,\mathcal{G}_{p}[h] = T + \tfrac{\beta}{3}\tr T\,(\id - P_{p}/Q(p))$ with $\beta = -6c^{2}/(z f_{0} + 6c^{2})$: model A of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}. If $c \neq 0$ and $z f_{0} > 0$ then $-1 < \beta < 0$; $\beta \le -1$ or $\beta > 0$ needs $z f_{0} \le 0$; by (vi) the scalar has positive energy relative to the field exactly when $f_{0}\zeta > 0$, that is $\beta < 0$.
\item[(v)] \emph{(With a mass; proved.)} With $\chi$ eliminated, $z f_{0}(Q(p) - m^{2})\,\mathcal{G}_{p}[h] - 2c^{2}\,C_{p}\,\mathcal{R}_{p}[h] = z(Q(p) - m^{2})\,T - 2c\,C_{p}\,j$, of fourth order; for $j = 0$ it is $\mathcal{G}_{p}[h] + \mu_{p}\,C_{p}\,\mathcal{R}_{p}[h] = T/f_{0}$ with $\mu_{p} = 2c^{2}/(z f_{0}(m^{2} - Q(p)))$, the operator form of model C of that theorem with a coefficient depending on $Q(p)$, and $1/(3\mu_{p}) = Q(p)$ exactly on the shell of (ii). It is not model C: by (iii) two bodies at rest have the stored exchange times $(1/f_{0})\bigl(1 + \tfrac{2c^{2}}{z f_{0} + 6c^{2}}\,\tfrac{Q(p)}{Q(p) - z m^{2}/\zeta}\bigr)$, a term of strength $2c^{2}/(z f_{0} + 6c^{2})$, which lies strictly between $0$ and $\tfrac13$ when $c \neq 0$ and $z f_{0} > 0$, against the strength $\tfrac13$ of model C. \emph{Outside (N):} for $z = 0$ and the scalar block a constant $-w \neq 0$ (an auxiliary scalar), eliminating $\chi$ gives exactly model C, $\mathcal{G}_{p}[h] + \mu\,C_{p}\,\mathcal{R}_{p}[h] = T/f_{0}$ with the constant $\mu = 2c^{2}/(f_{0}w)$ and the static factor $(1/f_{0})(1 + \tfrac13 Q(p)/(Q(p) - 1/(3\mu)))$.
\item[(vi)] \emph{(Velocities; proved.)} At $p = e_{0}$ the components of $h$ along $e_{0}$ drop out and the form $\ip{h}{M(h, \chi)_{1}} + 2\chi\,M(h, \chi)_{2}$ restricted to $h = s\,\sigma$, $\sigma = \id - P_{e_{0}}$, is $-3f_{0}s^{2} + 12c\,s\chi + 2z\chi^{2}$, of determinant $-6(z f_{0} + 6c^{2})$; the inverse form has the cross entry $c/(z f_{0} + 6c^{2})$, and in the variables $(h', \chi)$ none.
\item[(vii)] \emph{(The conformal value; proved.)} For $v \neq 0$, $M_{p}$ vanishes on $(2\,\id, -v)$ at every $p$ exactly when $m^{2} = 0$, $f_{0} = -c\,v$ and $c = z\,v/6$; for $z = 1$ that is $f_{0} = -\xi v^{2}$, $c = \xi v$ with $\xi = \tfrac16$.
\end{enumerate}

\emph{Reading (argued).} For a real scalar of curvature coupling $\xi$ whose value is $v$ and whose fluctuation is $\chi$, beside the Einstein term, the constants are $f_{0} = 1 - \xi v^{2}$, $c = \xi v$, $z = 1$ (the standard action, from memory; (vii) proves the scalar's own part at $\xi = \tfrac16$, and $f_{0}$ is the stored tree term of \claimref{synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off}). Then (iii) says: in the frame in which the scalar has a curvature coupling the field equation is not the stored one with the matter's stress as its source, the source holding $\beta_{p}$ times a scalar part; in the frame $h'$ it is, and the other matter responds to the scalar through its trace. Hypothesis (S) holds in both frames, so one form for field and matter does not select the frame. Model A is thus a scalar without a mass and model C an auxiliary scalar; a propagating scalar with a mass lies between them. Whether the system is a model against the two conditions of Theorem \claimref{synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins} depends on which frame those conditions are stated in; they are frame-relative when a scalar with a vacuum value has a curvature coupling, and by (vi) the frame of the coupling is the one in which the matter's energy holds the field's momentum.

## technical
The store's routes to Einstein's equation leave two clauses underived: that the whole stress of matter is the source, and that the equation has at most two derivatives and involves no further field. A natural test of any principle offered for the first clause is a second gravitational variable, a scalar, as in the theories of Brans and Dicke. The series has a candidate of its own: the rung field, whose coupling to the curvature was an open datum until 30 December 2026 (since Leon Butler's decision of that date it is read at the conformal point; a reading, not a derivation).

This result works the test out at first order, exactly. Taking the field's own block to be the stored one (this is assumed; only the mixing is classified), a scalar can mix with the first-order field in one way only if the mixing is to respect displacements, come from one quadratic form and have at most two derivatives: through the scalar of the curvature. The mixed system has three constants beside the mass. It keeps everything the stored first-order results use: conserved values, the four displacement directions, the two free directions at null momentum.

The mixing can be removed. Shifting the field by a multiple of the scalar times the identity gives the stored first-order equation, with the other matter's stress as its only source and a rescaled constant, and a scalar that is sourced by the trace of that stress. So the same system has two descriptions. In the first, matter responds only to the field, and the field's source is the stress plus a scalar part: without a mass this is the stored model A, with $\beta < 0$ exactly when the scalar has positive energy in the second frame ($f_{0}\zeta = z f_{0} + 6c^{2} > 0$), and $-1 < \beta < 0$ when moreover $z f_{0} > 0$ ($\beta \le -1$, still a scalar of positive energy, is $z f_{0} \le 0$); with a mass it is a fourth-order equation of the operator form of the stored model C, which it equals exactly only for an auxiliary scalar ($z = 0$, outside the hypotheses here): for a propagating scalar the coefficient depends on the momentum and the added static term has the strength $2c^{2}/(z f_{0} + 6c^{2})$, below model C's one third when $z f_{0} > 0$. In the second, the field equation is the stored one and matter also responds to a scalar through its trace.

Two consequences. First, the clauses "the whole stress is the source" and "nothing but the curvature" are not statements about the field alone: they hold in one frame and fail in the other, and a principle that holds in both (one quadratic form does) cannot derive them for a named frame. Fixing the frame takes a further statement, for instance that matter responds through the stored response alone, or that the scalar's curvature coupling vanishes in the frame of the stored definition. Second, in the frame of the coupling the velocities of the field and of the scalar are mixed, so the matter's energy contains the field's momentum; that frame is outside the stored closure result's hypothesis on the terms admitted.

The identification with a scalar of curvature coupling $\xi$ and value $v$ is argued from the standard action; it is proved here for the scalar's own part at $\xi = \tfrac16$, where the system must be unchanged by a change of scale, and it agrees with the stored shift of the constant. For the stored content the effect is of order $10^{-32}\xi_{R}^{2}$ and of the range of the fluctuation's inverse mass: not observable. The result is about what can be derived, not about what can be measured.

Ledger: transport-absent. Standard scalar-tensor theory at first order, stated in the series' variables with exact checks.

## lay
Einstein's theory says that gravity is one field and that everything with energy is its source. A well-known rival idea adds a second ingredient to gravity, a field with a single value at each point, which stretches or shrinks all lengths a little. The series contains a field that could play this part, and it has never decided whether that field is tied to the bending of space or not.

This result works out, in the simplest setting, what happens if it is. Two things turn out to be true together. Looked at one way, gravity then does not obey Einstein's law: bodies attract a little more than they should, either at all distances or only at short range, depending on whether the extra field has a mass. Looked at another way, by changing what is called "the gravitational field" to absorb the extra ingredient, Einstein's law holds exactly at this order, and instead ordinary matter feels a small extra force from the extra field.

These are the same world described twice. So the question "does gravity obey Einstein's law here?" has no answer until one says which description counts as gravity. That matters for the series' search for a derivation of Einstein's law: an argument that works equally in both descriptions cannot prove the law in one of them. Something has to pick the description, and the result says what would: a statement that matter feels gravity in the plainest way and feels no such extra force.

For the series' actual field the effect is far too small to measure. The point is one of logic: it shows where an assumption is hiding.

## one-liner
Under one quadratic form (S), displacement invariance (D) and at most two derivatives with the field's own block the stored one (L), a scalar $\chi$ mixes with the first-order field in one way, $M_{p}(h, \chi) = (f_{0}\mathcal{G}_{p}[h] + 2c\,C_{p}\chi,\ z(Q(p) - m^{2})\chi + c\,\mathcal{R}_{p}[h])$ with $C_{p} = Q(p)\,\id - P_{p}$; the change of frame $h = h' + (2c/f_{0})\chi\,\id$ turns it into the stored equation $f_{0}\mathcal{G}_{p}[h'] = T$ with a scalar sourced by $\tr T$, so in the first frame the exchange is $(B(T_{1}, T) + \beta_{p}\tr T_{1}\tr T)/(f_{0}Q(p))$, the stored model A with $\beta = -6c^{2}/(z f_{0} + 6c^{2})$ without a mass and the operator form of the stored model C with a mass (model C exactly only at $z = 0$, outside (N); otherwise the static strength is $2c^{2}/(z f_{0} + 6c^{2})$, not $\tfrac13$), and in the first frame the velocities of field and scalar are mixed (cross entry $c/(z f_{0} + 6c^{2})$); for a scalar of curvature coupling $\xi$ and value $v$ (argued; proved at $\xi = \tfrac16$ for its own part) $f_{0} = 1 - \xi v^{2}$, $c = \xi v$, so the two clauses of the field-equation result are frame-relative when such a scalar exists.
