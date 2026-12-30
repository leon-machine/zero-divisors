---
id: synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension
kind: claim
version: 1
title: 'Two-sided against one-sided rung count: an inequality and five cases of equality'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, tameness, hyperbolic-plane]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
about:
- sheaf.tameness
derivations:
- name: main
  uses:
  - synthesis.wall-rung-count-is-height-of-dying-line-class@3
  - synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line@1
  - synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line@1
  - synthesis.lens-space-wall-rung-count-sees-the-integral-twist@7
  - synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side@2
  - synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs@1
  - synthesis.imported-stiefel-connectivity-and-grassmannian-classification@1
  - sheaf.imported-real-line-bundles@1
  - sheaf.degeneration-sheaf@7
  - std-algebra.spin-double-cover@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_explicit_passage_through_the_wall
- kind: check
  ref: check.py::check_deformations_on_a_sheared_wall_form
- kind: check
  ref: check.py::check_complement_of_a_line_in_four_dimensions_is_three_copies_of_it
- kind: check
  ref: check.py::check_ranges
- kind: check
  ref: check.py::check_stored_walls_fall_under_the_equality_cases
- kind: check
  ref: check.py::check_power_of_projective_three_space_falls_under_the_fifth_case_only
lineage:
  motivated_by:
  - synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line
  - synthesis.wall-rung-count-is-height-of-dying-line-class
extraction:
  open_problem: op.eigenbundle-class-of-degenerations
  note: >-
    The record of op.eigenbundle-class-of-degenerations leaves open whether the two-sided number of rungs of a
    wall, bounded below through the transfer clause, equals the stored one-sided count. Answered here in part.
    One direction holds always: a one-sided completion is the physical half of a two-sided one with the same
    number of rungs, so the two-sided count is at most the one-sided count. The other direction is reduced to
    one condition, that the far form's positive eigenbundle contain a copy of the dying line (that copy is the
    hyperbolic partner the one-sided wall form needs), and that condition is shown automatic for one or two
    rungs, above half the wall's dimension, on sides with one positive direction and on definite sides; a
    fifth case of equality needs no construction: where the one-sided count is attained by the necessary
    isomorphism alone (for instance where it equals the height of x), the two-sided count, which satisfies
    the same isomorphism, cannot be smaller. So the two counts agree on every tame wall of dimension at most
    five and on the stored walls listed in clause (5), each by one of the five cases (the powers of projective
    spaces of the stored product result, for n >= 2 in dimension nN >= 2k, eight at the least, by the fifth case only); they can differ
    only on walls of dimension at least six, with three or more rungs and at most half the dimension, on
    sides with at least two positive and one negative direction, and only where the one-sided count exceeds
    what the isomorphism allows. Whether they do differ
    there is not decided; among the stored quarter-turn lens walls the first case the theorem leaves open is
    L^9(4) on such sides, and only if the two-sided count there is four. The mirrored form of the stored
    stable-range criterion (comparison on negative subbundles when k >= q) is proved on the way. Ledger:
    transport-convenient in what it prices; the bundle theory is transport-absent.
---

## formal
\emph{Setting.} Let $(M, G)$ be a tame corank-one degeneration (\claimref{sheaf.tameness}) with compact wall $\Sig$ of dimension $d$, physical side $\Mp$ of signature $(p,q)$, $p \geq 1$, far side of signature $(p-1, q+1)$, dying line $\shL$ and a product collar $C \cong \Sig \times [-1,1]$, as in \claimref{synthesis.wall-rung-count-is-height-of-dying-line-class}; $T_{k} = T^{*}M \oplus \underline\R^{2k}$, $H_{k}$ the sum of $k$ hyperbolic planes, $\overline G$ the form induced on $T^{*}M|_{\Sig}/\shL$, $N(\cdot)$ and $P(\cdot)$ maximal negative and positive subbundles. A \emph{one-sided} $k$-rung completion is a $k$-rung completion in the sense of that theorem, and $k_{1}(\Sig)$, written $k(\Sig)$ there, is the least $k$ for which one exists. A \emph{two-sided} $k$-rung completion is a continuous symmetric form on $T_{k}$ over $C$, nondegenerate at every point, equal to $G \perp H_{k}$ on $\Sig \times \{1\}$ and to $G \perp K$ on $\Sig \times \{-1\}$ for a nondegenerate form $K$ on $\underline\R^{2k}$ over $\Sig$, the \emph{far form}; this is a completion in the sense of clauses (2) and (3) of \claimref{synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line} read on the collar (on $M = \Sig \times \R$ it extends over $M$), so $K$ has signature $(k+1, k-1)$ and $N := N(K)$ satisfies $N(\overline G) \oplus \shL \oplus N \cong N(\overline G) \oplus \underline\R^{k}$. Let $k_{2}(\Sig)$ be the least $k$ for which one exists. (For completions required to be defined and nondegenerate over all of $M$, as in the cited clause: such a completion restricts to one on the collar, so the cases of (4) below apply to its number of rungs as they stand; (1) applies to it when the far form extends over the far exterior, as it does on $M = \Sig \times \R$.)
\begin{enumerate}
\item \emph{(One-sided completions extend; proved.)} The restriction to $\Sig \times [0,1]$ of a one-sided $k$-rung completion extends to a two-sided $k$-rung completion, whose far form can be taken with a positive eigenbundle that contains a line subbundle isomorphic to $\shL$. Hence $k_{2}(\Sig) \leq k_{1}(\Sig)$. This does not hold by definition: a one-sided completion stops at the wall, while a two-sided one must end on the far side in $G \perp K$ with $K$ a form on the rungs alone; the proof moves the maximal negative subbundle of the wall form to $N(\overline G) \oplus \shL \oplus N_{K}$, with $N_{K}$ inside the rung summand, by three homotopies.
\item \emph{(The converse and its condition; proved.)} If a two-sided $k$-rung completion exists whose far form's positive eigenbundle contains a line subbundle isomorphic to $\shL$, a one-sided $k$-rung completion exists. So $k_{1}(\Sig)$ is the least $k$ for which a two-sided $k$-rung completion with that property exists.
\item \emph{(The stable criterion on negative subbundles; proved given the imported connectivity of Stiefel manifolds.)} If $k \geq q$, $2k > d$ and there is a bundle $N$ of rank $k - 1$ over $\Sig$ with $N(\overline G) \oplus \shL \oplus N \cong N(\overline G) \oplus \underline\R^{k}$, a one-sided $k$-rung completion exists. With the stored necessity clause: for $k \geq q$ and $2k > d$ a one-sided $k$-rung completion exists if and only if such an $N$ exists.
\item \emph{(Equality; proved, the second case given the imported connectivity of Stiefel manifolds.)} If a two-sided $k$-rung completion exists and $k \leq 2$, or $2k > d$, or $p = 1$, or $q = 0$, then a one-sided $k$-rung completion exists. Hence $k_{2}(\Sig) = k_{1}(\Sig)$ in each of the following cases: $k_{2}(\Sig) \leq 2$; $2k_{2}(\Sig) > d$; $p = 1$; $q = 0$. Also $k_{2}(\Sig) = k_{1}(\Sig)$ whenever $k_{1}(\Sig)$ equals the least $k$ for which a bundle $N$ of rank $k - 1$ with $N(\overline G) \oplus \shL \oplus N \cong N(\overline G) \oplus \underline\R^{k}$ exists, in particular whenever $k_{1}(\Sig) = \operatorname{ht}(x)$: the two-sided count satisfies that isomorphism too. In particular the two counts agree on every tame wall of dimension $d \leq 5$.
\item \emph{(Where they could differ.)} If $k_{2}(\Sig) < k_{1}(\Sig)$ then $d \geq 6$, $p \geq 2$, $q \geq 1$, $3 \leq k_{2}(\Sig) \leq d/2$, and $k_{1}(\Sig)$ exceeds the least $k$ for which the isomorphism of (4) has a solution $N$. The following stored walls fall under the first four cases of (4), with the hypotheses under which their counts are stored: the twisted cylinder, the torus wall, the three-torus wall, the walls on $L(4,1)$ on every side, the projective walls, the walls on $L^{5}(4)$ and $L^{7}(4)$ with $p \leq 4$, and the definite sides of the quarter-turn lens walls. The powers $(\R P^{n})^{N}$, $2 \leq n \leq 8$, $N \geq 2$, of the stored product result (\claimref{synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs}, clause (4)), given its imported K\"unneth formula, on sides with $p \geq 2$, $q \geq 1$ and in dimension $nN \geq 2k$, do not fall under those four cases; there the counts agree because $k_{1} = \operatorname{ht}(x)$, the fifth case. An instance is the wall on $(\R P^{3})^{3}$, $d = 9$, of type $(4,6)$, with $k_{1} = 4$. Among the quarter-turn lens walls the first that (4) does not cover is $L^{9}(4)$ on sides with $p \geq 2$ and $q \geq 1$, and there only if $k_{2} = 4 < k_{1}$.
\end{enumerate}
Not decided: whether $k_{2} < k_{1}$ occurs on any wall. Classical input: clause (i) of Fact \claimref{synthesis.imported-stiefel-connectivity-and-grassmannian-classification}, in the two consequences (S1), (S2) proved in \claimref{synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line}.

## technical
The store has two notions of completing a wall with $k$ rungs. The one-sided one lives on the physical side, is asked to restrict to the cometric along the wall, and gives the rung count of the wall. The two-sided one crosses the wall, is free along it, and ends on the far side in the cometric plus a fixed form on the rungs; the transfer clause bounds its number of rungs from below by the same condition as the one-sided count. This result compares them. At the wall a one-sided completion splits the rungs, after projection, into a partner of the dying line, a negative block and a positive block. Rotating the negative line of the hyperbolic pair onto the dying line itself turns the wall form's negative bundle into the negative directions of the far cometric plus the negative block, and a form that is negative on that block and positive on the rest of the rungs is a far form; so every one-sided completion continues across the wall. Conversely a two-sided completion gives back a one-sided one as soon as the positive part of its far form contains a copy of the dying line, to serve as the partner. That copy is automatic with two rungs, where the complement of a line in four dimensions is three copies of the line (multiplication by the three unit bivectors in the even subalgebra of $\Cl(3,0)$); when twice the number of rungs exceeds the dimension of the wall, where the far form can be exchanged for one with the same stable data; when the physical side has one positive direction; and on definite sides. A fifth case needs no construction: the two-sided count satisfies the same necessary isomorphism as the one-sided count, so where the one-sided count is the least number that isomorphism allows, for instance where it equals the height of the class of the dying line, the two agree. So the counts agree on all walls of dimension at most five and on the stored walls listed in clause (5), each by one of the five cases; the stored powers of $\R P^{n}$, $n \geq 2$, in dimension $nN \geq 2k_{1}$ (eight at the least) on sides that are neither definite nor of one positive direction, are covered by the fifth case only. A difference would need a wall of dimension at least six, between three and half-the-dimension rungs, and a one-sided count above what the isomorphism allows. That the two-sided count is never larger is not a matter of definition: the far end of a two-sided completion has to be the cometric plus a form on the rungs alone, and the rotation described above is what achieves it.

## lay
The series counts the extra pairs of directions needed to repair a wall in two ways: repairing only our side, with the repair meeting the geometry correctly at the wall, or repairing a path that passes right through the wall to the other side. It was not known whether the two counts are the same. This result shows that a repair of our side can always be continued through the wall, which takes an argument, so the second count is never larger, and that the two agree in five situations: when the count is one or two, when it is more than half the dimension of the wall, on sides with a single direction of the dying kind, on sides with directions of one kind only, and whenever the first count is already as small as a shared necessary condition allows. That covers every wall of dimension up to five and the walls with an exact count that the result lists, each by one of the five situations. Whether the two counts can differ on some larger wall is left open.

## one-liner
For a tame wall of dimension $d$: every one-sided $k$-rung completion extends across the wall (by three homotopies of its negative subbundle, not by definition), so the two-sided count is at most the one-sided count; the one-sided count is the least $k$ for which a two-sided completion exists whose far form's positive eigenbundle contains a copy of the dying line; the counts agree when the two-sided count is at most $2$ or more than $d/2$ (the latter given the imported Stiefel connectivity), when $p = 1$, when $q = 0$, and when the one-sided count is the least $k$ allowed by the necessary isomorphism (for instance $\operatorname{ht}(x)$); hence for $d \leq 5$ and, by one of the five cases, on the stored walls listed in clause (5).
