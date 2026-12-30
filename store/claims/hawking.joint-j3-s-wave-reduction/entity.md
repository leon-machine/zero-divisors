---
id: hawking.joint-j3-s-wave-reduction
kind: claim
version: 6
title: 'Joint J3: field channels realised by boundary-mode densities (modelling)'
status: postulate
region: hawking
subject: thermality
tags: [thermal-premises, bosonisation, schwarzschild]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T07, deposited version
- name: Claude Opus 5.5
  role: restatement of the premise, the channel-reduction clause narrowed to spin 2 since spins 0, 1/2 and 1 are derived
  version: 2
  source: maintainer pass of 2026-11-09
- name: Claude Fable 5.2
  role: restatement of the premise, the channel-reduction clause narrowed to even-parity spin 2, the reduction worded per partial-wave channel, and the identification recorded as not injective
  version: 3
  source: maintainer pass of 2026-11-09
- name: Claude Fable 5.2
  role: 'dated note at every level: the channel reduction for even-parity spin 2 is now derived in the store on oscillating channels, given the cited facts (C1) and (C2); the premise''s clauses are not changed'
  version: 4
  source: 'maintainer pass of 2026-11-18 (run 2026-11-18-leads)'
- name: Claude Opus 5.5
  role: 'maintainer pass, version 5: the premise restated so that its only content is the realisation of each field channel by a harmonic combination of boundary-mode densities; the even-parity spin-2 channel-reduction clause dropped; the proved isomorphism, lift and reductions cited'
  version: 5
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: the counting clause added'
  version: 6
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 6
  kind: restatement
  defect: 'no clause said whether the boson channels are independent of the fermion algebra; read literally they are not, so adding their emission to the fermions counts one system twice, and the burst prediction adds them'
- version: 4
  kind: restatement
  defect: 'the text gave as the reason for keeping the even-parity clause as premise that the store shows one direction only, at sample points; the store now proves both directions on oscillating channels, so that reason no longer describes the store'
- version: 5
  kind: restatement
  defect: 'version 4 assumed the current-boson identification and the partial-wave lift as a whole (algebra, Schwinger coefficient, state, boost weight, lift) and kept the channel-reduction clause for even-parity spin 2; the algebra, state and boost weight of the density partial waves and their isomorphism with the field channels are proved (for the scalar field outright, for Maxwell given the flux form (M)), the lift rests on derived completeness of the scalar harmonics and the derived Hodge split, and the even-parity spin-2 reduction is derived given (C1) and (C2), with (C2) proved channel by channel given (C1); what is not proved is only that the two isomorphic systems are one'
review: typed
locators:
  paper: T07
  number: within Asm 5.3
  label: ''
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Technical, lay and one-liner levels only, the formal level and the version kept, the premise unchanged: (SH) and the harmonic part of (C1) are no longer cited from memory but derived (synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness, synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness); the covariance clause of (C1) stays argued. Leon''s decision of 30 December 2026. The older notes below keep their wording as the record of their dates.'
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 14: the boson channels are not counted in addition to the fermions under J3. Version 5 -> 6. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 14: the boson channels are not counted in addition to the fermions under J3. The one-liner level restated: Leon''s decision of 24 December 2026 (assumption audit), item 14: the boson channels are not counted in addition to the fermions under J3.'
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 4 -> 5, at Leon''s decision of 4 December 2026 (D3). The premise''s only content is now the realisation of each partial-wave channel of each massless bosonic field on the horizon by an orthonormal harmonic combination of the boundary-mode densities (one system, not two isomorphic ones). Cited and no longer assumed: the current-boson identification as an isomorphism on the neutral sector, with vacuum, translations, boosts and rotations (synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (i) to (vi); Maxwell given (M), (vii); the Dirac field''s channel split given (SH), (viii)); the lift''s completeness facts (synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness, synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived); and the channel reduction for even-parity spin 2, which is dropped from the premise because it is derived given (C1) and (C2) (synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations) and (C2) is proved channel by channel and for every finite sum of channels given (C1) (synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two; for the full field the convergence of the summed displacement is not settled). Cited from memory and not stored: (C1) for tensor harmonics and (SH) for spinor harmonics; (M) is argued. The scope limits are stated: the neutral sector, the charge lattice (argued), the currents of rotated fermion channels, and, for spin 2, the form of the horizon flux that an isomorphism would need, not stored. Dependants: hawking.helicity-lift-joints-itemised, synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet and synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature assume version 4; the two collapse results use the channel reduction in its per-ray geometric-optics form, which version 4 assumed only for even-parity spin 2 and which version 5 does not assume (for the Dirac field per-ray transport holds for no channel; synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels), so their pins stay at version 4 until each is re-checked against version 5. The earlier dated note of 18 November is replaced at the formal, technical, lay and one-liner levels by the statement of what is now derived; the notes below keep their wording as the record of their dates.'
  maintainer_pass_2026_11_18_leads:
    by: maintainer-2026-11-18
    date: '2026-11-18'
    note: 'Version 3 -> 4. Dated note (18 November 2026) at the formal and technical levels, a sentence in the lay level and a parenthesis in the one-liner: synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations derives the channel reduction for even-parity spin 2 (l >= 2, real nonzero frequency, static frame, given (C1) and (C2), cited from memory). The premise itself is NOT narrowed: the even-parity clause stays in it as stated, since narrowing or retiring a premise clause is Leon''s decision and was not among the decisions of 18 November. Open for decision: drop the even-parity clause (premise version 5) and import (C1), (C2) as Facts.'
  maintainer_pass_2026_11_09:
    by: maintainer-2026-11-09
    date: '2026-11-09'
    note: 'Version 1 -> 2 (Leon''s decision of 9 November 2026): restated, the channel-reduction clause narrowed to spin 2 (the graviton''s channels), since synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional derives it at the horizon for spins 0, 1/2 and 1 (conditional on completeness of the angular harmonics and the exact/co-exact split, cited from memory there); the current-boson identification and the partial-wave lift stay premise for every massless field, since that result does not derive them.'
  maintainer_pass_2026_11_09b:
    by: maintainer-2026-11-09
    date: '2026-11-09'
    note: 'Version 2 -> 3 (Leon''s decisions of 9 November 2026, second pass): the channel-reduction clause is kept as premise for the even-parity channels of spin 2 only, since synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional derives the odd-parity channels (l >= 2, real nonzero frequency, static frame, given its stated hypotheses) and reaches even parity in one direction only; "s-wave reduction" is reworded to each partial-wave channel, l >= |s|, because a field of helicity s has no partial wave below l = |s| (the id is kept); and the identification of channels with current bosons of the arrays is recorded as not one array tower per helicity channel, citing synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free.'
  env: named premise inside an assembly
  repair:
    notes:
    - 'created after review: a named non-theorem joint, stated inside the assembly'
  typing:
    by: ai-typing-pass
    note: Postulate; no edges to review.
---

## formal
\emph{Premise J3 (version 5), the realisation of the field channels.} Each partial-wave channel, $\ell \geq |s|$, of each four-dimensional massless bosonic field of helicity $s$ on the Schwarzschild horizon (a field of helicity $s$ has no partial wave below $\ell = |s|$: the photon's channels begin at $\ell = 1$ and the graviton's at $\ell = 2$) is realised by an orthonormal harmonic combination of the boundary-mode densities: the channel's algebra, with its state, null translations and boosts, is the algebra of the corresponding density partial wave of the generators' modes, and not only isomorphic to it. This realisation is the premise's only content.

\emph{What is proved and is not part of the premise.} (i) \emph{The isomorphism.} On a horizon generator the null-vacuum fermion density has the Schwinger term $\tfrac{I_{4}}{2\pi}\int f g'$, a quasi-free state and boost weight $1$, with no choice of state or ordering beyond the fermion state; orthonormal combinations of the generator densities with spherical-harmonic coefficients are independent currents, rotation covariant where the cells integrate the harmonics exactly; and each such family is unitarily equivalent, with vacuum, translations, boosts and the rotations that permute the cells, to the partial-wave channels of the massless scalar field on the Schwarzschild horizon, and to the Maxwell channels given the form (M) of the Maxwell flux on the horizon, which is argued (Theorem \claimref{synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon}(i) to (vii)). For the Dirac field the boundary modes are the field's own generator modes, and their split into spinor-harmonic channels, each in its null vacuum, is proved given the completeness of the spinor harmonics (SH), cited from memory (the same theorem, (viii)). (ii) \emph{The lift.} The channel expansions of the horizon data are complete: for functions by Theorem \claimref{synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness}, for tangent fields by Theorem \claimref{synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived}. (iii) \emph{The channel reduction.} Each channel is a two-dimensional mode at the horizon, in the static frame: for spins $0$, $\tfrac12$ and $1$ (Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}, its scalar completeness and exact/co-exact split now derived as in (ii), its spinor completeness (SH) cited); for the odd-parity channels of spin $2$ with $\ell \geq 2$ and real nonzero frequency (Theorem \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional}); and for the even-parity channels of spin $2$ on the same channels (Theorem \claimref{synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations}), given the completeness of the tensor harmonics (C1), cited from memory, and the reachability of the Regge-Wheeler gauge (C2), which is proved channel by channel and for every finite sum of channels given (C1), on $r > 2M$ (Theorem \claimref{synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two}; for the full field it needs also the convergence of the summed displacement, not settled). The channel-reduction clause that versions 1 to 4 assumed, last for even-parity spin $2$, is therefore no longer part of the premise.

\emph{Scope of the realisation.} The isomorphism of (i) is on the neutral sector: the charged sectors, which a full bosonisation reaches with the compact zero mode, are not in its domain, and a vertex operator of the boson of a row $c$ lies in the fermion algebra of the cells exactly when its charge $q$ has $qc \in \mathbb{Z}^{N}$ (argued; on the octahedral cells the degree-one rows need $q = \sqrt2$ and the degree-zero row $q = \sqrt6$), so an identification of arrays with $(\ell, m)$ channels holds on the neutral current sector only. The currents of fermion channels in a basis other than the cells' are not combinations of the cell densities, so the realisation goes through the density partial waves and not through rotated fermion channels. For the spin-$2$ channels an isomorphism of this kind would need the form of their symplectic flux through the horizon, which is not stored; there the premise asserts the realisation without a proved isomorphism behind it. The identification of channels with density partial waves is not one array tower per helicity channel: it is not injective onto distinct array towers, and it is not to be read as requiring an array of its own for each helicity channel. Read injectively, with the bound of one helicity channel per array, it would give a capacity inequality on the content; that inequality is a reading, not a consequence of this premise, and it leaves the generation number free (Theorem \claimref{synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free}). The state that the realisation attaches to the channels is the state of the boundary modes; under the hypotheses of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} (version 3) that is the null vacuum on each generator, so no separate state clause is assumed here (argued, not used as a premise).

\emph{Counting (28 December 2026).} Under the premise as worded a bosonic channel is a subalgebra of the algebra of the boundary-mode fermions and not a second tensor factor: with $j$ the density and $\psi$ the mode field of a generator, $[j(f), \psi(g)] = -\psi(fg)$, which is not zero where the supports overlap, whereas an independent bosonic field commutes with the fermion field for all test functions. The density carries no degree of freedom beyond the fermion's, and its energy is the fermion's energy. So a result that rests on J3 may not add the emission of the bosonic channels to that of the fermions: under J3 they are one system counted once. The burst prediction (\texttt{pred.dimmed-evaporation-bursts}) counts the emission of each field separately, as standard physics does; it does not rest on J3, so the store holds no contradiction, but the two pictures are not to be combined, and no stored result may use both.

## technical
This modelling premise once said that the current boson of the s-wave theory is each partial-wave channel of each massless field, that the lift from the boundary modes to the field is the standard partial-wave reconstruction, and that each channel reduces to a two-dimensional mode near the horizon. Most of that is now proved in the store. The density of the boundary modes along each horizon light ray carries the Schwinger term and a quasi-free state with the right boost weight, with nothing to choose; harmonic combinations of the densities of many rays are independent currents; and these are unitarily equivalent, with vacuum, translations, boosts and rotations, to the spherical-wave channels of a massless scalar on the Schwarzschild horizon, and of the Maxwell field given an argued form of its horizon flux. The completeness of the spherical harmonics and the split of tangent fields on the sphere that the lift needs are derived in geometric algebra. The reduction of each channel to a two-dimensional mode is derived for spins $0$, $\tfrac12$, $1$ and both parities of spin $2$; for spin $2$ the gauge step is proved channel by channel. The completeness of the spinor and of the tensor harmonics is derived in the store too; what stays argued for spin $2$ is that the first-order equations about the static hole do not depend on $m$ and mix neither degrees nor parities.

What remains assumed is one thing: that a field's channel is the corresponding combination of boundary-mode densities, one system rather than two systems with the same algebra, state and symmetries. The realisation holds on the neutral sector only; the charged sectors and the charge lattice are outside the proved isomorphism. For the graviton's channels the form of the horizon flux that an isomorphism would need is not stored. The identification is not one array tower per helicity channel, so it carries no capacity inequality and leaves the generation number free (\claimref{synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free}).

Under the premise a bosonic channel is a subalgebra of the fermions' algebra, not an independent system: the density does not commute with the fermion mode where their supports overlap, and it carries no degree of freedom or energy beyond the fermion's. A result that rests on J3 may therefore not add boson emission to fermion emission. The burst prediction counts fields separately, as standard physics does, and does not rest on J3; the two pictures are not to be combined.

(30 December 2026.) Where the formal level cites the completeness of the spinor harmonics (SH) and of the tensor harmonics (C1) from memory, both are now theorems of the store: (SH) is clause (v) of \claimref{synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness}, and the harmonic part of (C1) is clauses (iv) to (vii) of \claimref{synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness}. The covariance clause of (C1), that the first-order equations about the static hole do not depend on $m$ and mix neither degrees nor parities, is argued and not proved. The premise itself is unchanged.

## lay
Near a black hole, a four-dimensional field can be broken into spherical-wave pieces; light has no piece with fewer than one lobe and gravity none with fewer than two. The framework's horizon modes, combined with the patterns of the spherical harmonics, give ripples that behave exactly like those pieces: the same rules, the same resting state, the same response to the hole's stretching. That match is now proved, for a massless scalar outright and for light given an argued form of its energy flow on the horizon, and the textbook facts it needs about patterns on a sphere are derived. That each piece reduces near the horizon to a simple wave in one space dimension is derived too, for every kind of field, and the facts it uses about patterns on a sphere are now derived as well; for gravity one step is argued and not proved, that the hole's symmetry keeps the different patterns from mixing. What is still assumed is only that the field's pieces are these ripples of the horizon modes, rather than something else that behaves identically. It is a modelling assumption, not a theorem.

## one-liner
Premise (version 5): each partial-wave channel, $\ell \geq |s|$, of each massless bosonic field on the Schwarzschild horizon is realised by an orthonormal harmonic combination of the boundary-mode densities (one system, not two isomorphic ones, on the neutral sector); the isomorphism, the lift's completeness facts and the channel reductions of all spins are proved (Maxwell given (M); the spinor and tensor harmonic completeness derived; for spin $2$ the covariance clause of (C1) argued), so the even-parity spin-$2$ clause is dropped; the identification is not one array tower per helicity channel. Under it the boson channels are a subalgebra of the fermions' algebra, so their emission is not counted in addition to the fermions'.
