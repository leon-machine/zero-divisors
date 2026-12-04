# Fix round, run 2026-12-04-known-solutions

Referee reports: verify/RH.md, verify/RWJ.md, verify/RK.md, verify/RC.md. Bridge report: findings/bridges.md.
Read the report covering your entities in full and apply EVERY fix it lists, in place, in
store/claims/<id>/, including fixes to the IMPORTED entities you created. OVERSTATED items are restated to
the true weaker statement at every level (formal, technical, lay, one-liner, title). Referee wording given
verbatim is used verbatim unless you rebut it with a computation or a source you read (rebuttal in your fixes
file). Where a referee says a pin drags unnamed postulates into your cone, take the preferred fix (unpin and
compute inline, citing by mention), not the minimal one.

Run ONLY `flock /tmp/gate-<lock>.lock python3 colony/runcheck.py store/claims/<id>/check.py` (A attackers
lock 0, B lock 1). The orchestrator runs lint, check4 and mutants centrally. No git changes, no other store
files except your own folders (and references.yaml appends), no spawning, no killing processes. Write
findings/fixes-<name>.md ending "check4: pending (orchestrator)". Reply in a few lines.

## Leon's decisions so far (4 December)
- (H_E) is to be restated (v3): eternal hole traded for (Had-K) + (Stat); collapse holes on the smooth Vaidya
  field for all channels given only the Hadamard condition; (G) proved and dropped. The maintainer does this.
- (K3) is retired from (KF). The maintainer does this.
- J3 is restated (v5) so its only content is the realisation of each field channel by a harmonic combination
  of boundary-mode densities; (Q)'s weight clause is reworded as an identification of the counted array (the
  referees' wording, not "a definition"). The maintainer does this.
- Imports: Leon asked that imports be derived in geometric algebra where possible. Two derivations are under
  way (spherical harmonics and Hodge on the sphere; the causal Yang-Mills content at the store's order). The
  deep analytic imports (Gerard-Stoskopf, Dafermos, Luk-Oh) stay proposed imports, fixed per the referees.
  The Haefner import is to be DROPPED (comparison only): HB deletes its folder and cites Haefner 2009 as prior
  art by name in its derived entity, with no pin.

## Owners and the main items
- HA: gauge-covariance (RH 1: the unit of the massive field is right I sigma_3, left I_4 only at m_0 = 0;
  clause (v) restricted; future-pointing k); eternal hole (RH 2: technical vacuity sentence, one-liner and lay
  wording, (iii) parenthetical).
- HB: collapse all-channel entity (RH 3: graph-norm wording at every level; pin the gauge-covariance entity @1
  and delete (G) everywhere; "causal future of q" definition; comparison labelled a reading); Gerard-Stoskopf
  import (RH 4); DELETE the Haefner import folder (rm -r is allowed for your own new folder) and remove its
  pin and premise() call.
- WA: Matsubara (RWJ 1: OVERSTATED framing, use the referee's wording; (iv)(b) labelled computed unless you
  import Euler's product with DLMF 4.36.2 verified; no-multiplicative-anomaly remark; weak checks 3 and 5).
- WB: area law (RWJ 2: Lambda counterexample, restrict (ii)(a); spinors argued; wording; weak check).
- JA: current-boson (RWJ 3: (ii) header, (iii) sign, lay hypotheses, range of V, Ikeda-Taniguchi mention).
- JB: Regge-Wheeler (RWJ 4: hypothesis "not identically zero"; one-liner overclaim of (C2); r > 2M scope).
- KA: gauge-change (RK 1: F1-F5); tree tensor (RK 2: F1 unpin and compute inline, F2-F4); Hurth import (RK 4:
  O1-O5, use RK.md replacement text; page range confirmed; Hollands overlap note). A derivation agent may file
  a GA derivation of the Hurth content at the store's order: do not touch its folder.
- KB: zero-momentum subtraction (RK 3: OVERSTATED D1-D4; take the preferred D3 fix).
- CA: area radius (RC 3: add Dafermos's (141) to (v), restate (vii) and the one-liner per RC.md); Dafermos
  import (RC 1: OVERSTATED, add (141) and footnote 22, nu along the generators, (d) wording, lay); Luk-Oh import
  (RC 2: exponent alpha', (5.14), hypothesis wording, Remark on the sign of d_u r; cross-reference
  interior.imported-mass-inflation-stability (ii') in the note).
- CB: scale slot (RC 4: three wording fixes; add RC's unexpected-link remark on r'' = q r under (SC)).
