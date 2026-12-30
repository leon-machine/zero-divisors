---
id: synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms
kind: claim
version: 2
title: 'The bound on derivatives as a low-energy statement: first-order family and its logarithms'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, undetermined-input]
proposed_by:
  kind: ai
  session: 2026-11-30-einstein-routes
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to derive the field equations, and the choice of the low-energy reading of the bound on derivatives as one of three routes)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-einstein-routes
- name: Leon Butler
  role: 'direction and decision: the conformal point is the stored reading of the rung doublets'' curvature couplings (30 December 2026)'
  version: 2
- name: Claude Fable 5.2
  role: 'drafting of version 2: the figures of clause (b) of the Reading given at both readings of the doublets'' coupling; at the conformal point the bound on c_R is 0 and the matching cut-off is not supplied by the content'
  version: 2
  source: 'maintainer pass of 2026-12-30 (run 2026-12-30-decidable)'
amendments:
- version: 2
  kind: restatement
  defect: 'clause (b) of the Reading took as its cut-off the matching value of the stored induced-gravity result, which is the value for the induced coefficient B = 8 at the doublets'' coupling 0, and gave its figures (the bound 0.1 on c_R, a mass bound of a third of the reduced Planck mass for models of type C) without saying what they are at the conformal point, the stored reading since Leon Butler''s decision of 30 December 2026: there the slope of c_R vanishes, the naturalness hypothesis allows no constant, the bound is 0, such models are excluded at every finite mass, and B = 0 so the content supplies no cut-off'
review: draft
outside_ga:
  kind: imported
  why: clause (v) uses the heat-kernel coefficient of a stored Fact and the Fourier transform of ln|k|^2 in three dimensions
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  - synthesis.imported-heat-kernel-coefficients-and-background-field-gauge@2
  - synthesis.imported-sakharov-induced-gravity-coefficients@2
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  - synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_local_conserved_first_order_operators_are_spanned_by_two_families
- kind: check
  ref: check.py::check_exchange_of_every_member_has_einsteins_pole
- kind: check
  ref: check.py::check_signs_of_the_massive_modes
- kind: check
  ref: check.py::check_two_curvature_squares_at_first_order
- kind: check
  ref: check.py::check_logarithmic_weights_of_the_stored_content_and_the_long_range_coefficient
- kind: check
  ref: check.py::check_scaling_of_the_four_stored_models_with_the_momentum
- kind: check
  ref: check.py::check_sign_of_the_model_c_coefficient_against_the_free_anomaly_coefficient
lineage:
  motivated_by:
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins
  - synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off
  - synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Version 1 -> 2, after Leon Butler''s decision of 30 December 2026 (the stored reading of the rung doublets'' curvature couplings is the conformal point; the four-couplings result, version 2). Clauses (i) to (vi) are stated for every value of the coupling and do not change. Clause (b) of the Reading now gives its figures at both readings. At the coupling 0, stored until that date: as before, the bound 0.1 on c_R, both roots above a tenth of the squared reduced Planck mass, and the cut-off (3 pi/2) M_P^2 that matches Newton''s constant at B = 8. At the conformal point: the slope s_R is zero, so hypothesis (Nat) as worded allows no constant c_R^0 at this order, the bound on c_R is 0, the mode of helicity zero lies at no finite momentum and models of type C are excluded under (L) and (Nat) at every finite mass; the bound on c_W is unchanged; B = 0 on the content, so the cut-off is an assumed scale of the order of the Planck mass and the formula for the zero of a, which needs B > 0, does not apply. The long-range coefficient at the stored reading is 296/(45 pi), the first of the two values clause (v) gives. A dated paragraph at the technical level says the same. Proof and checks unchanged.'
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, on the clause its record of 30 November 2026 leaves
    underived beside the source clause: the bound on derivatives, (Q') of
    synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models. The
    result restates that clause at first order as a statement about scales and says what the stored
    content fixes of it. It derives no field equation and saves no premise: hypothesis (F) below (finite
    order) is strictly weaker than (Q') at first order and its conclusion is strictly weaker. What is derived: clause
    (i), the list of all first-order operators of finite order, which extends clause (v) of the stored
    null-plane result from degree two to every degree; clause (ii), that every member has the stored
    exchange as its pole at Q(p) = 0; clause (iii), the signs; clause (iv), the first-order form of the
    two curvature squares. What is computed from a stored Fact: the logarithmic weights of clause (v).
    What is NOT derived: the values of the two constants (they are free, stored Fact (d)); anything
    beyond first order (model D is treated by its degree only); the source clause (C'), which the
    grading by degree cannot reach, clause (vi). Hypotheses (F), (L) and (Nat) are hypotheses of this
    result, named in the statement, and not premises of the store; (N) is the stored hypothesis of the
    null-plane result. Decisions for the maintainer: (1) whether the record of the open problem states
    the derivative clause in the form of clause (ii) (a text is proposed to the maintainer);
    (2) whether (L), the statement that the logarithmic part of the one-loop functional of the matter is
    part of the gravitational functional, is recorded as the functional form of hypothesis (E) of the
    stored trace-anomaly result, which it is argued to be; (3) whether Duff and Liu's formula (reference
    DuffLiu2000) is imported as a Fact: clause (v) reproduces it from the stored coefficient a_4 and the
    first-order operators, and it is cited as prior art only; (4) the stored model C's coefficient mu is
    minus 8 pi G/3 times the free coefficient b of the stored trace-anomaly result when hypothesis (E) of
    that result holds (argued in the Reading; the signs are carried through in the check, so a mass for
    mu > 0 needs b < 0); a cross-reference between the two stored texts may be wanted. Literature, none a
    premise. Read on 30 November 2026: M. J. Duff and J. T. Liu, arXiv:hep-th/0003237 (the paper's text
    through a summarising fetch: its Eq. (1) and the formula 45 pi alpha = 12 N_1 + 3 N_{1/2} + N_0 for
    two-component fermions and real conformally coupled scalars), which clause (v) reproduces; A.
    Hindawi, B. A. Ovrut and D. Waldram, arXiv:hep-th/9509142 (the first 100000 characters of the text
    through a summarising fetch: the Lagrangian R + R^2/(6 m_0^2) - C^2/(2 m_2^2) over 2 kappa^2, the
    scalar a mode of normal sign, the spin-two partner of the opposite sign and a tachyon for one sign of
    the coefficient), which clauses (iii) and (iv) reproduce; J. F. Donoghue, arXiv:gr-qc/9405057
    (abstract only: the leading long-distance quantum corrections come from massless particles, are
    non-analytic and free of parameters), the source of the reading of the logarithms; D. J. Kapner et
    al., arXiv:hep-ph/0611184 (abstract only: the inverse-square law holds down to 56 micrometres for a
    term of gravitational strength), used for one order of magnitude in the Reading. From memory and not
    read: K. S. Stelle, Gen. Rel. Grav. 9 (1978) 353 (reference Stelle1978; the publisher's page could
    not be fetched), for the static potential with two Yukawa terms and the negative energy of the
    massive spin-two mode; K. S. Stelle, Phys. Rev. D 16 (1977) 953; G. 't Hooft and M. Veltman, 1974,
    for the one-loop curvature squares of matter; S. Park and R. P. Woodard, 2010, for the value 1/(20
    pi) of a minimal scalar, which clause (v) reproduces; N. D. Birrell and P. C. W. Davies, chapter 6,
    and M. J. Duff, arXiv:hep-th/9308075 (abstract read; it gives no coefficients), for the anomaly
    weights, which here come from the stored Fact and not from those texts; the identity for the Fourier
    transform of the logarithm used in clause (v). The contribution of loops of the gravitational field
    itself (Donoghue's full coefficient) is not treated: the store has no quantum gravitational field
    beyond the first-order pair of Premise (TT). No novelty is claimed for the physics of any clause;
    what is new to the store is the classification at every degree in its own variables, the exact
    exchange of the whole family, and the reading of its stored anomaly weights as the logarithms of the
    two first-order coefficients. Ledger: transport-absent.
---

## formal
Units $\hbar = c = 1$, $\Cl(1,3)$ with frame $e_{0}, e_{1}, e_{2}, e_{3}$, $Q(e_{0}) = 1$, $Q(e_{j}) = -1$, and the first-order gravitational field in the conventions of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints} and of Theorem \claimref{synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators} (the null-plane theorem): a symmetric linear map $h$ of the vectors, $\ip{h_{1}}{h_{2}} = \sum_{a} h_{1}(e_{a}) \cdot h_{2}(e^{a})$, the first-order curvature $\mathcal{R}_{p}[h](B) = -\tfrac12\,p \wedge h(B \cdot p)$ at a momentum $p$, its scalar $\mathcal{R}_{p}[h] = Q(p)\tr h - p \cdot h(p)$ and its Einstein map $\mathcal{G}_{p}[h]$; the displacements $\Delta_{p}[\xi](a) = (a \cdot p)\,\xi + (a \cdot \xi)\,p$; $P_{p}(a) = (a \cdot p)\,p$; for $Q(p) \neq 0$ the map $\Pi_{p} = \id - P_{p}/Q(p)$; a \emph{conserved source at} $p$ is a symmetric map $T$ with $T(p) = 0$, and $B(T_{1}, T_{2}) = \ip{T_{1}}{T_{2}} - \tfrac12\tr T_{1}\tr T_{2}$. Put
\[
\mathcal{S}_{p}[h] = \mathcal{R}_{p}[h]\,\bigl(Q(p)\,\id - P_{p}\bigr),
\]
the fourth-order map of model C of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models} (the four-models theorem), whose conditions (Q$'$) (the left side of the field equation is affine in the curvature operator and of nothing else) and (C$'$) (its source is the whole conserved stress of the matter) are used below.

\emph{Hypotheses named below, none a premise of the store.} (F) \emph{finite order}: the first-order field equation at momentum $p$ is $O_{p}[h] = 8\pi G\,S$, where $h \mapsto O_{p}[h]$ is a linear map of the symmetric maps into themselves whose entries are polynomials in the components of $p$ (a linear differential operator of finite order with constant coefficients), which commutes with the rotors, $O_{Rp\tilde R}[Rh(\tilde R\,\cdot\,R)\tilde R] = R\,O_{p}[h](\tilde R\,\cdot\,R)\,\tilde R$, vanishes on every displacement and has conserved values, $O_{p}[h](p) = 0$; $S$ is a conserved source. (N) is the hypothesis of the null-plane theorem: two bodies at rest have the stored Newtonian coupling at large distance. (L) \emph{the logarithms}: the functional of the first-order field is the stored one of clause (vi) of the null-plane theorem plus $c_{W}$ times the square of the Weyl part of the first-order curvature plus $c_{R}$ times the square of its scalar, with $c_{W} = c_{W}^{0} + s_{W}\ln(\Lambda^{2}/|Q(p)|)$ and $c_{R} = c_{R}^{0} + s_{R}\ln(\Lambda^{2}/|Q(p)|)$, where $s_{W}$, $s_{R}$ are the slopes of (v), $\Lambda$ is a cut-off and $c_{W}^{0}$, $c_{R}^{0}$ are constants. (Nat) \emph{size}: $|c_{W}^{0}|$ and $|c_{R}^{0}|$ are at most of the order of $s_{W}$ and $s_{R}$ times the logarithm of the ratio of the largest to the smallest scale considered.
\begin{enumerate}
\item[(i)] \emph{(The first-order operators of finite order; proved.)} An operator $O_{p}$ meets the conditions of (F) if and only if
\[
O_{p} = a\bigl(Q(p)\bigr)\,\mathcal{G}_{p} + b\bigl(Q(p)\bigr)\,\mathcal{S}_{p}
\]
with polynomials $a$, $b$ in one variable, which it determines. So those homogeneous of degree $2n$ in $p$ form a space of dimension one for $n = 1$, the multiples of $\mathcal{G}_{p}$, and of dimension two for $n \geq 2$, spanned by $Q(p)^{n-1}\mathcal{G}_{p}$ and $Q(p)^{n-2}\mathcal{S}_{p}$ (also computed, by exact linear algebra on the five or six covariant maps of each degree, for $n = 1, 2, 3$). Every such operator is symmetric for the pairing. For $Q(p) \neq 0$, on the conserved symmetric maps at $p$: $\mathcal{G}_{p} = \tfrac12 Q(p)$ and $\mathcal{S}_{p} = 0$ on those without trace, $\mathcal{G}_{p}[\Pi_{p}] = -Q(p)\,\Pi_{p}$ and $\mathcal{S}_{p}[\Pi_{p}] = 3Q(p)^{2}\,\Pi_{p}$; $\tr\mathcal{G}_{p}[h] = -\mathcal{R}_{p}[h]$ and $\tr\mathcal{S}_{p}[h] = 3Q(p)\,\mathcal{R}_{p}[h]$.
\item[(ii)] \emph{(The exchange and its pole; proved, given (F).)} Let $c(Q) = a(Q) - 3Q\,b(Q)$. For $Q(p) \neq 0$, $a(Q(p)) \neq 0$ and $c(Q(p)) \neq 0$ the equation of (F) with a conserved source $S$ is solved, uniquely up to a displacement, by
\[
h = 16\pi G\,\Bigl[\frac{S - \tfrac13\tr S\,\Pi_{p}}{a\,Q(p)} - \frac{\tr S\,\Pi_{p}}{6\,c\,Q(p)}\Bigr],
\]
and the exchange between conserved sources is
\[
\tfrac12\ip{T_{1}}{h[T_{2}]} = \frac{8\pi G}{Q(p)}\Bigl[\frac{\ip{T_{1}}{T_{2}} - \tfrac13\tr T_{1}\tr T_{2}}{a} - \frac{\tr T_{1}\tr T_{2}}{6\,c}\Bigr].
\]
If $a(0) \neq 0$ its pole at $Q(p) = 0$ is $8\pi G\,B(T_{1}, T_{2})/(a(0)\,Q(p))$, the stored exchange with $G/a(0)$ for $G$; (N) holds exactly when $a(0) = 1$ (with the source of (C$'$)), and then the difference from the stored exchange,
\[
8\pi G\,\Bigl[\bigl(\ip{T_{1}}{T_{2}} - \tfrac13\tr T_{1}\tr T_{2}\bigr)\,\frac{1 - a}{a\,Q(p)} - \tfrac16\tr T_{1}\tr T_{2}\,\frac{1 - c}{c\,Q(p)}\Bigr],
\]
has no pole at $Q(p) = 0$: for $a = 1 + \nu Q$ and constant $b$ it is $-8\pi G\,[\nu\,(\ip{T_{1}}{T_{2}} - \tfrac13\tr T_{1}\tr T_{2})/(1 + \nu Q(p)) + \kappa\tr T_{1}\tr T_{2}/(6(1 - \kappa Q(p)))]$, $\kappa = 3b - \nu$. So under (F), (C$'$) and (N), with no bound on the order, the first-order equation is Einstein's on its pole: the residue at null momentum and with it the coupling to the two free directions are the stored ones, and, when no root $Q_{j}$ of $a$ or $c$ is real and negative, the coupling at distances large against every $|Q_{j}|^{-1/2}$ is the stored one (a real negative root $Q_{j}$, a mode with $Q_{j} < 0$, gives the static coupling an undamped term proportional to $\cos(|Q_{j}|^{1/2}r)/r$, of the same fall-off as the stored term). For the stored model C ($a = 1$, $b = \mu$) the static coupling is the stored one times $1 - x/(3(1 - x))$, $x = 3\mu\,Q(p)$; for $|x| \leq \varepsilon < 1$ the departure is at most $\varepsilon/(3(1 - \varepsilon))$ ($\tfrac{1}{27}$ at $\varepsilon = \tfrac{1}{10}$).
\item[(iii)] \emph{(The signs of the massive modes; proved.)} For a polynomial $c$ with $c(0) = 1$ and simple real roots $Q_{j}$ the residues of $1/(Q\,c(Q))$ are $1$ at $0$ and $r_{j} = 1/(Q_{j}c'(Q_{j}))$, with $\sum_{j} r_{j} = -1$; for one root $r_{1} = -1$, and for two roots $0 < Q_{1} < Q_{2}$, $r_{1} = -Q_{2}/(Q_{2} - Q_{1}) < 0 < r_{2} = Q_{1}/(Q_{2} - Q_{1})$. Hence, in the exchange of (ii) with $a(0) = 1$: every non-constant $a$ with a real root gives a mode of helicity two whose residue has the sign opposite to that of the massless pole (negative energy, in the sense of clause (v) of the four-models theorem); a single root of $c$ gives a mode of helicity zero of residue $+\tfrac16\tr T_{1}\tr T_{2}$, the sign of the massless pole, at $Q(p) = Q_{1}$, a mass for $Q_{1} > 0$; two positive roots of $c$ give one mode of each sign. So among the members all of whose roots are real, simple and positive (masses), the ones with no mode of the opposite sign are Einstein's ($a = 1$, $b = 0$) and the stored model C with $a = 1$ and constant $b = \mu > 0$. Members whose $a$ or $c$ has a root that is not real have solutions that grow exponentially in a time (argued, not checked); multiple roots are not treated.
\item[(iv)] \emph{(The two curvature squares; proved.)} For the first-order curvature at momentum $p$ let $K = 4\Tr(\mathcal{R}_{p}[h]^{2})$, the trace over bivectors, $\Ric^{2}$ the square of its Ricci map for the pairing and $\mathcal{R}_{p}[h]^{2}$ the square of its scalar. Then $K - 4\Ric^{2} + \mathcal{R}_{p}[h]^{2} = 0$ for every $h$ (the Euler combination has no first-order equation); the gradient of $\mathcal{R}_{p}[h]^{2}$ for the pairing is $2\,\mathcal{S}_{p}[h]$; and the gradient of the square of the Weyl part, $W^{2} = K - 2\Ric^{2} + \tfrac13\mathcal{R}_{p}[h]^{2}$, is $2Q(p)\,\mathcal{G}_{p}[h] + \tfrac23\,\mathcal{S}_{p}[h]$, which has no trace. So the stationarity condition of the stored functional of the null-plane theorem with $c_{W}W^{2} + c_{R}\mathcal{R}^{2}$ added and the response $-\tfrac12\ip{h}{T}$ is the member
\[
a = 1 + 32\pi G\,c_{W}\,Q, \qquad b = 32\pi G\,\bigl(c_{R} + \tfrac13 c_{W}\bigr), \qquad c = 1 - 96\pi G\,c_{R}\,Q ,
\]
with source $T$: a mode of helicity two at $Q(p) = -1/(32\pi G\,c_{W})$ and one of helicity zero at $Q(p) = 1/(96\pi G\,c_{R})$. With (i): at fourth order the two curvature squares give every operator of (F), and at every higher order there are again exactly two.
\item[(v)] \emph{(The logarithms of the stored content; the weights computed from the stored coefficient, the rest proved given (L).)} For the series' content with every field massless (twelve vectors with their ghosts, forty-eight Weyl fields, the eight real components of two doublets of curvature coupling $\xi_{R}$; \claimref{synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike}(iv)) the coefficient $a_{4}$ of Fact \claimref{synthesis.imported-heat-kernel-coefficients-and-background-field-gauge}(i), with the operators and statistics weights of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}(ii), has in units of $1/(360\,(4\pi)^{2})$ the density
\[
888\,W^{2} - 1016\,\mathcal{E} + 40\,(1 - 6\xi_{R})^{2}\,\mathcal{R}^{2},
\]
the first two the stored weights of that theorem. By clause (ii) of the Fact this density is the coefficient of the logarithm of the cut-off in the one-loop functional, so the slopes of (L) are $s_{W} = 888/(2 \cdot 360\,(4\pi)^{2}) = 37/(480\pi^{2})$ and $s_{R} = 40(1 - 6\xi_{R})^{2}/(2 \cdot 360\,(4\pi)^{2}) = (1 - 6\xi_{R})^{2}/(288\pi^{2})$; the Euler term does not enter a first-order equation, by (iv). A change of the cut-off, $\Lambda \mapsto e^{\sigma}\Lambda$, is a change of the constants, $c^{0} \mapsto c^{0} + 2\sigma s$: the slopes are fixed by the content, the constants $c_{W}^{0}$, $c_{R}^{0}$ by nothing stored (they are the two free coefficients of Fact \claimref{synthesis.imported-sakharov-induced-gravity-coefficients}(d)). Given (L): $a = 1 + 32\pi G\,c_{W}Q$ and $c = 1 - 96\pi G\,c_{R}Q$ with those logarithms, $a(0) = c(0) = 1$, the pole of (ii) is unchanged, and, to first order in $G c_{W}$ and $G c_{R}$, the part of the static coupling of two bodies at rest that is not analytic at $Q(p) = 0$ is the long-range term
\[
V(r) = -\frac{G m_{1}m_{2}}{r}\Bigl[1 + \alpha_{V}\,\frac{G}{r^{2}}\Bigr], \qquad \alpha_{V} = \frac{1}{180\pi}\Bigl(\tfrac43 \cdot 888 + 40(1 - 6\xi_{R})^{2}\Bigr) = \frac{296}{45\pi} + \frac{2}{9\pi}(1 - 6\xi_{R})^{2},
\]
free of the cut-off and of the two constants, which enter only terms of zero range: $296/(45\pi) \approx 2.09$ for conformally coupled doublets and $34/(5\pi) \approx 2.16$ at $\xi_{R} = 0$; per field $1$, $3$, $12$ over $45\pi$ for a conformally coupled real scalar, a Weyl field and a vector, the stored channel weights, and $1/(20\pi)$ for a minimally coupled scalar. It holds at distances short against the inverse masses of the fields counted; at larger distances only the massless fields count ($12/(45\pi)$ for the photon, the gluons being confined).
\item[(vi)] \emph{(The four stored models under a change of scale; proved for A and C, computed for D.)} Under $p \mapsto s\,p$ the static coupling of model A stays $1 - \beta/3$ times the stored one for every $s$, and model B has no dependence on the momentum: the grading by degree does not act on either, both being of degree two. Model C is of the family of (i) and is, in its exchange, model A with $\beta$ replaced by $x/(1 - x)$, $x = 3\mu\,Q(p)$: $\beta \to 0$ at $Q(p) \to 0$ and $\beta \to -1$, static factor $\tfrac43$, for $|x| \to \infty$. The self-source of model D on two crossing waves is homogeneous of degree six in the momenta where the second-order Einstein map is of degree two, so its part of the second-order equation is $\ell^{4}$ times the fourth power of the momentum relative to Einstein's.
\end{enumerate}
\emph{Reading (argued).} \emph{The clause restated.} At first order the bound on derivatives, (Q$'$), says $a = 1$ and $b = 0$. Clause (ii) shows what survives without it: under (F), finite order, with (C$'$) and (N), the equation is Einstein's on the pole at $Q(p) = 0$ and departs from it by terms of relative size $|Q(p)|/|Q_{j}|$ below the smallest root. This is the form in which the clause can be true, and it is the form proposed for the record: \emph{at first order the field equation is the stored one up to terms of relative size $Q(p)$ times a squared length, the lengths being data}. (F) is strictly weaker than (Q$'$), since model C meets it (model D's first order is the stored one), and its conclusion is strictly weaker: no premise is saved, a premise is replaced by a weaker one with a weaker conclusion. (F) itself is not derived, and under (L) it fails in the letter: the logarithms are not polynomials. What (L) keeps is $a(0) = c(0) = 1$, so the pole statement stands. \emph{What the stored content fixes.} Three numbers: the slopes $37/(480\pi^{2})$ and $(1 - 6\xi_{R})^{2}/(288\pi^{2})$, the second through the open datum $\xi_{R}$, and the Euler weight $1016$, which under hypotheses (A) and (E) of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall} is the coefficient $\alpha = 127/(720\pi^{2})$ of a source quadratic in the curvature, of relative size $x = 2\alpha H^{2}/\bar M_{P}^{2} = (127/(360\pi^{2}))\,H^{2}/\bar M_{P}^{2}$ on the Robertson-Walker field (its clause (v)). So under (A) and (E) the exact clause (Q$'$) is false for the stored content with a fixed coefficient, and only a statement about scales can hold. \emph{What it does not fix.} The constants $c_{W}^{0}$, $c_{R}^{0}$: the sizes of the departures, and the masses of (iv), are not given by the store. Under (E) the free coefficient $b$ of that theorem and the coefficient $\mu$ of the stored model C are one datum, $\mu = -8\pi G\,b/3$ (argued: the conserved first-order map of trace $b\,\nabla^{2}\mathcal{R}$ is $\tfrac{b}{3}$ times the position form of $\mathcal{S}_{p}$, and on a wave the fourth derivatives carry the sign opposite to the second; the check carries the signs through; a mass for $\mu > 0$ needs $b < 0$). \emph{Which models are excluded, and below which scale.} (a) By observation, with no hypothesis beyond (F), (C$'$), (N): a member is excluded when its smallest $|Q_{j}|^{-1/2}$ exceeds the shortest distance at which the inverse-square law is tested at the strength of its Yukawa term (tens of micrometres for a term of gravitational strength \cite{Kapner2007}; model C's term has strength $\tfrac13$); this allows the dimensionless $|c_{R}|$ and $|c_{W}|$ up to about $10^{59}$, so observation alone gives (Q$'$) at first order only at distances above that length, for members whose roots are masses or not real; a member with a real negative root has an undamped oscillating term at every distance. (b) Under (L) and (Nat): with the cut-off of the stored induced-gravity result, $\Lambda^{2} = \tfrac{3\pi}{2}M_{P}^{2}$, the logarithm is at most about $282$ down to the present Hubble rate, so $|c_{W}| \lesssim 2.2$, $|c_{R}| \lesssim 0.1$ for $|1 - 6\xi_{R}| \lesssim 1$ (in general $|c_{R}| \lesssim 0.1\,(1 - 6\xi_{R})^{2}$), and for such $\xi_{R}$ both roots lie at $|Q| \gtrsim 0.1\,\bar M_{P}^{2}$: models of type C with a mode lighter than about a third of the reduced Planck mass are excluded, by (Nat) and by nothing else. With $c_{W}^{0} = 0$ and the stored induced form $1/G = B\Lambda^{2}/(12\pi)$ the zero of $a$ lies at $|Q| = 5B\Lambda^{2}/(148\,L)$, $L$ the logarithm there: the induced mode sits at the cut-off, on the tachyonic side (a real negative root, the excepted case of (ii)), so the scale of the low-energy statement is the cut-off, which the store does not fix; where $B \leq 0$ no coefficient $1/G$ is induced and $G$ enters through (N) alone. \emph{The two readings of the doublets' coupling.} The figures of (b) depend on $\xi_{R}$ and on the induced coefficient $B = 8(1 - 6\xi_{R})$ of the content. At $\xi_{R} = 0$, the stored reading until 30 December 2026, they are the ones just given: $|c_{R}| \lesssim 0.1$, both roots at $|Q| \gtrsim 0.1\,\bar M_{P}^{2}$, and $\Lambda^{2} = \tfrac{3\pi}{2}M_{P}^{2}$ is the cut-off at which $B = 8$ matches Newton's constant. At $\xi_{R} = \tfrac16$, the conformal point, which is the stored reading since Leon Butler's decision of that date (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, clause (vii); a reading adopted by decision, not a derivation): $s_{R} = 0$, so (Nat) as worded allows no $c_{R}^{0}$ at this order, the bound on $c_{R}$ is $0$ and not $0.1$, the mode of helicity zero of (iv) lies at no finite $Q$, and under (L) and (Nat) models of type C are excluded at every finite mass and not only below a third of the reduced Planck mass; the bound $|c_{W}| \lesssim 2.2$ does not depend on $\xi_{R}$; and $B = 0$, so the content supplies no cut-off by matching, $\Lambda$ is then an assumed scale of the order of the Planck mass (the logarithm, about $282$, changes little with it), and the formula $5B\Lambda^{2}/(148\,L)$ for the zero of $a$, which needs $B > 0$, does not apply. (Nat) is a hypothesis of naturalness; it is not (Q$'$), which sets the constants to zero, but it is not derived from anything stored either. (c) Model D is not reached by (i) to (v), which are first order; its coefficient has the dimension of a length to the fourth power, no stored logarithm multiplies it, and its exclusion below a scale is the same statement of size, one order higher. (d) Models A and B are not excluded at any scale: clause (vi). The route does not touch the source clause; moreover a mode of type C lighter than the momenta probed is model A with $\beta = -1$, so a failure of the derivative clause at a low scale would be seen as a failure of the source clause above it. \emph{Positivity.} Clause (iii) gives a second reading: a requirement that no mode have the sign opposite to the massless pole, with real masses, removes every member but Einstein's and model C with $\mu > 0$. It does not remove model C, so it does not give (Q$'$) either. \emph{Limits.} First order; flat background; matter loops only, with every field massless; (L) is the functional form of hypothesis (E) and is assumed, not proved; the identification of the cut-off's logarithm with $\ln(\Lambda^{2}/|Q(p)|)$ is the standard one for massless fields and is argued; the Fourier transform used in (v) and the heat-kernel coefficient are outside the algebra. The physics of every clause is standard (\cite{Stelle1978}, from memory; \cite{HindawiOvrutWaldram1996}; \cite{Donoghue1994}; \cite{DuffLiu2000}, whose formula clause (v) reproduces); the statement in the series' variables, the classification at every degree and the reading of the stored weights are what is new to the store. Transport-absent.

## technical
The stored field-equation theorem obtains Einstein's equation from two conditions, of which the bound on derivatives, (Q$'$), is underived; the stored models C and D show it independent. This result asks what remains of the clause when it is not assumed. At first order the answer is a classification: a linear operator on the first-order field that is of finite order, covariant, unchanged by displacements and conserved is $a(Q(p))\mathcal{G}_{p} + b(Q(p))\mathcal{S}_{p}$ with two polynomials, one operator at second order and exactly two at each higher order (Schur's lemma on the stabiliser of $p$, plus regularity at null momentum). Its exchange between conserved sources is $8\pi G[(\ip{T_{1}}{T_{2}} - \tfrac13\tr\tr)/a - \tr\tr/(6c)]/Q(p)$, $c = a - 3Qb$: for $a(0) = 1$ the pole at $Q(p) = 0$ is the stored one whatever the order, so the long-range coupling and the residue on the cone are Einstein's (the long-range coupling when no root is real and negative), and the departures are of relative size $Q(p)$ over the roots. The massive partner of helicity two always has the opposite sign; one massive mode of helicity zero has the right sign (model C). The two operators at fourth order are the gradients of the squares of the Weyl part and of the scalar, $a = 1 + 32\pi G c_{W}Q$, $b = 32\pi G(c_{R} + c_{W}/3)$. For the stored content the coefficient $a_{4}$ gives the logarithmic weights $888$, $-1016$, $40(1 - 6\xi_{R})^{2}$: the slopes of $c_{W}$ and $c_{R}$ are fixed ($37/(480\pi^{2})$, $(1 - 6\xi_{R})^{2}/(288\pi^{2})$), their constants are free, and given that the logarithmic part of the matter's one-loop functional is part of the gravitational functional, hypothesis (L), the static coupling has, at first order in the two coefficients, the parameter-free long-range term $\alpha_{V}G/r^{2}$ with $\alpha_{V} = 296/(45\pi) + 2(1 - 6\xi_{R})^{2}/(9\pi)$, which reproduces Duff and Liu's $45\pi\alpha = 12N_{1} + 3N_{1/2} + N_{0}$. The sizes of the constants are a hypothesis (Nat) of naturalness; under it the massive modes lie near the Planck mass. Models A and B are of degree two and are untouched: the low-energy reading says nothing about the source clause. No premise is saved: (F) is weaker than (Q$'$) and yields less.

(30 December 2026.) By Leon Butler's decision of 30 December 2026 the stored reading of the rung doublets' curvature couplings is the conformal point, the coupling to the Hermitian norm equal to $\tfrac16$ and the three other invariant couplings zero (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, clause (vii) and its paragraph on the stored reading; a reading adopted by decision, not a derivation). Clause (b) of the Reading now gives its figures at both readings (version 2). At the adopted reading the long-range coefficient is $296/(45\pi) \approx 2.09$, the first of the two values the statement gives, and not $34/(5\pi) \approx 2.16$. The slope of the logarithm of the square of the scalar curvature, proportional to $(1 - 6\xi_{R})^{2}$, vanishes, so the naturalness hypothesis (Nat) as worded allows no constant $c_{R}^{0}$ at this order: the bound on $c_{R}$ is $0$ and not $0.1$, and the mass bound of (b) for models of type C becomes their exclusion under (Nat) at every finite mass. The cut-off of (b), $\Lambda^{2} = \tfrac{3\pi}{2}M_{P}^{2}$, is the value at which the induced coefficient $B = 8$ of the earlier reading matches Newton's constant; at the adopted reading $B = 0$ on the content, no cut-off is fixed by matching, no coefficient $1/G$ is induced and $G$ enters through (N) alone, so the bound on $c_{W}$ holds for an assumed cut-off of the order of the Planck mass; the formula $5B\Lambda^{2}/(148L)$ for the zero of $a$ needs $B > 0$ and does not apply.

## lay
Einstein's equation uses the simplest possible measure of how space and time are bent: no term involves more than two rates of change. The series has not derived that restriction, and exact examples show that it cannot be derived from what the series now holds. This result asks a more modest question: if more complicated terms are allowed, what is left?

Quite a lot, and it can be said exactly. For weak gravity, every allowed equation is Einstein's plus two families of extra terms and nothing else. The extra terms only matter at short distances: each comes with a length, and at distances much larger than that length the equation is Einstein's, unless an extra term describes a mode faster than light, which instead leaves an oscillating pull at every distance; otherwise it has the same pull between masses and the same gravitational waves. So the restriction to two rates of change is best read as a statement about scales: with that one exception, Einstein's equation is what any such equation looks like from far away. This is shown for weak gravity only.

The series' own matter content then fixes some numbers and leaves others free. It fixes how the strengths of the two extra terms drift with scale, and, if the quantum effects of matter are counted as part of gravity's equation (an assumption), a tiny correction to Newton's law that falls off as the cube of the distance, about two parts in the square of the ratio of the Planck length to the distance. It does not fix the strengths themselves, nor therefore the lengths. Assuming they are of ordinary size puts the new effects at the Planck scale; experiment alone only pushes them below a twentieth of a millimetre.

The method says nothing about the other open assumption, that all energy and momentum is the source of gravity: the rival equations there are no more complicated than Einstein's, so sorting terms by complexity cannot tell them apart. Nothing has been derived that was assumed before; one assumption has been replaced by a weaker one, with a correspondingly weaker conclusion.

## one-liner
A first-order field operator of finite order that is covariant, unchanged by displacements and conserved is $a(Q(p))\mathcal{G}_{p} + b(Q(p))\mathcal{S}_{p}$ with polynomials $a$, $b$ (one at degree two, two at each higher degree, at degree four the gradients of the two curvature squares), its exchange $8\pi G[(\ip{T_{1}}{T_{2}} - \tfrac13\tr T_{1}\tr T_{2})/a - \tr T_{1}\tr T_{2}/(6(a - 3Qb))]/Q(p)$ has Einstein's pole whenever $a(0) = 1$ (and Einstein's long-range coupling when no root of $a$ or $a - 3Qb$ is real and negative), the massive partner of helicity two has the opposite sign and a single massive scalar the same sign; for the stored content the logarithmic slopes $37/(480\pi^{2})$ and $(1 - 6\xi_{R})^{2}/(288\pi^{2})$ of the two coefficients are fixed by the stored $a_{4}$ and their constants are free, so that, given that the matter's one-loop logarithms belong to the gravitational functional, the static coupling gains, at first order in the two coefficients, the parameter-free term $[296/(45\pi) + 2(1 - 6\xi_{R})^{2}/(9\pi)]\,G/r^{2}$; the bound on derivatives is thereby restated at first order as a statement below a scale that the store does not fix, the stored models A and B are untouched, and no premise is saved.
