---
id: synthesis.imported-euler-class-of-oriented-vector-bundles
kind: claim
version: 1
title: 'Imported: the Euler class of an oriented vector bundle (Milnor and Stasheff)'
status: imported
region: synthesis
subject: walls
tags: [classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal and drafting
  source: run 2026-12-30-decidable
review: draft
imported_from:
- citation: 'J. W. Milnor and J. D. Stasheff, Characteristic Classes, Annals of Mathematics Studies 76, Princeton University Press (1974).'
  key: MilnorStasheff1974
  locator: 'Section 9 (definition of the Euler class after Theorem 9.1; Properties 9.2, 9.3, 9.5, 9.6 and 9.7) and Section 12 (Theorem 12.5)'
extraction:
  open_problem: op.wall-class-invariant
  note: >-
    Imported so that a rung-count result can use the one unstable characteristic class it needs: the stored
    background of the lens-space results has the Euler class of plane bundles only, as an obstruction, and
    Stiefel-Whitney classes cannot see the difference between two bundles that are stably isomorphic. Checked
    against the book on 31 December 2026: the statements were read on the page images of a scanned copy
    (https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf), pages 95 to 103, 140, 141, 146 and 147, not on a printed
    copy, and the stored statement agrees with them. Read there: Theorem 9.1 (p. 97) and the definition of e as
    the class corresponding to the restriction of the fundamental class u, in integer cohomology of degree the
    rank (p. 98); Property 9.2, naturality under orientation-preserving bundle maps, with zero for a trivial
    bundle of positive rank (p. 98); Property 9.3, orientation reversal changes the sign (p. 98); Property 9.5,
    reduction modulo 2 is the top Stiefel-Whitney class (p. 99); Property 9.6, Whitney sum to cup product and
    cartesian product to cross product, with the direct sum oriented by an oriented basis of the first summand
    followed by one of the second (p. 100); Property 9.7, a nowhere-zero cross-section forces e = 0 (p. 101);
    the primary obstruction class (p. 140) and its top case, for one nowhere-zero section (p. 146); Theorem
    12.5, over a CW-complex that class equals e (p. 147). An earlier reading of 30 December 2026 had been
    through a machine summary of the text layer; it gave the product formula for the cartesian product up to
    sign, where the book states it with no sign (its proof finds a sign that can be ignored, the product having
    order two when a rank is odd). The pages read put no condition on the base in Section 9; the stored
    statement asks for a paracompact one, which only narrows it (harmless for compact walls). The remark after
    clause (vi), on the stored background (G), is the store's and not the source's. Not confirmed
    and not part of this Fact: any sign convention beyond those stated, the Gysin sequence, and the relation
    to Pontryagin classes. Topological: a statement about bundles over spaces, written in its source's
    language.
  source_formal: 'For an oriented $n$-plane bundle $\xi$ with total space $E$, $E_{0}$ the nonzero vectors and base $B$, the Euler class $e(\xi) \in H^{n}(B; \mathbb{Z})$ is the class corresponding to $u|E$ under $\pi^{*} : H^{n}(B; \mathbb{Z}) \to H^{n}(E; \mathbb{Z})$, with $u \in H^{n}(E, E_{0}; \mathbb{Z})$ the fundamental class of Theorem 9.1. Property 9.2: if $f : B \to B''$ is covered by an orientation preserving bundle map $\xi \to \xi''$ then $e(\xi) = f^{*}e(\xi'')$. Property 9.3: reversing the orientation changes the sign of $e$. Property 9.5: the reduction modulo $2$ of $e(\xi)$ is $w_{n}(\xi)$. Property 9.6: $e(\xi \oplus \xi'') = e(\xi) \cup e(\xi'')$ and $e(\xi \times \xi'') = e(\xi) \times e(\xi'')$. Property 9.7: if $\xi$ has a nowhere zero cross-section then $e(\xi) = 0$. Theorem 12.5: if $\xi$ is an oriented $n$-plane bundle over a CW-complex, the primary obstruction class to a nowhere zero cross-section is equal to $e(\xi)$.'
outside_ga:
  kind: imported
  why: 'A classical construction of algebraic topology (a cohomology class of the base attached to an oriented vector bundle), taken from the literature and stated in its source''s language; it has no geometric-algebra form.'
---

## formal
Let $\xi$ be an oriented real vector bundle of rank $n \geq 1$ over a paracompact space $B$. There is a class $e(\xi) \in H^{n}(B; \Z)$, the \emph{Euler class}, with the following properties.
\begin{enumerate}
\item[(i)] \emph{(Naturality.)} If $f : B \to B'$ is covered by a bundle map $\xi \to \xi'$ that is an orientation-preserving isomorphism on each fibre, then $e(\xi) = f^{*}e(\xi')$. In particular isomorphic oriented bundles have the same class, and a trivial bundle has class zero.
\item[(ii)] \emph{(Orientation.)} Reversing the orientation of $\xi$ changes the sign of $e(\xi)$.
\item[(iii)] \emph{(Reduction.)} The reduction of $e(\xi)$ modulo $2$ is the top Stiefel-Whitney class $w_{n}(\xi)$.
\item[(iv)] \emph{(Sums.)} For oriented bundles $\xi, \xi'$ over $B$, with $\xi \oplus \xi'$ oriented by an oriented basis of $\xi$ followed by one of $\xi'$: $e(\xi \oplus \xi') = e(\xi) \cup e(\xi')$.
\item[(v)] \emph{(Sections.)} If $\xi$ has a nowhere-zero section, then $e(\xi) = 0$.
\item[(vi)] \emph{(Obstruction.)} If $B$ is a cell complex, $e(\xi)$ is the primary obstruction class to a nowhere-zero section of $\xi$.
\end{enumerate}
\emph{Remark (the store's, not the source's).} For an oriented plane bundle the class of (vi) is the one that the background (G) of \claimref{synthesis.cohomology-of-the-quarter-turn-lens-spaces-from-the-equivariant-cell-structure} calls its Euler class.
A topological statement, flagged as such. \emph{Provenance:} \cite[Section 9, Properties 9.2, 9.3, 9.5, 9.6, 9.7; Section 12, Theorem 12.5]{MilnorStasheff1974}, read on the page images of a scanned copy and compared with this statement on 31 December 2026.

## technical
An oriented real vector bundle of rank $n$ has a characteristic class in the integer cohomology of its base in degree $n$. It is unchanged by isomorphisms that keep the orientation, changes sign with the orientation, reduces modulo $2$ to the top Stiefel-Whitney class, is multiplicative on direct sums, and vanishes when the bundle has a section without zeros; over a cell complex it is the first obstruction to such a section. Unlike the Stiefel-Whitney and Pontryagin classes it is not a stable invariant: adding a trivial line makes it zero. The series uses it where two bundles are isomorphic after adding trivial bundles and still not isomorphic, which is the situation of a rung count on a side that is neither definite nor in the stable range.

## lay
A bundle attaches a vector space to each point of a space, and it can be twisted so that no choice of a nonzero vector at every point is continuous. For bundles with a sense of orientation, topology has a standard measure of that twisting, the Euler class. It is zero whenever a nowhere-vanishing choice exists, and for a bundle built from two pieces it is the product of the measures of the pieces. The collection takes this standard tool from a textbook, where it was looked up, and uses it to tell apart two bundles that every coarser measure treats as equal.

## one-liner
An oriented rank-$n$ bundle $\xi$ over a paracompact base has an Euler class $e(\xi) \in H^{n}(B; \Z)$: natural, sign-reversing with the orientation, $w_{n}$ modulo $2$, with $e(\xi \oplus \xi') = e(\xi) \cup e(\xi')$, zero when $\xi$ has a nowhere-zero section, and equal to the primary obstruction over a cell complex (Milnor and Stasheff 1974, Section 9 and Theorem 12.5; read on the pages of a scanned copy).
