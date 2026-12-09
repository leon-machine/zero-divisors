# Referee RK (gate lock 0): gauge fields

Blind: findings/ and work/ not read. Read: REFEREE.md, colony/BRIEF.md (referee), RUN.md ("Imports", "How results are
filed", "Language rules", "Standards"), store/conventions.md ("Where the unit stands", "Chiral loops"), both entities
in full (entity.md, proof-main.tex, check.py), the pinned premises' versions and statuses, the formal clause (2) of
synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces@3, the arXiv abstract of hep-th/9612091.

Scratch (all mine): verify/RK/recompute_selfenergy.py, verify/RK/recompute_chiral.py, perturbed copies
verify/RK/{se_p1,se_p2,ch_p1,ch_p2}/check.py.

Gates run (flock /tmp/gate-0.lock): `tp.checkone` on both: 5/5 and 6/6 pass. `tp.lint` on both: 0 errors, 0 warnings.
Every pin is at the stored version (field-level BRST @3, Yang-Mills tree @1, ghost quanta @2, gauge change @1,
imported integrals @3, 't Hooft-Feynman BRST @1, anomaly-freedom slot content @3, triangle anomaly @4).

---

## 1. synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms (v1)

**Verdict: SOUND WITH FIXES** (wording only; every number and identity confirmed by an independent route).

### Independent recomputation (point 1)
Route different from the entity's at every step: Euclidean SU(2) action `1/4 F^aF^a + 1/2 (d.A)^2 + cbar(-d.D)c`; I
derived the second-variation operator by hand,
`K_{nu mu} = -D^2 delta + D_nu D_mu - d_nu d_mu + 2 ad(F_{mu nu})`, `M = -d.D`, expanded
`1/2 Tr ln K - Tr ln M - Tr ln Dslash` with plane-wave backgrounds (powers of i bookkept separately), averaged on a
different 5-design (the 24 Hurwitz units, its moments to degree 5 checked against the exact S^3 moments), Dirac traces
by the recursive gamma-trace formula with a complex doublet X_a = -i sigma_a/2 (no Clifford-product code), and the ghost
functions by Feynman rules from the ghost action. Exact Fractions throughout. Results (per unit C, per unit T):

| quantity | entity | RK |
|---|---|---|
| gauge loop + quartic (Q u.w, (k.u)(k.w)) | -19/12, +11/6 | -19/12, +11/6 |
| ghost loop | -1/12, -1/6 | -1/12, -1/6 |
| sum | -5/3 (transverse) | -5/3, +5/3 |
| Dirac loop | +4/3, -4/3 | +4/3, -4/3 |
| V3 parts: triangle, quartic-cubic, ghost | 13/8, -9/4, -1/24 | 13/8, -9/4, -1/24 |
| V3 gauge total (second configuration too) | -2/3 | -2/3, -2/3 |
| Dirac triangle | +4/3 T | +4/3 T |
| Gh2 | -1/2 | -1/2 |
| GhV (three ghost vertices, with cubic vertex) | 1/8 + 3/8 | 1/8 + 3/8 |
| V3 - G2 = GhV - Gh2 | 1 | 1, 1 |
| b | -11/3 C + 4/3 T | -11/3 C + 4/3 T |

These are also the textbook Feynman-gauge values with the opposite overall sign (the entity tabulates the loop
relative to the tree, minus the counterterm): Z3 = 5/3 C - 4/3 T, Z1 = 2/3 C - 4/3 T, Z~3 = 1/2 C, Z~1 = -1/2 C (cited
from memory).

Bookkeeping errors named in the note, rechecked:
- Overall 1/2 on the quartic-cubic term: the third-order part of 1/2 Tr ln K is -1/2 Tr(G K1 G K2) + 1/6 Tr((G K1)^3)
  (proof line "The rules", correct). My own expansion gives -9/4 with the 1/2 and the check perturbed without it
  (se_p1) reads -9/2 and fails, as the note records.
- Cyclic order in the Dirac triangle: my own ordering, derived from the operator product
  [S(l) D1_{s2}][S(l2) D1_{s1}][S(l1) D1_{s0}], gives +4/3 T, as filed. Reversing the order of l1, l2 in the check
  (se_p2) gives 0 at index 1/2 (not the -1/3 the note records for its wrong order; immaterial, the note's wrong order
  may have been a different permutation) and the check fails.

### Perturbations of the check (copies in verify/RK/)
- se_p1: quartic-cubic coefficient -1/2 -> -1: FAIL (quartic-cubic -9/2, sum -35/12).
- se_p2: Dirac triangle line momenta l1 <-> l2: FAIL (Dirac triangle 0).
Both caught by check_three_point_logarithms_and_the_slavnov_taylor_relation.

### Point 2: is "proved" justified for (iv)?
Yes. (a) Kinematics: the trilinear forms linear in the momenta are (u_i.u_j)(k_n.u_m); modulo k1 + k2 + k3 = 0 that
is a 6-dimensional space, and its totally antisymmetric part (forced by the colour factor f_abc and Bose symmetry) is
one-dimensional, spanned by V; I confirmed this by hand and a second configuration gives the same multiple -2/3.
Parity-odd forms eps(u1, u2, u3, k) are not mentioned in the proof ("invariant under the rotations" allows them) but
they are excluded: total antisymmetry needs a symmetric combination of the k_n, which is zero by conservation (and the
integrands carry no pseudoscalar). (b) Colour: every factor is a universal rational multiple of C f_abc (the cubic
trace identity, proved in the text and checked on all twelve stored generators; Jacobi for the quartic terms), so the
su(2) evaluation per unit C is the general one. (c) The d_abc part of tr(X_aX_bX_c) cancels between the two
orientations of the Dirac triangle (Furry); argued in one sentence, not testable on su(2) where d = 0. Suggested
addition to the proof of (iv), verbatim: "A parity-odd form eps(u_1, u_2, u_3, sum c_n k_n) is totally antisymmetric
only for c_1 = c_2 = c_3, where it vanishes by k_1 + k_2 + k_3 = 0; the integrands contain no pseudoscalar in any
case." Optional, clause label: "(proved; the symmetric colour part of the Dirac triangle by the orientation argument)".

### Point 3: hypotheses and scope at every level
- Formal: (R) and (Sh) named and defined; scope (vector current, one mass; unbroken directions; no scalars) stated.
- One-liner: both hypotheses named. Scope missing. Fix: after "the logarithms are" insert "(massless gauge fields,
  Dirac fields coupled through a vector current)".
- Technical: (R) named ("for the expressions that the covariant rules define", "The loop rules themselves stay
  premised"), (Sh) described. Scope missing. Fix: replace "and a Dirac field adds $+4/3$ per unit index" with "and a
  Dirac field coupled through a vector current adds $+4/3$ per unit index; the identities are those of the unbroken
  directions".
- Lay: (R) named ("The rules for computing with loops are assumed, not derived"). (Sh) is not: "the ghost loop
  repairs it exactly" holds only for a shift-invariant integration. Fix: append to that sentence ", provided the loop
  integrals are defined in a way that respects shifts of the loop momentum, as dimensional continuation does".
- Title carries no hypothesis; the run rule (title or one-liner) is met by the one-liner.

### Point 4: the running coefficient
Presented as agreement, not as new: formal (v) "These are the weights ... that Theorem ... (2) obtains in the
background Feynman gauge", technical "the stored background-gauge value", lay "agrees with the value the series had
obtained by a different method", note "No novelty is claimed". The labelling "(computed, its reading argued)" is right.
Fix (units): formal (v) says "$\tfrac43$ per Dirac field"; the stored clause (2) says "per unit index" and here the
Dirac term is $\tfrac43 T$. Replace "and $\tfrac43$ per Dirac field that Theorem" with "and $\tfrac43$ per unit index
for a Dirac field that Theorem".

### Other findings
- Past cone (own traversal and the lab cone tool): 19 entities, no postulate; (KF) is kept out as the note says. Six
  imported Facts, all named.
- The formal "Reading" (2) asserts what four other stored results need (background-gauge invariance, ghost count) and
  the proof says "This is the standard argument and is not reproved here". Fix: head it "\emph{Reading (argued): which
  stored results need which identity.}" so the label matches the text.
- The scope sentence "with masses that do not commute with the generators the Dirac loop is not transverse" is
  asserted without proof here; it is quantified by clause (iv) of the chiral entity below (defect
  -8a^2m^2(k.w)/(DD')). Suggest citing it by mention there.
- Units: no unit question arises (Dirac loop by real scalar parts; the line's unit enters only as the coefficient
  squared/cubed, consistent with the "numbers of amplitudes" rule).
- House style clean (no em dashes, banned words). A `__pycache__/` folder sits in the entity folder (created by
  checks): it must not be committed.

---

## 2. synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields (v1)

**Verdict: SOUND WITH FIXES** (one cone fix, two wording fixes; all mathematics confirmed).

### Independent recomputation
- recompute_chiral.py: 4x4 Dirac matrices (Weyl representation, gamma5 = i g0g1g2g3, exact Gaussian rationals; e <->
  gamma5, <.>_0 <-> tr/4), no GA.py. Confirmed exactly: the off-shell divergence identity (i) at two instances; the loop
  numerator (iv), tr[u(v+a g5)(l+m)w(v+a g5)(l'+m)] = (v^2+a^2) N_V - 8a^2m^2 u.w - 2va tr(g5 u l w l'); and its
  contraction 4(v^2+a^2)(D w.l' - D' w.l) - 8a^2m^2 k.w (defects 640 and -25600 at the two instances). The lambda term
  vanishes identically at u = k (k ^ l ^ w ^ (l - k) = 0), which is why it is absent from the contraction.
- By hand: (i) from p(V + Ae) = (V - Ae)p and p(p + m) = m(p + m) + Q(p) - m^2; (ii) the matrix forms
  [M,V]_{ji} = (m_j - m_i)V_{ji}, {M,A}_{ji} = (m_j + m_i)A_{ji}, and the T^{R,L} forms; the necessity construction
  (Q(k) = c^2/m^2 - x^2 + y^2 = mu^2 with (I5 g2)^2 = +1, p.k = c, Q(p') = m'^2; the grade-1/grade-3 and
  grade-0/grade-4 separation in Cl(2,3) = Cl(1,3) (x) span{1, I5}; span{1, I5} is a field, so alpha = beta = 0).
- Counts of (iii) by representation theory, independently coded: the particle half is
  nu^c(1,1)_0, u^c(3b,1)_{-2/3}, Q(3,2)_{1/6}, L(1,2)_{-1/2}, e^c(1,1)_1, d^c(3b,1)_{1/3}, 16 components; colour-invariant
  Dirac pairings Q-u^c, L-nu^c (form hypercharge +1/2), Q-d^c, L-e^c (-1/2), each a weak doublet: dimension 8. The
  annihilator of a nonzero doublet vector in su(2)+u(1) is a line, so 9 = 8 + 1 when one line (T3 + Y in the
  occupation basis) annihilates all components, 8 otherwise; 12 - 9 = 3 massive. Only invariant symmetric form:
  (nu^c)^2. All agree with the entity and its check.

### Perturbations of the check (copies in verify/RK/)
- ch_p1: pseudoscalar Goldstone coupling with the difference of the masses, P = (m' - m)A/mu: FAIL
  (check_goldstone_couplings_remove_the_residual_and_massless_fields_must_be_vector_like).
- ch_p2: pair-mode hypercharge -1/3 -> +1/3: FAIL (stored-half weights wrong; the alignment check raises).

### Point 5 items
- Divergence identity: correct (above). Standard (vector part ~ m - m', axial ~ m + m').
- Necessity at points over span{1, I5}: valid. The polynomial identity modulo the ideal of the free equations, with
  central commuting coefficients, survives evaluation at extended-scalar points; the divergence term vanishes at
  K_tot = 0; Pi(1), Pi(e) are independent there for every (m, m', mu) != (0, 0, 0). Real points genuinely fail for
  mu = 0, m = m' > 0 (k null and orthogonal to timelike p forces k = 0, where Pi(e) = 0), which is why the complex points
  are needed.
- Counts 8 and 9: confirmed (above).
- -8a^2m^2(k.w)/(DD') defect: confirmed (above); "transverse exactly when am = 0" and "belongs to the Goldstone sector"
  are labelled argued, correctly.
- Prior art: Duetsch-Scharf (hep-th/9612091; abstract checked: the paper fixes the scalar, ghost and lepton couplings
  and "the chiral character of the fermions") and Aste-Duetsch-Scharf named; "No novelty is claimed"; technical "These
  are standard results"; lay "textbook physics"; one-liner "Standard, in the series' variables". Not presented as new.

### Fixes
1. **Past cone (KF).** The cone has 10 postulates. The pin
   synthesis.triangle-anomaly-...-cancels-per-generation@4 brings in
   synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (through one-loop-qed), although no step of
   the proof uses that theorem: the formal statement defines e, I5 and P_{R,L} itself and the proof proves their
   properties, and the triangle is mentioned only in the note. This contradicts the formal "Not claimed ... the premise
   (KF) still asserts these" and differs from the self-energy entity, which keeps (KF) out on purpose. Fix: move the
   triangle result from `derivations[].uses` to a mention (or to `lineage.motivated_by`), and remove
   `premise(TRIANGLE_ID)` from check_stored_half_has_one_invariant_mass_form_and_eight_dirac_forms_in_doublets (that
   function does not use it) and from check_chiral_dirac_loop_numerator_and_its_contraction_with_the_external_momentum.
   The remaining postulates (the bit, superposition over the integers, minimal non-commutativity, continuum completion,
   slot-module hypothesis, rung unit, indifference premises) come through the slot-content and 't Hooft-Feynman pins and
   serve only to identify the module of (iii) as the stored generation; (iii) defines the module explicitly, so its
   counts do not depend on them. Add to the note, verbatim: "Clauses (i), (ii) and (iv) use no postulate; clause
   (iii) is a statement about the module it defines, and the stored premises enter only through the identification of
   that module with the series' generation."
2. **Real points in (ii).** The parenthetical "(real points exist only when $(m_{j}^{2} - m_{i}^{2} - \mu^{2})^{2} \ge
   4m_{i}^{2}\mu^{2}$; a massless gauge field with an axial coupling to one massive field has none)" is inconsistent as
   written: for mu = 0, m_i = m_j > 0 the inequality holds (0 >= 0). Replace with: "(real points with $k \ne 0$ exist
   only when $(m_{j}^{2} - m_{i}^{2} - \mu^{2})^{2} \ge 4m_{i}^{2}\mu^{2}$; for a massless gauge field and
   $m_{i} = m_{j} > 0$ the only real point is $k = 0$, where $\Pi_{ji}(e) = 0$)".
3. **Lay wording.** "all members of a matter family must then have the same mass" reads as "generation". Replace
   "matter family" with "multiplet (a set of particles the force turns into one another)".

### Units
Consistent with store/conventions.md. The unit is the central -I5 of the odd extension, a coefficient collected in
front, so it commutes with the mass term and does not reverse it; the chirality is left multiplication by
e = -I4 I5, which is the stored "I4 inside the product, unit outside" for gamma5 = i I4. No left-I4 on a massive line.

---

## Duplication and contradiction between the two
None. They are complementary: the self-energy entity treats unbroken directions with vector-coupled Dirac loops and
says loops with masses not commuting with the generators are not transverse; the chiral entity's (iv) gives that
defect, -8a^2m^2(k.w)/(DD'), and its (ii) the first-order Goldstone condition that the self-energy entity leaves out.
Both pin the Yang-Mills tree theorem @1 for the vector-like case. Suggest that each cite the other by mention in its
scope sentence.

## Pins that another part of the run may raise
None of the RH list (r-on-the-eternal-hole, hadamard-scaling-limit-premise, bulk-hadamard-states-restrict,
imported-dimock) is in either cone.
