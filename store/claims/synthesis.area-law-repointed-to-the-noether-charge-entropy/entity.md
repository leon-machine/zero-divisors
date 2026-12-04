---
id: synthesis.area-law-repointed-to-the-noether-charge-entropy
kind: claim
version: 1
title: 'The area law repointed to the Noether-charge entropy'
status: proved
region: synthesis
subject: entropy
tags: [thermal-premises, curvature-and-field-equations]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to bring the standard solutions of the counting problems into the graph, and the question whether the counting results can be repointed to the standard derivation of the quarter without loss)
- name: Claude Fable 5.2
  role: routes and kill conditions
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.imported-wald-noether-charge-entropy@3
  - synthesis.quarter-from-temperature@3
  - synthesis.euler-term-horizon-entropy-shift@5
  - synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping@1
  - synthesis.central-label-carries-mass-at-zero-weight@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_local_formula_gives_the_quarter_and_matter_terms_vanish_on_vacuum
- kind: check
  ref: check.py::check_euler_term_is_a_constant_shift
- kind: check
  ref: check.py::check_first_law_and_clausius_along_the_schwarzschild_family
- kind: check
  ref: check.py::check_count_unit_is_not_seen_by_the_noether_charge_entropy
- kind: check
  ref: check.py::check_ricci_squared_term_spoils_the_transfer_at_nonzero_lambda
- kind: check
  ref: check.py::check_label_function_is_the_noether_charge_entropy_written_backwards
lineage:
  motivated_by:
  - synthesis.quarter-from-temperature
  - synthesis.residue-from-mode-entropy
  - synthesis.black-hole-data-do-not-fix-field-equations
  - synthesis.hawking-page-test-on-schwarzschild-anti-de-sitter
  - synthesis.imported-sakharov-induced-gravity-coefficients
extraction:
  open_problem: op.residue-killing-weights
  note: >-
    Filed for the request of 4 December 2026 that the counting problems be attacked through their standard
    solutions, on the question whether the store's results that use the area law can be repointed from
    Hawking's integration step (the quarter from the series' temperature) to the Noether-charge entropy, a
    stored imported Fact. Kill conditions registered before computing: (W2) the standard derivations contain
    no statement relating the area to a number of matter modes, so two hole models with different numbers of
    arrays per registered unit satisfy the Fact equally; (W4) repointing loses content if a dependant needs
    the hypotheses of the integration step in a form the Fact does not give. Both fired, and the result says
    exactly what transfers. Eleven stored results use the integration step. Read from their statements (a reading, not part of the proved statement): the Clausius tests on Schwarzschild-de Sitter and Schwarzschild-anti-de Sitter use it in their coefficient clauses through dS = dA/4 only (clause (ii)(a)), which at Lambda != 0 transfer because the series' MacDowell-Mansouri action has no Ricci terms f (with f = c R^2 the transfer fails: (1 + 128 pi G c Lambda) A/4G) and in their normalisation clauses through (Z); the ground-energy label (through Z = e^{-A/4}), the central label, the counted-unit energy against the hole and the residue as a reciprocal mode entropy use the value with (Z) (clause (ii)(b)), and the last three, with the second placement of the count, also use entropy matching (clause (iii)), which has no counterpart in the Fact. Literature read in this session, prior art and not premises: G. W. Gibbons and S.
    W. Hawking, Phys. Rev. D 15 (1977) 2752 (abstract, read at scilit.com: the entropy obtained from the action
    of the Kerr-Newman solutions and de Sitter space is always a quarter of the horizon area, and a star with
    no horizon has no gravitational entropy; the section of the Schwarzschild evaluation was not confirmed, so
    it is not imported); T. Jacobson, Black hole entropy and induced gravity, arXiv:gr-qc/9404039 (abstract:
    the Bekenstein-Hawking entropy depends on the matter content through the renormalised Newton constant,
    and if gravity is wholly induced it is entirely entanglement entropy); L. Susskind and J. Uglum, Phys. Rev.
    D 50 (1994) 2700, arXiv:hep-th/9401070 (abstract: the near-horizon entropy per area of a free scalar
    diverges quadratically and acts as a correction to the gravitational coupling). Decisions for the
    maintainer: (a) whether to add to the record of op.residue-killing-weights that the count unit is
    independent of the Noether-charge entropy (clause (iii)); (b) whether to add to the record of
    op.counted-mode-energy that the label's function is the Noether-charge entropy written backwards given
    entropy matching (clause (iv)), so that what is open there is entropy matching, not the function; (c) the
    three sources above could be imported as Facts if the Reading is to become a theorem. No new postulate or
    imported entity is created and no assumes edge is added. Transport-absent.
---

## formal
Units $\hbar = c = k_{B} = 1$; the gravitational field is $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), $\mathcal{R}(B)$ its curvature operator in the store's sign. \emph{Hypotheses, named.} (W) Fact \claimref{synthesis.imported-wald-noether-charge-entropy} (imported): the first law (a), the local formula (b) and the Gauss-Bonnet clause (c), with $S_{W}$ the Noether-charge entropy of a cross-section $\Sigma$ of the horizon locus. (T) The hypotheses of Theorem \claimref{synthesis.quarter-from-temperature}: the boundary modes of a Schwarzschild hole of mass $M$ are thermal at $T = \kappa/2\pi = 1/8\pi M$ (from (P) and (R)), and the hole is a thermodynamic system of internal energy $M$ whose entropy $S$ obeys $dS = dM/T$ along the Schwarzschild family. (Z) $S \to 0$ as $M \to 0$. (EM) Entropy matching: the counted boundary modes carry $S$, $\sum_{j}s(x_{j}) = S$, the hypothesis of Theorem \claimref{synthesis.residue-from-mode-entropy}. Let $\mathfrak{L}$ be the class of Lagrangian densities
\[
\mathcal{L} = \frac{1}{16\pi G}\bigl(\mathcal{R} - 2\Lambda + \alpha E_{4}\bigr) + f + \mathcal{L}_{m} ,
\]
with $\mathcal{R}$ the scalar curvature, $E_{4}$ the Euler density of clause (c) of the Fact, $f$ a polynomial in the Ricci map each of whose monomials has degree at least two, and $\mathcal{L}_{m}$ a sum of terms each of degree at least two in the matter fields jointly, with coefficients that may depend on $(\hb, \Omega)$ and on $\mathcal{R}(B)$ (minimally coupled gauge fields, curvature-coupled scalars, and, in the argued part of clause (i), minimally coupled spinor fields).
\begin{enumerate}
\item[(i)] \emph{(Blindness; proved given (W) for tensor matter fields; for spinor matter argued, remark in the proof.)} On a gravitational field on which every matter field vanishes, the Noether-charge entropy of every $\mathcal{L} \in \mathfrak{L}$ equals that of its gravitational part: the local formula (b) is linear in $\mathcal{L}$, and the derivative of a term of degree $k \ge 2$ in the matter fields with respect to the curvature is again of degree $k$, so it vanishes there. On the Schwarzschild field ($\Lambda = 0$, Ricci map zero, so $f$ contributes nothing by the same argument in the Ricci map), with $\chi(\Sigma) = 2$,
\[
S_{W} \;=\; \frac{A}{4G} + \frac{2\pi\alpha\,\chi(\Sigma)}{G} \;=\; \frac{A}{4G} + \frac{4\pi\alpha}{G}, \qquad A = 16\pi G^{2}M^{2} .
\]
It depends on $M$, $G$ and $\alpha$ only: not on $f$, not on $\mathcal{L}_{m}$, and not on any datum of the boundary modes (the number of arrays per light ray, their weights, their grouping into registered units). For a curvature-coupled scalar, $\mathcal{L}_{m} \ni -\tfrac{\xi}{2}\mathcal{R}\phi^{2}$, the local density is $\tfrac{1}{4G}(1 - 8\pi G\xi\phi^{2})$ per unit area, which is $\tfrac{1}{4G}$ exactly where $\phi = 0$.
\item[(ii)] \emph{(What transfers; proved given (W) and (T).)} Along the Schwarzschild family, for every $\mathcal{L} \in \mathfrak{L}$ with $\Lambda = 0$, $dM = \tfrac{\kappa}{2\pi}\,dS_{W}$ and $S = S_{W} + c$ with $c$ independent of $M$. Hence:
(a) every statement that uses the area law only through $dS = dA/4$ along a family of fields with cuts of one topology holds with (W) in place of the integration step of Theorem \claimref{synthesis.quarter-from-temperature}, for every $\mathcal{L}$ in the class with $\Lambda = 0$, and, on families with $\Lambda \neq 0$, for every $\mathcal{L}$ in the class with $f = 0$ (on an Einstein field with $\Lambda \neq 0$ a monomial of $f$ adds a constant multiple of the area; $f = c\mathcal{R}^{2}$ gives $(1 + 128\pi Gc\Lambda)A/4G$);
(b) $S = S_{W}$ together with (Z) holds if and only if $\alpha = 0$; for $\alpha \neq 0$ (Z) gives $c = -4\pi\alpha/G$, so the value $S = A/4$ is the normalisation's and not the Fact's, and under the series' MacDowell-Mansouri action at $\Lambda \neq 0$ the Fact's value is shifted by $-3\pi\chi/2\Lambda G$ (Theorem \claimref{synthesis.euler-term-horizon-entropy-shift}), which on de Sitter space cancels $A_{\Lambda}/4G = 3\pi/\Lambda G$;
(c) the Fact does not supply the temperature: at a temperature $1/p$ with $p = \lambda\,2\pi/\kappa$, $\lambda > 0$ constant, the Clausius entropy is $\lambda A/4$ up to a constant (the period dependence of Theorem \claimref{synthesis.quarter-from-temperature}) and $S - S_{W}$ is constant only at $\lambda = 1$. So repointing a dependant to (W) removes from its cone no premise on which the temperature rests ((P) and (R), and the premises their proofs use).
\item[(iii)] \emph{(The count unit is not seen; proved given (W), (T), (Z), $\alpha = 0$, (EM) and the arrays of Theorem \claimref{synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping}.)} Two holes of the same mass whose boundary contents differ only in the mean number $\bar u$ of arrays per registered unit, or in the number of arrays per light ray, have the same $A$, $\kappa$, $T$, $S$ and $S_{W} = A/4G$, by (i); under (EM) their residues are $\kappa_{c} = 1/(2\bar u\ln 2)$, for instance $1/(2\ln 2)$ at $\bar u = 1$ and $1/(4\ln 2)$ at $\bar u = 2$. So the count unit, and with it the registered residue, is independent of (W) together with (T), (Z) and (EM): no statement of the Fact decides that one registered unit is two arrays.
\item[(iv)] \emph{(The label's function; proved given (W), $\alpha = 0$ and the model of Theorem \claimref{synthesis.central-label-carries-mass-at-zero-weight}.)} The stored label function $4\pi\mu(m)^{2} = m\ln 2$ is the statement $S_{W}(\mu(m)) = m\ln 2$: the Noether-charge entropy at the label's energy equals the counted entropy, that is (EM) at that energy; one added unit raises $S_{W}$ by exactly $\ln 2$. Along the family $2TS_{W} = M + \alpha/(G^{2}M)$, so the relation $M = 2TS$ of the model is the Smarr relation of the Fact exactly when $\alpha = 0$. Given (W) with $\alpha = 0$ the label's function is therefore fixed by the Lagrangian once (EM) is granted, and (EM) is what remains.
\end{enumerate}
\emph{Reading (argued).} The standard routes to the quarter are blind to the series' counting. Wald's entropy is a functional of the gravitational Lagrangian on the horizon, and the matter, quantum boundary modes included, does not enter it on a vacuum field (clause (i)); Gibbons and Hawking's Euclidean entropy is likewise the action of the gravitational field on the Euclidean section, whose period the smoothness of the tip fixes (Theorem \claimref{singularity.euclidean-section-period}), with the matter at zero there (prior art, abstract read; not imported). Clause (i) is classical, the matter fields vanishing; for spinors a possible term of the Noether charge beyond the local formula is bilinear in the fields and vanishes there too (remark in the proof). Matter enters at one loop, as a correction to $1/G$ whose coefficient is a sum over species (Susskind and Uglum; Jacobson; the induced coefficients of Fact \claimref{synthesis.imported-sakharov-induced-gravity-coefficients}; its gauge-vector term $-4N_{1}$ rests on a regulator that treats the four polarisations of the indefinite-metric quartet alike, a clause of the Krein-form premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} that the Ward identity does not cover); in the reading in which gravity is wholly induced the matter's entanglement entropy is the whole of $A/4G_{\mathrm{ind}}$, for every species content and every cutoff, so even the standard reading in which the counted modes carry the area law, the standard form of (EM), holds for every count unit and fixes none. What the standard derivations give the store is clause (ii)(a): the coefficient $\tfrac14$ from the Lagrangian, at the temperature (T). What they do not give is the absolute value without (Z) when $\alpha \neq 0$, the temperature, and (EM). Transport-absent: nothing of the transport, the completion or the conformal spinors is used.

## technical
The store obtains the quarter in $S = A/4$ by Hawking's argument: at the series' temperature $1/8\pi M$, a hole of internal energy $M$ obeying Clausius has $S = \int dM/T = 4\pi M^{2}$, normalised by $S \to 0$ as $M \to 0$. Eleven stored results use it. The standard alternative is Wald's Noether-charge entropy, a stored imported Fact, which gives $A/4G$ from the Einstein-Hilbert Lagrangian. This result says what moves over.

First, Wald's entropy does not see matter on a vacuum field: its local formula is the derivative of the Lagrangian with respect to the curvature, and a matter term at least quadratic in the fields has a derivative that vanishes where the fields do. On the Schwarzschild field it is $A/4G$ plus $4\pi\alpha/G$ from an Euler term of coupling $\alpha$, whatever the matter content and whatever the boundary modes are. Second, along the family the first law makes the Clausius entropy equal to Wald's up to a constant. So every use of the area law through $dS = dA/4$ transfers to the Fact for every Lagrangian of the class at $\Lambda = 0$, and at $\Lambda \neq 0$ for those without the Ricci terms $f$, which on an Einstein field add a constant multiple of the area (the series' MacDowell-Mansouri action has none); a use of the value $A/4$ with $S \to 0$ transfers only at $\alpha = 0$, and the series' own action has $\alpha = -3/(4\Lambda) \neq 0$ at $\Lambda \neq 0$ and is not defined at $\Lambda = 0$; and the Fact supplies no temperature, so the premises on which the temperature rests stay. Third, two holes whose boundary contents differ only in how many arrays form a registered unit have identical Wald data, while their residues under entropy matching differ, $1/(2\ln 2)$ against $1/(4\ln 2)$: the count unit is independent of the standard entropy, and the kill condition that the standard derivations relate the area to no number of matter modes fired. Fourth, the label function of the central-label model, $4\pi\mu^{2} = m\ln 2$, is Wald's entropy at the label's energy set equal to the counted entropy: derived from the Lagrangian given entropy matching, and nothing more.

## lay
The series gets the famous quarter in a black hole's entropy, a quarter of its horizon area, from its own temperature for the horizon. The textbook route gets the same quarter from the theory of gravity itself, by a formula of Wald's. This result checks what the series loses or gains by switching to the textbook route. The quarter itself carries over, given the temperature. But the textbook formula cannot see what matter lives at the horizon, so it cannot tell whether one counted unit of the series' boundary modes is two arrays or one: that question is left exactly where it was.

## one-liner
Given Wald's Noether-charge entropy and the series' temperature, every use of the area law through $dS = dA/4$ transfers to it (at $\Lambda \neq 0$ only without Ricci-squared terms), a use of its value transfers only at vanishing Euler coupling, the temperature is not supplied, and the entropy is the same for every count of boundary arrays per registered unit, so the count unit is independent of it.
