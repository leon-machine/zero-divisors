---
id: synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring
kind: claim
version: 1
title: 'Totally singular codes of blades: atoms, corners and the mod-8 clock over the dyadic ring'
status: proved
region: synthesis
subject: clifford-structure
tags: [clifford-classification, idempotents, classical-theorem, finite-models]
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
derivations:
- name: main
  uses:
  - synthesis.signed-directions-and-the-integer-clifford-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_totally_singular_codes_are_the_commuting_square_one_blades_and_give_idempotents
- kind: check
  ref: check.py::check_gauss_sum_over_the_quotient_fixes_dimension_and_kernel_for_all_signatures_to_eight
- kind: check
  ref: check.py::check_corner_of_an_atom_is_cl_zero_d_and_matrix_units_form_a_dyadic_basis
- kind: check
  ref: check.py::check_primitive_needs_an_ordered_field_and_scalar_parts_are_multiples_of_the_atom_weight
- kind: check
  ref: check.py::check_even_codes_of_half_dimension_exist_exactly_at_clock_position_zero_and_the_length_eight_code
lineage:
  motivated_by:
  - synthesis.blade-square-signs-f2-quadratic-form
  - synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional
  - synthesis.integer-clifford-algebras-contain-no-switch
  - synthesis.premise-the-bit
extraction:
  note: >-
    From Leon's survey of 30 November 2026 of cross-links between number theory, geometric algebra and the chain
    from the bit to number (its fifth idea: codes, lattices and theta functions). Not an attack on an open
    problem, and it bears on none. Tests fixed before computing: that with the stored form a totally singular
    code gives commuting blades of square one whose half-sums multiply to idempotents with denominators exactly
    2^m; that every maximal code has the dimension and the corner forced by the stored Gauss sum, in all 44
    signatures with n <= 8; that the eight rows of the table of clause (i) of the stored theorem on weights are
    reproduced; that a doubly-even self-dual code exists at n = 8 and at no other n <= 10 (registered for n <= 12; the enumeration reached n = 10, the general statement being proved). None failed. Size:
    this is classical structure theory restated in the store's terms, and nothing in it is new mathematics.
    Clauses (i) to (v) are the Witt decomposition of a quadratic form over the two-element field applied to
    the blade-square form, with the standard construction of matrix units from a complete system of
    idempotents; the dimension m of clause (iii) is Lounesto's number k = q - r_{q-p} of commuting factors of a
    primitive idempotent (r the Radon-Hurwitz numbers; agreement verified for all signatures with p, q <= 16);
    totally singular subspaces of this form as commuting groups of real orthogonal elements are the starting
    point of Calderbank, Rains, Shor and Sloane; clause (vii) in definite signature is the classical existence
    statement for doubly-even self-dual codes, with the extended Hamming code. What it adds to the store: (a)
    the first half of clause (i) and the corner description are in clause (i) of the stored theorem on weights
    (over an ordered field, for a maximal set of blades), whose values of m and of the corner's dimension are
    only computed there, for eight signatures; here they are proved for every signature from the stored Gauss
    sum. (b) The stored results identify the sign of the Gauss sum with the real, complex or quaternionic type
    by comparing tables with the real classification (the blade-square theorem pins it; the note of the
    signed-directions theorem says the identification is not re-derived); here the type is derived: it is the
    Clifford algebra of what a maximal code leaves over. (c) The ladder note places the classification by
    p - q mod 8 after completion; clause (v) gives the description as matrices over Cl_R(0,d), with m and d fixed
    by n and p - q mod 8, over the first ring that contains one half, with no division beyond that and no
    completion (the size and the type are invariants where the corner does not split, as over a subring of an
    ordered field). What still needs completion: that
    Cl_R(0,1) and Cl_R(0,2) exhaust the further division algebras (the stored Frobenius result). (d) The
    complement of the stored theorem that the integer algebra has no idempotent. Kept out on purpose: the
    lattice of a code, its theta series, MacWilliams' identity and the stored recurrence of the light-ray sea.
    Those parts of the survey idea were found to be textbook material with no stored partner (the stored
    recurrence involves the odd lattice Z^n and no code); they are written up separately as material
    for the primer. Overlap: the result filed alongside on dyadic coefficients on two modes uses, as a
    preliminary lemma with the stored matrix units, the case of the mode algebras of clause (v); neither cites
    the other. Literature. Read on 30 November 2026 (fetched text, in part truncated): R. Ablamowicz, "On
    Clifford algebras and related finite groups and group algebras", arXiv:1610.03583, appendix A (the primitive
    idempotent as a product of k = q - r_{q-p} factors; no form over the two-element field there); A. R.
    Calderbank, E. M. Rains, P. W. Shor and N. J. A. Sloane, "Quantum error correction and orthogonal
    geometry", Phys. Rev. Lett. 78 (1997) 405, arXiv:quant-ph/9605005 (first half); G. Nebe, H.-G. Quebbemann,
    E. M. Rains and N. J. A. Sloane, arXiv:math/0311289 (Gleason's theorem quoted, and the divisibility of the
    length by 8 used as known). From memory, not read: P. Lounesto, Clifford Algebras and Spinors (2001), ch.
    17; F. J. MacWilliams and N. J. A. Sloane, The Theory of Error-Correcting Codes (1977); A. M. Gleason, Actes
    Congr. Internat. Math. Nice 1970; D. Quillen, Math. Ann. 194 (1971) (maximal elementary abelian subgroups of
    extraspecial 2-groups); C. Arf (1941) for quadratic forms in characteristic 2; Ovsienko arXiv:1601.07664 and Elduque and Rodrigo-Escudero arXiv:1801.07002 (credited in the stored
    entities, where they were read). Decisions for the maintainer: whether this result is given the edge
    founded_on to the premise of superposition over the integers, as the two results it continues have; whether
    the "computed" table of clause (i) of the theorem on weights and the type comparison of the blade-square
    theorem are re-pointed to this result; whether step 6 of the ladder note is amended. Ledger:
    transport-absent. Version 1 as amended after review (30 November 2026), wording only, no clause changed in
    substance: the parity step of the proof of (vii) for p - q = 2, 6 corrected; clause (v) and the levels that
    repeat it say that Cl_R(p,q) is the matrix ring over Cl_R(0,d) with m and d fixed by n and p - q mod 8, and
    that size and type are invariants only where the corner does not split; the splitting of Cl(0,2) over
    finite fields of odd characteristic added (the count of twelve idempotents over Z/3 is in the check); the
    lay level and the one-liner qualified. The description of Clifford algebras over a commutative ring in
    which 2 is invertible as matrix rings (Cl(p+1,q+1) = M_2(Cl(p,q)) and its consequences) is classical and
    is not new here: M.-A. Knus, Quadratic and Hermitian Forms over Rings (1991), and A. J. Hahn, Quadratic
    Algebras, Clifford Algebras, and Arithmetic Witt Groups (1994), both from memory, not read. The
    enumerations that the check runs by greedy growth for n = 7, 8 (maximal codes and maximal codes of even
    sets) were redone exhaustively, over every totally singular code of all 44 signatures with n <= 8, by
    independent code in review, with the same results; of math/0311289 only the passages quoted above were
    read by the author and only the abstract in review.
---

## formal
Let $n = p + q \ge 1$, let $R$ be a commutative ring in which $2$ is invertible (the smallest is the dyadic ring $\Z[\tfrac12]$, which maps to every such ring), and let $\Cl_{R}(p,q)$ be the algebra of Theorem \claimref{synthesis.signed-directions-and-the-integer-clifford-algebra}(vii): free over $R$ on the blades $e_{S}$, $S \subseteq \{1, \dots, n\}$, with $e_{S}e_{T} = \pm e_{S \triangle T}$, $e_{S}^{2} = (-1)^{q(S)}$ and $e_{S}e_{T} = (-1)^{b(S,T)}e_{T}e_{S}$, where
\[
q(S) = \binom{|S|}{2} + |S \cap N|, \qquad b(S,T) = |S|\,|T| + |S \cap T| \pmod 2
\]
are the quadratic form over $\mathbb{F}_{2}$ and its polar form of clause (ii) there, $N$ the set of directions of square $-1$. Write $G = \sum_{S}(-1)^{q(S)} = \sum_{S}e_{S}^{2}$ for the Gauss sum, whose values are those of clause (viii) there, $z = \{1, \dots, n\}$ for the index set of the pseudoscalar, and $\rad b$ for the radical of $b$ ($\{\emptyset\}$ for $n$ even, $\{\emptyset, z\}$ for $n$ odd, clause (iii) there). A \emph{code} is a linear subspace $C$ of $\mathbb{F}_{2}^{n}$ (subsets under symmetric difference). It is \emph{totally singular} if $q$ vanishes on it, and \emph{maximal} if no totally singular code properly contains it. Put $C^{\perp} = \{T : b(T,S) = 0 \text{ for all } S \in C\}$. An idempotent is \emph{primitive} if it is nonzero and is not the sum of two nonzero idempotents whose products in both orders vanish. Every clause below is proved; two counts in (vii), marked so, are computed by enumeration.
\begin{enumerate}
\item[(i)] \emph{(Codes are the commuting sets of blades of square one.)} A code $C$ is totally singular if and only if $e_{S}^{2} = 1$ for every $S \in C$, and then $e_{S}e_{T} = e_{T}e_{S}$ for all $S, T \in C$. Conversely, a set of index sets that contains $\emptyset$, is closed under $\triangle$ and whose blades all square to $1$ is a totally singular code. For a totally singular code of dimension $m$ with basis $S_{1}, \dots, S_{m}$, $b_{k} = e_{S_{k}}$, and signs $\chi \in \{1, -1\}^{m}$ put
\[
\Pi_{\chi} = \prod_{k = 1}^{m}\tfrac12(1 + \chi_{k}b_{k}) = 2^{-m}\sum_{S \in C}\pm e_{S} .
\]
The $2^{m}$ elements $\Pi_{\chi}$ lie in $\Cl_{\Z[1/2]}(p,q)$, are idempotent, satisfy $\Pi_{\chi}\Pi_{\chi'} = 0$ for $\chi \ne \chi'$ and $\sum_{\chi}\Pi_{\chi} = 1$. Each has exactly $2^{m}$ nonzero coefficients, all equal to $\pm 2^{-m}$; so for $m \ge 1$ none lies in $\Cl_{\Z}(p,q)$, which has no idempotent other than $0$ and $1$ (Theorem \claimref{synthesis.integer-clifford-algebras-contain-no-switch}(i)). They are called the idempotents of $C$.
\item[(ii)] \emph{(The coset lemma.)} Let $C$ be totally singular. Then $C \subseteq C^{\perp}$, $q$ is constant on the cosets of $C$ in $C^{\perp}$ and so defines a quadratic form $\bar q$ on $C^{\perp}/C$, and
\[
G = \sum_{T \in C^{\perp}}(-1)^{q(T)} = |C|\sum_{\bar T \in C^{\perp}/C}(-1)^{\bar q(\bar T)}, \qquad \dim C^{\perp} = n - \dim C + \dim(C \cap \rad b) .
\]
The same holds, with the same proof, for a quadratic form on any finite-dimensional vector space over $\mathbb{F}_{2}$ in place of $(\mathbb{F}_{2}^{n}, q)$.
\item[(iii)] \emph{(Maximal codes: the Gauss sum fixes the dimension and what is left over.)} A totally singular code $C$ of dimension $m$ is maximal if and only if $\bar q(\bar T) = 1$ for every $\bar T \ne 0$. Then $d = \dim C^{\perp}/C$ is $0$, $1$ or $2$, the form $\bar q$ is the form of blade squares of $\Cl(0,d)$, and $G = 2^{m}$, $0$, $-2^{m+1}$ for $d = 0, 1, 2$. Consequently the sign of $G$ decides $d$, and with the values of $G$ of the theorem above every maximal code of $\Cl(p,q)$ has
\begin{center}
\begin{tabular}{c|ccccc}
$p - q \bmod 8$ & $0, 2$ & $4, 6$ & $1$ & $5$ & $3, 7$ \\ \hline
$G$ & $2^{n/2}$ & $-2^{n/2}$ & $2^{(n+1)/2}$ & $-2^{(n+1)/2}$ & $0$ \\
$m$ & $n/2$ & $n/2 - 1$ & $(n+1)/2$ & $(n-1)/2$ & $(n-1)/2$ \\
$d$ & $0$ & $2$ & $0$ & $2$ & $1$ \\
$C \cap \rad b$ & $\{\emptyset\}$ & $\{\emptyset\}$ & $\{\emptyset, z\}$ & $\{\emptyset, z\}$ & $\{\emptyset\}$
\end{tabular}
\end{center}
so that $n = 2m + d - \dim(C \cap \rad b)$. In particular all maximal codes of one signature have the same dimension, and a totally singular code of dimension $n/2$ exists if and only if $G = 2^{n/2}$, that is, if and only if $p - q \equiv 0$ or $2 \pmod 8$.
\item[(iv)] \emph{(The corner.)} Let $C$ be totally singular and $\Pi$ one of its idempotents. Then $\Pi e_{T}\Pi = e_{T}\Pi$ for $T \in C^{\perp}$ and $\Pi e_{T}\Pi = 0$ otherwise, $e_{S}\Pi = \pm\Pi$ for $S \in C$, and the corner $\Pi\Cl_{R}(p,q)\Pi$ is a free $R$-module with basis the $e_{T}\Pi$, $T$ running over representatives of $C^{\perp}/C$, with $(e_{T}\Pi)^{2} = (-1)^{\bar q(\bar T)}\Pi$ and $(e_{T}\Pi)(e_{T'}\Pi) = (-1)^{b(T,T')}(e_{T'}\Pi)(e_{T}\Pi)$. If $C$ is not maximal, then for $T \in C^{\perp} \setminus C$ with $q(T) = 0$ the element $\tfrac12(1 + e_{T})\Pi$ is an idempotent of the corner other than $0$ and $\Pi$, and $\Pi$ is not primitive. If $C$ is maximal, the corner is isomorphic as an $R$-algebra to $\Cl_{R}(0,d)$: to $R$, to $R \oplus Rj$ with $j^{2} = -1$, or to the quaternion ring $\Cl_{R}(0,2)$. If moreover $R$ is a subring of an ordered field (for example $\Z[\tfrac12]$, $\Q$ or $\R$), then $\Cl_{R}(0,d)$ has no idempotent other than $0$ and $1$, so over such a ring an idempotent of a totally singular code is primitive exactly when the code is maximal. The order hypothesis cannot be dropped: over $\Z/5$, where $2^{2} = -1$, the algebra $\Cl(0,1)$ has the idempotent $3 + e_{1} = \tfrac12(1 + 2e_{1})$, while its maximal code is $\{\emptyset\}$ with $\Pi = 1$; and $\Cl(0,2)$ has such idempotents over every finite field of odd characteristic, over $\Z/3$ for instance $2 + 2e_{1} + 2e_{2}$, although $-1$ is not a square there.
\item[(v)] \emph{(Matrix units; the type and the size over the dyadic ring.)} Let $C$ be maximal. For every blade, $e_{T}\Pi_{\chi}e_{T}^{-1} = \Pi_{\chi'}$ with $\chi'_{k} = (-1)^{b(T,S_{k})}\chi_{k}$. If $C \cap \rad b = \{\emptyset\}$ the blades permute the $2^{m}$ idempotents of $C$ transitively. If $z \in C$ and $n$ is odd, there are two orbits of $2^{m-1}$ idempotents, those with $e_{z}\Pi = \Pi$ and those with $e_{z}\Pi = -\Pi$, and $\tfrac12(1 \pm e_{z})$ are central idempotents. Fix $\Pi_{0}$, let $\mathcal{O}$ be its orbit, and choose for each $\sigma \in \mathcal{O}$ a blade $g_{\sigma}$ with $g_{\sigma}\Pi_{0}g_{\sigma}^{-1} = \Pi_{\sigma}$. Then
\[
(c_{\sigma\tau})_{\sigma,\tau \in \mathcal{O}} \longmapsto \sum_{\sigma,\tau}g_{\sigma}\,c_{\sigma\tau}\,g_{\tau}^{-1}, \qquad c_{\sigma\tau} \in \Pi_{0}\Cl_{R}(p,q)\Pi_{0},
\]
is an isomorphism of $R$-algebras from the matrices over the corner onto $\Cl_{R}(p,q)$ (one orbit), or onto the summand $\tfrac12(1 \pm e_{z})\Cl_{R}(p,q)$ that contains $\Pi_{0}$ (two orbits). Hence, with $m$ and $d$ of the table,
\[
\Cl_{R}(p,q) \cong \Mat_{2^{m}}\bigl(\Cl_{R}(0,d)\bigr) \ \ (p - q \equiv 0, 2, 3, 4, 6, 7), \qquad \Cl_{R}(p,q) \cong \Mat_{2^{m-1}}\bigl(\Cl_{R}(0,d)\bigr) \oplus \Mat_{2^{m-1}}\bigl(\Cl_{R}(0,d)\bigr) \ \ (p - q \equiv 1, 5 \bmod 8) .
\]
So over $\Z[\tfrac12]$, and over every commutative ring that contains $\tfrac12$, $\Cl_{R}(p,q)$ is $\Mat_{2^{m}}(\Cl_{R}(0,d))$, or two copies of $\Mat_{2^{m-1}}(\Cl_{R}(0,d))$, with $m$ and $d$ fixed by $n$ and $p - q \bmod 8$, and $d$ is read from the sign of the Gauss sum: $d = 0$ for $G > 0$, $d = 1$ for $G = 0$, $d = 2$ for $G < 0$. The size $2^{m}$ and the ring $\Cl_{R}(0,d)$ are invariants of the algebra only where $\Cl_{R}(0,d)$ has no idempotent other than $0$ and $1$, as over a subring of an ordered field by (iv); where it splits the same algebra has other descriptions of this kind (for $d = 1$ over $\Z/5$, two copies of the matrices over $\Z/5$; for $d = 2$ over $\Z/3$, matrices of twice the size over $\Z/3$). For $R = \R$ this is the table of Theorem \claimref{std-algebra.periodicity}, which is not used: the derivation uses only the blade products, the forms $q$ and $b$ and the values of $G$, and neither the real classification, nor a law of inertia, nor periodicity, nor any division beyond $\tfrac12$.
\item[(vi)] \emph{(Scalar parts of idempotents.)} Let $K$ be an ordered field and $E$ an idempotent of $\Cl_{K}(p,q)$. Then $\langle E\rangle_{0} = r/2^{m}$ for an integer $r$ with $0 \le r \le 2^{m}$, $m$ as in the table, and $r = 0$ only for $E = 0$. The idempotents of a maximal code have $r = 1$, and every idempotent with $r = 1$ is primitive. In particular $2^{m}$ nonzero idempotents with pairwise vanishing products and sum $1$ all have scalar part $2^{-m}$.
\item[(vii)] \emph{(Codes of even blades: clock position zero.)} Let $\mathcal{E}$ be the even sets, so that the blades of a code inside $\mathcal{E}$ lie in the even subalgebra. The Gauss sum of $q$ over $\mathcal{E}$ is $\tfrac12\bigl(G_{(p,q)} + G_{(q,p)}\bigr)$, and the maximal totally singular codes inside $\mathcal{E}$ have dimension $n/2$ for $p - q \equiv 0$, $n/2 - 1$ for $p - q \equiv 2, 4, 6$, $(n-1)/2$ for $p - q \equiv \pm 1$ and $(n-3)/2$ for $p - q \equiv \pm 3 \pmod 8$. So a totally singular code of dimension $n/2$ made of even blades exists if and only if $p - q \equiv 0 \pmod 8$; at $p - q \equiv 2$ the codes of dimension $n/2$ of (iii) all contain odd blades. In the definite signatures $(n,0)$ and $(0,n)$, $q(S) = |S|/2 \bmod 2$ and $b(S,T) = |S \cap T| \bmod 2$ on even sets, so the totally singular codes inside $\mathcal{E}$ are the doubly-even codes of coding theory, those of dimension $n/2$ are the doubly-even self-dual codes, and these exist exactly when $8$ divides $n$ (the classical condition). In the split signature $(\ell,\ell)$ with pairs $e_{k}$, $f_{k}$ the index sets of the mode parities $f_{k}e_{k}$ span such a code. For $n = 8$ the code spanned by $\{1,2,3,4\}$, $\{1,2,5,6\}$, $\{1,3,5,7\}$ and $z$ (the extended Hamming code: fourteen sets of four elements, $\emptyset$ and $z$) is one: in $\Cl_{\Z[1/2]}(8,0)$ its sixteen idempotents have coefficients $\pm\tfrac1{16}$, eight satisfy $e_{z}\Pi = \Pi$ and eight $e_{z}\Pi = -\Pi$, each corner is $\Z[\tfrac12]\Pi$, and $\Cl_{\Z[1/2]}(8,0) \cong \Mat_{16}(\Z[\tfrac12])$ by (v). Computed: $\Cl(8,0)$ has $270$ maximal codes, of which exactly $30$ consist of even blades.
\end{enumerate}
\emph{Size and scope.} This is the classical structure theory of quadratic forms over $\mathbb{F}_{2}$ and of complete systems of idempotents, restated for the stored form of blade squares; the dimension $m$ is the number of commuting factors in the known description of a primitive idempotent of a real Clifford algebra. Its content for the series is the links it proves between stored results: the values of $m$ and of the corner's dimension that clause (i) of Theorem \claimref{synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional} computes for eight signatures hold in every signature and follow from the Gauss sum (over an ordered field the idempotents of a maximal code are the atoms $\Pi_{\chi}$ of that clause); the type, which Theorem \claimref{synthesis.blade-square-signs-f2-quadratic-form}(iv) reads off by comparison with the real classification, is derived; and the description of $\Cl_{R}(p,q)$ by $p - q \bmod 8$ as matrices over $\Cl_{R}(0,d)$ is available at the first ring containing $\tfrac12$ (it is the classification, with invariant size and type, over the subrings of ordered fields). It bears on no open problem. It says nothing about lattices, theta functions or the recurrence of the light-ray sea. \emph{Reading (argued).} On the ladder from the bit, the integer algebra has the reversible directions but no idempotent; one halving gives, in every signature at once, complete systems of $2^{m}$ idempotents, the matrix units and the clock. What the later steps add is not the clock: division gives inverses of vectors, and completion is what makes $\Cl_{R}(0,1)$ and $\Cl_{R}(0,2)$ the only further division algebras.

## technical
A set of blades that commute, square to $+1$ and is closed under products is the same thing as a linear code over the two-element field on which the stored form of blade squares vanishes; the commutation comes for free, because the form's polar form is the commutator. With one half available, the products of the $\tfrac12(1 \pm b_{k})$ over a basis of the code are $2^{m}$ idempotents with pairwise vanishing products and sum $1$, each with coefficients $\pm 2^{-m}$ on the code's blades. Summing the blade squares over the cosets of a code shows that the Gauss sum of the whole algebra is the size of the code times the Gauss sum of the quotient $C^{\perp}/C$. When the code cannot be enlarged the quotient has no blade of square $+1$ left, which forces its dimension to be $0$, $1$ or $2$ with Gauss sum $1$, $0$ or $-2$: it is the form of $\Cl(0,0)$, $\Cl(0,1)$ or $\Cl(0,2)$. So the stored values of the Gauss sum give, for every signature, the dimension $m$ of every maximal code and the algebra left in the corner of each of its idempotents; and since blades conjugate these idempotents into one another, the whole algebra is the $2^{m} \times 2^{m}$ matrices over that corner, or two copies with $2^{m-1}$ when the pseudoscalar belongs to the code. This description holds over the dyadic ring and every ring containing it, with $m$ and $d$ fixed by $n$ and $p - q \bmod 8$ and $d$ read from the sign of the Gauss sum; over a subring of an ordered field, where the corner has no idempotent of its own, it is the classification by $p - q \bmod 8$, with the matrix size and the type invariants of the algebra. Whether the idempotents are primitive depends on the ring: over a subring of an ordered field they are, exactly for maximal codes, while over a ring with a square root of $-1$ the corner $\Cl(0,1)$ splits, and over every finite field of odd characteristic $\Cl(0,2)$ splits ($\Z/3$: twelve idempotents other than $0$ and $1$, although $-1$ is not a square there), so the order hypothesis is not only about a square root of $-1$; where the corner splits, the matrix size and the type are not invariants. Over an ordered field every idempotent, of code form or not, has scalar part a multiple of $2^{-m}$, because the scalar part is the normalised trace of left multiplication.

The number $m$ is the Witt index of the form of blade squares over $\mathbb{F}_{2}$. It is not the Witt index $\min(p,q)$ of the real form $Q$ that counts mode pairs made of vectors (Theorem \claimref{tower.witt-index-quantum-capacity}): $m \ge \min(p,q)$, with $m = 4$ against $0$ in $\Cl(8,0)$. Restricting to even blades gives the classical codes: a code of half dimension made of even blades exists exactly at clock position $0$; in definite signature these are the doubly-even self-dual codes, which is why their length is a multiple of $8$, and at length $8$ the extended Hamming code gives sixteen primitive idempotents of $\Cl(8,0)$ with coefficients $\pm\tfrac1{16}$.

## lay
In the algebra of directions every product of basic directions squares to plus or minus one. Pick a family of such products that all square to plus one and can be multiplied together without leaving the family: written as on-off patterns, the family is an error-correcting code of the kind used in digital communication, and its members automatically commute. Once halves are allowed, each such code slices the algebra into equal independent pieces, and when the code is as large as it can be the pieces cannot be cut further using ordinary fractions (in some other number systems they can). A single number already stored in the graph, the sum of all the squares, says how large the largest codes are and what is left inside each piece: ordinary numbers, numbers with one square root of minus one, or quaternions. That recovers the eightfold pattern of these algebras using only whole numbers and one halving. The best-known small code, the Hamming code on eight bits, appears as four products of four directions in eight dimensions. All of this is classical mathematics restated in the series' terms; what is new for the graph is that results it held separately are now derived from one another.

## one-liner
(Classical structure theory, restated.) For the stored form $q$ of blade squares, a code $C \subseteq \mathbb{F}_{2}^{n}$ with $q|_{C} = 0$ is a set of commuting blades of square one, giving $2^{m}$ orthogonal idempotents with coefficients $\pm 2^{-m}$; the Gauss sum is $|C|$ times that of $C^{\perp}/C$, so for maximal $C$ it fixes $m$ and the corner $\Cl_{R}(0,d)$, $d \in \{0,1,2\}$, and $\Cl_{R}(p,q)$ is $\Mat_{2^{m}}(\Cl_{R}(0,d))$ or two copies of $\Mat_{2^{m-1}}(\Cl_{R}(0,d))$ over every ring containing $\tfrac12$, with $m$ and $d$ fixed by $n$ and $p - q \bmod 8$: the clock derived from the stored Gauss sum without the real classification (the type and the size being invariants over subrings of ordered fields), with a half-dimensional code of even blades exactly at position $0$ (the extended Hamming code in $\Cl(8,0)$).
