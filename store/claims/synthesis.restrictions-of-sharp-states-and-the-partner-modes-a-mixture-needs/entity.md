---
id: synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs
kind: claim
version: 1
title: 'Restrictions of sharp states, and the partner modes a mixture needs'
status: proved
region: synthesis
subject: clifford-structure
tags: [measurement-and-records, finite-models, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.std-algebra.clifford-algebra
derivations:
- name: main
  uses:
  - synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional@1
  - synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp@1
  - synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three@1
  - tower.ladder-pairs-satisfy-car-vectors@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_atoms_of_a_mode_algebra_are_in_the_orbit_of_the_vacuum
- kind: check
  ref: check.py::check_restriction_of_a_sharp_state_is_the_mixture_of_its_partner_components
- kind: check
  ref: check.py::check_one_mode_with_one_partner_the_weight_ratio_is_a_square
- kind: check
  ref: check.py::check_weight_one_third_needs_two_partners_and_seven_eighths_three
- kind: check
  ref: check.py::check_weight_in_a_field_with_two_orderings_has_negative_norm
- kind: check
  ref: check.py::check_a_state_of_one_mode_has_a_sharp_extension_and_one_sharp_on_no_atom
lineage:
  motivated_by:
  - state-selection.partner-purification-are-canonical
  - one-relation.measure-indifference-borns-rule-located
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against the Born part of op.positivity-of-values, as the companion of
    synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp, whose Reading names
    Hypothesis (GS), sharpness of the state of the whole. This result decides what (GS) costs on a part: which
    states of l modes are restrictions of a sharp state of l + m modes, exactly, over an ordered field. As in
    the companion, every clause is about states (functionals meeting the three clauses of Premise (P)); the
    premise is not used and no assumes edge is declared. What is classical and what is placement. Classical,
    cited from memory, nothing looked up in this session and nothing imported: purification of a mixed state
    and the thermofield double (stored over the reals for one faithful mode:
    state-selection.partner-purification-are-canonical, singularity.purity-output-partner-commutant); the
    partial trace of a fermionic pure state; that a non-negative rational form is a sum of squares with a
    bounded number of terms; representation of numbers by sums of two, three and four squares (the store
    holds the four-square theorem and the exclusion of 7 as a sum of three rational squares, pinned here).
    Placement, which is what is claimed: the restriction formula in the mode algebra with no sign from the
    grading (odd cross terms have scalar part zero), over any ordered field and without square roots; the
    exact count of partner modes for one mode over the rationals (one, two or three, each occurring), which
    is the arithmetic of the Boltzmann weight; and a field with two orderings in which a state of (P) is the
    restriction of no sharp state. Kill condition registered before computing (K-f): a rational one-mode
    weight t with t/(1 - t) not a square that is the restriction of a two-mode atom, or a rational state on l
    modes that is no restriction at any m; neither occurred (the first is excluded by clause (iv)(a), the
    second by (iii)(c)). What it does to the question of sharpness: over the rationals and over a field in
    which positive elements are squares, every state of a system is the restriction of a sharp state of the
    system with partner modes and also of a state that is sharp on no atom, so no condition on the values of
    the system's own elements decides (GS): on that scope it is independent, which is an independence on the
    scope of one subalgebra and not a model of the whole premise set. Not settled: whether partner modes are
    physical modes; l modes with fewer than l + 2 partners over the rationals beyond one mode; ordered
    fields other than the two kinds named. Convention: on the mode algebras used here v annihilates (v Pi_0 = 0) and n = w v is the occupied
    projector; synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records uses the
    tower's labelling, in which v creates and the same element w v is the off test. Ledger: transport-absent.
---

## formal
Let $k$ be an ordered field and $\mathcal{B} = \Cl_{k}(\ell + m, \ell + m)$ the algebra of $\ell + m$ modes of Proposition \claimref{tower.ladder-pairs-satisfy-car-vectors}: $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = v_{j}^{\dagger} = \tfrac12(e_{j} - f_{j})$, $p_{j} = f_{j}e_{j}$, $n_{j} = w_{j}v_{j}$, (here $v_{j}$ annihilates, $v_{j}\Pi_{0} = 0$, and $n_{j}$ is the occupied projector; the companion result \claimref{synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records} uses the tower's labelling, in which $v_{j}$ creates and $w_{j}v_{j}$ is the off test), with the blade inverse $\dagger$, the scalar part $\tau = \langle\cdot\rangle_{0}$, atoms, states, densities and mixtures as in Theorems \claimref{synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional} and \claimref{synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp} (a state is a $k$-linear functional that is normalised, non-negative on every $xx^{\dagger}$ and real; that values are given by a state, Premise (P), is not used). Let $\mathcal{A}$ be the subalgebra generated by the first $\ell$ modes (the \emph{system}); the other $m$ modes are the \emph{partner modes}. $\Pi_{0} = \prod_{j}\tfrac12(1 + p_{j})$ is the vacuum projector of $\mathcal{B}$, $\Pi_{0}^{\mathcal{A}}$ that of $\mathcal{A}$; for a set $T$ of modes $w_{T}$ is the product of the $w_{j}$, $j \in T$, in increasing order. For $y$ with $y\Pi_{0} \ne 0$ write $\Pi_{y} = y\Pi_{0}y^{\dagger}/n_{y}$ for the atom of the orbit of the vacuum. The \emph{restriction} of a functional on $\mathcal{B}$ is its restriction to $\mathcal{A}$; a state $\omega$ on $\mathcal{A}$ \emph{has a sharp extension with $m$ partner modes} if it is the restriction of a state of $\mathcal{B}$ sharp on an atom.
\begin{enumerate}
\item[(i)] \emph{(Atoms of a mode algebra; proved.)} Every atom of $\Cl_{k}(\ell,\ell)$ is $\Pi_{y}$ for some $y$, and its corner is its multiples. So the sharp states of a mode algebra are exactly the functionals $x \mapsto \langle\Pi_{0}y^{\dagger}xy\rangle_{0}/\langle\Pi_{0}y^{\dagger}y\rangle_{0}$.
\item[(ii)] \emph{(The restriction of a sharp state; proved.)} The elements $w_{S}w_{T}\Pi_{0}$, $S$ a set of system modes and $T$ a set of partner modes, are a basis of $\mathcal{B}\Pi_{0}$, orthogonal for $\langle x^{\dagger}y\rangle_{0}$. So every $y\Pi_{0}$ is $\sum_{T}a_{T}w_{T}\Pi_{0}$ with uniquely determined \emph{components} $a_{T}$ in the span of the $w_{S}$, and
\[
\omega_{\Pi_{y}}\big|_{\mathcal{A}} = \sum_{T}\frac{N_{T}}{N}\,\omega_{\Pi_{a_{T}}}, \qquad N_{T} = \frac{\langle\Pi_{0}^{\mathcal{A}}a_{T}^{\dagger}a_{T}\rangle_{0}}{\langle\Pi_{0}^{\mathcal{A}}\rangle_{0}}, \quad N = \sum_{T}N_{T},
\]
the sum over the $T$ with $a_{T} \ne 0$, where $\Pi_{a_{T}}$ is the atom of $\mathcal{A}$ in the orbit of $\Pi_{0}^{\mathcal{A}}$ and $N_{T}$ is the sum of the squares of the coefficients of $a_{T}$. No sign from the grading enters, for elements of either parity. Conversely every family $(a_{T})$, not all zero, arises from $y = \sum_{T}a_{T}w_{T}$. Hence a state on $\mathcal{A}$ has a sharp extension with $m$ partner modes exactly when its density is a positive multiple of $\sum_{i=1}^{2^{m}}a_{i}\Pi_{0}^{\mathcal{A}}a_{i}^{\dagger}$ for some $a_{1}, \dots, a_{2^{m}} \in \mathcal{A}$.
\item[(iii)] \emph{(How many partner modes; proved.)} (a) A state with a sharp extension with $m$ partner modes is a mixture of at most $2^{m}$ atom functionals; a state that is \emph{faithful} ($\omega(yy^{\dagger}) > 0$ for $y \ne 0$) needs $m \ge \ell$. (b) If every positive element of $k$ is a square, every state on $\ell$ modes has a sharp extension with $\ell$ partner modes. (c) Over $k = \Q$ every state on $\ell$ modes has a sharp extension with $\ell + 2$ partner modes. (d) For $m \ge 1$ every state on $\mathcal{A}$ is also the restriction of a state of $\mathcal{B}$ that is sharp on no atom (the state of $\mathcal{B}$ with the same density). So in cases (b) and (c) no condition on the values of the elements of $\mathcal{A}$ decides whether the state of $\mathcal{B}$ is sharp.
\item[(iv)] \emph{(One mode; proved.)} The states of $\Cl_{k}(1,1)$ are the functionals with density $1 + \alpha e + \beta p$, $\alpha^{2} + \beta^{2} \le 1$; the occupation state of weight $t$, density $2(t\,n + (1 - t)(1 - n))$, is $\alpha = 0$, $\beta = 1 - 2t$.
\begin{enumerate}
\item[(a)] \emph{One partner.} The state has a sharp extension with one partner mode exactly when $1 - \alpha^{2} - \beta^{2}$ is a square in $k$; for $1 - \alpha^{2} - \beta^{2} = d^{2}$ it is the restriction of the state sharp on the atom of $\bigl((1 + \beta) + \alpha w_{0} + d\,w_{0}w_{1}\bigr)\Pi_{0}$ (of $w_{0}\Pi_{0}$ if $\beta = -1$). For the occupation state with $0 < t < 1$ the condition is that $t/(1 - t)$ is a square $q^{2}$, and then the atom is that of the even element $(1 + q\,w_{0}w_{1})\Pi_{0}$, with weight $q^{2}/(1 + q^{2})$ on each of the two modes.
\item[(b)] \emph{Two partners.} The occupation state of weight $t$, $0 < t < 1$, has a sharp extension with two partner modes exactly when $t/(1 - t)$ is a sum of three squares in $k$.
\item[(c)] \emph{Over $\Q$.} Three partner modes suffice for every state of one mode. The weight $\tfrac13$ needs exactly two ($\tfrac12$ is not a square; $\tfrac12 = \tfrac14 + \tfrac14$; the atom of $(1 + \tfrac12w_{0}w_{1} + \tfrac12w_{0}w_{2})\Pi_{0}$), and the weight $\tfrac78$ needs exactly three ($7$ is not a sum of three rational squares, clause (iv) of Theorem \claimref{synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three}; the atom of $(1 + 2w_{0}w_{1} + w_{0}w_{2} + w_{0}w_{3} + w_{0}w_{1}w_{2}w_{3})\Pi_{0}$).
\end{enumerate}
\item[(v)] \emph{(A field with two orderings; proved.)} If a state has a sharp extension with some number of partner modes, its value on every projector of $\mathcal{A}$ is a sum of squares in $k$. In $k = \Q(\sqrt{2})$ ordered with $\sqrt{2} > 0$, the occupation state of one mode with weight $t = \sqrt{2} - 1$ is a state ($0 < t < 1$) and has no sharp extension with any number of partner modes: the conjugate $-\sqrt{2} - 1$ of $t$ is negative, and the conjugate of a sum of squares is a sum of squares.
\end{enumerate}
\emph{Reading (argued, not proved).} The Gibbs state of one mode with Boltzmann weight $t/(1 - t) = e^{-\beta\varepsilon}$ is the case (iv)(a): one partner mode suffices exactly when the Boltzmann weight is a square in the field of scalars, and the atom $(1 + q\,w_{0}w_{1})\Pi_{0}$ is then the stored thermofield pair (Theorem \claimref{state-selection.partner-purification-are-canonical}, stated over the reals, where every positive number is a square). Over the rationals a Gibbs weight may need two or three partner modes. For an array of modes with Boltzmann weights $x^{2k+1}$ (the weights $\kappa(k + \tfrac12)$ at period $2\pi/\kappa$), one partner per mode suffices exactly when $x$ is a square in the scalars, the atom being that of $(1 + s^{2k+1}w_{0}w_{1})\Pi_{0}$ with $s^{2} = x$; at $x = \tfrac12$ each weight is twice a square, so not a square and a sum of two squares, and each mode needs exactly two partners, by (iv)(a), (b). For Hypothesis (GS) of the companion theorem (the state of the whole is sharp on an atom) this says: over $\Q$, and over the reals, (GS) for a system with partner modes restricts no state of the system, by (iii)(b), (c), and it is not implied by any condition on the system's values, by (iii)(d); it is a statement about the whole and can be neither derived nor refuted from the part. Over a field with more than one ordering it does restrict the part, by (v). The extension of (iii)(d) vanishes on every blade that contains a generator of the partner modes, so for one added mode it is the extension invariant under both sign changes of the new generators, the one singled out by Theorem \claimref{synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight}: that extension is never sharp on an atom, whatever the state of the system, while a sharp extension by one mode exists for one system mode exactly under (iv)(a). Whether partner modes are physical modes is not addressed.

## technical
The companion theorem shows that conditional states on records are sharp when the state of the whole is sharp (Hypothesis (GS)). This result asks what that hypothesis costs on a part: which states of $\ell$ modes are restrictions of a sharp state of $\ell + m$ modes, in the mode algebra $\Cl_{k}(\ell + m, \ell + m)$ over an ordered field.

The restriction formula. Every atom of a mode algebra is in the orbit of the vacuum projector, so a sharp state is given by an element $y\Pi_{0}$. Expanding $y\Pi_{0}$ along the occupations of the partner modes, $y\Pi_{0} = \sum_{T}a_{T}w_{T}\Pi_{0}$, the restriction to the system is the mixture of the atoms of the components $a_{T}$, weighted by their squared norms. The grading produces no sign: the cross terms that would carry one are odd and have scalar part zero. So a state has a sharp extension with $m$ partner modes exactly when its density is a sum of at most $2^{m}$ elements $a\Pi_{0}a^{\dagger}$, up to a positive factor.

Counting. A faithful state needs at least as many partner modes as system modes. If positive scalars are squares, as many suffice. Over the rationals two more suffice, by the four-square theorem (stored), applied to the weights of the mixture of the companion theorem. For one mode the count is exact: one partner mode exactly when $1 - \alpha^{2} - \beta^{2}$ is a square (for a Gibbs state, when the Boltzmann weight $t/(1 - t)$ is a square, and the atom is then the even element $(1 + q\,w_{0}w_{1})\Pi_{0}$); two for an occupation state exactly when the Boltzmann weight is a sum of three squares, by the product of the even subalgebra of $\Cl(3,0)$; three always. Weight $\tfrac13$ needs two and $\tfrac78$ needs three.

Limits. Values of a restriction of a sharp state on projectors are sums of squares, so in $\Q(\sqrt{2})$ the occupation state of weight $\sqrt{2} - 1$ is a state for the ordering $\sqrt{2} > 0$ with no sharp extension at all. And every state of a part is also the restriction of a state of the whole that is sharp on no atom. So over the rationals and the reals sharpness of the whole is independent of every condition on the part's values; this is an independence on the scope of one subalgebra, not a model of the store's premises. The mathematics is classical (purification, the thermofield double, sums of squares); what is recorded is the exact statement in the series' algebra and the arithmetic of the partner count. Transport-absent.

## lay
A blended state of a system can be the visible part of a sharp state of something larger: the system together with partner modes. This result says exactly when, in the series' algebra with fractions. The recipe is simple: write the sharp state of the whole, sort it by what the partner modes are doing, and the system's state is the blend of the pieces, each weighted by its squared size. A thermal state of one mode can be completed by a single partner exactly when its Boltzmann weight (the ratio of the chances of full and empty) is the square of a fraction. If it is not, two partners are enough when the ratio is a sum of three squares of fractions, and three partners are always enough. A chance of one third needs two partners; a chance of seven eighths needs three. With real numbers one partner always suffices, which is the well-known thermofield pair. Two cautions follow. Every state of a part is also the visible part of a whole that is not sharp, so nothing measured on the part can tell whether the whole is sharp. And in a number system with two different orderings there are states that are the visible part of no sharp state at all. The mathematics is long known; the exact counts with fractions are what is recorded.

## one-liner
In the mode algebra $\Cl_{k}(\ell + m, \ell + m)$ over an ordered field, for states in the sense of (P): the restriction to $\ell$ modes of the state sharp on the atom of $y\Pi_{0}$ is the mixture of the atoms of the $2^{m}$ components of $y\Pi_{0}$ along the partner occupations, weighted by squared norms, with no sign from the grading; a faithful state needs $m \ge \ell$, over $\Q$ $m = \ell + 2$ suffices; one mode needs one partner exactly when $1 - \alpha^{2} - \beta^{2}$ (for a Gibbs state the Boltzmann weight) is a square, weight $\tfrac13$ needs two and $\tfrac78$ three; in $\Q(\sqrt{2})$, ordered with $\sqrt{2} > 0$, the occupation state of weight $\sqrt{2} - 1$ has no sharp extension with any number of partner modes; every state is also the restriction of a state sharp on no atom.
