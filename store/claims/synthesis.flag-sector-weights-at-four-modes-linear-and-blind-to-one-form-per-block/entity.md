---
id: synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block
kind: claim
version: 1
title: 'Flag-sector weights at four modes: linear, and blind to one quadratic form per block'
status: proved
region: synthesis
subject: clifford-structure
tags: [finite-models, grading-and-parity, measurement-and-records]
proposed_by:
  kind: ai
  session: 2026-12-14-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-14-daily
review: draft
derivations:
- name: main
  uses:
  - synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four@1
  - synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on@1
  - synthesis.signed-directions-and-the-integer-clifford-algebra@2
  - tower.ladder-pairs-satisfy-car-vectors@4
  - synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three@1
  - synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_atoms_of_flags_of_three_modes_span_all_twenty_self_adjoint_even_elements
- kind: check
  ref: check.py::check_atoms_of_flags_of_four_modes_are_balanced_and_span_seventy_of_seventy_two
- kind: check
  ref: check.py::check_two_functionals_with_the_weights_of_the_trace_and_one_of_them_not_positive
- kind: check
  ref: check.py::check_a_mode_cuts_a_block_into_two_null_four_spaces_and_two_orthogonal_modes_cut_out_a_plane
- kind: check
  ref: check.py::check_every_plane_of_the_reference_four_space_is_cut_out_by_a_null_vector
- kind: check
  ref: check.py::check_the_complement_of_a_mode_is_similar_to_three_modes
- kind: check
  ref: check.py::check_incidence_lemma_on_the_points_with_coordinates_zero_and_plus_or_minus_one
lineage:
  motivated_by:
  - synthesis.premise-positivity-of-values
  - one-relation.recorded-sectors-superselected-premise
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against the attack item of 24 November of op.positivity-of-values (the flag-sector form of the record
    hypothesis), for its last sentence: "For four or more modes the flag vacua are a proper subfamily of the rays
    and the question is open either way." What it settles at four modes. Uniqueness fails: the sector projectors
    of all rational flags span 70 of the 72 dimensions of the self-adjoint even elements, the two unseen
    elements are $e_{1}e_{2}e_{3}e_{4}$ and $f_{1}f_{2}f_{3}f_{4}$, and a state and a functional that is not
    positive can have the same flag-sector weights (clauses (ii), (iii)). Existence holds: every function
    on the sector projectors that depends on the projector alone and is additive within each flag, hypothesis
    (FF$_{4}$) of the formal level, is the restriction of a linear functional, with no sign condition (clause
    (iv)); the proof uses the stored statement for three modes, clauses (ii) and (v) of
    synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra, on the flags through
    each mode. The sign is argued only (Reading).
    Tests fixed before computing: (1) the rank of the atoms of a finite family of rational flags
    at four modes is 72, which would refute the lead that one form per block is unseen; it is 70. (2) a
    non-negative additive function on the sector projectors of all rational flags of four modes that is not the
    restriction of a linear functional; none exists, by clause (iv). (3) a finite family on which the
    incidence lemma fails; on the family tried the solution space has the dimension the lemma gives. What it
    does not do: it does not derive Premise (P), it does not say that every rational flag
    labels a record or that the frequency of a sector shared by two flags is the same in both (that is
    hypothesis (FF$_{4}$), of the strength the conclusion needs), and it treats
    four modes only; for five or more the unseen part is larger (clause (i)) and existence is not examined.
    Prior art, not premises: that the vacua of maximal isotropic subspaces of an eight-dimensional split space
    are the null vectors of an invariant quadratic form on a half of the spin module is classical (Cartan, the
    principle of triality; Chevalley, The algebraic theory of spinors; from memory); the correspondence between
    the planes of a four-dimensional space and the null vectors of a six-dimensional split space is Klein's
    (from memory); the lemma on two quadratic forms used in the Reading is Finsler's, with Dines' theorem on the
    joint range (from memory). None was read in the session and none is used in a proved clause; the proofs
    given are self-contained. Decision for the maintainer: whether Finsler's lemma is imported, which would turn
    the Reading's statement on the sign into a clause. Ledger: transport-absent (no result of the
    transport principle is a premise: the statement is about the mode algebras $\Cl_{\Q}(\ell,\ell)$ that the
    transport supplies, and the proof is linear algebra of the spin module that standard mathematics reaches
    without it).
---

## formal
\emph{Setting.} $\Cl_{\Q}(\ell,\ell)$ is the algebra of $\ell$ modes with generators $e_{j}$, $f_{j}$, $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, the adjoint $\dagger$ the linear extension of the inverse on blades, $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = \tfrac12(e_{j} - f_{j}) = v_{j}^{\dagger}$, $P_{0} = w_{1}v_{1}\cdots w_{\ell}v_{\ell}$, $s_{I} = v_{i_{1}}\cdots v_{i_{m}}P_{0}$ and the pseudoscalar $\Gamma = e_{1}f_{1}\cdots e_{\ell}f_{\ell}$, as in \claimref{synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four} and \claimref{synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on}. $Y = \Cl_{\Q}(\ell,\ell)P_{0}$ is the left ideal with basis $s_{I}$ and the positive form $x^{\dagger}y = \ip{x}{y}P_{0}$; $Y_{\pm}$ are the spans of the $s_{I}$ with $|I|$ even and odd, the two blocks. $V_{+}$ and $V_{-}$ are the spans of the $e_{j}$ and of the $f_{j}$. A blade with $k$ factors $e$ and $l$ factors $f$ has \emph{bidegree} $(k,l)$; the \emph{balanced part} is the span of the blades with $k = l$.

A \emph{mode} is a pair $(u, u')$ with $u \in V_{+}$, $u' \in V_{-}$ and $Q(u) = -Q(u') = c \neq 0$. Its \emph{bivector} is $b = uu'/c$, its annihilator is $a = \tfrac12(u - u')$ and its creator is $a^{\dagger} = \tfrac12(u + u')$. Two modes are orthogonal if their four vectors are pairwise orthogonal. A \emph{flag} is a set of $\ell$ pairwise orthogonal modes; its \emph{atoms} are the $2^{\ell}$ products $\prod_{i}\tfrac12(1 + \varepsilon_{i}b_{i})$, $\varepsilon_{i} = \pm 1$, and its \emph{sector projectors} are the sums of distinct atoms. All of this is over $\Q$. Let $V$ be a vector space over $\Q$. \emph{Hypothesis (FF$_{\ell}$)}, the form for $\ell$ modes of hypothesis (FF) of Theorem \claimref{synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra}: $\mu$ is a function from the set of all sector projectors of all flags to $V$ (a function of the projector: a projector that is a sector of two flags has one value) with $\mu(E + E') = \mu(E) + \mu(E')$ whenever $E$ and $E'$ are sector projectors of one flag with $EE' = 0$. A function satisfying it is called a \emph{flag-sector weight} with values in $V$. No sign condition, normalisation or continuity is assumed, and no additivity between projectors of different flags. (FF$_{\ell}$) is a hypothesis of every statement about flag-sector weights below; it is not derived, and the dependence on the projector alone is of the strength of the conclusion.

\emph{The stored statement for three modes.} The cited Theorem is stated for modes given as null vectors $w$ with number projector $n_{w} = w^{\dagger}w/2c$, $c = w \cdot w^{\dagger}$. A mode $(u, u')$ here is its mode $w = a = \tfrac12(u - u')$: $a$ is null, $a + a^{\dagger} = u \in V_{+}$, $a - a^{\dagger} = -u' \in V_{-}$, $n_{a} = a^{\dagger}a/Q(u) = \tfrac12(1 - b)$, and two modes are orthogonal here exactly when their annihilators are orthogonal for both forms there; so the flags, atoms and sector projectors of three modes coincide, and (FF$_{3}$) is its (FF). Its clause (ii) says that every self-adjoint idempotent of rank one of each block of three modes is an atom of a flag, and its clause (v) that a function satisfying (FF$_{3}$) is the restriction of a $\Q$-linear map on the even subalgebra.
\begin{enumerate}
\item[(i)] \emph{(Sector projectors are balanced; proved, every $\ell$.)} Every sector projector of every flag lies in the balanced part. The self-adjoint even elements are the span of the blades of bidegree $(k,l)$ with $k - l$ divisible by $4$. So for every $\ell \ge 4$ and every four of the $e_{j}$, and every four of the $f_{j}$, their product $B$ is a self-adjoint even element with $\br{BE}_{0} = 0$ for every sector projector $E$ of every flag. For $\ell = 3$ the balanced part is all of the self-adjoint even elements, of dimension $20$; for $\ell = 4$ it has dimension $70$ and the self-adjoint even elements $72$.
\item[(ii)] \emph{(The span; proved, with two exact finite computations.)} For $\ell = 3$ the sector projectors of the flags span the self-adjoint even elements. For $\ell = 4$ they span the balanced part exactly, a subspace of codimension two of the self-adjoint even elements, with complement spanned by $B_{+} = e_{1}e_{2}e_{3}e_{4}$ and $B_{-} = f_{1}f_{2}f_{3}f_{4}$; $B_{\pm}^{2} = 1$, $B_{\pm}^{\dagger} = B_{\pm}$, $B_{+}B_{-} = \Gamma$, so $B_{+} = B_{-}$ on $Y_{+}$ and $B_{+} = -B_{-}$ on $Y_{-}$.
\item[(iii)] \emph{(Two functionals with the same weights, one of them not positive; proved.)} Let $\ell = 4$. For every linear functional $\omega$ on $\Cl_{\Q}(4,4)$ and all $c, c' \in \Q$, the functional $\omega + c\,\br{B_{+}\,\cdot\,}_{0} + c'\,\br{B_{-}\,\cdot\,}_{0}$ has the values of $\omega$ on every sector projector of every flag. For $\tau_{c}(x) = \br{(1 + cB_{-})x}_{0}$: $\tau_{c}(1) = 1$, $\tau_{c}(x^{\dagger}) = \tau_{c}(x)$, $\tau_{c}(E) = 2^{-4}$ on every atom of every flag, and $\tau_{c}(xx^{\dagger}) \ge 0$ for all $x$ if and only if $|c| \le 1$. With $y_{\pm} = s_{\emptyset} \pm s_{1234}$ and $\Pi_{\pm} = \tfrac12\,y_{\pm}y_{\pm}^{\dagger}$, even self-adjoint idempotents of rank one, $\tau_{c}(\Pi_{\pm}) = (1 \pm c)/16$. So the states $\tau_{c}$, $|c| \le 1$, of the premise \claimref{synthesis.premise-positivity-of-values} are different and have the same flag-sector weights, and $\tau_{2}$ is not positive and has them too: flag-sector weights fix neither the state nor its positivity. In particular $\tau_{1}$ and $\tau_{-1}$ are states with $\tau_{1}(\pi_{-}) = 0 = \tau_{-1}(\pi_{+})$ for the orthogonal self-adjoint idempotents $\pi_{\pm} = \tfrac12(1 \pm B_{-})$, $\pi_{+} + \pi_{-} = 1$: two states that the element $B_{-}$ separates with certainty have the same flag-sector weights. The form $\beta(x, y)$ defined by $x^{\dagger}B_{-}y = \beta(x,y)P_{0}$ is symmetric, of signature $(4,4)$ on each block, and $\beta(x,x) = 0$ whenever $xx^{\dagger}/\ip{x}{x}$ is an atom of a flag.
\item[(iv)] \emph{(Flag-sector weights of four modes are linear; proved, given (FF$_{4}$), with clauses (ii) and (v) of the stored statement for three modes.)} Let $\ell = 4$. The atoms of the flags in the block $Y_{+}$ are exactly the $xx^{\dagger}/\ip{x}{x}$ with $x \in Y_{+}$ nonzero and $\beta(x,x) = 0$, likewise in $Y_{-}$; and for every function $\mu$ with values in $V$ that satisfies (FF$_{4}$) there is a $\Q$-linear map $L$ from the even subalgebra to $V$ with $L(x^{\dagger}) = L(x)$ and $\mu(E) = L(E)$ for every sector projector $E$ of every flag. $L$ is unique up to adding $v\,\br{B_{+}\,\cdot\,}_{0} + v'\,\br{B_{-}\,\cdot\,}_{0}$ with $v, v' \in V$. Equivalently, on each block there is a quadratic form $q$ with values in $V$, unique up to a multiple of $\beta$, with $\mu(xx^{\dagger}/\ip{x}{x}) = q(x)/\ip{x}{x}$ for every nonzero $x$ of the block with $\beta(x,x) = 0$.
\item[(v)] \emph{(The incidence lemma; proved.)} Let $L_{0}$ be a vector space over $\Q$ of dimension $n \ge 3$, $L_{0}'$ its dual, and $c$ a function with values in $V$ on the pairs $(a, b) \in L_{0} \times L_{0}'$ with $b(a) = 0$, such that for each $a$ the function $c(a, \cdot)$ is $\Q$-linear on the kernel of $a$ in $L_{0}'$ and for each $b$ the function $c(\cdot, b)$ is $\Q$-linear on the kernel of $b$. Then there is a bilinear map $C : L_{0} \times L_{0}' \to V$ with $c(a,b) = C(a,b)$ on all such pairs, unique up to adding $v\,b(a)$, $v \in V$. The proof is for the rational field: its last step is that a map $\gamma$ from the nonzero rationals to $V$ with $\gamma(\rho\rho') = \gamma(\rho) + \gamma(\rho')$ that obeys one further relation vanishes.
\end{enumerate}
\emph{Reading (argued).} \emph{What the weights see.} At three modes the sector projectors of flags span everything self-adjoint and even, so a linear functional is fixed by its flag-sector weights. At four modes each block has one direction they do not see, the form $\beta$, whose null vectors are the vacua. \emph{The sign.} Let $V = \Q$, $\mu \ge 0$ and $\mu(1) = 1$. Then the form $q$ of (iv) is non-negative on the rational null vectors of $\beta$, which are dense in the real ones, so $q \ge 0$ on the real null cone of $\beta$. For two real quadratic forms with $\beta$ indefinite this gives a real number $t$ with $q + t\beta$ positive semi-definite (Finsler's lemma in its non-strict form; standard, cited from memory, not proved here and not a stored Fact). So, given that lemma, a non-negative normalised flag-sector weight of four modes is the restriction of a state of (P) over $\R$ on the even subalgebra, in general of many. The admissible $t$ form a closed interval; when it contains a rational number the state can be taken over $\Q$, and whether it can consist of one irrational number is not decided here. \emph{Limits.} Four modes only. Context-independence (one value for a projector shared by two flags) and the availability of every rational flag are in hypothesis (FF$_{4}$); neither is derived, and the stored recording premise \claimref{one-relation.recorded-sectors-superselected-premise} names sectors of the flag of one measurement and no weights. Nothing here derives (P).

## technical
The stored theorems make an additive weight on all rational projectors of two or more modes, or on all even ones from three modes on, the restriction of a linear functional. Here the projectors are restricted to those the recording premise names: the sector projectors of flags, sets of pairwise orthogonal modes adapted to the split. Each is a product of factors $\tfrac12(1 \pm uu'/c)$ with $u$ among the positive and $u'$ among the negative generators' span, so it has as many $e$ as $f$ in every blade. The self-adjoint even elements are the bidegrees with $k - l$ divisible by four. At three modes the two coincide and the atoms of four flags already span all twenty dimensions. At four modes the balanced part has dimension $70$ of $72$, the atoms of ten flags span it, and the two missing elements are $e_{1}e_{2}e_{3}e_{4}$ and $f_{1}f_{2}f_{3}f_{4}$, equal up to sign on each block.

So on four modes a functional and the same functional plus a multiple of $\br{B_{-}\,\cdot\,}_{0}$ have the same flag-sector weights. Starting from the trace, the multiples with $|c| \le 1$ are different states and the one with $c = 2$ takes the value $-1/16$ on an even projector of rank one: the weights fix neither the state nor its positivity. The form $\beta$ of $B_{-}$ on a block has signature $(4,4)$ and vanishes on every vacuum.

Existence is proved by gluing, for functions on the sector projectors that depend on the projector alone and are additive within each flag (hypothesis (FF$_{4}$)), from the stored statement for three modes. A mode cuts a block into the kernels of its annihilator and of its creator, two four-dimensional subspaces that are null for $\beta$, orthogonal for the positive form and paired by $\beta$. The flags through a mode are the flags of three modes of its orthogonal complement, which is similar to the standard three modes by the composition of squares, so by that statement the weight is a quadratic form on each of the two kernels. Fix one mode and write a vacuum as $a + b$ in its two kernels. Every plane of the first kernel is cut out by a null vector of the other three modes (an identity checked on the $64$ triples of basis vectors), which is the annihilator of a mode orthogonal to the first; so the cross term $c(a, b)$ is bilinear on each plane times its annihilator, hence linear in each argument on the kernel of the other. A lemma then makes $c$ a bilinear form up to a multiple of the pairing; its last step is that an additive homomorphism of the nonzero rationals obeying one further relation vanishes. The weight is therefore a quadratic form on the block, up to a multiple of $\beta$.

The sign is argued: a form non-negative on the null vectors of an indefinite form can be made positive semi-definite by adding a real multiple of it (Finsler's lemma, from memory), so a non-negative flag-sector weight is the restriction of a state over the reals.

Ledger: transport-absent: no result of the transport principle is a premise.

## lay
The series holds a result of the following kind: if every yes-or-no question about a small quantum system has a frequency, if the frequencies of mutually exclusive answers add, and if a question keeps its frequency whichever other questions are asked with it, then the frequencies are those of quantum theory's rule, in which they come from one state. The stored version asks for frequencies on a very large family of questions.

A narrower family is the one a laboratory record actually labels: the occupation patterns of a set of independent modes. This result asks whether frequencies on that narrower family are still enough. For three modes they see everything. For four modes they do not: there is exactly one quantity in each half of the system that no occupation pattern of any set of modes can detect. Two different states can agree on every such frequency, even two states that one further yes-or-no question tells apart with certainty, and so can a state and a fake assignment that would give a negative probability to another question.

On the other side, if the frequencies on the narrow family add within each set of modes and a pattern shared by two sets of modes has one frequency, which is assumed and not derived, they still have to come from the linear rule of quantum theory; the proof rests on the three-mode case, which the series holds under the same assumption. So at four modes the narrow family is enough to force the form of the rule and not enough to fix the state.

## one-liner
In $\Cl_{\Q}(4,4)$ the sector projectors of all rational flags adapted to the split span $70$ of the $72$ dimensions of the self-adjoint even elements, missing $e_{1}e_{2}e_{3}e_{4}$ and $f_{1}f_{2}f_{3}f_{4}$, so a state and a non-positive functional can share all flag-sector weights; every function on them that depends on the projector alone and is additive within each flag (hypothesis (FF$_{4}$), assumed) is the restriction of a linear functional, unique up to those two elements, by the stored statement for three modes.
