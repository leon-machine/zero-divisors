# Attack WA (cluster W, angle A constructive): op.charged-centre

Status: DONE. Two entities filed, all gates clean. (Pre-registration below was written before any computation.)

## Orientation (direct lookups)
- synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order (v1): Gram on
  (r dr, dt_S, mu1, mu2) is diag(-N, r^2/N, -1, -1); counted in x = r^2/N it is diag(-1, x, -1, -1), type
  (0,3)|(0,4). q is a parameter; no Maxwell field; the weighted limit of Omega "is not computed".
- sheaf.tameness v2 (definition): order counted in a named defining function, Gram entries smooth in it.
- Neutral-centre wall results: sheaf.schwarzschild-degeneration-boundary-tame, sheaf.uniqueness-weighted-module
  (rain-bounded uniqueness), sheaf.weights-are-forced-are-kasner-exponents, sheaf.weighted-limit /
  interior.weighted-limit-theorem (residue -sum p_i B_i), sheaf.one-sided-completion(-singularity),
  sheaf.wall-gram, sheaf.determinant-identity-blow-up-expansion, sheaf.conservation-degeneracy-located.
- Other subject: synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue (an aligned Maxwell field
  at a spacelike Kasner wall never supplies a residue, it bounces); synthesis.imported-maxwell-stress-spacetime-algebra.
- Observation from the lookups (before computing): sheaf.degeneration-sheaf and sheaf.one-sided-completion are
  stated with the dying eigenvalue POSITIVE on the physical side: (p,q) -> quotient (p-1,q), far side (p-1,q+1),
  "physical case Cl(1,3), Cl(0,4)". That is the charged centre's type, not the Schwarzschild centre's, which is
  the sign-reversed case handled by sheaf.one-sided-completion-singularity with mu nu < 0.

## Routes
Item 1 (weighted limit of Omega, residue relations with the Maxwell stress):
- R1 (the record's own): compute Omega exactly for the static field in the Killing-adapted frame, normalise by
  the radial proper distance s, take the limit; then derive the relations of the exponents from the Einstein
  equation with T(a) = -1/2 F a F for exact power-law fields with a spacelike transverse direction.
  Needs: lib/gtg static_field, the Maxwell import. Fails if the limit depends on (M, q, Lambda) or the
  relations leave a family.
- R2 (from the Kasner-wall subject): the potential picture of the stored Maxwell-Kasner result (DeWitt form,
  wall potential) continued to a spacelike transverse variable. Delivers the same relations; heavier.
- R3 (own): trace-free shortcut: any trace-free source gives sum p^2 + (sum p)^2 = 2 sum p; with the
  alignment of the Maxwell stress this pins the point. Folded into R1 as a clause.
Choice: R1 with R3 as a clause, and the timelike-normal case as a contrast against the stored bounce result.

Item 2 (selection and completion):
- R4 (the record's own): find a principle replacing rain-boundedness. Candidate (K): bounded components in the
  orthonormal frame adapted to the Killing field, coefficients smooth in l = |g(xi,xi)|^(-1/2), counted in l^2.
  Delivers a module at both centres. Needs to reproduce W at the neutral centre.
- R5 (from the completion subject): apply obj.sheaf.collar-data-coupling to the first-order module directly:
  explicit 6x6 Gram, determinant, signature, shadow wall, ladder pair.
- R6 (own, negative): prove no principle reaches it (e.g. every geodesic congruence misses the centre). Only
  if R4 fails.
Choice: R4 then R5.

## Kill conditions (registered before computing)
- W1 (the run's): the completion needs a counting function outside sheaf.tameness v2's scope.
- KA1: the weighted limit of Omega does not exist, or the Maxwell-sourced relations do not pin the exponents
  (a family remains, or they depend on M, q, Lambda).
- KA2: (K) does not reproduce the stored weighted module W at the neutral centre, or at the charged centre it
  gives a module that is not first order in any admissible counting function.
- KA3: at the charged centre every sign of the coupling puts a shadow wall inside the physical region, or the
  (2,4) signature is not reached.

## Results

### Filed (both status proved; lint 0/0, checkone pass, mutants ok on every function, check4 0 errors)
1. `synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress`
   (attack item 1). All clauses PROVED, with exact checks from the gauge fields (lib/gtg.py) at rational points.
   - (i) The stored field with parameter q is the Einstein-Maxwell field: calG(a) + Lambda a = (q/r^4) sigma a sigma
     = -8 pi T(a), T(a) = -1/2 F a F, F = (e + I g) gamma_1 gamma_0 / r^2, q = 4 pi (e^2 + g^2); D.F = 0 = D^F.
     (The record's "the charge is a parameter of the field; no electromagnetic field is treated" is now closed.)
   - (ii) In the static gauge (frame adapted to the Killing field, parallel along radial lines):
     Omega(hb(gamma_i)) = -H_i n^{-1} gamma_i, n = gamma_1, H_t = (-q + Mr - Lambda r^4/3)/(r^2 sqrt N),
     H_theta = sqrt N / r^2, plus the sphere term.
   - (iii) Weighted limit in the radial proper distance s: s Omega(hb(gamma_i)) -> -p_i n^{-1} gamma_i with
     p = (-1/2, 1/2, 1/2) for every M, q, Lambda; corrections -(M/3q) r and -(M/6q) r, so O(s^(1/2)) (O(s) at
     M = 0); the residue B_w = n^{-1} v squares to -1/4 (half a unit rotation; the neutral centre's is a unit boost).
   - (iv) Power-law fields with a spacelike normal: calR(n) = -(S2 - S1)/s^2 n, calR(gamma_i) = -p_i (S1 - 1)/s^2
     gamma_i, scalar -(S2 + S1^2 - 2 S1)/s^2. Vacuum iff S1 = S2 = 1 (or p = 0); any trace-free source forces
     S2 + S1^2 = 2 S1.
   - (v) THE ANALOGUE OF sum p = sum p^2 = 1: with a normal-aligned Maxwell stress of positive energy density the
     relations have exactly one solution: sum p = 1/2, sum p^2 = 3/4, p_0 + p_2 = p_0 + p_3 = 0, 8 pi rho s^2 = 1/4.
     No free parameter (not a variety: a point). A tangential alignment, or any alignment at a timelike normal,
     solves the equalities only with 8 pi rho s^2 = -1/4: no solution. This is the residue-level reason for the
     stored fact that a Maxwell field at a cosmological Kasner wall bounces and never sets a residue.
   Kill condition KA1: did NOT fire.
2. `synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion` (attack item 2). All clauses
   PROVED (the definition of Killing-boundedness is made in the entity; that the series should adopt it is NOT
   claimed).
   - Principle (K): one-forms with coefficients smooth in l = |g(xi,xi)|^(-1/2) (xi the Killing field) and bounded
     components in the Killing-adapted orthonormal coframe. The module is free on (l dr, dt_S, mu_1, mu_2).
     At the Schwarzschild centre it IS the stored rain-bounded weighted module W; at a charged centre it is the
     unweighted Killing profile (the module in which the stored result found first order counted in x).
   - Normal form at both: Gram diag(-eps, eps l^2, -1, -1), eps = sign of the Killing norm at the centre; det -l^2;
     boundary-tame counted in l^2, tame on the double; type (0,3)|(0,4) for eps = +1 (charge, or negative mass),
     (1,2)|(2,2) for eps = -1 (Schwarzschild). At a neutral centre l^2 is an equivalent defining function to r.
   - Uniqueness: the only Killing-bounded extension of corank one and first order in l^2.
   - Completion: det h = l^2 + 2 eps mu nu beta^2 (with n_0.n_inf = -1). Signature (2,4) on the whole physical
     side, wall included, no shadow wall there, ladder pair on the wall, exactly for eps mu nu > 0: mu nu > 0 at
     a charged centre, mu nu < 0 at Schwarzschild (the stored sign). Continued across, the shadow wall is at
     l^2 = -2 eps mu nu on the far side, beyond it (1,5): Cl(1,3)|Cl(0,4) -> Cl(2,4)|Cl(1,5). The wrong sign
     gives (1,5) on the wall and a shadow wall inside the physical side.
   - The charged centre is the case (p,q) = (1,3) of sheaf.one-sided-completion IN THAT THEOREM'S OWN ORIENTATION
     (dying eigenvalue positive on the physical side; sheaf.degeneration-sheaf's "physical case Cl(1,3), Cl(0,4)");
     the Schwarzschild centre is the reversed orientation.
   - Fibre at the wall: quotient Cl(0,3) = H + H (central idempotents (1 +- omega)/2), not simple; at Schwarzschild
     Cl(1,2), simple.
   Kill conditions: W1 did NOT fire (see below); KA2, KA3 did NOT fire.

### W1 (the run's kill condition), stated exactly
The counting function is s = l^2 = |G(dt_S, dt_S)|, the dying entry up to sign. Tameness v2 asks for a named
defining function and frames whose Gram entries are smooth in it. The named module of frames is the one generated
by (l dr, dt_S, mu_1, mu_2) over functions smooth in s; the Gram there is polynomial in s. In the l-smooth
structure d(l^2) = 0 at the boundary, exactly as dr = 0 in the stored u-smooth structure at the Schwarzschild
centre, whose tameness the store reads the same way (Gram polynomial in r, coefficients smooth in sqrt r). So the
completion needs no counting function outside the scope of the definition AS IT IS ALREADY READ at the neutral
centre. What the definition's scope NOTE says (charged centre "outside", counted in r) stays true as written; it
would be rewritten if decision 2 below is taken. A referee who reads "defining function" strictly (ds != 0 in the
module's own smooth structure) must reject the stored Schwarzschild verdict on the same ground; the two stand or
fall together. Caveat recorded in the entity: the ring (smooth in l) is part of the principle; with coefficients
smooth in l^2 the bounded forms at a charged centre with M != 0 have no Gram smooth in l^2.

### What was NOT done
- (K) is not derived from the transport completion or any stored premise. It is a proposal that reproduces the
  stored choice where the store makes one.
- Nothing on time-dependent charged fields (charged Vaidya), on the Kerr ring, or on dyonic rotating fields.
- The weighted limit is in the static rotation gauge only; in the stored null gauge the frame is boosted by a
  rapidity diverging at the centre. No tractor-level limit (the stored neutral theorem has one) was computed:
  with a trace-free source the Schouten map is calR(a)/2 ~ s^-2, the same order as Omega^2, so the tractor
  couplings need their own analysis. Next step if wanted.
- No transport-level (holonomy) convergence statement.

## Sibling and bridge
- attack-WB.md read twice (start and after filing): WB works on lens-space rung counts; its item 3 (attack on WA)
  was still empty at both readings, so no attack was available to answer. Nothing WB filed overlaps.
- RUN.md's bridge lead (charged centre against the Cauchy-horizon results), tested by lookup only: for q < M^2
  (Lambda = 0) the collar of the centre on which the Killing field is timelike is 0 < r < r_-, entirely beyond
  the inner horizon r_- = M - sqrt(M^2 - q). The stored results
  synthesis.charged-vaidya-cauchy-horizon-tractor-threshold and
  synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon say that
  generic perturbations and quantum stress diverge at that horizon. So for a charged hole the wall admitted here
  lies behind a surface the store already regards as generically singular; only for q > M^2 (no horizon) or
  exactly static fields is the collar reached. ARGUED, not computed; it bears on decision 3.

## Unexpected links
1. The T04 general theorems (degeneration sheaf, one-sided completion, located conservation of degeneracy) are
   stated in the orientation of the CHARGED centre, not of the Schwarzschild centre for which the series applies
   them through the separate one-sided theorem. The charged centre is their literal "physical case".
2. The sign of the coupling that completes a static centre is the sign of the Killing norm there. (proved)
3. Rain-boundedness and Killing-boundedness coincide on u-smooth forms at the Schwarzschild centre. (proved)
4. The Maxwell relations give a point, not a variety, and the residue leaves the Kasner circle and the scalar
   disk (0 <= B_w^2 <= 1, stored for stiff matter) on the other side: B_w^2 = -1/4. (proved)
5. A Maxwell field sets a residue only at a timelike wall with the field along the normal; this is the
   residue-level form of the stored bounce result. (proved)
6. The quotient fibre at a charged centre is H + H: two ideals. Whether the two halves mean anything (they are
   exchanged by the grade involution) is not examined. (observation)
7. The charged centre's dying line is trivial (dt_S is global), so its wall class has no torsion part and one
   rung suffices, consistent with WB's cluster. (observation)

## Proposed text for the open-problem record (op.charged-centre)
known (append): "(9 December 2026.) The parameter q is 4 pi times the squared strength of a radial Maxwell
field whose stress is the only source, and in the static gauge the rotation-gauge field on the Killing-adapted
frame, normalised by the radial proper distance, has the limit -p_i n^{-1} gamma_i with p = (-1/2, 1/2, 1/2)
for every M, q, Lambda; among power-law fields with a spacelike normal and a normal-aligned Maxwell stress
these exponents are the only solution (sum p = 1/2, sum p^2 = 3/4, 8 pi rho s^2 = 1/4), and the residue squares
to -1/4 (synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress).
Killing-boundedness (coefficients smooth in the inverse length l of the Killing field, bounded components in
the Killing-adapted coframe) selects the stored rain-bounded module at the Schwarzschild centre and the
first-order module at a charged centre, with Gram diag(-eps, eps l^2, -1, -1); the completion has signature
(2,4) on the physical side exactly for eps mu nu > 0, with the shadow wall on the far side and (1,5) beyond
(synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion)."
attack (replace both items by): "Decide whether Killing-boundedness is adopted as the selection principle at
static centres and the counting function named as the dying entry (decisions of the two results). If so the
success clause is met. Left: a derivation of the principle from the completion; the tractor-level limit with
the trace-free source; time-dependent charged fields; whether the wall is reachable given the stored
Cauchy-horizon results."
statement: delete the sentence "The charge is a parameter of the field; no electromagnetic field is treated."
from `known`. status: stays open until Leon decides admission; then settled.

## What the maintainer would change, exactly
1. store/open_problems.yaml, op.charged-centre: the record text above; add the two new ids to `entities`.
2. sheaf.tameness (object, version 2 -> 3) scope note, ONLY IF decision 2 is taken: replace "Outside it: the
   charged centre counted in r ..." by "Counted in l^2 = |G(dt_S, dt_S)|, the dying entry, on the Killing-bounded
   module, the charged centre is boundary-tame and tame on the double, of type (0,3)|(0,4) (Theorem
   synthesis.killing-bounded-module-...); counted in r its unweighted Killing-time entry is of order two"; and in
   "Within the definition, counted in the background radius r" add "equivalently in l^2".
3. synthesis.order-of-the-central-wall-... (version 1): no change needed; optional pointer in its extraction note
   that the Maxwell field and the weighted limit of Omega are now stored, and that q = 4 pi (e^2 + g^2).
4. Optional cross-references from sheaf.uniqueness-weighted-module and sheaf.one-sided-completion-singularity to
   the new module result (orientation remark).

## Decisions for Leon
1. Adopt Killing-boundedness as the selection principle at static centres? Recommendation: yes as a stored
   definition with the scope "static fields"; it agrees with rain-boundedness where that is used.
2. Name the counting function at a static centre as the dying entry l^2 and rewrite the scope note of
   sheaf.tameness? Recommendation: yes; the neutral verdicts do not change.
3. Admit the charged centre as a wall of the series, type (0,3)|(0,4), completed with mu nu > 0? Recommendation:
   admit it as a wall of the definition, and say in the record that for q < M^2 it lies beyond the inner horizon,
   where the stored Cauchy-horizon results apply.
4. Literature cited from memory in the two extraction notes (Reissner 1916, Nordstrom 1918, Kasner 1921,
   Belinskii-Khalatnikov on the electromagnetic field near a Kasner epoch): prior art only, nothing rests on it;
   look up or leave.
5. No imported entity was created. No postulate, no assumes edge.
