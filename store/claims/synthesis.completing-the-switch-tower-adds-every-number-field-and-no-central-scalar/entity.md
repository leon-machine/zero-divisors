---
id: synthesis.completing-the-switch-tower-adds-every-number-field-and-no-central-scalar
kind: claim
version: 1
title: Completing the switch tower adds every number field and no central scalar
status: proved
region: synthesis
subject: tower
tags: [idempotents, limits, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-04-continuum-switch
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea and direction (the bit as a fermionic switch, a new switch at each level of transport, and whether this leads to the continuum)'
- name: Claude Opus 5.5
  role: 'proposal, mathematics and drafting'
  source: run 2026-12-04-continuum-switch
- name: Claude Opus 5.5
  role: 'independent review (the construction of clause (ii), which corrected the first draft''s "no transcendental element")'
  source: run 2026-12-04-continuum-switch
review: draft
lineage:
  motivated_by:
  - note.synthesis.the-tower-classifies-the-continuum-and-does-not-create-it
  - synthesis.unital-fields-of-the-switch-tower-have-two-power-degree
derivations:
- name: main
  uses:
  - synthesis.size-of-an-element-of-the-switch-tower@1
  - synthesis.imported-rank-completion-of-the-doubled-matrix-algebra@1
  - synthesis.unital-fields-of-the-switch-tower-have-two-power-degree@1
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_companion_matrices_of_t_n_minus_two_converge_in_size
- kind: check
  ref: check.py::check_polynomials_in_the_companion_matrix_are_invertible
- kind: proof
  derivation: main
extraction:
  note: >-
    From run 2026-12-04-continuum-switch (Run A), with the independent referee's construction for clause (ii). The
    finite rungs hold unitally only fields of two-power degree
    (synthesis.unital-fields-of-the-switch-tower-have-two-power-degree); completing the tower in its size removes
    that restriction and produces subfields isomorphic to Q(t), while the centre stays Q. This sharpens clause (d) of
    note.synthesis.the-tower-classifies-the-continuum-and-does-not-create-it: transcendental elements do arise, as
    non-central elements, but no transcendental scalar and nothing that singles out pi. The first draft's "no
    transcendental after completion" was false and is not claimed. Rests on the imported Fact (von Neumann,
    Goodearl, Ara and Claramunt), clauses (b) to (e), and on the standard fact that a finitely generated submodule
    of a finitely generated projective module over a regular ring is a direct summand (Goodearl, Von Neumann
    Regular Rings, Theorem 1.11, cited from memory) and that unit-regular rings are directly finite (cited from
    memory). Ledger: transport-absent.
---

## formal
Let $T = \bigcup_{k}\Cl_{\Q}(k,k)$ with its size $N$ (Theorem \claimref{synthesis.size-of-an-element-of-the-switch-tower}), and let $\mathcal{M}_{\Q}$ be its completion in the distance $N(a - b)$, with the extended size $\overline{N}$; by Fact \claimref{synthesis.imported-rank-completion-of-the-doubled-matrix-algebra} this is von Neumann's continuous regular ring over $\Q$.
\begin{enumerate}
\item[(i)] \emph{(Every number field.)} For every $d \ge 1$ there are orthogonal idempotents $e_{1}, \ldots, e_{d}$ of size $1/d$, pairwise conjugate by units, with $e_{1} + \cdots + e_{d} = 1$; so $\mathcal{M}_{\Q} \cong \mathrm{M}_{d}(e_{1}\mathcal{M}_{\Q}e_{1})$, and every number field of degree $d$ embeds in $\mathcal{M}_{\Q}$ as a unital subfield. In particular $\mathcal{M}_{\Q}$ contains $c$ with $c^{3} = 2$, which no finite rung contains unitally (Theorem \claimref{synthesis.unital-fields-of-the-switch-tower-have-two-power-degree}(i)).
\item[(ii)] \emph{(Transcendental elements.)} In the model $\varinjlim\mathrm{M}_{2^{j}}(\Q)$ of the Fact, along $a \mapsto \operatorname{diag}(a, a)$, let $C_{n}$ ($n = 2^{j}$) be the companion matrix of $t^{n} - 2$. Then $N(C_{2n} - \operatorname{diag}(C_{n}, C_{n})) \le 1/n$, so $(C_{n})$ converges to some $x \in \mathcal{M}_{\Q}$, and $p(x)$ is invertible for every nonzero $p \in \Q[t]$; hence $x$ generates a unital subfield isomorphic to the field $\Q(t)$ of rational functions.
\item[(iii)] \emph{(No new scalar.)} The centre of $\mathcal{M}_{\Q}$ is $\Q$. So the element $x$ of (ii), and every element generating a transcendental subfield, is not central: the completion extends what the tower contains, not its field of scalars, and as rings $\Q(x) \cong \Q(t) \cong \Q(\pi)$, so nothing in the ring singles out $\pi$.
\end{enumerate}

## technical
At every finite rung of the switch tower the fields that sit there with the tower's unit have degree a power of two, and odd-degree fields sit only in corners. Completing the tower in its size, which gives von Neumann's continuous ring, lifts this at once. Idempotents of size $1/d$ now exist for every $d$, so the completion is a $d \times d$ matrix ring over a corner and every number field sits in it unitally, a cube root of $2$ included. Transcendental elements appear too: the companion matrices of $t^{2^{j}} - 2$ settle in size, and their limit generates a copy of the field of rational functions. What does not appear is a new scalar: the centre of the completion is still the rationals. A transcendental such as $\pi$ is available only as a non-central element generating an abstract copy of $\Q(t)$, and nothing in the ring distinguishes it from any other transcendental. That is the part of the continuum premise (F4) that the switch tower does not reach.

## lay
Filling in the gaps of the endless tower of switches lets every kind of algebraic number fit, including cube roots, which no finite stage holds, and even numbers that solve no equation at all. But these appear only as objects inside the algebra, never as new ordinary numbers that commute with everything, and the algebra has no way of telling which of them is pi.

## one-liner
The size completion of the switch tower contains idempotents of size $1/d$ for every $d$ and so every number field unitally, and limits of companion matrices generating copies of $\Q(t)$, while its centre stays $\Q$: transcendental elements, but no new scalar and nothing that singles out $\pi$.
