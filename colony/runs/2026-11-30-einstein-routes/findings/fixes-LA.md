# Fixes LA (fix round), entity synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms

Referee report: verify/R2.md, section E2 (SOUND WITH FIXES; clause (ii) overstated). Every fix applied; none rebutted.

1. Clause (ii) OVERSTATED (large-distance coupling false with a real negative root). DONE at every level.
   Formal: the pole and cone residue are the stored ones; the coupling at large distance is the stored one
   only when no root of a or c is real and negative, otherwise an undamped cos(|Q_j|^(1/2) r)/r term. Proof:
   new paragraph "Large distances" (Yukawa, damped oscillation, principal-value cosine). Technical, Reading
   (a), Reading (b) (the induced root under (L) is this excepted case), lay and one-liner carry the
   qualifier. Title unchanged (it makes no such claim).
2. (v) "to first order in G c_W and G c_R": DONE in formal, technical and one-liner.
3. Sign of mu against b. SETTLED BY COMPUTATION, the referee is right: mu = -8 pi G b/3, a mass for mu > 0
   needs b < 0. My first filing had the plus sign (I had carried the second-derivative sign to the fourth
   derivatives). New check function
   check_sign_of_the_model_c_coefficient_against_the_free_anomaly_coefficient: on the cosine series the
   second derivative is minus and the fourth plus the profile; hence E + X (box id - grad grad) R is
   -(G_p - X S_p) on a wave, model C with mu = -X; trace of X S_p is b Q R_p for X = b/3; root 1/(3 mu) =
   -1/b positive exactly for b < 0; on a field of time alone the added map is 0 on e_0 and X R_p on e_j
   (the stored rho_b, P_b at first order). Reading, extraction note and proof (new paragraph) corrected. The
   relation stays labelled argued (the identification with the stored b needs (E)).
4. Proof (iii): nearest-root argument in place of the residue sum. DONE.
5. Reading (b): xi_R qualifier on |c_R| and the roots. DONE.
6. Lay: (L) named as an assumption; "weak gravity only" added. DONE.
7. "dimensionless |c_R|, |c_W|". DONE.
8. "since model C meets it (model D's first order is the stored one)"; "the photon, the gluons being
   confined". DONE. Extraction note: "(F) weaker than (Q') at first order".
9. outside_ga declared (kind imported). DONE.
Cross-entity: the identification of the scalar square with model C's term stays in this entity (clause (iv));
nothing to change here, the sibling cites it.

Gates run (lock 1): colony/runcheck.py: 7 of 7 check functions pass; tp.lint: 0 errors, 0 warnings.
check4: pending (orchestrator). tp.mutants: pending (orchestrator), check.py changed (one function added).
