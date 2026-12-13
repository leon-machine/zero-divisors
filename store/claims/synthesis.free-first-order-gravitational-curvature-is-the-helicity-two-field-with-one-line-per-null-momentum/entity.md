---
id: synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum
kind: claim
version: 1
title: 'Free first-order gravitational curvature as a helicity-two field'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, curvature-and-field-equations, gauge-fields, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-13-tt-top-down
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-13-tt-top-down
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - field-theory.fock-space-maxwell-modes@5
  - field-theory.twistor-attachment@6
  - field-theory.imported-standard-field-theory@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_free_curvatures_are_the_symmetric_trace_free_maps_that_commute_with_the_pseudoscalar
- kind: check
  ref: check.py::check_plane_waves_form_one_line_at_null_momentum_and_none_off_the_cone
- kind: check
  ref: check.py::check_curvature_of_the_two_free_directions_is_the_line_and_commutes_with_the_stabiliser
- kind: check
  ref: check.py::check_free_first_order_field_modulo_displacements_lives_on_the_cone
- kind: check
  ref: check.py::check_polynomial_solutions_number_n_plus_one_times_n_plus_five
- kind: check
  ref: check.py::check_inverted_constant_solution_has_exponent_five
lineage:
  motivated_by:
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - synthesis.locality-of-the-attached-free-fields-fixes-their-statistics
  - hawking.homogeneity-ordering-shift
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem, as the part of a top-down build that needs
    no hypothesis about states: what the stored first-order field is when it is free. Clause (v) proves at every
    nonzero null momentum the statement that clause (vi) of the stored first-order theorem holds as computed at
    three momenta (the curvatures of the two free directions span one line over span{1, I_4}); a decision for the
    maintainer is whether that clause's label is changed to proved with a reference here. Nothing in this result
    says that the free part has states: no clause uses Premise (TT), and (TT) is not among the premises. The
    comparison with the attachment's helicity-two module is an equality of multiplicities for n <= 5 and of the
    helicity of the plane waves; an isomorphism of modules of the conformal algebra is not constructed, and the
    identification of the solutions of the equation of clause (iii) with the massless fields of helicity two of
    the imported Penrose transform is the standard dictionary, cited from memory; that Fact is named in the
    Reading only and is not a premise of any clause, so it is not pinned. The same statements hold with
    the s-fold power of the photon's line for every integer helicity s, so nothing here selects helicity two
    except the stored gauge field whose free curvature this is. Literature cited from memory and not used as a
    premise: the description of a Ricci-free curvature as a symmetric trace-free map of bivectors commuting with
    the pseudoscalar (Doran and Lasenby 2003, chapter 13); the two-spinor count of polynomial solutions (Penrose
    and Rindler, volume 1). The kernel of clause (viii) continues the list of kernels in the stored imported Fact
    on standard field theory; that it is the Penrose transform's elementary solution at helicity two is not
    checked against a source.
---

## formal
Conventions of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints} (the stored theorem): $\Cl(1,3)$ with $(+,-,-,-)$, frame $e_{a}$ and reciprocal frame $e^{a}$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, symmetric linear maps $h$ of the vectors, the first-order curvature at momentum $k$, $\mathcal{R}_{k}[h](B) = -\tfrac12\,k \wedge h(B \cdot k)$, the displacements $G_{k}$, and at a nonzero null $k$ the transverse trace-free maps $n_{+}, n_{\times}$ built on orthogonal unit spacelike $m_{1}, m_{2}$ orthogonal to $k$, with $N_{k} = \mathrm{span}\{n_{+}, n_{\times}\}$. The gravitational gauge field is that of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}, at first order about $\hb = \id$, $\Omega = 0$ on flat spacetime. For a field $h(x)$ of symmetric maps its first-order curvature is
\[
\mathcal{R}[h](B) = -\tfrac12\,\nabla \wedge h(B \cdot \nabla) \qquad (\text{the derivatives acting on } h),
\]
the only homogeneous second-order operator with constant coefficients whose value on the stored fields $h(x) = \tfrac12(p \cdot x)^{2}h_{0}$ is the stored $\mathcal{R}_{p}[h_{0}]$. That the first-order curvature of the gauge field of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields} is a homogeneous second-order operator in $h$ with constant coefficients is its linearisation about $\hb = \id$, $\Omega = 0$ ($\Omega$ is linear in the first derivatives of $h$ at first order and the curvature is its exterior derivative); it is used here and not re-derived. Its Ricci map is $\mathrm{Ric}(b) = \sum_{a} e^{a} \cdot \mathcal{R}[h](e_{a} \wedge b)$, and the field is \emph{free} where its first-order Einstein map vanishes, equivalently where $\mathrm{Ric} = 0$. For bivectors $A, B$ put $\hp{A}{B} = \br{AB}_{0} + \br{AB}_{4}$, a number of $\mathrm{span}\{1, I_{4}\}$; with $I_{4}$ acting on bivectors by multiplication this pairing is symmetric, bilinear over $\mathrm{span}\{1, I_{4}\}$ and nondegenerate. $B_{J}$ are the six basis blades and $B^{J}$ their reciprocals for $\br{AB}_{0}$. A rotor $R$ acts on maps by $(R \cdot h)(a) = R\,h(\rev{R}aR)\,\rev{R}$ and $(R \cdot W)(B) = R\,W(\rev{R}BR)\,\rev{R}$.
\begin{enumerate}
\item[(i)] \emph{(Structure of the first-order curvature; proved.)} For every symmetric $h$ and every $k$, $W = \mathcal{R}_{k}[h]$ satisfies (a) $\br{A\,W(B)}_{0} = \br{W(A)\,B}_{0}$; (b) $\sum_{a} e^{a} \wedge W(e_{a} \wedge b) = 0$ for every vector $b$; (c) $k \wedge W(B) = 0$ for every bivector $B$; and $\mathrm{Ric}(b) = -\tfrac12\bigl[(b \cdot k)(h(k) - \tr(h)\,k) - Q(k)\,h(b) + (b \cdot h(k))\,k\bigr]$. For a field the same hold with $\nabla$ in place of $k$; in particular $\nabla \wedge \mathcal{R}[h](B) = 0$ for every constant bivector $B$.
\item[(ii)] \emph{(The space of free curvatures; proved, by exact linear algebra on a basis.)} The symmetric maps $W$ of the bivectors with $\sum_{a} e^{a}\,W(e_{a} \wedge b) = 0$ for every $b$ are exactly the symmetric maps that commute with the pseudoscalar, $W(I_{4}B) = I_{4}W(B)$, and are trace-free over $\mathrm{span}\{1, I_{4}\}$, meaning that $\sum_{J} B^{J}W(B_{J})$ has no scalar and no pseudoscalar part. They form a real space $\shW$ of dimension $10$, that is $5$ over $\mathrm{span}\{1, I_{4}\}$ (of the $21$ dimensions of symmetric maps, $20$ satisfy (b) and $12$ commute with $I_{4}$). By (i) the curvature of a free field takes its values in $\shW$.
\item[(iii)] \emph{(The field equation; proved.)} The first-order curvature $W = \mathcal{R}[h]$ of a free field satisfies
\[
\nabla\,W(B) = 0 \qquad \text{for every constant bivector } B ,
\]
with the geometric product; for $W = \cos(k \cdot x)\,W_{1} + \sin(k \cdot x)\,W_{2}$ this is $k\,W_{1}(B) = k\,W_{2}(B) = 0$. It is to the maps of $\shW$ what $\nabla F = 0$ is to a bivector field.
\item[(iv)] \emph{(Plane waves: one line per null momentum; proved.)} Let $k \neq 0$ and consider the $W \in \shW$ with $k\,W(B) = 0$ for every $B$. If $Q(k) \neq 0$ there is none but $0$. If $Q(k) = 0$, the bivectors $f$ with $kf = 0$ are the $k \wedge v$ with $v \cdot k = 0$, a real plane stable under $I_{4}$ and spanned over $\mathrm{span}\{1, I_{4}\}$ by $f_{1} = k \wedge m_{1}$ (the photon's line of Proposition \claimref{field-theory.fock-space-maxwell-modes}(2)), with $\hp{f}{f} = 0$; and the solutions are exactly
\[
W(B) = c\,\hp{f_{1}}{B}\,f_{1}, \qquad c \in \mathrm{span}\{1, I_{4}\} .
\]
They form one line $L_{k}$ over $\mathrm{span}\{1, I_{4}\}$, generated by $w_{k} = \hp{f_{1}}{\,\cdot\,}f_{1}$: the square of the photon's line, symmetric over $\mathrm{span}\{1, I_{4}\}$.
\item[(v)] \emph{(The two free directions are that line; proved.)} Let $Q(k) = 0$, $k \neq 0$, let $n$ be the null vector with $n \cdot k = 1$, $n \cdot m_{1} = n \cdot m_{2} = 0$, and let $\sigma = \pm 1$ be defined by $I_{4} = \sigma\,(k \wedge n)\,m_{1}m_{2}$ (for $k = \omega e_{0} + \kappa$ and $m_{1}, m_{2}$ orthogonal to $e_{0}$ with $m_{1}, m_{2}, \kappa/\omega$ right-handed, $\sigma = -1$; $\sigma$ does not change when $m_{j}$ is replaced by $m_{j} + c_{j}k$). Then $k \wedge m_{2} = \sigma I_{4}\,k \wedge m_{1}$ and
\[
\mathcal{R}_{k}[n_{+}](B) = -\tfrac12\,\hp{f_{1}}{B}\,f_{1}, \qquad \mathcal{R}_{k}[n_{\times}] = \sigma I_{4}\,\mathcal{R}_{k}[n_{+}] ,
\]
so $\mathcal{R}_{k}$ restricts to a real-linear bijection of $N_{k}$ onto $L_{k}$. This holds at every nonzero null momentum; clause (vi) of the stored theorem states it as computed at three. For every rotor $R$ with $Rk\rev{R} = k$, $\mathcal{R}_{k}[R \cdot h] = R \cdot \mathcal{R}_{k}[h]$. The rotors fixing $k$ are generated by $-1$, the rotations $R_{\theta}$ of $m_{1}, m_{2}$ ($m_{1} \mapsto \cos\theta\,m_{1} + \sin\theta\,m_{2}$, $n$ fixed) and the rotors $R_{v} = 1 + \tfrac12\,kv$, $v \cdot k = 0$. $R_{\theta}$ rotates $n_{+}, n_{\times}$ by $2\theta$ and multiplies $L_{k}$ by $e^{2\sigma I_{4}\theta}$; $R_{v}$ fixes $L_{k}$ pointwise and moves each element of $N_{k}$ by a displacement.
\item[(vi)] \emph{(Plane waves of nonzero momentum: nothing else; proved.)} At $Q(k) \neq 0$ the kernel of the first-order Einstein map is $G_{k}$. With clause (i) of the stored theorem: a free first-order plane wave of nonzero momentum $k$ is, modulo displacements, zero unless $k$ is null, and at null $k$ it is an element of $N_{k}$, with curvature in $L_{k}$. For superpositions of such waves (tempered solutions whose Fourier transform vanishes near $k = 0$) the same holds momentum by momentum, the displacements then depending on $x$; the polynomial solutions of (vii) are the solutions supported at $k = 0$ and are not covered by this clause. The rotation phase of $w_{k}$ is the square of that of the photon mode $f_{1}$, so in the convention of Proposition \claimref{field-theory.fock-space-maxwell-modes}(3) the wave $e^{-I_{4}k \cdot x}\,w_{k}$ with $k$ future-pointing has helicity $+2$ and $e^{+I_{4}k \cdot x}\,w_{k}$ helicity $-2$.
\item[(vii)] \emph{(Polynomial solutions; computed for $n \le 5$, argued for all $n$.)} The fields with values in $\shW$, homogeneous polynomial of degree $n$ in $x$, that solve the equation of (iii) form a space of dimension $(n+1)(n+5)$ over $\mathrm{span}\{1, I_{4}\}$: $5, 12, 21, 32, 45, 60$ for $n = 0, \dots, 5$. Each is the first-order curvature of a free field of symmetric maps, homogeneous of degree $n + 2$: on such fields the ranks of the curvature map and of the Ricci map are $(20, 10)$, $(60, 36)$, $(126, 84)$, $(224, 160)$, $(360, 270)$, $(540, 420)$, with differences twice those numbers. For bivector fields with $\nabla F = 0$ the same count is $(n+1)(n+3)$. These are the multiplicities $(n+1)(n+2|s|+1)$ that Proposition \claimref{field-theory.twistor-attachment} gives its modules of helicity two and one at conformal energy $|s| + 1 + n$.
\item[(viii)] \emph{(A kernel; proved, by exact computation on a basis.)} For every $W_{0} \in \shW$ the field $x \mapsto \bigl(B \mapsto x\,W_{0}(xBx)\,x/Q(x)^{5}\bigr)$ on $Q(x) \neq 0$ has values in $\shW$ and solves the equation of (iii); with the exponents $3$, $4$, $6$ it does not. For bivectors, $xFx/Q(x)^{p}$ has zero gradient exactly for $p = 3$ among $2, 3, 4$, the Maxwell kernel listed in Fact \claimref{field-theory.imported-standard-field-theory}; the exponents are $2s + 1$.
\end{enumerate}
\emph{Reading (argued).} Clauses (i) to (vi) say what the stored first-order gravitational field is where it is free: its curvature is a field of symmetric trace-free maps of bivectors commuting with $I_{4}$ that obeys a first-order equation of the same form as the vacuum Maxwell equation. A free first-order plane wave of nonzero momentum is, modulo displacements, zero off the cone and an element of one line over $\mathrm{span}\{1, I_{4}\}$ on it, of helicity two; for superpositions of such waves (tempered solutions whose Fourier transform vanishes near $k = 0$) the same holds momentum by momentum, and the polynomial solutions of (vii) are the solutions supported at $k = 0$. In the standard dictionary (cited from memory, not used above) the solutions of $\nabla W(B) = 0$ are the massless free fields of helicity two of Fact \claimref{hawking.imported-penrose-transform}, which that Fact puts in correspondence with cohomology of homogeneity $-6$ (the value $-2s - 2$ of Proposition \claimref{hawking.homogeneity-ordering-shift}); (vii) and (viii) are what is checked of this here: the numbers of polynomial solutions are the multiplicities of the attachment's helicity-two module for $n \le 5$, and the inverted constant solution has the exponent that continues the stored kernels. An isomorphism of modules of the conformal algebra between the solutions and that module is not constructed in this result, and the stored Fact holds no Hermitian form on the fields, so no comparison of forms is made either. Nothing here gives the free field states: every clause is a statement about fields of maps on flat spacetime, and Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} is not used. Nothing here selects helicity two among the helicities either: with $\hp{f_{1}}{\,\cdot\,}f_{1}$ replaced by the $s$-fold power of the photon's line the analogue of (iv) holds for every integer $s$, and the attachment has a module for every $s$; what selects two is the stored gauge field, whose free curvature this is (clauses (i) to (iii), (v), (vi)).

## technical
The first-order curvature of a symmetric-map field $h$ on flat spacetime is $-\tfrac12\nabla \wedge h(B \cdot \nabla)$. It is always a symmetric map of bivectors with no cyclic part and it is a curl. Where the field is free (Ricci map zero) the curvature is in addition a map that commutes with $I_{4}$ and is trace-free over $\mathrm{span}\{1, I_{4}\}$: a ten-dimensional real space, five-dimensional over $\mathrm{span}\{1, I_{4}\}$. Because the curvature is a curl and commutes with $I_{4}$, its divergence vanishes too, and the two together are one equation with the geometric product, $\nabla W(B) = 0$ for every constant bivector $B$.

In momentum form the equation is $kW(B) = 0$. Off the null cone it has no solution. At a nonzero null $k$ the solutions are $c\,\hp{f}{B}f$ with $kf = 0$: one line over $\mathrm{span}\{1, I_{4}\}$, the symmetric square of the stored photon line. The curvatures of the two transverse trace-free directions are $-\tfrac12\hp{f_{1}}{B}f_{1}$ and $\sigma I_{4}$ times it, so the two free directions of the stored theorem map bijectively onto that line, at every null momentum. The map commutes with the rotors that fix $k$: the rotation of the transverse plane by $\theta$ turns the two directions by $2\theta$ and multiplies the line by $e^{2\sigma I_{4}\theta}$, and the null rotations $1 + \tfrac12 kv$ change the directions by displacements and do not change the curvature. Off the cone a free first-order plane wave is a displacement. So a free first-order plane wave of nonzero momentum is, modulo displacements, zero off the cone and an element of one line over $\mathrm{span}\{1, I_{4}\}$ on it; for superpositions of such waves (tempered solutions whose Fourier transform vanishes near $k = 0$) the same holds momentum by momentum, and the polynomial solutions of (vii) are the solutions supported at $k = 0$. The helicity is $+2$ at positive frequency in the stored convention.

Homogeneous polynomial solutions of degree $n$ number $(n+1)(n+5)$ over $\mathrm{span}\{1, I_{4}\}$ for $n \le 5$ (exact ranks, by two routes), the multiplicities of the stored attachment's helicity-two module; the photon's equation gives $(n+1)(n+3)$. The inverted constant solution $x\,W_{0}(xBx)\,x/Q(x)^{5}$ solves the equation, continuing the stored kernels with exponent $2s + 1$.

Used and not re-derived: that the first-order curvature of the stored gauge field is a second-order operator in $h$ with constant coefficients (its linearisation). Not shown: an isomorphism of conformal modules; the polynomial count for all $n$ (argued); anything about states.

Ledger: transport-absent for clauses (i) to (vi) and (viii) (the linear algebra of the vacuum curvature of linearised gravity as a massless field of helicity two, carried out in the spacetime algebra on the stored first-order map); transport-convenient for (vii) and the Reading, which set the counts beside the stored attachment and the stored photon line.

## lay
The series treats gravity as a field on flat spacetime, and an earlier result showed that, for weak fields, matter fixes that field completely except for two components at the momenta that light has. This result works out what those two components are when no matter is present.

The answer is that they are a wave of the same kind as light, with one difference. A light wave of a given momentum is described by one complex number multiplying a fixed pattern; here the pattern is the square of light's pattern. Turning the wave about its direction of travel by an angle turns light's pattern by that angle and this one by twice the angle, which is what physicists mean by saying it has spin two where light has spin one. There is exactly one such plane wave for each momentum of that kind, and none for any other nonzero momentum.

The result also counts the simplest solutions, those that are polynomials in position, and finds the same numbers that an earlier result of the series gives for its own spin-two family of states, for the first six sizes. That is a match of numbers; the result does not prove that the two families are the same object.

Nothing in this result says whether these waves have quantum states of their own. It describes the classical wave only.

## one-liner
Where the stored first-order gravitational gauge field is free, its curvature is a symmetric trace-free map $W$ of bivectors commuting with $I_{4}$ that satisfies $\nabla W(B) = 0$ for every constant bivector $B$; at each nonzero null momentum the plane-wave solutions are the one line $c\,\hp{f}{B}f$, $kf = 0$, over $\mathrm{span}\{1, I_{4}\}$, the square of the stored photon line, onto which the two transverse trace-free directions map by a real-linear bijection that commutes with the rotors fixing $k$ (rotation by twice the angle, null rotations acting by displacements), and a plane wave of non-null momentum is a displacement; homogeneous polynomial solutions of degree $n \le 5$ number $(n+1)(n+5)$ over $\mathrm{span}\{1, I_{4}\}$, the multiplicities of the stored attachment's helicity-two module (computed; no isomorphism of modules is constructed, and no states are asserted).
