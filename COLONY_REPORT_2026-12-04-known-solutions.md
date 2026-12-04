# Report, run 2026-12-04-known-solutions

Request (Leon, 4 December 2026): focus on the open problems that standard physics has already solved and
"try to solve them". Then, on the imports: "can you derive them in GA?"

Method: ten attackers in five clusters (horizon state H, weights W, J3 J, gauge fields K, Cauchy horizon C).
They started on Claude Fable 5.2, which hit its usage limit after about twenty minutes; on Leon's choice they
were continued on Claude Opus 5.5 from the saved plans and drafts (credit names both where a draft was
continued). Imports were allowed only after the source was looked up in this session. One bridge pass, four
blind referees who re-read every import's source, one fix round, a blind second pass, two derivation agents
replacing imports by GA proofs, two maintainer agents under Leon's decisions D1 to D5. All results are
transport-absent: standard physics brought into the store.

## Outcome per record

- **op.r-premises-external / op.null-positivity-curved-horizons (horizon state).** The gauge-covariance step
  (G) is proved and dropped from both collapse theorems. On a named smooth (Vaidya) collapse field, (H_E) holds
  for all channels given only that the state is Hadamard (a bound in the graph norm of the sphere operator; the
  double limit holds for every profile). For the eternal hole, (H_E) is traded for (Had-K) + (Stat); a Kruskal
  gauge puts the whole extended Schwarzschild field on one flat chart, and (E0) is proved. Open: whether a Dirac
  state with (Had-K) and (Stat) exists. (H_E) v3 is now the Hadamard conditions.
- **op.residue-killing-weights / op.counted-mode-energy (weights and count).** Every array has the Matsubara
  frequencies kappa(Z + 1/2); the weight clause is equivalent to the counted array being self-dual, which the
  KMS condition does not force. Wald's entropy is blind to matter quadratic in the fields, so it does not fix the
  count unit; the label's energy function is Wald's entropy read backwards, given entropy matching (EM), which
  stays open. (Q) v5 states the weight clause as an identification.
- **op.helicity-per-boundary-mode (J3).** The current-boson identification is proved as an isomorphism on the
  neutral sector (Schwinger term, vacuum, boost weight); the spin-2 Regge-Wheeler reduction is proved given (C1),
  channel by channel, on r > 2M; spherical harmonics with completeness and the Hodge split on the sphere are
  derived in GA. J3 v5 keeps only the realisation of each field channel by harmonic combinations of densities.
- **op.qft-loops-and-renormalisation / op.qft-non-abelian-gauge-fields (gauge fields).** One-loop self-energy
  and vertex by zero-momentum subtraction need no regulator field (off shell; on shell F_1 and Z_2 keep the
  infrared log), so (K3) is retired from (KF). The scalar tree rules are derived from the stored density; the
  photon-line gauge change is proved; Yang-Mills with Dirac fermions is derived at first order and at second
  order on tree level (Jacobi and, for f != 0, mu = 1). (KF) v5 keeps the interacting charge with covariant
  lines in loops for the series' matter content.
- **op.cauchy-horizon-transport / op.kerr-ring (Cauchy horizon).** The crossing theorem's removal function is
  the area radius (r'' = S r for every spherically symmetric field); given Dafermos's condition (141), tractor
  limits exist iff the Hawking mass stays bounded, and Luk-Oh alone gives r' -> -infinity and a non-integrable S.
  The scale slot of null tractor transport obeys sigma'' = q sigma; under the semiclassical hypothesis (SC) the
  RNdS Cauchy horizon is case (c). A referee found the first Dafermos import stated without (141), false for
  Reissner-Nordstrom data; corrected. Open: does Luk-Oh's averaged bound imply (141)?

No record's status changed: no success clause was met.

## Imports (Leon, D4)
Derived in GA and retired: spherical-harmonic decomposition, Hodge decomposition. Partly derived: Hurth 1995
(first order and second order tree level derived; loops and all orders stay imported). Imported, each checked
against its source by a referee: Hurth 1995, Gerard-Stoskopf (Dirac Hadamard states exist), Dafermos 2005
(with (141)), Luk-Oh 2019. Dropped: Haefner 2009 (comparison only, cited as prior art).

## Store-wide finding (D5)
For the massive Dirac field in the even Hestenes form, I_4 flips the sign of the mass; the unit is right
multiplication by I sigma_3 (I_4 also serves at m = 0). Recorded in store/conventions.md; new record
op.massive-dirac-unit-audit lists 13 candidate results to audit. No result was edited for it.

## Decisions for Leon
1. Three entities still pin J3@4 (helicity-lift joints, the null-shell collapse result, the ingoing-sheet flux
   result): they used the per-ray reduction J3 v5 no longer states. Re-read them before repinning.
2. Pins left at older versions elsewhere (KF@4 by 13 assumes edges; (P), (R) assume (H_E)@2): repinned by the
   tool where content allows; read the (KF) dependants against v5.
3. Tree-tensor entity: its pin of ghost-quanta was dropped to avoid a cycle once ghost-quanta pins it.
4. Cameron-Sbierski not added to the mass-inflation Fact (not verified).
5. The Coulomb-gauge loop rules (C): import after looking up a source, or keep as a named hypothesis.
6. Euler's product for cosh (DLMF 4.36.2): import, or keep Matsubara (iv)(b) as computed.
7. The 13 results in op.massive-dirac-unit-audit.

## Gates
- All new and changed entities: lint 0 errors 0 warnings; check4 pass; mutants by each author.
- 53 touched entities: checkone pass where checks exist (9 are postulates or imports).
- Layers 1, 2, 3: 0 errors, 0 warnings. Build (layers 1, 2, 3, 5): 2530 entities, 8991 edges, 0 errors.
- Layout, site, lock, unit tests (OK). Layer 4 store-wide left to CI.
