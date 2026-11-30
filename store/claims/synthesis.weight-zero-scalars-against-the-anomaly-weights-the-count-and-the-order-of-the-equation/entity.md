---
id: synthesis.weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation
kind: claim
version: 1
title: 'Weight-zero scalars against the anomaly weights: the count and the order of the equation'
status: proved
region: synthesis
subject: quantum-fields
tags: [curvature-and-field-equations, mode-counting, no-go, confronted-with-data]
proposed_by:
  kind: ai
  session: 2026-11-30-three-biggest
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question, the order of the three sub-questions, the rule that a count by dimension alone carries no weight, the kill conditions)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-three-biggest
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1
  - synthesis.imported-sakharov-induced-gravity-coefficients@2
  - synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations@4
  - mass.imported-thomas-operator@3
  - synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit@1
  - synthesis.imported-planck-2018-lcdm-parameters@3
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_count_of_weight_zero_scalars_for_the_stored_content
- kind: check
  ref: check.py::check_powers_of_the_wave_operator_intertwine_one_weight_each
- kind: check
  ref: check.py::check_thomas_operator_twice_on_weight_zero_is_the_square_of_the_wave_operator
- kind: check
  ref: check.py::check_lorentz_invariant_weight_zero_elements_of_the_conformal_algebra
- kind: check
  ref: check.py::check_weight_zero_module_and_the_regulated_sums_of_the_content
- kind: check
  ref: check.py::check_trace_on_the_robertson_walker_field_is_fourth_order_in_the_logarithm_of_the_scale_factor
lineage:
  motivated_by:
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall
  - synthesis.imported-sakharov-induced-gravity-coefficients
  - synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations
extraction:
  open_problem: op.descent-state-and-spectrum
  note: >-
    Filed against op.descent-state-and-spectrum, on the option that the attack item of 24 November 2026 on a
    junction rule names "added content that cancels the Euler weight", and on the lead that such content
    (scalars of conformal weight zero with a fourth-order equation, as in Boyle and Turok) might supply the
    primordial spectrum. It is a negative result: the lead ends at its first two steps, and the entity records
    exactly where. Three questions were fixed in order before computing: (a) for which scalar content a whole
    number of weight-zero scalars cancels both stored anomaly weights; (b) whether a stored structure supplies
    that number of weight-zero Lorentz scalars with a fourth-order equation and no chosen number; (c) only if
    (b) survived, the amplitude and index. Kill conditions registered before computing: (K-a) the stored
    content with its eight scalar components admits no whole number: FIRED (clause (ii)); (K-b) a candidate
    passes only if its elements are Lorentz scalars, of weight zero, thirty-six with no choice, and carry a
    fourth-order equation in the store's terms: FIRED for every candidate tested (clause (vi) for the part of
    Cl(2,4) odd under reversion, for the vector and conformal-spinor modules and for the curvature operator, the
    source's other suggestion for the number; the others by absence from the store, see below, which is a
    statement from a search and is argued); (c) was not reached; (K-R) for the conformal factor (it shifts under rescaling), a variable of the stored content
    whose equation under the stored hypotheses is of this fourth-order kind, the amplitude, fixed before the stored record was looked up, misses the stored amplitude by more than a factor
    of ten: FIRED, by more than ten million (the Reading, from clause (viii)), and that amplitude was found in the course of the
    work to depend on a coefficient the store leaves free, which the registration had not foreseen: the
    registered value 45/1016 is the value at one choice of that coefficient, and the entity says so.
    Candidates for (b) that are not decided by a clause here, each by lookup only: the six bosonic face modes
    of the families sector (six modes of an internal space, no weight and no equation on spacetime; thirty-six
    is the real dimension of the Hermitian forms on a six-dimensional space, a count by dimension only); the
    phases of the forty-eight Weyl components less the twelve gauge phases (Boyle and Turok's own suggestion);
    three copies of the gauge algebra, one for each separate generation module. The last two equal thirty-six
    by construction once the stored relation of forty-eight to twelve holds, and the store holds neither as
    fields. What the result does NOT settle: it does not show that no future structure of the series can supply
    such fields; it does not treat the rung field as a composite (on a branch with no elementary scalar the
    count thirty-six is forced and clause (ii) leaves the lead alive there); it does not compute the amplitude
    or the index of the published mechanism, which needs a posited coupling of the mean of the fields to the
    trace of the plasma and rests, in its authors' words, on key theoretical assumptions which they have yet to
    verify (their section on the tilt, as read; the abstract says the agreement is subject to two simple
    theoretical assumptions); clause (vii) reads the regulated sums
    of the stored attachment result and inherits its caution (the order $L^{2}$ is the induced Einstein-Hilbert
    term only under the hypothesis named there, and the stored Krein-quartet result shows that coefficient to
    depend on the regulator); clause (viii) is an identity on the Robertson-Walker field only; the
    amplitude that the Reading computes from it rests on four named hypotheses, two of them, (S) and (Q),
    introduced here and held by no stored result, and is not a result of the entity. The title does not
    say that the store holds no source: only the part of that statement about Cl(2,4) and the curvature
    operator is proved, the rest is argued; the folder id is kept as filed and may be renamed at merge. Near
    entries, none a duplicate: the stored Fact (c) records the count relation, including that the source's
    solution has no elementary scalar ($n_{0} = 0$), so the incompatibility with an elementary doublet is the
    source's own condition and is not new here; what clause (ii) adds is the arithmetic with the eight stored
    components ($\tfrac{254}{7}$, $37$, $1016 = 8 \times 127$) and the statement for every nonzero $n_{0}$; the stored trace-anomaly
    result recovers the weights $-28$, $-8$ in its check and names the cancellation in one sentence of its
    Reading; the stored result on natural scale actions
    (synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale, clause
    (iii)) derives the fourth-order equation $\tfrac32\Box^{2}\sigma = 0$ from the tractor Dirichlet functional
    for a scale of weight one, where by clause (iii) here the square of the wave operator is not covariant; no
    stored result treats that equation for a quantum field or on weight zero, the covariance of powers of the
    wave operator, or the centraliser of the Lorentz bivectors in Cl(2,4). Literature. Read for this entity on 30
    November 2026 through a summarising fetch of the arXiv PDF (equation numbers as extracted, not checked
    by eye against the typeset pages): L. Boyle and N. Turok, arXiv:2110.06258, for the three conditions
    (its Eqs. (13), (16a), (16b)), their unique solution, the action and the equal-time spectrum
    $1/(4k^{3})$ of clause (v), and its statement that it has no conclusive account of the number
    thirty-six (reference BoyleTurok2021, appended); N. Turok and L. Boyle, arXiv:2302.00344, for the
    mechanism (reference TurokBoyle2023, appended); P. McFadden and K. Skenderis, arXiv:0907.5542, for the
    response formula quoted in the Reading for a comparison of size only (reference McFaddenSkenderis2009,
    appended). Abstract only: I.
    Antoniadis, P. Mazur and E. Mottola, arXiv:astro-ph/9611208, prior art for the conformal factor as a variable with this action.
    From memory and not read: T. Branson and S. Paneitz for the fourth-order operator, M. Eastwood and M.
    Singer for its occurrence as the equation of the residual gauge parameter, E. Fradkin and A. Tseytlin for
    the weights $-28$, $-8$, the tractor-coupled form of the Thomas operator (Bailey, Eastwood and Gover),
    the Fischer decomposition, and the factorisation of the fourth-order operator on Einstein fields. No
    novelty is claimed for clauses (iii), (v) or the identity of clause (viii), which are classical; what is
    new to the store is their statement in its variables, the count for the stored content, the centraliser,
    and the reading of the stored regulated sums. Decisions for the maintainer: (1) whether the sentence of
    the stored trace-anomaly result's Reading "needs thirty-six dimension-zero scalars, which the content
    does not have" is to be restated by clause (ii): thirty-six cancel the weight 1008 of the fermions and
    vectors, and with the eight scalar components (weight 1016, which that result shows not to depend on the
    doublets' curvature coupling where the scalar curvature vanishes) no whole number does; (2) whether the
    attack item of 24 November on the junction rule keeps the option "added content that cancels the Euler
    weight" with the proviso that on the working branch of the rung field it is not available through
    weight-zero scalars; (3) whether (S) and (Q) stay hypotheses local to the Reading (they are kept
    local; no assumes edge is declared, and neither is recommended for adoption); (4) whether the weights
    $-28$, $-8$, $2$ are to be imported as a clause of the stored Fact (c), which at present records the
    count relation from which clause (i) recovers them; (5) whether the observation of clause (vii), that
    weight-zero modules undo the stored cancellation at three generations in the stored regulator, is to be
    cited in the Scope paragraph of the attachment result. Ledger: transport-absent in mechanism; the
    conformal algebra makes clauses (iv) and (vi) convenient.
---

## formal
Units $\hbar = c = 1$. $\Cl(1,3)$ with frame $e_{0}, e_{1}, e_{2}, e_{3}$, $Q(e_{0}) = 1$, $Q(e_{a}) = -1$ for $a = 1, 2, 3$; $x$ is the position vector of flat spacetime, $\nabla$ the vector derivative and $\Box = \nabla^{2}$ the flat wave operator, a scalar operator. A scalar field has \emph{conformal weight} $w$, scaling dimension $\Delta = -w$ (the convention of \claimref{mass.imported-thomas-operator}), when the conformal algebra acts on it by the translations $e_{b} \cdot \nabla$, the Lorentz bivectors, the dilation $x \cdot \nabla + \Delta$ and the special conformal generators
\[
K_{b}^{(\Delta)} = 2\,(e_{b} \cdot x)\,(x \cdot \nabla) - Q(x)\,(e_{b} \cdot \nabla) + 2\Delta\,(e_{b} \cdot x) .
\]
An operator $A$ \emph{intertwines} dimension $\Delta$ with dimension $\Delta'$ when $A$ composed with each generator at $\Delta$ equals the same generator at $\Delta'$ composed with $A$. The completion is $\Cl(2,4)$, with $e_{+}, e_{-}$ added ($Q(e_{+}) = 1$, $Q(e_{-}) = -1$), $E = e_{+}e_{-}$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$ and $I_{6} = I_{4}E$; an element has \emph{weight zero} when it commutes with $E$ and is \emph{Lorentz invariant} when it commutes with the six bivectors $e_{a}e_{b}$ of spacetime. \emph{Stored weights.} In units of $1/(360\,(4\pi)^{2})$ the trace of a free conformally covariant field contains $3c\,W^{2} - a\,\mathcal{E}$, with $(a, c) = (1, 1)$ for a real scalar of weight $-1$, $(\tfrac{11}{2}, 3)$ for a Weyl field and $(62, 12)$ for a gauge vector (\claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}(ii), computed there from the stored heat-kernel coefficient; $a$ is the Euler weight, $c$ the Weyl-square weight in units of the scalar's), and the regulated zero-point sum has $L^{4}$ coefficient $\tfrac12 z\int_{0}^{1}x^{3}f$ with $z = 1, -2, 2$ for the same three (\claimref{synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations}(iv)). The stored content is forty-eight Weyl fields, twelve gauge vectors and the eight real components of two doublets (clause (ii) of the first result). Write $n_{0}$, $n_{1/2}$, $n_{1}$ for numbers of real scalars of weight $-1$, Weyl fields and gauge vectors, and $n'$ for a number of real scalars of weight zero.
\begin{enumerate}
\item[(i)] \emph{(The weights of a weight-zero scalar; computed from the stored Fact.)} Fact \claimref{synthesis.imported-sakharov-induced-gravity-coefficients}(c) states that the content $(n_{0}, n_{1/2}, n') = (0, 4n_{1}, 3n_{1})$ cancels the zero-point sum and both anomaly weights for every $n_{1}$. With the stored weights this holds for exactly one triple of weights of the weight-zero scalar: $(a, c, z) = (-28, -8, 2)$. (They are the coefficients of the source's Eqs. (16a), (16b), (13).)
\item[(ii)] \emph{(The count; proved. That the cancellation needs $n_{0} = 0$ is the source's own condition and is already recorded in the stored Fact (c); what is added here is the arithmetic with the eight stored scalar components and the statement for every $n_{0} \neq 0$.)} For $n_{1/2} = 48$, $n_{1} = 12$ the Euler weight is $1008$ and the Weyl-square weight $288$, and with $n_{0}$ scalars the two vanish with $n'$ weight-zero scalars exactly when $28n' = 1008 + n_{0}$ and $8n' = 288 + n_{0}$. Their difference is $20n' = 720$, free of $n_{0}$: both hold exactly for $n' = 36$, $n_{0} = 0$. With the stored $n_{0} = 8$ the first asks for $\tfrac{254}{7}$ and the second for $37$: no number of weight-zero scalars, whole or not, cancels both, and no whole number cancels the Euler weight $1016 = 8 \times 127$ alone. At $(n_{0}, n') = (0, 36)$ the zero-point count $n_{0} - 2n_{1/2} + 2n_{1} + 2n'$ vanishes too. For each fixed $n_{0} \neq 0$ the three conditions have no solution $(n_{1/2}, n_{1}, n')$ at all, real or whole: the three weight vectors of the Weyl field, the vector and the weight-zero scalar span a plane (they are tied by the relation of (i)) that does not contain the scalar's $(1, 1, 1)$. The solution of the three conditions for given $n_{1}$ is unique, $(0, 4n_{1}, 3n_{1})$.
\item[(iii)] \emph{(Weight zero forces fourth order; proved.)} For every integer $j \geq 1$, every $\Delta$ and every $b$,
\[
\Box^{j}\,K_{b}^{(\Delta)} - K_{b}^{(\Delta + 2j)}\,\Box^{j} = 4j\,(\Delta + j - 2)\,(e_{b} \cdot \nabla)\,\Box^{j - 1},
\]
and $\Box^{j}(x \cdot \nabla + \Delta) = (x \cdot \nabla + \Delta + 2j)\,\Box^{j}$. A linear differential operator on scalars with constant coefficients that commutes with translations and Lorentz rotors is a polynomial in $\Box$; it intertwines dimension $\Delta$ with some dimension exactly when it is a multiple of $\Box^{j}$ with $j = 0$ or $\Delta = 2 - j$. So on weight zero the only such operators are the multiples of the identity and of $\Box^{2}$ (into weight $-4$); $\Box$ intertwines from weight $-1$ only.
\item[(iv)] \emph{(The Thomas operator twice; computed on the flat chart, with the form of the operator on tractor-valued fields cited from memory and the sign of the tractor derivative fixed by the prolongation property.)} On the flat chart, in the splitting $\sigma\nInf + \mu + \rho\nO$ with $\nO \cdot \nInf = 1$, the tractor derivative is $\nabla_{a}T = (e_{a} \cdot \nabla)T + e_{a}\,(\nInf \cdot T) - \nInf\,(e_{a} \cdot T)$, and the Thomas operator of Fact \claimref{mass.imported-thomas-operator} on a density $\sigma$ of weight zero is $D\sigma = 2\nabla\sigma - (\Box\sigma)\,\nO$, of weight $-1$. At weight $-1$ the Thomas operator is $-\nO$ times the wave operator of the tractor derivative (the display of that Fact at $n + 2w - 2 = 0$; its form on tractor-valued fields is the standard one and is not part of the stored Fact), and $\sum_{a}Q(e_{a})\nabla_{a}\nabla_{a}(D\sigma) = -(\Box^{2}\sigma)\,\nO$. So $D(D\sigma) = (\Box^{2}\sigma)\,\nO \otimes \nO$: applied twice with no scale the operator is the fourth-order one of (iii), while contracted once with the flat scale it is the wave operator, $\nInf \cdot D\sigma = -\Box\sigma$, the second-order equation that the stored weight dictionary assigns to weight zero through the frozen point.
\item[(v)] \emph{(Its vacuum spectrum; proved.)} For the positive quadratic form $\tfrac12\int(\Box_{E}\phi)^{2}$, $\Box_{E}$ the wave operator with the sign of the time term reversed, the Gaussian state has the spatial spectrum at equal times $P(k) = \int\frac{d\omega}{2\pi}\,(\omega^{2} + k^{2})^{-2} = \frac{1}{4k^{3}}$, so $k^{3}P/(2\pi^{2}) = 1/(8\pi^{2})$ at every $k$: index $n_{s} - 1 = 0$. Clause (iii) gives the covariance of $\Box^{2}$ on weight zero under the conformal maps of flat spacetime. That the operator extends to gravitational fields so that the conformal factor of a Weyl-flat field drops out, and with it the scale factor of a Robertson-Walker field, is the defining property of the fourth-order operator of the literature; it is cited from memory and not proved here. The two-point function is logarithmic in the separation; it is not of Hadamard form, and the field of this equation is not the weight-zero field of the stored weight dictionary, whose equation is of second order (the massless endpoint of \claimref{mass.weight-polynomial-two-series}(1)).
\item[(vi)] \emph{(No thirty-six in the conformal algebra; proved.)} The elements of $\Cl(2,4)$ that are Lorentz invariant and of weight zero are the span of $1$, $I_{4}$, $E$, $I_{6}$: dimension four. The part of $\Cl(2,4)$ odd under reversion has dimension $36 = 15 + 20 + 1$ (grades two, three, six) and contains two of them, $E$ and $I_{6}$. Its other thirty-four basis elements are the six Lorentz bivectors, the eight products of a spacetime vector with $e_{+}$ or $e_{-}$, the four spacetime trivectors, the twelve products of a spacetime bivector with $e_{+}$ or $e_{-}$, and the four products of a spacetime vector with $E$. No vector of $\Cl(2,4)$ is Lorentz invariant of weight zero: the invariant ones are the plane of $e_{+}, e_{-}$, on which $E$ has weights $\pm 1$ in the sense $E\,n - n\,E = \pm 2n$ on $n = e_{+} \mp e_{-}$. \emph{The curvature operator (the two counts proved, the weight argued).} The source's other suggestion for the number is the thirty-six components of the field strength of the rotation gauge field, here the curvature operator $\mathcal{R}$, a linear map of the six-dimensional space of bivectors of $\Cl(1,3)$. A rotor $R$ carries it to $R\,\mathcal{R}(\tilde R\,\cdot\,R)\,\tilde R$, and the linear maps of the bivectors that commute with the action of the six Lorentz bivectors are the span of the identity and of the duality $B \mapsto I_{4}B$: dimension two. So two of the thirty-six components are Lorentz invariant, the scalar $\mathcal{R}$ and the trace against the duality, and the second vanishes on every map that satisfies the cyclic identity. Those maps form a space of dimension twenty (Theorem \claimref{synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins}(ii)), so the thirty-six components are not independent. The operator is not of weight zero: it carries two inverse lengths, as in the stored de Sitter value $\mathcal{R}(B) = \tfrac{\Lambda}{3}B$ (argued), and no stored equation of fourth order holds for its components. It fails each of the four tests applied to the other candidates.
\item[(vii)] \emph{(The weight-zero module in the stored regulator; proved for the counts and sums, the identification cited.)} The homogeneous polynomial solutions of $\Box^{2}\phi = 0$ of degree $n$ form a space of dimension $2n^{2} + 2$ for $n \geq 1$ and $1$ for $n = 0$; those of $\Box\phi = 0$, of dimension $(n + 1)^{2}$. Assign to a homogeneous solution of degree $n$ and weight $w$ the conformal energy $n - w$ (cited; it is the rule under which the scalar module of the stored attachment result has energies $k = n + 1$ with multiplicity $k^{2}$). Then the weight-zero module has energies $k \geq 1$ with multiplicity $2k^{2} + 2$, that is, energies $k - 1$ and $k + 1$ each with multiplicity $k^{2}$, and for every cut-off $f$ and integer $L$
\[
\tfrac12\sum_{k \leq L}(2k^{2} + 2)\,k\,f(k/L) = 2 \cdot \tfrac12\sum_{k \leq L}k^{3}f(k/L) + \sum_{k \leq L}k\,f(k/L) :
\]
its $L^{4}$ coefficient is twice a scalar's (the weight $z = 2$ of (i), obtained independently) and its $L^{2}$ coefficient is $+\int_{0}^{1}xf$, where a scalar of weight $-1$ has none. For $f = (1 - x^{2})^{2}$: $\sum_{k \leq L}k\,f = \tfrac16L^{2} - \tfrac1{12} - \tfrac{1}{12L^{2}}$ and $\sum_{k \leq L}k^{3}f = \tfrac1{24}L^{4} - \tfrac18 + \tfrac{1}{12L^{2}}$. With $N_{Z}$ weight-zero modules added to the content of that result its two coefficients become $\tfrac12(2N_{V} + N_{S} + 2N_{Z} - 2N_{W})\int_{0}^{1}x^{3}f$ and $-(N_{V} - \tfrac14N_{W} - N_{Z})\int_{0}^{1}xf$. At $(N_{V}, N_{W}, N_{S}, N_{Z}) = (12, 48, 0, 36)$ the first is zero and the second is $+36\int_{0}^{1}xf$; by (ii) the two anomaly weights and the first coefficient force $(N_{S}, N_{W}, N_{Z}) = (0, 4N_{V}, 3N_{V})$, where the second coefficient is $3N_{V}\int_{0}^{1}xf$, so the four conditions have no common solution with a gauge vector present.
\item[(viii)] \emph{(The trace on the Robertson-Walker field in terms of the conformal factor; proved.)} On the spatially flat Robertson-Walker gauge field of the stored trace-anomaly result, in conformal time $\eta$, with $s = \ln a$ and a prime for $d/d\eta$,
\[
a^{4}\mathcal{E} = 8\,(s'^{3})', \qquad a^{4}\,\Box\mathcal{R} = 6\,s'''' - 36\,s'^{2}s'', \qquad a^{4}\bigl(\mathcal{E} + \tfrac23\Box\mathcal{R}\bigr) = 4\,s'''' ,
\]
with $\mathcal{E} = 24H^{2}\ddot a/a$, $\mathcal{R} = 6(\ddot a/a + H^{2})$ and $\Box\mathcal{R} = a^{-4}(a^{2}\mathcal{R}')'$ as stored there. So the trace $\alpha\mathcal{E} + b\,\Box\mathcal{R}$ of its hypothesis (A) is $a^{-4}\bigl[8\alpha(s'^{3})' + b(6s'''' - 36s'^{2}s'')\bigr]$: its part linear in $s$ is $6b\,s''''$, from the term in $b$ alone, and at $b = \tfrac23\alpha$ the whole trace is $4\alpha\,s''''/a^{4}$, the fourth derivative of the logarithm of the conformal factor. The variable $s = \ln a$ is not a density of weight zero: under a constant rescaling it shifts by a constant, which $\Box^{2}$ does not see.
\end{enumerate}
\emph{Reading (argued throughout; the statement that the store holds no source of such fields rests on a search of the stored texts and is argued, clause (vi) being the only part of it that is proved).} The option of meeting the stored trace-anomaly obstruction by added content that cancels the Euler weight, and with it the published mechanism for the primordial spectrum that uses thirty-six scalars of weight zero, is closed for the series as stored, at two places. First, the count thirty-six belongs to a content with no elementary scalar of weight $-1$: that is the source's own condition, recorded in the stored Fact (c). The store records the rung field as an elementary field of two doublets, and by (ii), with those eight components, no whole number of weight-zero scalars cancels the Euler weight, and none of any kind cancels the three counts. Secondly, by (iii) to (vi), the store holds no such fields (argued): the equation it assigns to weight zero is the second-order one, which uses the frozen point; the scale-free equation is fourth order and no stored quantum field obeys it (the stored scale functionals give $\tfrac32\Box^{2}\sigma = 0$ on a scale of weight one, \claimref{synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale}(iii), where by (iii) here $\Box^{2}$ is not covariant); the conformal algebra, whose part odd under reversion has dimension thirty-six, contains four Lorentz-invariant elements of weight zero and no more; and the curvature operator, the source's other suggestion, has twenty independent components of weight $-2$, one of them a Lorentz scalar. A set of thirty-six obtained by counting dimensions carries no weight. The published mechanism, restated in the store's variables, is a deposit with the slice data $(\psi, \delta, u) = (-\sigma, -2\sigma, \tfrac12\sigma)$, $\sigma$ being a multiple of the mean of the added fields with spectrum $k^{-3}$: an entry of index $0$ in the ledger of the stored slice result; it lies outside the scope of the stored theorems that close the other routes without contradicting them, since by (v) its field is not a field of the stored weight dictionary and its two-point function is not of Hadamard form, so neither the stored theorem that the frozen point reads the descent as the vacuum nor Premise (HD) speaks of it, and its correlations are not of finite range. Its amplitude needs a coupling of the mean of the fields to the trace of the plasma, and its authors write that the result rests on theoretical assumptions which they have yet to verify \cite{TurokBoyle2023}; none of this is derived here. By (vii) the same added content would undo, in the stored regulator, the cancellation that the stored attachment result finds at three generations; that reading carries the caution of that result.

\emph{The conformal factor (computed under four hypotheses, two of them held by no stored result).} By (viii) the conformal factor gives no mechanism either. Hypotheses: (A) and (E) of the stored trace-anomaly result; (S) $b = \tfrac23\alpha$; (Q) $b > 0$ and a first-order perturbation $\sigma$ of $\ln a$ carries the Gaussian state of the quadratic form $3b\int(\Box_{E}\sigma)^{2}$, whose variation $6b\,\Box^{2}\sigma$ is the part of $a^{4}$ times the trace that is linear in $s$ about the flat field. Neither (S) nor (Q) is held by any stored result: $b$ is the coefficient that hypothesis (A) leaves free, and Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} grants states to the two transverse trace-free directions at first order and to nothing else. Under (Q), by (v), $k^{3}P_{\sigma}/(2\pi^{2}) = 1/(48\pi^{2}b)$. For a static rescaling by $1 + \sigma$ outside the Hubble length the constraints of \claimref{synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit}(i) give the slice data $(\psi, \delta, u) = (-\sigma, -2\sigma, \tfrac12\sigma)$ and its clause (iii) gives $\zeta_{\infty} = \tfrac12\sigma$, so the curvature spectrum is $1/(192\pi^{2}b)$. Under (S), with $\alpha = \mathsf{w}/(5760\pi^{2})$ for Euler weight $\mathsf{w}$, it is $45/\mathsf{w}$: $\tfrac{45}{1016}$ for the stored content and $\tfrac{5}{112}$ without the doublets, against the stored $A_{s} = (2.100 \pm 0.030) \times 10^{-9}$ (Fact \claimref{synthesis.imported-planck-2018-lcdm-parameters}): too large by a factor between $2.0 \times 10^{7}$ and $2.2 \times 10^{7}$. Without (S) the amplitude is fixed by the free coefficient and is a fit, as in the square-of-curvature model of the literature: it equals $A_{s}$ for $b$ between $2.4 \times 10^{5}$ and $2.6 \times 10^{5}$. These numbers are not results of the series; they say only that this variable offers no mechanism without a chosen number and a state the series does not grant.

\emph{A comparison of size only.} Taking the curvature spectrum as the inverse of the trace part of the stress two-point function of a three-dimensional theory \cite[Eq.~(16)]{McFaddenSkenderis2009}, as read, needs $16/(\pi^{2}A_{s})$, between $7.6 \times 10^{8}$ and $7.9 \times 10^{8}$, minimally coupled field components of that three-dimensional theory, to which fermions and conformally coupled scalars contribute nothing. The stored counts $8$, $296$, $888$, $1008$, $1016$ are counts of four-dimensional fields, most of them fermions and vectors; that they are smaller by factors of more than $7 \times 10^{5}$ is a comparison of size and nothing more. Transport-absent in mechanism.

## technical
The stored trace-anomaly result leaves three ways for a route that uses the wall of a radiation-type descent: the collar only, no field equation at the wall, or added content whose Euler weight cancels that of the fermions and vectors. The third way is the one for which the literature offers a mechanism for the primordial spectrum, the scalars of scaling dimension zero of Boyle and Turok. This result follows that way to its end with the store's own numbers and objects. The count is linear algebra on three weight vectors. The stored Fact (c) fixes the weights of a weight-zero scalar as $(-28, -8, 2)$; the Weyl field, the vector and the weight-zero scalar then satisfy one linear relation (four of the first plus one of the second plus three of the third vanish in all three counts), so they span a plane, and the scalar of weight $-1$, with weights $(1, 1, 1)$, is not in it. Hence any elementary scalar blocks the triple cancellation whatever else is present, and for the stored forty-eight and twelve the two anomaly conditions differ by $20n' = 720$, which gives thirty-six and no scalar. The order is a commutator: pushing $\Box^{j}$ through the special conformal generator leaves $4j(\Delta + j - 2)$ times a first derivative of $\Box^{j - 1}$, so each power of $\Box$ is covariant at one dimension only, $\Delta = 2 - j$, and weight zero ($\Delta = 0$) pairs with $j = 2$. The same statement appears in the store's tractor calculus: the Thomas operator lowers the weight by one and at weight $-1$ degenerates to the wave operator, so two applications to a weight-zero density give $\Box^{2}$, while a single application contracted with the frozen point gives $\Box$, the equation of the stored mass dictionary. The source question is settled for the conformal algebra by a blade count: a basis blade commutes with a bivector blade exactly when it contains both or neither of its two vectors, so the Lorentz-invariant weight-zero blades contain all or none of the four spacetime vectors and both or neither of $e_{\pm}$. Clause (vii) uses the Fischer decomposition to count biharmonic polynomials and reads them as the conformal-energy levels of the weight-zero module; the regulated sum then differs from twice the scalar's by $\sum k f(k/L)$, which is where the $L^{2}$ term comes from. The source's other suggestion for the thirty-six, the components of the curvature operator, is dismissed by the same tests: the commutant of the Lorentz action on bivectors is two-dimensional, the stored cyclic identity leaves twenty components, and the operator has weight $-2$. Clause (viii) is an identity among the stored expressions for the Euler density and the scalar curvature on the Robertson-Walker field; its consequence is that the fourth-order term of the trace that is linear in $\ln a$ comes entirely from the coefficient $b$, which is why the size of a fluctuation of the conformal factor, were it given a state, would be a free number unless $b$ is tied to $\alpha$; the numbers that follow under such hypotheses are in the Reading and are not results.

## lay
There is a published idea for where the faint ripples of the early universe came from that needs no period of inflation. It adds thirty-six new fields of an unusual kind, fields that carry no scale at all. Empty space filled with such fields has ripples of the same strength at every size, which is close to what is observed. The same thirty-six fields also cancel a quantum effect that, in this series, prevents the universe from starting at a smooth wall. So the idea looked like a way to solve two of the series' problems at once.

This result tests whether the series can use it. It cannot, as things stand, for two reasons. The first is a matter of counting and is exact. The cancellation works only if the number of ordinary scale-carrying fields of the simplest kind is zero, as the authors of the idea themselves say. The series has eight of them, the components of its two Higgs-like fields. With those eight present no number of the new fields does the job. The second reason is that, as far as a search of the series' stored results shows, it has nowhere to get the thirty-six from. Its main algebra does contain a natural piece of size thirty-six, but only two of those thirty-six elements have the right character; the rest are directions and planes in spacetime, not scale-free numbers. The authors of the idea also point to the thirty-six components of the curvature of spacetime; those fail the same tests, since only twenty are independent and they carry a scale. The result also shows why such fields are unusual: a scale-free field cannot obey the ordinary wave equation without help from a fixed scale, and must obey an equation with four derivatives.

One quantity in the series comes close to this character: the logarithm of the size of the universe, which shifts by a fixed amount when all scales are changed. Treating its jitter as the source of the ripples, under two further assumptions the series does not make, gives ripples about twenty million times too strong, unless a number the series leaves free is chosen to fit. That is not an explanation, and the number is not a result of the series. The series still has no mechanism for the ripples, and this route to one is now closed unless the series changes what its Higgs-like fields are.

## one-liner
With the stored anomaly weights, forty-eight Weyl fields and twelve vectors are cancelled in both weights by a whole number of weight-zero scalars only if there is no scalar of weight $-1$ (the source's own condition), and then by $36$; the stored eight scalar components ask for $\tfrac{254}{7}$ and $37$; $\Box^{j}K_{b}^{(\Delta)} - K_{b}^{(\Delta + 2j)}\Box^{j} = 4j(\Delta + j - 2)(e_{b} \cdot \nabla)\Box^{j - 1}$, so weight zero pairs with $\Box^{2}$; $\Cl(2,4)$ has four Lorentz-invariant weight-zero elements, two in its 36-dimensional part odd under reversion; and on the Robertson-Walker field $a^{4}(\mathcal{E} + \tfrac23\Box\mathcal{R}) = 4(\ln a)''''$. That the store holds no source of thirty-six such fields is argued, from a search.
