---
id: synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line
kind: claim
version: 1
title: 'Rung count on sides with few positive directions: four on the L^5(4) and L^7(4) walls'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, tameness, hyperbolic-plane]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-promising
review: draft
about:
- sheaf.tameness
derivations:
- name: main
  uses:
  - synthesis.wall-rung-count-is-height-of-dying-line-class@3
  - synthesis.lens-space-wall-rung-count-sees-the-integral-twist@7
  - synthesis.imported-stiefel-connectivity-and-grassmannian-classification@1
  - synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side@2
  - synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_rotor_is_the_quarter_turn_and_the_twisted_action_has_order_four
- kind: check
  ref: check.py::check_clifford_multiplication_intertwines_the_twisted_actions
- kind: check
  ref: check.py::check_real_characters_of_the_twisted_spinor_halves
- kind: check
  ref: check.py::check_four_copies_of_the_dying_line_cancel_and_the_line_sits_in_a_trivial_bundle
- kind: check
  ref: check.py::check_wall_form_of_the_stable_criterion_and_the_ranges
lineage:
  motivated_by:
  - synthesis.lens-space-wall-rung-count-sees-the-integral-twist
  - synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side
  - synthesis.definite-side-rung-count-on-every-quarter-turn-lens-wall-is-the-level
extraction:
  open_problem: op.wall-class-invariant
  note: >-
    Attack item 5 of op.wall-class-invariant (the indefinite windows 4 <= k <= 5 on the L^5(4) walls and
    4 <= k <= 6 on the L^7(4) walls) and, in part, the question of the datum on indefinite sides. Two steps.
    First, the construction that the stored L(4,1) result uses on its indefinite side is general: when the number
    k of rungs is at least the number p of positive directions of the physical side, the positive subbundles of
    the wall form and of the standard form are compared in the stable range, and the existence of a k-rung
    completion becomes a question about stable isomorphism (is there a bundle B of rank k - 1 with the dying
    line plus B stably trivial), where the definite side asks for an isomorphism on the nose (the level).
    Second, on the lens walls four copies of the dying line are stably trivial in dimensions five and seven, by
    an explicit isomorphism: left multiplication by the position vector between the even and odd halves of a
    left ideal of Cl(2N, 0), equivariant for the quarter turn acting by its rotor on the left and a phase in the
    first plane on the right; two choices of the phase give two isomorphisms of flat bundles whose difference is
    4 (L - 1). The multiplicities are exact traces, computed over all basis blades in the check. No K-theory
    ring, spin class or cohomology operation is used for the upper bound; the classical input is the imported
    connectivity of Stiefel manifolds, applied cell by cell to a bundle of monomorphisms (the stored Fact is
    stated for maps and for subbundles of a trivial bundle; the cell-by-cell step is spelled out in the proof
    and is the one place where the stored Fact is extended). The lower bound four is the stored three-rung
    theorem, in dimension five conditional on the spin class as stored. Not decided: the sides with five or
    more positive directions (on the L^5(4) walls the type (5,1), window 4 to 5; on the L^7(4) walls p = 5,
    window 4 to 5, and p = 6, 7, window 4 to 6), where the comparison is unstable; walls outside this family.
    Not claimed as new mathematics outside the series: that four times the real line bundle of a lens space
    modulo four is stably trivial in these dimensions is in all likelihood classical (the real K-theory of lens
    spaces; from memory, not looked up); the derivation here is the series' own and is in the algebra. Cross-reference: for N = 3 the rotor of the quarter turn has
    fourth power -1, the order-eight structure recorded on L^5(4) by
    synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen; the right phase
    turns it into an action of order four. Ledger:
    transport-convenient (it prices a completion in rungs); the bundle theory is transport-absent.
---

## formal
Let $(M, G)$ be a tame corank-one degeneration (\claimref{sheaf.tameness}) with compact wall $\Sig$, physical side $\Mp$ of signature $(p,q)$, $p \geq 1$, dying line $\shL$, and $k$-rung completions and $k(\Sig)$ as in \claimref{synthesis.wall-rung-count-is-height-of-dying-line-class}. Two bundles are \emph{stably isomorphic} if they become isomorphic after adding trivial bundles, of ranks that make the total ranks equal. Let the \emph{stable codimension} $s(\shL)$ be the least $k \geq 1$ for which there is a vector bundle $B$ of rank $k - 1$ over $\Sig$ with $\shL \oplus B$ stably trivial.
\begin{enumerate}
\item \emph{(The stable criterion; proved, given the imported connectivity of Stiefel manifolds.)} On every side $k(\Sig) \geq s(\shL)$. If $k \geq \max(p, s(\shL))$ and $2k > \dim\Sig$, a $k$-rung completion exists. Hence
\[
s(\shL) \leq k(\Sig) \leq \max\bigl(s(\shL),\ p,\ \lfloor \dim\Sig/2 \rfloor + 1\bigr),
\]
and $k(\Sig) = s(\shL)$ whenever $p \leq s(\shL)$ and $\dim\Sig < 2s(\shL)$. On a definite side the count is instead $e(\shL) \geq s(\shL)$, the least $k$ with $\shL \oplus B$ trivial for some $B$ of rank $k - 1$ (stored).
\item \emph{(Twisted Clifford multiplication; proved, the multiplicities by exact traces.)} In $\Cl(2N, 0)$ let $B_{j} = e_{2j-1}e_{2j}$, $J(v) = v \cdot (B_{1} + \dots + B_{N})$ the quarter turn, $R = \prod_{j} 2^{-1/2}(1 - B_{j})$ its rotor ($J(v) = R v \widetilde R$), $f = \prod_{j \geq 2} \tfrac12 (1 + B_{1}B_{j})$, an even idempotent commuting with $B_{1}$, and $S^{\pm} = \Cl^{\pm}(2N,0)\, f$ the even and odd halves of the left ideal of $f$, each of real dimension $2^{N}$. For $c \in \{0,1,2,3\}$ let $W_{c} = \bigl(2^{-1/2}(1 - B_{1})\bigr)^{N \bmod 2} B_{1}^{c}$ and $\rho_{c}(X) = R X W_{c}$. Then $\rho_{c}$ has order dividing four and preserves $S^{+}$ and $S^{-}$, and for every unit vector $v$ left multiplication $X \mapsto vX$ is an invertible map $S^{+} \to S^{-}$ with $J(v)\,\rho_{c}(X) = \rho_{c}(vX)$. So over $\Sig_{n} = S^{2N-1}/\langle J \rangle$, $N = n + 1$, the flat bundles of $(S^{+}, \rho_{c})$ and $(S^{-}, \rho_{c})$ are isomorphic. With $\mathbf 1$, $\varepsilon$, $\eta$ the trivial line, the sign line ($J \mapsto -1$, whose flat bundle is $\shL$) and the quarter-turn plane of the cyclic group of order four:
\[
N = 3:\quad (S^{+}, S^{-}) = (6\cdot\mathbf 1 + 2\varepsilon,\ 4\eta)\ \text{for } c = 0,\qquad (2\cdot\mathbf 1 + 6\varepsilon,\ 4\eta)\ \text{for } c = 2;
\]
\[
N = 4:\quad (S^{+}, S^{-}) = (8\eta,\ 12\cdot\mathbf 1 + 4\varepsilon)\ \text{for } c = 0,\qquad (8\cdot\mathbf 1 + 8\varepsilon,\ 8\eta)\ \text{for } c = 1.
\]
(At $N = 2$, $c = 1$: $(2\eta,\ 2\cdot\mathbf 1 + 2\varepsilon)$, and $c = 0$: $(4\cdot\mathbf 1,\ 2\eta)$, which together give the stored relation $\underline\R \oplus \shL \oplus \shL \cong \underline\R^{3}$ on $L(4,1)$ after one trivial summand.) For $N = 3$ the rotor alone has $R^{4} = -1$: this is the order-eight structure that \claimref{synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen} records on $L^{5}(4)$, which is not spin; the right phase $W_{c}$, an eighth root, is what makes the action one of order four and the four flat bundles well defined (quoted for comparison, not a premise).
\item \emph{(Four copies of the dying line; proved.)} Hence $\underline\R^{6} \oplus 2\shL \cong \underline\R^{2} \oplus 6\shL$ over $L^{5}(4)$ and $\underline\R^{12} \oplus 4\shL \cong \underline\R^{8} \oplus 8\shL$ over $L^{7}(4)$, and over both $4\shL$ is stably trivial: $4\shL \oplus \underline\R^{j} \cong \underline\R^{4+j}$ for $j$ large, and then for every $j \geq 4$. So $s(\shL) \leq 4$ on both, with $B = 3\shL$.
\item \emph{(The lens walls; proved, the lower bound as stored.)} Let $\Sig = L^{5}(4)$ or $L^{7}(4)$ with $\shL$ the flat line on which $J$ acts by $-1$. For every tame wall with this cross-section and dying line whose physical side has $p \leq 4$ positive directions, a four-rung completion exists; with the stored lower bound (\claimref{synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side}: $k(\Sig) \geq 4$ on every side, for $L^{5}(4)$ given the spin class, hypothesis (L2) of \claimref{synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial}, for $L^{7}(4)$ given the stored K-ring)
\[
k(\Sig) = 4 \quad\text{for } p \leq 4:\ \text{the types } (1,5), (2,4), (3,3), (4,2) \text{ on } L^{5}(4) \text{ and } (1,7), (2,6), (3,5), (4,4) \text{ on } L^{7}(4),
\]
the types $(1, 2n+1)$ for which the store exhibits such walls included; here the wall is in the stored orientation (the dying eigenvalue positive on the physical side), the cross-section is exactly $L^{5}(4)$ or $L^{7}(4)$ with the quarter turn in every plane, and the lower bound is on the background (G+) of the cited three-rung result (cellular cohomology with local coefficients and the obstruction to a section of a circle bundle). Also $s(\shL) = 4$ on both, directly: a bundle $B$ of rank at most two with $\shL \oplus B$ stably trivial has $w_{1}(B) = x$; in rank two $H^{2}(\Sig; \Z^{x}) = 0$ gives it a nowhere-zero section, so $B \cong \underline\R \oplus \shL$ and $\shL \oplus \shL$ would be stably trivial, against (L2) on $L^{5}(4)$ and against the stored K-ring on $L^{7}(4)$; in rank one $B \cong \shL$ with the same conclusion, and rank zero needs $x = 0$. On $L^{7}(4)$ with $p = 5$, five rungs suffice, $4 \leq k \leq 5$. Against the definite sides: $5$ on $L^{5}(4)$ (stored) and $6$ on $L^{7}(4)$ (stored, given the imported theorem of Stolz, in the residue flagged there).
\end{enumerate}
Not decided here: the sides with $p \geq 5$ that are not definite ($(5,1)$ on $L^{5}(4)$, window $4 \leq k \leq 5$; $p = 5$ on $L^{7}(4)$, window $4 \leq k \leq 5$; $p = 6, 7$ on $L^{7}(4)$, window $4 \leq k \leq 6$), where the comparison of negative subbundles is outside the stable range. Classical input: clause (i) of Fact \claimref{synthesis.imported-stiefel-connectivity-and-grassmannian-classification}, applied over the cells of $\Sig$ to the bundle of injective maps from one bundle to another, whose fibre is homotopy equivalent to a Stiefel manifold; this cell-by-cell use is elementary and is written out in the proof.

## technical
A completion with $k$ rungs must turn the wall form, in which the dying line is null, into the standard form with $k$ hyperbolic planes. At the wall the dying line pairs with a copy of itself inside the rungs; the rest of the rungs splits into a negative part $B$ of rank $k - 1$ and a positive part of rank $k$. If the positive part is trivial, the positive subbundle of the wall form is already that of the standard form, and when the physical side has at most $k$ positive directions two isomorphic positive subbundles are homotopic, so the wall form joins the standard one. What is left is the splitting of the rungs, and for $2k$ above the dimension of the wall that needs only that the dying line plus $B$ be stably trivial. The definite side is the opposite extreme: there the isomorphism has to hold without added trivial summands, which is the level problem. On the quarter-turn lens walls of dimension five and seven, three further copies of the dying line serve as $B$: four copies of the dying line are stably trivial. The isomorphism is explicit. Multiplying an element of a left ideal of the Clifford algebra of the ambient space by the position vector exchanges its even and odd halves, and it commutes with the quarter turn when the turn acts by its rotor on the left and by a phase on the right. Each half is then a sum of trivial lines, sign lines and quarter-turn planes; for two choices of the phase the multiplicities differ by exactly four sign lines against four trivial lines. So four rungs complete these walls on every side with at most four positive directions, the physical type with one positive direction included, and, with the stored lower bound (given the spin class on $L^{5}(4)$), four is the count, while the definite sides need five, and six given the imported theorem of Stolz.

## lay
The series counts how many extra pairs of directions are needed to complete the geometry across a wall. Earlier results found that for a family of walls built from a quarter turn the answer is at least four, and that on a side with no time direction it is five, and six given a theorem of 1989 taken from the literature, but left open what happens on a side with time and space directions mixed. This result settles the two smallest open cases when the side has at most four directions of the dying kind: four pairs are enough, so, granting a classical input on L^5(4) that the series takes from the literature, the answer is exactly four. The reason is that with enough directions of the opposite kind available, a twist that blocks the completion when counted exactly can be undone by borrowing room, and for these walls four copies of the twist cancel. The cancellation is written down explicitly with the algebra's own multiplication.

## one-liner
For a tame wall: when the number $k$ of rungs is at least the number $p$ of positive directions of the physical side and $2k > \dim\Sig$, a $k$-rung completion exists iff the dying line plus some bundle of rank $k - 1$ is stably trivial (proved, given the imported Stiefel connectivity); on $L^{5}(4)$ and $L^{7}(4)$ four copies of the dying line are stably trivial, by twisted Clifford multiplication between the halves of a left ideal of $\Cl(2N,0)$ (proved, exact traces), so $k(\Sig) = 4$ on every side with $p \leq 4$ (lower bound as stored: on $L^{5}(4)$ given the spin class, hypothesis (L2); on $L^{7}(4)$ given the stored K-ring), against $5$, and $6$ given the imported theorem of Stolz, on the definite sides.
