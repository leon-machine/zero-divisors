---
id: synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class
kind: claim
version: 1
title: 'Boundary-tame degenerations double to tame walls; the weighted-frame identity'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, tameness, schwarzschild]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.sheaf.weighted-coframe-module
- obj.sheaf.collar-data-coupling
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - sheaf.gauge-field-cometric@4
  - sheaf.invariant-form-t3@2
  - synthesis.tameness-splits-regularity-and-order@4
  - synthesis.completion-recovers-the-real-clifford-algebras@2
  - sheaf.schwarzschild-degeneration-boundary-tame@6
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_gram_and_determinant_for_every_coefficient
- kind: check
  ref: check.py::check_wall_data_and_jacobi_formula
- kind: check
  ref: check.py::check_cosmological_constant_of_either_sign
- kind: check
  ref: check.py::check_the_double_is_a_tame_wall_with_signature_jump
- kind: check
  ref: check.py::check_one_sided_limits_agree_with_the_tame_wall_data
- kind: check
  ref: check.py::check_regular_centre_gives_the_same_determinant
- kind: check
  ref: check.py::check_completion_on_the_schwarzschild_double
lineage:
  motivated_by:
  - sheaf.tameness
  - sheaf.schwarzschild-degeneration-boundary-tame
  - synthesis.tameness-splits-regularity-and-order
extraction:
  note: >-
    Filed against the premise target on tameness (sheaf.tameness, a definition, stored as a postulate until 4 December 2026). What
    it supplies: (a) the bridge from the boundary-tame degenerations of the store (a manifold with boundary,
    one side only) to the tame-wall theorems (stated for a hypersurface with two sides) as a theorem, where
    the store has a remark (note.sheaf.boundary-tameness-stated, which itemises adaptations and whose
    technical level is pending); (b) boundary-tameness of the Schwarzschild degeneration with a cosmological
    constant of either sign, and of every Painleve-Gullstrand field with a smooth mass function, where the
    store has the case Lambda = 0 only and uses the fields with Lambda. Route: the determinant criterion of
    synthesis.tameness-splits-regularity-and-order, clause (1), proved here in its one-sided form, and an
    exact identity of the weighted frame. The proof cites no stored result that assumes tameness (the same
    discipline as the splitting result); the tame-wall theorems are named in the Reading only. Kill conditions
    registered before computing, none of which fired: (KA1) for the Painleve-Gullstrand family the
    determinant on the weighted frame is not -r identically, or the radical is not rho + n dt; (KA2) on the
    Schwarzschild double the general statements do not reproduce the stored Schwarzschild values (quotient
    signature (1,2), rescaled limit diag(m^2,-1,-1,-1), residue -k (x) k, completion signature (2,4) and
    determinant); (KA3) the far side of the double does not differ in signature by one unit. What was weaker
    than a naive reading, and is in the statement: the determinant identity det G = -r holds for EVERY
    coefficient beta, the flat field included, so boundary-tameness of the weighted module does not by
    itself say that the field is singular (clause (3d)); the first-order clause is a statement in the
    coordinate r, and in the coordinate u = sqrt(r) of the stored smooth structure the same zero has order
    two; the far side of a double is not determined by the boundary datum, so far-side conclusions of the
    tame-wall theorems (shadow walls, conservation) hold on each double and are not data of the gravitational
    field (clause (4)). What the result does NOT settle: Setting (B) (smoothness in the defining element) for the
    variable-weight (Kasner-type) boundary degenerations of
    sheaf.variable-weight-boundary-tameness-completion-forced, whose coefficients are smooth in tau and not
    in the defining element tau^(-2 p_1), except for constant coefficients. Given Setting (B), hypothesis (X)
    always holds by Seeley's extension theorem (from memory, not used), so (X) is book-keeping and the real
    restriction is smoothness in s; the smoothness cannot be weakened to smoothness in the square root of s
    (clause (1); the example is the face of the Kerr-ring profile of
    synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces, filed
    alongside, on whose open annuli (B) and (X) hold and clause (2) applies as stated). Also not settled: the
    charged centre (the Painleve-Gullstrand coefficient is not real near r = 0 there), which is outside the
    class; the Kerr ring (treated in the result filed alongside); any compactness hypothesis of the wall-iteration results (the wall R x S^2 is not
    compact). Near entries, none a duplicate: sheaf.schwarzschild-degeneration-boundary-tame is the member
    n = m of clause (3), recovered by the check; synthesis.tameness-splits-regularity-and-order has the
    two-sided criterion and no boundary case; interior.schwarzschild-de-sitter-weighted-limit concerns the
    connection in Kasner time, not the weighted Gram. Filed alongside, with one instance in common:
    synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order treats the static
    spherical family with charge on the Killing frame (radial covector weighted, Killing-time covector
    unweighted) from the Kerr-Schild gauge field, and its clause (ii)(a) gives tameness of a neutral massive
    centre for every Lambda there; clause (3c) here is that fact on the frame of the stored weighted module
    in the Painleve-Gullstrand gauge, with the radical k = rho + m dt and the wall data of the stored
    Schwarzschild theorem (the two frames are related by the frame transition of that theorem, clause (4)).
    The charged centre, the empty centre under the forcing protocol, and the failure of (T3) are that
    result's and are not repeated; the doubling statement, the identity for a general coefficient, the
    regular-centre caveat for the fixed module and the completion on the double are this one's. If one of the
    two is to carry the instance with Lambda alone, it is a maintainer's merge. Decisions for the maintainer: (1) whether the note
    note.sheaf.boundary-tameness-stated is to cite clause (2) in place of its itemised adaptations;
    (2) whether sheaf.tameness is re-kinded from a postulate to a definition, with the 22 assumes edges
    becoming about edges (premise decision, Leon's); (3) whether the Schwarzschild results that pass through
    the note (the wall fibre, the exceptional algebra, the residue and the completion at the black hole) are
    to cite clause (3) so that they hold for the fields with Lambda as stated; (4) Seeley's extension theorem
    is cited from memory as prior art for (X) in general and is not used: import it as a Fact only if the
    general case is wanted. Prior art, not premises, from memory and not looked up: R. T. Seeley, 1964
    (extension of smooth functions across a boundary); Jacobi's formula for the derivative of a determinant;
    the Painleve-Gullstrand form of the Schwarzschild-de Sitter line element. No novelty is claimed for any
    clause; what is new to the store is the doubling statement, the identity for a general coefficient and
    the exact checks. Ledger: transport-absent (symmetric bilinear algebra on bundles and one gauge field).
---

## formal
\emph{Setting (B).} Let $E$ be a smooth manifold, $C_{+} = [0,\varepsilon) \times E$ with $s$ the coordinate of the first factor, $V$ a real vector bundle of rank $n$ over $E$, pulled back to $C_{+}$, and $G$ a symmetric form on $V$ over $C_{+}$, nondegenerate for $s > 0$, whose Gram matrices in frames pulled back from $E$ are smooth functions of $(s, x)$ up to $s = 0$. Call $G$ \emph{boundary-tame} if (T2$\partial$) $G$ has corank exactly one at every point of $\{s = 0\}$, and (T3$\partial$) $\partial_{s}G(k,k) \neq 0$ at $s = 0$ for a local section $k$ of $V$ over $C_{+}$ that spans the radical on $\{s = 0\}$; that $\{s = 0\}$ is a smooth boundary hypersurface, (T1$\partial$), is part of the setting. \emph{Hypothesis (X)}: the Gram matrices are restrictions of smooth functions on $C = (-\varepsilon,\varepsilon) \times E$; these define a symmetric form $\hat G$ on $V$ over $C$, an \emph{extension} of $G$. Tameness means Definition \claimref{sheaf.tameness}, read for a vector bundle with a symmetric form, with $\delta$ the transversality datum of Lemma \claimref{sheaf.invariant-form-t3}.
\begin{enumerate}
\item \emph{(The criterion at a boundary.)} Under (B) the radical lines on $\{s = 0\}$ form a smooth line bundle $\shL \subset V$ over $E$ when (T2$\partial$) holds, the number $\partial_{s}G(k,k)|_{s=0}$ does not depend on how $k$ is extended off $\{s = 0\}$, and (T3$\partial$) is equivalent to the dying eigenvalue of the Gram matrix (with respect to any auxiliary frame metric) having nonzero $s$-derivative at $s = 0$. $G$ is boundary-tame if and only if, in local frames, $\det G = 0$ and $\partial_{s}\det G \neq 0$ on $\{s = 0\}$. In a frame $(k, m_{1}, \dots, m_{n-1})$ with $k$ spanning $\shL$ on $\{s = 0\}$,
\[
\partial_{s}\det G\,\big|_{s=0} \;=\; \det(G_{1})\;\partial_{s}G(k,k)\,\big|_{s=0},
\]
$G_{1}$ the Gram matrix of $m_{1}, \dots, m_{n-1}$ at $s = 0$, which is that of the form induced on $V/\shL$. The hypothesis that the Gram matrix is smooth in $s$ cannot be weakened to smoothness in $s^{1/2}$: $\begin{psmallmatrix} 0 & u \\ u & 0\end{psmallmatrix}$ with $s = u^{2}$ has determinant $-s$, a simple zero in $s$, and corank two at $s = 0$.
\item \emph{(Doubling.)} Assume (B), (X) and that $G$ is boundary-tame. Then for every extension $\hat G$ there is a continuous $\eta : E \to (0, \varepsilon)$ such that on $U = \{(s,x) : |s| < \eta(x)\}$ the pair $(V, \hat G)$ is a tame corank-one degeneration: (T1) the degeneracy locus of $\hat G$ in $U$ is $\Sig = \{0\} \times E$; (T2) the corank on $\Sig$ is one, with radical line bundle $\shL$; (T3) $\delta(k \otimes k) = \partial_{s}G(k,k)\,ds$, nowhere zero. If $G$ has signature $(p,q)$ for $s > 0$, then over the points of $E$ where $\partial_{s}G(k,k) > 0$ the form $\hat G$ has signature $(p-1, q+1)$ on $U \cap \{s < 0\}$, and over the points where $\partial_{s}G(k,k) < 0$ it has signature $(p+1, q-1)$ there; in the second case $-\hat G$ has signature $(q,p)$ for $s > 0$ and $(q-1, p+1)$ for $s < 0$, with dying eigenvalue positive for $s > 0$. The bundle $\shL$, the form induced on $V/\shL$, the datum $\delta$, and every limit at $s = 0$ from $s > 0$ of a quantity built from $G$ are the same for all extensions; the form on $\{s < 0\}$ is not determined by $G$.
\item \emph{(The Painlev\'e-Gullstrand class.)} Let $\hb = 1 - \beta P$, $P(a) = (a \cdot \et)\,\er$, be the gauge field of Fact \claimref{sheaf.gauge-field-cometric} with $\beta$ any real function of position on $r > 0$ in place of $\sqrt{2M/r}$ (a position-gauge field of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}; no field equation is used), $G(a,b) = \hb^{T}(a) \cdot \hb^{T}(b)$ its derived cometric, and $n := r^{1/2}\beta$. On the frame $(\rho, \dtPG, \mu_{1}, \mu_{2})$, $\rho = r^{1/2}dr$, of Definition \claimref{obj.sheaf.weighted-coframe-module}:
\begin{enumerate}
\item[(a)] the Gram matrix is
\[
G \;=\; \begin{pmatrix} n^{2} - r & -n \\ -n & 1 \end{pmatrix} \oplus \operatorname{diag}(-1,-1), \qquad \det G = -r ,
\]
of signature $(1,3)$ at every $r > 0$, for every $\beta$. On $(\dtPG, dr)$ the cometric is $\begin{psmallmatrix} 1 & -\beta \\ -\beta & \beta^{2} - 1\end{psmallmatrix}$, with inverse $\begin{psmallmatrix} 1 - \beta^{2} & -\beta \\ -\beta & -1\end{psmallmatrix}$ (in components, a labelled reading: the line element $dt^{2} - (dr + \beta\,dt)^{2} - r^{2}d\Omega^{2}$). In particular the loci $\beta^{2} = 1$ (horizon loci, of a black hole or cosmological) are not degenerations of the cometric.
\item[(b)] If $n$ is the restriction of a smooth function of $(r, t, \omega)$ on a neighbourhood of $r = 0$ in $(-\varepsilon, \varepsilon) \times \R \times S^{2}$, then (B) and (X) hold with $E = \R \times S^{2}$, $s = r$ and $V$ the bundle with this frame (the module $\shW$ is its pull-back under $r = u^{2}$), and $G$ is boundary-tame: with $n_{0} := n|_{r=0}$ the radical is spanned by $k = \rho + n_{0}\,\dtPG$; the section $k_{r} := \rho + n\,\dtPG$ has $G(k_{r}, k_{r}) = -r$ exactly; $\delta(k \otimes k) = -dr$; the form induced on $V/\shL$ has signature $(1,2)$, with Gram $\operatorname{diag}(1,-1,-1)$ on the complement $\langle \dtPG, \mu_{1}, \mu_{2}\rangle$ and, where $n_{0} \neq 0$, $\operatorname{diag}(n_{0}^{2}, -1, -1)$ on $\langle \rho, \mu_{1}, \mu_{2}\rangle$. The same matrix at $r < 0$ is an extension, of signature $(2,2)$ there; $-\hat G$ is a tame corank-one degeneration with sides $(3,1)$ and $(2,2)$. From $r > 0$: $\lim r\,G^{-1} = -\,k \otimes k$, and on the frame $(\rho,\ k_{r}/\sqrt{r} = dr + \beta\,\dtPG,\ \mu_{1}, \mu_{2})$ the Gram matrix is $\begin{psmallmatrix} n^{2} - r & -\sqrt{r} \\ -\sqrt{r} & -1\end{psmallmatrix} \oplus \operatorname{diag}(-1,-1)$, with limit $\operatorname{diag}(n_{0}^{2}, -1, -1, -1)$, Lorentzian exactly where $n_{0} \neq 0$. In the coordinate $u = \sqrt{r}$ the same determinant is $-u^{2}$, of order two: the first-order clause is a statement in $r$.
\item[(c)] \emph{(Instances.)} $\beta^{2} = 2M/r$: $n = m := \sqrt{2M}$, the Gram matrix and the wall data of Theorem \claimref{sheaf.schwarzschild-degeneration-boundary-tame}. $\beta^{2} = 2M/r + \Lambda r^{2}/3$ with $M > 0$ and $\Lambda$ real of either sign: the coefficient of $dt^{2}$ is $1 - 2M/r - \Lambda r^{2}/3$ (the Schwarzschild-de Sitter field for $\Lambda > 0$, the Schwarzschild-anti-de Sitter field for $\Lambda < 0$, in this gauge), on the region where $2M + \Lambda r^{3}/3 > 0$ (all $r > 0$ for $\Lambda \geq 0$; $0 < r < (6M/|\Lambda|)^{1/3}$ for $\Lambda < 0$, outside which $\beta$ is not real and the class does not apply), $n = \sqrt{2M + \Lambda r^{3}/3}$ is smooth near $r = 0$, so (b) holds with $n_{0} = m$: the radical, the induced form, $\delta$, the residue and the rescaled limit at $r = 0$ are those of the Schwarzschild field of the same $M$, and $n - m = \tfrac{\Lambda}{6m}\,r^{3} + O(r^{6})$. More generally $\beta^{2} = 2\mathcal{M}/r$ with $\mathcal{M}$ a smooth function of $(r, t, \omega)$, positive at $r = 0$.
\item[(d)] \emph{(What the determinant does not say.)} Where $n_{0} = 0$, which under the smoothness of (b) means $\beta = O(r^{1/2})$ (the flat field $\beta = 0$ is the example), (a) and (b) hold unchanged, with radical the frame covector $\rho$ itself, $G(dr, dr) = \beta^{2} - 1 \to -1$, and the cometric nondegenerate at $r = 0$ on the unweighted frame. (For $\beta = Hr$, $n = Hr^{3/2}$ is once continuously differentiable in $r$ and not twice; (a) holds, with corank one at $r = 0$ and radical $\rho$.) So $\det G = -r$ is an identity of the weighted frame, and boundary-tameness of $(\shW, G)$ does not by itself say that the field is singular at $r = 0$. The field enters through $n_{0}$: $n_{0} \neq 0$ if and only if $r\,G(dr,dr)$ has a nonzero limit at $r = 0$, if and only if the radical is not the line of $\rho$.
\end{enumerate}
\item \emph{(The completion on the Schwarzschild double.)} Let $n = m > 0$ be constant, and take the ambient form $h = G \perp H + \kappa$ of Definition \claimref{obj.sheaf.collar-data-coupling} on $(\rho, \dtPG, \mu_{1}, \mu_{2}, \nO, \nInf)$ with transversal $u = \partial_{t}/m$, $H(\nO, \nInf) = -1$, bump identically one and constants $\mu, \nu$. Then for every real $r$
\[
\det h \;=\; r + \frac{2\mu\nu\,(r - m^{2})}{m^{2}} .
\]
For $\mu\nu < 0$ the form $h$ has signature $(2,4)$ at least on $0 \leq r \leq m^{2}$, the wall included. If moreover $2|\mu\nu| < m^{2}$, then $\det h$ has exactly one zero, $r_{*} = 2\mu\nu/(1 + 2\mu\nu/m^{2}) < 0$, on the far side, a simple one, where $h$ has corank one; $h$ has signature $(2,4)$ for every $r > r_{*}$ and $(3,3)$ for $r < r_{*}$. The locus $r = r_{*}$ belongs to the polynomial extension and to the choice of bump, not to the Schwarzschild field.
\end{enumerate}
\emph{Reading (argued, not part of the statement).} By (2), a result of the series whose hypothesis is a tame corank-one degeneration has its hypothesis met by $(U, V, \hat G)$, or by $-\hat G$, whenever the boundary datum satisfies (B), (X) and boundary-tameness; its conclusions about points with $s \geq 0$ are then statements about the boundary datum, and its conclusions about the far side are statements about the chosen extension. By (3) this covers the Schwarzschild degeneration with or without a cosmological constant. Hypotheses of those results other than tameness (a compact wall, a trivial radical line, good couplings) are not supplied by (2). Clause (2) supplies the hypothesis for results whose proofs use only the bundle with its form; stored results that use $V = T^{*}M$ itself (the radical as the conormal, the pole of the metric as a tensor on vectors) need the anchor of the weighted module and are not covered by (2). Not claimed: Setting (B) (smoothness in the defining element) for the variable-weight boundary degenerations of the store, whose coefficients are smooth in $\tau$ and not in the defining element $\tau^{-2p_{1}}$ unless they are constant; the charged centre, where $\beta^{2} < 0$ near $r = 0$ and the class does not apply; the Kerr ring.

## technical
A boundary-tame degeneration is a symmetric form on a bundle over a collar $[0,\varepsilon) \times E$, smooth up to the boundary, of corank one there, whose dying entry $G(k,k)$ has nonzero derivative in the collar coordinate. By Jacobi's formula this holds exactly when $\det G$ vanishes on the boundary with nonzero normal derivative, the one-sided form of the stored criterion; the entries must be smooth in the collar coordinate itself, not only in its square root. If the Gram entries extend smoothly across the boundary (hypothesis (X); explicit in the instances), every extension is, on a neighbourhood of the boundary, a tame corank-one degeneration in the literal two-sided sense, with the same radical line, induced form and transversality datum, and with signature on the far side differing by one unit in the direction fixed by the sign of the dying entry. So the hypothesis of the series' tame-wall theorems is met on the double, and what those theorems say on the closed physical side does not depend on the extension; what they say about the far side does.

For the gauge field $\hb = 1 - \beta P$ with any coefficient $\beta$, the cometric on the weighted frame $(\rho = r^{1/2}dr, dt, \mu_{1}, \mu_{2})$ has block $\begin{psmallmatrix} n^{2} - r & -n \\ -n & 1\end{psmallmatrix}$ with $n = r^{1/2}\beta$ and determinant $-r$ identically. Where $n$ is smooth at $r = 0$ the degeneration is boundary-tame with radical $\rho + n_{0}\,dt$, $G(\rho + n\,dt, \rho + n\,dt) = -r$, residue $-k \otimes k$ and rescaled limit $\operatorname{diag}(n_{0}^{2},-1,-1,-1)$. This contains the stored Schwarzschild theorem ($n = m$) and extends it to the Schwarzschild-de Sitter and anti-de Sitter fields, whose wall data at $r = 0$ are those of Schwarzschild, the cosmological constant entering $n$ at order $r^{3}$. Horizon loci are not degenerations of the cometric. The identity holds for the flat field too, where the radical is the weighted frame covector itself: the determinant alone does not detect a singular field, the limit $n_{0}$ does.

On the Schwarzschild double with the polynomial extension, the ambient form of the one-sided completion has $\det h = r + 2\mu\nu(r - m^{2})/m^{2}$: signature $(2,4)$ on the closed physical side at least inside the horizon for $\mu\nu < 0$ (for every $r > r_{*}$ when $2|\mu\nu| < m^{2}$), and, for $2|\mu\nu| < m^{2}$ and bump one, a first-order shadow wall at one negative $r$, a feature of the extension.

## lay
The series calls a degeneration of a geometry "tame" when it happens along a smooth wall with two sides, one direction losing its length there at a steady rate. At a black hole's centre there is only one side: the geometry ends. The series handled this with a remark saying its wall theorems adapt. This result replaces the remark with a theorem. If the numbers describing the geometry near the edge can be continued smoothly past the edge, as they can at the centre of a non-rotating uncharged black hole, with or without a cosmological constant, then the one-sided picture is exactly half of a two-sided tame wall, and the wall theorems apply as written. Whatever they say about the real side does not depend on how the continuation is made; whatever they say about the far side is about the continuation, not about the black hole.

The result also shows that the centre of a black hole stays tame, with the same data at the edge, when a cosmological constant of either sign is added. It carries one caution: the test that certifies tameness in the chosen frame is passed even by empty flat space, so passing it does not by itself mean that anything is singular; a second number, which vanishes for flat space and equals the mass term for a black hole, tells the two apart.

## one-liner
Given a smooth extension of its Gram matrix across the boundary (hypothesis (X)), a boundary-tame corank-one degeneration is the physical side of a two-sided tame wall with the same radical, induced form and transversality datum; for $\hb = 1 - \beta P$ with $r^{1/2}\beta$ smooth at $r = 0$ the weighted cometric has $\det G = -r$ for every $\beta$, so the Schwarzschild degeneration is boundary-tame with a cosmological constant of either sign, while the same identity at a regular centre shows the determinant alone detects no singular field.
