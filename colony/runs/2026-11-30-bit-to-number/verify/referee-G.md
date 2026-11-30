# Referee G: synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels

Verdict: **SOUND WITH FIXES** (the mathematics is correct at every level and was recomputed independently; the fixes are wording, attribution, coverage and ledger).

## What I did

- Read entity.md, proof-main.tex, check.py, coverage.yaml; the two parents named in the brief (window-energy theorem v1; Standard Model currents v1, clause (iv)); the Pati-Salam theorem v7 (to match the algebra used). All eight pins are at the current versions.
- Ran the gate: `flock /tmp/gate-1.lock python -m tp.checkone <id> --store store`: all 5 checks pass.
- Five perturbations of a copy of check.py (`verify/referee-G/perturb.py`):
  - P1, the 1/3 changed to 1/4 in the bracket: caught (line 559).
  - P2, the so(3) family run without the number generator: caught, but only by a structural assert (line 323).
  - P3, the Killing/Dynkin check built with kappa (1/6, 1/3): caught, only by the four Killing (psi, phi) values (line 639). The roots and the Cartan matrix depend only on the weights of so(10)+u(1) on 45+16+16* and not on kappa. So that check alone does not show that the algebra is Lie; the Jacobi identity comes from check 3 and the proof.
  - P5, so(10) replaced by the number-conserving su(5) with one projector: caught (line 774).
  - P4, su(2)_R dropped from Pati-Salam: not caught. This is expected (a smaller family still has no solution). It shows the search is not sensitive to that change; it is not a defect.
- Own recomputation, exact, my own code (no GA.py, no store imports), in `verify/referee-G/`:
  - `g1_equivalence.py`, clauses (i) and (ii) on families that are not the entity's:
    - so(5)+1 on C^5 passes: lambda 3, sigma (1/5, 1/2), dimension 21.
    - sp(4)+1 on C^4 fails: no solution, 32 Jacobi failures at sigma, K = 7/16.
    - sl(2)+sl(3)+1 on C^2 x C^3 passes: two non-abelian ideals with different lambda (4/3, 3), sigma (3/10, 1/5, 1/2), dimension 24.
    - sl(2)+sl(2) on C^4 fails without the number generator and passes with it (dimension 15).
    - sl(3) on C^3 fails without the number generator and passes with it.
    - sl(2) plus a two-dimensional torus on C^2 + C^1, a general invariant tensor (clause (i) outside the hypotheses of (ii)): the solution space is 2-dimensional (the gl(2) Casimir line and the singlet P2 x P2); at random kappa, A != 0 and Jacobi fails.
    - In every passing case: full Jacobi on all basis triples; K = 1/2; central values summing to n; B = (2 + lambda) tr on each ideal and B(s, t*) = t*s; Killing form nondegenerate. Each off-Sugawara perturbation fails Jacobi.
  - `g2_windows.py`, the window side, on integer Jordan-Wigner Fock matrices:
    - The stored lemma recomputed for random non-invariant symmetric C (n = 2, L = 3; n = 3, L = 2).
    - (b) => (d): H = sum Phi(C_i)/(2 + lambda_i) on every vector, for sl(2)+sl(2)+1 (L = 2, 3) and for so(5)+1 (L = 2).
    - (c) => (b), contrapositive: Phi(C_sigma) is not one-body for sp(4)+1 (already at L = 1), for sl(2)+sl(2) without the number generator, and at off-Sugawara kappa.
  - `g3_sixteen.py`, the sixteen in my own model, Cl(5,5) = M_32(Z) on five Jordan-Wigner modes (e = v + w, f = v - w), with grade parts taken by traces:
    - K = 45/16, lambda = 4, and A_so10 = -3 A_N on all 16^4 quadruples (480 nonzero entries).
    - [psi, phi] = <psi phi>_0 + (1/3)<psi phi>_2 equals D_{C_sigma} on all 256 pairs; with 1/2 in place of 1/3, 176 of the 256 pairs differ.
    - The 78-dimensional algebra: ad is a homomorphism on all 3003 basis pairs (the full Jacobi identity, all types). Under kappa (1/6, 1/3) or (1/4, 1/2), 496 pairs fail.
    - Killing form: 6 tr_16 on the bivectors, 32 on 1, B(psi_x, phi_t) = delta; rank 78.
    - 72 distinct roots, all of square 1/12. Charges under the number generator: 0 (40 times), +1 (16), -1 (16). 36 positive roots, 6 simple.
    - Cartan matrix symmetric with off-diagonal entries 0 or -1, node degrees [1,1,1,2,2,3], arms [1,2,2], determinant 3. Every root is an integer combination of the simple roots with coefficients of one sign, and the root set is closed under the simple reflections.
    - All of this agrees with the entity.
  - `g4_chain.py`, clause (v) in my model (slot modes 0, 1; pair modes 2, 3, 4), using the complete family of invariant tensors:
    - so(10): the line (Casimir : 1 x 1 = 16/3).
    - su(5): the singlet only.
    - Pati-Salam (6 unknowns): no solution.
    - su(3)+su(2)_L+su(2)_R (13 unknowns): no solution.
    - The gauge algebra (23 unknowns): the two singlet tensors only.
    - All agree.

## Points for referee G

1. **Equivalence.** Every step was checked by hand:
   - the Jacobi sum for (s, u, t*);
   - the sign -4A in the matrix element at the lowest level;
   - "one-body on one window" => Q = 0 => A = 0.

   Both directions hold and I confirmed them computationally on my own families. The range is right: n >= 2 (and the statement is vacuous for n = 1), any L >= 1, and 2 + lambda_i != 0. "On one window, equivalently on every window" is proved: one window with L = 1 already forces A = 0, which gives the identity on every window. Two hypotheses could be stated more sharply:
   - Invariance of C is used only for the f-V-V* identity. "Not automatic" should read "not automatic given invariance".
   - The equivalences (b) <=> (c) <=> (d) need only a symmetric C.
2. **Forced coefficients.** The Killing-form computation is correct. Invariance gives K = kappa_r 1 and kappa_i (2 + lambda_i) = 2 kappa_r. Confirmed on four of my own families, including two non-abelian ideals with different lambda, and on two failing ones. The number current cannot be omitted (confirmed). This is correctly scoped to traceless ideals plus the number generator.
3. **The sixteen.** Everything was recomputed and agrees (above). The algebra is identified by its computed diagram. The proof says that the passage to the name E6 is the classification and is not used, and the extraction note credits "E6 contains so(10)+u(1)" as classical. So the name is prior art only, as it should be.
4. **Negative clauses.** For f = s + (centraliser torus), every f-invariant symmetric tensor in f x f is a sum of Casimirs of the simple ideals plus a symmetric tensor on the torus ((s_i x s_j)^inv = 0 for i != j, and (s x t)^inv = 0). So the searches are exhaustive for the tensors claimed. All five actions are multiplicity-free, so each centraliser torus is the span of the projectors. "Singled out" is confined to the five algebras in the formal and technical levels, and gl(16) and the sum of the gl of the six multiplets are named as passing. Tensors outside f x f (larger algebras) are not searched, and the entity says so.
5. **GNO relation and generations.** The GNO relation sits under "Reading (argued)". The extraction note states that the paper itself was not read. I checked the Park-Shin quote: it matches section 2 of hep-th/9703096, with the citation Phys. Lett. 160B (1985) 111. Nothing about generations, the mod-24 recurrence or a symmetry of the window is claimed at any level. The note explicitly rejects the "det 3 = third-turn" lead as the same number only. The formal level says "a record of that cancellation ... not a symmetry of the window". One lay-level phrase pulls the other way (Fix 2).
6. **Ledger.** The build gives "essential". I recomputed it with tp.derive.ledger: essential through the parent, the slot-module light-ray theorem and the SM-currents theorem, all essential. The entity's text says something different: (i) and (ii) transport-absent, (iii) to (v) transport-convenient. The text is mathematically right:
   - (i) and (ii) use only the parent's CAR-algebra lemma.
   - (iii) to (v) are computations on Lambda^even C^5, where the essential premises supply only the reading of the sixteen as light-ray channels.

   The build mark is an artefact of the entity-level rule (any essential premise). It cannot be removed by splitting derivations, because the parent itself is marked essential (its own note also says absent/convenient). Fix 4.

## Fixes (exact)

1. Formal (i): "The only Jacobi identities that are not automatic" -> "Given the invariance of $C$, the only Jacobi identities that are not automatic". Add after the list: "(b), (c), (d) are equivalent for every symmetric $C$; invariance is used only for (a)."
2. Lay:
   - "obeys the rule (the Jacobi identity) that makes it a symmetry algebra in the mathematical sense" -> "obeys the rule (the Jacobi identity) that makes it a Lie algebra".
   - "For the sixteen channels the algebra is the exceptional one called E6." -> "For the sixteen channels its computed root diagram is that of the exceptional algebra called E6."
3. Extraction note: "the memoir of D. Olive, arXiv:2009.05849" -> "the memoir of D. Olive by E. Corrigan and P. Goddard, arXiv:2009.05849". (The memoir describes the 1985 Goddard-Nahm-Olive solution via symmetric spaces; the fetched text did not name Sugawara.) The page range 111-116 is not confirmed by what I read (111 is). On "(2) ... which the cited theorem verifies and does not explain": the identity B|f_i = (2 + lambda_i) tr is the additivity of Dynkin indices (ad of the big algebra restricted to f_i = ad f_i + V + V*), standard in the conformal-embedding literature (from memory). Suggest "(2), a direct computation, standard in substance".
4. Ledger sentence: add "The build marks this entity transport-essential through its premises (the parent, synthesis.slot-module-light-ray-arrays-are-weyl-components and the Standard Model currents theorem); these supply only the reading of the sixteen as light-ray channels, and no step of (i) to (v) uses transport." Add to DECISIONS FOR THE MAINTAINER: whether the ledger should be per clause.
5. coverage.yaml, check 3: "The Jacobi identity on all 1920 triples of basis elements (complete)" -> "The Jacobi identity on all 1920 triples of two channels and a dual channel (complete for that type; the other types by the proof)". Check 4: add "the roots and diagram do not depend on kappa; the Lie property comes from check 3 and the proof".

House style: no em dashes, no "honest"/"load-bearing", no run or method names in store text (beyond the standard credit metadata), no bare imaginary unit. Clean.

Not verified: the Goddard-Nahm-Olive paper itself (not read; neither did the authors); the Tits-Kantor-Koecher and conformal-embedding citations (from memory in the entity, not checked by me).
