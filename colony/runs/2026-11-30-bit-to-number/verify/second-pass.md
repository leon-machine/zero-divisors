# Second-pass referee: four entities after the fix round

Read: colony/BRIEF.md (referee role, Standards), the four first-pass reports (referee.md of the integral-twists run;
referee-G, referee-R, referee-C), the four entities (entity.md, proof-main.tex, check.py, coverage.yaml). Not read:
findings/, work/, any RUN.md. Gate, one at a time under /tmp/gate-1.lock: all checks pass for all four (7, 5, 6, 5).
Scratch scripts (exact arithmetic unless marked): verify/second-pass/s1_lemma.py, s2_jacobi.py, s3_dyadic.py,
s4_codes.py.

| Entity | Verdict |
|---|---|
| 1 integral twists | ACCEPT WITH SMALL FIXES (one style fix) |
| 2 Sugawara / 78-dimensional algebra | ACCEPT WITH SMALL FIXES (two style fixes, one optional) |
| 3 dyadic atoms | ACCEPT WITH SMALL FIXES (two wording fixes, two note fixes) |
| 4 totally singular codes | ACCEPT |

No contradiction remains between entities once fix E3-4 is applied.

## 1. synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third

(a) First-pass fixes
- F1 applied.
  - Formal (ii) is now stated "For every 0 <= delta < 1", with "(at delta = 0 the mode of weight zero adds ln 2 to ln Phi, which changes neither limit)".
  - Proof (ii) adds "and the prefactors differ by (pi/r)(B_2(1/2) - B_2(delta)), which tends to 0".
  - The case delta = 0 is treated at both ends: the sandwich at the large end, and the constant ln 2 at the small end.
- F2 applied.
  - Formal (i): "the factor of the n-th term of this product (a product in the inverted channel, not over the array's own modes, which are in q = e^{-2 pi/r})".
  - Proof, "The five functions": "no pairing of those modes is meant".
- F3 applied in three places:
  - formal (i): "Those at twists 1/2 and 1/3 are stored (...antiperiodic-array...(i), and clause (ii) of the cited theorem) ... that at twist 1/4 is not stored as an invariance ... and is proved here";
  - the note;
  - the proof: "the second is not stated in the store and is the line just given".
- F4 applied.
  - Formal (iv): "The value is classical and is not new: it is Weber's class invariant ... g_6^12 = (1 + sqrt2)^2 ... k_6".
  - The technical level has the matching sentence.
  - Lay: "identifies it with a known classical number and proves that from identities the series already stores".
  - The one-liner adds "(a classical singular value, proved here from the stored identities)".
- F5 applied. Lay: "Why only these pass is not explained; the two lists simply agree."
- F6 applied. Technical: "at the Hawking temperature, each at its own self-dual ratio".
- Added caution applied. Reading (a): "the classification is the agreement of two lists of three elements under a definition of integrality chosen after the lists were known, which is thin evidence for any reading".

(b) Read again at every level. No claim is stronger than the proof.
- (iii) says which direction is stored and which has a mechanism. The technical level's "forward direction is the stored exhaustion" is consistent with this.
- Hypothesis (B) is conditional everywhere.
- Reading (b) states the Pell coincidence and says that no map is claimed.

(c) The corrected lemma, by my own route (s1_lemma.py).
- Exact: -12 B_2(delta) = 1 - 12(delta - 1/2)^2. The five values 1, 2/3, 1/4, -1/3, -2 are correct.
- By hand: the prefactor difference is (pi/r)(B_2(1/2) - B_2(delta)) -> 0, and the sign is right. At delta = 0, W = {k} u {k+1}, which is exactly the two outer sums of the sandwich. At delta = 0, c would be -2 < 0, so there is no duality. The argument is complete.
- Numerical exploration (mpmath, not part of any claim):
  - r ln Phi_0(r) - (-pi/6) equals r ln 2 at r = 0.05 and r = 0.02, as the proof says.
  - ln Phi_delta(r)/r - pi/12 is about 1e-29 at r = 20, for delta = 0, 1/6 and 1/3.
  - Phi_0 - f_1^2 is about 1e-41 at r = 0.8.

(e) Style. No em dashes and no banned words. The note still carries a method phrase, the same kind referee R removed from entity 3.

Fix E1-1 (entity.md, extraction note, first sentence; the old text runs over one line break):
- old: `Filed against op.residue-killing-weights after a survey of the graph for links between number theory, the algebra and the count.`
- new: `Filed against op.residue-killing-weights.`

## 2. synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels

(a) First-pass fixes
- Fix 1 applied. Formal (i): "Conditions (b), (c), (d) are equivalent for every symmetric C; the invariance of C is used only for (a). Given the invariance of C, the only Jacobi identities ...".
- Fix 2 applied, both halves. Lay: "the rule (the Jacobi identity) that makes it a Lie algebra" and "its computed root diagram is that of the exceptional algebra called E6".
- Fix 3 partly applied.
  - "the memoir of D. Olive by E. Corrigan and P. Goddard" is in.
  - "(a direct computation here, standard in substance: see PRIOR ART)" is in, with the Dynkin-index sentence.
  - The page range "111-116" is kept, labelled "bibliographic data read on an index page". The first pass could confirm only 111 (optional fix E2-3).
- Fix 4 applied. The note gives the build's mark, its three essential premises, and "no step of (i) to (v) uses transport". The per-clause ledger is listed under DECISIONS.
- Fix 5 applied.
  - coverage check 3: "(complete for that type only)".
  - coverage check 4: "The roots and the diagram do not depend on the coefficients of the bracket: the Lie property is carried by the check of the bracket ... and by the proof".

(b) Read again.
- The 78-dimensional algebra is never read as a symmetry. Formal ends "It is not a symmetry of the window". Lay: "a way of recording a cancellation, not a symmetry of the channels, a new force or a unification".
- Generations are disclaimed in the note.
- The two new lay rewordings are sound.
- The E6 name stays "computed root diagram", with the classification not used.

(c) The new Jacobi check, rerun (s2_jacobi.py, on a copy of check.py with my own perturbations):

| Bracket coefficients | Triples | Triples with a nonzero term | Failing triples |
|---|---|---|---|
| (1/6, 1/2) | 76076 = C(78,3) | 47256 | 0 |
| (1/3, 1), the same up to scale | 76076 | 47256 | 0 |
| (1/5, 1/2) | 76076 | 47256 | 480 |
| (1/6, 1/2 + 1/64) | 76076 | 47256 | 480 |
| (1/4, 1/2) | 76076 | 47256 | 480 |

- Doubling one structure constant also makes the check fail: 92 failing triples for one in a current-current bracket, 114 for current-channel and 126 for channel-dual.
- Each bracket is expanded on the basis with an assertion that it closes, so the count is a genuine Jacobi test on structure constants.
- This agrees with the first pass's independent ad-homomorphism test on all 3003 pairs.

(e) Style. The note keeps two method phrases.

Fix E2-1 (entity.md, note, first sentence; runs over one line break):
- old: `Filed after a survey of the graph for links between number theory and the algebra, on the lead that the stored`
- new: `Filed on the observation that the stored`

Fix E2-2 (entity.md, note, NOT CLAIMED):
- old: `and leads from`
- new: `and readings linking`

Fix E2-3 (optional; entity.md, note):
- old: `Phys. Lett. B 160 (1985) 111-116`
- new: `Phys. Lett. B 160 (1985) 111`

## 3. synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there

(a) First-pass fixes
- Fix 1 applied at every level.
  - (M) now takes "weights t_a >= 0 in Z[1/2]".
  - Formal (iii) ends "for dyadic r the three conditions are |r| <= 1/4, 8r^2 < 1 and |r| <= 1/2". The technical level, the one-liner and note (3) say the same.
  - A sentence on rational weights is added. Its wording is imprecise (fix E3-1).
- Fix 2 applied: "24 finest (rank-one) yes-or-no questions".
- Fix 3 applied: "That does not make these states classical" and "then, by a postulate, the continuum".
- Fix 4 applied: "if it stays within the algebra of two modes, where that hypothesis is stated". It is also promoted to the new proved clause in (iv).
- Fix 5 applied: the note opens "starting from the observation that". It still has a session reference (fix E3-3).
- Fix 6 applied: Okay-Chung-Ipek rephrased, Zurel-Okay-Raussendorf credited, Lubotzky-Phillips-Sarnak with its reference.

(c) The new proved claim, verified completely (s3_dyadic.py, using the first pass's independent Clifford product and no entity code).
- The four rays (v,w), (v,-w), (w,v), (w,-v) with v = (1,0,-1,1) and w = (1,0,0,0) each have r.r = 4. Each atom is idempotent, self-adjoint, has dyadic blade coefficients, and has a 3-mode matrix of rank 1 and trace 1.
- Their sum lies in Cl(2,2): its blade support uses modes 1 and 2 only. So for EVERY linear L on Cl(3,3) that restricts to omega_{1/2}, the four values sum to omega_{1/2}(sum) = -1/4. This depends on the two-mode functional alone.
- The proof's block argument says the same: m_3(x) = diag(m(x), m(x)), the cross terms cancel in pairs, and the sum is (1/2)(v^T rho v + w^T rho w) = (1/2)(-1/2 + 0). I checked it by hand, including s_{I u {3}} = s'_I v_3.
- On 20 random extensions the sum is -1/4 with a negative minimum. For <(1+K+C)x>_0 each value is -1/16. omega_{1/2}(Pi_v) = -1/6 and omega_{1/2}(Pi_w) = 0.
- Perturbations: changing the fourth ray, or duplicating (w,v) in place of (w,-v), puts the sum outside Cl(2,2).
- Thresholds:
  - On r = j/64 with |j| <= 48, (W) holds exactly when |r| <= 1/2.
  - The counts for M, S, W are 33, 45 and 65, as the proof states, and each set lies inside the next. omega_{5/16} and omega_{1/2} separate them.
  - rho_{+-1/4} are half-sums of two dyadic atoms each.
  - rho_{1/12} = (2/3) rho_{1/4} + (1/3) rho_{-1/4}, which puts weights 1/3, 1/3, 1/6, 1/6 on four atoms, and omega_{1/12}(C) = 2/3.
- Extra: on two modes omega_{1/2} is the ONLY weight with value 4. Value 4 forces weight 0 on the atoms below the four (1 - s_ij A_i B_j)/2, and with the trace this gives 17 equations of rank 10 in 10 unknowns. The entity does not state this uniqueness, and its lay sentence needs it (fix E3-2).

(b) Read again.
- Lay "the rule that allowed the value 4 no longer allows it" reads as "no three-mode weight non-negative on the dyadic atoms reaches 4". That needs both the uniqueness above and linearity of dyadic weights on three modes, and neither is proved. Weakened in fix E3-2.
- The Reading's last sentence is correctly labelled argued.
- Formal's "weights 2/3, 1/3 give omega_{1/12}" does not say what the weights are on: they are on the mixtures rho_{+-1/4}, not on atoms.

Fixes:
- E3-1 (entity.md, formal, the parenthesis after (W)):
  - old: `weights $\tfrac23$, $\tfrac13$ give $\omega_{1/12}$ below`
  - new: `weights $\tfrac13$, $\tfrac13$, $\tfrac16$, $\tfrac16$ on the four sector atoms of value $\pm 2$ give $\omega_{1/12}$ below`
- E3-2 (entity.md, lay):
  - old: `and the rule that allowed the value $4$ no longer allows it.`
  - new: `and the weight that reached the value $4$ cannot be extended to the larger system without giving some sharp question a negative probability.`
- E3-3 (entity.md, note, OVERLAP; runs over one line break):
  - old: `a result filed in the same session on codes may state`
  - new: `synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring states`
- E3-4 (entity.md, note; a cross-entity inaccuracy). Entity 1 treats rotors with integer trace (orders 1, 2, 3, 4, 6). Those of order 3 and 6 do not have rational components.
  - old: `The rotors of finite order with rational components are in the result on integral twists filed the same day and are not treated here.`
  - new: `The window rotors of finite order with integer R + rev(R) (orders 1, 2, 3, 4, 6) are in synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third and are not treated here.`
- E3-5 (optional; entity.md, note, WHAT IS ADDED (4)):
  - old: `and not about the ring.`
  - new: `and not about the ring; and no linear extension of the weight of value 4 to three modes is non-negative on the dyadic atoms there.`

## 4. synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring

(a) First-pass fixes
- Fix 1 applied. Proof (vii): "d = 1, which gives delta = 2m + 2 - n; this is even because n is, so delta = 0".
- Fix 2 applied. Formal (v): "Cl_R(p,q) is Mat_{2^m}(Cl_R(0,d)), or two copies ..., with m and d fixed by n and p - q mod 8 ... The size 2^m and the ring Cl_R(0,d) are invariants of the algebra only where Cl_R(0,d) has no idempotent other than 0 and 1".
- Fix 3 applied in technical ("over every finite field of odd characteristic Cl(0,2) splits (Z/3: twelve idempotents ...)"), in formal (iv), and in the proof.
- Fix 4 applied: "cannot be cut further using ordinary fractions (in some other number systems they can)".
- Fix 5 applied. The one-liner opens "(Classical structure theory, restated.)", and the note credits Knus and Hahn (from memory).

(c) New statement, checked.
- The proof is correct: in a field with s odd, {a^2} and {-1 - b^2} each have (s + 1)/2 elements, so they meet. If a^2 + b^2 = -1, then w = a e1 + b e2 has w^2 = 1.
- The M_2 step is also correct: u = b e1 - a e2 has u^2 = 1 and wu = e12 = -uw, and the four pieces have dimension 1.
- Brute force (s4_codes.py, quaternion product checked for associativity):
  - Cl(0,2) has 12, 30, 56 and 132 nontrivial idempotents over Z/3, Z/5, Z/7 and Z/11. That is p(p+1) in each case, the count for M_2(F_p).
  - Cl(0,1) has 0, 2, 0 and 0.
  - 2 + 2e1 + 2e2 is idempotent mod 3.

(b) and (e). Nothing overstated. Style is clean. "Leon's survey" credits the direction, not a method.

## Cross-consistency (d)
- Entities 3 and 4 on Z[1/2], two modes.
  - Cl(2,2) has p - q = 0, m = 2 and d = 0, so entity 4 gives Mat_4(Z[1/2]), as in entity 3's Preliminary.
  - Computed: Cl(2,2) has exactly 6 maximal totally singular codes, with 4 idempotents each. These 24 idempotents are self-adjoint, rank-one and dyadic, and as a set they are exactly entity 3's 24 dyadic atoms.
  - The two entities agree. Neither states this identity; it is offered to the maintainer as a possible link, not as a fix.
  - Coefficients +-1/4 = 2^-m agree.
  - The infinitely many dyadic atoms on three modes do not conflict with entity 4: most of them are not code idempotents.
- Entities 1 and 3: the only overlap is entity 3's note describing entity 1. It was inaccurate (fix E3-4).
  - Over Z[1/2] a plane rotor is still only +-1 or +-J: x^2 + y^2 = 4^k forces x and y even. This agrees with entity 1's Reading (a).
- Entities 1 and 2: the "1/3" of entity 2 is a bracket coefficient. The stored "third-turn of one generation's sea" is the anomaly phase e^{2 pi J n/24} of the parity-recurrence result, not entity 1's twist one third. Entity 2 dismisses the number-3 link and entity 1 does not mention it. Neither presents the other's content.
