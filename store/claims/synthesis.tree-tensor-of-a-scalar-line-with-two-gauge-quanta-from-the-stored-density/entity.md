---
id: synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density
kind: claim
version: 1
title: 'Tree tensor of a scalar line with two gauge quanta, from the stored density'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, scattering-amplitudes, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting (continued)
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_module_and_algebra_are_the_stored_ones
- kind: check
  ref: check.py::check_born_tensor_of_the_stored_lagrangian_is_the_stored_tree_tensor
- kind: check
  ref: check.py::check_coefficients_are_forced_by_the_lagrangian
lineage:
  motivated_by:
  - synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
extraction:
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Before merging, version kept: the pin of the ghost-quanta result is dropped and its two premise() calls removed (the result is cited by mention for the definitions of tau_1, tau_2, sigma, P and q^2, which the check builds itself), because the ghost-quanta result now pins this one in place of its Hypothesis (T) and the two pins would form a cycle; nothing this result proves rests on the ghost-quanta result.'
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, for its attack item on the tree rules of scalar matter: clause
    (iv) of the ghost-quanta result (synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order)
    is proved for explicit tensors that are the tree tensors under its Hypothesis (T), the standard tree rules of
    a minimally coupled scalar, which the store did not derive. Route: the Born series of the field equations of
    the stored density, solved order by order in plane waves of the field theory's unit $I_{4}$, with the vertex
    forms taken as the multilinear parts of the terms of the density; no symmetry factor or vertex convention is
    chosen, and the coefficient of the cubic self-coupling is an output. Two independent computations agree: the
    proof below, for any real module, and the check, which forms the cubic vertex as the polarisation of the
    stored geometric-algebra term $\kappa_{ab}\langle(\nabla\wedge A^{a})\,\tfrac{g}{2}f_{cd}{}^{b}A^{c}\wedge A^{d}\rangle_{0}$
    on the stored doublet with $\su(2) \oplus \uu(1)$ (an earlier exact script with a hand-written current on
    $\so(3)$ in a skew basis gave the same). Kill conditions registered before computing, neither fired: (a)
    the Born tensor of the stored density is not the tensor of clause (iv) (another coefficient of the cubic
    term, of the contact term, or another propagator); (b) the result depends on a normalisation the store does
    not fix (the factor $\tfrac12$ of the density, the gauge parameter, the invariant form). On (b): the Born
    source is independent of all three (the gauge parameter on shell, because $P\cdot(k_{1} + k_{2}) = Q(p) -
    Q(p') = 0$); the canonical normalisation enters only the relation of a field amplitude to a one-quantum state.
    Cross-check: $\lambda = -1$ is also the only value for which clause (iv) of the ghost-quanta result finds the
    tensor closed with ghost components, so closure and the density agree. What is not proved here: that the
    quantum tree amplitude between one-quantum states is this classical Born source (the textbook correspondence
    of tree graphs with the classical field equations; Boulware and Brown, Phys. Rev. 172 (1968) 1628, cited from
    memory, not read for this entity); loops; the other tree channels. Decision for the maintainer: clause (iv) of
    the ghost-quanta result may replace Hypothesis (T) by a pin of this result, its tensor then being the Born
    source of the stored density, with the quantum reading of the Born source named as the one remaining
    standard step. Prior art, cited from memory: the scalar-electrodynamics and Yang-Mills Feynman rules of any
    textbook (for example Peskin and Schroeder 1995, chs. 9 and 16). The two-doublet BRST result is cited by mention and not pinned: its past cone holds nine postulates unrelated to
    this computation, and the density's quadratic part is derived in the proof instead of quoted from its clause
    (v); so a pin of this result by the ghost-quanta result adds no postulate to that cone. No novelty is claimed. Ledger:
    transport-absent.
---

## formal
Units of the store, $\Cl(1,3)$ with signature $(+,-,-,-)$, and the field theory's unit $I_{4}$ ($I_{4}$ a coefficient, the right unit on vectors; numbers read in $\mathrm{span}\{1, I_{4}\}$; a plane wave is $e^{I_{4}k\cdot x}$ and a derivative of it gives $I_{4}k$ as a coefficient). Let a Lie algebra with basis $T_{a}$, $[T_{a}, T_{b}] = f_{ab}{}^{c}T_{c}$, and a nondegenerate ad-invariant symmetric form $\kappa_{ab}$ act on a real module with a positive form $\langle\,,\rangle$ by generators $X_{a}$ antisymmetric for it, $[X_{a}, X_{b}] = f_{ab}{}^{c}X_{c}$. Take the density of Theorem \claimref{synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge}(iii), (iv) (cited by mention, not pinned) with the Yang-Mills term of Theorem \claimref{synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent}, at the vacuum $v = 0$ with the invariant potential $V = \tfrac{m^{2}}{2}\langle\phi, \phi\rangle$ (allowed by clause (iii) of that theorem), for which the 't Hooft term vanishes and the gauge fixing is $-\tfrac{1}{2\xi}\kappa_{ab}(\nabla\cdot A^{a})(\nabla\cdot A^{b})$,
\[
\mathcal{L} = \tfrac12\kappa_{ab}\langle F^{a}F^{b}\rangle_{0} - \tfrac{1}{2\xi}\kappa_{ab}(\nabla\cdot A^{a})(\nabla\cdot A^{b}) + \tfrac12\langle D_{\mu}\phi, D^{\mu}\phi\rangle - \tfrac{m^{2}}{2}\langle\phi, \phi\rangle,
\]
$F^{a} = \nabla\wedge A^{a} + \tfrac{g}{2}f_{bc}{}^{a}A^{b}\wedge A^{c}$, $D_{\mu}\phi = \partial_{\mu}\phi + gA^{a}_{\mu}X_{a}\phi$. Let $p = p' + k_{1} + k_{2}$ with $Q(p) = Q(p') = m^{2}$, $Q(k_{1}) = Q(k_{2}) = 0$, $p\cdot k_{1}$, $p\cdot k_{2}$, $k_{1}\cdot k_{2}$ nonzero, and $\tau_{1}$, $\tau_{2}$, $\sigma$, $P$, $q^{2}$ the tensors and momenta defined in clause (iv) of Theorem \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order} (cited by mention for those definitions and not pinned: that result pins this one in place of its Hypothesis (T)). Solve the field equations of $\mathcal{L}$ to second order in $g$ about the free waves $\phi_{0} = v\,e^{-I_{4}p\cdot x}$, $A^{c} = \delta^{c}_{a}\,u\,e^{I_{4}k_{1}\cdot x} + \delta^{c}_{b}\,w\,e^{I_{4}k_{2}\cdot x}$ (the Born series), and let $s$ be the amputated source of the scalar wave $e^{-I_{4}p'\cdot x}$ at order $g^{2}$ bilinear in the two gauge waves, $(m^{2} - Q(p'))\phi_{2} = g^{2}s$. Then:
\begin{enumerate}
\item[(i)] \emph{(Proved.)} At first order the scalar wave of momentum $p - k_{1}$ is $\phi_{1} = g\,I_{4}\,\frac{(2p - k_{1})\cdot u}{2p\cdot k_{1}}\,X_{a}v$ (the emission vertex $I_{4}(p_{\mathrm{in}} + p_{\mathrm{out}})\cdot u\,X_{a}$, the propagator $(Q - m^{2})^{-1}$), and likewise at $p - k_{2}$; at the gauge parameter one the gauge wave of momentum $q = k_{1} + k_{2}$ is $A^{c}_{1} = g\,I_{4}\,f_{ab}{}^{c}\,V/Q(q)$, $V = (u\cdot w)(k_{1} - k_{2}) + ((k_{1} + 2k_{2})\cdot u)\,w - ((2k_{1} + k_{2})\cdot w)\,u$, the three-gauge vertex of the Yang-Mills term; for any $\xi$ it differs from this by a multiple of $q$.
\item[(ii)] \emph{(Proved.)} $s = \bigl(X_{b}X_{a}\,\tau_{1} + X_{a}X_{b}\,\tau_{2} - \{X_{a}, X_{b}\}\,(u\cdot w) + \lambda\,[X_{a}, X_{b}]\,\sigma\bigr)v$ with $\lambda = -1$, for every $\xi$, every nondegenerate invariant $\kappa$ and every normalisation $c\,\kappa_{ab}\langle F^{a}F^{b}\rangle_{0}$, $c \neq 0$, of the Yang-Mills term; $s$ has no $I_{4}$ part. So the tensor of Theorem \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(iv) is the Born tensor of the stored density, with its emission vertex, contact term $-\{X_{a}, X_{b}\}(u\cdot w)$, cubic coefficient $\lambda = -1$ and propagator.
\item[(iii)] \emph{(Computed.)} On the stored doublet (the even subalgebra of $\Cl(3,0)$, $\rho(T_{a})\phi = T_{a}\phi$ for $T_{1,2,3} = \tfrac12e_{12}, \tfrac12e_{20}, \tfrac12e_{01}$, hypercharge $\phi \mapsto y\,\phi e_{12}$, $\kappa_{ab} = -\langle T_{a}T_{b}\rangle_{0}$), with the cubic vertex formed from the stored term as the polarisation of $\kappa_{ab}\langle(\nabla\wedge A^{a})\tfrac{g}{2}f_{cd}{}^{b}A^{c}\wedge A^{d}\rangle_{0}$: (ii) holds exactly at the stored instance of the annihilation channel and at a Compton channel ($p = 4\gamma_{0}$, $k_{1} = -4\gamma_{0} - 4\gamma_{3}$, $k_{2} = \tfrac{4}{7}(5\gamma_{0} + 4\gamma_{1} + 3\gamma_{3})$), for colour pairs within $\su(2)$ and with the hypercharge; doubling the cubic term gives $\lambda = -2$, dropping the contact term breaks the symmetric part, and $\xi = 3, \tfrac12$ change nothing.
\end{enumerate}
\emph{Reading.} Hypothesis (T) of Theorem \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(iv) asked for the tree rules of a minimally coupled scalar; they are those of the stored density, and the coefficient $\lambda = -1$ that clause found to be the only one closing the two-quantum vector with ghost components is the one the Yang-Mills term gives. What stays outside this result is the quantum reading of the Born source as the tree amplitude between one-quantum states, the standard correspondence of tree graphs with the classical field equations (argued, not proved here). The derivation is in real geometric algebra with numbers in $\mathrm{span}\{1, I_{4}\}$. Transport-absent.

## technical
The second-order emission of two gauge quanta by a charged scalar line, in a non-abelian gauge theory, is computed from the density stored with the field-level BRST results: the Yang-Mills term with its invariant form, a covariant gauge fixing, and the scalar kinetic term with the covariant derivative. The field equations are solved in plane waves to second order in the coupling. At first order the scalar picks up one quantum through the emission vertex, the sum of its incoming and outgoing momenta contracted with the polarisation, and propagates off shell; the gauge field picks up a wave at the sum of the two momenta through the cubic term, the standard three-gauge vertex. At second order three kinds of term reach the outgoing scalar: two successive emissions in either order, the contact term from the square of the gauge field in the covariant derivative, and the emission of the second-order gauge wave. Their sum is the tensor used, as a hypothesis, in the stored result on ghost quanta at second order, with the coefficient of its commutator term equal to minus one. Nothing depends on the gauge parameter on shell, on the normalisation of the Yang-Mills term or on the invariant form. An exact computation on the stored doublet of the weak and hypercharge factors confirms it in an annihilation channel and in a Compton channel, and shows that a changed cubic or contact coefficient fails. So the hypothesis of that result is a consequence of the stored density, up to the standard identification of classical tree solutions with quantum tree amplitudes. Standard physics; transport-absent.

## lay
When a charged particle gives off two particles of a force field like the strong or weak force, the probability is worked out from a small set of rules: how the particle emits one force particle, how it can emit two at once, and how force particles of these kinds interact with each other. An earlier result in the series used these rules without deriving them. This result derives them from the series' own description of the fields, up to the standard step that identifies the step-by-step classical solution with the quantum rules, by solving the field equations step by step, and finds exactly the rules that were assumed, including the one number (minus one) that fixes how the force particles interact with each other. That number is also the only one for which the earlier result's bookkeeping with ghost particles balances, so the two agree. This is textbook physics, recorded in the series' language with exact checks.

## one-liner
The second-order Born source of a scalar line emitting two gauge quanta, from the stored density $\tfrac12\kappa\langle FF\rangle_{0}$ plus gauge fixing plus $\tfrac12\langle D\phi, D\phi\rangle - \tfrac{m^{2}}{2}\langle\phi,\phi\rangle$, is $X_{b}X_{a}\tau_{1} + X_{a}X_{b}\tau_{2} - \{X_{a}, X_{b}\}(u\cdot w) - [X_{a}, X_{b}]\sigma$, the tensor of the stored ghost-quanta clause (iv) with $\lambda = -1$, independent of the gauge parameter, the invariant form and the normalisation; computed exactly on the stored doublet in two channels.
