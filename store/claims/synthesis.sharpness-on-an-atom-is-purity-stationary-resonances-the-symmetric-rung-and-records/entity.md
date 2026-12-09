---
id: synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records
kind: claim
version: 1
title: 'Sharpness on an atom as purity: stationary resonances, the symmetric rung and records'
status: proved
region: synthesis
subject: clifford-structure
tags: [measurement-and-records, finite-models, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.std-algebra.clifford-algebra
derivations:
- name: main
  uses:
  - synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional@1
  - synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp@1
  - synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs@1
  - synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit@1
  - tower.ladder-pairs-satisfy-car-vectors@4
  - tower.fock-module-one-qubit-per-rung@6
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_fock_model_carries_the_mode_algebra_and_the_vacuum_projector_is_an_atom
- kind: check
  ref: check.py::check_faithful_state_is_sharp_on_no_projector_and_has_two_ensembles
- kind: check
  ref: check.py::check_symmetric_average_over_the_new_rung_leaves_no_atom
- kind: check
  ref: check.py::check_stationary_states_are_even_and_the_first_resonance_is_at_four_modes
- kind: check
  ref: check.py::check_thermal_product_state_is_faithful_and_has_two_orthogonal_ensembles_at_the_resonance
- kind: check
  ref: check.py::check_record_coupling_with_a_spectator_rung_same_interference_and_conditional_states
- kind: proof
  derivation: main
lineage:
  motivated_by:
  - one-relation.measure-indifference-borns-rule-located
  - one-relation.record-chain-votes-measurement-without-collapse
  - synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight
extraction:
  open_problem: op.positivity-of-values
  note: >-
    Filed against op.positivity-of-values (its Born part: whether physical states are sharp on an atom), with a
    bearing on op.outcome-selector-premises. The question was put adversarially: find states that the store
    treats as physical and that are not sharp, decide whether the recording limit forces sharpness, and say
    whether sharpness is one of the premises already named. Outcome. (1) Sharpness on an atom is extremality
    of the state, that is purity, on the algebra in which the atom is taken. The kill condition registered for
    this question (sharpness is equivalent to a premise already named) fired in a weaker form: sharpness is
    equivalent to purity on the algebra; the store postulates purity in one place only, clause (U) of the rate
    model's kinematic inputs (singularity.rate-models-kinematic-inputs-l-u), with that model's scope, and
    whether (U) is to be read with a wider scope is a question for the maintainer, not asserted here. The
    companion result on mixtures names the same condition for the whole as its local Hypothesis (GS).
    Sharpness on an occupation atom is formally the condition that every test has the value 0 or 1; premise
    (A) of op.outcome-selector-premises asserts an actual string as a datum beside a state typical for the
    uniform weight, which is not sharpness of the state, so the two are not identified. Sharpness is not
    equivalent to linearity of values across elements that do not commute, to Hypothesis (RP) or to
    Hypothesis (CP): every state of (P), sharp or not, satisfies those. (2) It fails for three kinds of state:
    faithful states (thermal product states), the extension to a new rung that is invariant under both sign
    changes of its generators, and conditional states on records when an unrecorded rung is not sharp; and
    the algebraic limit of the tower has no atom at all. (3) For the modes with weights 1/2, ..., (2l - 1)/2
    stationarity gives evenness and, for states that need not be quasi-free, gives a decomposition adapted to
    the occupation records only up to three modes. Kill conditions registered before computing, with what
    happened: the resonance model would fail if every stationary state at four modes were a mixture of
    occupation atoms (did not occur: the commutant of the generator has dimension 18, not 16); the record
    model would fail if the conditional state were sharp on an atom whatever the weight of the spectator
    rung, or if the interference factor changed with the spectator present (neither occurred). Restated after
    review (same session): the identification of sharpness with clause (U) is withdrawn to a question of
    scope; the window of weights, Premise (Q) and quasi-freeness are named in clause (iv), with the
    coincidence at two modes for a window that straddles the sea level; a sentence of the lay level that was
    false as worded is corrected; the pin on the theorem on the state of a new rung is removed (its cone
    holds postulates no clause here uses; clause (iii) proves the direct sum it needs and defines the sign
    changes itself, and the theorem is kept under lineage); the Fock module theorem is pinned for the checks;
    and the Schur step, the statement on atoms of a mode algebra and the statement that a projector of fewer
    modes is no atom are no longer proved here but cited from the companion results
    (synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp, clauses (ii) and (iv)(d); synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs, clause (i)). What is classical and what is placement. Classical: a
    state sharp on a minimal projection is pure and conversely (standard in the theory of operator algebras,
    cited from memory, no source checked); a faithful state has no proper support projection; a mixed state
    has many ensembles (Schroedinger 1936; Hughston, Jozsa and Wootters 1993; both from memory); a matrix
    algebra of infinite tensor type has no minimal projection (from memory); the count of partitions into
    distinct odd parts behind the resonances is elementary. Placement, which is all that is claimed: the
    statements with the blade inverse over any ordered field; the first resonance of the tuned half-integer
    weights; and the exact record model. No novelty is claimed for the mathematics. What it does NOT settle:
    it does not derive sharpness, or purity, for any physical state; it does not decide whether clause (U)
    holds or what its scope is; clauses (ii) to (v) are on the mode algebras only; the extension of the record
    model to any number of pairs is argued, not checked beyond one pair; the reading that the records of a
    laboratory are the occupation projectors is not stored and is not assumed beyond the models; the
    resonances need the weights exactly commensurate, and under the window reading's effective weights they
    are generically absent. Convention: here v_j creates on the vacuum projector and w_j v_j is the test off,
    as in the theorem on records; in the theorem on Born weights and in the two companion results v_j
    annihilates and w_j v_j is the occupied projector. Decisions for the maintainer: (a) whether the scope of
    clause (U) is to be widened, or the companion's Hypothesis (GS) kept local (the decision of 9 December
    2026 keeps (GS) local and restates the Born account for all states as mixtures, which this result
    supports: clause (v) shows the weights of records do not depend on sharpness); (b) the fork of clause
    (iii) between the extension of an unrecorded rung invariant under both sign changes and purity of a level
    containing it; (c) whether the occupation projectors as records is to be a stored reading. Ledger:
    transport-absent.
---

## formal
\emph{Setting and hypothesis.} Let $k$ be $\Q$ or any ordered field and $A_{\ell} = \Cl_{k}(\ell,\ell)$, with generators $e_{j}$, $f_{j}$ ($0 \le j < \ell$), $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, ladder pairs $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = \tfrac12(e_{j} - f_{j})$ (Proposition \claimref{tower.ladder-pairs-satisfy-car-vectors}), the blade inverse $\dagger$ of this split (so $w_{j} = v_{j}^{\dagger}$), the scalar part $\tau = \langle\cdot\rangle_{0}$, and the tests $\mathrm{on}_{j} = v_{j}w_{j}$, $\mathrm{off}_{j} = w_{j}v_{j} = 1 - \mathrm{on}_{j}$. Premise (P), positivity of values, is a hypothesis of every clause that speaks of states: a \emph{state} is a $k$-linear $\omega$ with $\omega(1) = 1$, $\omega(xx^{\dagger}) \ge 0$ and $\omega(x^{\dagger}) = \omega(x)$. Projectors, atoms, corners, sharpness and the functional $\omega_{\Pi}(x) = \tau(\Pi x)/\tau(\Pi)$ are those of Theorem \claimref{synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional}. Put $\Pi_{\emptyset} = \prod_{j}\mathrm{off}_{j}$; it is the atom $\Pi_{\chi}$ of clause (i) of that theorem with every sign negative, $w_{j}\Pi_{\emptyset} = 0$ for all $j$, and its corner is $k\Pi_{\emptyset}$. \emph{Convention.} Here $v_{j}$ creates on $\Pi_{\emptyset}$ and $w_{j}v_{j}$ is the test off, as in Theorem \claimref{synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit} and in the Fock module (Theorem \claimref{tower.fock-module-one-qubit-per-rung}); in the theorem on Born weights and in Theorems \claimref{synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp} and \claimref{synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs} the vacuum projector is the one that $v_{j}$ annihilates and $w_{j}v_{j}$ is the occupied projector. For a string $s \subseteq \{0, \dots, \ell - 1\}$ let $P_{s}$ be the product of $\mathrm{on}_{j}$ ($j \in s$) and $\mathrm{off}_{j}$ ($j \notin s$): the occupation atoms, pairwise orthogonal with sum $1$. For $z = z\Pi_{\emptyset} \ne 0$ let $\Pi_{z} = zz^{\dagger}\,\tau(\Pi_{\emptyset})/\tau(z^{\dagger}z)$, the atom of clause (ii) of the theorem on Born weights. A state is \emph{extreme} if $\omega = t\varphi + (1 - t)\chi$ with states $\varphi$, $\chi$ and $0 < t < 1$ in $k$ forces $\varphi = \chi$; it is \emph{faithful} if $\omega(xx^{\dagger}) > 0$ for all $x \ne 0$.
\begin{enumerate}
\item[(i)] \emph{(Sharpness on an atom is purity on that algebra; proved, the converse half by the theorem on mixtures.)} In every $\Cl_{k}(p,q)$, a state is sharp on an atom if and only if it is extreme. That a sharp state is extreme is proved here from clause (iii) of the theorem on Born weights; that an extreme state is sharp on an atom is a corollary of clause (ii) of Theorem \claimref{synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp} (every state is a mixture of atom functionals, by a subtraction with no square root), which is not proved again. In a mode algebra the atoms are the $\Pi_{z}$ (Theorem \claimref{synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs}, clause (i)). In the occupation context: $\omega(\mathrm{on}_{j}) \in \{0,1\}$ for every $j$ if and only if $\omega = \omega_{P_{s}}$ for the string $s = \{j : \omega(\mathrm{on}_{j}) = 1\}$. Every state, sharp or not, is linear and non-negative on every $xx^{\dagger}$, so none of the conditions on weights that (P) implies (additivity across elements that do not commute, non-negative weights of projectors, non-negative values of one party given a recorded outcome of the other) distinguishes sharp states from others; clauses (ii), (iv) and (v) give states that satisfy all of them and are not sharp.
\item[(ii)] \emph{(Faithful states; proved.)} A faithful state is sharp on no projector other than $1$. For $t_{j} \in k$ with $0 < t_{j} < 1$ the product state with element $2^{\ell}\prod_{j}(t_{j}\,\mathrm{on}_{j} + (1 - t_{j})\,\mathrm{off}_{j})$ is faithful. An instance of the non-uniqueness stated in the theorem on mixtures, with different weights: on one mode ($\ell = 1$) the state with $\omega(\mathrm{on}_{0}) = \tfrac15$, $\omega(v_{0}) = \omega(w_{0}) = 0$ is $\tfrac45\omega_{P_{\emptyset}} + \tfrac15\omega_{P_{\{0\}}}$ and is also $\tfrac12\omega_{\Pi_{a}} + \tfrac12\omega_{\Pi_{b}}$ with $a = (2 + v_{0})\Pi_{\emptyset}$, $b = (2 - v_{0})\Pi_{\emptyset}$, two atoms with $\omega_{\Pi_{a}}(\Pi_{b}) = \tfrac{9}{25}$. The value of every element is the same in both (linearity): the projector $\Pi_{c}$, $c = (1 + 2v_{0})\Pi_{\emptyset}$, has the weight $\tfrac{8}{25}$ either way.
\item[(iii)] \emph{(A rung treated symmetrically, and the limit; proved.)} Let $A_{\ell} \subset A_{\ell+1}$ with new generators $e$, $f$ ($Q(e) = 1$, $Q(f) = -1$), and let $\sigma_{e}$, $\sigma_{f}$ be the automorphisms of $A_{\ell+1}$ that fix $A_{\ell}$ and the other new generator and send $e \mapsto -e$, respectively $f \mapsto -f$; they commute with $\dagger$. Then $A_{\ell+1} = A_{\ell} \oplus A_{\ell}e \oplus A_{\ell}f \oplus A_{\ell}fe$, and no state on $A_{\ell+1}$ that is invariant under $\sigma_{e}$ and $\sigma_{f}$ is sharp on an atom of $A_{\ell+1}$ (the step that a projector of $A_{\ell}$ is no atom of $A_{\ell+1}$ is clause (iv)(d) of Theorem \claimref{synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp}). So purity of the state of a level and invariance under both sign changes of its last rung exclude each other. In the algebraic limit $A_{\infty} = \bigcup_{\ell}A_{\ell}$ no projector is an atom: sharpness on an atom is not defined there, and its replacement is a state that is extreme on each $A_{\ell}$. Invariance under both sign changes is more than weight one half: the state of (iv)(c) below gives every $\mathrm{on}_{j}$ the value $\tfrac12$ and is sharp on an atom.
\item[(iv)] \emph{(Stationary states and resonances of tuned weights; proved, with the counts computed.)} \emph{Scope.} The modes are $j = 0, \dots, \ell - 1$ with weights $j + \tfrac12$: the weights $\kappa(k + \tfrac12)$ of the weight clause of Premise (Q) (\claimref{singularity.q-joint-quasi-freeness-s-wave}) in units of $\kappa$, for a window on one side of the sea level, taken as exact numbers. Let $K = \sum_{j < \ell}(j + \tfrac12)\,\mathrm{on}_{j}$ and call a state \emph{stationary} if $\omega(Kx - xK) = 0$ for all $x$; a stationary state need not be quasi-free. (a) For every $\ell$, and for every window of half-integer weights, a stationary state vanishes on every element odd under the total parity. (b) For $\ell \le 3$ every stationary state satisfies $\omega(x) = \sum_{s}\omega(P_{s}xP_{s})$ for all $x$: it is a mixture of the occupation atoms' functionals. (c) For $\ell = 4$ this fails. The values of $2K$ on the sixteen strings are distinct except for one coincidence, $1 + 7 = 3 + 5$, and the commutant of $K$ has dimension $18$. The state $\omega_{\Pi_{z}}$ with $z = (v_{0}v_{3} + v_{1}v_{2})\Pi_{\emptyset}$ is stationary, vanishes on odd elements, is sharp on an atom, has $\omega(\mathrm{on}_{j}) = \tfrac12$ for all four $j$, and for the self-adjoint even element $O = v_{0}v_{3}w_{2}w_{1} + v_{1}v_{2}w_{3}w_{0}$ has $\omega(O) = 1$ while $\sum_{s}\omega(P_{s}OP_{s}) = 0$: it is no mixture of states sharp on occupation projectors. It is not quasi-free: $\omega(\mathrm{on}_{0}\mathrm{on}_{3}) = \tfrac12$ and $\omega(\mathrm{on}_{0}\mathrm{on}_{1}) = 0$, where a product state with these one-mode values gives $\tfrac14$. (d) The dimension of the commutant of $K$ is $2, 4, 8, 18, 48, 138, 428, 1392$ for $\ell = 1, \dots, 8$, against $2^{\ell}$ occupation atoms, and for every $\ell \ge 4$ it exceeds $2^{\ell}$. For a window that straddles the sea level the first coincidence is at two modes: with weights $-\tfrac12$ and $+\tfrac12$ the empty and the full string have the same value $0$ and the commutant has dimension $6$ against $4$. (e) For $q \in k$, $0 < q < 1$, the product state of (ii) with $t_{j} = q^{2j+1}/(1 + q^{2j+1})$ is stationary and faithful; at $\ell = 4$, $q = \tfrac12$ its least weight on an occupation atom is $\tfrac{1}{114939}$, the two resonant strings have the equal weight $\tfrac{256}{114939}$, and the state is a mixture of sixteen pairwise orthogonal atoms in two ways with the same weights, one with the occupation atoms and one with $\Pi_{z}$ and $\Pi_{z'}$, $z' = (v_{0}v_{3} - v_{1}v_{2})\Pi_{\emptyset}$, in place of the two resonant ones. (Argued, not proved here: by the state clause of Premise (Q), which is not a premise of this result, the stored joint state is quasi-free and thermal, hence a product state of this kind over the reals, so it is a mixture of occupation atoms, not uniquely at a resonance; the state of (c) is not that state.)
\item[(v)] \emph{(Records with one rung left unrecorded; proved for one record pair, with the values computed.)} In $A_{5}$ let rungs $0, 1$ be the system, rung $2$ a spectator and rungs $3, 4$ a record pair, with the coupling of the theorem on records: $R = (1 - \Pi) + c\,\Pi + s\,(v_{3}w_{4} - v_{4}w_{3})$, $\Pi$ the test that the pair holds one quantum, $c^{2} + s^{2} = 1$ in $k$, and $U = \mathrm{off}_{0} + \mathrm{on}_{0}R$. Let $\Psi = (\tfrac35 v_{0} + \tfrac45 v_{1})v_{3}\Pi_{\emptyset}$ with branches $A = v_{0}v_{3}\Pi_{\emptyset}$, $B = v_{1}v_{3}\Pi_{\emptyset}$, and for $0 \le t \le 1$ and $y = y\Pi_{\emptyset}$ let $\Omega^{y}_{t} = (1 - t)\,\omega_{\Pi_{y}} + t\,\omega_{\Pi_{v_{2}y}}$: the state of $y$ with the spectator on with weight $t$ (for the elements $y$ used here, $\Omega^{y}_{1/2}$ is invariant under both sign changes of the spectator's generators). Then for every $t$ and every element $x$ of the algebra of rungs $0, 1, 2$,
\[
\Omega^{U\Psi}_{t}(x) - \tfrac{9}{25}\,\Omega^{UA}_{t}(x) - \tfrac{16}{25}\,\Omega^{UB}_{t}(x) = c\,\bigl(\Omega^{\Psi}_{t}(x) - \tfrac{9}{25}\,\Omega^{A}_{t}(x) - \tfrac{16}{25}\,\Omega^{B}_{t}(x)\bigr) :
\]
the interference factor of the theorem on records, unchanged by the spectator. For $c = 0$ the records are the projectors $\mathrm{on}_{4}$ (weight $\tfrac{9}{25}$) and $\mathrm{on}_{3}$ (weight $\tfrac{16}{25}$); the conditional state on $E = \mathrm{on}_{4}$, $x \mapsto \Omega^{U\Psi}_{t}(ExE)/\Omega^{U\Psi}_{t}(E)$, is $\Omega^{UA}_{t}$: it is sharp on $E$ and on the recorded test $\mathrm{on}_{0}$, gives $\mathrm{on}_{2}$ the value $t$, and is sharp on an atom of $A_{5}$ exactly for $t \in \{0, 1\}$; the same holds on $\mathrm{on}_{3}$ with $\mathrm{on}_{1}$ and $\Omega^{UB}_{t}$. This is an instance, inside the stored record coupling, of clause (iv)(c) of the theorem on mixtures.
\end{enumerate}
\emph{Reading (argued, not proved).} (1) What sharpness is. The Born account (Proposition \claimref{one-relation.measure-indifference-borns-rule-located}, clause (c)) assumes a state sharp on an atom. By (i) that hypothesis is purity of the state on the algebra in which the atom is taken; it is not a consequence of (P). The store postulates purity in one place, clause (U) of the rate model's kinematic inputs (\claimref{singularity.rate-models-kinematic-inputs-l-u}), with that model's scope; whether (U) is to be read with a wider scope is a decision for the maintainer and is not asserted here. The theorem on mixtures names the condition for the whole as its Hypothesis (GS). In the occupation context sharpness is formally the condition that every test has the value $0$ or $1$; a premise that an actual string is a datum beside the state is a different statement. (2) Where it fails. Under the window reading (\claimref{synthesis.premise-window-reading-of-the-atom-ladders}, clause (W3)) the state on the atom's ladders is a restriction of the state of the generators' modes, and by the state clause of Premise (Q) it is a thermal product state with occupations strictly between $0$ and $1$: faithful by (ii), so sharp on no projector but $1$. On the ladders of the atom sharpness is therefore false for the state the store selects, not merely unproved (argued from those stored statements). A rung in the extension invariant under both sign changes of its generators makes every state of a level containing it not sharp (iii); a rung that is half on and half off but correlated with the rest can belong to a sharp state (iv)(c). The limit algebra in which the stored record limit is taken has no atoms (iii). So sharpness on an atom can hold only for the state of a closed whole at a finite level, with every rung of that level included and none of them in the extension invariant under both sign changes of its generators; purity of a whole described on a continuum of modes is a statement about an algebra in which "atom" is not defined. (3) Stationarity. With exactly half-integer weights stationarity alone gives evenness on every finite mode algebra, by a parity count (iv)(a); this is an elementary finite counterpart of the stored theorem on stationary states, not a replacement for it. Stationarity alone does not make a state a mixture of recorded alternatives from four modes on, for the window of (iv); the stored quasi-free thermal state is such a mixture, in more than one way at a resonance. The resonances need the weights exactly commensurate: with the effective weights of the window reading (its clause (W4)), generically incommensurate, every state stationary under $K$ is an occupation mixture at every $\ell$, so (iv)(c), (d) are features of the tuned array of the weight clause of (Q). (4) Records. In the model of (v) the recording does what the stored theorem says with or without the spectator, and the conditional state on a record is sharp on the record and on what was recorded. Whether it is sharp on an atom is decided by the state of the rung that was not recorded, on which the recording premises are silent. So the recording limit does not force sharpness on an atom, and for one record pair this is proved; that the same holds for any number of pairs, with the stored limit, is argued (the spectator's generators enter no coupling, and each $\Omega_{t}$ is a mixture of two vector states to which the stored proof applies with one more system rung). The weights of the records, $\tfrac{9}{25}$ and $\tfrac{16}{25}$, do not depend on $t$: for the weights of outcomes that lie in the algebra of system and records, linearity carries the Born weights from the sharp case to every mixture, so what sharpness adds is the uniqueness of the state, not the weights of what was recorded.

\emph{Scope.} Clause (i) holds in every $\Cl_{k}(p,q)$; clauses (ii) to (v) are on the mode algebras $\Cl_{k}(\ell,\ell)$ with one fixed split; (P) is assumed throughout. Nothing here derives sharpness or purity for a physical state, or decides clause (U) or its scope. The occupation projectors stand for records in (iv) and (v) as a model; that laboratory records are occupation projectors is not a stored statement. Stationarity is stated through the derivation $x \mapsto Kx - xK$; no flow is exponentiated and no unit is chosen. The theorem that the extension of a new rung invariant under both sign changes is unique and has weight one half (\claimref{synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight}) is related and is not a premise: clause (iii) uses invariance only. The mathematics is classical; the placement is what is recorded. Transport-absent: no use is made of the transport completion beyond the stored mode algebras.

## technical
The stored Born account gives squared-norm weights, under Premise (P), positivity of values, to a state that is sharp on an atom, and says that physical states are not shown to be sharp. This result says what that hypothesis is and where it fails, with (P) assumed throughout.

Sharpness on an atom is purity on the algebra in which the atom is taken: a state has the value $1$ on some atom exactly when it is extreme among states. One half is proved here; the other is a corollary of the companion theorem that every state is a mixture of atom functionals. In the occupation context of a mode algebra it says that every test, on or off, has the value $0$ or $1$. Sharpness is not implied by (P), and no condition on weights that (P) implies tells sharp states from others. The store postulates purity only as clause (U) of the black-hole rate model, with that model's scope; whether that clause is to be read more widely is a decision for the maintainer and is not asserted.

Where it fails, on the mode algebras $\Cl_{k}(\ell,\ell)$. A faithful state is sharp on no projector but $1$, and thermal product states are faithful. A state invariant under both sign changes of the generators of the last rung is sharp on no atom, and the algebraic limit of the tower has no atoms at all. A state that is not extreme has ensembles with different weights; the value of each element is the same in all of them.

Stationary states, for the modes with the tuned weights $\tfrac12, \dots, \tfrac{2\ell - 1}{2}$ of the weight clause of Premise (Q), on one side of the sea level, and for states that need not be quasi-free. A state annihilated by the derivation of $K = \sum(j + \tfrac12)\mathrm{on}_{j}$ is even, because twice the value of $K$ on a string has the parity of its number of quanta. Up to three modes such a state is a mixture of occupation atoms. At four modes $1 + 7 = 3 + 5$, and the state of $(v_{0}v_{3} + v_{1}v_{2})\Pi_{\emptyset}$ is stationary, even and pure, with full interference between two occupation strings; it is not quasi-free and is not the stored joint state. The commutant of $K$ has dimension $18$, and $48, 138, 428, 1392$ for five to eight modes. For a window straddling the sea level ($-\tfrac12$, $+\tfrac12$) the first coincidence is already at two modes. The thermal product state at $q = \tfrac12$, of the kind the state clause of (Q) selects, is stationary and faithful and has two different ensembles of sixteen orthogonal atoms.

Records. With the stored record coupling, one record pair and one further rung that enters no coupling, the interference of every element of system and spectator is multiplied by the same factor $c$ whatever the spectator's weight $t$; for a full record the conditional state on a record is sharp on the record and on the recorded test, and sharp on an atom only for $t = 0$ or $1$. The recording limit therefore does not force sharpness on an atom; the weights of the records do not depend on $t$.

## lay
The series' account of the Born rule, the rule that chances are squared sizes, needs an assumption called (P) about averages and one more thing: that the state answers yes with certainty to one of the finest yes-or-no questions (an atom). It was not known whether the states that describe physical situations have that property. This result looks at the question from the sceptical side, keeping (P) as an assumption.

First, it says what the property is. A state is certain about some finest question exactly when it is pure, meaning it cannot be written as a blend of two different states. So what the Born account needs is purity of the state of the whole; the series assumes purity so far only for the black-hole rate model. It does not follow from (P).

Second, it shows where the property fails. Thermal states, which is what one side of a horizon sees, are certain about nothing. A new rung in the one state that treats its two values and both its generators alike makes the whole state uncertain; a rung that is half on and half off but correlated with the rest can belong to a sharp state. In the limit of infinitely many rungs there are no finest questions at all. And a state that settles down in time need not be a blend of the recorded alternatives: with exactly evenly spaced energy steps starting at one half this first goes wrong at four modes, where two different arrangements have the same energy. The thermal state the series actually uses is such a blend, though in more than one way.

Third, a small exact model of a measurement with one bystander shows that recording an outcome makes the state certain about the record and about what was recorded, and nothing more: whether it is certain about a finest question depends on the bystander, which the recording never touches. The chances of the recorded outcomes are the same either way. The mathematics is long known; what is recorded is where it sits in the series.

## one-liner
Under (P): a state is sharp on an atom exactly when it is extreme (pure), so the Born account's sharpness hypothesis is purity of the state on the algebra in which the atom is taken, not a consequence of (P) (the store postulates purity only as clause (U) of the rate model, and whether (U) is to be read with that wider scope is a decision for the maintainer); on $\Cl_{k}(\ell,\ell)$ faithful (thermal) states, states invariant under both sign changes of a rung and the algebraic limit admit no sharpness on an atom; for the window of weights $\tfrac12, \dots, \tfrac{2\ell - 1}{2}$, and for stationary states that need not be quasi-free, stationary states are even and are mixtures of occupation atoms only for $\ell \le 3$ (first resonance $1 + 7 = 3 + 5$, commutant dimension $18$); and in an exact record model the conditional state on a record is sharp on an atom only if the unrecorded rung is.
