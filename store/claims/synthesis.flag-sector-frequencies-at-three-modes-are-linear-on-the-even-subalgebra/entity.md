---
id: synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra
kind: claim
version: 1
title: 'Flag-sector frequencies at three modes: linear given additivity, a relocation of (P)'
status: proved
region: synthesis
subject: clifford-structure
tags: [finite-models, ladder-pairs, measurement-and-records, spinor-modules]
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
  - synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_every_rational_ray_of_a_block_is_the_vacuum_of_a_flag_adapted_to_the_split
- kind: check
  ref: check.py::check_every_rational_orthogonal_frame_of_a_block_is_the_frame_of_one_flag
- kind: check
  ref: check.py::check_block_projectors_are_flag_sectors_and_mixed_ones_need_special_pairs
lineage:
  motivated_by:
  - synthesis.premise-positivity-of-values
  - one-relation.recorded-sectors-superselected-premise
  - correspondence.twistors-are-states-three-ladder-pairs
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against the attack item of 24 November 2026 of the problem (the flag-sector form of the record
    hypothesis, the exact test at three modes). The test is decided: at three modes the vacua of the rational
    maximal null subspaces adapted to the split are exactly the rational rays of the two blocks, and the rational
    orthogonal frames of a block are exactly the atom sets of flags. Verdict by the criterion registered before
    the computation: a relocation of Premise (P) on the even subalgebra of three modes, not a derivation. The
    hypothesis (FF), frequencies that are functions of the sector projector, additive within each flag, defined
    for every rational flag adapted to the split, is not a stored result and is not granted by the recording
    premise, which names the sectors of the flag of one measurement and no weights. Three modes only: four
    modes are not treated here. The status proved refers to clauses (i) to (v); clause (vi) is a statement
    about the store on 14 December 2026. The proof of (i) is the standard purity of half-spinors in dimension
    six, given here over the rationals for the split form; the stored result for the conformal spinors of
    $\Cl(2,4)$ is the same statement over the scalars of that module. No assumes edge is added. Decisions for
    the maintainer: whether the record hypothesis of the open problem is to be worded as (FF); whether the
    recording premise is to say that every rational flag adapted to the split is the flag of some measurement.
---

## formal
\emph{Setting.} $\Cl_{\Q}(3,3)$ with generators $e_{j}$, $f_{j}$ ($j = 1, 2, 3$), $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, the adjoint $\dagger$ (the linear extension of the inverse on blades) and the pseudoscalar $\Gamma = e_{1}f_{1}e_{2}f_{2}e_{3}f_{3}$, as in Corollary \claimref{synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on}. $V = V_{+} \oplus V_{-}$ is the space of vectors, $V_{+}$ spanned by the $e_{j}$ and $V_{-}$ by the $f_{j}$ (the split); on vectors $\dagger$ is the reflection $\theta$ with $\theta = 1$ on $V_{+}$ and $-1$ on $V_{-}$, and $\ip{v}{w}_{\theta} := v \cdot \theta(w)$ is a positive definite symmetric form on $V$. With $c_{j} = \tfrac12(e_{j} + f_{j})$, $a_{j} = c_{j}^{\dagger} = \tfrac12(e_{j} - f_{j})$ and $P_{0} = a_{1}c_{1}a_{2}c_{2}a_{3}c_{3}$, a \emph{spinor} is an element $\psi$ of the left ideal $\Cl_{\Q}(3,3)P_{0}$, even or odd; $\psi^{\dagger}\psi = N(\psi)P_{0}$ with $N(\psi) > 0$ for $\psi \ne 0$, and the \emph{ray} of $\psi$ is the projector $E_{\psi} = \psi\psi^{\dagger}/N(\psi)$, a self-adjoint idempotent of the even subalgebra below $\tfrac12(1 + \Gamma)$ for even $\psi$ and below $\tfrac12(1 - \Gamma)$ for odd $\psi$ (the rank-one projectors of the two blocks of size four). A \emph{mode adapted to the split} is a null vector $w \ne 0$; then $w^{\dagger} = \theta(w)$, $ww^{\dagger} + w^{\dagger}w = 2c$ with $c = \ip{w}{w}_{\theta} > 0$, $w + w^{\dagger} \in V_{+}$, $w - w^{\dagger} \in V_{-}$, and $n_{w} = w^{\dagger}w/2c$ is its number projector. A \emph{flag adapted to the split} is a triple of modes with $w_{i} \cdot w_{j} = 0 = \ip{w_{i}}{w_{j}}_{\theta}$ for $i \ne j$; its eight \emph{atoms} are the products of $n_{w_{i}}$ or $1 - n_{w_{i}}$ over $i$, its \emph{sectors} the sums of atoms, and its \emph{vacuum} the atom $\prod_{i}(1 - n_{w_{i}})$. For a ray $E$ put $W(E) = \{v \in V : vE = 0\}$.
\begin{enumerate}
\item[(i)] \emph{(Every ray is pure; proved.)} For every ray $E$ of either block, $W(E)$ is a null subspace of $V$ of dimension three, and $E$ is the only ray annihilated by $W(E)$.
\item[(ii)] \emph{(The flag of a ray; proved.)} $V = W(E) \oplus \theta(W(E))$. Every basis $w_{1}, w_{2}, w_{3}$ of $W(E)$ that is orthogonal for $\ip{\cdot}{\cdot}_{\theta}$ (one exists over $\Q$, with no square root) is a flag adapted to the split, and its vacuum is $E$. Conversely the vacuum of a flag adapted to the split is a ray $E$ with $W(E)$ spanned by the three modes. So the rays of the two blocks are exactly the atoms of the flags adapted to the split.
\item[(iii)] \emph{(The flag of a frame; proved.)} Let $E_{0}, E_{1}, E_{2}, E_{3}$ be rays of one block with $E_{i}E_{j} = 0$ for $i \ne j$ (a rational orthogonal frame of the block). Then $W(E_{0}) \cap W(E_{k})$ is a line for $k = 1, 2, 3$; generators $w_{1}, w_{2}, w_{3}$ of the three lines are pairwise orthogonal for $\ip{\cdot}{\cdot}_{\theta}$ and form a flag adapted to the split whose atoms in that block are $E_{0}$ (the vacuum) and $E_{k} = n_{w_{i}}n_{w_{j}}(1 - n_{w_{k}})$, $\{i, j, k\} = \{1, 2, 3\}$. The flag is determined by the frame and the choice of $E_{0}$ up to scaling the modes. Hence every self-adjoint idempotent below $\tfrac12(1 + \Gamma)$, or below $\tfrac12(1 - \Gamma)$, is a sector of some flag adapted to the split, and two orthogonal ones are sectors of one common flag.
\item[(iv)] \emph{(Not every even projector is a flag sector; proved.)} The atoms of a flag in the block not containing its vacuum $E_{\psi}$ are the rays of $w_{i}^{\dagger}\psi$ and of $w_{1}^{\dagger}w_{2}^{\dagger}w_{3}^{\dagger}\psi$. So for a ray $E$ of one block and a ray $E'$ of the other, $E + E'$ is a sector of a flag only for special pairs; for instance $E_{P_{0}} + E_{(c_{1}c_{2}c_{3} + c_{1})P_{0}}$ is an even projector that is a sector of no flag adapted to the split.
\item[(v)] \emph{(Linearity of flag-sector frequencies; proved, given the stored corollary.)} Let $\mathcal{S}$ be the set of all sectors of all flags adapted to the split. Hypothesis (FF): $\mu : \mathcal{S} \to V$, $V$ a vector space over $\Q$, is a function of the projector (the same value whichever flag the projector is a sector of), with $\mu(E + E') = \mu(E) + \mu(E')$ whenever $E$ and $E'$ are sums of disjoint sets of atoms of one flag. Then $\mu$ is the restriction to $\mathcal{S}$ of a $\Q$-linear map $L$ from the even subalgebra to $V$, and $L$ is the only one with $L(x^{\dagger}) = L(x)$. If moreover $V = \Q$, $\mu \ge 0$ and $\mu(1) = 1$, then $\mu$ is the restriction of a state in the sense of Premise \claimref{synthesis.premise-positivity-of-values} (linear, $\omega(1) = 1$, $\omega(xx^{\dagger}) \ge 0$), the only one that vanishes on odd elements. What the proof uses of (FF): values on the sectors inside one block (among them the block identities $\tfrac12(1 \pm \Gamma)$, which are sectors of every flag), additivity within a flag, and that the value depends on the projector alone. It uses no additivity between sectors of different flags and no value on a projector outside $\mathcal{S}$.
\item[(vi)] \emph{(Verdict: a relocation of (P), not a derivation; a statement about the store on 14 December 2026.)} Every state of Premise (P) restricts to a function satisfying (FF) with the sign and the normalisation, and by (v) every such function comes from one. So on the even subalgebra of three modes, (FF) with $V = \Q$, $\mu \ge 0$, $\mu(1) = 1$ is Premise (P) stated on fewer elements: on the sector projectors of the flags adapted to the split in place of all elements $xx^{\dagger}$. That is what is gained. Non-negativity, additivity and the dependence on the projector alone are hypotheses; the last is of the strength of the conclusion. Premise \claimref{one-relation.recorded-sectors-superselected-premise} names the flag sectors labelled by the records of a measurement; it grants no weights, no additivity, no statement that every rational flag adapted to the split is the flag of a measurement, and no reason why a sector shared by two flags has one frequency. The statement is for three modes.
\end{enumerate}

## technical
The even subalgebra of three modes is two blocks of size four. A rank-one projector of a block is the ray of a half-spinor. In dimension six every half-spinor is pure: its annihilator among the vectors is a maximal null subspace $W$. The proof is constructive over the rationals: a spinor with a vacuum part is $(1 + B)$ applied to the vacuum, with $B$ a bivector of creators whose square is zero, and conjugation by $1 + B$ maps vectors to vectors; a spinor with no vacuum part is first moved by a product of two generators.

The adjoint of the split acts on vectors as the reflection $\theta$ that reverses the generators of square $-1$. Since $w \cdot \theta(w) > 0$ for $w \ne 0$, $\theta(W)$ is a complement of the null space $W$, and an orthogonal basis of $W$ for the positive form $v \cdot \theta(w)$, found by the Gram-Schmidt process without square roots, is a set of three commuting modes whose pairs $(w + w^{\dagger}, w - w^{\dagger})$ lie in the two halves of the split. The ray is the vacuum of that flag.

For an orthogonal frame of a block the flag is explicit: the mode $w_{k}$ spans the line common to the annihilators of $E_{0}$ and $E_{k}$. The proof identifies the orthogonal complement of the vacuum in the block with the bivectors of $\theta(W)$, with the induced form, and uses that in dimension three the orthogonal frames of the bivectors are the duals of the orthogonal frames of the vectors.

So every projector of a block is a sector of a flag, and the stored corollary on additive weights applies to a frequency function defined on flag sectors only, provided it is a function of the projector and additive within each flag; the values may lie in any vector space over the rationals, and the sign condition is used only for numbers. The result is the Born form on the even subalgebra of three modes. It is a relocation of Premise (P), not a derivation: the hypotheses are (P) on fewer elements.

Ledger: transport-absent. No result of the transport principle is a premise: the statements are the standard geometry of pure spinors in dimension six, over the rationals, with the stored corollary on additive weights. The algebra of three modes with its split, each mode a plane with one direction that squares to $+1$ and one that squares to $-1$, is the object the transport principle builds, which is why the result bears on the record hypothesis.

## lay
The series' account of quantum probabilities rests on an assumption, called (P), that every measurable quantity of a certain form has a non-negative average. The premises about measurement records name much less: the yes-or-no questions that a record can answer, which correspond to particular sets of three independent switches.

This result asks whether assuming well-behaved frequencies only for those record questions is enough, for a system of three switches. It is. Every elementary yes-or-no question about such a system turns out to be a record question for a suitable set of three switches, and every complete set of mutually exclusive questions belongs to one such set. A known theorem then shows that frequencies which add up properly must follow the standard quantum rule.

This does not explain the quantum rule. The assumption that a question has the same frequency whichever set of switches it is asked with is as strong as the conclusion. What is gained is a shorter list of quantities about which anything has to be assumed. The result is for three switches only.

## one-liner
A relocation of Premise (P), not a derivation: in $\Cl_{\Q}(3,3)$ every rank-one projector of either block of the even subalgebra is the vacuum of a flag adapted to the split (its annihilator $W$ is a rational maximal null subspace, $\theta(W)$ is a complement because $w \cdot \theta(w) > 0$, and an orthogonal basis of $W$ for that positive form gives the modes with no square root), and every rational orthogonal frame of a block is the atom set of one flag (the mode $w_{k}$ spans $W(E_{0}) \cap W(E_{k})$); hence, by the stored corollary on additive weights, a function on flag sectors, with values in a vector space over $\Q$, that depends on the projector alone and is additive within each flag (hypothesis (FF), not stored) is linear on the even subalgebra of three modes, and a frequency function of that kind with non-negativity and normalisation is the restriction of a state of (P).
