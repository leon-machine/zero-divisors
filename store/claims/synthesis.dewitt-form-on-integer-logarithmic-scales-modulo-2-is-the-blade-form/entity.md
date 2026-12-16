---
id: synthesis.dewitt-form-on-integer-logarithmic-scales-modulo-2-is-the-blade-form
kind: claim
version: 1
title: 'The DeWitt form on integer logarithmic scales modulo 2 and the blade form'
status: proved
region: synthesis
subject: clifford-structure
tags: [kasner, clifford-classification, grading-and-parity, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-15-overextension
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-15-overextension
review: draft
derivations:
- name: main
  uses:
  - synthesis.blade-square-signs-f2-quadratic-form@3
  - synthesis.signed-directions-and-the-integer-clifford-algebra@2
  - synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue@3
  - synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_dewitt_form_is_minus_twice_e2_and_reduces_to_the_blade_form
- kind: check
  ref: check.py::check_reflections_in_roots_act_on_blades_as_conjugations
- kind: check
  ref: check.py::check_stored_law_is_the_identity_modulo_two_and_the_axes_fix_the_map
- kind: check
  ref: check.py::check_what_the_identity_does_not_say
- kind: check
  ref: check.py::check_wall_vectors_in_three_to_ten_dimensions
lineage:
  motivated_by:
  - synthesis.blade-square-signs-f2-quadratic-form
  - synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue
  - synthesis.bkl-bounces-no-framewise-invariant
  - synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model
extraction:
  open_problem: op.generic-weighted-limit
  note: >-
    Filed as a scope result on the proposal that the integer lattice of the bounces of a homogeneous vacuum
    approach, read modulo 2, is "the algebra of space": the lattice modulo 2 has the invariants of the stored
    blade form of Cl(3,0). Tested: is there a map from classes to blades
    fixed by the structure and compatible with the reflections, or only an equality of three invariants; and
    is the equality forced by a general fact. Outcome: both. There is one map compatible with the
    permutations of the axes, and it is compatible with every reflection (clauses (ii), (iii)); and the
    equality is the identity G(x, x) = -2 e_2(x) (clause (i)), which holds in every dimension and names no wall, so the
    match is no evidence about the bounces. Clause (iv) records what the identity does not say: the form does
    not tell Cl(3,0) from Cl(1,2) and is not the blade form of Cl(2,1), the Clifford algebra of the space of
    logarithmic scales with the form Q = G/2; 28 of the 64 quadratic forms on three bits are in its class; the
    lattices of the three curvature forms alone, of the orthonormal frame, and of two curvature forms with
    one exchange give a different form; and the stored Maxwell form on the same hyperplane has the same
    reflection and a dual vector with G(x, x) = 1/2, so the reflections alone do not single out the lattice.
    The lattice itself is not chosen: it is fixed by the three Taub lines up to scale (clause (i) of the
    result on the bounces and the relabellings filed alongside,
    synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model,
    pinned here), so the integers come from the axes; the sublattices and the Maxwell vector of clause (iv)
    are other things that can be read on it, and on them the agreement is lost. The stored
    law itself (the reflection in a) is the identity modulo 2, clause (iii)(b) of that result, cited here and
    not restated as new: the only map with dynamics in it is invisible
    in this reduction, and what acts are the relabellings of the axes. In the stored homogeneous diagonal
    class the exchanges of axes are relabellings and carry no potential; they are walls only in the
    non-diagonal class (the stored criterion of
    synthesis.nondiagonal-kasner-residue-weighted-shear), for which the store has no reflection law.
    Clause (v): the linear forms 2 beta_1 + beta_2 + ... + beta_{d-2} and beta_{i+1} - beta_i are the wall
    forms that the literature on cosmological billiards gives for the vacuum field in d spatial dimensions
    (Damour, Henneaux and Nicolai, Class. Quantum Grav. 20 (2003) R145; from memory, not read for this, not
    derived here): this is the hypothesis (W_d). The clause itself is arithmetic about these vectors and
    does not depend on it; only the sentence "the lattice of the walls is Z^d" does.
    Known mathematics, restated in the store's terms; nothing in it is new. The sign (-1)^{G(x,x)/2} on an even
    lattice and the central extension it defines are the standard construction of Frenkel and Kac (Invent.
    Math. 62 (1980)) and Frenkel, Lepowsky and Meurman (Vertex Operator Algebras and the Monster,
    1988). The assignment of a blade of square -1 to each root, anticommuting for roots of odd product,
    and the action of a reflection by the exponential of a quarter turn of that blade, is of the kind studied
    as generalized spin representations of the maximal compact subalgebras of Kac-Moody algebras
    (de Buyl, Henneaux and Paulot 2005; Damour, Kleinschmidt and Nicolai 2005, 2006; Hainke, Koehl and Levy,
    Muenster J. Math. 8 (2015) 181, of which the introduction was read in the maintainer's session; Ghatei,
    Horn, Koehl and Weiss 2017). All of these are cited from memory and, apart from that introduction, none
    was read for this result; none is used in the proof, which is the two identities of clauses (i) and (ii).
    The word root is used here for every integer vector with Q = 1 or Q = -1, which is wider than the usage of
    that literature.
    Searches of the stored levels made before filing, each with no entity relating the DeWitt form to the
    blade form: "DeWitt" (three entities, one on the logarithmic scales, the wall-matter result), "root
    lattice", "Weyl group", "Coxeter", "generalized spin", "Frenkel", "elementary symmetric" together with
    "blade", "lattice" together with "Kasner".
    Transport-absent: no completion and no reciprocal enters; the statement is arithmetic of one quadratic
    form on the integer points and the stored classification of blade squares. What is new to the store is
    the identity between two stored forms and the list of what it does not say. Normalisation: Q = G/2 = -C,
    so that the reflection in a is the action of a vector of square 1 and the form on the lattice is
    integer-valued and primitive; with G itself as the square the same reduction reads G(x, x)/2 modulo 2 on an
    even lattice with roots of square 2. Notation: the stored BKL
    results write W for the vector space of the space-time algebra; the space of velocities of the logarithmic
    scales is not given that letter here. In the result filed alongside the axes are t_l, the lattice is L and
    the vector m of clause (iv)(b) is its e. The past cone holds the indifference premise of the series
    (scrambling.indifference-structural-premise-series) through the wall-counterterm remark of
    synthesis.bkl-bounces-no-framewise-invariant (iii); no clause used here depends on it.
---

## formal
Let $d \ge 2$. Let $\Lambda = \Z^{d}$, the integer points of the space $\R^{d}$ of velocities of the logarithmic scales, with basis the axes $\varepsilon_{1}, \dots, \varepsilon_{d}$, carry the symmetric form $G(x, y) = \sum_{i}x_{i}y_{i} - (\sum_{i}x_{i})(\sum_{i}y_{i})$, and write $Q(x) = \tfrac12 G(x, x)$, so that in the Clifford algebra of $(\R^{d}, Q)$ the square of a vector is $Q(x)$ and $xy + yx = G(x, y)$. For $d = 3$, $G$ is the DeWitt form on the velocities of the logarithmic scales of Theorem \claimref{synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue} and $Q = -C$ for its constraint function $C$; this is the setting of Theorem \claimref{synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model}, whose axes $t_{l}$, lattice $L$ and reflection $s_{1}$ are $\varepsilon_{l}$, $\Lambda$ and $s_{a}$ here. The inverse of $G$ on linear forms is $G^{-1}(\xi, \eta) = \sum_{i}\xi_{i}\eta_{i} - \tfrac{1}{d-1}(\sum_{i}\xi_{i})(\sum_{i}\eta_{i})$, and $\xi^{\sharp} = G^{-1}(\xi, \cdot)$ is the vector with $G(\xi^{\sharp}, x) = \xi(x)$; $\beta_{1}, \dots, \beta_{d}$ are the coordinate forms ($\alpha_{1}, \alpha_{2}, \alpha_{3}$ in that Theorem). Let $e_{1}, \dots, e_{d}$ be orthonormal generators of $\Cl(d,0)$, $e_{S}$ the blades, and $q(S) = \binom{|S|}{2}$, $b(S,T) = |S|\,|T| + |S \cap T|$ modulo $2$ the quadratic form of the blade squares and its polar form (Theorem \claimref{synthesis.blade-square-signs-f2-quadratic-form}). For $x \in \Lambda$ let $S(x) = \{i : x_{i} \text{ odd}\}$. An $r \in \Lambda$ with $Q(r) = 1$ or $Q(r) = -1$ is called a \emph{root} here (the word is used for both signs), and $s_{r}(x) = x - G(x, r)\,r/Q(r)$ is the reflection in it, the action $x \mapsto -r x r^{-1}$ of the vector $r$ as a versor.
\begin{enumerate}
\item[(i)] \emph{(The identity.)} $Q(x) = -e_{2}(x)$ with $e_{2}(x) = \sum_{i < j}x_{i}x_{j}$, that is $G(x, x) = -2e_{2}(x)$. Hence $Q$ is integer-valued on $\Lambda$, every axis is null, and modulo $2$
\[
Q(x) \equiv q(S(x)), \qquad G(x, y) \equiv b(S(x), S(y)) .
\]
So $x \mapsto S(x)$ induces an isometry of $(\Lambda/2\Lambda,\ Q \bmod 2)$ onto the blade form $(\mathbb{F}_{2}^{d}, q)$ of $\Cl(d,0)$, commuting with the permutations of the axes, and $e_{S(x)}^{2} = (-1)^{Q(x)}$.
\item[(ii)] \emph{(Reflections.)} Let $r$ be a root and $R = S(r)$. Then $s_{r}$ maps $\Lambda$ to itself, $e_{R}^{2} = -1$, the map $c_{R}(y) = \tfrac12(1 + e_{R})\,y\,(1 - e_{R})$ is the inner automorphism of $\Cl(d,0)$ by $1 + e_{R}$, and $e_{S(s_{r}(x))} = \pm c_{R}(e_{S(x)})$ for every $x \in \Lambda$. For $r = \varepsilon_{i} - \varepsilon_{j}$, $i < j$, $s_{r}$ exchanges the axes $i$ and $j$ and $c_{R}$ is the quarter turn $e_{i} \mapsto -e_{j}$, $e_{j} \mapsto e_{i}$ of their plane.
\item[(iii)] \emph{($d = 3$: the stored law.)} $a = (2\alpha_{1})^{\sharp} = (1, -1, -1)$ is a root, $Q(a) = 1$, and $s_{a}(x) = (-x_{1},\ x_{2} + 2x_{1},\ x_{3} + 2x_{1})$ is the reflection $R_{\omega}$ of clause (ii) of Theorem \claimref{synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue} for $\omega = 2\alpha_{1}$: the BKL law is $s_{a}$ followed by the normalisation $\sum_{i}p_{i} = 1$. The bounce $s_{a}$ is the identity on $\Lambda/2\Lambda$ (Theorem \claimref{synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model}, clause (iii)(b)); its class is the radical, $S(a) = \{1, 2, 3\}$, and its blade is the pseudoscalar $e_{1}e_{2}e_{3}$, which is central, so that $c_{\{1,2,3\}}$ is the identity. The three axes (the Taub points $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ of the Kasner circle, null for $G$) are exactly the nonzero classes with $q = 0$. The isometry group of $q$ is the six permutations of the axes; it is the image in $\mathrm{GL}(\Lambda/2\Lambda)$ of the group generated by $s_{a}$ and the exchanges (the same clause of that Theorem: the permutations act faithfully and the bounces trivially); and $S$ is the only isometry of $\Lambda/2\Lambda$ onto the blade form that commutes with the permutations of the axes. The blades of the roots $a$, $\varepsilon_{2} - \varepsilon_{1}$, $\varepsilon_{3} - \varepsilon_{2}$ are $e_{1}e_{2}e_{3}$, $e_{1}e_{2}$, $e_{2}e_{3}$, each of square $-1$; they generate the group $\{\pm e_{S}\}$ of order $16$, the group of signed directions of Theorem \claimref{synthesis.signed-directions-and-the-integer-clifford-algebra} for $n = 3$ with every direction of square $1$. Any three vectors whose classes span $\Lambda/2\Lambda$ give the same group, and the group does not fix the signature (the generators of $\Cl(1,2)$ give an isomorphic one), so this is no statement about the walls.
\item[(iv)] \emph{(What the identity does not say.)}
(a) Clauses (i) and (ii) hold for every $d \ge 2$ and refer to no wall: the agreement of the invariants of $\Lambda/2\Lambda$ with those of the blade form of $\Cl(d,0)$ is the identity $Q = -e_{2}$ in every dimension.
(b) The form $q$ is equivalent to the blade form of $\Cl(1,2)$ and not to that of $\Cl(2,1)$, although $\Cl(2,1)$ is the Clifford algebra of $(\R^{3}, Q)$: $m = (-1, 1, 1)$, $e_{+} = (0, -1, 1)$, $e_{-} = (0, 1, 1)$ are orthogonal with $Q = 1, 1, -1$. Under $S$ the null axes go to the unit vectors $e_{i}$: $S$ is not the reduction of an isometry of $(\R^{3}, Q)$ into the vectors of $\Cl(3,0)$, the signatures being $(2,1)$ and $(3,0)$.
(c) Of the $64$ quadratic forms on $\mathbb{F}_{2}^{3}$, in $5$ classes under linear bijections (of sizes $1, 7, 7, 21, 28$), $28$ are equivalent to $q$.
(d) On the sublattice spanned by $a_{1} = a$, $a_{2} = (-1, 1, -1)$, $a_{3} = (-1, -1, 1)$, the duals of the curvature forms $2\alpha_{1}, 2\alpha_{2}, 2\alpha_{3}$ of the three axes (index $4$), on the one spanned by $m, e_{+}, e_{-}$ (index $2$), and on the one spanned by $a$, $\varepsilon_{1} - \varepsilon_{2}$, $a_{3}$ (index $2$), every value of $G$ is even: on the classes of each of these lattices modulo twice itself the polar form of $Q$ modulo $2$ vanishes identically, and $Q$ modulo $2$ is additive and not zero.
(e) The reflection of the stored clause depends on the linear form only through its kernel. For the stored Maxwell form $\alpha_{1}$ the dual vector is $a/2$, with $Q(a/2) = \tfrac14$, which is not in $\Lambda$; the reflections in $a/2$, $\varepsilon_{2} - \varepsilon_{1}$, $\varepsilon_{3} - \varepsilon_{2}$ are those in $a$, $\varepsilon_{2} - \varepsilon_{1}$, $\varepsilon_{3} - \varepsilon_{2}$, while on the lattice spanned by the first three the least multiple of $Q$ with integer values is $4Q$, which modulo $2$ is the square of the first coordinate in that basis: additive. So the reflections alone do not single out $\Lambda$. The three Taub lines do, up to scale (Theorem \claimref{synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model}, clause (i)): the integers come from the axes, and the lattices of (d) and the vector $a/2$ are other things read on $\Lambda$, on which the agreement of (i) is lost.
\item[(v)] \emph{(Wall vectors, $d \ge 3$.)} $r_{0} = (2\beta_{1} + \beta_{2} + \cdots + \beta_{d-2})^{\sharp} = \varepsilon_{1} - \varepsilon_{d-1} - \varepsilon_{d}$ and $(\beta_{i+1} - \beta_{i})^{\sharp} = \varepsilon_{i+1} - \varepsilon_{i}$, $1 \le i \le d - 1$, are roots with $Q = 1$ and form a basis of $\Lambda$; the determinant of the matrix of their products under $G$ is $1 - d$. Their blades $e_{1}e_{d-1}e_{d}$ and $e_{i}e_{i+1}$ generate the group $\{\pm e_{S}\}$, of order $2^{d+1}$; any $d$ vectors whose classes span $\Lambda/2\Lambda$ give the same group, and the group does not fix the signature (the generators of $\Cl(1, d-1)$ give an isomorphic one), so this is no statement about the walls. For $d = 3, \dots, 10$ the dimension of the radical of the polar form, the value of the form on it and the Gauss sum are $(1, 1, 0)$, $(0, -, -4)$, $(1, 0, -8)$, $(0, -, -8)$, $(1, 1, 0)$, $(0, -, 16)$, $(1, 0, 32)$, $(0, -, 32)$, the stored values for $\Cl(d,0)$. Under the hypothesis $(\mathrm{W}_{d})$, taken from the literature and not derived here, that these linear forms are the wall forms of the vacuum field in $d$ spatial dimensions, the lattice spanned by the wall vectors is $\Lambda$.
\end{enumerate}
\emph{Ledger.} Transport-absent: no completion and no reciprocal enters. Clauses (i) and (ii) are known mathematics in the store's terms (the sign $(-1)^{Q(x)}$ of an integer-valued quadratic form on a lattice; a blade of square $-1$ for each root).

## technical
The stored field equations of the homogeneous diagonal class are the motion of a point in the space of the three logarithmic scales, with the indefinite DeWitt form on its velocities as kinetic term; a single curvature wall reflects the velocity, which is the BKL law. The integer velocities, with the same form, are an even lattice, and one can ask what the form becomes when read modulo 2, where the store holds the quadratic form of blade squares that classifies the real Clifford algebras. The answer is an identity: the DeWitt form is minus twice the second elementary symmetric function of the coordinates, and the sign of the square of a blade of Euclidean space is the parity of the number of pairs among its directions, the same function modulo 2. So half the DeWitt form, read modulo 2, is the blade form of $\Cl(d,0)$ in every dimension, under the map that sends an integer vector to the blade of its odd coordinates; the three null axes go to the three unit vectors. The map is compatible with reflections: the reflection in an integer vector with $Q = \pm 1$ acts on classes as conjugation of blades by one plus the blade of that vector, and an exchange of two axes is the quarter turn of their plane. For three axes it is the only isometry that commutes with the permutations of the axes, and the blades of the wall vectors generate the sixteen signed blades, as do the blades of any three vectors that span the lattice modulo 2.

The result is filed for what it rules out. The agreement uses no wall and no law and holds in every dimension, so it is no evidence that the bounces know about the algebra of space. The stored law is the identity modulo 2, a fact stated in the result on the bounces and the relabellings filed alongside; here its vector goes to the pseudoscalar, which is central. The reduction sees only the relabellings of the axes. The form does not distinguish $\Cl(3,0)$ from $\Cl(1,2)$ and is not the blade form of $\Cl(2,1)$, the Clifford algebra of the space of logarithmic scales itself. More than two fifths of all quadratic forms on three bits are in the same class. The lattice itself is not chosen: the three Taub lines fix it up to scale, so the integers come from the axes. But the agreement belongs to that lattice and not to what else can be read on it: the three curvature vectors alone, or an orthonormal frame, span sublattices on which the polar form vanishes, and the stored Maxwell wall on the same hyperplane gives the same reflection with a vector outside the lattice, so the reflections alone do not single it out. The mathematics is classical (the lattice sign of Frenkel and Kac; representations of the kind studied as generalized spin representations in the billiard literature), cited from memory in the note.

## lay
The series holds two small pieces of arithmetic that look unrelated. One comes from gravity near a singularity, where three stretch rates move as if in a space with its own notion of length. The other is the rule for whether a product of perpendicular directions squares to plus one or minus one. Restricted to whole numbers and then to odd and even, the first becomes exactly the second. This result proves that, and then shows why it should not be over-read: the agreement is a one-line identity that holds in any number of dimensions, it does not see the bounce that carries the physics, and it belongs to the whole-number grid of the three axes: on the smaller grids spanned by the bounce vectors alone, or by perpendicular unit steps, it is lost.

## one-liner
On the integer velocities $\Z^{d}$ of the logarithmic scales half the DeWitt form is $Q = -e_{2}$, so $Q$ modulo $2$ is the blade form of $\Cl(d,0)$ under $x \mapsto$ the blade of the odd coordinates, reflections in roots act as conjugations by $1 + e_{R}$, and for $d = 3$ the stored BKL reflection is the identity modulo $2$; the identity holds in every dimension, names no wall, does not tell $\Cl(3,0)$ from $\Cl(1,2)$ and is lost on the sublattices of the curvature vectors and of an orthonormal frame, and under the hypothesis $(\mathrm{W}_{d})$ on the wall forms the lattice of the walls is $\Z^{d}$.
