# Report, run 2026-12-15-daily

Day 2 of the daily campaign Leon asked for on 13 December 2026 (three ideas a day until 2 January 2027; the
campaign log is colony/runs/daily-campaign.md).
Method: three ideas and fourteen kill conditions registered before computation (RUN.md, commit 3fdead39); one
constructive and one adversarial attacker (Claude Fable 5.2); one blind referee (Claude Opus 5.5); one fix
round; gates rerun centrally.

## What was achieved, plainly
Three routes were tested. None removes a premise, one registered claim was false as worded, and one idea ended
with less than was hoped. Each stored result says exactly where its route stops.

The step between the conformal spinors and the gravitational field's free part (hypothesis (SQ)) is half built.
On the field side everything is now explicit: the conformal algebra acts on the stored free curvature equation,
and two explicit maps carry polynomial solutions to rational solutions, regular everywhere, on which the
conformal energy of a tube point has the values 3 + n with the stored multiplicities. The maps are not elements
of the real conformal group, the sign of the invariant form is not fixed by invariance, and a positive form
with a positive energy on both helicities needs units of opposite sign on the two. Four named hypotheses
remain for the one-particle part; the existence of states, which is the premise itself, is untouched.

The attempt to get the bound on derivatives from "no signal outside the light cone" did not exclude model D.
What is stored is elementary: any delay that depends linearly and locally on the profile of a plane-fronted
field can depend on the polarisation only through fourth derivatives, with eigenvalues of both signs; and the
registered claim that Einstein's delay is non-negative against the background cone is false as worded, because
a displacement changes the profile by an affine function. That the delay is such a map is a hypothesis, and
model D's coefficient is computed only in working notes.

The candidate independence proof for positivity of values is not one. The non-positive functionals of four
modes survive every number of copies and every map that respects the split, and no linear condition separates
them from states; but one even unitary followed by an ordinary flag record gives them a negative weight, and
with the unit I_4 as a scalar a product of two mode parities does. Whether such maps or such modes are
available to a record is not decided by anything stored.

Three new entities, all proved, all transport-absent, all SOUND WITH FIXES with the fixes applied. No open
problem is settled, no status changes, no existing entity changes.

## The three ideas

### I1. (SQ): the free first-order curvature against the storey (step on an open problem; op.gravitational-field-at-null-momentum)
Result: the one-particle part of (SQ) REDUCED to four named hypotheses; (SQ) NOT CONSTRUCTED.
Entity: synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point
(proved; transport-absent; referee: SOUND WITH FIXES, fixes applied).
- Proved (standard): the fifteen conformal generators act on the stored equation grad W(C) = 0 with dilation
  weight 3; K_a = K_2 P_a K_2 with the stored reciprocal K_2; the relations of the conformal algebra;
  polynomial solutions form a graded module.
- Proved: a form on the polynomial solutions for which the dilation is skew is zero. With the real algebra
  acting, the polynomial solutions carry no invariant form of any kind, so they are not the storey's modules.
- Proved, with exact instances on levels 0 and 1: C_t = T_t K_2 T_{-t/2}, t = +I_4 or -I_4 (substitution of a
  tube point, the reciprocal, substitution back), is antilinear for I_4, is not an element of the real conformal
  group, and carries polynomial solutions of degree n to rational solutions regular on the whole of spacetime
  on which H = (P_{e_0} - K_{e_0})/2 equals t(3 + n), with the stored counts (n+1)(n+5). That the two signs are
  helicity +2 and -2 is argued.
- Computed: an invariant Hermitian form is unique on levels 0 and 1 up to one real constant per sign and is
  definite there (Gram signature (24, 0, 16) at level one; (16, 0, 8) at helicity one). Invariance does not fix
  the sign. With the one unit I_4, a positive form and a positive energy hold on both spaces only with the unit
  -I_4 on the second: the assignment of the stored photon modes.
- Left as hypotheses: (H1) the storey's helicity-two modules have no proper submodule; (H2) generation of
  every level from the lowest; (H3) the identification of units; (H4) positivity on all levels. (H5), the
  existence of states, is the rest of (SQ) and is untouched. Neither (AF) nor Premise (TT) is derived.
- Corrections to the campaign's wording of the step: the stored counts (n+1)(n+5) are those of one space over
  span{1, I_4}, not "per helicity"; the two helicities are its two images; the compact generator is P - K.
Kill conditions: K1.1 not fired. K1.2 not fired as a refutation, fired for the form first asked (polynomial
solutions with the real algebra). K1.3 fired in its second and third prongs (sign per helicity not fixed;
opposite units needed). K1.4: reduced, by the registered criterion. K1.5 not fired at helicity one; helicity
one half not run.

### I2. The bound on derivatives from no signal outside the light cone (idea from outside the graph; op.einstein-from-the-field-theory)
Result: model D NOT EXCLUDED; (Q') NOT DERIVED; the form of any polarisation dependence classified under a
named hypothesis. The first wording of the run's verdict ("model D excluded only under named hypotheses") was
corrected by the referee: the stored entity excludes nothing.
Entity: synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only
(title after review: "Rotation-covariant delay maps on the profile of a plane-fronted field"; proved,
elementary; transport-absent; no postulate in its past cone; referee: SOUND WITH FIXES, fixes applied).
- Proved: a first-order displacement adds any affine function of the transverse coordinates to the profile of
  a plane-fronted first-order field. So the common delay of one ray against the flat background's cone has no
  sign invariant under displacements that grow at large distance; with the profile fixed far away, the delay
  relative to a reference impact parameter is invariant. Claim (b) of RUN.md was false as worded.
- Proved (elementary representation theory of the rotations of a plane): a linear map from harmonic profiles
  to maps of the two free directions, covariant under transverse rotations, is f(b)(alpha + alpha' J_N) plus
  (gamma + gamma' J_N) times the symmetric trace-free map of fourth derivatives; no term with one, two or three
  derivatives; eigenvalues of both signs in the trace-free part (+-48 kappa/|b|^4 for the logarithmic profile).
- Hypothesis (DL), not derived for any theory: the delay of a crossing wave is such a map, depending on the
  profile only through its expansion at the impact point and not on the front function or the frequency.
- Not stored (working notes of the constructive attacker, exact at six kinematic points, not refereed): for
  model D the on-shell term bilinear in a plane-fronted component and a wave of the two free directions is, on
  the two polarisations, -(1/4)(k.l)^2 times the trace-free map of the fourth power of the transverse momentum.
  It is not zero. It is an amplitude, not yet a delay.
- Not done: the passage to a delay (off shell a term with the derivative of the front appears), Einstein's term
  in the same normalisation, the regime, the characteristics of model D's equations, models A to C by
  computation, exactness of the plane-fronted field in the stored equations by lib/gtg.py.
Kill conditions: K2.1 not fired for the on-shell term (computed), not established as a delay. K2.2 fired.
K2.3 not fired for model D read as a closed model (argued), fired conditionally if it is the first term of an
expansion. K2.4 not fired given (DL); no independent computation. K2.5: not derived, as registered.

### I3. Independence of positivity of values by two models at four modes (cross-pollination; op.positivity-of-values)
Result: NOT AN INDEPENDENCE PROOF. The model is separated from a state by a record after one even unitary, and
by nothing the recording premise names.
Entity: synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection
(proved; transport-absent; referee: SOUND WITH FIXES, fixes applied).
- Proved, every number of copies: the product of copies of x -> <(1 + c f1f2f3f4) x>_0 has the trace's weight on
  every sector projector of every rational flag adapted to the split, flags that mix the copies included (a
  corollary of the stored four-mode result). Composition gives no bound on c.
- Proved: f1f2f3f4 turns the reversion into the adjoint of the split. Conjugation by vectors among the
  generators of one sign keeps the flag-sector weights.
- Proved (elementary): a condition closed under affine combinations holds for every c, one c or none, never
  exactly for |c| <= 1. Invariance under one mode's parity and vanishing interference between the atoms of one
  flag hold only at c = 0; total parity for every c.
- Proved: with x_0 = s_0 + s_12 and U = 1 - z z^dagger (even, self-adjoint, square 1), U E_0 U^dagger = Pi_+-
  and the weight is (1 +- c)/16. So flag weights are non-negative after every even unitary exactly when
  |c| <= 1.
- Proved: with the unit I_4 adjoined (Cl_Q(5,7)), -f1f2f3f4 is the product of the parities of the modes
  (f2 - I_4 f1)/2 and (f4 - I_4 f3)/2, and a joint sector has weight (1 - c)/4. The gap of 14 December (70 of
  72 dimensions) belongs to rational scalars and to modes that pair a generator of square +1 with one of
  square -1.
- Argued, with no list of premises by id and version (the registered criterion K3.3 is not met, and no
  independence statement is made): read as naming sectors, the recording premise does not separate the two
  functionals; read as vanishing interference between recorded atoms it gives c = 0 and removes states and
  other functionals together; (RP) would separate them.
Kill conditions: K3.2 not fired (proved for all numbers of copies). K3.4 fired, twice (a flag record after one
even unitary; a product of two mode parities once I_4 is a scalar). K3.1 not fired as a sign condition, fired
in an unforeseen form (linear readings give c = 0). K3.3 not met.

## Referee
One blind referee (Claude Opus 5.5), report in verify/R1.md with its own scripts in verify/R1/. All three
entities SOUND WITH FIXES. It recomputed: for E1 the dimensions 24 and 42 by rank, [K_a, P_b] on a solution of
its own, the fields C_t p at four points including the null cone of the origin, the Gram signature
(24, 0, 16), and that H is the compact generator by the relations; for the delay entity the displacement
identity and +-48 kappa/|b|^4; for the unseen form the two-copy case in the Fock module of 256 dimensions on a
flag that mixes the copies, U, and the weights (1 +- c)/16. Three perturbations per check, all caught.
Fixes applied: the standard clauses labelled standard; helicity labelled argued; "one-particle part reduced to
(H1) to (H4), (H5) untouched"; the whole of E1 transport-absent; locality named inside (DL); the far-field
condition on the displacement statement; the comparison-only pin of the delay entity moved to
lineage.motivated_by with a self-contained setting; a new title; "among the conditions examined" and no
independence statement in the unseen-form entity. One optional fix not applied by ruling (it would rest on a
theorem cited from memory). The referee could not open the paper of Camanho and others; the entity now marks
that paper's four-dimensional statement as read through a summary only and uses nothing of it.

## Decisions for Leon
None of these is applied. Answer in a comment on the pull request; the next daily run applies what you decide.
1. The cone of the requirement beyond first order. The conventions say "no signal outside the light cone" and
   name no cone; beyond first order the flat background's cone gives no invariant sign of a delay. Options: the
   cone of matter (the null cone of the derived metric), the fastest characteristic cone of all fields, or
   leave open. Recommendation: say now that the background's cone is not what is meant beyond first order, and
   choose the cone of matter, since the stored grounds are statements about matter's observables.
2. Einstein record: name hypothesis (DL) as the next thing to prove, and reword the attack item of 30 November
   (the invariant statements are the difference of the two polarisations' delays and the delay relative to a
   reference impact parameter). Recommendation: yes.
3. The reading of the recording premise: does "superselected" say that interference between recorded atoms
   vanishes in the values, or only that the sectors are labels? Recommendation: vanishing interference (it is
   what "as inaccessible as inter-tower coherence" says); then on this family at four modes only the trace
   remains, and no independence statement is made there.
4. Name a hypothesis (QF), "between a system and its record only maps that send flags to flags occur",
   neither adopted nor rejected. Under it flag records never exclude the non-positive functionals; without it
   one quartic unitary does. Recommendation: name it, and test it against the stored interacting couplings.
5. Can a record label the occupation of a mode made of two generators of one sign with the unit I_4 (or the
   kernel unit J of rule U2)? If yes, the gap of 14 December closes and flag-sector weights see c. Recommendation:
   decide before more work on five modes; until then the careful statement is "the gap is one of rational
   scalars".
6. Conventions, "The imaginary units": one sentence, that the unit of a one-particle space of positive energy
   is +I_4 on positive helicity and -I_4 on negative helicity, and that the duality rotation by I_4 is the
   storey's helicity generator, not its unit. Recommendation: yes; the stored photon modes already do this.
7. A stored statement that the storey's helicity modules have no proper submodule ((H1)), once proved with a
   check. Recommendation: yes; planned for a coming day.
8. Import Mack 1977 (positive-energy representations of the conformal group) for (H4), after reading it.
   Recommendation: only if the Gram formula is not proved in the series' own terms first.
9. Whether "no exchange of the two helicities at first order in a plane-fronted field" is pursued as a named
   candidate for (Q'). Recommendation: one more day's test before naming it.
10. Wording-only pointers in five stored entities (field-theory.twistor-attachment; the free first-order
    curvature theorem, with the sentence that its counts are those of one space over span{1, I_4};
    synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form;
    synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block;
    one-relation.recorded-sectors-superselected-premise, a note on its two readings). Recommendation: yes.
11. Tooling: the repository's layer-4 cache is keyed to another Python version than the cloud workspace's, so
    each run pays a from-scratch check. Recommendation: a cache file per Python version (a toolkit change, for
    an issue).
Still open: the ten decisions of day 1 (pull request #86), the six of pull request #83, and those of pull
requests #87, #88 and #89.

## Next steps per thread
- The storey and (TT): prove (H1) in the oscillator model; the explicit map at the lowest level (it fixes the
  sign in (H3)); a closed Gram formula for (H4); the constant of the stored two-point function on V_t.
- Einstein: Einstein's cross term in the normalisation of the working notes (a direct test of (DL) where the
  answer is known); the eikonal step in geometric algebra; the characteristics of model D; a class statement
  (does every conserved self-source with a length have a nonzero fourth-derivative coefficient?). The unfiled
  on-shell computation for model D is filed once the first two exist.
- Born rule: the span of flag-sector projectors over span{1, I_4} at three and four modes; a search of the
  stored measurement couplings and gauge couplings for a quartic unitary; the reading of the recording premise.
- Thread 3 (the interacting Standard Model) has had no step yet and is first in line for day 3.

## Gates
All three entities: tp.lint 0 errors, 0 warnings; tp.checkone 8/8, 5/5, 8/8; tp.mutants no function flagged
weak; check4 0 errors, 0 other findings (gates/final-E1.log to final-E3.log; in gates/ids.txt E2 is the delay
entity and E3 the unseen-form entity). Past cones at limit 5000, read by id: Premise (TT) and Premise (P) in
none. The delay entity has an empty past cone. The unseen-form entity has the four foundation postulates and
no other. The conformal-action entity has 291 entities in its cone, with the four foundation postulates and
thirteen others inherited through its two pins (the stored curvature theorem and the stored reciprocal
theorem), and the imported palatial Fact through the same pins; no clause of it uses their content, and it
does not claim the palatial relation.
One maintainer's notation fix after the store-wide shape check: in the unseen-form entity the range of mode
numbers of a copy, written "4i - 3, ..., 4i", was read as a bare imaginary unit (W222); it now reads
"4(i - 1) + 1 to 4(i - 1) + 4". The statement is unchanged; lint, checkone and check4 were rerun on it
(gates/final-E3-after-w222.log).
Whole store, all six layers, in this workspace, on the final tree (final-check.log): 0 errors, 15 warnings,
the same 15 as on 14 December and none on a new entity; layer 4 ran all 2566 entities from scratch (the
repository's layer-4 cache is keyed to another Python version). No baseline on main was completed: the first
whole-store check was lost after about 108 minutes when the workspace restarted, so the comparison is with the
warnings recorded on 14 December. The final check was run through a wrapper kept outside the repository that
saves the layer-4 cache every 40 entities and changes no toolkit file; the kernel killed one process for lack
of memory during it, and no entity failed. Layers 1 to 3 store-wide after the notation fix: 0 errors, 0
warnings (final-check-l123.log).
No existing entity changed, so nothing to repin (I305: 0 dependants). Build: 2566 entities, 9318 edges, 0
errors; layout, site and lock rerun; unit tests 468, OK (unittests.log).
About 1.2M subagent tokens (attackers 0.30M and 0.45M, referee 0.26M, fix round the rest).

## Literature (prior art only, never a premise)
Read in session in part, through a fetch tool that summarises pages (so paraphrased, not quoted; what was and
was not read of each is listed in findings/attack-B.md and findings/attack-A.md): Camanho, Edelstein, Maldacena
and Zhiboedov, arXiv:1407.5597 (the shock field, the delay in Einstein's theory, the Gauss-Bonnet case; the
four-dimensional cubic case only through a summary, not verified); Gao and Wald, arXiv:gr-qc/0007021; Papallo
and Reall, arXiv:1508.05303; Hollowood and Shore, arXiv:1512.04952; de Rham and Tolley, arXiv:1909.00881 and
arXiv:2007.01847. From memory: Mack 1977 and Luescher and Mack 1975 (positive-energy representations of the
conformal group); Wootters, and Hardy and Wootters (local tomography over the reals); the theorem of Cartan
and Dieudonne. Nothing is imported.
