# Report, run 2026-12-09-promising

Request (Leon, 9 December 2026): "Take the open problems in the physics graph - spin up fable 5.2 agents to
tackle the most promising open problems - pay attention to the latest results."

Method: of 43 open records, four clusters were chosen where the runs of 3 to 5 December left a concrete, tractable
residue (horizon state H, gauge fields K, walls W, unit audit U). Eight attackers on Claude Fable 5.2 (constructive
and adversarial per cluster), one bridge pass (Fable 5.2), four blind referees on Claude Opus 5.5, one fix round,
two maintainer agents on Claude Opus 5.5 applying Leon's decisions D1 to D4 and the record changes. Every result is
transport-absent: standard physics, or exact algebra and topology, brought into the store.

## Outcome per record
- **op.massive-dirac-unit-audit: settled.** 243 candidates sorted (a) restate, (b) no change. 17 entities restated
  with the right unit I sigma_3 (or kept at m = 0), each version + 1; no stored number, check or verdict changes; no
  stored conclusion fails with the right unit (kill condition U1 not fired). One real misstatement found and fixed:
  the instantaneous-vacuum theorem called its two-level unit "the restriction of I_4", false for M != 0 (the Pauli
  triple exists over the right unit; M_1^2/(16 k^4), the jump law and "not Hadamard" stand). New entity:
  synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (the two units agree on one
  half of a null projector's range and are opposite on the other; I_4 reverses the mass; on the ideal
  Cl(1,3)(1 + sigma_3)/2 the kernels' right x I_4 is right I sigma_3; one null vacuum for both; gauge-invariant
  classes differ at every mass). conventions.md updated.
- **op.charged-centre: settled (Leon, 9 December).** synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-
  relations-with-the-maxwell-stress: the stored field is Einstein-Maxwell; residue exponents (-1/2, 1/2, 1/2) for
  every M, q, Lambda in the static gauge; with a normal-aligned positive-energy Maxwell stress exactly one solution
  among power-law fields, 8 pi rho s^2 = 1/4. synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-
  completion: Killing-boundedness gives the rain-bounded module at Schwarzschild and a first-order wall of type
  (0,3)|(0,4) at a charged centre with a (2,4) completion; by D2 a separate named class (Killing-bounded wall),
  not a tame wall of sheaf.tameness v2 (the counting function l^2 has zero differential there); beyond the inner
  horizon for 0 < q < M^2.
- **op.r-premises-external, op.null-positivity-curved-horizons: partial progress.** No Hadamard proof of a
  spin one-half Hartle-Hawking-Israel state exists in the literature found (scalar only: Gerard 2016, imported as a
  Fact, not used as a premise). Proved: synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-
  null-vacuum-on-both-horizons (pure, stationary, KMS on each wedge; within the double-wedge family its restriction
  to either horizon is the null vacuum exactly at beta = 8 pi M and one sign). (H_E) v4 (D1): eternal branch is
  (Stat) and a bounded remainder at the edge, (Had-K) a sufficient condition, realised by that state. Residue
  (HHI-D): the state is Hadamard near the bifurcation sphere.
- **op.positivity-of-values: partial progress.** synthesis.edge-premise-and-univalence-on-the-de-sitter-static-
  patch-from-a-stationary-hadamard-state: in the dilation gauge the static flow is the carrier boost with kappa = H
  exactly; flux trace isometric for every Dirac state; given a stationary Hadamard state, null vacuum and KMS at
  2 pi/H (existence proved at m = 0, conditional for m > 0). The scoped univalence premise v2 (D4) carries only the
  window reading (W_Lambda) on de Sitter, and the pre-ascent cases.
- **op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation: partial progress.** synthesis.one-loop-
  gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms: the ghost loop restores
  transversality exactly (-5/3 C; Dirac +4/3 T per unit index), Slavnov-Taylor relation of the logarithms
  V3 - G2 = GhV - Gh2 = C, b = -11/3 C + 4/3 T agreeing with the stored background-gauge weights; hypotheses (R),
  (Sh); vector-coupled Dirac, unbroken directions. synthesis.chiral-couplings-at-first-order-goldstone-couplings-
  from-the-masses-and-vector-like-massless-fields: any Dirac mass on the stored content forces three massive vectors
  with Goldstone couplings; massless gauge fields are vector-like on massive fields; the chiral Dirac loop's
  -8 a^2 m^2 defect. Anomaly recount (not filed, already stored): every triangle coefficient zero on the stored
  charges, four weak doublets per generation; kill condition K2 not fired. (KF) v6 (D4): chiral couplings and the
  two doublets one item, colour alone within the Hurth import, adiabatic-limit clause dropped.
- **op.wall-class-invariant: partial progress.** synthesis.rung-count-on-sides-with-few-positive-directions-is-a-
  stable-invariant-of-the-dying-line: k >= s(L) on every side; k = 4 on every side with p <= 4 of the L^5(4) and
  L^7(4) walls (the L^5(4) lower bound given the spin class (L2)); the old window "4 or 5" decided there. Open: type
  (5,1) on L^5(4); p = 5, 6, 7 on L^7(4); the value 6 given Stolz neither confirmed nor refuted (source not
  readable); the integral datum.

## Referees (Claude Opus 5.5, blind)
All nine new entities and all drafted corrections: SOUND WITH FIXES; none OVERSTATED or WRONG at the verdict level.
Restated on referee points: the double-wedge uniqueness to within the family; the Killing-bounded clause (iii)
(tame only after re-smoothing in l^2); the two-units sign in (iii); RU added a patch for the Kruskal-gauge theorem
(clause (iv)) and one-sentence patches for the seven unsorted rows.

## Decisions (Leon, 9 December): DECISIONS.md D1 to D4, and op.charged-centre settled.

## Open items for Leon
1. (HHI-D): a Dirac Calderon-projector proof would be new mathematics; commission as its own session or leave.
2. Spinor Bunch-Davies (Dappiaggi, Finster, Murro, Radici, arXiv:1902.09144): import after a full read, to make the
   de Sitter clause unconditional for m > 0.
3. Stolz/Crabb at m = 4 (the value 6 on L^7(4)) still needs reading with library access; the spin class (L2) is
   still unstored.
4. Gauge fields next: the Dirac-line leg and general gauge parameter; the background-gauge identity that the stored
   one-loop non-abelian numbers rely on; Duetsch-Scharf and Kraus 1998 as possible imports after a full read.
5. A window reading (W_Lambda) for the cosmological horizon was not adopted (no new postulate).

## Gates
New entities: lint 0/0, checkone pass, check4 0 errors, mutants run (no function flagged weak). Patched entities:
runcheck and check4 pass (M1, M2). Layers 1-3 after the maintainer pass: 0 errors, 0 warnings. Repin: 74 edges
re-confirmed. Full check: final-check.log. About 4.3M subagent tokens (attackers 2.6M, bridge 0.2M, referees 0.9M,
maintainers 0.55M).
