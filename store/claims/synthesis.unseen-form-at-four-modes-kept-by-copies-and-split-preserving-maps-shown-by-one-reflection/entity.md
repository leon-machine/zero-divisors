---
id: synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection
kind: claim
version: 1
title: 'Unseen form at four modes: kept by copies and split-preserving maps, shown by a reflection'
status: proved
region: synthesis
subject: clifford-structure
tags: [finite-models, grading-and-parity, measurement-and-records]
proposed_by:
  kind: ai
  session: 2026-12-15-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-15-daily
review: draft
derivations:
- name: main
  uses:
  - synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block@1
  - synthesis.signed-directions-and-the-integer-clifford-algebra@2
  - tower.ladder-pairs-satisfy-car-vectors@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_two_copies_have_the_trace_weights_on_flags_that_mix_the_copies
- kind: check
  ref: check.py::check_b_minus_turns_the_reversion_into_the_adjoint_and_exchanges_opposite_atoms
- kind: check
  ref: check.py::check_linear_conditions_remove_the_form_for_every_c_or_for_none
- kind: check
  ref: check.py::check_conjugation_by_vectors_of_the_split_sends_flags_to_flags
- kind: check
  ref: check.py::check_one_reflection_of_the_even_block_shows_the_form_on_a_flag_atom
- kind: check
  ref: check.py::check_the_quartic_rotation_at_rational_angles_bounds_c_by_the_double_angle
- kind: check
  ref: check.py::check_local_self_adjoint_elements_of_small_groups_do_not_see_the_form
- kind: check
  ref: check.py::check_with_the_unit_of_spacetime_the_form_is_a_product_of_two_mode_parities
lineage:
  motivated_by:
  - synthesis.premise-positivity-of-values
  - one-relation.recorded-sectors-superselected-premise
  - synthesis.local-records-give-the-chsh-bound-without-positivity-and-reversal-on-one-party-keeps-them
  - synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against two attack items of op.positivity-of-values: the item on tensor powers (whether composition
    of systems restores positivity) and the sentence of 14 December "whether any stored premise makes the
    unseen element a record label or forbids it". It takes the functionals $\tau_{c}$ of clause (iii) of
    synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block, which have the
    flag-sector weights of the trace and are not positive for $|c| > 1$, and asks what does and what does not
    separate them from states. Tests fixed before computing: (1) a sector projector of a flag of eight modes,
    in particular of a flag that mixes two copies of four modes, on which the product functional has a
    negative weight or any weight other than that of the trace; none exists, for any number of copies (clause
    (i)); the stored two-copy result, in which two copies cut a one-parameter family down to a state and its
    reversal, had suggested the opposite. (2) a stored outcome, other than a projector that is not balanced,
    on which $\tau_{c}$ is negative; none was found among products of local self-adjoint elements of groups
    of at most three modes (clause (vii)), and one unitary that is not a product of vectors of the split,
    followed by a flag record, gives the weight $(1 - c)/16$ (clause (v)). What it does not do: it does not
    derive Premise (P) and it is not an independence proof of (P) from the stored premise set; it says which
    kinds of condition can separate the functionals with $|c| > 1$ from the states with $|c| \le 1$ (among
    those examined, a sign condition on an element that is not balanced) and which cannot (any condition closed under affine
    combinations, and any condition on flag-sector weights at any number of copies with maps that respect
    the split). Which unitaries occur between a system and its record is not decided by any stored premise
    examined here, and that is a hypothesis of every statement in the Reading. Clause (viii) records that the whole picture is one of rational scalars: with the unit $I_{4}$ and modes made of two generators of one sign the element is a product of two mode parities. Prior art, not premises, from
    memory and not read in the session: that a state of a composite real or rational system is not fixed by
    products of local observables (Wootters; Hardy and Wootters; Caves, Fuchs and Rungta), of which clause
    (vii) is an instance; quasi-free maps of the fermion algebra as the automorphisms induced by orthogonal
    maps of the generating space (Shale and Stinespring; Araki). The remark on the hypotenuses $5, 29, 169$
    in the Reading is an observation with a one-line proof and no claim of a mechanism. Ledger:
    transport-absent (no result of the transport principle is a premise: the statement is about the mode
    algebras $\Cl_{\Q}(\ell,\ell)$ and is linear algebra of the spin module that standard mathematics reaches
    without it).
---

## formal
\emph{Setting.} As in \claimref{synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block} (the four-mode theorem): $\Cl_{\Q}(\ell,\ell)$ with generators $e_{j}$, $f_{j}$, $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, the adjoint $\dagger$ the linear extension of the inverse on blades, $\rev{x}$ the reverse, $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = v_{j}^{\dagger}$, $P_{0} = w_{1}v_{1}\cdots w_{\ell}v_{\ell}$, $s_{I} = v_{i_{1}}\cdots v_{i_{m}}P_{0}$, the pseudoscalar $\Gamma$, $V_{+}$ and $V_{-}$ the spans of the $e_{j}$ and of the $f_{j}$, bidegrees and the balanced part; modes $(u, u')$ with $u \in V_{+}$, $u' \in V_{-}$, $Q(u) = -Q(u') \neq 0$, their bivectors $b = uu'/Q(u)$, flags, atoms $E_{\varepsilon} = \prod_{i}\tfrac12(1 + \varepsilon_{i}b_{i})$ and sector projectors. For $\ell = 4$: $B_{-} = f_{1}f_{2}f_{3}f_{4}$, $\tau_{c}(x) = \br{(1 + cB_{-})x}_{0}$, $y_{\pm} = s_{\emptyset} \pm s_{1234}$ and $\Pi_{\pm} = \tfrac12\,y_{\pm}y_{\pm}^{\dagger}$; by clause (iii) of the four-mode theorem $\tau_{c}$ has the value $\br{E}_{0}$ on every sector projector $E$ of every flag, $\tau_{c}(\Pi_{\pm}) = (1 \pm c)/16$, and $\tau_{c}$ is a state of Premise \claimref{synthesis.premise-positivity-of-values} exactly when $|c| \le 1$. \emph{Copies.} For $m \ge 1$ let $\ell = 4m$; copy $i$, $1 \le i \le m$, consists of the four modes numbered from $4(i - 1) + 1$ to $4(i - 1) + 4$, $B_{i} = f_{4i-3}f_{4i-2}f_{4i-1}f_{4i}$, and
\[
\omega_{c}(x) = \br{(1 + cB_{1})(1 + cB_{2})\cdots(1 + cB_{m})\,x}_{0}, \qquad c \in \Q .
\]
An \emph{even unitary} is an even element $u$ with $uu^{\dagger} = 1$. No premise about values is assumed in any clause.
\begin{enumerate}
\item[(i)] \emph{(Copies; proved, every $m$ and every $c$.)} $\omega_{c}$ is linear with $\omega_{c}(1) = 1$ and $\omega_{c}(x^{\dagger}) = \omega_{c}(x)$, and $\omega_{c}(x_{1}x_{2}\cdots x_{m}) = \tau_{c}(x_{1})\cdots\tau_{c}(x_{m})$ when $x_{i}$ lies in the subalgebra generated by the vectors of copy $i$ (with $\tau_{c}$ read on that copy): it is the product of $m$ copies of $\tau_{c}$. For every sector projector $E$ of every flag of the $4m$ modes, the flags whose modes mix the copies included,
\[
\omega_{c}(E) = \br{E}_{0}, \qquad \text{in particular } \omega_{c}(E) = 2^{-4m} \text{ on atoms} .
\]
The same holds when any of the $B_{i}$ is replaced by the product of the four $e_{j}$ of its copy. So no number of copies gives a flag-sector weight that depends on $c$, and for $|c| > 1$ the functional $\omega_{c}$ is not positive (it has the value $(1 - c)/16$ or $(1 + c)/16$ on $\Pi_{\mp}$ of one copy) and has the flag-sector weights of the trace. (A corollary of clause (i) of the four-mode theorem: the extra factors are blades that are not balanced.)
\item[(ii)] \emph{(The element $B_{-}$; proved.)} Let $\ell = 4$. For every $x$, $x^{\dagger} = B_{-}\,\rev{x}\,B_{-}$. For every mode, $B_{-}b = -bB_{-}$; hence for every flag $B_{-}E_{\varepsilon} = E_{-\varepsilon}B_{-}$, where $-\varepsilon$ reverses all four signs, and $\sum_{\varepsilon}E_{\varepsilon}B_{-}E_{\varepsilon} = 0$. $B_{-}$ commutes with $\Gamma$.
\item[(iii)] \emph{(Conditions closed under affine combinations; proved, elementary: a line meets such a set in nothing, one point or the whole line.)} Let $\ell = 4$. For every mode bivector $b$ (an element of square $1$ that is $1$ or $-1$ according to the occupation of the mode), $\tau_{c}(bxb) = \tau_{-c}(x)$. For every flag, $\sum_{\varepsilon}\tau_{c}(E_{\varepsilon}xE_{\varepsilon}) = \br{x}_{0}$. $\tau_{c}(\Gamma x\Gamma^{-1}) = \tau_{c}(x)$. Let $\Lambda$ be a set of linear functionals on $\Cl_{\Q}(4,4)$ that contains $t\lambda + (1 - t)\lambda'$ whenever it contains $\lambda$ and $\lambda'$, $t \in \Q$ (for example the functionals invariant under a given linear map, or those obeying given linear equations). Then the set of $c \in \Q$ with $\tau_{c} \in \Lambda$ is empty, one point, or all of $\Q$; it is never the set $|c| \le 1$. Instances: invariance under conjugation by the bivector of one mode holds only at $c = 0$; vanishing of $\lambda(x) - \sum_{\varepsilon}\lambda(E_{\varepsilon}xE_{\varepsilon})$ for the atoms of one flag holds only at $c = 0$; invariance under the total parity holds for every $c$.
\item[(iv)] \emph{(Maps that respect the split; proved.)} Let $\ell = 4$, $g = y_{1}\cdots y_{r}$ with each $y_{i}$ a vector of $V_{+}$ or of $V_{-}$ with $Q(y_{i}) \neq 0$, and $\alpha_{g}(x) = gxg^{-1}$. Then $\alpha_{g}$ is an automorphism that commutes with the adjoint, maps $V_{+}$ and $V_{-}$ onto themselves, flags to flags, atoms to atoms and sector projectors to sector projectors, and $\tau_{c}\circ\alpha_{g} = \tau_{\sigma c}$ with $\sigma = (-1)^{n}$, $n$ the number of factors of $g$ in $V_{-}$. So $\tau_{c}(\alpha_{g}(E)) = \br{E}_{0}$ for every sector projector $E$ of every flag and every such $g$.
\item[(v)] \emph{(One reflection of the even block; proved.)} Let $\ell = 4$, $x_{0} = s_{\emptyset} + s_{12}$ and $E_{0} = \tfrac12\,x_{0}x_{0}^{\dagger}$. $E_{0}$ is an atom of the flag with modes $(e_{1} - e_{2},\, f_{1} + f_{2})$, $(e_{1} + e_{2},\, f_{2} - f_{1})$, $(e_{3}, f_{3})$, $(e_{4}, f_{4})$. Let $z_{\pm} = x_{0} - y_{\pm} = s_{12} \mp s_{1234}$ and $U_{\pm} = 1 - z_{\pm}z_{\pm}^{\dagger}$. Then $U_{\pm}$ is even, $U_{\pm}^{\dagger} = U_{\pm}$, $U_{\pm}^{2} = 1$, and
\[
U_{\pm}E_{0}U_{\pm}^{\dagger} = \Pi_{\pm}, \qquad \tau_{c}\bigl(U_{\pm}E_{0}U_{\pm}^{\dagger}\bigr) = \frac{1 \pm c}{16} .
\]
Consequently, for $c \in \Q$ the following are equivalent: (a) $|c| \le 1$; (b) $\tau_{c}$ is a state; (c) $\tau_{c}(uEu^{\dagger}) \ge 0$ for every even unitary $u$ and every atom $E$ of every flag.
\item[(vi)] \emph{(The rotation generated by a quartic element; proved.)} Let $\ell = 4$ and $T = v_{1}v_{2}v_{3}v_{4} - w_{4}w_{3}w_{2}w_{1}$. Then $T^{\dagger} = -T$ and $T^{3} = -T$. For rational $C, S$ with $C^{2} + S^{2} = 1$ the element $u_{C,S} = 1 + (1 - C)T^{2} + ST$ is an even unitary with $u_{C,S}\,s_{\emptyset} = Cs_{\emptyset} + Ss_{1234}$, and for the atom $P_{0}$ of the standard flag
\[
\tau_{c}\bigl(u_{C,S}P_{0}u_{C,S}^{\dagger}\bigr) = \frac{1 + 2CS\,c}{16} .
\]
$|2CS| < 1$ for all such $C, S$, and $2CS = (h^{2} - 1)/h^{2}$ for $C = a/h$, $S = (a + 1)/h$ with $a^{2} + (a + 1)^{2} = h^{2}$ (for $h = 5, 29, 169$ it is $\tfrac{24}{25}, \tfrac{840}{841}, \tfrac{28560}{28561}$).
\item[(vii)] \emph{(Products of local self-adjoint elements; proved.)} Let $\ell = 4m$, take a flag, a partition of its modes into groups, and for each group $g$ the subalgebra $\mathcal{A}_{g}$ generated by the vectors $u_{i}, u_{i}'$ of the modes of $g$. Let $A_{g} \in \mathcal{A}_{g}$ be self-adjoint, one for each group, multiplied in a fixed order. If every group has at most three modes, then $\omega_{c}(A_{1}\cdots A_{G}) = \br{A_{1}\cdots A_{G}}_{0}$ for $m = 1$ and for $m = 2$; if in addition every $A_{g}$ is even, for every $m$. For $m = 3$, the standard flag and the four groups of three consecutive modes, the products $A_{g}$ of the three $f_{j}$ of each group are self-adjoint and odd, and $\omega_{c}(A_{1}A_{2}A_{3}A_{4}) = c^{3}$ while $\br{A_{1}A_{2}A_{3}A_{4}}_{0} = 0$.
\item[(viii)] \emph{(With the unit $I_{4}$ among the scalars; proved.)} Let $\ell = 4$ and adjoin four generators $\gamma_{0}, \gamma_{1}, \gamma_{2}, \gamma_{3}$ orthogonal to the $e_{j}, f_{j}$ with $Q(\gamma_{0}) = 1$, $Q(\gamma_{i}) = -1$, so that the algebra is $\Cl_{\Q}(5,7)$ with its blade-inverse adjoint, and let $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$: $I_{4}^{2} = -1$, $I_{4}^{\dagger} = -I_{4}$, and $I_{4}$ commutes with every $e_{j}$ and $f_{j}$. Then $a = \tfrac12(f_{2} - I_{4}f_{1})$ and $a' = \tfrac12(f_{4} - I_{4}f_{3})$ satisfy $a^{2} = 0$, $aa^{\dagger} + a^{\dagger}a = 1$, likewise $a'$; their numbers $n = a^{\dagger}a = \tfrac12(1 - I_{4}f_{1}f_{2})$ and $n' = \tfrac12(1 - I_{4}f_{3}f_{4})$ are commuting self-adjoint idempotents; and
\[
(1 - 2n)(1 - 2n') = -B_{-} .
\]
For $\tau_{c}(x) = \br{(1 + cB_{-})x}_{0}$ on $\Cl_{\Q}(5,7)$, which restricts to $\tau_{c}$ on the four modes, the joint sectors have the weights $\tau_{c}(nn') = \tau_{c}((1 - n)(1 - n')) = (1 - c)/4$ and $\tau_{c}(n(1 - n')) = \tau_{c}((1 - n)n') = (1 + c)/4$. So if modes may be formed from two generators of one sign with the unit $I_{4}$, the element $B_{-}$ is, up to sign, a product of two mode parities and the sector weights are non-negative exactly for $|c| \le 1$. Such a mode is not a mode $(u, u')$ of the Setting, and that it labels a record is not asserted.
\end{enumerate}
\emph{Reading (argued).} \emph{What cannot separate.} The functionals $\tau_{c}$ with $|c| > 1$ are not states, and by (i), (iv) and (vii) they cannot be told from the trace by flag-sector weights at any number of copies, by flag-sector weights after any map that respects the split, or by products of even local self-adjoint elements of groups of at most three modes. In the stored two-copy result \claimref{synthesis.local-records-give-the-chsh-bound-without-positivity-and-reversal-on-one-party-keeps-them} two copies leave only a state and its reversal; here copies remove nothing. By (iii) no stored premise that has the form of an invariance, of a vanishing of interference terms or of any other linear condition can hold for the states $\tau_{c}$, $0 < |c| \le 1$, and fail for the functionals with $|c| > 1$: it holds for every $c$, for one $c$ or for none. If the premise \claimref{one-relation.recorded-sectors-superselected-premise} is read as the vanishing of the interference terms between the atoms of a fully recorded flag, it removes the term in $B_{-}$ for every $c \neq 0$, states included; read as naming sectors and no values, it says nothing of $c$. Which reading is meant is not decided here. \emph{What separates.} Among the conditions examined here, a sign condition on an element that is not balanced. By (v) one such condition is that weights of flag records stay non-negative after every even unitary, which on this family is positivity itself; the unitary used is a reflection of the even block and is not a product of vectors, so it is not a map of the kind in (iv), and (vi) gives the same from a rotation generated by a quartic element in place of the bivectors that generate the maps of (iv). That unitaries of this kind occur between a system and its record is a hypothesis, not decided by any stored premise examined here (none is listed by id and version, so no independence statement is made). If every self-adjoint rational idempotent labels a record, $\Pi_{\pm}$ does, and the functionals with $|c| > 1$ are excluded. \emph{An observation.} The hypotenuses $5, 29, 169$ in (vi) are the denominators of the stored record values $\tfrac{14}{5}, \tfrac{82}{29}, \tfrac{478}{169}$ of \claimref{synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records}; both come from rational points of a circle nearest to the diagonal, and no further relation is claimed. \emph{The scalars.} Clauses (i) to (vii) are over the rational scalars, where a mode pairs a generator of square $+1$ with one of square $-1$. By (viii) the conclusion that occupation patterns do not see $c$ does not survive the unit $I_{4}$ of the conventions, if modes made of two generators of one sign with that unit are admitted; the two dimensions that flag sectors miss at four modes are then the product of two such parities (over the real numbers a state of a composite is not fixed by products of local elements; prior art, from memory). Whether such modes label records is not decided by any stored premise examined here. \emph{Limits.} Nothing here derives (P) or proves it independent of the stored premises; (vii) is a count for the stated groups only; and with odd local elements three copies do see $c$.

## technical
The four-mode theorem left a family of functionals on four modes, the trace plus $c$ times the scalar part against $B_{-} = f_{1}f_{2}f_{3}f_{4}$, which all have the flag-sector weights of the trace and are states only for $|c| \le 1$. This result asks what distinguishes the members with $|c| > 1$ from states.

Copies do not. The product of $m$ copies is the scalar part against a product of factors $1 + cB_{i}$, whose terms other than $1$ are blades made of $4j$ of the generators of square $-1$ and none of square $+1$. Sector projectors of flags of the $4m$ modes have as many generators of each kind in every blade, whether or not the flag's modes mix the copies. So every flag-sector weight of the product is that of the trace, for every $m$ and $c$; this is checked exactly at eight modes on flags whose vectors lie in both copies.

Maps that respect the split do not. Conjugation by a product of vectors, each among the generators of one sign, commutes with the adjoint, sends flags to flags and changes at most the sign of $c$.

No condition closed under affine combinations does, because $c \mapsto \tau_{c}$ is an affine line. $B_{-}$ anticommutes with the bivector of every mode, so it exchanges each atom of a flag with the atom of opposite occupations: invariance under the parity of one mode, or the vanishing of interference between the atoms of a flag, forces $c = 0$ and so removes the states with $c \neq 0$ together with the functionals that are not states; invariance under the total parity allows every $c$.

Locality in small groups does not: a product of self-adjoint elements, one from each of several groups of at most three modes of a flag, sees neither one copy nor two, since a product of generators of square $-1$ is self-adjoint only when their number is $0$ or $3$ modulo $4$ and neither $4$ nor $8$ is a sum of threes. Twelve is, and with odd elements three copies give the value $c^{3}$.

What does: a reflection of the even block, $U = 1 - zz^{\dagger}$ with $z = s_{12} \mp s_{1234}$, carries an atom of a flag to an idempotent on which $\tau_{c}$ has the weight $(1 \pm c)/16$. So non-negative flag weights after every even unitary hold exactly for $|c| \le 1$. A rotation generated by $v_{1}v_{2}v_{3}v_{4} - w_{4}w_{3}w_{2}w_{1}$ at a rational angle $\theta$ gives the weight $(1 + c\sin 2\theta)/16$.

The scalars matter. With four further generators of signature $(1,3)$ and their product $I_{4}$, which commutes with the modes and squares to $-1$, the elements $\tfrac12(f_{2} - I_{4}f_{1})$ and $\tfrac12(f_{4} - I_{4}f_{3})$ are modes made of generators of one sign; the product of their parities is $-B_{-}$, and their joint sectors have the weights $(1 \mp c)/4$. So over the rational scalars occupation patterns never see $c$, and with the unit $I_{4}$ and such modes they do.

Ledger: transport-absent: no result of the transport principle is a premise.

## lay
An earlier result of the series found, for a system of four independent modes, a family of assignments of frequencies that agree with an ordinary quantum state on every pattern of occupation of every set of modes, although some members of the family are not quantum states at all: they would give a negative probability to another yes-or-no question. This result asks what could expose those members.

Taking several copies of the system does not, however the modes of the copies are mixed. Free evolution, the kind that turns modes into other modes, does not. No rule that says "the assignment must be unchanged by such-and-such an operation" or "such-and-such interference must be absent" can do it either: any rule of that shape removes the bad members only together with good ones. Questions that look at three modes or fewer at a time do not.

What exposes them is an interaction that is not free evolution: one of two particular operations that couple all four modes, followed by an ordinary reading of occupations, gives a negative frequency for every bad member, and neither does so for a good one. So whether these fake assignments are ruled out depends on which operations are allowed between a system and its record, which the series has not fixed. It also depends on the numbers allowed: with the complex unit that the series uses for its fields, modes of a second kind can be formed, and occupation patterns of those modes expose the fake assignments directly.

## one-liner
The functionals $x \mapsto \br{(1 + cf_{1}f_{2}f_{3}f_{4})x}_{0}$ of four modes keep the flag-sector weights of the trace under any number of copies (flags that mix the copies included) and under conjugation by vectors of the split, no condition closed under affine combinations holds exactly for $|c| \le 1$, and one even reflection followed by a flag record gives the weight $(1 \pm c)/16$, so non-negative flag weights after every even unitary hold exactly when $|c| \le 1$; with the unit $I_{4}$ adjoined, $-f_{1}f_{2}f_{3}f_{4}$ is the product of the parities of two modes made of generators of one sign.
