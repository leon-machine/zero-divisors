---
id: synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs
kind: claim
version: 1
title: 'Products of wall data: rung counts subadditive on definite sides, bounded on powers'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, tameness, hyperbolic-plane]
proposed_by:
  kind: ai
  session: 2026-12-21-price
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: run 2026-12-21-price
review: draft
about:
- sheaf.tameness
derivations:
- name: main
  uses:
  - synthesis.wall-rung-count-is-height-of-dying-line-class@3
  - synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial@3
  - synthesis.imported-whitney-product-formula-and-projective-space@2
  - synthesis.lens-space-wall-rung-count-sees-the-integral-twist@7
  - synthesis.definite-side-rung-count-on-the-quarter-turn-lens-wall-of-dimension-five@2
  - synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line@1
  - sheaf.imported-real-line-bundles@1
  - synthesis.imported-mod-two-kunneth-formula@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_paravector_norm_and_ideal_dimensions
- kind: check
  ref: check.py::check_product_of_paravectors_is_multi_odd_and_never_zero
- kind: check
  ref: check.py::check_cauchy_product_and_the_two_bounds
- kind: check
  ref: check.py::check_height_of_a_sum_of_classes
- kind: check
  ref: check.py::check_quarter_turn_square_map_on_two_lens_factors
- kind: check
  ref: check.py::check_rung_tables
lineage:
  motivated_by:
  - synthesis.wall-rung-count-is-height-of-dying-line-class
  - synthesis.definite-side-rung-count-on-every-quarter-turn-lens-wall-is-the-level
extraction:
  open_problem: op.wall-class-invariant
  note: >-
    Asked whether the rung count behaves like a price in the sense of the asymptotic spectrum of tensors
    (prior art for the question only: the machine-written preprint "Euclidean geometry in the asymptotic
    spectrum of tensors", edition of 24 November 2026, not peer reviewed; nothing from it is used). The store
    has no product of tame walls: the product of two degenerations has corank two on the product of the walls.
    The smallest notion that serves is the product of wall data, (Sigma1 x Sigma2, the external tensor product of L1 and L2), and the
    result is stated for every tame wall with such data, without asserting that one exists on a given side.
    What it settles: (a) on definite sides the count is subadditive, never superadditive, and at least the
    larger factor; (b) it is monotone under pull-back of the dying line along a map of bases where it is read
    through e(L) or ht(x); (c) on tensor powers it is bounded by the dimension of a left ideal of Cl(0, e - 1),
    whatever the number of factors, so the regularised count lim k/N is zero on every wall and side and adds
    nothing; the unnormalised limit exists on definite sides and on projective walls RP^n, n <= 8, it is the
    next power of two at or above n + 1, on every side, given the mod-2 Kunneth formula (imported as a
    Fact, synthesis.imported-mod-two-kunneth-formula, cited from memory, primary text not read). Classical in all likelihood as statements about nonsingular
    bilinear and axial maps (Hopf, Stiefel, Hurwitz and Radon; from memory, not looked up); not claimed as new
    mathematics outside the series. Not settled: subadditivity on sides that are not definite when a factor
    has k < e; the stable count on lens walls (L(4,1): 3 or 4). Ledger: transport-convenient (it prices a
    completion in rungs); the bundle theory and the Clifford modules are transport-absent.
---

## formal
Let a \emph{wall datum} be a compact manifold $\Sig$ with a real line bundle $\shL$, $x := w_{1}(\shL)$, and let $\operatorname{ht}(x)$, $e(\shL)$ and, for a tame corank-one degeneration (\claimref{sheaf.tameness}) with wall $\Sig$ and dying line $\shL$, the rung count $k(\Sig)$ be as in \claimref{synthesis.wall-rung-count-is-height-of-dying-line-class}. The \emph{product} of $(\Sig_{1}, \shL_{1})$ and $(\Sig_{2}, \shL_{2})$ is $(\Sig_{1} \times \Sig_{2}, \shL_{1} \otimes \shL_{2})$, where here and below $\shL_{1} \otimes \shL_{2}$ is the external tensor product $\mathrm{pr}_{1}^{*}\shL_{1} \otimes \mathrm{pr}_{2}^{*}\shL_{2}$ over the product, and $(\Sig^{N}, \shL^{\otimes N})$ is the $N$-fold product. In $\Cl(0, m)$, $f_{i}^{2} = -1$, a \emph{paravector} is $a(u) = u_{0} + u_{1}f_{1} + \dots + u_{m}f_{m}$, $u \in \R^{m+1}$, and $\overline{a}$ is the Clifford conjugate. Let $d(e)$ be the dimension of the left ideal $\Cl(0, e-1)\,\phi_{e}$, where $\phi_{e}$ is the product of the factors $\tfrac12(1 + T)$ over the commuting blades $T$ of square $+1$: none for $e = 2, 3$; $f_{1}f_{2}f_{3}$ for $e = 4, 5$; $f_{1}f_{2}f_{3}, f_{1}f_{4}f_{5}$ for $e = 6$; $f_{1}f_{2}f_{3}, f_{1}f_{4}f_{5}, f_{2}f_{4}f_{6}$ for $e = 7$; $f_{1}f_{2}f_{3}, f_{1}f_{4}f_{5}, f_{1}f_{6}f_{7}, f_{2}f_{4}f_{6}$ for $e = 8, 9$; $f_{1}f_{2}f_{3}, f_{1}f_{4}f_{5}, f_{1}f_{6}f_{7}, f_{1}f_{8}f_{9}$ for $e = 10$; and $\phi_{e} = 1$ for larger $e$.
\begin{enumerate}
\item \emph{(Paravector product; proved.)} $\overline{a(u)}\,a(u) = Q(u)$, the Euclidean square. Hence $\Phi(u^{1}, \dots, u^{N}) = a(u^{1}) \cdots a(u^{N})\,\phi_{e}$ is linear and odd in each $u^{t} \in \R^{e}$ and never zero when every $u^{t} \neq 0$, so for any wall data with $e(\shL_{t}) \leq e$, $e(\shL_{1} \otimes \dots \otimes \shL_{N}) \leq d(e)$ for every $N$. For $e = 2, \dots, 10$: $d(e) = 2, 4, 4, 8, 8, 8, 8, 16, 32$ (computed), for $e \leq 9$ the least power of two at least $e$; always $d(e) \leq 2^{e-1}$.
\item \emph{(Two factors; proved.)} $\max(e_{1}, e_{2}) \leq e(\shL_{1} \otimes \shL_{2}) \leq \min\bigl(e_{1} + e_{2} - 1,\ d(\max(e_{1}, e_{2}))\bigr) < e_{1} + e_{2}$, $e_{t} = e(\shL_{t})$; the same lower bound holds for $\operatorname{ht}$ and, for the stable codimension $s$ of \claimref{synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line}, $s(\shL_{1} \otimes \shL_{2}) \geq \max(s_{1}, s_{2})$. More generally $e$, $s$ and $\operatorname{ht}$ do not increase under pull-back of the dying line along any map of bases. Hence, for tame walls with definite physical sides ($q = 0$), where $k = e$ (\claimref{synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial}): $\max(k_{1}, k_{2}) \leq k(\Sig_{1} \times \Sig_{2}) \leq k_{1} + k_{2} - 1$, strictly subadditive and never superadditive; on every side $k(\Sig_{1} \times \Sig_{2}) \leq e(\shL_{1} \otimes \shL_{2})$.
\item \emph{(Tensor powers; proved.)} For every $N$ and every side, $k(\Sig^{N}) \leq e(\shL^{\otimes N}) \leq d(e(\shL))$, so $\lim_{N} k(\Sig^{N})/N = 0$ for every wall datum. On definite sides $k(\Sig^{N}) = e(\shL^{\otimes N})$ is nondecreasing in $N$ and bounded, hence constant from some $N$ on; call that value $k_{\infty}$, with $e(\shL) \leq k_{\infty} \leq d(e(\shL))$.
\item \emph{(Projective walls; proved, given the imported Fact \claimref{synthesis.imported-mod-two-kunneth-formula}.)} The Fact is the mod-2 Künneth formula: the mod-2 cohomology ring of a product of finite cell complexes is the tensor product of the rings (cited from memory, primary text not read). Given it, if $h = \operatorname{ht}(x) \geq 2$ and $c = \lceil \log_{2} h \rceil$, then $\operatorname{ht}(x_{1} + \dots + x_{N}) = 2^{c}$ on $\Sig^{N}$ for every $N \geq 2$ (and $= h$ at $N = 1$). For $\Sig = \R P^{n}$ with tautological dying line, $1 \leq n \leq 8$, and $N \geq 2$: $k(\Sig^{N}) = 2^{\lceil \log_{2}(n+1) \rceil}$ on every side, that is $2, 4, 4, 8, 8, 8, 8, 16$ for $n = 1, \dots, 8$, against $k(\R P^{n}) = n + 1$; for $n = 9$, $16 \leq k(\Sig^{N}) \leq 32$.
\item \emph{(Lens walls; proved, the lower end $5$ on $L^{5}(4)$ given the Fact (S) and the backgrounds (G), (P) of the cited theorem.)} On $L(4,1) = S^{3}/\langle J \rangle$, $J(z) = f_{1}z$ on $\Cl(0,2) \cong \R^{4}$, with $\shL$ the sign line, $z \mapsto \overline{z}\,f_{2}\,z$ is odd under $J$ with three components, and $a(\overline{z}_{1} f_{2} z_{1})\,a(\overline{z}_{2} f_{2} z_{2})$ embeds $\shL \otimes \shL$ in the trivial bundle of rank four. On definite sides: $3 \leq k \leq 4$ on the walls with cross-section $L(4,1)^{N}$, every $N \geq 1$ ($3$ at $N = 1$, stored); $5 \leq k \leq 8$ on those with cross-section $L^{5}(4)^{N}$.
\end{enumerate}
Clauses (1) to (4) are classical bundle theory (Hopf's nonsingular bilinear maps, the Hurwitz-Radon bound, the Hopf-Stiefel condition; cited from memory) written in the algebra; they are transport-absent as mathematics and transport-convenient only as statements about rung counts.
Not decided here: subadditivity of $k$ on sides that are not definite when a factor has $k_{t} < e_{t}$ (for $L(4,1)$ on an indefinite side, $k = 2$, against $L^{7}(4)$ with $p \leq 4$, $k = 4$, the product is bounded only by $8 > 6$); the value of $k_{\infty}$ on the lens walls; and whether a tame wall with given product data exists on a given side.

## technical
The rung count of a tame wall is controlled by its dying line: at least the mod-2 height of $w_{1}$ on every side, at most the least rank $e$ of a trivial bundle containing the line, and exactly $e$ on a definite side. The store has no product of walls (the product of two degenerations has corank two where the walls cross), so the result uses the product of wall data: the product of the cross-sections with the tensor product of the dying lines. Lines in trivial bundles multiply through any bilinear map that never vanishes on nonzero pairs. Two such maps give the bounds: the coefficient product of polynomials, $\R^{e_{1}} \times \R^{e_{2}} \to \R^{e_{1}+e_{2}-1}$, and Clifford multiplication of paravectors of $\Cl(0, e-1)$ on a left ideal, whose norm is multiplicative, $\overline{a}a = Q(u)$, so the product of any number of paravectors acting on the ideal never vanishes. So on definite sides the count of a product is at least the larger factor and at most the sum minus one, and on tensor powers it is bounded by the ideal's dimension, $2, 4, 4, 8, 8, 8, 8, 16$ for $e = 2, \dots, 9$, however many factors. The normalised count $k/N$ therefore tends to zero on every wall: as a regularisation it carries nothing. The unnormalised count stabilises on definite sides. On products of projective walls the mod-2 height of a sum of classes, a binomial-parity computation given the mod-2 Künneth formula (an imported Fact), meets the Clifford bound for $n \leq 8$ already at $N = 2$, so the stable count is the next power of two, on every side. On the quarter-turn lens wall of dimension three the stable count on definite sides is three or four. The constructions are classical (Hopf, Hurwitz-Radon, cited from memory); the normalised count $k/N$ tends to zero on every wall, so it is not a price in the sense of the asymptotic spectrum of tensors, and nothing here rests on that preprint.

## lay
The series measures how hard it is to repair a wall, where the geometry changes signature, by the number of extra pairs of directions (rungs) the repair needs. A natural question is how this number behaves when two walls are combined. The store has no way to combine walls, so this result works with the simplest candidate data: the two cross-sections side by side with their twisting lines multiplied, and says what any wall with those data would need, without claiming that one exists. When the physical side has no negative directions, such a wall needs at least as many rungs as the harder of the two and at most their sum minus one; on other sides this is not decided. Repeating the same data many times never needs more than a fixed number of rungs, the size of a module of a Clifford algebra, so the cost per copy goes to zero: as a price the count carries nothing. For repeated projective walls of dimension at most eight the count is the next power of two, given a standard formula of topology, imported from the literature and quoted from memory. All of this is classical mathematics of line bundles rewritten in the series' language, not a consequence of the transport principle.

## one-liner
For the product of wall data (product cross-section, tensor product of dying lines): on definite sides the rung count is at least the larger factor's and at most the sum minus one; on $N$-fold tensor powers it is at most the dimension $d(e)$ of a left ideal of $\Cl(0, e-1)$ for every $N$, by multiplying paravectors ($\overline{a}a = Q(u)$), so $k/N \to 0$; given the mod-2 Künneth formula, on powers of $\R P^{n}$, $n \leq 8$, it stabilises at the next power of two at least $n + 1$ on every side (proved, given that formula as an imported Fact); classical bundle theory in the series' vocabulary, transport-absent as mathematics.
