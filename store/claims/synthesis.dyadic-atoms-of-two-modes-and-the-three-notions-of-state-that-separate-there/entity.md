---
id: synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there
kind: claim
version: 1
title: 'Dyadic coefficients on two modes: twenty-four atoms and three notions of state'
status: proved
region: synthesis
subject: clifford-structure
tags: [idempotents, entanglement, finite-models, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-11-30-bit-to-number
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-bit-to-number
review: draft
outside_ga:
  kind: other
  why: "The statement is about the Clifford algebras of one, two and three modes and their elements, and the atoms, the settings and the functionals are computed with the Clifford product. Three steps are outside the algebra and are elementary arithmetic or linear algebra of scalars: the matrices of the stored isomorphism onto a matrix ring (the stored results on weights speak of symmetric idempotent matrices), congruences modulo 4 and 8 with a finite enumeration of integer vectors and of orthogonal matrices with entries in Z[1/2], and ranks of rational matrices."
derivations:
- name: main
  uses:
  - synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear@1
  - synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four@1
  - tower.ladder-pairs-satisfy-car-vectors@4
  - synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_blades_have_integer_matrices_and_matrix_units_have_dyadic_coefficients
- kind: check
  ref: check.py::check_atoms_with_dyadic_coefficients_are_four_twenty_four_and_unbounded_from_five_coordinates
- kind: check
  ref: check.py::check_dyadic_pure_states_have_chsh_value_at_most_two_at_every_dyadic_configuration
- kind: check
  ref: check.py::check_stored_family_separates_mixtures_states_and_non_negative_weights
- kind: check
  ref: check.py::check_spectator_mode_gives_dyadic_atoms_with_values_above_two
- kind: check
  ref: check.py::check_odd_denominators_outside_the_sector_and_primes_one_modulo_four_inside
lineage:
  motivated_by:
  - synthesis.premise-positivity-of-values
  - synthesis.chsh-bound-for-two-subsystems-of-a-clifford-algebra-by-a-rational-certificate
  - synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records
  - synthesis.no-two-valued-weights-on-the-atoms-of-two-modes-the-even-subalgebra-admits-them
  - synthesis.integer-clifford-algebras-contain-no-switch
  - synthesis.pell-values-are-the-running-maxima-of-the-pure-state-chsh-values-over-the-rationals
  - synthesis.under-rp-record-weights-bound-the-chsh-sum-of-correlators-on-two-modes
  - synthesis.selector-candidates-on-the-tower-integer-states-parity-deterministic-laws
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Written to chart, on the chain from the bit to the numbers, what the ring Z[1/2] holds, starting from the
    observation that Z[1/2], the first ring of the foundation's ladder in which the integer Clifford
    algebra has a projector, confines the CHSH value of pure states to 2. WHAT IS STORED AND NOT CLAIMED HERE: no
    idempotent and no switch over Z and the index 4 for one switch; the integer states; the matrix model of the
    mode algebras and the atoms; the 24 rays with entries 0, 1, -1 (they are the octahedral rays in the proof of
    the two-mode theorem on additive weights, with the rank 15 of their frame relations, from which the linearity
    in clause (iii) follows); the eighteen atoms with no two-valued weight; the family omega_r and the fact that
    it satisfies (P) exactly for 8 r^2 <= 1 (for rational r the same as 8 r^2 < 1), so that states with dyadic
    values reach every dyadic value of square below 8; that the denominator of a pure-state value of the sector is odd (from which the four sector
    points of clause (ii) follow in one line); that over Q a state is a sum of squares (so a mixture of atoms)
    and a non-negative additive weight is a state; the Pell values. WHAT IS ADDED, at its size: (1) the exact
    list of the atoms with coefficients in Z[1/2] on one, two and three or more modes (4, 24, infinitely many)
    and the identification of the 24 with the stored rays; (2) that on two modes no dyadic atom exceeds the
    value 2 at any configuration of dyadic observables, by a complete enumeration; (3) that the three notions
    which coincide over Q (mixtures of atoms, states of (P), weights non-negative on the atoms) are over Z[1/2]
    three sets, each strictly inside the next, with largest values 2, every dyadic value of square below 8,
    and 4, located in the one stored family (for dyadic r: |r| <= 1/4, 8 r^2 < 1, |r| <= 1/2; the weights of a
    mixture are taken in Z[1/2], since with rational weights a mixture of dyadic atoms need not have dyadic
    values, as r = 1/12 shows); (4) the scope: with one spectator mode dyadic atoms exceed 2 and come arbitrarily
    close to the bound, so (2) is a statement about the atoms of the two-mode algebra and not about the ring; and no linear extension of the weight of value 4 to three modes is non-negative on the dyadic atoms there.
    Kill conditions registered before computing: the stored matrix units do not make the dyadic atoms the 24
    rays (did not fire); a dyadic atom of two modes exceeds 2 at the stored settings (did not fire) or at some
    dyadic configuration (did not fire); a dyadic atom exceeds 2 with a spectator mode (FIRED, as expected: 9/4;
    it is clause (iv) and fixes the scope of the title and of clause (ii)); the linear programme for weights
    non-negative on the 24 atoms returns the supremum of the states (did not fire: it returns 4); everything is
    classical and nothing is tied to a stored result (judged not to fire, narrowly: see the next sentences).
    NOVELTY, stated plainly: the mathematics is classical or a finite enumeration. In the vocabulary of quantum
    information the 24 atoms are Peres' 24 rays, which are the real stabiliser states of two qubits (this
    second identification from memory); their
    mixtures are the real stabiliser polytope, and the weights non-negative on them are its polar, a polytope of
    the kind studied in the literature on quantum computation with magic states, which for two qubits has been
    related to a no-signalling polytope (the paper of Okay, Chung and Ipek below). What is new here is only the placement on the series' ring ladder, the
    exact statements at the stored settings and in the stored family, and the scope statement of clause (iv).
    No claim of priority is made for any clause. LITERATURE, with reading level. A. Peres, Two simple proofs of
    the Kochen-Specker theorem, J. Phys. A 24 (1991) L175: the 24 rays; from memory, the reference confirmed
    from the paper named next. M. Waegell and P. K. Aravind, Parity proofs of the Kochen-Specker theorem based on
    the 24 rays of Peres, arXiv:1103.6058: read through a summarising tool, not verbatim: the 24 rays form 24
    bases with each ray in four, the rays and their negatives are the vertices of two dual 24-cells, and they
    contain the 18-ray proofs (attributed there to Kernaghan and to Cabello, Estebaranz and Garcia-Alcaine).
    M. Amy, A. N. Glaudell and N. J. Ross, Number-theoretic characterizations of some restricted Clifford+T
    circuits, Quantum 4 (2020) 252, arXiv:1908.06076: abstract read through a summarising tool: unitary matrices
    over Z[1/2] and three other rings are exactly the circuits over reversible gates with a Hadamard-like gate;
    it cites Kliuchnikov, Maslov and Mosca (2012) for the single-qubit case, not read. C. Okay, H. Y. Chung and
    S. Ipek, Mermin polytopes in quantum computation and foundations, arXiv:2210.10186: abstract and a summary
    read through a summarising tool: it classifies the vertices of two polytopes MP_0 and MP_1 obtained from the
    Mermin square and gives, for two qubits, a decomposition of the polytope of the magic-state literature
    using MP_1 and the no-signalling polytope of the (2,3,2) Bell scenario; the real case and the family
    statement of clause (iii) were not looked for in it. From memory only, not read: the polytopes of Zurel,
    Okay and Raussendorf (2020), to whom the description of that polytope as the trace-one operators
    non-negative on all stabiliser projectors, the polar of the stabiliser polytope, is attributed here; the
    Gottesman-Knill theorem; that the
    orthogonal group over Z[1/2] in size four is the Weyl group of F_4 of order 1152 and that its unit vectors
    are the 24-cell (the Hurwitz units); that the sum of four squares does not represent zero over the 2-adic
    numbers while five squares do, which is the classical reason for the difference between two and three
    modes; Lubotzky, Phillips and Sarnak on rotations from primes 1 modulo 4 (A. Lubotzky, R. Phillips and P. Sarnak, Hecke
    operators and distributing points on the sphere I, Comm. Pure Appl. Math. 39 (1986) S149; from memory, not
    read, and not used: the statement about primes in clause (v) is proved here by a descent); Mordell and Ko on sums of squares of
    integral linear forms (would show that every dyadic state is the restriction of a dyadic atom of enough
    modes; not used, not claimed). Nothing is imported. OVERLAP: synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring states the matrix structure of the Clifford algebras over Z[1/2] in every signature; the preliminary
    lemma here is only for the mode algebras in the stored matrix units. The window rotors of finite order with integer R + rev(R) (orders 1, 2, 3, 4, 6) are in synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third and are not treated here. NOT DONE:
    the largest value of a weight non-negative on the atoms with coefficients in Z[1/N] for odd N; whether every
    dyadic state of two modes is the restriction of a dyadic atom of more modes; the setting with parity-even
    observables and two modes for each party (four modes, so by clause (i) infinitely many dyadic atoms).
    LINKS: uses edges go only to the four results the proofs rest on (the matrix model of the mode algebras,
    the relations of the ladder pairs, the four-square theorem with its consequence for positive matrices, and
    the theorem that non-negative additive weights over Q are states). The stored CHSH bound, the stored circle
    of pure states and the stored result on two-valued weights are cited for their settings, their notation
    and for comparison, and every fact taken from them is re-derived here in a line or two (the square of C,
    the criterion for the family to satisfy (P), the bound for a state, the parity count on the eighteen, the
    sequence of sector vectors); they are in lineage and not under uses, so that this result, in which the
    states of (P) are defined objects and nothing is derived under the premise, does not inherit the premise
    of positivity of values from the first two or the hypotheses of the singularity papers that the third has
    in its past cone. DECISIONS FOR THE MAINTAINER: whether those three should be uses edges all the same;
    whether an assumes edge to the premise of positivity of values is wanted; whether the ladder table of the
    Reading belongs in the primer. The foundation layer reports the completion postulate under this result, as
    for every stored result on weights, through the stored proposition on ladder pairs; no step here uses real
    scalars. Ledger: transport-absent.
---

## formal
\emph{Setting.} $\Cl_{\Q}(\ell,\ell)$ is the algebra of $\ell$ modes: generators $e_{j}, f_{j}$, $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, the adjoint $\dagger$ the linear extension of the inverse on blades, $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = \tfrac12(e_{j} - f_{j}) = v_{j}^{\dagger}$ (\claimref{tower.ladder-pairs-satisfy-car-vectors}), $P_{0} = w_{1}v_{1}\cdots w_{\ell}v_{\ell}$, $s_{I} = v_{i_{1}}\cdots v_{i_{m}}P_{0}$ for $I = \{i_{1} < \dots < i_{m}\}$, and $m$ the stored isomorphism onto $\Mat_{2^{\ell}}(\Q)$, $s_{I}^{\dagger}xs_{J} = m(x)_{IJ}P_{0}$, with $m(x^{\dagger}) = m(x)^{T}$ (\claimref{synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four}(i); for $\ell = 2$, \claimref{synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear}(i), with $s_{0}, \dots, s_{3} = P_{0}, v_{1}P_{0}, v_{2}P_{0}, v_{1}v_{2}P_{0}$). A \emph{projector} is a self-adjoint idempotent; an \emph{atom} is a projector $\Pi_{r} = y_{r}y_{r}^{\dagger}/(r \cdot r)$, $y_{r} = \sum_{I}r_{I}s_{I}$, $r \in \Q^{2^{\ell}}$ nonzero, with matrix $rr^{T}/(r \cdot r)$; its \emph{pure state} is $\omega_{\Pi}(x) = 2^{\ell}\langle\Pi x\rangle_{0}$; an \emph{observable} is an $x$ with $x^{\dagger} = x$, $x^{2} = 1$. An element is \emph{dyadic} if its coefficients on the blades lie in $\Z[\tfrac12]$. A ray of $\Q^{n}$ is written as its primitive integer vector.

\emph{The stored settings and the stored family} (those of \claimref{synthesis.chsh-bound-for-two-subsystems-of-a-clifford-algebra-by-a-rational-certificate}, clauses (iv), (viii), restated): on two modes, $A_{1} = e_{1}$, $A_{2} = p_{1}$, $B_{1} = e_{2}p_{1}$, $B_{2} = p_{2}$ with $p_{j} = f_{j}e_{j}$, $C = A_{1}(B_{1} + B_{2}) + A_{2}(B_{1} - B_{2})$, $K = e_{1}f_{2}$, $P_{K} = \tfrac12(1 + K)$, $C^{\perp} = CB_{1}B_{2}$; then $C^{2} = 8P_{K}$, $KC = C$, and for $r \in \Q$
\[
\omega_{r}(x) = \langle(1 + K)(1 + rC)x\rangle_{0} = 4\langle\rho_{r}x\rangle_{0}, \qquad \rho_{r} = \tfrac12P_{K} + \tfrac{r}{2}C, \qquad \omega_{r}(C) = 8r .
\]
\emph{Three kinds of functional on two modes.} (M) a \emph{mixture of dyadic atoms}: $\sum_{a}t_{a}\omega_{\Pi_{a}}$ with dyadic atoms $\Pi_{a}$ and weights $t_{a} \ge 0$ in $\Z[\tfrac12]$ of sum $1$. (S) a \emph{dyadic state}: a state in the sense of the premise of positivity of values (a $\Q$-linear $\omega$ with $\omega(1) = 1$, $\omega(xx^{\dagger}) \ge 0$, $\omega(x^{\dagger}) = \omega(x)$) with $\omega(x) \in \Z[\tfrac12]$ for every dyadic $x$. The premise is stated over a field; this is the definition used here for the ring $\Z[\tfrac12]$. (W) a \emph{non-negative weight on the dyadic projectors}: a function $\mu$ from the dyadic projectors to $\Q$ with $\mu(E + E') = \mu(E) + \mu(E')$ whenever $EE' = 0$, $\mu(1) = 1$ and $\mu \ge 0$. Every (M) is an (S), and every (S) restricts to a (W). (With rational weights a mixture of dyadic atoms need not be a dyadic state: weights $\tfrac13$, $\tfrac13$, $\tfrac16$, $\tfrac16$ on the four sector atoms of value $\pm 2$ give $\omega_{1/12}$ below, with $\omega_{1/12}(C) = \tfrac23$.)

\emph{Preliminary (proved).} For every $\ell \ge 1$ the matrix of every blade has integer entries, and every matrix unit $s_{I}s_{J}^{\dagger}$ is dyadic. So an element is dyadic exactly when its matrix has entries in $\Z[\tfrac12]$: the dyadic elements of $\Cl_{\Q}(\ell,\ell)$ are a copy of $\Mat_{2^{\ell}}(\Z[\tfrac12])$, with the transpose as adjoint. On two modes the integer combinations of the blades have index $2^{16}$ in $\Mat_{4}(\Z)$ (computed; index $4$ on one mode is stored).
\begin{enumerate}
\item[(i)] \emph{(The atoms with dyadic coefficients; proved, the two finite lists computed.)} $\Pi_{r}$ is dyadic exactly when $r \cdot r$ is a power of $2$ for the primitive integer vector $r$ of the ray. On one mode there are $4$ dyadic atoms, the rays $(1,0), (0,1), (1,1), (1,-1)$. On two modes there are $24$: the rays with entries in $\{0, \pm 1\}$ and $r \cdot r = 1, 2, 4$ ($4 + 12 + 8$ of them). On three or more modes there are infinitely many. On two modes the $24$ dyadic atoms form $24$ contexts (sets of four with pairwise products $0$ and sum $1$), each atom in four of them; the eighteen atoms of \claimref{synthesis.no-two-valued-weights-on-the-atoms-of-two-modes-the-even-subalgebra-admits-them}(i) are among them, with their nine contexts, so no function from the dyadic atoms of two modes to $\{0, 1\}$ sums to $1$ on every context (the parity count of that result, repeated in the proof). The dyadic $u$ with $uu^{\dagger} = 1$ on two modes are a group of order $1152$, and the dyadic observables are $140$ of them.
\item[(ii)] \emph{(Pure states of two modes; proved, by a complete enumeration.)} At the stored settings the $24$ dyadic atoms have $\omega_{\Pi}(C) = 0$ ($4$ atoms), $\pm 1$ ($8$ and $8$), $\pm 2$ ($2$ and $2$). The four of value $\pm 2$ are the dyadic atoms with $K\Pi = \Pi$, and their pairs $(\omega_{\Pi}(C), \omega_{\Pi}(C^{\perp}))$ are the four $(\pm 2, \pm 2)$: they are the pure states $\rho_{X,Y}$ of the sector with $(X, Y) = (\pm 2, \pm 2)$ in the notation of \claimref{synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records}(ii). More generally, for any dyadic observables $A'_{1}, A'_{2}, B'_{1}, B'_{2}$ with $A'_{i}B'_{j} = B'_{j}A'_{i}$ and $C' = A'_{1}(B'_{1} + B'_{2}) + A'_{2}(B'_{1} - B'_{2})$, every dyadic atom has $|\omega_{\Pi}(C')| \le 2$ (all $2{,}364{,}736$ such configurations). So every mixture of dyadic atoms has $|\omega(C')| \le 2$.
\item[(iii)] \emph{(Three notions of state that coincide over $\Q$ are three sets over $\Z[\tfrac12]$, each strictly inside the next; proved.)} In the stored family, for rational $r$:
\begin{itemize}
\item[(a)] $\omega_{r}$ is a mixture of dyadic atoms (M) exactly when $r \in \Z[\tfrac12]$ and $|r| \le \tfrac14$, that is when $\omega_{r}(C)$ is dyadic with $|\omega_{r}(C)| \le 2$; $\rho_{1/4} = \tfrac12\bigl(\Pi_{(0,1,-1,0)} + \Pi_{(1,-1,1,1)}\bigr)$.
\item[(b)] $\omega_{r}$ is a state in the sense of (P) exactly when $8r^{2} \le 1$ (stored, clause (iv) of the bound; re-derived in the proof; for rational $r$ this is $8r^{2} < 1$), by $16\rho_{r} = (2P_{K} + 2rC)^{2} + 4(1 - 8r^{2})P_{K}$; and it is a dyadic state (S) exactly when $r \in \Z[\tfrac12]$ and $8r^{2} < 1$. So the values of dyadic states at the stored settings are all the dyadic numbers of square below $8$; for example $\omega_{5/16}$ is a dyadic state with value $\tfrac52$ and is not a mixture of dyadic atoms, with dyadic or with rational weights.
\item[(c)] $\omega_{r}$ restricts to a non-negative weight on the dyadic projectors (W) exactly when $|r| \le \tfrac12$, that is $|\omega_{r}(C)| \le 4$ (its values on the dyadic projectors are dyadic exactly when $r$ is). At $r = \tfrac12$ it is $\omega_{1/2}(x) = \langle(1 + K + C)x\rangle_{0}$, with weights $0, \tfrac12, 1$ on $14$, $8$, $2$ of the dyadic atoms, values $1, 1, 1, -1$ on $A_{1}B_{1}, A_{1}B_{2}, A_{2}B_{1}, A_{2}B_{2}$ and $\omega_{1/2}(C) = 4$; it is not a state, and it is negative on atoms that are not dyadic: $\omega_{1/2}(\Pi_{(1,0,-1,1)}) = -\tfrac16$.
\end{itemize}
So for dyadic $r$ the three conditions are $|r| \le \tfrac14$, $8r^{2} < 1$ and $|r| \le \tfrac12$. Each bound is the largest for its kind: mixtures of dyadic atoms have $|\omega(C)| \le 2$ by (ii); states have $\omega(C)^{2} < 8$ (stored, re-derived in the proof); and every additive function on the dyadic projectors, with or without the sign condition, is the restriction of exactly one linear functional $L$ with $L(x^{\dagger}) = L(x)$, with $|L(C)| \le 4$ when it is a non-negative weight. Over $\Q$ the three notions are one: a functional is a mixture of atoms with rational coefficients exactly when it is a state of (P) exactly when it restricts to a non-negative additive weight on the projectors (stored; \claimref{synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three}(v), \claimref{synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear}(iv)), and in the family all three hold exactly when $8r^{2} < 1$.
\item[(iv)] \emph{(A spectator mode removes the bound of (ii); proved.)} Read $C$ in $\Cl_{\Q}(3,3)$, where its matrix is two copies of that of two modes. The atom of three modes with ray $(0,2,-1,-1,0,1,-1,0)$, $r \cdot r = 8$, is dyadic and has $\omega_{\Pi}(C) = \tfrac94$. Every dyadic atom of three modes has $\omega_{\Pi}(C)^{2} < 8$, and for every rational $\varepsilon > 0$ there is one with $8 - \omega_{\Pi}(C)^{2} < \varepsilon$. So the bound $2$ of (ii) is a property of the atoms of the two-mode algebra; pure states of a larger algebra with dyadic coefficients are not confined by it. The weight of value $4$ of (iii)(c) does not survive the spectator mode either: every linear functional on $\Cl_{\Q}(3,3)$ that restricts to $\omega_{1/2}$ on the first two modes is negative on at least one of the four dyadic atoms of three modes with rays $(v, \pm w)$, $(w, \pm v)$, $v = (1,0,-1,1)$, $w = (1,0,0,0)$ (their four weights have sum $-\tfrac14$); for $x \mapsto \langle(1 + K + C)x\rangle_{0}$ on $\Cl_{\Q}(3,3)$ each of the four is $-\tfrac1{16}$.
\item[(v)] \emph{(Other denominators; proved, the examples computed.)} Every atom of two modes with $K\Pi = \Pi$ (a pure state of the sector) has $\omega_{\Pi}(C)^{2} + \omega_{\Pi}(C^{\perp})^{2} = 8$. If its coefficients lie in $\Z[\tfrac1N]$ and no prime $p \equiv 1 \pmod 4$ divides $N$, then $\omega_{\Pi}(C) = \pm 2$ and it is one of the four dyadic ones; with $N = 10$ the stored value $\tfrac{14}{5}$ occurs. Outside the sector no such prime is needed: the atom of the ray $(-1,1,-1,0)$, $r \cdot r = 3$, has $\omega_{\Pi}(C) = \tfrac73$, and that of $(-1,1,-2,-1)$, $r \cdot r = 7$, has $\tfrac{17}{7}$.
\end{enumerate}
\emph{Reading (argued).} On the ladder of coefficient rings of the foundation, each row tied to a stored result or to a clause above. $\Z$: the algebra of the orthonormal generators has no projector and no switch, and on one rung the states with integer values on its blades are five (\claimref{synthesis.integer-clifford-algebras-contain-no-switch}, \claimref{synthesis.selector-candidates-on-the-tower-integer-states-parity-deterministic-laws}(i)). $\Z[\tfrac12]$: the switch appears and the mode algebras become full matrix rings (Preliminary); on two modes there are $24$ atoms, already with no two-valued weight (i) and with linear additive weights (iii), while their pure states and mixtures stay at the value $2$ for every dyadic configuration (ii). $\Q$: division; the atoms are all rational rays, mixtures, states and non-negative weights are one notion, the running maxima of the pure-state values of the sector are the stored Pell values, and the supremum $2\sqrt{2}$ is not attained (stored). $\Q(\sqrt{2})$ and $\R$: the value $2\sqrt{2}$ is attained (stored). What the step to $\Z[\tfrac12]$ constrains is the atoms, the unitaries and the pure states of an algebra of at most two modes. It does not constrain the values of states (b), nor the pure states of three or more modes (iv), and non-negativity on the dyadic atoms of two modes does not give the bound on the CHSH value (c): of the three numbers $2$, $2\sqrt{2}$ and $4$, the first and the last are the largest values of (M) and (W) over $\Z[\tfrac12]$ on two modes, and the middle one is the supremum of all three notions over $\Q$. For the premise of positivity of values (\claimref{synthesis.premise-positivity-of-values}) this says two things and derives nothing: that a state is a mixture of pure states is a fact about $\Q$ (four squares) and fails over $\Z[\tfrac12]$; and a derivation of the bound from non-negative weights of records on projectors (Hypothesis (RP) of \claimref{synthesis.under-rp-record-weights-bound-the-chsh-sum-of-correlators-on-two-modes}) must, if it stays within the algebra of two modes, where that hypothesis is stated, use projectors with an odd prime in their denominators, since on the dyadic projectors of two modes alone the value $4$ is allowed. With a spectator mode this is no longer so: by (iv) the dyadic atoms of three modes already exclude every linear extension of the functional of value $4$. Whether non-negativity on the dyadic projectors of three modes gives the bound is not decided here; that it does is argued only, from the dyadic atoms of three modes being infinitely many and coming close to every ray used in (iv).

## technical
The integer Clifford algebra of the foundation has no projector; the first ring in which it has one is $\Z[\tfrac12]$, where the half-vectors form a switch. This result says what that ring holds on the algebra of two modes, where the stored results on the Clauser-Horne-Shimony-Holt combination live. In the stored matrix units the elements with coefficients in $\Z[\tfrac12]$ are exactly the matrices with entries in $\Z[\tfrac12]$. The rank-one projectors among them, the atoms, are finitely many on two modes: a primitive integer vector of $\Q^{4}$ whose square is a power of two has square $1$, $2$ or $4$ (four squares, modulo $8$), which gives $24$ rays, the ones already used in the stored proof on additive weights and containing the stored eighteen that admit no two-valued weight. In five or more coordinates every power of two is represented primitively, so from three modes on the dyadic atoms are infinitely many. On two modes the dyadic unitaries are a finite group of order $1152$, the dyadic observables are $140$, and for every choice of two commuting pairs of them the CHSH value of every dyadic atom is at most $2$; this is a complete enumeration. Three notions that the stored results show to be one over the rationals then come apart, each strictly inside the next. Mixtures of dyadic atoms, with weights in $\Z[\tfrac12]$, stay at $2$. States in the sense of the premise of positivity of values, with dyadic values, reach every dyadic value of square below $8$, as the stored one-parameter family shows. Weights that are non-negative and additive on the dyadic projectors are restrictions of linear functionals, as over the rationals, but they reach the value $4$: the member $\langle(1 + K + C)x\rangle_{0}$ of the stored family is non-negative on all $24$ atoms and has the correlations of the no-signalling table of value $4$; an atom with denominator $3$ gives it a negative weight. In the stored family, for dyadic $r$, the three conditions are $|r| \le \tfrac14$, $8r^{2} < 1$ and $|r| \le \tfrac12$, and over the rationals all three are $8r^{2} < 1$. (The weights of a mixture are taken in $\Z[\tfrac12]$: with rational weights a mixture of dyadic atoms need not have dyadic values.) The bound $2$ is tied to two modes: an atom of three modes with dyadic coefficients has value $\tfrac94$ on the same element, and such atoms come arbitrarily close to $2\sqrt{2}$; and no linear extension of the functional of value $4$ to three modes is non-negative on the dyadic atoms there. In the sector of the stored circle a prime congruent to $1$ modulo $4$ in the denominators is needed to leave the value $2$; outside the sector the prime $3$ is enough ($\tfrac73$). In the vocabulary of quantum information the $24$ atoms are Peres' rays, the real stabiliser states of two qubits, and the polytope of weights non-negative on them is of a kind that the literature relates to no-signalling polytopes; the mathematics is classical or a finite enumeration, and what is recorded here is its place on the series' ladder of rings and the exact statements at the stored settings. Nothing here derives the premise of positivity of values. Transport-absent.

## lay
The series builds its numbers in steps: whole numbers first, then halves, then all fractions, then, by a postulate, the continuum. With whole numbers alone the algebra cannot even ask a yes-or-no question. Halves are the first step at which it can, so it is natural to ask how much of quantum theory is already present with halves, quarters, eighths and so on, and nothing else. For the smallest system on which the famous test of quantum correlations can be run, the answer has three parts. There are exactly $24$ finest (rank-one) yes-or-no questions, and they already show the quantum feature that answers cannot all be fixed in advance. Yet every sharply prepared state built from them gives at most the value $2$ in the correlation test, the value a world of pre-existing answers allows, whatever measurements of the same kind are chosen. That does not make these states classical: the same $24$ questions admit no answers fixed in advance. And the two usual ways of saying what a state is stop agreeing: blurred states whose averages are such fractions reach values as close as one likes to the quantum limit, about $2.83$, while the rule ``no probability of a sharp question is negative'' allows even the value $4$, which quantum theory forbids. With all fractions the three descriptions agree and the limit is the quantum one. The restriction to $2$ is special to the smallest system: add one more unused switch and sharply prepared states built from halves alone exceed $2$ and approach the quantum limit, and the weight that reached the value $4$ cannot be extended to the larger system without giving some sharp question a negative probability. The mathematics is known; what is recorded is where it sits in the series' chain from the bit to the numbers.

## one-liner
Over $\Z[\tfrac12]$ the algebra of two modes is $\Mat_{4}(\Z[\tfrac12])$ with exactly $24$ atoms (rays of square $1, 2, 4$; $4$ on one mode, infinitely many from three), no two-valued weight on them, and CHSH value at most $2$ on every dyadic atom at every dyadic configuration; mixtures of dyadic atoms with dyadic weights, dyadic states of (P) and weights non-negative on the dyadic atoms, one notion over $\Q$, are each strictly inside the next and have largest values $2$, every dyadic value of square below $8$, and $4$ (in the stored family, for dyadic $r$: $|r| \le \tfrac14$, $8r^{2} < 1$, $|r| \le \tfrac12$); a dyadic atom of three modes has value $\tfrac94$.
