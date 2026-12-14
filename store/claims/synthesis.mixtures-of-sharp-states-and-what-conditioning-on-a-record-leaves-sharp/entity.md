---
id: synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp
kind: claim
version: 1
title: 'Mixtures of sharp states, and what conditioning on a record leaves sharp'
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
  - tower.ladder-pairs-satisfy-car-vectors@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_compression_by_an_atom_and_conditioning_on_an_atom
- kind: check
  ref: check.py::check_reduction_step_remainder_is_non_negative_and_annihilates_the_seed
- kind: check
  ref: check.py::check_sampled_states_are_mixtures_of_at_most_two_to_the_m_atoms
- kind: check
  ref: check.py::check_one_mode_mixtures_are_not_unique_and_the_commutative_case_is
- kind: check
  ref: check.py::check_conditioning_a_sharp_state_on_records_keeps_it_sharp_and_weights_multiply
- kind: check
  ref: check.py::check_mixed_state_conditioned_on_a_record_that_is_not_an_atom_is_sharp_on_no_atom
- kind: check
  ref: check.py::check_mixture_of_atoms_below_the_records_exists_exactly_without_interference
lineage:
  motivated_by:
  - one-relation.measure-indifference-borns-rule-located
  - one-relation.record-chain-votes-measurement-without-collapse
  - synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against the Born part of op.positivity-of-values: the stored Born account gives squared-norm weights
    under Premise (P) for a state sharp on an atom and says that physical states are not shown to be sharp.
    This result decides what can be said without that assumption and where it is needed. Every clause is a
    statement about states, the functionals that meet the three clauses of Premise (P); the premise itself
    (that values are given by a state) is not used and no assumes edge is declared. What is classical and
    what is placement. Classical, cited from memory, no source checked in this session and nothing imported:
    that a density operator is a mixture of pure states and that the mixture is not unique (the ensemble
    freedom of Schrodinger 1936 and of Hughston, Jozsa and Wootters 1993); the reduction of a non-negative
    form one direction at a time (Lagrange's reduction, the factorisation without square roots); the
    conditioning rule of Luders (1951); that conditioning a pure state gives a pure state. Placement, which
    is all that is claimed: the statements in every Cl_k(p,q) over every ordered field with the blade inverse
    as adjoint, with the reduction step written on elements (rho - rho Pi rho / c) so that corners of complex
    and quaternion type need no separate treatment and no classification of the algebras is used; weights in
    the field, no square root; the bound by the number of atoms of one blade family; the exact criterion for
    a conditional state to be sharp; and the exact models. The stored rational case (clause (v) of
    synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three: a non-negative symmetric
    rational matrix is a sum of at most 4n squares) covers rational matrix algebras with the transpose and
    uses the four-square theorem; the mixture here needs no arithmetic of the field. Kill conditions
    registered before computing. K-a: a state in some Cl_Q(p,q) with p + q at most 4 that is no mixture of
    atom functionals with rational weights (did not fire; 14 signatures). K-c: a sharp state and a record of
    positive weight whose conditional state is not sharp (did not fire). A third condition, that
    sharpness of the conditional state needs a premise that is not stored, fired, in this form: for a state
    that is not sharp and a record that is not an atom the conditional state is in general sharp on no atom
    (clause (iv)(c), exact model), a record held on part of the modes is never an atom (clause (iv)(d)), and
    a hypothesis that makes every conditional state sharp (every record, including the trivial record 1) is
    sharpness of the state of the whole, Hypothesis (GS) of the Reading; for the records of one family it is
    sufficient and not necessary (the counter-model of the Reading). A purity clause is stored for the rate model only (clause (U) of
    singularity.rate-models-kinematic-inputs-l-u); whether (GS) is that clause with a wider scope is a
    decision for the maintainer and is not asserted. Near entry, not a duplicate: synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records,
    filed in the same session, proves on the mode algebras that sharp states are the extreme ones and gives
    counter-models; its statement that a projector of l modes is no atom of l + 1 modes is the case of one
    added mode of clause (iv)(d) here, and it holds no mixture theorem, no criterion for mixtures below records
    and no statement on conditioning a sharp state. Not settled: (P) itself; which projectors are records;
    whether (GS) holds; infinitely many modes. A companion result filed in the same session treats the
    restriction of a sharp state to part of the modes. Convention: on the mode algebras used here v annihilates (v Pi_0 = 0) and n = w v is the occupied
    projector; synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records uses the
    tower's labelling, in which v creates and the same element w v is the off test. Ledger: transport-absent.
---

## formal
Let $k$ be an ordered field, $\mathcal{A} = \Cl_{k}(p,q)$, and let the blade inverse $x \mapsto x^{\dagger}$, the scalar part $\tau = \langle\cdot\rangle_{0}$, projectors ($E = E^{\dagger} = E^{2}$), corners, atoms, sharpness and the functional $\omega_{\Pi}(x) = \tau(\Pi x)/\tau(\Pi)$ of a nonzero projector be as in Theorem \claimref{synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional}; everything is relative to the fixed split of the generators that defines $\dagger$. A \emph{state} is a $k$-linear functional $\omega$ on $\mathcal{A}$ with $\omega(1) = 1$, $\omega(xx^{\dagger}) \ge 0$ and $\omega(x^{\dagger}) = \omega(x)$: the three clauses of Premise (P), positivity of values. That values are given by a state is the premise, and it is not used: every clause below is a statement about states. Every linear functional is $x \mapsto \tau(\rho x)$ for exactly one element $\rho$, its \emph{density}; $\omega$ is a state exactly when $\rho^{\dagger} = \rho$, $\tau(\rho) = 1$ and $\tau(\rho\,yy^{\dagger}) \ge 0$ for all $y$ (a self-adjoint element with the last property is called \emph{non-negative}), and the density of $\omega_{\Pi}$ is $\Pi/\tau(\Pi)$. A \emph{mixture} of functionals $\omega_{i}$ is $\sum_{i}\lambda_{i}\omega_{i}$ with $\lambda_{i} > 0$ in $k$ and $\sum_{i}\lambda_{i} = 1$. A \emph{family of records} is a finite set of projectors $R_{1}, \dots, R_{r}$ with $R_{i}R_{j} = 0$ for $i \ne j$ and $\sum_{j}R_{j} = 1$; a projector $\Pi$ is \emph{below} $R$ if $R\Pi = \Pi$. For a state $\omega$ and a projector $R$ with $\omega(R) > 0$ the \emph{conditional functional} is $\omega_{R}(x) = \omega(RxR)/\omega(R)$.
\begin{enumerate}
\item[(i)] \emph{(Compression by an atom; proved.)} If $\Pi$ is an atom and $h^{\dagger} = h$, then $\Pi h\Pi = \bigl(\tau(\Pi h)/\tau(\Pi)\bigr)\Pi$. Consequently, for every linear functional $\nu$ with $\nu(x^{\dagger}) = \nu(x)$ and $\nu(\Pi) \ne 0$, positive or not, $\nu(\Pi x\Pi)/\nu(\Pi) = \omega_{\Pi}(x)$ for all $x$: conditioning on an atom gives that atom's functional, whatever the functional was.
\item[(ii)] \emph{(Every state is a mixture of sharp states; proved.)} Let $\omega$ be a state with density $\rho$ and $\Pi$ an atom with $\omega(\Pi) > 0$. Put $c = \tau(\Pi\rho)/\tau(\Pi)$ and $n = \tau(\Pi\rho^{2})/\tau(\Pi)$. Then $c > 0$, $n > 0$, the element $\Pi_{\rho} = \rho\Pi\rho/n$ is an atom with $\tau(\Pi_{\rho}) = \tau(\Pi)$, and the remainder
\[
\rho' = \rho - \frac{1}{c}\,\rho\Pi\rho
\]
is self-adjoint and non-negative with $\rho'\Pi = \Pi\rho' = 0$; so $\omega = \lambda\,\omega_{\Pi_{\rho}} + (1 - \lambda)\,\omega'$ with $\lambda = n\tau(\Pi)/c \in (0,1]$ and, when $\lambda < 1$, $\omega'$ a state that vanishes on $\Pi$. Repeating the step over the $2^{m}$ atoms $\Pi_{\chi}$ of clause (i) of the theorem cited (each is used at most once) ends with remainder zero: every state is a mixture of at most $2^{m}$ atom functionals,
\[
\omega = \sum_{i}\lambda_{i}\,\omega_{\Pi_{i}}, \qquad\text{so for every projector } E:\quad \omega(E) = \sum_{i}\lambda_{i}\,\frac{\langle(E\Pi_{i})^{\dagger}(E\Pi_{i})\rangle_{0}}{\langle\Pi_{i}^{\dagger}\Pi_{i}\rangle_{0}} ,
\]
a combination, with weights $\lambda_{i}$ in $k$, of ratios of sums of squares of coefficients. No square root is taken and no property of $k$ beyond its order is used; corners of dimension $1$, $2$ and $4$ are treated alike. Any atom of positive weight can be the first seed. Computed: in all $14$ signatures with $1 \le p + q \le 4$, sampled rational states are mixtures of $1$, $2$ or $4$ atoms, never more than $2^{m}$, as tabled in the check.
\item[(iii)] \emph{(The mixture is not determined by the state; proved by instances.)} On one mode, $\Cl_{k}(1,1)$ with $v = \tfrac12(e + f)$, $w = v^{\dagger}$, $n = wv$ and the vacuum projector $\Pi_{0} = 1 - n$, (here $v$ annihilates, $n = wv$ is the occupied projector and $\Pi_{0}$ the empty one; the companion result \claimref{synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records} uses the tower's labelling, in which $v$ creates and the same element $wv$ is the off test) the state with occupation weight $\tfrac13$ is the mixture $\tfrac23\omega_{\Pi_{0}} + \tfrac13\omega_{n}$ and also the mixture $\tfrac59\omega_{A_{1}} + \tfrac49\omega_{A_{2}}$ with $A_{1}$ the atom of $(2 + w)\Pi_{0}$ and $A_{2} = \tfrac12(1 - e)$, which are not orthogonal; the state of weight $\tfrac12$ is $\tfrac12\omega_{\Pi_{0}} + \tfrac12\omega_{n} = \tfrac12\omega_{(1 + e)/2} + \tfrac12\omega_{(1 - e)/2}$. The weights of projectors are the same from every mixture, by linearity. In $\Cl_{k}(1,0)$, which is commutative, the atoms are $\tfrac12(1 \pm e_{1})$ only and the mixture is unique.
\item[(iv)] \emph{(Conditioning on a record; proved.)} Let $\omega$ be a state with density $\rho$ and $R$ a projector with $\omega(R) > 0$.
\begin{enumerate}
\item[(a)] $\omega_{R}$ is a state, sharp on $R$, with density $R\rho R/\omega(R)$; and $\omega(R) = 0$ exactly when $R\rho R = 0$. For projectors $R_{1}, \dots, R_{s}$ taken in this order, the product of the successive conditional weights is $\omega(C^{\dagger}C)$ with $C = R_{s}\cdots R_{1}$, and the last conditional state has density $C\rho C^{\dagger}/\omega(C^{\dagger}C)$.
\item[(b)] \emph{(A sharp state stays sharp.)} If $\omega = \omega_{\Pi}$ for an atom $\Pi$, then $\omega(R) = \langle(R\Pi)^{\dagger}(R\Pi)\rangle_{0}/\langle\Pi\rangle_{0}$ and $\omega_{R}$ is sharp on the atom $R\Pi R/n_{R}$ ($n_{R} = \tau(\Pi R)/\tau(\Pi)$); the weight of the sequence $R_{1}, \dots, R_{s}$ is $\langle(C\Pi)^{\dagger}(C\Pi)\rangle_{0}/\langle\Pi\rangle_{0}$, each conditional state along the sequence is sharp on an atom, and each conditional weight is a ratio of squared norms. If $u$ satisfies $uu^{\dagger} = u^{\dagger}u = 1$, then $x \mapsto \omega_{\Pi}(u^{\dagger}xu)$ is sharp on the atom $u\Pi u^{\dagger}$.
\item[(c)] \emph{(In general it does not become sharp.)} $\omega_{R}$ is sharp on an atom $B$ exactly when $R\rho R = \omega(R)\,B/\tau(B)$. If $R$ is an atom this holds with $B = R$ for every $\omega$, by (i). Otherwise it can fail: on two modes, $\Cl_{k}(2,2)$, for the state with density $4\,(t_{0}n_{0} + (1 - t_{0})(1 - n_{0}))(t_{1}n_{1} + (1 - t_{1})(1 - n_{1}))$ and the record $R = n_{0}$, the conditional state is the mixture with weights $t_{1}$, $1 - t_{1}$ of two atoms below $n_{0}$ and is sharp on no atom when $0 < t_{1} < 1$ (computed at $(t_{0}, t_{1}) = (\tfrac13, \tfrac14)$ and $(\tfrac12, \tfrac12)$; sharp at $(\tfrac13, 0)$).
\item[(d)] \emph{(A record on part of the modes is not an atom.)} In a mode algebra $\Cl_{k}(\ell,\ell)$ with the modes of Proposition \claimref{tower.ladder-pairs-satisfy-car-vectors}, a projector $R$ that lies in the subalgebra generated by a proper subset of the modes is not an atom: for a mode $j$ outside the subset, $Rp_{j}$ is a self-adjoint element of its corner with scalar part zero.
\end{enumerate}
\item[(v)] \emph{(Mixtures below the records; proved.)} Let $R_{1}, \dots, R_{r}$ be a family of records and $\omega$ a state with density $\rho$. The following are equivalent: (1) $\omega(x) = \sum_{j}\omega(R_{j}xR_{j})$ for all $x$, that is $\rho = \sum_{j}R_{j}\rho R_{j}$ (no interference between the records); (2) $\omega$ is a mixture of functionals of atoms each of which is below one of the $R_{j}$. For every state the average $\bar{\omega}(x) = \sum_{j}\omega(R_{j}xR_{j})$ is a state satisfying (1), and $\bar{\omega} = \sum_{j}\omega(R_{j})\,\omega_{R_{j}}$, the sum over the $j$ with $\omega(R_{j}) > 0$. A state sharp on an atom satisfies (1) only if one record has weight $1$. If $\omega = \omega_{\Pi}$ is sharp, then
\[
\bar{\omega} = \sum_{j}w_{j}\,\omega_{A_{j}}, \qquad w_{j} = \frac{\langle(R_{j}\Pi)^{\dagger}(R_{j}\Pi)\rangle_{0}}{\langle\Pi\rangle_{0}}, \quad A_{j} = \frac{R_{j}\Pi R_{j}}{n_{R_{j}}} ,
\]
and this is the only way to write $\bar{\omega}$ as a mixture of functionals of atoms below the records. For a state that is not sharp the mixture below the records need not be unique (the instance of (iii) with a spectator mode).
\end{enumerate}
\emph{Reading (argued, not proved).} Name \emph{Hypothesis (GS)}: the state of the whole, on the algebra that contains the system and every mode holding a record of it, is sharp on an atom. Under (P) and (GS), by (iv)(b) and (v): the weights of records are squared norms; the state conditional on any record, and on any finite sequence of records, is sharp on an atom, so the weights of later outcomes conditional on records are squared norms too; and the state averaged over the records, which is what Premise \claimref{one-relation.recorded-sectors-superselected-premise} speaks of, is one mixture of sharp states below the records, with no freedom in the atoms. Unitaries and conditioning keep (GS), so, given that the whole evolves by unitaries, it is needed at one time only. (GS) is sufficient for this and not necessary for the records of one family: on two modes the state $\tfrac12\omega_{n_{0}n_{1}} + \tfrac12\omega_{(1 - n_{0})(1 - n_{1})}$ is not sharp, the records $n_{0}$, $1 - n_{0}$ are not atoms, and both conditional states are sharp on atoms (computed), as for every mixture of one atom below each record, by (v); (GS) is necessary only when the trivial record $1$ is counted. Without (GS) none of this follows from the stored premises on records: by (iv)(c) a state that is not sharp, conditioned on a record that is not an atom, is in general sharp on no atom, and by (iv)(d) a record held on record modes alone is never an atom. What remains true without (GS) is (ii): the weights of every state of (P) are mixtures of squared norms, the atoms of the mixture being undetermined by the state, (iii). The vector states of the stored model coupling (Theorem \claimref{synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit}) satisfy (GS) at every finite stage by construction; the Gibbs states of the stationary route do not, on the algebra of one side. (GS) is relative to the algebra: by (iv)(d) an atom of the algebra of some modes is not an atom of the algebra with one more mode, so (GS) is a statement about a finite closed whole, and "sharp on an atom" has no meaning on an algebra without atoms. (GS) is not derived here, and it is not a stored premise in this generality.

## technical
The stored Born account gives squared-norm weights, under Premise (P), for a state that is sharp on an atom, and leaves open whether physical states are sharp. This result settles what holds without sharpness and where sharpness is needed, in every Clifford algebra $\Cl_{k}(p,q)$ over an ordered field, with the blade inverse as adjoint. It is about states, the functionals meeting the three clauses of (P); it does not use the premise that values are given by one.

First, every state is a mixture of sharp states. The proof is one step repeated: for an atom $\Pi$ of positive weight, $\Pi\rho\Pi$ is a multiple $c\,\Pi$ of the atom (the density $\rho$ is self-adjoint and the corner of an atom has no other self-adjoint elements), $\rho\Pi\rho$ is a positive multiple of an atom, and $\rho - \rho\Pi\rho/c$ is again non-negative and annihilates $\Pi$. Over the atoms of one blade family the step ends after at most $2^{m}$ uses. The weights are in the field, with no square root, and corners of complex and quaternion type need nothing extra. So the weight a state gives a projector is always a mixture of ratios of squared norms. The mixture is not determined by the state: on one mode the state of occupation weight one third is a mixture of the two occupation atoms and also of two other atoms with weights $\tfrac59$, $\tfrac49$.

Second, conditioning. The conditional functional $\omega(RxR)/\omega(R)$ on a record projector $R$ is a state sharp on $R$. If $R$ is an atom it is that atom's state, whatever the state was, even without positivity. If the state was sharp on an atom $\Pi$, it is sharp on the atom $R\Pi R/n$, weights of sequences of records are squared norms of $R_{s}\cdots R_{1}\Pi$, and unitaries keep sharpness. If neither holds it is in general sharp on no atom: two modes with occupation weights $\tfrac13$ and $\tfrac14$, conditioned on the first mode being occupied, give a mixture with weights $\tfrac14$, $\tfrac34$. A record held on part of the modes is never an atom of the whole algebra.

Third, records. A state is a mixture of sharp states each lying below one record exactly when it has no interference between the records. A sharp state with two records of positive weight always has interference; its average over the records is the mixture of the conditional atoms with the squared-norm weights, and that mixture below the records is unique.

A hypothesis that makes every conditional state sharp, on every record and every sequence of records, is sharpness of the state of the whole (Hypothesis (GS) of the Reading), kept by unitaries and by conditioning and so, if the whole evolves by unitaries, needed at one time only. It is sufficient and not necessary for the records of one family: the equal mixture of two atoms, one below each of two records, is not sharp and has sharp conditional states. It is not derived, and the stored premises on records do not supply it. The mathematics is classical (mixtures of pure states and their freedom, the conditioning rule, reduction of a form one direction at a time); what is recorded is its exact form in the series' algebra over any ordered field. Transport-absent.

## lay
The series' account of the Born rule, the rule that chances are squared sizes, covered only states that answer one finest yes-or-no question with certainty (sharp states), and said openly that real physical states had not been shown to be of that kind. This result says what happens otherwise. Any state allowed by the series' assumption about averages is a blend of sharp states, so its chances are always blends of squared sizes; but the same state can be blended in different ways, so the state does not say which sharp states it is made of. When a record is made, the state given that record is sharp in two cases: when the record is itself a finest question, or when the state of everything, system and records together, was sharp to begin with. In the second case it stays sharp through every later record and every reversible change, and the chances of later outcomes given earlier records are squared sizes. If neither case holds, the state given a record is in general still a blend. A record kept in only part of a system is never a finest question, so the assumption named here that secures it is that the state of the whole is sharp. That assumption is named here and is not derived. The mathematics is long known; it is restated exactly in the series' algebra, with fractions and no square roots.

## one-liner
For the states of (P) (linear, normalised, positive, real functionals) on $\Cl_{k}(p,q)$ over any ordered field: every state is a mixture, with weights in $k$ and no square root, of at most $2^{m}$ functionals of atoms, not uniquely; the conditional state on a record is sharp on an atom if the record is an atom or the state was sharp (then weights of sequences of records are squared norms) and in general not otherwise; a mixture of atoms below the records exists exactly when there is no interference between them; the named Hypothesis (GS), sharpness of the state of the whole, makes every conditional state sharp and is kept by unitaries and conditioning, and without it a conditional state on a record that is not an atom is in general sharp on no atom.
