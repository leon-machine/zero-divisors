# fixes-TB: fix round on entity 3

Entity: store/claims/synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
Referee: verify/R1.md, SOUND WITH FIXES for clauses (i) to (v), Reading OVERSTATED. Version, id, title and
clause numbering kept. Files touched: entity.md, proof-main.tex, check.py, coverage.yaml in that folder only.
The edit script is work/TB/fix_apply.py (applied once, atomically).

## No rebuttal
The referee is right on the main point and I rebut nothing. My own check of clause (i) already ran K on
fields with values in every grade; I drew the wrong conclusion from clause (v). The one-sided map K carries
the massless solutions of every grade (for a constant A of any grade, grad(x A / Q^(n/2)) = 0 in every
dimension, now pinned in the check for n = 3, 4, 5, 6: the passing exponents are exactly 3/2, 2, 5/2, 3). So
(v) shows only that the type of the symbol does not fix the GRADE-PRESERVING form of the action. The
statement "false as an implication from the type to conformal covariance" in the first filing, in my
findings file (section 4, T3d; the kill-condition summary; Decision 2) and in my first report is withdrawn
and replaced by the referee's wording.

## Fixes applied
1. The Reading (referee fix 1), at every level.
   - formal, Reading: the paragraph "What does not hold" is replaced by "What the type does and does not do":
     "So the sentence is a reading. The type of the symbol enters no proof here: the covariance of (i) to
     (iv) comes from the homogeneity of the vector derivative and of the reciprocal, and by (v) the type
     does not fix the grade-preserving form of the action, which exists in the middle grade only. The
     sentence is therefore not supported as an explanation; it is not refuted as a correlation, since every
     massless first-order equation here is carried by K." (the referee's text verbatim).
   - formal (v): heading now "The grade-preserving form exists only in the middle grade, the one-sided form
     in every grade; ..."; new sentence that x A / Q^(n/2) has zero gradient for every constant A of every
     grade and every n, with values not of grade r; closing sentence restated to match.
   - technical: "does not decide whether a field is conformally covariant" replaced by the referee's
     sentence (the grade-preserving form; K acts on every grade, changing the grade); the closing paragraph
     restated (a reading; type enters no proof; not supported as an explanation, not refuted as a
     correlation).
   - one-liner: "does not decide conformal covariance" replaced by "does not decide the grade-preserving
     form of the inversion and enters no proof", with the verdict on the sentence in brackets.
   - lay: "That explanation does not hold up ..." replaced by: not supported (the kind of zero divisor is
     used nowhere in the proofs), not contradicted as a pattern, and what it does not settle is the form
     that keeps the type of field unchanged (light in four dimensions against five).
   - proof, "The Reading": now says which facts each of (i) to (iv) uses (homogeneity, right
     multiplications, the identity sum e^a M e_a), that none uses the type, and gives the verdict.
   - extraction note: verdict sentence restated the same way.
   - title: unchanged ("Reciprocal on points acts on free first-order fields exactly at zero mass"); the
     referee accepts it as a name, and it does not mention the sentence.
2. Clause (ii) scope (fix 2): the closing sentence is now "So K+ (and K on the ideal) carries solutions of
   mass m to solutions of mass m exactly when m = 0; the statement is about these two maps of weight 2."
   Same in the technical level, the Reading (Limits), the one-liner and the proof of (ii).
3. Extraction note (fix 3): the sentence about "the action of the conformal algebra that the stored
   comparison ... lacked" is replaced by the referee's: these maps with translations and rotors generate
   the inversion part of a conformal action on the solutions; that they compose to a representation is
   standard and not proved here (decision for Leon whether the stored comparison should cite this). The
   Limits of the Reading now list the composition into a representation as not treated.
4. Prior art in the levels (fix 4): the technical level names the Kelvin transform of Clifford analysis and
   the Bateman-Cunningham inversion of Maxwell's equations (cited from memory), twice: where the positive
   clauses are labelled "the classical inversion restated in the series' algebra", and in the ledger
   sentence. The note says the same.
5. Clause (i), dimension (fix 5): "for every n on Q(x) > 0 (and on Q(x) != 0 for n even)"; the proof shows
   grad(x Q^(-n/2)) = n Q^(-n/2) - n x x Q^(-n/2-1) = 0.
6. Duplicate with entity 1 (fix 6): the last sentence of (v) (the decomposition k Cl(1,3) k = R k + P_k +
   R I_4 k) is dropped from the formal level, the proof and the check. Consequence for the pins:
   field-theory.fock-space-maxwell-modes@5 was cited in the proof only there. It is still used by the check
   of (iii) (the solutions (p.x)^d f with p f = 0 are built on the photon's plane), so the pin stays, and it
   is now cited with \claimref in formal (iii) and in the proof of (iii) at the step that uses it. Its
   premise() call is removed from the check of (v), which no longer uses it, and kept in the check of
   (iii). All six pins and the about-object are cited in the proof (counted after the edit: totality 2,
   the others 1 each).
7. Postulates (fix 7): the extraction note names the thirteen postulates other than the four foundation
   postulates, and says that all enter through the curvature theorem's pin of the stored first-order
   theorem, by clauses not used here.
8. "Extends clause (viii)" (the coordinator's list): removed as a claim about the stored entity. Formal
   (iv) now says "The case of a constant W is clause (viii) of that theorem"; technical: "For constant
   fields these are the stored kernels"; one-liner: "the constant cases are the stored kernels"; note:
   "clause (iv) proves for every smooth solution ... what clause (viii) of the stored curvature theorem
   holds for a constant map". As a decision for the maintainer: the referee confirms that (iv) is logically
   stronger than stored clause (viii); whether the stored curvature theorem's clause (viii) or its Reading
   should point to this entity is the maintainer's call (no stored file was touched).

## Check
check.py: the function for (v) loses the k Cl k grade count and gains the one-sided scan, pinned exactly:
[(3, [3/2], True), (4, [2], True), (5, [5/2], True), (6, [3], True)] (dimension, the exponents among
0, 1/2, ..., 8 for which x A / Q^p has zero gradient on every basis blade of every grade, and whether x A
has values of two grades for 0 < r < n). The pinned list (4, 2, 3), (6, 3, 4), the closed form and the type
checks are unchanged; the other four functions are unchanged. coverage.yaml updated for (v).
Run: `python3 colony/runcheck.py store/claims/<id>/check.py`: 5 of 5 PASS, premises touched as declared.
check4: pending (orchestrator). tp.lint, tp.checkone, tp.mutants: pending (orchestrator); not run by me.

## Proposed maintainer edit, not in the store: the trace identity
Target: synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins, clause (iii) (version + 1).
Statement. In the setting of that theorem (channel matrices with entries in span{1, J}, W = diag(w_alpha)
the real weights of the rotation, rho_q(M) the pair modes on the window, N > q):
 (a) for every channel matrix M with [W, M] = hM and EVERY channel matrix N,
         h tr(NM) = tr(W [M, N]);
 (b) hence, if h != 0 and [M, N] = 0, then tr(NM) = 0;
 (c) hence, by the stored clauses (i) and (ii) with M' = N^*, the commutator [rho_q(M), rho_q(N^*)^*] of a
     pair mode of helicity h != 0 with any pair mode at the same q is a number on the edge-clean vectors
     only when it is zero. (Stored clause (iii) has the case N = M^* and the rotation doublets.)
Hypotheses: finitely many channels (the trace is the finite trace); W any matrix, diagonal or not; no
hypothesis on N; the statement about modes inherits the hypotheses of stored (i), (ii) (edge-clean vectors,
N > q, equal shifts). It holds verbatim for any charge carried by a one-body generator W, not only the
rotation about the generator.
Proof. tr(N [W, M]) = tr(NWM) - tr(NMW) = tr(WMN) - tr(WNM) = tr(W [M, N]) by cyclicity; the left side is
h tr(NM).
Check (exact, five lines; work/TB/k4.py): 5 channels with weights 1/2, 1/2, -1/2, -1/2, 3/2, M with
[W, M] = M and a full N: h tr(NM) = tr(W[M, N]) = -13; N = M^2 commutes with M and tr(NM) = 0.
Proposed sentence for clause (iii): "More generally, if [W, M] = hM then h tr(NM) = tr(W[M, N]) for every
channel matrix N, so for h != 0 the commutator of rho_q(M) with rho_q(N^*)^* is a scalar on the edge-clean
vectors only when it is zero."
Proposed sentence for op.qft-bosons-and-the-rung-field (`known`): as in attack-TB.md, "Proposed text for
the open-problem record".

## Consequences for my findings file and report (corrections, recorded here)
- attack-TB.md section 4 (T3d), the K3 line of the kill-condition summary and Decision 2: read "a reading;
  the type enters no proof (homogeneity does); not supported as an explanation, not refuted as a
  correlation" wherever they say "false as an implication". Counter-model 2 there (grades 1 and 3 in
  Cl(1,3)) concerns the grade-preserving form only; K acts on those fields, changing the grade. A dated
  correction note is added at the head of that section.
- Decision 2 for Leon, restated: if the sentence is kept anywhere, a wording that the proofs support is
  "the reciprocal of positions acts on the massless free first-order fields, the maps K and K+ do not
  preserve a mass, and that reciprocal is total only on the completion"; the clause "because their symbol
  is type N" has no proof behind it and no counterexample against it as a correlation.
