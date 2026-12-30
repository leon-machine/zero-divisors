---
id: synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form
kind: claim
version: 1
title: 'Rung count and the wall form''s negative eigenbundle: two walls on L(4,1) x S^2'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, tameness, hyperbolic-plane, no-go]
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
  - synthesis.lens-space-wall-rung-count-sees-the-integral-twist@7
  - synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two@1
  - synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line@1
  - synthesis.cohomology-of-the-quarter-turn-lens-spaces-from-the-equivariant-cell-structure@1
  - synthesis.imported-euler-class-of-oriented-vector-bundles@1
  - synthesis.imported-stiefel-connectivity-and-grassmannian-classification@1
  - sheaf.imported-real-line-bundles@1
  - sheaf.degeneration-sheaf@7
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_position_vector_on_the_least_module
- kind: check
  ref: check.py::check_two_walls_share_wall_radical_determinant_and_signatures
- kind: check
  ref: check.py::check_wall_a_two_rung_wall_form_has_a_global_negative_frame
- kind: check
  ref: check.py::check_wall_b_three_rung_wall_form_and_its_negative_bundle
- kind: check
  ref: check.py::check_clutching_of_the_eigenbundle_is_one_full_turn
- kind: check
  ref: check.py::check_fourth_cohomology_of_the_product_and_the_obstruction_class
- kind: check
  ref: check.py::check_ranges_and_ranks
lineage:
  motivated_by:
  - synthesis.wall-rung-count-is-height-of-dying-line-class
  - synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line
  - synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two
extraction:
  open_problem: op.wall-class-invariant
  note: >-
    The second exit of the success clause of op.wall-class-invariant asks for a pair of walls with isomorphic
    ring data (the integral cohomology ring with x, a class a with 2a = beta x, the side's signature) and
    different rung counts. The pair here has the same cross-section, the same dying line and the same
    signature, so its ring data are identical and not only isomorphic; the two cometrics differ in the
    negative eigenbundle of the form induced on the wall, which the stored necessity clause carries on both
    sides of its isomorphism and which the list of data in the success clause omits. So the rung count as
    defined is not an invariant of the wall's cross-section, dying line and signature, and no function of the
    ring data computes it; a datum of that eigenbundle has to be added (on this pair its top Stiefel-Whitney
    class, through the Bockstein of w_2(N(Gbar)) x), and it is not shown that the ring data together with the
    eigenbundle determine the count. The two rank-four bundles compared are isomorphic after one trivial line
    is added, so no stable class separates those two bundles; the obstruction itself is determined by x and
    the stable class w_2 of the eigenbundle. It links the two problems of the walls subject: the eigenbundle used on the second wall is
    the stored eigenbundle of the position vector in codimension three. Classical inputs: the Euler class
    (imported Fact, looked up in Milnor and Stasheff, Section 9 and Theorem 12.5), the stored cellular
    background (G) of the lens-space cohomology theorem, and (K), the Kunneth formula for a product with a
    factor of free cohomology (Hatcher, Algebraic Topology, Theorem 3.15; looked up on 30 December 2026 at
    https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf through a machine summary: statement, hypothesis on the
    second factor only, and the definition of the cross product confirmed), used as a stated background
    and not imported as an entity. Argued, not part of the
    theorem (in the run's findings file): the Euler-class mechanism cannot occur on closed walls of dimension
    four, where the fourth integral cohomology group is Z or Z_2 and a product with beta x = 2a vanishes when
    x^2 = 0; and on closed orientable four-dimensional walls the count does not depend on the eigenbundle at
    all, given the classification of bundles of rank three over four-complexes by Dold and Whitney (from
    memory, not imported). Ledger: transport-convenient in what it prices (a completion in rungs);
    the bundle theory is transport-absent.
---

## formal
Given the Euler class of oriented bundles (Fact \claimref{synthesis.imported-euler-class-of-oriented-vector-bundles}, imported), the cellular background (G) of \claimref{synthesis.cohomology-of-the-quarter-turn-lens-spaces-from-the-equivariant-cell-structure}, and (K), the K\"unneth formula in the form of \cite[Theorem 3.15]{Hatcher2002}, classical, looked up, stated here and not in the store: for cell complexes $X$, $Y$ with $H^{j}(Y; \Z)$ finitely generated and free for every $j$, the map $a \otimes b \mapsto a \times b := \mathrm{pr}_{1}^{*}a \cup \mathrm{pr}_{2}^{*}b$ is an isomorphism of rings $H^{*}(X; \Z) \otimes H^{*}(Y; \Z) \to H^{*}(X \times Y; \Z)$.

\emph{Setting.} Tame walls, $k$-rung completions, the rung count $k(\Sig)$ and maximal negative subbundles $N(\cdot)$ are those of \claimref{synthesis.wall-rung-count-is-height-of-dying-line-class}; $\overline G$ is the form induced on $T^{*}M|_{\Sig}/\shL$. Let $\Lambda = L(4,1)$ be the unit rotors of $\Cl(3,0)$ modulo left multiplication by $B = e_{2}e_{3}$, with its invariant coframe $\sigma_{1}, \sigma_{2}, \sigma_{3}$ and the adjoint frame $O(R)_{ab} = \langle e_{a}\,R e_{b}\widetilde R \rangle_{0}$ of \claimref{synthesis.lens-space-wall-rung-count-sees-the-integral-twist}, whose first row is unchanged and whose second and third rows change sign under $R \mapsto BR$. Let $\Sig = \Lambda \times S^{2}$, $S^{2}$ the unit sphere of $\R^{3}$, and $M = \Sig \times \R$ with coordinate $t$ on the last factor. With $X = e^{t}z$ identifying $S^{2} \times \R$ with $\R^{3} \setminus \{0\}$ and $\xi_{i} = dX_{i}$, the six covector fields $\sigma_{a}, \xi_{i}$ are a global coframe of $M$; declare it orthonormal. Put $\vartheta_{a} = \sum_{b}O_{ab}\sigma_{b}$, so that $\vartheta_{1}$ is a global covector field and $\theta := \vartheta_{2}$, $\vartheta_{3}$ are defined up to a common sign; $\shL := \R\theta$ is the pull-back of the flat line of $\Lambda$ with holonomy $-1$, $x = w_{1}(\shL) \neq 0 = x^{2}$. Let $S = \Cl(3,0)\,\tfrac12(1 + e_{3})$ with the product $\langle \widetilde\psi\varphi \rangle_{0}$ and $\nu = \{(z, \psi) : z\psi = \psi\}$ the positive eigenbundle of the position vector over $S^{2}$, of rank two, as in \claimref{synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two}; identify $\operatorname{span}(\vartheta_{1}, \xi_{1}, \xi_{2}, \xi_{3})$ with $S$ by sending this orthonormal frame to $\sqrt2\,(p, e_{1}p, e_{2}p, e_{1}e_{2}p)$, $p = \tfrac12(1 + e_{3})$. Define two cometrics on $M$, each an orthogonal sum for the declared metric:
\[
G^{A}_{t}:\ +1 \text{ on } \vartheta_{1}, \vartheta_{3}, \xi_{3};\quad -1 \text{ on } \xi_{1}, \xi_{2};\quad t \text{ on } \theta; \qquad
G^{B}_{t}:\ -\langle \widetilde\psi\, z\, \varphi \rangle_{0} \text{ on } \operatorname{span}(\vartheta_{1}, \xi_{1}, \xi_{2}, \xi_{3}) \cong S;\quad +1 \text{ on } \vartheta_{3};\quad t \text{ on } \theta .
\]
\begin{enumerate}
\item \emph{(Two walls with the same data; proved.)} $(M, G^{A})$ and $(M, G^{B})$ are tame corank-one degenerations (\claimref{sheaf.tameness}, counted in $t$ in the coframe above: both determinants equal $t$) with the same wall $\Sig = \{t = 0\}$, the same radical line $\shL$, the same physical side $t > 0$ of signature $(4,2)$ and far side of signature $(3,3)$. They differ in the negative eigenbundle of the induced form: $N(\overline G^{A}) = \operatorname{span}(\xi_{1}, \xi_{2})$ is trivial, and $N(\overline G^{B}) \cong \nu$, pulled back from $S^{2}$.
\item \emph{(Two rungs see the Euler class of the wall form; proved given the imported Fact.)} For any tame wall in the setting of the cited rung-count theorem whose bundle $N(\overline G)$ is orientable: if a two-rung completion exists, then
\[
e\bigl(N(\overline G)\bigr) \cup e(\shL \oplus \shL) = 0 \quad\text{in } H^{q+2}(\Sig; \Z),
\]
with $\shL \oplus \shL = \shL \otimes \R^{2}$ oriented by $\R^{2}$. The same holds if a two-sided completion with two rungs in the sense of clause (3) of \claimref{synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line} exists. For $q = 0$ it is the stored condition that $\shL \oplus \shL$ have a nowhere-zero section. For $N(\overline G)$ orientable this class is, up to sign, the integral Bockstein of $w_{q}(N(\overline G)) \cup x$, since $e(\shL \oplus \shL) = \beta x$ and $w_{q}$ is the reduction of $e$; so it depends on $N(\overline G)$ only through $w_{q}$. (This reading rests on two classical identities cited from memory and not derived here, $e(\shL \oplus \shL) = \beta x$ and $c \cup \beta x = \pm\beta(\rho(c) \cup x)$ for an integral class $c$ with reduction $\rho(c)$; on the walls below it is computed: $\beta x = 2y$ is stored, and the Bockstein of $\rho(h) \cup x$ is $2\,(y \times h)$ in the cell model.)
\item \emph{(Wall A; proved given the imported connectivity of Stiefel manifolds.)} $k(\Sig) = 2$ for $(M, G^{A})$.
\item \emph{(Wall B; proved given the imported Facts, (G) and (K).)} $k(\Sig) = 3$ for $(M, G^{B})$: a three-rung completion exists, and there is no two-rung completion, one-sided or two-sided, because $e(\nu) \cup e(\shL \oplus \shL) = \pm 2\,(y \times h)$ is the element of order two of $H^{4}(\Sig; \Z) \cong \Z_{4}$, with $y$ the generator of $H^{2}(\Lambda; \Z) = \Z_{4}$ and $h$ that of $H^{2}(S^{2}; \Z)$.
\item \emph{(Consequence.)} The two walls have the same cross-section, dying line and signature, hence the same integral cohomology ring, the same $x$, the same classes $a$ with $2a = \beta x$ and the same side, and rung counts $2$ and $3$. So $k(\Sig)$ is not a function of the cross-section, the dying line and the signature of the physical side, and in particular not of that ring data; it depends on $N(\overline G)$. The two bundles that two rungs compare there, $\nu \oplus \shL \oplus \shL$ and $\nu \oplus \underline\R^{2}$, become isomorphic when one trivial line is added, so no stable class separates them; the obstruction is nevertheless determined by $x$ and the stable class $w_{2}(N(\overline G))$, which is $h$ modulo $2$ on wall B and $0$ on wall A. So a datum of $N(\overline G)$, absent from the ring data, has to be recorded; whether the ring data together with $N(\overline G)$ determine $k$ is not shown.
\end{enumerate}
Not shown: that the ring data together with $N(\overline G)$ determine $k$ (clause (2) is a necessary condition only); a pair of walls with different cross-sections and isomorphic ring data; any pair on a wall of dimension four; the count on other sides of these walls. In the pair the physical side has four positive and two negative directions. On a side with one positive direction, the types $(1, d)$ of the stored physical examples, $q + 2$ exceeds the dimension of the wall and the class of clause (2) lies in a group that is zero; on definite sides $N(\overline G) = 0$. The eigenbundle of the position vector in codimension five (\claimref{synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace}, quoted for the link and not a premise) gives candidate walls of the same kind on $L(4,1) \times S^{4}$; they are not decided.

## technical
The stored necessity clause for a completion with $k$ rungs is an isomorphism of bundles over the wall in which the negative eigenbundle of the form induced on the wall appears on both sides. Stable invariants cancel it, and the stored exact counts are either on definite sides, where that bundle is zero, or in a range where a stable isomorphism is enough. Between the two there is room for the bundle itself to matter, and this result shows that it does. On the product of the lens space $L(4,1)$ with a two-sphere, take one dying line, the twisted line of the lens space, and one signature, four positive and two negative directions, and two cometrics. In the first the two negative directions are constant. In the second they are the eigenplanes of the position vector of three-space acting on the least module of its Clifford algebra, the bundle over the sphere whose clutching function is one full turn. With two rungs the completion needs the negative directions plus two copies of the dying line to be the negative directions plus a trivial plane. On the first wall this holds, by the stored adjoint frame of the half-turn rotor, and the stored construction gives a two-rung completion. On the second wall it fails: the bundle on the left has no section without zeros, because its Euler class is the product of the Euler class of the eigenplanes, a generator, with that of the doubled dying line, twice a generator of a group of order four. Three rungs do complete the second wall, one of the three negative rung directions being constant. So the count is two on one wall and three on the other, with every datum of the cross-section, the dying line and the signature equal. The product of the two Euler classes is the class that decides on this pair (in general it is a necessary condition only); it vanishes when the wall form's negative directions have a nowhere-zero section, its reduction modulo two vanishes whenever $x^{2} = 0$, and it is determined by the dying line's class and the top Stiefel-Whitney class of the negative directions, although the two bundles of rank four that it tells apart are stably isomorphic. Whether the ring data together with the negative eigenbundle determine the count is not shown.

## lay
Earlier results counted how many extra pairs of directions are needed to repair a wall where the geometry changes signature, and asked whether that number can be read off from the shape of the wall, the twist of the direction that dies there, and the numbers of space-like and time-like directions on our side. This result shows that it cannot. It builds two walls of the same shape, with the same dying direction and the same numbers of directions of each kind, that need two and three extra pairs. The difference is in how the directions of the two kinds are arranged along the wall: laid out the same way everywhere on the first wall, and wound once around a sphere on the second. That winding and the twist of the dying direction combine into an obstruction that the list of data asked about does not record. So the price of a repair depends on the geometry at the wall and not only on the wall's shape. The winding used is the same one that an earlier result found around the zero of the position vector in three dimensions.

## one-liner
On $L(4,1) \times S^{2}$ two tame walls with the same dying line and signature $(4,2)$ have rung counts $2$ and $3$: they differ in the negative eigenbundle of the induced form, trivial against the eigenbundle of the position vector on the least module of $\Cl(3,0)$, and with two rungs a completion needs $e(N(\overline G)) \cup e(\shL \oplus \shL) = 0$, which fails on the second (proved given the imported Euler class, the imported Stiefel connectivity, the stated cellular background and the K\"unneth formula); so the rung count is not a function of cross-section, dying line and signature; that those data together with $N(\overline G)$ determine it is not shown.
