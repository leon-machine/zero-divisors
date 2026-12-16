---
id: synthesis.stored-contact-term-with-the-unit-against-the-unseen-form-at-four-modes
kind: claim
version: 1
title: 'Stored contact term with the unit against the unseen form at four modes, under (W) and (D)'
status: proved
region: synthesis
subject: clifford-structure
tags: [finite-models, grading-and-parity, measurement-and-records]
proposed_by:
  kind: ai
  session: 2026-12-16-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-16-daily
review: draft
derivations:
- name: main
  uses:
  - field-theory.contact-interactions-tower@4
  - synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_stored_contact_term_on_four_modes_and_its_exchange_part
- kind: check
  ref: check.py::check_separating_generator_and_rational_rotations_on_a_standard_flag_atom
- kind: check
  ref: check.py::check_lie_algebra_of_the_free_phases_and_the_contact_term_has_dimension_26
- kind: check
  ref: check.py::check_lie_algebra_of_the_split_bivectors_and_the_contact_term_has_dimension_127
lineage:
  motivated_by:
  - synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection
  - synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes
  - synthesis.premise-positivity-of-values
  - one-relation.recorded-sectors-superselected-premise
  - field-theory.composite-scalars-mean-field-level
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against the question left by the stored result on the unseen form at four modes and repeated in its
    companion on the stored record coupling: does a stored interaction of the field theory generate maps that
    separate the non-positive functionals from states? Verdict: yes, with the unit of rule U1; on the family
    of that result the functionals with |c| > 1 are excluded under two named hypotheses, (W) and (D), and,
    argued by standard Lie theory over the real numbers and not proved, positivity on the rational even
    subalgebra of four modes is reduced to (W) and (D); it is not derived, and no independence statement is
    made. What is new against the companion result: the generator is not a coupling written by hand but the
    stored current-current term of two species, its separating part is the stored scattering amplitude, the
    record is an occupation pattern of the very modes whose numbers the free evolution conserves (where the
    phase flows of the companion show nothing), and the Lie algebra it generates with the twelve bivectors of
    the split is, by exact rank, the space of all anti-self-adjoint even elements with equal traces on the two
    parity blocks. In the map of a system before its record nothing is recorded first: the scattering turns
    the coherence that the unseen form carries between a pattern and its complement into a population, so the
    value read is not interference across a record. Scalars: the contact term has coefficients in
    span{1, I_4} (its exchange coefficient is not rational) and is self-adjoint, so it is not itself the
    generator of a unitary; every clause that uses it as a generator uses I_4 H, as the conventions write
    evolution. The separating rotations themselves have rational coefficients, and are obtained from I_4 H
    only with the unit. Tests registered before the computation and their outcome: the stored term is not
    a polynomial in the mode numbers and its exchange part does not vanish (so it does separate); the
    separating record is named (an atom of the standard flag, modes that each pair a generator of square +1
    with one of square -1); the two hypotheses are not found stored, so the verdict is a reduction; the Lie
    closure with the split bivectors is the 127-dimensional space named above, and with the free phases only
    a proper subalgebra (dimension 26 of 36), where the surviving cone is not the cone of states; the trace and the states get no
    negative weight. The computations are at the first configuration of the stored check of the contact term;
    the exchange coefficient, the trace and the slope quoted are values at that configuration. The two dimensions of clause (iii) were
    recomputed at the other five configurations of the stored check, with the same values, outside the check. Premises: the stored contact term (its construction and its amplitude)
    and the stored four-mode theorem (the functionals and their flag-sector weights). Prior art, from memory
    and not read in this session, not used as a premise: bilinear gates of fermion modes with one quartic gate
    generate every parity-preserving unitary (Bravyi and Kitaev, Fermionic quantum computation); here the
    statement needed is proved by an exact rank. Ledger: transport-convenient. The four modes are planes of
    the tower, each adding one direction that squares to +1 and one that squares to -1, and the split into
    the two kinds is what defines flags and the unseen form; the algebra used is that of four fermion modes
    with a current-current term and is reachable without the transport principle.
---

## formal
\emph{Setting.} As in Theorem \claimref{synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block} (the four-mode theorem): $\Cl_{\Q}(4,4)$ with generators $e_{j}$, $f_{j}$, $j = 1, \dots, 4$, $Q(e_{j}) = 1$, $Q(f_{j}) = -1$; the adjoint $\dagger$ the linear extension of the inverse on blades; $v_{j} = \tfrac12(e_{j} + f_{j})$ (it creates), $w_{j} = v_{j}^{\dagger}$, $\mathrm{on}_{j} = v_{j}w_{j}$, $\mathrm{off}_{j} = w_{j}v_{j}$, $P_{0} = \mathrm{off}_{1}\mathrm{off}_{2}\mathrm{off}_{3}\mathrm{off}_{4}$, $s_{I} = v_{i_{1}}\cdots v_{i_{m}}P_{0}$; a mode pairs a vector of the span of the $e_{j}$ with one of the span of the $f_{j}$, the standard flag has the modes $(e_{j}, f_{j})$ and its atoms are the sixteen products of one of $\mathrm{on}_{j}$, $\mathrm{off}_{j}$ for each $j$; $B_{-} = f_{1}f_{2}f_{3}f_{4}$ and $\tau_{c}(x) = \br{(1 + cB_{-})x}_{0}$, which has the value $\tfrac1{16}$ on every atom of every flag and is a state exactly when $|c| \le 1$ (clause (iii) of that theorem). \emph{The unit.} Adjoin $\gamma_{0}, \dots, \gamma_{3}$ orthogonal to the $e_{j}$, $f_{j}$ with $Q(\gamma_{0}) = 1$, $Q(\gamma_{i}) = -1$, and let $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$: $I_{4}^{2} = -1$, $I_{4}^{\dagger} = -I_{4}$, and $I_{4}$ commutes with every $e_{j}$, $f_{j}$. Numbers are the elements $a + bI_{4}$, $a, b \in \Q$. $\mathcal{E}$ is the algebra of even elements of $\Cl_{\Q}(4,4)$ with numbers as coefficients; an even unitary is $u \in \mathcal{E}$ with $uu^{\dagger} = 1$; $\tau_{c}$ is extended to $\mathcal{E}$ linearly over the numbers. $\mathcal{E}$ acts on the span of the sixteen $s_{I}$ by left multiplication and preserves the span of the eight with $|I|$ even and of the eight with $|I|$ odd (the two parity blocks).

\emph{The stored contact term.} $H$ is the current-current term $J_{A}\cdot J_{B}$ of Proposition \claimref{field-theory.contact-interactions-tower} at coupling $1$: two species of massless spinor modes, species $A$ on modes $1$ and $3$ with momenta $k_{1}$, $k_{3}$, species $B$ on modes $2$ and $4$ with momenta $k_{2}$, $k_{4}$, built as that proposition builds it, at the configuration $k_{1} = 5\gamma_{0} + 3\gamma_{1} + 4\gamma_{2}$, $k_{2} = 5\gamma_{0} - 3\gamma_{1} - 4\gamma_{2}$, $k_{3} = 5\gamma_{0} + 5\gamma_{3}$, $k_{4} = 5\gamma_{0} - 5\gamma_{3}$ with the spinors of its check. Put $X = v_{3}v_{4}w_{2}w_{1}$ (it carries the pattern with modes $1, 2$ occupied to the pattern with modes $3, 4$ occupied) and $E_{0} = \mathrm{on}_{1}\mathrm{on}_{2}\mathrm{off}_{3}\mathrm{off}_{4}$, an atom of the standard flag.

\emph{Two hypotheses, named for the reading and used in no clause.} (W) the weight of a record with projector $E$ after a map $u$ is the value of the functional on $uEu^{\dagger}$. It is applied here to the maps $x \mapsto uxu^{\dagger}$ of the whole of a system and its record, $u$ an even unitary of $\mathcal{E}$ (coefficients in $\mathrm{span}\{1, I_{4}\}$), and to functionals linear over the numbers. (D): the stored contact term acts before records, with the unit as the conventions write evolution (rule U1, the generator $I_{4}H$ of a self-adjoint $H$): the maps $x \mapsto uxu^{\dagger}$ with $u$ in the one-parameter groups of the elements of the Lie algebra $\mathfrak{g}_{1}$ of clause (iii) (form (D1)), or of $\mathfrak{g}_{2}$ (form (D2)), occur before records that are atoms of the standard flag.
\begin{enumerate}
\item[(i)] \emph{(The stored contact term on four modes; proved by exact computation at the stated configuration.)} $H$ lies in $\mathcal{E}$ (its part in the algebra of the $\gamma_{\mu}$ is a number), $H^{\dagger} = H$, and $H$ commutes with the charges $\mathrm{on}_{1} + \mathrm{on}_{3}$ and $\mathrm{on}_{2} + \mathrm{on}_{4}$. Under the commuting maps $x \mapsto [\mathrm{on}_{j}, x]$ it is a sum of parts of weights in $\{-1, 0, 1\}^{4}$, and its part of weights $(-1, -1, +1, +1)$ is
\[
m\,X, \qquad m = \tfrac{3}{20} + \tfrac15 I_{4}, \qquad |m|^{2} = \tfrac1{16} ,
\]
where $m$ is the stored tower matrix element $J_{A}(3,1)\cdot J_{B}(4,2)$ of that proposition, the amplitude of the scattering of the two quanta (by that proposition its squared modulus is a quarter of $s^{2}$, $s = Q(k_{1} + k_{2})$ the squared invariant mass of the pair, times the normalisation constants of the four spinors, at every configuration that proposition tests; it does not vanish at those). The part of weight zero is a polynomial in the $\mathrm{on}_{j}$ and commutes with every atom of the standard flag; $H$ itself does not. \emph{Scalars.} $H$ has coefficients in $\mathrm{span}\{1, I_{4}\}$ ($m$ is not rational) and is self-adjoint, so it is not itself the generator of a unitary; $I_{4}H$ is antisymmetric for the adjoint, and every use of $H$ as a generator below is with the unit. $T$ and its rotations in (ii) have rational coefficients but are obtained from $I_{4}H$ only with the unit.
\item[(ii)] \emph{(The separating generator and its rotations; proved.)} Let $D_{j}(x) = [I_{4}\,\mathrm{on}_{j}, x]$. Then
\[
Y_{2} = \tfrac12\,(1 - D_{1}D_{2})\,D_{1}^{2}D_{2}^{2}D_{3}^{2}D_{4}^{2}\,(I_{4}H) = I_{4}\,(mX + \bar m X^{\dagger}), \qquad Y_{3} = D_{1}Y_{2} = mX - \bar m X^{\dagger},
\]
and with $m = a + bI_{4}$
\[
T = X - X^{\dagger} = \frac{a\,Y_{3} - b\,Y_{2}}{a^{2} + b^{2}} ,
\]
an element with rational coefficients of the Lie algebra generated by the $I_{4}\,\mathrm{on}_{j}$ and $I_{4}H$; $T$ is even, $T^{\dagger} = -T$, $T^{3} = -T$. For $C, S \in \Q$ with $C^{2} + S^{2} = 1$, $u_{C,S} = 1 + (1 - C)T^{2} + ST$ is an even unitary with rational coefficients, a point of the one-parameter group of $T$, and
\[
\tau_{c}\bigl(u_{C,S}\,E_{0}\,u_{C,S}^{\dagger}\bigr) = \frac{1 - 2CS\,c}{16} \qquad \text{for every } c ,
\]
while $\tau_{c}(E_{0}) = \tfrac1{16}$. With $2CS = \pm(h^{2} - 1)/h^{2}$ ($h = 5, 29, 169, \dots$) the weight is negative for every $|c| > h^{2}/(h^{2} - 1)$ of the right sign, so every $\tau_{c}$ with $|c| > 1$ has a negative weight on an atom of the standard flag after a rational rotation generated from the stored contact term and the phase flows of the mode numbers; for $|c| \le 1$ and for the trace no weight is negative. \emph{Without the phase flows.} $G = 4\,Y_{2}$ (recall $|m| = \tfrac14$) has $G^{\dagger} = -G$, $G^{3} = -G$, and its rotations give $\tau_{c}(uE_{0}u^{\dagger}) = (1 + \tfrac45\cdot 2CS\,c)/16$: the rotation generated by the exchange part of $I_{4}H$ sees $c$ through the part of $m$ along the unit, $4b = \tfrac45$ here, and the phase flow of one mode number turns that phase.
\item[(iii)] \emph{(The Lie algebras; computed by exact rank at the stated configuration.)} Let $\mathfrak{g}_{1}$ be the real Lie algebra generated under the commutator by $I_{4}\,\mathrm{on}_{1}, \dots, I_{4}\,\mathrm{on}_{4}$ and $I_{4}H$, and $\mathfrak{g}_{2}$ the one generated by the twelve bivectors $e_{i}e_{j}$, $f_{i}f_{j}$ ($i < j$), the generators of the rotors that respect the split, and $I_{4}H$. Then $\dim\mathfrak{g}_{1} = 26$; it lies in the space, of dimension $36$, of the elements of $\mathcal{E}$ antisymmetric for the adjoint that commute with the two charges. The twelve bivectors span a Lie algebra of dimension $12$. And
\[
\dim\mathfrak{g}_{2} = 127 :
\]
$\mathfrak{g}_{2}$ is the space of all elements of $\mathcal{E}$ antisymmetric for the adjoint whose traces on the two parity blocks are equal (the antisymmetric elements have real dimension $128$; the bivectors have trace zero on each block and $I_{4}H$ has the trace $\tfrac74 I_{4}$ on both). The one direction missing, $I_{4}$ times the parity, commutes with $\mathcal{E}$ and gives the identity map.
\item[(iv)] \emph{(A second family; proved.)} Let $y = s_{12} + s_{34}$, $\Pi = \tfrac12 yy^{\dagger}$, an idempotent with $\br{\Pi}_{0} = \tfrac1{16}$, and $\lambda_{k}(x) = \br{(1 - k\Pi)x}_{0}$. Then $\lambda_{k}(\Pi) = (1 - k)/16$, so $\lambda_{k}$ is not positive for $k > 1$, and
\[
\br{\Pi\;u_{C,S}E_{0}u_{C,S}^{\dagger}}_{0} = \frac{1 + 2CS}{32}, \qquad \lambda_{k}\bigl(u_{C,S}E_{0}u_{C,S}^{\dagger}\bigr) = \frac{1 - \tfrac k2(1 + 2CS)}{16} ,
\]
which at $k = \tfrac32$, $C = \tfrac35$, $S = \tfrac45$ is $-\tfrac{47}{1600}$.
\end{enumerate}
\emph{Reading (argued).} \emph{The question.} The stored result on the unseen form, \claimref{synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection}, left open whether a stored interaction generates a map, between a system and its record, that separates the functionals $\tau_{c}$, $|c| > 1$, from states. By (i) and (ii) the stored contact term does, with the unit: the element $f_{1}f_{2}f_{3}f_{4}$ pairs each occupation pattern with its complement, the sector with one quantum of each species contains the pattern of modes $1, 2$ and its complement, and the element of $H$ between them is the stored scattering amplitude. The record that shows it is an occupation pattern of the four modes themselves, each of which pairs a generator of square $+1$ with one of square $-1$; no mode made of two generators of one sign is used, and the rotations that show it have rational coefficients. \emph{Against the companion result.} The result filed with this one, \claimref{synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes}, treats the model coupling of a record that the store writes by hand, and shows that with the unit the phase flow of mode numbers already separates the $\tau_{c}$ on a flag that is not the flag of those numbers. On the standard flag, the flag of the numbers that the free evolution conserves, phase flows and the part of $H$ of weight zero fix every atom and show nothing; what moves weight between a pattern and its complement there is the exchange part of the contact term. That result also bounds what maps generated by bilinear elements can do on functionals of the kind of (iv), for the idempotent $\Pi_{+} = \tfrac12 y_{+}y_{+}^{\dagger}$, $y_{+} = s_{\emptyset} + s_{1234}$, and its images under products of its eight self-adjoint generators $e_{j}$, $I_{4}f_{j}$. Here $\Pi = g\Pi_{+}g^{-1}$ with $g = e_{1}(I_{4}f_{2})$, a product of two of those generators (computed), so by that result the functionals $\lambda_{k}$, $1 < k \le 2$, of (iv) have no negative weight on a flag record after any map generated by bilinear elements with the unit, and (iv) shows that the rotation obtained from the contact term gives one. \emph{What is read.} In (ii) no record precedes the map: the scattering turns the coherence that $B_{-}$ carries between a pattern and its complement into a population, so the value read is not interference across a record. \emph{The hypothesis that only maps sending flags to flags occur before a record.} It is not compatible with (D): the rotations of (ii) do not send the standard flag to a flag. \emph{Verdict on the family.} Under (W) and (D1) the functionals $\tau_{c}$ with $|c| > 1$ are excluded. This is a reduction to (W) and (D), not a derivation: (W) is not stored for functionals outside Premise \claimref{synthesis.premise-positivity-of-values}, and no stored result says that the contact term, or any interaction of the field theory, acts between a system and its record. \emph{The even subalgebra (argued; standard Lie theory, not proved here).} Under (D1) alone the maps commute with the two charges, every image $uEu^{\dagger}$ of an atom of the standard flag commutes with them, and a functional that vanishes on the commutant of the charges has all these weights zero; so the surviving cone is not the cone of states, and it contains a space of functionals of dimension $128 - 36 = 92$ over the numbers. Under (D2), by (iii) the group generated over the real numbers contains the special unitary group of each parity block, which is transitive on the rays of the block; the atoms of the standard flag are the projectors on the sixteen $s_{I}$; so a functional on $\mathcal{E}$, linear over the numbers and real on self-adjoint elements, with $\lambda(uEu^{\dagger}) \ge 0$ for all such $u$ and atoms $E$ is non-negative on every $xx^{\dagger}$, $x \in \mathcal{E}$: under (W) and (D2) such a functional is non-negative on every $xx^{\dagger}$, and its restriction to the rational even subalgebra satisfies the positivity clause of Premise (P), which is stated over an ordered field. This paragraph is argued and not proved; it concerns the Lie algebra's group over the real numbers. The step from the Lie algebra to the group and the transitivity are cited, not machine-checked, and use the real numbers. \emph{Limits.} Nothing here derives Premise (P) or shows it independent of the stored premises. The computations are at one configuration of the stored check; the exchange part is nonzero at the configurations the stored proposition tests; $m$, the trace $\tfrac74 I_{4}$ and the slope $\tfrac45$ are values at the first configuration. The dimensions $26$ and $127$ are the same at the other five configurations of the stored check (computed by the same closures, outside the check of this result, which runs the first configuration only). Odd elements and more than four modes are not treated. Transport-convenient.

## technical
The stored result on the unseen form showed that the functionals $\tau_{c}$ of four modes, which are not states for $|c| > 1$, have the trace's weight on every flag sector, and asked whether a stored interaction generates a map that exposes them. The stored current-current term of two species, restricted to four modes, is examined here.

The term conserves the number of each species. In the sector with one quantum of each there are four occupation patterns, forming two pairs of complements, and the element $f_{1}f_{2}f_{3}f_{4}$ pairs exactly complements. The part of the term that carries the pattern with modes $1, 2$ occupied to its complement is $mX$ with $m$ the stored scattering amplitude, which is not zero. With the unit of the conventions the term is a generator, and nested commutators with the phase flows of the mode numbers isolate $T = X - X^{\dagger}$, an element with rational coefficients. Its rotations carry the atom $E_{0}$ of the standard flag to projectors on which $\tau_{c}$ takes the value $(1 - 2CSc)/16$, negative for every $|c| > 1$ at suitable rational angles.

By exact rank the Lie algebra generated by the phase flows and the term has dimension $26$, inside the $36$ dimensions that commute with the two charges, and the Lie algebra generated by the term and the twelve bivectors of the split has dimension $127$, which is the space of all anti-self-adjoint even elements with equal traces on the two parity blocks. So, argued by standard Lie theory over the real numbers and not proved here, non-negative weights of occupation records after every map of the second group force non-negative values on every $xx^{\dagger}$, and on the rational even subalgebra the positivity clause of Premise (P).

Two hypotheses carry the conclusion and are not stored: that the weight of a record after a map is the functional on the transformed projector, and that the contact term acts before records. On the family $\tau_{c}$ the functionals with $|c| > 1$ are excluded under them; positivity on the rational even subalgebra is reduced to them by the argued step; it is not derived. The numbers $m$, $\tfrac74$ and $\tfrac45$ are values at the first configuration of the stored check. Transport-convenient.

## lay
Earlier results found a family of fake probability assignments for four of the series' basic two-state systems: they give every ordinary yes-or-no pattern the right frequency, yet some of them would give a negative frequency to a certain combined question. Whether they can be ruled out depends on what can happen to the systems before they are read.

This result looks at an interaction the series already holds: the simplest collision of two kinds of particle. It turns out that the collision itself does what is needed. When one particle of each kind is present, the collision can move the pair from one pair of states to exactly the opposite pair, and the strength with which it does so is the collision's own scattering strength, which is not zero at the configurations computed. Letting that happen for a suitable time and then reading the ordinary yes-or-no pattern gives a negative frequency for every fake assignment, and never for a genuine one.

Combined with the simplest rotations of the systems, the collision generates, by a standard argument not checked by machine, every transformation that keeps the number of particles even or odd, so under the two assumptions below only genuine probability assignments survive on that part of the algebra.

The conclusion rests on two assumptions that the series has not adopted: that frequencies after a transformation are read in the natural way, and that such a collision can take place before the reading. So the positivity of probabilities is narrowed to those two assumptions, not derived.

## one-liner
With the unit $I_{4}$ of the conventions, the stored current-current contact term on four modes has the stored scattering amplitude $m = \tfrac{3}{20} + \tfrac15 I_{4}$ at the first configuration of the stored check as the coefficient of the exchange $X = v_{3}v_{4}w_{2}w_{1}$ between an occupation pattern and its complement; nested commutators with the phase flows of the mode numbers give the rational generator $X - X^{\dagger}$, whose rational rotations carry an atom of the standard flag to projectors with $\tau_{c}$-weight $(1 - 2CSc)/16$, negative for every $|c| > 1$ at suitable angles; the Lie algebra generated by the term and the twelve bivectors of the split has dimension $127$ there, all anti-self-adjoint even elements with equal traces on the two parity blocks (with the phase flows alone: $26$ of the $36$ that commute with the two charges); so under two hypotheses that are not stored, (W) the weight of a record after a map and (D) the contact term acting before records, the functionals $\tau_{c}$, $|c| > 1$, are excluded, and (argued, by standard Lie theory over the real numbers) positivity on the rational even subalgebra of four modes is reduced to (W) and (D); it is not derived.
