---
id: synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order
kind: claim
version: 2
title: 'Ghost quanta: unneeded for free gauge fields, odd by nilpotency, needed at second order'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, car-algebra, representation-theory]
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
- name: Claude Opus 5.5
  role: 'maintainer pass, restatement of clause (iv) with the derived tree tensor in place of Hypothesis (T)'
  version: 2
  source: maintainer pass 2026-12-04
amendments:
- version: 2
  kind: restatement
  defect: 'clause (iv) was stated under Hypothesis (T), the standard tree rules of scalar matter, which the store did not hold; the tree tensor is now a stored result derived from the stored density with self-coupling -1, so clause (iv) is restated with that result pinned in place of (T), the identification of the classical Born source with the quantum tree amplitude remaining the one standard step'
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy@1
  - synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_subsidiary_condition_without_ghosts_gives_the_stored_physical_space
- kind: check
  ref: check.py::check_charge_is_nilpotent_only_with_odd_ghost_quanta
- kind: check
  ref: check.py::check_two_quantum_closed_vectors_and_their_norm
- kind: check
  ref: check.py::check_tree_vector_of_a_scalar_line_is_closed_only_with_its_ghost_components
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
extraction:
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 1 -> 2 (decision (3) of the note below, answered by the tree-tensor result of 4 December 2026): Hypothesis (T) of clause (iv) is replaced by a pin of synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density@1, whose past cone holds no postulate (checked; that result now cites this one by mention for the definitions of the tensors, so the two pins form no cycle), and the levels say that the tensors are those of the stored density, the quantum reading of the Born source being the standard step not proved there.'
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, on the question which parts of the Krein-form premise
    (synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields) are a choice and which are forced,
    for its ghost clause (K2) and the cohomological form of (K4). The premise is not a premise of this result: the
    clauses are statements about the one-quantum data of the stored quartet result, restated in the Setting as
    definitions, and they hold whether or not the series' gauge fields are quantised that way. The derivation
    pins one result, the free Krein form and ghost pair filed in the same run (its clauses (v) and (vi), for the
    cohomology of the free charge), whose past cone holds no postulate; the stored quartet result, which carries an
    assumes edge to the premise, is not pinned, so the premise is not in the past cone. No assumes edge is declared. Kill conditions registered before computing: that a commuting ghost pair admits a nilpotent
    second-quantised charge with the same one-quantum data (did not fire, clause (ii)); that the two-quantum vector
    produced at second order has negative or ill-defined norm in the physical space, the run's condition on
    positivity (did not fire in the channel computed, clause (iv)). What was weaker than a naive reading: the ghost
    clause is not forced for free fields at all (clause (i)), so a statement "the ghost pair is forced" is true only
    for a cohomological presentation or from second order on; and clause (iv) is one channel at tree level, not a
    proof that the interacting charge exists. What the result does NOT settle: the existence of the interacting
    charge on the Krein space and its renormalisation; positivity beyond the channel computed; loops (the remark on
    the stored one-loop coefficient is arithmetic on its stored formula, argued); gauges other than the one with the
    momentum-independent form. Hypothesis (T) of clause (iv) names the tree rules of a scalar field minimally
    coupled to a gauge field with a cubic self-coupling; the store holds no result deriving these rules for scalar
    matter, and clause (iv) is proved as an identity of the explicit tensors written in the statement, the
    identification with the tree amplitude being (T). Decisions for the maintainer: (1) whether the formal text of
    the Krein-form premise should say that clause (K2) is needed from second order in a non-abelian coupling and is
    a choice of presentation for free fields, citing clauses (i) and (iv); (2) whether the Reading of the stored
    quartet result should cite clause (i) for the equivalence with the subsidiary condition; (3) whether (T) is to
    be stored as a result (the tree rules of scalar matter in the spacetime algebra) so that clause (iv) can pin it;
    (4) the words "nonzero null momentum" in the stored self-adjoint-charge and quartet results are asked for once,
    in decision (3) of the rank-condition result filed alongside; (5) the sentence of the free-Krein result's "What
    it does not give" on the subsidiary condition may cite clause (i) here, the fuller statement; (6) with clause
    (ii) here cross-cited, the word "odd" can leave hypothesis (G) of the free-Krein result (its one-quantum step
    does not use the parity), which neither entity can do by a pin without a cycle. Prior art, not premises, all cited
    from memory and not looked up for this entity: S. N. Gupta (1950) and K. Bleuler (1950) for the subsidiary
    condition of clause (i); R. P. Feynman (1963) and B. S. DeWitt (1967) for the failure of the polarisation sum
    for two gauge quanta and the need of a ghost loop, L. D. Faddeev and V. N. Popov (1967) for the ghost rules; the
    identity of clause (iii)(b) is the textbook statement that the sum over all polarisations of two gluons exceeds
    the physical one by the ghost-pair term; T. Kugo and I. Ojima (1979, the stored reference KugoOjima1979) for
    the cohomological formulation. No novelty is claimed for any clause; what is new to the store is the statement
    in the conventions of the stored quartet result, the exact two-quantum closed space, and the exact checks.
    Ledger: transport-absent.
---

## formal
Units and signature of the store. The conventions are those of Theorem \claimref{synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta}(ii) and of Theorem \claimref{synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts}(ii): at a nonzero null vector $k$, $Q(k) = 0$, the polarisation quanta $|u\rangle$ ($u$ a vector of spacetime) commute and carry the Krein form $\langle u, w\rangle_{K} = -u\cdot w$; a ghost $c$ and an antighost $\bar c$ have $\langle c, \bar c\rangle_{K} = 1$ and are isotropic; the one-quantum charge is $Q_{1}u = -(k\cdot u)c$, $Q_{1}\bar c = k$, $Q_{1}c = 0$, and $Q_{B}$ is its extension to the Fock space as a derivation. $S(W)$ is the symmetric algebra of a space $W$ of commuting quanta, $k^{\perp} = \{u : k\cdot u = 0\}$, and $T(k)$ is a plane with $k^{\perp} = \mathbb{R}k \oplus T(k)$.
\begin{enumerate}
\item[(i)] \emph{(Free gauge fields need no ghost; proved.)} On the Fock space of the polarisation quanta alone let $L$ be the derivation with $L|w\rangle = k\cdot w$ (the subsidiary operator). Then $\ker L = S(k^{\perp})$; the Krein form on it is positive semi-definite with radical $|k\rangle S(k^{\perp})$; and the quotient is $S(T(k))$ with a positive definite form, isometric at every number of quanta to the cohomology of $Q_{B}$, which is $S(V_{\mathrm{ph}})$ at ghost number zero, $V_{\mathrm{ph}} = \{k, \bar k\}^{\perp}$ for a null $\bar k$ with $k\cdot\bar k = 1$ (Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}(v), (vi)). The same holds for finitely many nonzero null momenta and colours, with one operator $L_{j}$ for each mode. So for a free gauge field, abelian or not, the ghost pair and the cohomological form of the physical space are one presentation of a space that the subsidiary condition $L\Psi = 0$ gives without them.
\item[(ii)] \emph{(The ghost quanta are odd; proved.)} Give the two ghost quanta a common parity (a mixed assignment makes $Q_{1}$ inhomogeneous and the pairing $\langle c, \bar c\rangle_{K}$ ungraded) and extend $Q_{1}$ to the corresponding graded-symmetric algebra as a derivation $D$ (with the sign $-1$ on passing an odd quantum). If the ghost quanta are odd, $D^{2} = 0$. If they are even, $D^{2}(|u\rangle\bar c) = -2(k\cdot u)\,c\,|k\rangle \neq 0$ whenever $k\cdot u \neq 0$. The assignment with every parity exchanged is nilpotent too, and has anticommuting polarisation quanta. So with commuting polarisation quanta the derivation extending this $Q_{1}$, the charge, is nilpotent on the Fock space exactly when the ghost quanta anticommute.
\item[(iii)] \emph{(Two quanta; proved.)} Let $k_{1}, k_{2}$ be null with $k_{1}\cdot k_{2} \neq 0$, with one quantum at each, and let $e_{1}, e_{2}$ be an orthonormal basis of $\{k_{1}, k_{2}\}^{\perp}$, $Q(e_{i}) = -1$. A vector of ghost number zero is $\Psi = M + \alpha\,c_{1}\bar c_{2} + \beta\,\bar c_{1}c_{2}$ with $M = \sum M^{\mu\nu}|\gamma_{\mu}\rangle_{1}|\gamma_{\nu}\rangle_{2}$, read as the bilinear function $M(u, w) = \sum M^{\mu\nu}(\gamma_{\mu}\cdot u)(\gamma_{\nu}\cdot w)$, and $M\cdot M = \sum M^{\mu\nu}M^{\rho\sigma}(\gamma_{\mu}\cdot\gamma_{\rho})(\gamma_{\nu}\cdot\gamma_{\sigma})$. (a) $Q_{B}\Psi = 0$ exactly when $M(k_{1}, w) = -\alpha\,(k_{2}\cdot w)$ and $M(u, k_{2}) = \beta\,(k_{1}\cdot u)$ for all vectors $u, w$. (b) For a closed $\Psi$,
\[
\langle\Psi, \Psi\rangle_{K} = M\cdot M + 2\alpha\beta = \sum_{i,j = 1}^{2}M(e_{i}, e_{j})^{2} \ \ge\ 0 .
\]
So a vector without ghost part is closed only under the two subsidiary conditions $M(k_{1}, \cdot) = 0 = M(\cdot, k_{2})$, and for a closed vector the sum $M\cdot M$ over all polarisations differs from the norm, which is the sum over the transverse plane, by $-2\alpha\beta$.
\item[(iv)] \emph{(Second order in a non-abelian coupling; proved, with the tree tensor of the stored density.)} Let the gauge algebra act on a real module by generators $X_{a}$ with $[X_{a}, X_{b}] = f_{abc}X_{c}$, antisymmetric for a positive form, and let a scalar field of mass $m$ with values in the module be minimally coupled, with the density of Theorem \claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}. By that theorem the second-order Born source of the scalar line emitting the two quanta is the tensor below with $\lambda = -1$, for every gauge parameter on the mass shell, with the emission vertex $(p_{\mathrm{in}} + p_{\mathrm{out}})\cdot u$ with $X_{a}$, the contact term, the cubic self-coupling of the gauge field and the propagator of the momentum-independent form (its clause (ii)); that this classical source is the quantum tree amplitude is the standard step, not proved there. Let $p = p' + k_{1} + k_{2}$ with $Q(p) = Q(p') = m^{2}$, $P = p + p'$, $q^{2} = 2k_{1}\cdot k_{2}$, and
\[
\tau_{1}(u, w) = \frac{((2p - k_{1})\cdot u)\,((2p' + k_{2})\cdot w)}{-2p\cdot k_{1}}, \qquad \tau_{2}(u, w) = \frac{((2p' + k_{1})\cdot u)\,((2p - k_{2})\cdot w)}{-2p\cdot k_{2}},
\]
\[
\sigma(u, w) = \frac{-(P\cdot u)\,((2k_{1} + k_{2})\cdot w) + (P\cdot(k_{1} - k_{2}))\,(u\cdot w) + ((k_{1} + 2k_{2})\cdot u)\,(P\cdot w)}{q^{2}} .
\]
The tensor of the emission of the two quanta (colours $a$ at $k_{1}$, $b$ at $k_{2}$) by the scalar line is $X_{b}X_{a}\tau_{1} + X_{a}X_{b}\tau_{2} - \{X_{a}, X_{b}\}\,(u\cdot w) + \lambda\,[X_{a}, X_{b}]\,\sigma = \{X_{a}, X_{b}\}M_{S} + [X_{a}, X_{b}]M_{A}$, with $M_{S} = \tfrac12(\tau_{1} + \tau_{2}) - u\cdot w$ and $M_{A} = \tfrac12(\tau_{2} - \tau_{1}) + \lambda\sigma$; the stored density gives $\lambda = -1$. Then $M_{S}(k_{1}, w) = 0 = M_{S}(u, k_{2})$, and
\[
M_{A}(k_{1}, w) = (1 + \lambda)\,P\cdot w - \lambda\,\frac{P\cdot k_{1}}{q^{2}}\,(k_{2}\cdot w), \qquad M_{A}(u, k_{2}) = -(1 + \lambda)\,P\cdot u + \lambda\,\frac{P\cdot k_{2}}{q^{2}}\,(k_{1}\cdot u) .
\]
At $\lambda = -1$: $M_{A}(k_{1}, w) = -\hat\alpha\,(k_{2}\cdot w)$ and $M_{A}(u, k_{2}) = \hat\beta\,(k_{1}\cdot u)$ with $\hat\alpha = P\cdot k_{2}/q^{2}$ and $\hat\beta = P\cdot k_{1}/q^{2} = -\hat\alpha$. Hence, by (iii): the part symmetric in the generators (the only part when the generators commute) is closed with no ghost; the antisymmetric part violates the subsidiary conditions whenever $P\cdot k_{2} \neq 0$ and is closed exactly with the ghost components $\hat\alpha\,c_{1}\bar c_{2} + \hat\beta\,\bar c_{1}c_{2}$; its norm is the transverse sum, $\sum_{i,j}M_{A}(e_{i}, e_{j})^{2} = M_{A}\cdot M_{A} - 2\hat\alpha^{2}$, so the sum over all polarisations overcounts by $2\hat\alpha^{2} = (P\cdot k_{2})^{2}/(2(k_{1}\cdot k_{2})^{2})$. For $\lambda \neq -1$ and generic momenta no ghost components close it. Exact instance: $p = 5\gamma_{0} + \gamma_{1} + 2\gamma_{2} + 2\gamma_{3}$, $p' = -5\gamma_{0} + \gamma_{1} + 2\gamma_{2} + 2\gamma_{3}$ (the annihilation channel), $k_{1} = 5\gamma_{0} + 3\gamma_{1} + 4\gamma_{2}$, $k_{2} = 5\gamma_{0} - 3\gamma_{1} - 4\gamma_{2}$: $\hat\alpha = \tfrac{11}{50}$, $M_{A}\cdot M_{A} = \tfrac{354409}{992250}$, transverse sum $\tfrac{645898}{2480625}$, difference $\tfrac{121}{1250}$.
\end{enumerate}
\emph{Reading.} For the Krein-form premise (KF, \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}), whose clause (K2) adopts the ghost pair and whose clause (K4) defines the physical space as a cohomology: (1) for free gauge fields neither is forced; the Gupta-Bleuler form of clause (K1) with the subsidiary condition gives the same positive space, so there the ghost pair is a choice of presentation. This stands together with Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}(iv): once the pure-gauge direction is asked to be exact for a nilpotent self-adjoint charge (its hypothesis (G)), one ghost pair with that pairing is forced; forced given (G), a presentation without it. (2) Once the pair is adopted its statistics are not a choice: nilpotency on the Fock space needs anticommuting ghost quanta, at order zero in the coupling; this is the requirement to which the stored locality result gives the permission (an anticommuting scalar is local only with weight $-1$, the indefinite form; \claimref{synthesis.locality-of-the-attached-free-fields-fixes-their-statistics}(2)). (3) At second order in a non-abelian coupling, in the covariant description with the form of (K1), the subsidiary condition no longer suffices: with the tree tensor of the stored density (Theorem \claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}) the two-quantum tree vector made by a scalar line leaves the subsidiary subspace, by an amount fixed by the Lie bracket, and lies in the kernel of the free charge only with a ghost-pair component; with it, its norm is the transverse sum, so the refutation condition (a) of the premise does not fire in this channel at tree level. Argued, not proved here: the ghost components $\hat\alpha$, $\hat\beta$ are the ghost-pair tree amplitudes of the Faddeev-Popov rules (they are the contraction of the source $P$ with the antighost's momentum over $q^{2}$, the form of that vertex; cited from memory); the stored one-loop results use the pair through the same count, the orbital part of the gauge coefficient of \claimref{synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces} counting four polarisations less two ghost quanta, which with commuting ghost quanta would be four plus two. The existence of the interacting charge is not addressed. All quantities are real; no imaginary unit occurs. Transport-absent.

## technical
The Krein-form premise for gauge fields has a clause adopting a ghost and antighost pair and a clause defining the physical states as the cohomology of a nilpotent charge. This result asks, in the conventions of the stored quartet theorem, which part of that is forced.

For free fields nothing is. On the polarisation quanta alone, with the Gupta-Bleuler form, the kernel of the subsidiary operator is the polynomial algebra on the vectors orthogonal to the momentum; the form on it is positive semi-definite, its radical is generated by the quantum along the momentum, and the quotient is the Fock space of the transverse plane. That is the stored cohomology, at every number of quanta, for any number of colours and momenta. The ghost pair is then a second presentation of the same space.

If the pair is used, its quanta must anticommute. The second-quantised charge is the derivation extending the one-quantum charge; it squares to zero when the ghost quanta are odd, and with even ghost quanta its square on a polarisation times an antighost is twice the product of their images, which is not zero.

With one quantum at each of two null momenta, a vector of ghost number zero is a tensor on pairs of polarisations and two ghost-pair components. It is closed exactly when contracting the tensor with the first momentum gives minus the first component times the second momentum, and contracting with the second momentum gives the second component times the first momentum. For closed vectors the Krein norm is the square of the tensor plus twice the product of the ghost components, and this equals the sum of squares over the transverse plane.

The tree tensor of two gauge quanta emitted by a scalar line, the second-order Born source of the stored density (a stored result; its reading as the quantum tree amplitude is the standard step), splits into a part symmetric in the two generators and a part along their commutator. The symmetric part obeys both subsidiary conditions. The commutator part does not: its contraction with the first momentum is a multiple of the second momentum, the multiple being the contraction of the sum of the scalar momenta with the second momentum over the invariant mass squared of the pair. So it is closed only with ghost-pair components of that size and opposite signs, and the sum over all polarisations overcounts the physical norm by twice the square of that multiple. With any other coefficient of the gauge field's cubic self-coupling no ghost components close it. An exact instance is checked.

So the ghost clause of the premise is a presentation for free fields, is needed from second order in a non-abelian coupling (shown in one tree channel, with the tree tensor of the stored density, for the covariant form), and its statistics are forced by nilpotency. The result does not construct the interacting charge and treats one channel at tree level. Ledger: transport-absent; the statements are standard and are stored here in the series' conventions with exact checks.

## lay
To describe force fields like those of the strong and weak interactions in a way that treats space and time alike, physicists add fictitious particles called ghosts to their bookkeeping. Ghosts never appear in an experiment; they are there to cancel other fictitious contributions. The series takes this bookkeeping as a premise. This result asks how much of it is really needed.

For force particles that do not interact with each other, the answer is: none. An older and simpler rule, which just discards the unwanted states, gives exactly the same physical states, however many particles there are.

When the force particles interact with each other, as gluons do, the simpler rule breaks. Two gluons produced together (computed here with the rules that follow from the series' own description of the fields, up to the standard step from the classical solution to the quantum rules) come out partly in the unwanted states, by a definite amount fixed by the way the charges fail to commute. In this bookkeeping the books balance only if a ghost pair is produced as well, in a definite amount, and then the count of physical outcomes is exactly right and never negative. The result computes this exactly in the simplest case.

It also shows that ghosts have to be of the "exclusive" kind, like electrons, of which no two can be in the same state, even though they carry no spin. With the other kind the bookkeeping is inconsistent from the start.

None of this is new physics; it was found in the 1960s. It is recorded here in the series' own language, with exact arithmetic checks, to mark which part of the premise is a choice and which is forced.

## one-liner
In the conventions of the stored quartet theorem: the kernel of the subsidiary operator $L$ on the polarisation quanta alone is $S(k^{\perp})$, positive semi-definite with quotient the stored cohomology, so free gauge fields need no ghost; the second-quantised charge is nilpotent exactly when the ghost quanta anticommute; and for two quanta a closed vector $M + \alpha c_{1}\bar c_{2} + \beta\bar c_{1}c_{2}$ has $M(k_{1}, w) = -\alpha\,k_{2}\cdot w$, $M(u, k_{2}) = \beta\,k_{1}\cdot u$ and norm $M\cdot M + 2\alpha\beta$ equal to the transverse sum, the tree tensor of a scalar line (the Born source of the stored density) having $\alpha = -\beta = P\cdot k_{2}/q^{2} \neq 0$ in its commutator part.
