---
id: synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace
kind: claim
version: 1
title: 'The position vector''s eigenbundle class by codimension: clock and pseudoscalar trace'
status: proved
region: synthesis
subject: walls
tags: [degenerate-algebras, obstruction-types, no-go, classification]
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
derivations:
- name: main
  uses:
  - synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump@1
  - synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial@1
  - synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two@1
  - std-algebra.periodicity@2
  - primer.classification-real-clifford-algebras@3
  - std-algebra.pseudoscalar-commutation@1
  - primer.centre@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_least_ideals_have_the_dimensions_of_the_stored_table
- kind: check
  ref: check.py::check_one_more_generator_gives_a_global_frame
- kind: check
  ref: check.py::check_symmetric_anticommuting_maps_on_the_least_ideals
- kind: check
  ref: check.py::check_pseudoscalar_repairs_in_even_codimension
- kind: check
  ref: check.py::check_clutching_function_is_the_equator_vector_times_the_reference_vector
- kind: check
  ref: check.py::check_top_power_of_the_maurer_cartan_form
- kind: check
  ref: check.py::check_pseudoscalar_trace_in_odd_codimension
- kind: check
  ref: check.py::check_trace_identities_behind_the_homotopy_invariance
lineage:
  motivated_by:
  - synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two
  - synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial
  - synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump
extraction:
  note: >-
    Filed against the first open item of op.eigenbundle-class-of-degenerations (the class of an isolated
    degeneration in codimension five and beyond, and whether the stored clock of period eight governs it).
    The stored result on codimension three stopped at five for want of "an integer invariant of a
    three-sphere of rotations". The invariant used here is real-valued and needs no integrality: the
    integral over the equator of the trace of the top power of the form f^{-1}df of the clutching function,
    which for the position vector is a constant multiple of the trace of the pseudoscalar. Routes: the upper
    bounds come from one more anticommuting generator (clause (8) of the stored result on completions, made
    into an explicit global frame), for even codimension from the pseudoscalar itself with no
    classification; the lower bound for m = 1 mod 4 from the invariant. The gap between continuous
    trivialisations (what the stored completion theorem supplies) and the smooth maps on which the form is
    defined is closed inside the proof: smoothing by convolution and straight-line homotopies between nearby
    smooth maps, clause (8b). Standard calculus used and not stored: Stokes' theorem for a smooth form on a
    sphere, differentiation under the integral sign, a smooth bump function, uniform continuity on compact
    sets. Kill conditions registered before computing, none of which fired: the alternating product of the
    values of the form is not the stated multiple of the equatorial pseudoscalar, or has trace zero, on
    explicit least modules for m = 5 and m = 9; the clutching function is not g(u)E_1; the trace of the
    pseudoscalar is nonzero on a module that carries one more generator; the dimensions of the least ideals
    or the counts of further generators disagree with the stored table; the general formula fails to
    reproduce the stored full turn at m = 3 or gives a nonzero invariant there; no complete proof of the
    continuous case. One number registered before computing was wrong by an arithmetic slip (96 written for
    3! times 4 = 24 at m = 5); the computation and the statement have 24. What the result does NOT settle:
    for m = 2, 3 mod 8 with m at least 10 it proves only that twice the class of the least module vanishes;
    that the class itself is not zero there is classical (the periodicity theorem of Bott in the form of
    Atiyah, Bott and Shapiro, not imported, not used), and the invariant of clause (8) cannot see it. It says nothing on the class relative to a whole base, on bases other than R^m, or on the number
    of rungs of a wall. Prior art, from memory, not premises: R. Bott, 1959, for the stable homotopy of the
    orthogonal groups; M. F. Atiyah, R. Bott and A. Shapiro, "Clifford modules" (received 1963; journal data
    from memory: Topology 3, supplement 1, 1964), whose Theorem (11.5) states that the map from the groups of
    Clifford modules modulo those that extend by one generator to the real K-groups of a point in negative
    degrees is a ring isomorphism, with the groups Z_2, Z_2, 0, Z, 0, 0, 0, Z in its Table 2 (statement and
    table read on a copy of the paper on 30 December 2026; its proof rests on Bott's theorem; not imported,
    not used), of which clauses (5), (9) and (10) are the cases proved here by hand; the invariance of the integral of tr (f^{-1}df)^n under homotopy is
    classical (the winding number of a map of an odd sphere into a matrix group; the form is the
    Chern-Simons form of the flat connection f^{-1}df, and the stored imported result
    synthesis.imported-chern-weil-and-chern-simons-forms, clause (c), states the winding number of a gauge
    transformation without proof; it is not pinned, the invariance being proved here). No novelty is claimed
    for the mathematics; what is new to the store is the statement for every codimension on every module,
    the proof in the store's terms with no import, the closing of the continuous case, and the exact
    instances. Decisions for the maintainer: (1) whether clause (8) (the invariant with its continuous
    homotopy invariance) should be cut out as a result of its own so that other results can cite it, as
    clause (L) of the codimension-three result is cited; (2) whether Stokes' theorem on a sphere, used here
    as standard calculus, should be a stored result; (3) whether the residues 2 and 3 mod 8 beyond m = 3
    are to be closed by importing the theorem of Atiyah, Bott and Shapiro (the decision of 18 November was
    not to import the periodicity theorem); (4) the Reading of the stored result on completions, clause (8)
    and its last paragraph, cites the periodicity theorem from memory for the residues 1 and 5: it can now
    cite clause (9) here, and for m = 0 mod 4 clause (3) removes the need for the classification. Ledger:
    transport-absent in its proof and its mathematics; transport-convenient only in its use (the family is the
    position vector at its zero divisor).
  open_problem: op.eigenbundle-class-of-degenerations
---

## formal
Let $m \geq 1$ and let $e_{1}, \dots, e_{m}$ be an orthonormal basis generating $\Cl(m,0)$. A \emph{module} is a real vector space $M$ of finite dimension $d > 0$ with a positive definite product $\langle\cdot,\cdot\rangle$, on which $e_{1}, \dots, e_{m}$ act by symmetric maps $E_{1}, \dots, E_{m}$ of square one that anticommute in pairs; every left ideal of $\Cl(m,0)$, with the product $\langle \tilde\psi\varphi \rangle_{0}$ and left multiplication, is one. Write $g(x) = \sum_{i}x_{i}E_{i}$, so that $g(x)^{2} = Q(x)$: multiplication by the position vector, the family of clause (8) of Theorem \claimref{synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump}, degenerate at the origin only. Over the unit sphere $S^{m-1}$ let $G_{\pm}(M)$ be the eigenbundles of $g(x)$ for the eigenvalues $\pm 1$, with projections $\pi(\pm x) = \tfrac12(1 \pm g(x))$. Let $I = E_{1}E_{2}\cdots E_{m}$, the action of the pseudoscalar, and $\tr_{M}I$ its trace. $M^{-}$ is the same space with the maps $-E_{i}$; $kM$ is the orthogonal sum of $k$ copies. $M$ \emph{carries one more generator} if there is a symmetric map $E_{m+1}$ of square one anticommuting with $E_{1}, \dots, E_{m}$. A module is \emph{irreducible} if no proper nonzero subspace is stable under every $E_{i}$; $d_{m}$ is the least dimension of a module. Trivial and stably trivial bundles (continuous frames, a fixed space $\R^{c}$ added) and model completions are those of Theorem \claimref{synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial}.
\begin{enumerate}
\item[(1)] \emph{(Reversal and sums.)} $M^{-}$ is a module with $G_{+}(M^{-}) = G_{-}(M)$ and pseudoscalar $(-1)^{m}I$; $G_{+}(M) \oplus G_{-}(M)$ is the trivial bundle $M$; $G_{\pm}(M \oplus M') = G_{\pm}(M) \oplus G_{\pm}(M')$.
\item[(2)] \emph{(One more generator: a global frame.)} If $M$ carries one more generator $E_{m+1}$, then for every unit vector $x$ the map $R(x) = \tfrac{1}{\sqrt2}\bigl(1 + g(x)E_{m+1}\bigr)$ is orthogonal and $R(x)\,E_{m+1}\,R(x)^{-1} = g(x)$. It carries the $\pm 1$ eigenspaces of $E_{m+1}$, fixed spaces, onto $G_{\pm}$ at $x$: both eigenbundles are trivial over the sphere, with explicit frames, and $g + \beta E_{m+1}$ is a model completion with no added direction.
\item[(3)] \emph{(Even codimension, every module.)} Let $m$ be even. If $m \equiv 0 \pmod 4$, $I$ is symmetric, of square one, and anticommutes with every $E_{i}$: every module carries one more generator, $E_{m+1} = I$, and its eigenbundles are trivial. If $m \equiv 2 \pmod 4$, $I$ is antisymmetric of square $-1$, and on $M \oplus M$ the map $(\psi, \varphi) \mapsto (-I\varphi, I\psi)$ is one more generator: $G_{+}(M) \oplus G_{+}(M)$ is trivial for every module. In both cases $I$ maps $G_{+}$ isomorphically onto $G_{-}$.
\item[(4)] \emph{(Modules.)} Every module is an orthogonal sum of irreducible modules, each of dimension $d_{m}$, where $d_{m} = 1, 2, 4, 8, 8, 16, 16, 16$ for $m = 1, \dots, 8$ and $d_{m+8} = 16\,d_{m}$ (from the table of \claimref{std-algebra.periodicity}). For $m \not\equiv 1 \pmod 4$ any two irreducible modules are isomorphic. For $m \equiv 1 \pmod 4$, $I$ is central, symmetric and of square one, it acts on an irreducible module as $+1$ or as $-1$, and two irreducible modules are isomorphic exactly when the signs agree; write $S_{\pm}$ for the two, so that $S_{-} \cong (S_{+})^{-}$, every module is isomorphic to $aS_{+} \oplus bS_{-}$ and $\tr_{M}I = (a - b)\,d_{m}$. Isomorphic modules are isometrically isomorphic, so to carry one more generator is a property of the isomorphism class.
\item[(5)] \emph{(The clock.)} (a) For $m \equiv 0, 4, 6, 7 \pmod 8$, $d_{m+1} = d_{m}$ and every module carries one more generator. (b) For $m \equiv 2, 3 \pmod 8$, $d_{m+1} = 2d_{m}$; the irreducible module $S$ carries none, and $S \oplus S$ carries one, as does every even multiple of $S$. (c) For $m \equiv 1 \pmod 4$, $d_{m+1} = 2d_{m}$, and a module carries one more generator if and only if $\tr_{M}I = 0$, that is $a = b$.
\item[(6)] \emph{(Clutching function.)} Let $m \geq 2$, $P_{\pm}$ the $\pm 1$ eigenspaces of $E_{m}$, of dimension $d/2$, exchanged by $E_{1}$. For $v \in P_{+}$ the sections $\nu_{v}(x) = \pi(x)v$ and $\sigma_{v}(x) = \pi(x)E_{1}v$ of $G_{+}$ satisfy $\langle \nu_{v}, \nu_{v'} \rangle = \tfrac12(1 + x_{m})\langle v, v' \rangle$ and $\langle \sigma_{v}, \sigma_{v'} \rangle = \tfrac12(1 - x_{m})\langle v, v' \rangle$: frames of $G_{+}$ where $x_{m} > -1$ and where $x_{m} < 1$. On the equator, for a unit vector $u$ orthogonal to $e_{m}$,
\[
\sigma_{v}(u) = \nu_{\gamma(u)v}(u), \qquad \gamma(u) = g(u)E_{1}\big|_{P_{+}},
\]
an orthogonal map of $P_{+}$ with $\gamma(e_{1}) = 1$: the equator vector times the reference vector. For $m = 3$ on $\Cl(3,0)\tfrac12(1 + e_{3})$ this is the full turn of Theorem \claimref{synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two}; for $m = 2$ it is $1$ at $e_{1}$ and $-1$ at $-e_{1}$.
\item[(7)] \emph{(The top power.)} Let $m \geq 3$ be odd, $n = m - 2$, $u$ a unit vector of the equator and $a_{1}, \dots, a_{n}$ vectors orthogonal to $u$ and $e_{m}$. With $\omega(a) = \gamma(u)^{-1}\partial_{a}\gamma(u) = E_{1}\,g(u)\,g(a)\,E_{1}$ and $\Omega(a_{1}, \dots, a_{n}) = \sum_{s}\sgn(s)\,\omega(a_{s(1)})\cdots\omega(a_{s(n)})$, the sum over the permutations $s$,
\[
\Omega(a_{1}, \dots, a_{n}) = (-1)^{(m-1)/2}\,n!\,\det(u, a_{1}, \dots, a_{n})\;E_{1}E_{2}\cdots E_{m-1},
\]
the determinant taken in the basis $e_{1}, \dots, e_{m-1}$; and $E_{1}\cdots E_{m-1}$ acts on $P_{+}$ as $I$, with $\tr_{P_{+}}I = \tfrac12\tr_{M}I$. For $m \equiv 3 \pmod 4$ that trace is zero.
\item[(8)] \emph{(An invariant of maps of an odd sphere.)} Let $n \geq 1$ be odd and $V$ a real vector space of finite dimension. For a smooth map $f$ of $S^{n}$ into the invertible linear maps of $V$ put $\omega_{f}(a) = f^{-1}\partial_{a}f$, $\Omega_{f}$ as in (7), and
\[
w(f) = \int_{S^{n}}\tr\,\Omega_{f}(b_{1}, \dots, b_{n}),
\]
the integral over the sphere of the value on a positively oriented orthonormal tangent frame. (a) $w(f \oplus f') = w(f) + w(f')$, $w$ of a constant is zero, and $w(AfB) = w(f)$ for constant invertible $A$, $B$. (b) If two smooth maps $f_{0}$, $f_{1}$ are joined by a homotopy $H \colon S^{n} \times [0,1] \to \{\text{invertible maps of } V\}$ that is only continuous, then $w(f_{0}) = w(f_{1})$. In particular $w(f) = 0$ if $f$ is joined to a constant through continuous maps with invertible values. (The proof of (b) uses, as standard calculus that the store does not hold as a result, Stokes' theorem for a smooth form on the sphere, in the form of the divergence theorem of $\R^{n+1}$ on a shell; the approximation of continuous maps by smooth ones is proved in the text.)
\item[(9)] \emph{(Codimension $m \equiv 1 \pmod 4$: the class is the trace of the pseudoscalar.)} Let $m \equiv 1 \pmod 4$. (a) For $m \geq 5$, $w(\gamma) = \tfrac12\,(m-2)!\;|S^{m-2}|\;\tr_{M}I$, with $|S^{m-2}|$ the area of the unit sphere. (b) If $G_{+}(M) \oplus \underline{\R}^{c}$ has a continuous frame for some $c \geq 0$, then $\tr_{M}I = 0$ (for $m \geq 5$ through (8b), so given Stokes' theorem on the sphere as there). (c) The following are equivalent: (i) $G_{+}(M)$ is stably trivial over the sphere; (ii) $\tr_{M}I = 0$; (iii) $M$ carries one more generator; (iv) for a bounded open set $U$ containing the origin, there is a model completion of the family, standard outside $U$, with some $W_{0}$ and $K_{0}$, that is nondegenerate at every point; and then there is one with $W_{0} = 0$. In particular no model completion exists on $kS_{+}$ or $kS_{-}$ for any $k \geq 1$, with any added directions. (d) $G_{+}(M)$ and $G_{+}(M')$ are stably isomorphic (isomorphic after adding trivial bundles) if and only if $\tr_{M}I = \tr_{M'}I$: the stable classes of the eigenbundles form an infinite cyclic group generated by the class of $S_{+}$, the class of $M$ being $(\tr_{M}I/d_{m})$ times it, and the class of $S_{-}$ its opposite.
\item[(10)] \emph{(Codimensions two and three.)} For $m = 2$ and $m = 3$, $G_{+}(kS)$ is stably trivial if and only if $k$ is even (for $m = 3$ this is the cited Theorem; for $m = 2$ the determinant of $\gamma$ is $(-1)^{k}$ at $-e_{1}$), and a model completion standard outside a bounded $U$ and nondegenerate everywhere exists if and only if $k$ is even.
\item[(11)] \emph{(Summary, and what is not proved.)} For the position vector of $\R^{m}$ on a module $M$:
\begin{center}
\begin{tabular}{c|l}
$m \bmod 8$ & eigenbundle over the sphere and model completions \\ \hline
$0, 4, 6, 7$ & trivial on every module; a completion with no added direction always exists \\
$1, 5$ & stably trivial iff $\tr_{M}I = 0$ iff a completion exists; infinite order on $S_{\pm}$ \\
$2, 3$ & trivial on even multiples of $S$, where a completion exists; twice the class of $S$ is zero
\end{tabular}
\end{center}
In the residues $2$ and $3$ the class of $S$ is not zero for $m = 2$ and $m = 3$ (10). For $m \equiv 2, 3 \pmod 8$ with $m \geq 10$ it is \emph{not} proved here that the class of $S$ is not zero, nor that odd multiples of $S$ have no model completion. On the irreducible modules, in every case decided, the class vanishes exactly when $d_{m+1} = d_{m}$.
\end{enumerate}
\emph{Reading.} In the cases decided, the stored clock of period eight governs the class through two adjacent positions: the class of the least module vanishes where the least module of $\Cl(m,0)$ is already a module of $\Cl(m+1,0)$, the residues $0, 4, 6, 7$; it is of order at most two where two copies are needed and the algebra is simple, the residues $2, 3$; and it is of infinite order where the algebra splits, $m \equiv 1 \pmod 4$, the two halves carrying opposite classes. The lower bound in (9) has period four, not eight: it is the trace of the central pseudoscalar, which exists exactly when $m \equiv 1 \pmod 4$. The pattern is that of the real K-groups of spheres (the periodicity theorem of Bott, cited from memory; and the Clifford modules of Atiyah, Bott and Shapiro, whose Theorem (11.5) and Table 2 were read on a copy of the paper, its journal data being from memory; classical, not imported, not used). The nonvanishing in the residues $2, 3$ beyond $m = 3$ is the part of that theorem which the invariant of (8) cannot see and which stays unproved in the store. The integer $\tr_{M}I/d_{m} = a - b$ of (9) is the integer invariant of a three-sphere of rotations that the result on codimension three asked for at $m = 5$, obtained from a real-valued integral with no integrality argument. The integral of (8) is the winding number of a map of an odd sphere into a matrix group, which clause (c) of the imported result \claimref{synthesis.imported-chern-weil-and-chern-simons-forms} mentions for gauge transformations without proof; that result is not used, the invariance being proved in (8). The eigenbundle of (10) for $m = 3$ on the least module is the bundle that \claimref{synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form} takes as the negative eigenbundle of the form induced on one of its two walls over $L(4,1) \times S^{2}$, where it changes the rung count; the bundles of (9) over the four-sphere give candidate walls of the same kind over $L(4,1) \times S^{4}$, which are not decided. That result is not a premise here.

## technical
For multiplication by the position vector $g(x) = \sum x_{i}E_{i}$ on a module $M$ of $\Cl(m,0)$ (symmetric anticommuting generators of square one), the positive eigenbundle $G_{+}$ over the unit sphere is decided in every codimension except for one family of cases.

(1) If the module carries one more anticommuting generator $E_{m+1}$, the rotor-like map $(1 + g(x)E_{m+1})/\sqrt2$ carries the fixed eigenspace of $E_{m+1}$ onto $G_{+}$ at every $x$: an explicit global frame. By the dimensions of the stored table this happens on every module for $m \equiv 0, 4, 6, 7 \pmod 8$, and on even multiples of the least module for $m \equiv 2, 3 \pmod 8$. For $m \equiv 0 \pmod 4$ the pseudoscalar itself is the further generator, and for $m \equiv 2 \pmod 4$ it gives one on two copies of any module, with no classification.

(2) With pole $e_{m}$ and reference vector $e_{1}$ the clutching function of $G_{+}$ on the equator is $\gamma(u) = g(u)E_{1}$ on the pole's eigenspace. For $m$ odd the alternating product of the $m - 2$ values of $\gamma^{-1}d\gamma$ is $(-1)^{(m-1)/2}(m-2)!$ times the pseudoscalar of the equatorial space, which on the pole's eigenspace is $I$.

(3) For a smooth map $f$ of an odd sphere into invertible matrices the integral of $\tr(f^{-1}df)^{n}$ is additive, vanishes on constants and is constant along homotopies that are only continuous (variation formula and Stokes' theorem for smooth homotopies; smoothing by convolution and straight-line homotopies for continuous ones).

(4) For $m \equiv 1 \pmod 4$ the pseudoscalar is central of square one and the integral is $\tfrac12(m-2)!\,|S^{m-2}|\,\tr_{M}I$. A stable trivialisation contracts the clutching function, so $\tr_{M}I = 0$; conversely a module with $\tr_{M}I = 0$ carries one more generator. So the eigenbundle is stably trivial, and a completion with a fixed exterior form exists, exactly when the two kinds of irreducible module occur equally often; on multiples of one least module, never.

(5) Not proved: that the class of the least module is not zero for $m \equiv 2, 3 \pmod 8$, $m \geq 10$.

Exact instances are checked for $m = 1, \dots, 13$: the ideals and their dimensions, the frame of (1) for $m = 4, 6, 7, 8$, the counts of further generators, the clutching function for $m = 3, 4, 5, 6, 8, 9$, the top power for $m = 3, 5, 7, 9$ (trace $24$ on the least module for $m = 5$ and $40320$ for $m = 9$), and the trace of the pseudoscalar.

Ledger: transport-absent in its proof and its mathematics, which are classical (the real K-theory of spheres through Clifford modules and the winding number of a map of an odd sphere; prior art: Bott 1959, from memory; Atiyah, Bott and Shapiro 1964, whose Theorem (11.5) and Table 2 were read on a copy of the paper, its journal data being from memory) and use no step of the transport; nothing here is new mathematics, what is new is a proof inside the store with no import. Transport-convenient only in its use: the family is the position vector at its zero divisor $x = 0$, and whether the failure of division there can be repaired by adjoining flat directions with a fixed form is decided by the codimension on the clock, and for $m \equiv 1 \pmod 4$ by the trace of the pseudoscalar.

## lay
Multiplying by a position vector can be undone by dividing, except at the origin, where the vector is zero. Earlier results asked whether that single failure can be repaired by enlarging the space the multiplication acts on, in a way that looks the same in every direction far away. They showed that the answer is decided by how a certain family of spaces twists around the origin, and settled dimensions one, two and three.

This result settles it for all dimensions but one family. The answer is classical; what is new here is a proof inside the collection. The answer follows a clock of eight positions that the series already knows from the classification of Clifford algebras. In dimensions that leave remainder 0, 4, 6 or 7 on division by eight there is no twist at all: the algebra already contains one more direction, and turning that fixed direction into the position vector untwists everything at once. In dimensions with remainder 2 or 3 two copies side by side can always be untwisted. In dimensions with remainder 1 or 5 there are two mirror-image versions of the multiplication, and their twists are opposite and can never be cancelled by taking more copies of the same version: only equal numbers of the two versions cancel. The twist there is measured by a single number, the trace of the volume element of the algebra, and the proof that it cannot be removed is an integral over a sphere that does not change when the sphere of maps is deformed, even by deformations that are continuous and not smooth.

What is left open is one family: in dimensions 10, 11, 18, 19 and so on, the result shows that two copies untwist but does not show that one copy is twisted. The mathematical literature says it is; the store does not prove it.

## one-liner
For multiplication by the position vector of $\R^{m}$ on a module of $\Cl(m,0)$: the eigenbundle over the sphere is trivial on every module for $m \equiv 0, 4, 6, 7 \pmod 8$ (one more generator gives a global frame), trivial on even multiples of the least module for $m \equiv 2, 3 \pmod 8$, and for $m \equiv 1 \pmod 4$ stably trivial iff the trace of the pseudoscalar vanishes (an integral of $\tr(\gamma^{-1}d\gamma)^{m-2}$, invariant under continuous homotopy; Stokes' theorem on a sphere is used as standard calculus, not stored), so there the class has infinite order and no multiple of a least module has a completion with a fixed exterior form; not proved: nonvanishing for $m \equiv 2, 3 \pmod 8$, $m \geq 10$.
