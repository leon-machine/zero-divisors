# fixes-CA (fix round, run 2026-12-04-known-solutions)

Source: verify/RC.md items 1, 2, 3; FIXROUND.md; findings/bridges.md (K3, K4). All referee fixes accepted; no
rebuttal. The referee's central point is correct: Dafermos's (142), (148) and the finite V-range with
non-degenerate metric are proved only under his condition (141), int kappa dv < infinity; Reissner-Nordstrom data
satisfy every other hypothesis and have nu(u, Vbar) = 0. The stored clause (b) was therefore false as written.

## synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry (RC 1, OVERSTATED -> restated)
- formal: (141) inserted after "If p > 1" with the referee's wording (kappa = -Upsilon/(4 nu), label invariance).
- (b) retitled "(The derivative of the radius along the horizon's generators.)", sharpened to
  -A(u) <= nu(u, Vbar) <= -a(u) < 0, locally uniform.
- (d): "no spherically symmetric extension through the Cauchy horizon, of the kind in (a), has a derived metric
  of class C^1"; added "the lower bound implies (141) (footnote 22), so (a) to (c) hold under it".
- Added: "Without (141) the source gives only continuity ... for Reissner-Nordstrom data (141) fails and
  nu(u, Vbar) = 0."
- technical: (141) named; "transverse derivative" -> "derivative of the radius along the horizon's generators".
- lay: "and is not torn apart" deleted. one-liner: "given (141) (implied by the lower bound)" inserted.
- locator: Section 11 (condition (141)), footnote 22, (141), (149) added. Note: scope correction paragraph,
  U = min(U_4, U_5), the nu bound now confirmed. source_formal: Theorem 11.1 and Section 11 restated with (141)
  and footnote 22.

## synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon (RC 2, SOUND WITH FIXES)
- (5.15) exponent: alpha' with ceil(alpha') in [3, 4s - 2) in formal, source_formal and note.
- Theorem 5.1 data: "with d_U phi bounded there" ((5.14)) in formal; (5.12), (5.14) in source_formal.
- (c): "For the maximal development of admissible two-ended Cauchy data (the source's definition, omega_0 > 2)".
- Remark on the sign of d_u r (lambda/Upsilon -> -infinity is (mu - 1)/(4|nu|) -> infinity, satisfied by
  mu -> infinity or nu -> 0) in formal and note.
- Note: cross-reference to interior.imported-mass-inflation-stability (ii') with the overlap analysis; fold option
  as (ii'') keeping (5.15) explicit; doi for LukOh2019a flagged for the maintainer (append-only rule).

## synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon (RC 3, OVERSTATED -> restated)
- (v): "with p > 1 and its condition (141) (automatic under the lower bound of its clause (d))".
- (vii): replaced by the referee's true statement verbatim: Luk-Oh alone gives r' -> -infinity, int|S| = infinity,
  so (1), (2), (4) fail; slot, Hawking-mass and crossing statements need (v)'s hypotheses including (141);
  "the pointwise lower bound is replaced by (141); the sources prove (141) only under the pointwise bound, and
  whether the averaged bound implies it is not settled."
- proof (v): (141) assumed at the start; C^2 regularity remark (approach side uses only a continuous Schouten map).
  proof (vii): failure of (4) argued from Luk-Oh alone (Upsilon continuous positive); the Hawking-mass step cites
  Dafermos (b) under (141).
- one-liner: the referee's suggested text verbatim ("given his integrability condition on kappa", "parallel
  tractors have limits iff the Hawking mass stays bounded").
- technical: (141) added where Dafermos's theorems supply the hypotheses; "transverse derivative" replaced by
  the referee's wording.
- note: "(given Dafermos's condition (141))" on the L^1/mass equivalence; genericity paragraph restated (averaged
  bound gives only the failure of (1), (2), (4)); decision (4) added ((141) named hypothesis, open residue;
  C^2 regularity). lay: the integrability condition mentioned.
- check: comment on check_label_invariance marks l(r) < 0 as the (141)-dependent hypothesis. Not changed: bare
  assert rather than GA.check (referee's "weakness", not a listed fix; failures are recorded either way).
- runcheck (lock 0): 10/10 PASS.

## Findings-file consequences
- Decisions for Leon, item 3 (clause (vii) mass blow-up without a pointwise bound): withdrawn as stated; the mass
  conclusion now needs (141). New residue for the record: does Luk-Oh's averaged lower bound imply Dafermos's (141)
  (equivalently a negative limit of d_u r on the Cauchy horizon near i+)?
- Proposed record text (attack-CA.md): read "the L^1 condition fails on every such ray, the Hawking mass is
  unbounded" as "the L^1 condition fails on every such ray (Luk-Oh); given (141), the Hawking mass is unbounded and
  the divergence is in the nilpotent slot". Merge with CB's text per bridges K4.

check4: pending (orchestrator)

## Second pass (verify/R2.md nits)
- N1: Luk-Oh Fact clause (a) now states "with Upsilon > 0 on it (the source bounds log Omega - log Omega_RN)"; the
  area-radius proof of (vii) cites that clause for Upsilon >= Upsilon_min > 0 and takes u_0 < min(u_s, u_lambda).
- N2: area-radius technical level: "(generic by their second paper, arXiv:1702.05716, not imported)".
- No check changed; runcheck not rerun. check4: pending (orchestrator)
