---
id: synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops
kind: claim
version: 1
title: 'Positive physical space as a rank condition: formally stable, lost at rank drops'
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
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_signature_of_the_physical_space_is_p_minus_r_and_q_minus_r
- kind: check
  ref: check.py::check_zero_momentum_has_no_quartets
- kind: check
  ref: check.py::check_every_first_order_deformation_lifts_the_closed_vectors
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, on its first attack item (the interacting charge and positivity
    of its physical space) and on the positivity clause (K4) of the Krein-form premise
    (synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields). The premise is not a premise of this
    result: clauses (i) to (iii) are linear algebra on a graded space with an indefinite form, and the free gluon
    charge enters only as the instance that satisfies hypothesis (H0) and as the model of clause (iv). The
    derivation pins one result, the free Krein form and ghost pair filed in the same run (its clauses (v) and (vi),
    for hypothesis (H0) of the free gluon charges), whose past cone holds no postulate; the stored quartet result,
    which carries an assumes edge to the premise, is not pinned, so the premise is not in the past cone. No assumes
    edge is declared. Kill conditions registered before computing: that an exact
    first-order deformation (self-adjoint, ghost number +1, anticommuting with the free charge) sends a closed
    vector outside the image of the free charge (did not fire: all 106 on the sector checked lift); that a regime
    exists where the hypothesis of the stored quartet result fails (fired: zero momentum, clause (iv)(b); and a
    degenerate ghost matrix, clause (iv)(a), is a model in which positivity fails at isolated couplings). What was
    weaker than a naive reading: clause (iii) is formal in the coupling and says nothing at a finite coupling,
    where clause (ii) applies only to finite-dimensional sectors preserved by the charge and allows exceptional
    couplings; neither constructs the interacting charge. What the result does NOT settle: the existence of a
    nilpotent Krein-self-adjoint interacting charge (renormalisation; nilpotency can fail through an anomaly),
    convergence in the coupling, the identification of the charge on asymptotic states (Kugo and Ojima's
    hypotheses), fields with infinitely many modes (domains), and whether the rank drop of clause (iv)(a) is what
    happens at a Gribov horizon (an argued analogy only). Decisions for the maintainer: (1) whether the formal text
    of the Krein-form premise, clause (K4) and refutation condition (a), should say that, within the setting of clause (iii) (formal series in the coupling, a coupling-independent form,
    the algebraic Fock space of finitely many modes of nonzero null momentum), positivity of
    the interacting physical space follows from the free positivity once a nilpotent self-adjoint charge
    exists as a formal series, nothing being claimed outside that setting, so that what the premise takes as given for the interacting theory is the existence
    of that charge and not positivity as a separate item; (2) whether the open problem's first attack item is
    reworded accordingly; (3) whether the stored quartet result and the stored self-adjoint-charge result should
    say "nonzero null momentum"; (4) whether the remark on zero-frequency modes of a closed spatial section (the
    signed count -1 at zero frequency in the stored Krein-quartet result on the induced coefficient) should cite
    clause (iv)(b). Prior art, not premises, cited from memory and not looked up for this entity: E. Witt's
    decomposition for the signature of the orthogonal of an isotropic subspace modulo it; M. Duetsch and K.
    Fredenhagen, Commun. Math. Phys. 203 (1999), for positivity of the deformed physical space in the sense of
    formal power series; T. Kugo and I. Ojima (1979, the stored reference KugoOjima1979); V. N. Gribov (1978, the
    stored reference Gribov1978) for the horizon. No novelty is claimed; what is new to the store is the rank rule
    as the criterion, the statement that the stored free charges satisfy the hypothesis of the formal theorem, and
    the two counter-models with exact checks. Ledger: transport-absent.
---

## formal
\emph{Setting.} A real vector space $V = \bigoplus_{n \in \mathbb{Z}}V^{n}$ (the grading is the ghost number) with a symmetric bilinear form $\langle\ ,\ \rangle_{K}$ such that $\langle V^{m}, V^{n}\rangle_{K} = 0$ unless $m + n = 0$; a linear map $Q$ of degree $+1$ with $Q^{2} = 0$ and $\langle Qx, y\rangle_{K} = \langle x, Qy\rangle_{K}$; $H^{n}(Q) = (\ker Q \cap V^{n})/QV^{n-1}$. The Fock spaces and free charges of Theorem \claimref{synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta} are of this kind.
\begin{enumerate}
\item[(i)] \emph{(The rank rule; proved.)} Let $V^{-1}, V^{0}, V^{1}$ be finite-dimensional, the form nondegenerate on $V^{0}$ with signature $(p, q)$, the pairing of $V^{1}$ with $V^{-1}$ nondegenerate, and $r$ the rank of $Q: V^{-1} \to V^{0}$. Then $QV^{-1}$ is totally isotropic, $\ker Q \cap V^{0}$ is its orthogonal in $V^{0}$, the form on $\ker Q \cap V^{0}$ has radical $QV^{-1}$, and the form on $H^{0}(Q)$ is nondegenerate of signature $(p - r, q - r)$. So $r \le \min(p, q)$, the physical space $H^{0}(Q)$ is positive definite exactly when $r = q$, and otherwise it has exactly $q - r$ negative directions.
\item[(ii)] \emph{(Families; proved.)} Let $Q(g)$ be as in (i) for every real $g$, with the same form, its matrix polynomial in $g$. If $H^{0}(Q(g_{0}))$ is positive definite for one $g_{0}$, then $H^{0}(Q(g))$ is positive definite for all $g$ outside a finite set $E$, and for $g$ in $E$ the rank $r(g)$ is smaller than $q$ and $H^{0}(Q(g))$ has $q - r(g) > 0$ negative directions and dimension $p + q - 2r(g)$.
\item[(iii)] \emph{(Formal deformations, any dimension; proved.)} Let $Q(g) = \sum_{j \ge 0}g^{j}Q_{j}$ be a formal series of maps of degree $+1$, each $Q_{j}$ self-adjoint for the form, the form not depending on $g$, with $Q(g)^{2} = 0$, acting on the formal series $V[[g]]$, and assume (H0): $H^{n}(Q_{0}) = 0$ for every $n \neq 0$. Then: (a) $H^{n}(Q(g)) = 0$ for $n \neq 0$; (b) every $x_{0}$ in $\ker Q_{0} \cap V^{0}$ is the term of order zero of a series $x = x_{0} + gx_{1} + \dots$ with $Q(g)x = 0$; (c) $H^{0}(Q(g))$ has no $g$-torsion; (d) taking the term of order zero induces an isomorphism $H^{0}(Q(g))/gH^{0}(Q(g)) \cong H^{0}(Q_{0})$, and a choice of lifts gives an isomorphism $\Lambda: H^{0}(Q_{0})[[g]] \to H^{0}(Q(g))$ of modules over $\mathbb{R}[[g]]$; (e) the form is defined on $H^{0}(Q(g))$ with values in $\mathbb{R}[[g]]$, its term of order zero is the form of $H^{0}(Q_{0})$, and if that form is positive definite then every nonzero class $\xi$ has $\langle\xi, \xi\rangle_{K} = g^{2m}(a + O(g))$ with $a > 0$. The free gluon charges of the stored theorem (finitely many nonzero null momenta, any colours) satisfy (H0) with a positive definite $H^{0}$, on the algebraic Fock space of finitely many modes (Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}(v), (vi)).
\item[(iv)] \emph{(Two counter-models; computed.)} (a) \emph{A degenerate ghost matrix.} For two colours at one nonzero null $k$, with polarisation quanta $u \otimes e_{b}$ of Krein form $-(u\cdot w)\delta_{ab}$ and ghost pairs with $\langle c_{a}, \bar c_{b}\rangle_{K} = \delta_{ab}$, and a real matrix $A$, let $Q_{1}(u \otimes e_{b}) = -(k\cdot u)\sum_{a}A_{ab}c_{a}$ and $Q_{1}\bar c_{a} = \sum_{b}A_{ab}\,k \otimes e_{b}$ ($A = 1$ is the stored charge). It is nilpotent and self-adjoint for every $A$, and on one quantum $r = \operatorname{rank}A$ with $(p, q) = (6, 2)$. For $A = \bigl(\begin{smallmatrix}1 & g\\ g & 1\end{smallmatrix}\bigr)$, a polynomial family through the stored charge at $g = 0$: the physical space on one and two quanta has signature $(4, 0)$ and $(10, 0)$ for $g = 0, \tfrac12, 2$, and $(5, 1)$ and $(16, 6)$ at $g = \pm 1$, where the rank drops from $2$ to $1$ and from $15$ to $9$; there $u \otimes (e_{1} - e_{2})$ (at $g = 1$) is closed for every polarisation $u$, the timelike one included. (b) \emph{Zero momentum.} At $k = 0$ the charge of the stored theorem vanishes, $r = 0$, and the physical space is the whole space: signature $(6, 2)$ and $(25, 15)$ on one and two quanta of two colours. The stored homotopy needs a vector $\bar k$ with $k\cdot\bar k = 1$ and does not exist at $k = 0$.
\end{enumerate}
\emph{Reading.} For the Krein-form premise (KF, \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}), clause (K4): positivity of the physical space is the rank condition $r = q$, that the image of the charge in ghost number zero is as large as the negative part of the form allows. By (iii), with the free positivity of the pinned result, the physical space of any nilpotent Krein-self-adjoint charge that is a formal deformation of the free one is positive in the sense of formal power series, with the same size as the free one; so for the interacting theory in perturbation theory what remains to be taken as given is the existence of such a charge (its nilpotency after renormalisation, which an anomaly would break, and its self-adjointness), not positivity as a further item. Within the setting of (iii) (formal series in the coupling, a coupling-independent form, the algebraic Fock space of finitely many modes of nonzero null momentum) refutation condition (a) can then be met only through a failure of nilpotency or of self-adjointness; outside it (a finite coupling, infinitely many modes, modes of zero momentum, where (iv)(b) shows the free hypothesis already fails) nothing is claimed. At a finite coupling (ii) and (iv)(a) say what can go wrong: a drop of the rank at isolated couplings, each lost unit of rank giving one negative-norm physical state. Argued, not proved: a degenerate ghost matrix is the finite model of a Faddeev-Popov operator with a zero mode, the situation at a Gribov horizon (Fact \claimref{synthesis.imported-brst-kugo-ojima-strocchi-and-gribov}(iv)). (iv)(b) marks the scope of the stored free positivity: nonzero momenta; a mode of zero frequency (which a closed spatial section has) is not covered by the oscillator model at all. Nothing here constructs the interacting charge or bounds a radius of convergence. All quantities are real. Transport-absent.

## technical
The Krein-form premise requires the physical space of gauge fields, the cohomology of the charge at ghost number zero, to be positive. The store proves this for the free charges. This result says what positivity is as a condition on the charge, how it behaves when the charge is changed, and where it fails.

On a space graded by ghost number, with an indefinite form pairing opposite ghost numbers and a nilpotent self-adjoint charge, the image of the charge in ghost number zero is an isotropic subspace, the kernel there is its orthogonal, and the cohomology carries a nondegenerate form whose signature is that of the whole ghost-number-zero space with the rank of the charge subtracted from both entries. So the physical space is positive exactly when the rank equals the number of negative directions, and otherwise each missing unit of rank is one negative-norm physical state.

Two consequences. For a charge depending polynomially on a coupling in a finite-dimensional sector, positivity at one value of the coupling gives positivity at all but finitely many values, because the rank is maximal off the zeros of a polynomial. And for a charge given as a formal power series in the coupling, on a space of any dimension, if the free charge has cohomology at ghost number zero only, then so has the deformed one; every free physical state extends order by order to a closed series, the deformed physical space is the free one with series coefficients, and its form is the free form to leading order, hence positive in the sense of formal series. The stored free charges of gluons and massive vectors satisfy the hypothesis through their contracting homotopy. The proof is the standard successive approximation: each obstruction is a closed vector of ghost number one, which is exact.

So in perturbation theory the positivity clause of the premise is not an independent assumption for the interacting theory: it follows from the stored free result once a nilpotent self-adjoint interacting charge exists. That existence is not shown here.

Two exact counter-models mark the limits. A charge whose ghost part is twisted by a matrix that becomes singular at isolated couplings is nilpotent and self-adjoint throughout, positive at zero coupling, and has negative-norm physical states exactly at the singular couplings. And at zero momentum the free charge vanishes, so the whole indefinite space is physical; the stored positivity theorem needs a nonzero null momentum.

The checks compute signatures and ranks exactly on sectors of one and two quanta of two colours, and solve for all first-order deformations of the free charge on a sector, verifying that each one sends closed vectors to exact ones. Ledger: transport-absent; the content is standard.

## lay
In the usual description of force fields some of the bookkeeping states have negative "length", and the theory is acceptable only if none of these survive among the physical states. The series proves this for force particles that do not interact. This result looks at what happens when they do.

First it gives a simple test. The rule that removes unphysical states is carried by one operator. Count how many independent states that operator produces among the neutral ones, and compare with the number of negative-length directions there. If the two numbers agree, all physical states have positive length. Each unit by which the first number falls short is one physical state of negative length.

Then two consequences. If the interaction is switched on step by step, in the way physicists do their approximations, the physical states stay positive at every step of the approximation (this is a statement about the series of approximations, not about its sum), automatically, provided the operator keeps its two defining properties. So the real question about interacting fields is whether such an operator exists, not whether positivity survives. And if the strength of the interaction is treated as an actual number, positivity can fail only at isolated special values, where the count drops.

Two worked examples show the failures: a model in which the ghost part of the operator degenerates at a special interaction strength, and the case of zero momentum, where the operator vanishes and nothing is removed at all.

The mathematics is standard. It is recorded here to make precise which part of the series' premise about force fields is still an assumption.

## one-liner
For a nilpotent Krein-self-adjoint charge $Q$ on a ghost-graded space whose form has signature $(p, q)$ at ghost number zero, the physical space $H^{0}(Q)$ has signature $(p - r, q - r)$, $r$ the rank of $Q$ into ghost number zero, so it is positive exactly when $r = q$; a polynomial family positive at one coupling is positive off a finite set; a formal deformation $Q(g)$ of a charge with cohomology only at ghost number zero (the stored free charges) has $H^{0}(Q(g)) \cong H^{0}(Q_{0})[[g]]$ with the free form to leading order; a degenerate ghost matrix and zero momentum are exact models where the rank drops and negative-norm physical states appear.
