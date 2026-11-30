# Report, run 2026-11-30-einstein-routes

Request (Leon, 30 November 2026, after merging pull request #72): "can you work on deriving the equations
then", choosing all three routes in one run.

Target: op.einstein-from-the-field-theory. Run 2026-11-30-three-biggest had reduced the problem to two
underived clauses, the SOURCE CLAUSE (the whole stress of matter is the source at first order) and the
DERIVATIVE BOUND (at most two derivatives, affine in the curvature), and shown by four exact models that
neither follows from the stored premises with (TT). So a derivation needs a further principle. This run
tested three candidate principles for whether each is series-native, whether it is the clause restated, and
what it yields.

Outcome in one paragraph. Einstein's equations are not derived. No principle tested saves a premise, and no
combination of them gives the equations with fewer premises than the present routes (Clausius with C_loc,
N+, Loc; or the imported action with (FS)). Four results were established, reviewed blind (two first-pass
referees, one second pass) and accepted after fixes; all are transport-absent. What changed is the map:
each clause now has a named principle that would supply it and a proof of what that principle costs, and
one clause emerged that all three routes need and none supplies: that the pair (h-bar, Omega) is the only
gravitational variable (equivalently, no state besides the two free directions of (TT) is exchanged at null
momentum).

Method: four attackers (Claude Fable 5.2): PA path independence (route 1), FA the frozen point (route 2), LA
the low-energy reading (route 3), XB adversarial across the routes and bridge-hunter. Two blind first-pass
referees (Claude Opus 5.5): R1 on PA and XB, R2 on FA and LA, each with exact recomputation and targeted
perturbations of the checks. One fix round by the authors; one blind second pass (Claude Opus 5.5) on all
four, whose small fixes were applied by the authors; one store-level citation fix (W215 on three entities).

Verdicts: first pass, four SOUND WITH FIXES (one clause of LA's entity OVERSTATED and restated; one hidden
input in PA's entity named; one identification in XB's entity OVERSTATED and restated). Second pass: three
ACCEPT WITH SMALL FIXES, one ACCEPT. Nothing returned to an author.

## What was established

1. synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free
   (route 1; title "Path independence with one generator: the momentum constraint and what it leaves free").
   Hypotheses: canonical variables for the first-order field, the stored response of matter (R), one
   generator for field and matter (ONE), path independence (PI), and the field's own generator from the
   closure result ($\Phi$, named in review: that result was obtained under (CON)).
   - proved: for scalar and Maxwell matter two energy densities bracket with the inverse derived metric as
     structure function; the matter part of the mismatch on the field's momentum is the whole momentum density.
   - proved given ($\Phi$), computed exactly: the mismatch equals the stored momentum constraint for exactly one
     choice of four cubic terms h pi pi, (-2, 1/2, 1, -1/4), relative to the stored form of the potential; a
     three-parameter family of divergence changes of the potential passes with matching cubic terms (found in
     the second pass). Without ($\Phi$) what is derived is only that the matter's whole momentum equals some
     local field expression.
   - argued: the energy constraint.
   - proved: one generator at a single lapse does not force the constraints (PI does work beyond (U)).
   - proved: "h is the field ordinary matter responds to" is a further hypothesis (a scalar coupled to the
     trace passes every identity).
   - P1 fired; P2 fired in part: (ONE), (PI), ($\Phi$) are not stored statements (the displacement freedom of
     clause (e) and the transport principle are silent), and the hypothesis count rises by one.
   - Teitelboim 1973, Kuchar 1974, Hojman-Kuchar-Teitelboim 1976 cited from memory (not retrievable); only
     Kouletsis gr-qc/9801019 read for its account of them.
2. synthesis.first-order-field-with-one-scalar-mixing-in-two-frames (adversarial).
   - proved: a scalar mixes with the first-order field in one way within the mixing block (the h block
     assumed); a change of frame removes the mixing and gives the stored equation with the stored source, the
     other matter then coupling to the scalar through its trace.
   - proved: in the coupling's frame, without a mass, it is stored model A with beta = -6c^2/(z f0 + 6c^2)
     (beta < 0 exactly for positive energy); with a mass it has model C's operator form at strength
     2c^2/(z f0 + 6c^2); model C itself is the auxiliary case z = 0, outside the scalar's kinetic hypothesis
     (restated after review).
   - argued: f0 = 1 - xi v^2, c = xi v for a curvature coupling xi_R. So (Q'), (C') are frame-relative.
3. synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric (route 2).
   - proved: on connections preserving I, with the frame metric on form indices, 15 invariant quadratic forms
     (10 Lorentz, 5 translation), 9 parity-even; 4 on torsion-free curvatures; eps(I,V,F,F) = Y(F,F) +
     tr(Ric0^2) (MacDowell-Mansouri is -1/4 of the Euler density plus the rest). The count is the known
     quadratic Poincare-gauge count (Baekler-Hehl-Nester arXiv:1009.5112; counts from the body, not read in
     full).
   - proved: the fourth-order symbol map has rank 2 with kernel exactly the wedge-only forms; tr(Ric0^2) and
     (R - 4 Lambda)^2 give fourth-order frame equations, are invariant under the stabiliser of I and keep
     Einstein's vacuum fields with the frozen Lambda stationary; inside the wedge-only class the frame
     equation is alpha G + lambda id.
   - argued, scoped to the four constructions examined (Chern-Simons, BF, stiffness, slot lattice): nothing
     stored fixes the two extra coefficients.
   - F1 fired; F2 fired in substance: what removes them is (P) with (T) on the density, which is (Q') in
     variational form.
4. synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms (route 3).
   - proved: every finite-order, covariant, displacement-invariant, conserved first-order operator is
     a(Q(p)) G_p + b(Q(p)) S_p (one at degree two, two at each higher degree; at four, the gradients of the
     Weyl square and R^2; the Euler form gives none).
   - proved: with a(0) = 1 the exchange has Einstein's pole and cone residue whatever the order; the coupling at
     large distance is Einstein's only when no root of a or c is real and negative (restated after review: a
     tachyonic root leaves an undamped cos(mr)/r term). The massive helicity-two partner always has the
     opposite sign; mu = -8 pi G b/3 (sign corrected in review, confirmed by two routes).
   - computed from the stored a_4: logarithmic weights 888, 1016, 40(1 - 6 xi_R)^2; slopes fixed, constants free.
   - proved given (L) (matter logarithms belong to the gravitational functional), to first order: the long-range
     term [296/(45 pi) + 2(1 - 6 xi_R)^2/(9 pi)] G/r^2, matching Duff and Liu (hep-th/0003237, read by the
     referee).
   - Models A and B are scale-free: the source clause is untouched. The exclusion scale is not fixed by the
     store: near the Planck mass under naturalness (Nat, assuming |1 - 6 xi_R| of order one), below about 56
     micrometres from observation alone. L1 fired in part, L2 weakly.

## Cross-route (findings/bridges.md)
- B1: on sources conserved at null momentum, half the sum over the two free directions gives
  <T1,T2> - (1/2) tr T1 tr T2 (computed): at first order and long range the two clauses reduce to "the two
  free directions are the only states exchanged at null momentum".
- B2: the fourth-order directions are contact terms between stresses at first order (argued); the first
  departure no change of frame removes is stored model D, at second order.
- B4: xi_R sits in three results (B = 8(1 - 6 xi_R); the R^2 slope; the tree mixing c = xi_R v); no value makes
  the scalar direction of the derivative clause exact in the stored frame.
- B5: one clause under all three routes: "the pair is the only gravitational variable".
- Premise count (XB, plainly): best combination (routes 1 and 3, first order, long range): three unstored
  hypotheses (one generator with path independence; regularity of the exchange apart from the pole; no further
  state at null momentum) against the two clauses, with a weaker conclusion. No combination beats the present
  routes.

## Decisions for Leon
D1. The one clause all routes need: register "the pair (h-bar, Omega) is the only gravitational variable; no
    state at null momentum besides the two free directions" as a premise beside (TT), or leave it as an attack
    item. Recommended: attack item only (registering it does not reduce the count).
D2. State the two clauses frame-independently as the pole clause, or keep (Q'), (C') in the frame of the stored
    definition. Recommended: add the pole form beside them.
D3. xi_R: do not fix it for this purpose; record that no value makes the derivative clause exact in the
    stored frame (supports the low-energy wording). Recommended.
D4. Record the derivative clause in low-energy form beside (Q'). Recommended yes.
D5. (PI), (ONE), ($\Phi$), (L), (Nat) stay local to their entities. Recommended.
D6. Literature: Hojman-Kuchar-Teitelboim 1976, Teitelboim 1973, Kuchar 1974, Brans-Dicke 1961, Dicke 1962,
    Callan-Coleman-Jackiw 1970, Stelle 1977/78, MacDowell-Mansouri 1977 are cited from memory; Baekler-Hehl-Nester
    counts from the body not read in full. No import recommended now.
D7. Assumes edges (maintainer-only), none created: FA's entity to (FS); the stored closure result and
    four-models entity could cite the new clauses (cubic terms; models A and C in two frames).
D8. Whether hypothesis (N) of the scalar's kinetic term is relaxed to admit z = 0 (model C exactly). No
    recommendation.
D9. Reword (LOC2) of the stored closure result to say it excludes a curvature coupling of the matter's scalars
    in its frame.

## Maintainer edits made on the branch (for review in the pull request)
- store/open_problems.yaml: a dated paragraph "(30 November, second run.)" under `known`, two attack items, and
  the four entities added to the problem's list. No status changed.
- store/references.yaml: five reference entries appended by the authors (DuffLiu2000, HindawiOvrutWaldram1996,
  Donoghue1994, Stelle1978, Kapner2007).
- No postulate, imported Fact or assumes edge was created; no stored entity was edited.

## Gates
In the workspace (never rerun on Leon's machine), after the last edit:
- tp.lint on each of the four entities: 0 errors, 0 warnings.
- tp.checkone: 6, 7, 9, 7 check functions pass (path independence, scalar mixing, quadratic invariants,
  low-energy bound).
- check4: 0 errors on each. tp.mutants: exit 0 on each, no W413.
- Store layers 1, 2, 3, 5: 0 errors and the same 3 warnings as main at 710e79e (baseline-layers1235.log
  against final-layers1235.log). An intermediate run had 3 new W215 (premises pinned but not cited in the
  proof); fixed.
- 468 unit tests pass (1 skipped).
- The full layer-4 run is left to CI.

Tokens: about 1.2M for the four attackers (attack, fix round, second-pass fixes) and about 0.8M for the three
referee passes; about 2.0M in all.
