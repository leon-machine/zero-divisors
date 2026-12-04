---
id: synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields
kind: claim
version: 1
title: 'Imported: Dirac Hadamard states on globally hyperbolic fields (Gerard and Stoskopf)'
status: imported
region: synthesis
subject: quantum-fields
tags: [car-algebra, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
imported_from:
- citation: 'C. Gérard and T. Stoskopf, Hadamard states for quantized Dirac fields on Lorentzian manifolds of bounded geometry, Rev. Math. Phys. (2022); arXiv:2108.11630.'
  key: GerardStoskopf2022
  doi: 10.1142/S0129055X22500088
  locator: 'Sec. 7.3 (Existence of Hadamard states), Theorem 7.2 (deformation argument, a sketched proof); Def. 2.3 (Dirac operators, with a zeroth-order mass term); Def. 3.3 (gauge-invariant quasi-free states, by their covariances); Def. 3.6 and Lemma 3.7 (Hadamard states, the wave front set condition)'
extraction:
  note: >-
    Imported so that the Hadamard hypothesis of the collapse results is not vacuous on a named collapse field: the
    existence of quasi-free Hadamard states of the Dirac field on an arbitrary globally hyperbolic region, which
    the store did not hold (the stored Fact synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-
    are-hadamard gives propagation and the equivalence of the Hadamard form with the wave front set condition, and
    existence on Robertson-Walker fields only). Looked up on 4 December 2026: the arXiv record
    https://arxiv.org/abs/2108.11630 (authors, title, abstract: pure Hadamard states constructed by global
    pseudodifferential calculus on a Cauchy surface for manifolds of bounded geometry, and two further constructions
    of Hadamard states on arbitrary spacetimes with a spin structure; the record lists the DOI
    10.1142/S0129055X22500088 and "will appear in Rev. Math. Phys."; the volume and article number were not
    confirmed and are not given); the arXiv text https://arxiv.org/pdf/2108.11630, read for Theorem 7.2 ("Let (M, g)
    an even dimensional globally hyperbolic spacetime with a spin structure and D a Dirac operator on (M, g). Then
    there exist pure Hadamard states for D"), Def. 2.3 (a Dirac operator is locally g^{ab} gamma(e_a) nabla^S_{e_b}
    + m, m a section of the endomorphisms of the spinor bundle with m^* beta = beta m, which includes a constant
    mass), Def. 3.3 (a gauge-invariant quasi-free state on the CAR algebra is fixed by its pair of covariances),
    Def. 3.6 and Lemma 3.7 (omega is Hadamard if the primed wave front sets of its spacetime covariances lie in
    C^{+-}, equivalently in N^{+-} x N^{+-}); and Sec. 2.4.1 (on a four-dimensional globally hyperbolic orientable
    spacetime a spin structure exists; the section's uniqueness remark is not imported: inequivalent spin structures
    are a torsor over H^1(M; Z_2), cited from memory, so uniqueness holds only where that group vanishes, as on
    R x Sigma with Sigma simply connected). The source introduces Theorem 7.2 with "We now sketch a proof" and
    follows it with "The proof is completely analogous to the case of scalar bosonic fields" (as reported by the
    review of this entry, which read Sec. 7.3): the proof in the source is a sketch. Not imported: the bounded-geometry construction of the main
    part of the paper and the partition-of-unity construction of Sec. 7.3.1 (which does not give pure states).
    Restated in geometric algebra by U4; the source has no imaginary unit in the quoted statement. The source's
    unit commutes with the Clifford action, so it is a right unit (U1); on the even Hestenes field it is right
    multiplication by I sigma_3, not left multiplication by I_4 when m_0 > 0 (left I_4 reverses the sign of the mass);
    "gauge-invariant" is meant for that unit's phase.
  source_formal: 'Theorem 7.2. Let $(M, g)$ an even dimensional globally hyperbolic spacetime with a spin structure and $D$ a Dirac operator on $(M, g)$. Then there exist pure Hadamard states for $D$. (Definition 3.6: $\omega$ is a Hadamard state if $WF(\Lambda^{\pm})''\subset\mathcal{C}^{\pm}$, $\Lambda^{\pm}$ the spacetime covariances of the gauge-invariant quasi-free state $\omega$.)'
---

## formal
Let $(\hb, \Omega)$ be a gravitational field on four-dimensional flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric is smooth and globally hyperbolic on a region $\mathcal{O}$, and let $\psi$ be the free Dirac field of mass $m_{0} \ge 0$ on $\mathcal{O}$ (the spin structure is the one induced from flat spacetime; Theorem 7.2 holds for any spin structure; on the regions the store uses, $\R\times\Sigma$ with $\Sigma$ simply connected, it is the only one). Then (Gérard and Stoskopf, Theorem 7.2) there is a pure gauge-invariant quasi-free state $\omega$ of $\psi$ (gauge invariance for the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, the right unit that commutes with the massive Dirac operator) whose two spacetime covariances $\Lambda^{\pm}$ satisfy the wave front set condition $WF(\Lambda^{\pm})' \subset \mathcal{C}^{\pm}$, $\mathcal{C}^{\pm}$ the pairs of points of the characteristic set on one bicharacteristic with the first in the positive, respectively negative, energy shell; that is, a Hadamard state in the sense of the wave front set. The theorem holds in every even dimension, for Dirac operators with a zeroth-order term $m$ self-adjoint for the spinor product. Not part of this Fact: any uniqueness, any invariance of the state under a symmetry, and the constructions on manifolds of bounded geometry. \emph{Provenance:} \cite{GerardStoskopf2022}, Theorem 7.2, Definitions 2.3, 3.3, 3.6, Lemma 3.7.

## technical
On any region where the geometry has a good global initial-value problem, the electron field has states with the short-distance behaviour of the vacuum (Hadamard states). Gérard and Stoskopf prove it by deforming the geometry (a sketched proof, by analogy with the scalar case): pass smoothly from the given region, through a strip, to a region where a Hadamard state is known, and carry the state back with the field equation, which preserves the Hadamard property. The state obtained is pure, quasi-free and invariant under the phase of the field. Taken from the literature.

## lay
Wherever a gravitational field lets the future be predicted from the present, there are states of the electron field that look like empty space at very short distances. This was proved by mathematicians and is taken from the literature.

## one-liner
On every even-dimensional globally hyperbolic region with a spin structure, in particular on every gravitational field on flat spacetime whose derived metric is globally hyperbolic on a region, the free Dirac field of any mass has pure gauge-invariant quasi-free states satisfying the wave front set (Hadamard) condition (Gérard and Stoskopf 2022, Theorem 7.2).
