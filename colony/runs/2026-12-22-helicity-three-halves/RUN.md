# Run 2026-12-22-helicity-three-halves: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-22-helicity-three-halves, off main at eb7d73d). Session name:
2026-12-22-helicity-three-halves. Credit model: Claude Opus 5.6. Pull request #94 (run 2026-12-21-price) is open and
touches op.wall-class-invariant and op.positivity-of-values only; nothing here depends on it.

## Request
Leon, 22 December 2026: "look at the open problems in the physics graph, look for fresh angles of attack. Before
committing to an approach I want you to read the graph and think deeply"; then, on the report, "Go ahead": register
angle 1 and the two quick closures as a run with referees, ending in a pull request.

Method: lean (one attacker, the orchestrator itself; two blind referees; one fix round). Every target starts from a
stored missing step, not from a resemblance of shapes (the lesson of the runs of 14 and 15 December).

## Targets
T1. op.einstein-from-the-field-theory. A field of helicity 3/2 (a one-form with values in the conformal spinors)
    with its first-order equation and its gauge freedom, on the frozen-point connection A_rho of Premise (FS).
    The two conditions every route still assumes are (Q') (field equation affine in the curvature and of nothing
    else) and (C') (the whole conserved stress is the source).
T2. op.gravitational-field-at-null-momentum, the item "one mass moved alone, which has no dressing of compact support".
T3. op.reversal-pair-shared-connection.

## What the store already holds (looked up before registration)
- Searches of store/, colony/runs/ and the reports for Rarita, gravitino, supercurrent, Goldstone spinor, Volkov,
  Buchdahl, helicity 3/2: only synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source
  (existence and locality at 3/2 on the same terms as other helicities; "it does not treat a source for helicity
  3/2") and the working notes of 13 December. No use for the field equation.
- (FS) and A_rho: synthesis.field-space-premise-parallel-frozen-point,
  synthesis.frozen-point-field-space-is-the-gtg-pair-and-its-omega-equation-is-the-torsion-equation (field strength
  of A_rho on torsion-free fields: the Lorentz block -(calR - Lambda/3)), Lambda = 6 rho.
- The two conditions and the four models: synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins,
  synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models.
- T2: clauses (3), (3a), (4) of synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction.
- T3: the Remark of synthesis.frozen-point-unique-for-the-field-space-connection; the decay entity's hypothesis (G).

## Pre-test (done in chat before this registration, disclosed)
1. Exact, twelve random algebraic curvatures in Cl(1,3): with [D_b, D_c] acting as the curvature bivector,
   e^a^e^b^e^c D_b D_c eps = (1/2) G(e^a) eps; a frozen-point term m e_a n (n odd, n^2 = +-1) adds a multiple of
   e^a eps, -6 m^2 n^2 of it.
2. Exact, one line of an open lattice: the double divergence of a ramp-and-plateau field on a line is
   delta_a - delta_b.
3. On paper: with a compensating spinor eta (delta Psi = D chi, delta eta = chi) the combination Psi - D eta is
   invariant on EVERY gravitational field. So with a compensator the gauge freedom selects nothing by itself and all
   content sits in what multiplies eta. K1b below is registered in the knowledge of this.
4. On paper: the MacDowell-Mansouri functional of a reversed tower equals this tower's in both readings.

## Prior art (never a premise)
Buchdahl 1958; Deser and Zumino 1976 (consistency of helicity 3/2 needs Ricci-flatness; supergravity); Penrose 1990,
1991 (twistors as charges of helicity-3/2 fields); Volkov and Soroka 1973, Deser and Zumino 1977, Samuel and Wess
1983 (a compensating spinor lets any matter couple); Townsend 1977 (the mass-like term with Lambda); Bergshoeff,
Freedman, Kallosh, Van Proeyen 2015 (Lambda > 0). Donnelly and Giddings 2016 (dressing and Poincare charges);
Beig and Chrusciel 2017, Carlotto and Schoen 2016 (shielding in cones). Linde 1988, Kaplan and Sundrum 2005 (energy
reversal and the vacuum term). Search excerpts read on 22 December for Buchdahl/Deser-Zumino/Penrose,
non-linear couplings, Donnelly-Giddings, Beig-Chrusciel; the rest from memory. All of it is standard physics.

## Clauses to prove or refute
T1 (A) On a torsion-free field the pure-gauge one-form D^rho chi solves the helicity-3/2 equation for every chi if and
       only if calG(a) + Lambda a = 0, Lambda = 6 rho.
   (B) The divergence identity: the equation implies (calG + Lambda)(g^l) Psi_l = 0 on every field; so on a field with
       matter the bare field has a constraint and no gauge freedom.
   (C) The same with the normal tractor connection (the transport's own): what condition results.
   (D) With matter: the equation with a source linear in a compensator eta; the exact condition; whether (C') and (Q')
       are derived or only moved.
   (E) The four stored models A to D under the result of (D).
   (F) The cost in content (sixteen per generation, the light-ray recurrence, dark radiation).
T2 (A) On the infinite cubic lattice the rearrangements with a dressing of finite support are exactly those with no
       monopole and no dipole. (B) One mass moved alone has a dressing supported on one lattice ray. (C) On the stored
       periodic lattice: supported on one closed line. (D) With a recoil partner on the axis: finite support.
T3 (A) The functional of the reversed tower in both readings. (B) The sign with which its stress enters, whole.
   (C) The rate. (D) The vacuum term.

## Kill conditions, registered before the attack round
K1a. (A) fails for some torsion-free field, or needs Einstein's equations as an input: T1 dead.
K1b. With matter, the coefficient of the compensator is put in by hand: the invariance holds for an arbitrary
     conserved source, so (C') is not derived. If it fires, T1 is reported as "vacuum equation derived from one
     hypothesis; with matter the whole-stress clause is moved, not removed".
K1c. A functional of the gravitational field alone with derivatives of the curvature can be added on the
     compensated side without loss of the invariance (models C and D survive). Then (Q') is moved, not removed.
K1d. No use of the frozen point or the series' connection is made that a textbook would not make: ledger absent.
K1e. The number of hypotheses is not smaller than on the present routes: stated plainly in every level.
K1f. The new field contradicts a stored premise or a stored count: named with ids.
K2a. The line dressing fails to commute with a constraint, or its curvature is not confined near the line.
K2b. The result only restates (3), (3a): then it goes in the record as a remark, not as an entity.
K3a. The two readings give different signs, or the sign depends on a choice no stored text makes.
K3b. A reading exists in which radiation and matter of the mirror enter with different signs.
Expected in advance: K1b and K1c likely fire; K1e likely fires.

## Filing
New entities only; nothing existing is edited, no premise adopted, no open-problem record changed before Leon
decides. No assumes edge. Each entity: tp.lint, tp.checkone, tp.mutants, check4. Store-wide layers 1 to 3 before and
after; layer 4 left to CI. Referees: Claude Opus, blind, two in parallel.
