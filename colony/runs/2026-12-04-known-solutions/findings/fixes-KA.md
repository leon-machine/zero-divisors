# fixes-KA (fix round, run 2026-12-04-known-solutions)

Sources: FIXROUND.md, verify/RK.md items 1, 2, 4, findings/bridges.md (L6, L7, R5). All fixes applied in place in
store/claims/<id>/; no rebuttals.

## synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops (RK 1, SOUND WITH FIXES)
- F1: formal (v) (IR) made concrete, RK's wording verbatim (Stueckelberg photon mass with
  c = (1 - xi)k/(2(Q(k) - lambda^2)(Q(k) - xi lambda^2)) for the covariant family; continuation in dimension for the
  Coulomb line). Proof (v): sentence that (ii)-(v) hold verbatim for that c (they hold for any c), Y finite at the pole,
  and d > 4 regulates the t^-4 for the Coulomb line. Check (ii): new exact test that the Stueckelberg lines differ
  from their Feynman line along the momentum with that c (two momenta, xi = 0, 3, lambda^2 = 2), one value pinned
  (-1/77). Technical level names the regulators.
- F2: F_2(0) "argued for the Coulomb line" in the Reading sentence and the one-liner (RK's wording); technical level:
  "the amplitude is unchanged (argued)" for the Coulomb gauge.
- F3: Reading (b) keeps "argued" and cites clause (vi) of the zero-momentum entity by mention (no pin).
- F4: (iii) now "the integrand of the wave-function constant Z_2 changes (that the integrated Z_2 depends on the line
  is standard, cited from memory)".
- F5: extraction note says the covariant-family part restates Fact one-loop @3 (iv) exactly in GA; new content is the
  Coulomb comparison and the closed-loop shift; overlap with the zero-momentum entity (vi) noted, neither pins the other.
- Minor: (vi) "as its one-loop instance shows" for the sharp cut-off counter-model.
- runcheck: 6/6 pass.

## synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density (RK 2, SOUND WITH FIXES)
- F1 (preferred fix): pin synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge@1 dropped (its
  cone carried nine unrelated postulates); cited by mention in formal and proof; the proof now derives the quadratic
  part (<(grad^A)(grad^B)>_0 by the bivector rule, two integrations by parts, the Feynman form at xi = 1 and the
  general-xi form) instead of quoting its clause (v); premise(TWO_DOUBLETS) removed from check.py (three calls) and
  the constant deleted. Extraction note says why. Remaining pins: Yang-Mills BRST @3, ghost-quanta @1 (no postulate).
- F2: formal wording "at the vacuum v = 0 with the invariant potential V = (m^2/2)<phi, phi> (allowed by clause (iii)
  of that theorem), for which the 't Hooft term vanishes and the gauge fixing is -(1/(2 xi)) kappa (div A)(div A)".
- F3: lay sentence extended with RK's words on the classical-to-quantum step.
- F4: "(I_4 a coefficient, the right unit on vectors)" added in the first sentence of the formal level.
- runcheck: 3/3 pass.

## synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (RK 4, OVERSTATED)
- Formal (ii) and (iii) replaced by RK's true statement verbatim (O1: T_1 an input, ghost term needed at first
  order; O2: only the four-gluon term generated at second order, normalisation of T_2 fixed; O3: "normalisable"
  with the singular-order bound of Theorem 4.1; O4: Theorem 7.2 about the n-point distributions of S_perp(g)^{-1},
  (7.69), (7.70)).
- source_formal: "four-gluon coupling is generated", T_1 an input, Theorem 4.1, T~_n^{P} as the distributions of
  (P S P)^{-1} ((7.69), (7.70), (7.71a)), (7.71b).
- Technical: "normalisability" for "renormalisability". Lay (O5): "add up to one, in the formal sense and before the
  interaction is switched on everywhere".
- Page range 340--425: "cited from memory" flag removed, confirmed per RK against the ACNP index (RK read it; recorded
  as such in the note). Vector current (no chiral coupling) recorded as read from the text (settles bridges R5: KB's
  anomaly link is outside this Fact).
- Hollands overlap note added (clause (v) of the extension Fact already imports the nilpotent interacting charge for
  pure Yang-Mills; this Fact adds the scattering-operator statement with Dirac fermions).
- No check (imported).

## Bridges
- L6: agreed; the op.qft-non-abelian-gauge-fields text should cite the Hurth Fact for Yang-Mills with vector-like
  Dirac fermions (scope as restated above). Not a change to KA's entities.
- L7: A5 withdrawn by the bridge-hunter; A1-A3 are met by the filed gauge-change entity ((IR) now concrete, (Sh)
  stated, abelian scope).

check4: pending (orchestrator)

## Second pass (R2: Hurth import SOUND)
- N3: formal (ii) now "fixes the normalisation of the local tree term of T_2".
- N4: note's reading prefixed "Read against (K4):".
- Note: mention (no pin) of synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level,
  which proves clause (ii) at first order and at second order on tree level.
check4: pending (orchestrator)
