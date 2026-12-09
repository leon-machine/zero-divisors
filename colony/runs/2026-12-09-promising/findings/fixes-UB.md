# fixes-UB: fix round, run 2026-12-09-promising

Source: FIXROUND.md (section UB), DECISIONS.md (D1, D3), verify/RU.md, findings/bridges.md (B5 and the count note).
All patches are rebuilt from the stored entities by work/UB/patch1.py, patch234.py, patch5.py, patch6.py
(patchlib.py); every stored file kept, version + 1, credit and amendments entries, note `unit_audit_2026_12_09`
with `by: run 2026-12-09-promising`.

| item (RU) | fix applied | where |
|---|---|---|
| haefner-nicolas v2->3: evidence path, apostrophes, `by:` | evidence now `synthesis.two-units-...: check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it`; "field's unit" (the lost apostrophes came from the build script, fixed there for every patch); `by:` format | work/UB/patches/synthesis.imported-haefner-nicolas-.../entity.md |
| colour-angle v1->2: same two cosmetic fixes | same evidence reference and `by:` format | work/UB/patches/synthesis.imported-physical-colour-angle-.../entity.md |
| instantaneous-vacuum v5->6: sign of B_k | proof now has B_k phi = gamma_0 kappa phi (I sigma_3)^{-1} and B_k(phi) I sigma_3 = gamma_0 kappa phi, for the plane wave e^{-I sigma_3 k.x} as written; the check's Bk flipped to match | patch proof-main.tex, check.py |
| r-on-the-eternal-hole v1->2: (a) "only at m_0 = 0" | replaced by the referee's sentence verbatim (gauge-invariant for both readings exactly when the symbol commutes with Gamma, two-units (v); at m_0 = 0 either unit, for m_0 > 0 only the right unit) | patch entity.md, formal |
| r-on-the-eternal-hole: (b) "which the mass does" | replaced by the referee's wording: "which the mass permits (...; checked), though the flat vacuum's restriction does not correlate them" | patch proof-main.tex |
| (H_E) draft v3->4 | SUPERSEDED by HA's merged version 4 (D1) at work/HA/patches/synthesis.premise-boundary-state-regular-at-the-edge/. My folder is left in place, rebuilt with the corrected sentence so that HA can copy it; the maintainer should not apply it | work/UB/patches/synthesis.premise-boundary-state-regular-at-the-edge/ |
| the (c) row: spin-product | new one-sentence patch, v3->4, amendments kind restatement: the spinor values lie in the left ideal Cl(1,3)(1 + e_3 e_0)/2, where the right unit I_4 is right I sigma_3 on the even form (two-units (iii)), and gauge invariance is meant for its phases; evidence the two-units check `check_right_i4_on_the_bispinor_ideal_is_right_i_sigma3_on_the_even_field`; check.py unchanged | work/UB/patches/synthesis.spin-product-state-of-the-massless-dirac-field-.../ |
| table count | findings/attack-UB.md now says 244 rows for 243 ids (line 122 in both halves) and gives the counts after this round: (a) 6, (b) 116, (c) 0 | findings/attack-UB.md |
| reason on one-loop-vacuum-polarisation | row rewritten with the referee's reason (right unit as a coefficient on loop numerators; I_4 and q I_4 left multiplications; Fourier rule on components) | findings/attack-UB.md |
| bridge B5 / count note | the nine entities filed in this run were read by the bridge-hunter for the unit question: no further (a); recorded in the table preamble. No rewording of the colour-angle patch was asked beyond RU's | findings/attack-UB.md |

No rebuttals. Nothing in the referee report is contested.

Gate (only runcheck, under flock /tmp/gate-1.lock, on the patch folders): instantaneous-vacuum 7 of 7 check
functions PASS; r-on-the-eternal-hole 6 of 6 PASS. The other four patches change no check.

Notes for the maintainer:
- The r-on-the-eternal-hole, spin-product and (superseded) premise patches now cite the two-units entity with
  \claimref in the formal text and in amendments evidence, without a `uses` pin (FIXROUND: no repinning by
  attackers unless a referee asks; RU says the two UB patches with checks need no pin). If lint wants a pin for a
  claimref, add two-units@1 as a mention or pin at close.
- Two imported Facts (haefner-nicolas, colour-angle) take their amendments evidence from the two-units check; they
  have no check of their own.
- D3 also asks for the conventions.md sentence and closing the record: maintainer edits, not done here.

check4: pending (orchestrator)
