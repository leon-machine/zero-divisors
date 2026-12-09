# attack-HA (run 2026-12-09-promising): cluster H, angle A (constructive)

Target: does a Killing-stationary gauge-invariant quasi-free Hadamard state of the free Dirac field exist on the
extended Schwarzschild (Kruskal) field; what do clause (v) of
synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge and scope (1) of (H_E) v3 become.
Records: op.r-premises-external, op.null-positivity-curved-horizons.
Sections 1 to 4 written before any computation.

## 1. Orientation (direct lookups and literature looked up in this session)
- Store: clause (v) holds for every state with (Had-K) and (Stat) and says so may be vacuous. Kay-Wald is stored for
  the scalar field; Gerard-Stoskopf (existence of Hadamard Dirac states, no invariance) is stored.
- Literature, looked up 9 December 2026:
  - C. Gerard, arXiv:1608.06739 (abstract read): the Hartle-Hawking-Israel state of the Klein-Gordon field across a
    static bifurcate Killing horizon with wedge reflection is Hadamard, by Calderon projectors. Scalar only.
  - K. Sanders, arXiv:1310.5537 (looked up in the earlier run): scalar only.
  - B. Kay, Quantum field theory in curved spacetime (2nd ed.), arXiv:2308.14517 (first 100000 characters read
    through a summarising fetch): Kay-Wald, Sanders and Gerard are presented for the Klein-Gordon field; for the
    Dirac field it reports only a Hartle-Hawking-Israel-like construction on Kerr whose Hadamard property is said
    to be unknown.
  - Higuchi and Lima, arXiv:2107.10271: scalar.
  - Three web searches for a Dirac version: none found.
  So no verified import of existence for the Dirac field is available. The literature reaches scalar fields only.

## 2. Routes
R1 (import). Not available (above).
R2 (Euclidean, the scalar construction carried over). Wick-rotate the Kruskal gauge (T to an angle in the
   (T, X) plane), Euclidean Dirac Green function on the cigar, Calderon projector on the fixed surface of the
   reflection, Hadamard property by pseudodifferential calculus. Delivers existence with (Had-K). Needs: the Dirac
   version of the Wick-rotation theorem near an analytic Cauchy surface (Gerard-Wrochna, scalar), which is a
   paper-length piece of microlocal analysis not in the store or (as far as found) in print. Fails as a proof here.
R3 (own; Lorentzian, operator-algebraic). For the Dirac field the one-particle space is L^2 of Cauchy data, and the
   bifurcation sphere has measure zero, so K = K_+ + K_- (the two wedges) with no regularity question, unlike the
   scalar Weyl algebra. Build the double-wedge projection P from the Fermi function of the Killing generator on
   K_+ and the lift W of the reflection (T, X) -> (-T, -X): a pure gauge-invariant quasi-free Killing-stationary
   state for every beta. Then compute its restriction to the horizon through the stored flux trace: it should be
   the null vacuum exactly iff beta = 2 pi/kappa and the sign of the cross block is right. Delivers: (H0)-(H3) of
   (H_E), in form (c) with remainder zero, hold for the restriction of an explicit bulk state, so the CONCLUSION of
   clause (v) is not vacuous and the carrier-level clauses of (H_E) are satisfiable by a bulk state; it does not
   deliver (Had-K). Needs: the stored Kruskal gauge, the stored (iii), (iv), finite propagation speed.
R4 (from another subject). Average a Gerard-Stoskopf Hadamard state over the Killing flow, or take a limit
   t -> -infinity. The covariance mean is stationary; the Hadamard property is not preserved by a mean over a
   non-compact group. Fails.
Choice: R3 as the derived entity, with the structural half of R2 (what of the scalar construction transfers) as
labelled clauses: analyticity of the stored gauge, the wedge reflection's Dirac lift, the spin structure of the
disc fixing the antiperiod (rotation by 2 pi in the dual plane is -1), no square-integrable zero mode for m > 0.
The residue is then one named statement.

## 3. Kill conditions (registered before computing)
- H1 (RUN.md): existence needs a hypothesis the store cannot supply (analyticity beyond what is stored, a wedge
  reflection the Dirac field lacks, an index or zero-mode obstruction). Then the residue is that hypothesis.
- HA1 (against R3): the lift of the reflection is not a symmetry of the Dirac field on the stored Kruskal field
  (mass sign flips, or the conserved form changes sign), or it does not commute with the Killing flow. Then no
  double-wedge purification in this form.
- HA2 (against R3): the restriction of the double-wedge state to the horizon is not the null vacuum at
  beta = 2 pi/kappa for either sign of the cross block (unit mismatch between the right unit of the massive field
  and the carrier's I_4, or the fibre action of the reflection not a number). Then the candidate is not the
  Hartle-Hawking-Israel state and (H_E) is not shown satisfiable.
- HA3: the trace j of horizon profiles does not map V > 0 into K_+.

## 4. Results (labelled)
Filed (gates in section 9):
- DERIVED synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons
  (v1, status proved; transport-absent). Clauses:
  (i) the reflection (T, X) -> (-T, -X) is, in the stored Kruskal gauge, a displacement followed by the gauge
      change by the radial bivector sigma = e_rho e_t (sigma^2 = 1, not a rotor); W psi = sigma psi(reflected point)
      keeps the Dirac equation with the same mass, the flux through T = 0 and the right unit, is a unitary
      involution of the one-particle space, exchanges the wedges and commutes with the Killing flow (PROVED,
      COMPUTED). HA1 not fired.
  (ii) the one-particle space is the sum of the two wedge spaces, because it is L^2 of Cauchy data and the
      bifurcation sphere is a null set; the Killing group preserves each (PROVED). This is the point where the
      Dirac field is easier than the scalar field.
  (iii) for every beta > 0 and sign eps, C = [[c, -eps I s W], [eps I W s, 1 - W c W]], c = (1 + e^{beta h})^{-1},
      s = (2 cosh(beta h/2))^{-1}, is a projection commuting with the Killing group: a pure, gauge-invariant,
      quasi-free, Killing-stationary state of the bulk field, KMS at beta on the exterior wedge (PROVED).
  (iv) through the stored flux trace: profiles of V > 0 go into the exterior wedge space (HA3 not fired); the
      reflection acts on the generator fibres as -1 on U = 0 and +1 on V = 0; the restricted symbol in Mellin
      fibres is [[c_x, eps I s_x], [-eps I s_x, 1 - c_x]], x = beta kappa/2 pi, on BOTH horizons, against the null
      vacuum's [[c, I s], [-I s, 1 - c]]. So the restriction is the null vacuum iff beta = 8 pi M and eps = +1, and
      the same sign serves both horizons (PROVED, COMPUTED). HA2 not fired.
  (v) omega_* = omega_{8 pi M, +} realises every carrier clause of (H_E) for the eternal hole ((H0), (H1), (H2),
      (H3) in forms (a), (c) with remainder zero), and is KMS at 8 pi M on the whole exterior wedge algebra; no
      Hadamard condition used (PROVED).
  (vi) no other double-wedge state has (Had-K) (by the stored clause (v), contrapositive); omega_{8 pi M, -} is a
      pure stationary state, thermal at the Hawking temperature on both wedges, that is not Hadamard at the
      bifurcation sphere; and (HHI-D) "omega_* is Hadamard near the bifurcation sphere" implies that a state with
      (Had-K) and (Stat) exists (PROVED).
  Not obtained: (HHI-D) itself. ARGUED only: the structural inputs of the scalar proof are present (analytic
  gauge, reflection with a lift, the fibre factor -1 at the full period which fixes beta = 8 pi M for a Fermi
  field); the missing step is microlocal (Calderon projector of the Wick-rotated Dirac operator is a Hadamard
  projector).
- IMPORTED synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard (Gerard,
  arXiv:1608.06739, Theorem 7.5, Proposition 7.4, hypotheses of Subsects. 2.1, 2.2, 2.4; Sanders 2015 as origin).
  Verified this session through a fetch of the arXiv text (theorem number, hypotheses, conclusions; proofs not
  read). Scalar field, mass function bounded below by a positive constant. Not used as a premise.
- references.yaml: appended Gerard2016HHI, Sanders2015 (keys checked absent).

## 5. Answer to the target
Existence of a Killing-stationary quasi-free HADAMARD state of the Dirac field on the extended Schwarzschild
field is NOT settled: no proof exists in the literature found (scalar only: Sanders, Gerard; Kay's 2023 review
reports nothing for spin one-half beyond a Kerr construction with unknown Hadamard property), and a GA proof of
the microlocal step is paper-length and was not attempted as a store proof. What IS settled:
- a Killing-stationary pure gauge-invariant quasi-free state exists (trivially, for every temperature), and
  exactly one of them restricts to the null vacuum on the horizons; it is explicit;
- the conclusion of clause (v) and the carrier clauses of (H_E) are not vacuous: they hold for omega_*;
- the hypothesis (Had-K) of clause (v) is non-vacuous if (HHI-D) holds, and within the double-wedge family
  only if it holds.
What clause (v) becomes, exactly: "(v) If omega satisfies (Had-K) and (Stat) then [unchanged]. The conclusion is
realised: the double-wedge state omega_* (Theorem double-wedge, (iii) to (v)) is gauge-invariant, quasi-free,
pure, satisfies (Stat), and omega_* o psi_N = omega_0 exactly; whether omega_* satisfies (Had-K) is statement
(HHI-D) of that theorem, proved in the literature for the Klein-Gordon field only (Fact imported-hartle-hawking-
israel...)." And "What is not obtained (1)" becomes: "That a state with (Had-K) and (Stat) exists: this holds if
(HHI-D) holds; a stationary state satisfying every carrier clause of (H_E) does exist (omega_*), so clause (v)'s
conclusion is not vacuous even if its hypothesis were."
What the eternal branch of (H_E) v3 becomes: two options for Leon (section 8, decision 1).
  Option A (minimal): scope (1) unchanged, plus one sentence: "The carrier clauses (H0), (H2), (H3) are realised
  by the restriction of the double-wedge state omega_*; the Hadamard form of scope (1) is non-vacuous if (HHI-D)."
  Option B (recommended): scope (1) reads "it is a state omega of the field on the Kruskal field that is invariant
  under the Killing flow, (Stat), and whose carrier state omega_N satisfies (H3) in form (c) (bounded remainder
  at the edge); (Had-K) is a sufficient condition for form (c) (Theorem h-e-on-the-eternal-hole (v)), and the
  double-wedge state omega_* satisfies (Stat) and form (c) with remainder zero, so this branch is satisfiable."
  This makes the eternal branch a premise known to be consistent, with the Hadamard condition as its physical
  justification and not as its content.

## 6. Kill conditions
- H1 (RUN.md): none of the three named obstructions is present (analyticity: stored gauge is real analytic;
  wedge reflection: has a Dirac lift, by a bivector that is not a rotor; index or zero mode: none enters the
  Lorentzian construction). H1 fires only in this form: the residue is (HHI-D), a statement no stored result or
  verified source supplies for the Dirac field. Stated exactly: "the two-point functions of the double-wedge state
  omega_{8 pi M, +} of the Dirac field on the Kruskal field have the Hadamard form on a neighbourhood of the
  bifurcation sphere", for which it suffices to prove the Dirac counterpart of Gerard's Theorem 7.5 (the Calderon
  projector of the Wick-rotated Dirac operator on T = 0 defines a Hadamard state).
- HA1, HA2, HA3: not fired.

## 7. Answers to the sibling's questions (HB, item 2) and the bridge lead
- Kay-Wald as imported covers the scalar field only (the stored Fact says so).
- The spin one-half Hartle-Hawking-Israel state is not known to be Hadamard (literature above).
- The store's (Stat) is invariance under alpha_t psi(x) = U_t~(x) psi(f_t x), the spinor lift of the Killing
  isometry: the same stationarity as in the literature. The double-wedge states satisfy it.
- HB's findings file had no results section when read (twice); nothing of HB's is duplicated here.
- Bridge lead (unit audit against the horizon state): the one-particle unit of the massive field is right
  multiplication by I sigma_3; the entity uses it throughout (every map is a left multiplication or a
  displacement), and says that the carrier's "I_4" is that unit carried by the trace. The check also pins that
  left I_4 reverses the mass. No stored conclusion changes.

## Unexpected links
- The reflection's lift is left multiplication by sigma = e_rho e_t with sigma sigma~ = -1: the Dirac equation is
  covariant under S psi for any even S with S a S^{-1} a vector map (only S^{-1} enters), while the current picks
  up sigma sigma~. So the one-particle wedge reflection is linear and needs no charge conjugation; the stored
  wedge-reflection results (synthesis.wedge-reflections-compose-to-the-two-pi-rotor..., the twisted modular
  reflection Fact) work at the level of the field algebra. Worth cross-citing by the maintainer.
- The reflection acts as -1 on the fibre of U = 0 and +1 on the fibre of V = 0; with the exchange of which half
  lies in the exterior wedge the two reversals cancel, so one cross block gives the null vacuum on both horizons.
- op.null-positivity-curved-horizons: the state condition (positive affine null translations on the eternal
  horizon) is satisfied by the restriction of an explicit bulk state on both horizons. This is existence of a
  bulk state with the property, not a derivation that the series' state has it.
- For the Dirac field the algebra of the Kruskal field equals the algebra of the two wedges (null set), so
  "extension across the bifurcation sphere" is automatic and the whole content of the HHI theorem is the
  Hadamard property; for the scalar field the extension itself is a theorem (Sanders).

## Proposed text for the open-problem record (op.r-premises-external, an addition to "known")
(9 December.) For the eternal hole the existence question behind (Had-K) and (Stat) is reduced to one statement.
On the stored Kruskal field the Dirac field has, for every period and either sign of the cross block, a pure
Killing-stationary gauge-invariant quasi-free state thermal on each wedge, built from the lift of the wedge
reflection by the radial bivector; its restriction to either horizon is the null vacuum exactly at the period
$8\pi M$ and one sign, so every carrier clause of (H$_{E}$) holds for the restriction of an explicit state of the
bulk field, and no other state of the family can be Hadamard at the bifurcation sphere
(\claimref{synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons}).
What remains is (HHI-D): that this state is Hadamard near the bifurcation sphere. For the Klein-Gordon field with
mass bounded below the corresponding statement is a theorem
(Fact \claimref{synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard}); for the
Dirac field no proof was found in print. A route: the Dirac counterpart of the Calder\'on-projector argument on
the Wick-rotated Kruskal gauge.
For op.null-positivity-curved-horizons, one sentence: the state condition is satisfied on both horizons by the
restriction of the double-wedge state (same reference); deriving it for the series' state stays open.

## What the maintainer would change, exactly
1. synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge v2: clause (v) and "What is
   not obtained (1)" as in section 5; technical and one-liner last sentences ("existence of such a stationary
   Dirac state is not shown") become "a stationary state with the conclusion exists (the double-wedge state); that
   it is Hadamard at the bifurcation sphere is not shown"; add the new entity to lineage or uses of a remark only
   (no new premise: the theorem's proof is unchanged).
2. synthesis.premise-boundary-state-regular-at-the-edge v4: scope (1) by option A or B (Leon's decision 1).
3. store/open_problems.yaml: the two additions above; add both new ids to the records' entity lists.
4. Optional: the scalar Fact pinned in the scope note of synthesis.n-plus-null-ground-state next to Kay-Wald.

## Decisions for Leon
1. (H_E) v4, eternal branch: option A (keep (Had-K) + (Stat), add that the carrier clauses are realised by
   omega_* and that (Had-K) is non-vacuous if (HHI-D)) or option B (premise = (Stat) + bounded remainder at the
   edge for the bulk state's restriction, with (Had-K) as a sufficient condition; provably satisfiable).
   Recommendation: B.
2. Whether (HHI-D) is recorded as the residue of op.r-premises-external for the eternal hole. Recommendation: yes.
3. Import filed: Gerard arXiv:1608.06739 Theorem 7.5 with Sanders 2015 (scalar Hartle-Hawking-Israel state).
   Verified through a summarising fetch of the arXiv text; proofs not read; Sanders' theorem numbers quoted from
   Gerard's citations. Keep, or have a referee re-read the source first.
4. Whether to commission the Dirac Calderon-projector proof ((HHI-D)) as its own derivation session: it is a
   microlocal argument on the Wick-rotated Kruskal gauge, long, and would be a new result (not found in print).
5. Literature cited from memory in the new entity (not imported): Kay 1985 (double-wedge purification),
   Bisognano-Wichmann, Sahlmann-Verch 2000, Hawking-Ellis Sec. 5.5 (T = 0 is a Cauchy surface), Mellin-Plancherel
   and Euler's integral (as in the pinned null-vacuum theorem).
6. Could not read: the arXiv author listing page (rate-limited by the fetch service) and the arXiv API (blocked);
   Kay's review was read only to character 100000 of 156337. A Dirac HHI paper indexed only there would have been
   missed; three web searches found none.

## 9. Gates (lock 0)
- derived entity: lint 0 errors 0 warnings; checkone 5/5; mutants all ok (first run gave W413 on the Dirac lift
  check, whose fingerprint read only even grades of an odd residual; fixed by summing the odd components, rerun
  clean); check4 0 errors, 0 findings, check result pass.
- imported entity: lint ok; no checks (an import); check4 0 errors, 0 findings.
Status: done; nothing left running.
