# Attack EA (constructive): op.einstein-from-the-field-theory, route "closure of the constraints"

Run 2026-11-30-three-biggest. Attacker EA. Model: Claude Fable 5.2. Labels: proved / computed / argued /
conjectured. Literature not read in this run is flagged "from memory". Scratch: work/EA/.
Status of this file: PRE-REGISTRATION (written before any computation). Results are appended below it.

## Orientation (direct lookups, no computation)

Read in full or in the relevant clauses: the open-problem record; Premise (TT); the first-order result (two free
directions, four constraints); the lattice model of the first-order field (clauses (1), (2): the four
constraints commute, a step preserves them, h' = 2p with p = pi - (1/2) id tr pi, pi' = -G[h]); R1 (null-plane
data, symplectic current omega, the constant 1/16 pi G of the current, hypotheses (L), (D), (V), (N)); R2
(conditions (Q), (C)); the second-order stress result (t = G2/8 pi G, clause (viii) under (M1), (M2)); the
Weyl-flat result (clause (v): response of matter at first order is -(1/2)<h, T>); the stored Maxwell stress
T(a) = -(1/2) F a F; the imported Schwinger-term Fact; findings attack-stress.md of 27 November and both
colony reports.

What the store holds that bears on the route:
- The first-order field in the gauge of a frame is a symmetric map h of the three space directions with
  momentum pi; four constraints (one with no time derivative, three of first order in time) and six equations
  of second order. Stored only for matter at rest: "matter at rest with mass density only, and commuting
  constraints" (lattice model; Premise (TT), Grounds (3)). Limit (d) of (TT): "beyond first order the field
  sources itself and the constraints do not commute; the premise says nothing there".
- No stored result computes a bracket of the constraints with matter that carries momentum, and none treats
  the equal-time relations of energy and momentum densities.
- The second-order stress result assumes (M2), the matter's conservation law in the field, which is
  condition (C) for the matter.

## Routes considered

A. (named route) Canonical closure on a spacelike plane. Variables: the stored matter fields with their own
   brackets, and the first-order field (h, pi) in the gauge h(e_0) = 0, with the four constraints
   C_0 = (first-order 00 equation) and C_i = (first-order 0i equations), sourced by the matter's energy and
   momentum densities. Consistency: every bracket of two constraints is a combination of constraints.
   Delivers: (a) whether closure fails with matter alone; (b) which terms quadratic in (h, pi), and which
   couplings of h to matter, closure forces at the first order at which the brackets are not numbers, and with
   what constant; (c) what is left free. Needs: the equal-time relations of the matter's densities (to be
   proved for the stored matter in GA); a declared ansatz for the quadratic terms. Fails if: closure holds
   with nothing added (it demands nothing), or holds for a family (it selects nothing: E1), or cannot hold in
   the algebra of (h, pi) at all.
B. (another subject) The Lagrangian iteration (stored clause (viii) at every order; Deser 1970, from memory).
   Delivers the full equation if it closes. Needs an action for the first-order field (hypothesis (V) of R1)
   and the matter's conservation law in the field (M2), which is (C) for matter: it assumes what the problem
   asks to be derived. Not chosen: the route would end at the registered condition "cannot close without a
   premise equivalent to (FS) or to (C)".
C. (null-plane form) Closure of the null-null (focusing) constraint along each generator, with R1's
   symplectic form: the null energy densities of matter and of the shear should each obey the relation of a
   density that generates reparametrisations of the generator. Delivers the one-constant statement on a null
   plane in R1's variables. Limits known beforehand: in the gauge h(n) = 0 the trace is self-conjugate along
   the generator, so the first-order null constraint has a bracket with itself that is a number (third
   derivative of a delta function); the constraint is solved, not imposed, on a null plane. So C can give the
   algebra of the sources but not a closure statement of the kind A gives. Used as a second clause if A
   survives, not as the main line.
D. (own) Closure of the Poincare generators only (Dirac 1962's condition for a relativistic theory, from
   memory): lapses affine in position. For an affine lapse the first-order constraint is a boundary term
   (its density is a double divergence), so the first nontrivial bracket is one order higher than in A and
   needs the cubic terms. Not chosen: more work for a weaker statement; noted because it needs only the
   stored requirement of Lorentz covariance, not arbitrary slicings.

## Choice

Route A, with C as a secondary clause on the null plane. Reasons: it is the only one that does not assume
(M2) or an action; the stored lattice model already has the canonical variables and the four constraints, so
the hypotheses added are few and can be named; the first nontrivial order is a finite exact computation
(polynomial identities in the momenta of two test functions), so the answer to (a), (b), (c) can be decided
and not argued. What it cannot reach is stated in advance: G itself (closure is homogeneous in it), the
cosmological term if the flat field is not assumed to solve the empty equations, and everything beyond the
order computed.

## Set-up fixed before computing (so that nothing is fitted)

Orders. Weights: h and pi have weight 1 in the expansion parameter; the gravitational bracket removes one h and
one pi. The first-order constraints are linear in (h, pi) plus the matter's densities. "First nontrivial
order" = the part of each bracket of two constraints that is linear in (h, pi) or in the matter's stress; it
involves the quadratic terms of the constraints and the terms h x (matter stress), and nothing cubic.
"Second order" in RUN.md step 2 is read as this order (the constraints through their quadratic terms). The
next order (cubic terms) is attempted only if time allows and is otherwise listed as not done.

Hypotheses to be named in any result:
- (CAN) the first-order field in the gauge of a frame has canonical variables (h, pi) on all six components,
  as in the stored lattice model with its own variables (this is more than (TT), which posits the pair on the
  two free directions only);
- (CON) the four constraints at lowest order are the stored ones with the matter's energy density and
  momentum density as sources;
- (DS) the matter's densities obey the equal-time relations of Dirac and Schwinger (to be proved for the
  stored matter, not assumed, as far as possible);
- (LOC2) the added terms are local, built from h, pi and their derivatives, of total derivative weight at most
  two with pi counted as one derivative (ansatz: quadratic terms pi pi, pi dh, h ddh, and for the test also the
  terms without derivatives hh, pi h; in the momentum constraint pi dh and h dpi; matter couplings algebraic
  in h: h_ij T_ij, tr h T_kk, tr h T_00 in C_0, and h_ij T_0j, tr h T_0i in C_i), rotation covariant, both
  parities admitted;
- closure is asked in the general form allowed by the weights: {C_0[N], C_0[M]} = C_i[alpha (N dM - M dN)],
  {C_i[xi], C_0[N]} = C_0[a xi.dN + b N div xi], {C_i[xi], C_j[eta]} = C_k[combination of the three
  antisymmetric first-order bilinears], with every structure constant an unknown.
Trivial freedoms to be factored out before counting solutions: changes of variables at second order
(h -> h + quadratic, the parametrisation freedom of the stored stress result, clause (iv)); canonical maps
generated by cubic functionals; redefinitions of the constraints by multiples of constraints (density weight).

## Kill conditions (registered before computing)

From RUN.md: E1 (closure at second order holds for a family of self-sources other than t, or with none);
E2 (the stored matter stress fails the equal-time relations in the store's GA form beyond a term that is a
number).
Added by me:
- KA1. The canonical form (h' = 2p, pi' = -G[h], constraints) does not reproduce the stored first-order
  Einstein map component by component. Then stop: the starting point is wrong.
- KA2. With matter alone (no added term) the brackets of the total constraints are combinations of
  constraints for matter with nonzero momentum density. Then closure demands nothing and the route is dead.
- KA3. No choice of the ansatz coefficients closes the brackets at first nontrivial order. Then the algebra
  of (h, pi) with the stored first-order constraints cannot hold matter with momentum, and that is the result.
- KA4. The solution space, modulo the trivial freedoms listed, has positive dimension within (LOC2), or does
  not contain the 0-mu components of the stored quadratic part G2 (computed from the stored helpers, not
  from memory of the ADM formulas). Either way E1 fires in the sense stated and is reported as such.
- KA5. Closure holds with the normalisation of the gravitational bracket (equivalently the coefficient of the
  term quadratic in pi) different from the one fixed by the matter coupling: then "one constant" is not a
  consequence of closure.
- KA6 (circularity). Every clause obtained is already a consequence of the linearised contracted identity
  (the flat divergence of the first-order map vanishes) and of the stored first-order results, with no use
  of the brackets. Then nothing new is established and nothing is filed.
Predictions written down before computing (to be confirmed or refuted):
 P1. With no added term, {C_0[N], C_0[M]} is the matter's momentum smeared with N dM - M dN, which on the
     constraint surface equals minus the longitudinal part of pi smeared the same way: not weakly zero.
 P2. The term quadratic in pi is forced to be c (<pi, pi> - (1/2)(tr pi)^2) with c tied to the matter
     coupling (in units with C_0 = -(1/16 pi G) R_lin + ... + T_00 and unit bracket, c = 16 pi G).
 P3. {C_i, C_0} forces the coupling of h to the whole spatial stress, coefficient 1/2 in the stored
     response's sign, and no coupling to the trace alone closes.
 P4. Terms h dd h are fixed only up to squares of the first-order curvature if higher derivatives were
     admitted; within (LOC2) they are fixed up to the trivial freedoms. Terms without derivatives are killed.
 P5. Null plane: with R1's form, <sigma, sigma>/8 pi G obeys the same relation along a generator as the
     matter's null energy density, only for the stored constant of the form.
If P2 or P3 fails the result is the failure, filed as such.

## Literature (status before reading)
Dirac 1962 and Schwinger 1962-63 (equal-time relations of the stress densities); Teitelboim 1973 and Hojman,
Kuchar, Teitelboim 1976 (the constraint algebra and its representation by the gravitational variables);
Deser 1970; Wald 1986; Arnowitt, Deser, Misner 1962; Ciambelli, Freidel, Leigh 2024 (null constraint): all
from memory at this point. To be looked up before citing; what is not read stays flagged.

---
# RESULTS (appended after computing; the pre-registration above is unchanged)

## Filed
`store/claims/synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order/`
(entity.md, proof-main.tex, check.py), version 1, status proved, subject einstein, open problem
op.einstein-from-the-field-theory. One entity; the second slot is not used. Two references appended to
store/references.yaml (FarkasMartinec2011, Wald1986). Gates on 30 November, after the last edit:
tp.lint 0 errors 0 warnings; tp.checkone 12 of 12 check functions pass; tp.mutants ok on all 12 (no W413).
Scratch: work/EA/ (closure.py engine, solve1.py and solve2.py the linear system, admcheck.py the comparison
with the stored Einstein map, ds.py the matter's relations, dyn.py the first-order equations, dbg.py).

## What was established (labels)
Setting: plane of constant time of a frame, first-order field in the gauge h(e_0) = 0 as a canonical pair
(h, pi) of symmetric maps of space with bracket constant gamma (hypothesis (CAN)); lowest-order constraints
C_0 = R[h] - g E, C_a = 2 d_j pi_aj - g P_a (hypothesis (CON)); matter through energy density E, momentum
density P, stress S obeying the three equal-time relations (DS); added terms with at most two derivatives,
44 unknown constants, structure constants included (LOC2); closure = each bracket of two constraints is a
combination of constraints, at the first order at which the brackets are not numbers (FC). "Second order"
means: the quadratic terms of the constraints. Cubic terms are not reached.

1. proved (from stored clauses): R[h] = -2 e_0.E[h](e_0), 2 d_j Pi[d_t h]_aj = -2 e_a.E[h](e_0); the field
   parts of the four constraints commute. KA1 did not fire.
2. proved: (DS) for the scalar field (identically) and for the Maxwell field of the stored stress map
   T(a) = -1/2 F a F, the first relation identically, the second and third on fields with div E = div B = 0;
   off that surface the second fails (computed). Dirac field: NOT done (no stored stress map in GA form; spin
   outside the stored scope).
3. proved: with matter alone the brackets are g^2 P[N dM - M dN], g^2(-E[xi.dN] + S[N d xi]), g^2 P[[eta,xi]],
   not combinations of constraints; on the constraint surface the first vanishes only where the matter's
   momentum density vanishes. So the stored lattice model's "matter at rest" is forced at that order. The
   same if quadratic field terms are admitted but no coupling of h to matter (computed: beta = 0 forced).
4. proved, ranks computed exactly: the closure conditions are alpha beta = -g plus a homogeneous linear system
   of 855 equations in 44 unknowns, rank 35. Null space of dimension 9 = four changes of variable
   (h -> h + hh, tr h h, id <h,h>, id (tr h)^2) + three rescalings of the constraints + kinetic direction +
   response direction. Terms without derivatives, parity-odd terms and a coupling to the trace of the stress
   vanish in every solution.
5. proved (linear algebra computed): normal form unique. With s = g/gamma:
   C_0 = R[h] + s(-(<pi,pi> - 1/2 (tr pi)^2) + U(h)) - g(E - (s/2)<h,S>),
   C_a = 2 d_j pi_aj + s(2 h_aj d_k pi_jk + 2 pi_jk d_j h_ka - pi_jk d_a h_jk) - g P_a,
   U the ten-term potential in the entity. The densities -C/g obey the matter's relations without the stress
   term. The s-family is one theory (substitute s h, s pi): one constant only. If h is the field matter
   responds to in the stored way (-1/2 <h,T>), then gamma = g = 16 pi G, the constant of the stored
   symplectic current, here without the functional (V). No other multiple of the kinetic term, of the
   response or of the potential closes; a trace-only response does not close. With unit lapse the forced
   terms generate the stored first-order equations h' = 2p, pi' = -G[h] + (g/2) S.
6. proved: two kinds of matter with weights 1 and c close only for c in {0, 1} (c = -1 is the kind
   (-E, P, -S) renamed). This is EB's test; closure fails for unequal couplings.
7. proved by exact finite computation given rotation and reflection covariance: with h the space metric of
   hb = id + eps H_1 minus the identity, pi its momentum density, d = det hb^{-1} on space,
   R[h] - K(pi) + U(h) = -2 d e_0.G(e_0) and 2 d_j pi_aj + V_a = -2 d hb^{-1}(e_a).G(e_0) through eps^2.
   On first-order solutions the forced terms are -16 pi G e_0.t(e_0), -16 pi G e_a.t(e_0) of the stored t, in
   the parametrisation where the derived metric is the variable (r = 3/2 in the stored notation).
8. proved: every quadratic density in the first-order Ricci map of space and in the symmetrised curl of
   pi - 1/2 id tr pi is unchanged by all four first-order constraint flows, so it drops out of every bracket
   at this order. Closure at this order does not bound the number of derivatives.
9. proved (instance computed): on a null plane with the stored form, the shear's null energy density obeys
   {u[f], u[g]} = u[f g' - f' g]; mu u does only for mu = 1; a scalar's n.T(n) obeys the same.
10. argued (Reading): if the result held in every frame the full second-order equation would follow by
   polarisation; not carried out.

## Kill conditions
- E1: FIRED IN PART. Within (LOC2) it does not fire (unique up to redefinitions; multiples of t excluded;
  "none" excluded). Without the bound on derivatives it fires at this order: item 8.
- E2: did not fire for the scalar field. Maxwell: holds on the field's own constraint surface; off it the
  failure is by terms carrying div E, div B (not numbers). Dirac: not tested. Classical brackets only.
- KA1, KA2, KA3: did not fire. KA4: did not fire within (LOC2). KA5: did not fire in the invariant sense
  (the product relation c_1 = -g/(2 gamma) is forced; the bracket constant alone is a convention of scale).
- KA6: FIRED IN PART: that the space stress is a source of the first-order field follows from (CON) in every
  frame with no bracket (EB's point 1). What needs the brackets: the response of matter, the field's own
  quadratic terms and their one constant, the exclusion of unequal couplings, the structure constants.
- Predictions P1 to P5: all confirmed.

## Answers to EB (their section 4.5)
1. "(CON) in every frame contains (C); P3 may need no bracket." Conceded for the first-order statement, and
   said in the entity (Reading, "What a bracket is not needed for") and in its note. Not conceded for the
   second-order content: the response term -(s/2)<h,S> in the constraint, the kinetic and potential terms and
   the one constant do not follow from (CON) with covariance; they are items 4 to 7 (computation).
2. "(LOC2) is where (Q) enters; model D." Conceded and proved from this side: item 8 is the canonical form
   of their family. The entity says closure at this order cannot supply the bound and that (Q) is not derived.
3. "(CAN) exceeds (TT); premises are traded, not saved." Conceded; stated in hypothesis (CAN), in the Reading
   and in the note ("the count of hypotheses does not fall").
4. "Closure presupposes the displacement structure." Answered by computation: the structure constants were
   left unknown (alpha, a, b, c_a, c_b, c_c, and four more removed by the matter's relations in the proof) and
   come out forced by the matter's relations; without matter the commuting relations are not excluded by
   anything here. The two-species test was run (item 6): with weights 1 and c the conditions are c^2 = c',
   c'^2 = c', c c' = c, so closure fails for unequal couplings. So closure is more than the contracted
   identity: it excludes their model B, which conservation alone admits.

## Literature
Read on 30 November 2026 through summarising fetches (not the typeset texts): S. Farkas and E. J. Martinec,
arXiv:1002.4449 (abstract and body; closure without assuming the algebra, kinetic term quadratic and
ultralocal, any potential: Einstein's algebra or the ultralocal one; no matter); R. M. Wald, Phys. Rev. D 33,
3613 (abstract: two possible gauge invariances, coupling to the stress may exclude the first, shown in
special cases); S. Deser, arXiv:gr-qc/0411023 (abstract). The abstract of I. Kouletsis, arXiv:gr-qc/9801019,
was read for its description of Hojman, Kuchar and Teitelboim and is not cited in the entity.
From memory, not read: Dirac 1962; Schwinger 1962, 1963; Teitelboim 1973; Hojman, Kuchar, Teitelboim 1976;
Arnowitt, Deser, Misner 1962; De Witt 1967; Boulware and Deser 1967; Ciambelli, Freidel, Leigh 2024 (not
cited in the entity). Journal volume and article number of Farkas and Martinec and Wald's last page: from
memory.

## Unexpected links
- To op.gravitational-field-at-null-momentum: item 5 gives the normalisation of the (TT) pair (limit (f) of
  the premise) from the matter coupling, without the functional (V) of the stored null-plane theorem; and
  item 3 says why the stored lattice model needed matter at rest.
- To op.derive-loc-and-r-loc: item 6 is the one-coupling clause on the field-equation side, from closure.
- To EB's model D: item 8 is the same freedom in canonical form.
- To N: none. Closure is homogeneous in G and (CON) excludes the cosmological term by assumption, so nothing
  here bears on N or Lambda.
- To S: one remark, not tested. The second-order source of the (TT) pair on a null congruence (SB's lead 2)
  is fixed by item 9 only up to the freedom of item 8, as EB also notes.
- A possible next step (not done): the next order of closure, where the cubic terms enter; Farkas and
  Martinec's theorem covers it for ultralocal quadratic kinetic terms without matter.

## Proposed text for the open-problem record (op.einstein-from-the-field-theory), for the maintainer
Known, to add (30 November): "The route by closure of the constraints is carried out at its first order
(\claimref{synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order}). With
canonical variables for the whole first-order field in the gauge of a frame, the four first-order constraints
sourced by the matter's energy and momentum densities, and the matter's equal-time relations (proved for the
stored scalar and Maxwell stress maps), the constraints do not close with matter that carries momentum
(proved); closure with terms of at most two derivatives forces, uniquely up to redefinitions, the time
components of the Einstein map at second order, the response of the matter through its whole stress, equal
couplings for all matter, and one constant, the bracket of the field's pair being 16 pi G (proved, the linear
algebra computed exactly). Closure at that order does not bound the number of derivatives: squares of the
first-order curvature drop out of every bracket (proved). So condition (C) of the stored field-equation
theorem is replaced at that order by hypotheses on the constraints, and condition (Q) is not derived. The
cubic terms, matter with spin and the operator relations are not treated."
Attack items, to add: (1) the next order of closure (cubic terms), with or without importing the theorem of
Farkas and Martinec; (2) the equal-time relations for the Dirac field, which needs a stored stress map for it
and the rotation gauge field varied; (3) whether the series' requirement of no signal outside the light cone
excludes the curvature-square terms beyond second order (EB's lead).

## Decisions for Leon
1. Whether hypotheses (CAN), (CON), (DS), (LOC2), (FC) stay local to the entity (as filed) or any is
   registered; (CAN) is stronger than (TT).
2. Whether to import Farkas and Martinec (and Hojman, Kuchar, Teitelboim) as Facts, which would carry the
   uniqueness to every order on their scope (no matter, ultralocal quadratic kinetic term).
3. Whether limit (f) of (TT) and the Reading of the null-plane theorem cite clause (v) for the normalisation.
4. Whether the open problem takes the proposed text and attack items.
5. Whether the polynomial-symbol engine of check.py moves into lib/.
6. Reading of "second order" in the title: the quadratic terms of the constraints (four of the ten
   second-order equations). If the title should say "constraints" more plainly, it is a one-line change.
