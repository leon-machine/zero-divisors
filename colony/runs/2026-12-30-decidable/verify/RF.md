# Referee RF (lock 1): fields

Blind: findings/, work/ and the Targets section of RUN.md not read. Store, REFEREE.md, gate logs and the
open-problem records read. Scripts: verify/RF/ (heat.py exact; harm.py exact, sympy; flow.py floating point;
perturb.py and the perturbed copies of the three checks). All three stored checks pass under tp.checkone; all three
gate logs say 0 errors, exit 0.

| Entity | Verdict |
|---|---|
| one-loop-running-of-the-four-curvature-couplings... | SOUND WITH FIXES (theorem correct; tilt conclusion overstated at the lay level and in the Reading) |
| spinor-harmonics-of-the-two-sphere-as-restricted-monogenics... | SOUND |
| tensor-harmonics-of-the-two-sphere-derived... | SOUND WITH FIXES (minor) |

## 1. The running of the four curvature couplings: SOUND WITH FIXES

### Recomputed by my own route
- **Gauge and scalar part of the static logarithm, from the stored heat-kernel Fact alone** (heat.py, exact). The
  mixing term is a connection omega, so on vectors E = -Ric - (3/4)M_V^2 and on scalars E = -S + G. Then
  (1/2)tr E^2 + (R/6)tr E + (1/12)tr Omega^2 gives, on (tr M_V^4, tr GS, tr S^2, R tr M_V^2, R tr S), the
  coefficients 3/2, -1, 1/2, 1/2, -1/6. That is (1/2)B of clause (iii) exactly. No zero-point sum is used. The
  only place I put in a particular field is the Riemann contraction, evaluated on the Einstein static field.
- **One coupling by hand.** k_1 A^2 on four components has Laplacian 24 k_1 A = 24 k_1(N + m), so X_N feeds N and m
  with 24 k_1 each, as in L.
- **The whole matrix L**, rebuilt from the field with independent code at random couplings (real z): agrees with
  the closed form to 6e-14.
- **D-term diagonals, slopes and the invariant-plane condition** of (vi): confirmed by hand.
- **Clause (vii)**: the proof is correct, including the bound r' <= delta^+ r + |b| and the reversed direction.
- **Clause (viii)**, own Runge-Kutta run (flow.py), ten quartics fitted from the field:

| Quantity | Entity | Mine |
|---|---|---|
| Theta, upward | <= 0.0101 | 0.01007 |
| Theta, downward | not given | 0.00813 |
| X_N, tree reading at m_t | [-0.180, -0.149] | [-0.17998, -0.14906] |
| X_8 extreme | -1.04e-3 | -1.042e-3 |
| X_N, tree reading at the ceiling | down to -0.2012 | -0.20124 |
| X at m_t from the ceiling | (-0.1864, 0, 6.7e-4) | (-0.18636, 0, 6.68e-4) |
| k_1 = k_2 negative above | 6.6 TeV | 6.7 TeV (grid) |

### Literature
T. Markkanen, arXiv:1707.03415, eq. (3.5), and M. Herranen et al., arXiv:1407.3141, eq. (7), both read through a
fetched copy: 16 pi^2 beta_xi = (xi - 1/6)(12 lambda + 6 y_t^2 - (3/2)g'^2 - (9/2)g^2), quartic (lambda/4)phi^4.
The entity's one-doublet limit agrees term by term: put k_1 = lambda/4, the other quartics 0, ytilde = 0,
y = y_t/sqrt2 and act on X = (1, 1, 0, 0), the form A. The result is 48 k_1 + 12|y|^2 - (9/2)g^2 - (3/2)g'^2.

### The points asked
- **Hypotheses.** (L), (A), (Z) are named in the formal statement and the one-liner. None is stronger than the store:
  (Z)'s static logarithm follows from the stored Fact, by the computation above. Three standard rules are used but not
  named as such: second-order perturbation theory with Wick contraction (Step 4), energy = (1/2) sum of
  ln det integrated over frequency (Step 3), and the definition of the running (Step 0, repeated under (Z)).
- **Both logarithms needed at gauge parameter one.** Confirmed: at X = 0 the gauge loop has static +(1/3)R tr M_V^2
  and kinetic -(1/3)R tr M_V^2; the Weyl loop -/+ (1/6)R tr M_F M_F^dag.
- **"At one loop"** is said in the title, formal, technical and one-liner; the lay level says "the next level". Fine.
- **The float clause.** Labelled computed in the formal, technical and one-liner and kept out of the check. Not
  labelled in the lay level.
- **What the tilt conclusion rests on.** Both. The criterion (vii) is proved, but its hypothesis Theta < 1 along the
  flow is known only from the float run. The exact check covers frozen couplings only. So the conclusion is
  *computed*; "what carries this conclusion is the criterion of (vii)" reads as if it were proved.
- **Branch.** The conclusion holds only on the branch with the quartics at the D-term point at m_t. The formal
  clause itself says that on the stored transmutation branch no one-loop flow reaches the ceiling. The Reading and
  the lay level drop this condition, which is an overclaim.

### Fixes
1. *Lay, third paragraph*, replace the last sentence with: "It is still no here, by a numerical calculation and under
   two assumptions: that the four numbers are all zero at one energy, and that the field's self-couplings start from
   one particular simple set of values. Then that number stays within about four hundredths of zero over the whole
   range. For the other starting values the series has considered, the self-couplings become strong within a few TeV
   and this calculation does not apply."
2. *Reading*, replace "The doublets are not the scalar of the tilt fit at any scale of the range, by one loop as by
   the tree level" with: "On the branch of (viii), with the tree reading imposed at m_t or at the ceiling, the doublets do
   not reach the coupling of the tilt fit at any scale of the range (computed); on the stored transmutation branch
   nothing is concluded above a few TeV."
3. *(viii), last sentence*, replace with: "The conclusion is computed: it follows from the proved criterion of (vii)
   once Theta < 1 along the flow, and Theta is known from the numerical integration, with a margin of a hundred."
   Same change in the last sentence of Step 9. Add the downward value Theta <= 0.0082.
4. *(vii)*, add the clause (viii) uses: "For decreasing t the same holds with the largest eigenvalue of a - D in place
   of delta." It is at present in the proof only.
5. *(iv) label*, to: "proved given (A), (Z); the Weyl part of gamma_1 given (L)". It uses (iii), which needs both.
6. *Hypothesis (A) or (Z)*, add: "Standard one-loop rules are used: the second-order term of the effective action with
   free contractions, and the one-loop energy as half the frequency integral of ln det."
7. *Extraction note*, the one-doublet comparison is attributed to "the check's last instance: 12 lambda on four
   components". That instance computes 20 lambda on eight components and only quotes 12 at n = 4. Either add the
   four-component instance above to the check or say "by hand". Add arXiv:1407.3141, eq. (7), to the source.
8. *Reading*, "so their vanishing, which the stored counter-model of ... needs to be absent, is not kept" is not
   readable. Suggest: "so xi_8 = xi_9 = 0, one of the conditions that remove the stored counter-model of ..., is not
   kept by the running unless ...".
9. *Optional, strengthens the result*: replace the zero-point reading in (Z) by the Fact for the full gauge and scalar
   block. The proof now compares only the scalar and Weyl terms with it.

### Perturbations of the check (all caught)
Transverse factor 4 to 3; Wick sum 2 to 3/2; k_4 - k_6 to k_4 + k_6 in L; time-component mixing doubled.

### Ledger, novelty, cone
Transport-absent is right for the argument, and the note claims no novelty beyond the series' field. But the store
*computes* this entity's ledger as "essential", from its pins (get_claim, derived.ledger), while the text says absent;
the two harmonic results compute as absent. The maintainer should know the site will show "essential". No `assumes`
edge. The Krein
premise is named in (A). The past cone also inherits dark-matter and family postulates through the pinned results;
I found none used in this argument, so this is bookkeeping, not a hidden hypothesis.

## 2. Spinor harmonics: SOUND

- **Proof** checked step by step: the split, dimensions, symmetry, density, the rotor computation, no other
  eigenfields, the two halves. No gap found.
- **Independent route** (harm.py, exact). x ^ grad = -sigma.L, so 1 - x ^ grad is 1 + sigma.L. On harmonic
  two-component spinors of degree d = 0 to 3 it has eigenvalue d + 1 with multiplicity 2(d + 1) and -d with 2d
  (complex). Two columns make Cl(3,0), and the grade involution fixes the signs: +/-(k + 1), 8(k + 1) real each.
- **Analytic facts used**: density of the spherical harmonics, pinned (clause (v)) and proved in the store; the polar
  form and rotation invariance of the area measure, said in the text to be background. Nothing else.
- **Textbook status** is stated in the technical level ("classical Clifford analysis"), the tag and the note.
- **Perturbations** (all caught): cot term doubled; divisor 2k + 1 to 2k + 2; reverse replaced by the identity.
- Optional: say "classical" in the formal level too, as the two stored harmonic results do.

## 3. Tensor harmonics: SOUND WITH FIXES (minor)

- **Proof** checked line by line, including the divergence of B_c, Green's identity and the key step (iv): h(c) has
  zero divergence and zero curl, so the stored absence of harmonic tangent fields kills it. Correct, and not circular.
- **Independent route** (harm.py, polar components, exact): norm ratios 48, 240, 720 at l = 2, 3, 4; both components
  of div Z_Y = -(l-1)(l+2) grad Y at each. l = 4 is beyond the stored norm check.
- **Analytic facts**: those of the two pinned results, and stated.
- **Perturbations.** Caught: inner projection removed from the Hessian; factor (l-1)(l+2) to l(l+1); l(l-1) to l(l+1)
  in the closed form. **Survives:** deleting the trace term x tr h from div_S h. The check only ever takes the
  divergence of trace-free fields, so clause (i) for fields with a trace is untested (it is proved, and true).

### Fixes
1. *Check*: add div_S P = 0 on the sphere, which fails without the trace term.
2. *Proof (i)*: "on eleven polynomial trace-free fields" should be six (the check takes every other one). *Proof (ii)*:
   "four fields" should be five (four and a quarter turn). *Proof (iii)*: say "on every other stored harmonic of
   degree at most 4".
3. *Clause (viii), Reading*: it says only that the equations hold for Y if they hold for Z_l. The use of (C1) also needs
   the converse, that each channel part of a solution is itself a solution, with the two parities not mixing.
   Rotations alone do not separate Z_Y from *Z_Y, which transform alike. Add: "That the equations do not couple
   different degrees follows from the same covariance; that they do not couple the two parities needs covariance
   under reflections as well, or the stored closed forms (argued)."
4. *Formal, closing paragraph*: add "This is classical (Regge and Wheeler, Zerilli, York; from memory)". At present
   only the tag and the note say so.
5. *One-liner*: "(C1) derived, its covariance clause argued" to "the harmonic-analysis part of (C1) derived; its
   covariance clause argued".

## What the harmonics remove, and what stays

| Stored item | Removed | Stays |
|---|---|---|
| (SH), and the spinor half of (C1), of the scalar/Dirac/Maxwell channel result | all of it, for eigenfields regular in the constant frame; with the 4 December results (C1) and (C2) there are then fully derived | nothing |
| Clause (viii) of the current-boson result | hypothesis (SH) | nothing further |
| (C1) of the spin-2 channel result | completeness; the axisymmetric representative (harmonic part) | independence of m and no mixing of channels: argued |
| J3 (version 5 text; the store is at version 6) | the words "cited from memory" for (SH) and for the completeness in (C1) | the realisation itself, the premise's only content; (M) for Maxwell; the spin-2 horizon flux; convergence of the summed Regge-Wheeler displacement; covariance |

## Success clauses

- **op.curvature-coupling-across-subjects.** First two exits (identify the scalar of the tilt fit, or prove that no
  stored field can be it): not met. Last exit (the doublets' coupling beyond tree level): met at one loop, given (L),
  (A), (Z), as a running about the conformal point. The value at a reference scale stays an input. Whether that closes
  the problem or leaves it reformulated is the maintainer's decision; the record should say "one-loop running,
  conditional", not "the coupling is derived".
- **op.helicity-per-boundary-mode** ("J3 proved at the horizon"): not met. The harmonics remove cited inputs only.

## Overlap
No contradiction or duplication among the three. The spinor result overlaps in method with
synthesis.spectral-asymmetry-on-real-projective-five-space-from-monogenic-polynomials, and says so.

# Second pass

Revised folders re-read; findings/ and work/ still not read. All checks pass under tp.checkone (8, 5 and 7 functions);
the gate logs say 0 errors, exit 0. New perturbations: verify/RF/perturb2.py.

| Entity | Verdict |
|---|---|
| one-loop running | SOUND WITH FIXES: three small wording fixes below; no mathematics open |
| spinor harmonics | SOUND |
| tensor harmonics | SOUND |

## One-loop running
All nine points of the first pass were applied.
- **Tilt conclusion.** Restricted to the D-term branch and marked computed or numerical in the formal clause, the
  Reading, technical, lay, one-liner and Step 9. The transmutation branch is excluded explicitly at each level.
- **Clause (iv)** reads "given (A), (Z); the Weyl part given (L)". Clause (vii) has the downward case, clause (viii) the
  downward Theta <= 0.0082 (mine: 0.00813). The standard loop rules are named.
- **One-doublet instance.** The factor is 12(3/7) + 6(1/2) - (9/2)4 - 3/2 = -159/14, recomputed. It is the bracket of
  arXiv:1707.03415 (3.5) and arXiv:1407.3141 (7), with the same (lambda/4)phi^4. The instance reads it off the field,
  not off the closed form.
- **Heat-kernel function.** Same decomposition and coefficients as my heat.py (3/2, -1, 1/2, 1/2, -1/6), now on explicit
  24 x 24 maps on both fields. The statement added to (iii) is true.
- **Perturbations, all caught.** Heat-kernel function: Ricci 2 to 3; one sign of the connection; sign of the Riemann
  term. One-doublet instance: y = 1/2 to 1/3; Landau 3 to 2 (this also fails the older instances).

**Ledger wording: acceptable.** derive.ledger does follow the pins alone, so "essential" cannot be changed from the
folder without unpinning the object of the statement. The text separates argument from object correctly. It would be
clearer if it gave the value. Suggested last sentence of the Reading: "The ledger the store computes from the pins is
essential, because the results that define the rung field are; that describes the object, not the argument."

**Remaining fixes**
1. *One-liner and technical*: the bound on xi_N holds only when the tree reading is imposed at one end of the range.
   Both levels now omit this. One-liner: after "a numerical integration (not certified)" insert "from the tree reading
   imposed at m_t or at the ceiling". Technical: after "there," insert "with the tree reading imposed at either end of
   the range,". Without it the sentence is false, since X_N at the start is free.
2. *Lay, last paragraph*: "checked with exact arithmetic" follows directly on a numerical conclusion. Write "checked
   with exact arithmetic apart from that numerical step".
3. *Step 9*: "Theta reaches 0.0100" should be 0.0101 (0.01007), to agree with clause (viii).

## Spinor harmonics
The optional sentence was added: the formal level now calls the result classical, with sources marked as from memory.
Check and mathematics unchanged.

## Tensor harmonics
All five points were applied.
- **Trace term.** div_S P = 0, the sum -2x without the trace term, and div_S(x_1 x_2 P) = grad_S(x_1 x_2) are in the
  check; the general identity div_S(fP) = grad_S f is proved in (i) and is correct. The perturbation that survived the
  first pass is now caught.
- **Sample counts** (six; five fields and fifteen cases; every other harmonic; two per degree) match the code.
- **Argued clause.** No dependence on m, no mixing of degrees, no mixing of parities: true as stated, labelled argued in
  the formal, technical, one-liner, proof and note. The lay level claims only completeness, which is right.
- Optional: in "No mixing", the reason the degrees do not mix is Schur's lemma (the H_l are irreducible and pairwise
  inequivalent under rotations). That the projections commute with rotations is not enough by itself. The clause is
  labelled argued, so this does not affect the verdict.

## Success clauses
Unchanged. op.curvature-coupling-across-subjects: last exit met at one loop, conditional on (L), (A), (Z), as a running.
op.helicity-per-boundary-mode: not met.
