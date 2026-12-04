---
id: synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy
kind: claim
version: 1
title: 'Matsubara frequencies of every array, and the weight clause as their real-time copy'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, car-algebra]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to bring the standard solutions of the open problems into the graph, and the question of which standard object carries the weights kappa(k + 1/2) and whether the count follows from the standard entropy)
- name: Claude Fable 5.2
  role: proposal (the routes and kill conditions)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proof, checks and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.singularity.geometric-modular-condition-g
derivations:
- name: main
  uses:
  - singularity.two-kms-functionals-sign@7
  - synthesis.imported-hurwitz-zeta-values-and-dirichlet-l-functions-as-hurwitz-sums@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_kms_on_one_mode_gives_fermi_and_an_antiperiodic_imaginary_time_function
- kind: check
  ref: check.py::check_only_matsubara_frequencies_occur_each_with_a_nonzero_coefficient
- kind: check
  ref: check.py::check_every_array_has_the_matsubara_set_and_self_duality_holds_only_at_the_weight_clause
- kind: check
  ref: check.py::check_the_entropy_separates_two_arrays_with_one_matsubara_set
- kind: check
  ref: check.py::check_regularised_matsubara_determinant_of_a_zero_weight_mode_is_two
- kind: check
  ref: check.py::check_euclidean_determinant_ratio_against_cosh_within_brackets
- kind: check
  ref: check.py::check_binomial_coefficients_give_no_multiplicative_anomaly
lineage:
  motivated_by:
  - singularity.q-joint-quasi-freeness-s-wave
  - synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
  - synthesis.half-integer-weight-array-carries-half-ln2
  - state-selection.where-fermi-dirac-comes
  - synthesis.imported-wald-noether-charge-entropy
extraction:
  open_problem: op.residue-killing-weights
  note: >-
    Filed against op.residue-killing-weights, for the request of 4 December 2026 to bring the standard
    solution into the graph: the weights kappa(k + 1/2) as the fermionic Matsubara frequencies of the
    Euclidean (imaginary Killing time) decomposition of a KMS state at the Hawking temperature, and the
    entropy A/4 from Wald's Noether charge or the Euclidean action. The question was which standard object
    carries the weights as a theorem, whether the weight clause of Premise (Q) version 4 then becomes a
    theorem or a definition about that object, and whether the count unit (one counted unit is two arrays)
    then follows from the standard entropy. Kill conditions registered before computing: (W1) the standard
    object carrying the weights is not the one the counting dependants use; (W2) some Matsubara coefficient
    vanishes for some real weight, so that 'each once' fails; (W3) the standard entropy depends on the number
    of arrays per light ray. W1 FIRED, in the sharp form of clause (ii): the Matsubara set is kappa(Z + 1/2)
    for every array at the Hawking temperature, whatever its real weights, while the counting dependants use
    the array's Gibbs entropy, a function of the real weights, which separates two arrays with one Matsubara
    set. W2 did not fire (clause (i): every coefficient is 2/(w - I_4 nu_n), never zero, also at w = 0). W3
    did not fire (the Wald entropy is the same for every count of arrays per unit, clause (iii) of the
    area-law entity filed alongside), so the count unit does not follow from the standard entropy. What the result settles: the
    weight clause is the real-time copy of the antiperiodicity that the KMS condition gives every array in
    imaginary time (clause (iii)); within the affine law it says that the array's real Killing spectrum is its
    own Matsubara spectrum, so it can be restated as the defining property of the counted array (the
    self-dual array); the identification of the horizon's counted modes with that array remains premise
    content of (Q), and the clause is not a consequence of the KMS condition. What was already stored and is not claimed: that the
    weights of (Q) are the fermionic Matsubara frequencies and the sign R_{2 pi} = -1 (a remark in
    synthesis.half-integer-weight-array-carries-half-ln2 and state-selection.where-fermi-dirac-comes); that
    the equivalence (iii)(a)<=>(b) and the affine classification are already in the text of (Q) v4 ('Taken
    alone the sentence holds exactly when every weight lies in kappa(Z + 1/2)') and in
    synthesis.q-splits-maximum-entropy-affine-weights (ii), (iv), so that what (iii) adds is (c) and the
    Matsubara wording; that
    the numbers kappa(k + 1/2), k >= 0, are the relaxation rates of the exterior state and that the weight
    clause is the pair (2 pi/kappa, -1) of real Killing time (synthesis.split-of-q-under-the-edge-premise-and-
    the-window-reading, clauses (ii), (iv)); that the array is the fixed point of the exchange of the two
    periods (the twist-integral theorem and the half-integer result). What is added: the exact Matsubara
    coefficients of one mode of any weight, the statement that the Matsubara set does not depend on the
    array and does not fix its entropy, the equivalence of the weight clause with 'every real weight is a
    Matsubara frequency of the array's own KMS state', and the zeta-regularised Matsubara determinant of a
    zero-weight mode (2, for every beta) from the stored Hurwitz Fact, with no use of zeta'(0). Units: the
    single-mode KMS result pinned here is stated on the atom's mode factor with the unit J = e_2 e_3 (U2);
    the arrays here are abstract mode arrays with the unit I_4 (U1), as in the split of (Q); the computation
    is the same with either unit, and the two are not identified. Literature, prior art and not premises:
    T. Matsubara, 'A New Approach to Quantum-Statistical Mechanics', Prog. Theor. Phys. 14 (1955) 351 (title
    and journal confirmed on 4 December 2026 through a search listing; volume and page from memory) for the
    imaginary-time formalism; the KMS condition (Kubo 1957, Martin and Schwinger 1959, Haag, Hugenholtz and
    Winnink 1967; cited from memory); the zeta-regularised determinant (Ray and Singer 1971; cited from
    memory); Euler's product for cosh (DLMF 4.36.2, https://dlmf.nist.gov/4.36.E2, verified by the referee and not
    read in the drafting session), used only for the value in clause (iv)(b), which is therefore labelled
    computed, and the completeness of the trigonometric
    system on an interval, used only for the L^2 expansion in clause (i), are classical and cited from
    memory, not stored. Decisions for the maintainer: (1) decided on 4 December 2026: the weight clause of (Q) is reworded as an identification of the counted
    array (the array whose real Killing spectrum is its own Matsubara spectrum at the Hawking temperature),
    which changes the wording and not the content, the identification remaining premise content; (2)
    whether the open-problem record takes the Reading's paragraph on the Euclidean reading of the registered
    unit as an argued remark (the species independence of the Wald entropy is the proved clause (iii) of
    synthesis.area-law-repointed-to-the-noether-charge-entropy, cited and not repeated); (3) whether Euler's product for cosh is to be imported as a Fact (DLMF 4.36.2) so that the
    value in clause (iv)(b) is proved from stored material rather than computed. Transport-absent: thermal field theory of a free Fermi
    mode and the Hurwitz zeta function; nothing of the transport, the completion or the conformal spinors is
    used.
---

## formal
Units $\hbar = c = 1$; numbers are read in $\mathrm{span}\{1, I_{4}\}$ (the unit principle, U1). \emph{Setting.} A \emph{mode} is a pair $c, c^{*}$ with $\{c, c^{*}\} = 1$, $c^{2} = 0$, and phase flow $\alpha_{t}(c) = e^{-I_{4}t\omega}c$ of real weight $\omega$; an \emph{array} is a family $\{c_{k}\}_{k \in \Z}$ of mutually anticommuting modes of weights $\omega_{k}$ with the product flow, and $\mathcal{A}(\delta, r)$ is the array with $\omega_{k} = \tfrac{\kappa}{r}(k + \delta)$, $\delta \in [0, 1)$, $r > 0$ (the arrays of the split of (Q), Theorem \claimref{synthesis.split-of-q-under-the-edge-premise-and-the-window-reading}); $\mathcal{A}(\tfrac12, 1)$ has the weights of Premise (Q) (\claimref{singularity.q-joint-quasi-freeness-s-wave}) and $\mathcal{A}(0, 1)$ those of its version 2. A state $\nu$ is KMS at $\beta > 0$ if $\nu(x\,\alpha_{I_{4}\beta}(y)) = \nu(yx)$ for $x, y$ in the algebra of finitely many modes, on which the flow is entire. For $\beta > 0$ put $\nu_{n} = \tfrac{2\pi}{\beta}(n + \tfrac12)$, $n \in \Z$, the \emph{Matsubara frequencies}, and $M_{\beta} = \{\nu_{n}\}$. For one mode in a state $\nu$ put $G(\tau) = \nu(\alpha_{-I_{4}\tau}(c)\,c^{*})$ for $0 < \tau < \beta$ and $G(\tau) = -\nu(c^{*}\alpha_{-I_{4}\tau}(c))$ for $-\beta < \tau < 0$ (imaginary Killing time). The \emph{Gibbs state} of an array at $\beta$ is the product of the modes' KMS states, with entropy $\sum_{k}s(\beta\omega_{k})$, $s(x) = \ln(1 + e^{-x}) + x/(1 + e^{x})$.
\begin{enumerate}
\item[(i)] \emph{(One mode: only the Matsubara frequencies occur, each with a nonzero coefficient; proved.)} If $\nu$ is KMS at $\beta$ on one mode of weight $\omega \in \R$, then $\nu(c^{*}c) = n := (1 + e^{\beta\omega})^{-1}$, $G(\tau) = (1 - n)e^{-\omega\tau}$ on $(0, \beta)$ and $-n\,e^{-\omega\tau}$ on $(-\beta, 0)$, and $G(\tau - \beta) = -G(\tau)$ for $0 < \tau < \beta$. On the circle of length $2\beta$ its Fourier coefficients $\hat G(\mu) = \int_{-\beta}^{\beta}e^{I_{4}\mu\tau}G(\tau)\,d\tau$ at $\mu = \pi m/\beta$, $m \in \Z$, are
\[
\hat G\bigl(\tfrac{\pi m}{\beta}\bigr) = 0 \quad (m \text{ even}), \qquad \hat G(\nu_{n}) = \frac{2}{\omega - I_{4}\nu_{n}} \neq 0 \quad (m = 2n + 1),
\]
so $G(\tau) = \tfrac{1}{\beta}\sum_{n \in \Z}e^{-I_{4}\nu_{n}\tau}(\omega - I_{4}\nu_{n})^{-1}$ in $L^{2}(-\beta, \beta)$: every Matsubara frequency occurs, once, for every real weight, $\omega = 0$ included, and no other frequency occurs.
\item[(ii)] \emph{(Every array has the same Matsubara set, which does not fix its entropy; proved.)} In a KMS state at $\beta = 2\pi/\kappa$ every mode of every array satisfies (i) with $\nu_{n} = \kappa(n + \tfrac12)$: the Matsubara set is $\kappa(\Z + \tfrac12)$ for every family of real weights, in particular for every $\mathcal{A}(\delta, r)$ and for version 2 of (Q). The Gibbs entropy is not a function of that set: $\mathcal{A}(0, 1)$ carries at least $\ln 2$ and $\mathcal{A}(\tfrac12, 1)$ less than $\tfrac25$.
\item[(iii)] \emph{(The weight clause is the real-time copy of the KMS antiperiodicity; proved.)} For every array and $\beta > 0$ the following are equivalent: (a) $\alpha_{\beta}$ is the grading, $c_{k} \mapsto -c_{k}$ for all $k$ (at $\beta = 2\pi/\kappa$, the weight clause of (Q) version 4); (b) every real weight lies in $M_{\beta}$, that is, every real weight of the array is a Matsubara frequency of its own KMS state at $\beta$; (c) in a KMS state at $\beta$, every real-time function $F_{k}(t) = \nu(\alpha_{t}(c_{k})\,c_{k}^{*})$ satisfies $F_{k}(t + \beta) = -F_{k}(t)$, the relation that (i) gives $G$ in imaginary time, at the same period. Within the affine law $\omega_{k} = ck + d$, $k \in \Z$, $c > 0$, $0 \le d < c$: (b) holds exactly when $c = \tfrac{2\pi}{\beta}m$ for a positive integer $m$ and $d \in \tfrac{\pi}{\beta}(2\Z + 1)$, and the real spectrum equals $M_{\beta}$, each value once, exactly when $(c, d) = (\tfrac{2\pi}{\beta}, \tfrac{\pi}{\beta})$, which at $\beta = 2\pi/\kappa$ is $\mathcal{A}(\tfrac12, 1)$. So the weight clause is equivalent to: every real weight of the array is a Matsubara frequency of its own KMS state at $2\pi/\kappa$ (the self-dual array). It is not a consequence of the KMS condition, which every array satisfies. It can be restated as the defining property of the counted array, but the identification of the horizon's counted modes with that array remains premise content of (Q).
\item[(iv)] \emph{(The Euclidean determinant; (a) and the first two sentences of (b) proved, (a) given the Hurwitz Fact; the value in (b) computed.)} (a) $Z_{\beta}(s) = \sum_{n \ge 0}\nu_{n}^{-2s}$ continues analytically to $s = 0$ with $Z_{\beta}(0) = 0$ and $Z_{\beta}'(0) = -\ln 2$ for every $\beta$, so the zeta-regularised Matsubara determinant of a zero-weight mode, $D_{\beta}(0) = \prod_{n \in \Z}(-I_{4}\nu_{n}) := \exp(-Z_{\beta}'(0))$ (the factors $n$ and $-1-n$ paired, $(-I_{4}\nu_{n})(I_{4}\nu_{n}) = \nu_{n}^{2}$), equals $2$, the trace of the identity on the mode's two states, for every $\beta$. (b) For real $\omega$ put $D_{\beta}(\omega) := D_{\beta}(0)\prod_{n \ge 0}(1 + \omega^{2}/\nu_{n}^{2})$. It is the zeta-regularised determinant $\exp(-Z_{\beta,\omega}'(0))$ of $\{\nu_{n}^{2} + \omega^{2}\}_{n \ge 0}$, $Z_{\beta,\omega}(s) = \sum_{n \ge 0}(\nu_{n}^{2} + \omega^{2})^{-s}$, with no multiplicative anomaly (proved). Its value $D_{\beta}(\omega) = 2\cosh(\beta\omega/2) = \operatorname{Tr}e^{-\beta\omega(c^{*}c - \frac12)}$, the partition function of the mode in the symmetric ordering, whose entropy is $s(\beta\omega) \le \ln 2$ with equality only at $\omega = 0$, is computed (rational brackets at $\omega/\kappa = \tfrac13, \tfrac12, 1$); the identity for all $\omega$ is Euler's product for $\cosh$ (DLMF 4.36.2), not stored.
\end{enumerate}
\emph{Reading (argued).} \emph{Which object carries the weights.} The standard solution supplies $\kappa(\Z + \tfrac12)$ as the Matsubara set of every KMS state at the Hawking temperature (clause (i)), the period being the one at which the Euclidean section is smooth at its tip (Theorem \claimref{singularity.euclidean-section-period}) and the sign the one a full Euclidean turn gives the odd sector (Proposition \claimref{state-selection.where-fermi-dirac-comes}); for the exterior state of Premise (H$_{E}$) the same numbers, $k \ge 0$, are its one-sided relaxation rates (the split of (Q), clause (ii)). The results that count use something else, the real weights of the array, through its Gibbs entropy $\sum_{k}s(\beta\omega_{k})$, and by clause (ii) the Matsubara set does not determine it. So the object the dependants use is not the object the standard solution yields, and the weight clause is the identification of the two (clause (iii)): the array's real Killing spectrum is its own Matsubara spectrum, or, without the affine law, the real-time flow at one period does what the KMS condition makes the imaginary-time flow do at one period. Stated so, the weight clause can be restated as the defining property of the counted array, the self-dual array, the frequency form of the fixed point of the exchange of the two periods already stored; the identification of the horizon's modes with it remains the premise, and it is not a consequence of the KMS condition, which every array satisfies. \emph{The count, Euclidean reading.} By (iv) the Euclidean carrier of one copy of the numbers $\kappa(\Z + \tfrac12)$, each once, is one mode, and at zero weight it carries $Z = 2$, entropy $\ln 2$, the registered unit, for every $\beta$; an array that carries the same numbers as real weights carries $\tfrac12\ln 2$ (Theorem \claimref{synthesis.half-integer-weight-array-carries-half-ln2}(i)). So the registered unit is one copy of the Matsubara set read as the Euclidean determinant of a zero-weight mode, or two copies read as real weights of arrays; the standard solution supplies both readings and chooses neither, and the zero-weight mode is what version 3 of (Q) removed from the array. \emph{The count, Wald's entropy.} That the Noether-charge entropy is the same for every count of arrays per registered unit, so that the count unit is independent of it, is clause (iii) of \claimref{synthesis.area-law-repointed-to-the-noether-charge-entropy}, filed alongside, under its named hypotheses. So the statement that one counted unit is two arrays does not follow from the standard Wald or Euclidean entropy. Transport-absent: thermal field theory of a free Fermi mode and the Hurwitz zeta function.

## technical
Take any fermion mode of real weight $\omega$ in its thermal (KMS) state at inverse temperature $\beta$. Its imaginary-time two-point function changes sign under a shift by $\beta$, and on a circle of length $2\beta$ its Fourier expansion contains exactly the Matsubara frequencies $\nu_{n} = (2\pi/\beta)(n + \tfrac12)$, each with coefficient $2/(\omega - I_{4}\nu_{n})$, which never vanishes. At the Hawking temperature these are the numbers $\kappa(n + \tfrac12)$ of Premise (Q), and they are the same for every array, whatever its real weights: the arrays of every offset and spacing, and the zero-weight array of version 2 of (Q), all have them. The counting results use the real weights instead, through the array's Gibbs entropy, and that is not fixed by the Matsubara set: the array of version 2 carries at least $\ln 2$, the array of (Q) less than $\tfrac25$.

The weight clause of (Q), that the array's flow at Killing time $2\pi/\kappa$ is the grading, is equivalent to the statement that every real weight is one of the array's own Matsubara frequencies, and to the statement that the real-time two-point functions change sign under a real shift by $\beta$, as the imaginary-time ones do under an imaginary shift. Within the affine law, the real spectrum equals the Matsubara set, each value once, only for spacing $\kappa$ and offset $\kappa/2$. So the weight clause can be restated as the defining property of the counted array, the array whose real spectrum is its own Matsubara spectrum; the identification of the horizon's counted modes with that array remains premise content of (Q), and the clause is not a consequence of the thermal condition, which all arrays satisfy.

The Euclidean determinant of a zero-weight mode over its Matsubara frequencies, regularised with the Hurwitz zeta function, is exactly $2$ at every temperature, the number of the mode's states; at weight $\omega$ the regularised determinant, which has no multiplicative anomaly, is $2\cosh(\beta\omega/2)$ (computed at three weights; for all weights this is Euler's product, not stored). Read this way, one registered unit of $\ln 2$ is one Matsubara tower of a zero-weight mode, while two arrays carry the same numbers as real weights. Wald's entropy for the Einstein Lagrangian does not see the matter content, so it does not decide the count unit (argued). The result is transport-absent.

## lay
A hot quantum system can be described in two ways: by how it evolves in ordinary time, or by a mathematical trick in which time is turned into a circle whose size is set by the temperature. For particles like electrons, the second description always produces the same ladder of frequencies, spaced evenly and set half a step from zero, whatever the particle's actual energies. This entry proves that, and shows that the ladder is the same for every collection of modes the series considers, so it cannot by itself tell them apart. The series' assumption that the boundary modes have exactly those half-step energies is then the assumption that a set of modes has, as its real energies, the very ladder that the circle trick produces: a choice of which set the horizon's counted modes are, which the standard theory does not force. The entry also shows that, in the circle description, one mode with zero energy carries exactly one bit, the series' registered unit, while a set of modes with the ladder as real energies carries half a bit. The standard formula for the entropy of a black hole does not depend on how many kinds of matter there are, so it cannot settle how many sets make one unit.

## one-liner
In a thermal state at the Hawking temperature every array has the Matsubara frequencies $\kappa(n + \tfrac12)$, each once and with nonzero coefficient, whatever its real weights, and they do not fix its entropy; the weight clause of (Q) is equivalent to every real weight being one of them, the real-time copy of the KMS antiperiodicity, so it can be restated as the defining property of the counted array (the self-dual array), an identification that stays premise content, and not a consequence of the KMS condition; the regularised Matsubara determinant of a zero-weight mode is $2$, and, by the area-law entity under its hypotheses, Wald's entropy does not fix the count unit.
