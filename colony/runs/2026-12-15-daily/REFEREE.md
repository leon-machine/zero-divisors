# Referee brief, run 2026-12-15-daily

LAB = /home/claude/zero-divisors (branch run/2026-12-15-daily). Read colony/BRIEF.md (role: referee) and the
sections "Request", "The three ideas, and why these", "Kill conditions", "Not in scope", "How results are filed
in this run", "Language rules" and "Standards" of this run's RUN.md, and the graph's conventions
(`python3 colony/labcli.py conventions '{}'`; sections "The model", "Notation", "The language: geometric
algebra", "The imaginary units", "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-15-daily/findings/ or work/. Read the store directly (store/claims/<id>/: entity.md,
proof-main.tex, check.py, coverage.yaml): the entities under review and what they cite, at the pinned versions.

For each entity: check every proof step and every pin at its version (does the cited premise say what is used
of it?); past cone with the cone tool at `limit` 5000, read by id and not by status (restated Facts carry the
status proved; a default-limit cone truncates and is not a check): list the postulates in the cone, say through
which pin each enters and whether the result needs that pin as a premise or only compares with it, and say
whether Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions) or Premise (P)
(synthesis.premise-positivity-of-values) is in the cone; read the orchestrator's gate logs
(colony/runs/2026-12-15-daily/gates/r1-lint-E<n>.log and r1-check4-E<n>.log; they are complete when
gates/r1-round.done exists) instead of rerunning check4; run the check
(`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with at least two targeted
perturbations of your own (copy check.py to colony/runs/2026-12-15-daily/verify/R1/ and run it there with
`python3 colony/runcheck.py <path>/check.py`); recompute one key number or identity per entity by your own
route in exact arithmetic (lib/GA.py, Fractions; scripts in verify/R1/); hunt hidden hypotheses, overclaiming
at any level (title, one-liner, lay, technical, formal), labels stronger than the text (proved where only
computed or argued), standard results presented as new, literature used as a premise without being a stored
Fact, statements attributed to a paper that the paper does not make (you may look a paper up with WebSearch or
WebFetch; ar5iv links work), tensor-index, matrix or bare-imaginary-unit arguments where the algebra should do
the work, "curved spacetime" language in place of gauge fields on flat spacetime, and any sentence that says or
implies that a premise is DERIVED, a hypothesis CONSTRUCTED, a model EXCLUDED or a premise INDEPENDENT where the
text only reduces, relocates or conditions it.

Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other or a stored result. Write colony/runs/2026-12-15-daily/verify/R1.md. No
store edits, no git state changes, no spawning of agents, no full-store check, no killing processes (a full
store check by the orchestrator is running: leave it alone, and keep your computations short and niced). Reply
in at most 25 lines: verdict per entity with its fixes, and for each idea one sentence on whether the run's
verdict is the right one ("(SQ) reduced, not constructed"; "model D excluded only under named hypotheses, (Q')
not derived"; "not an independence proof: the model is separated from a state by a record after one even
unitary, and by nothing the recording premise names").

## Entities
E1. synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point
    (idea I1, problem op.gravitational-field-at-null-momentum)
E2. synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only
    (idea I2, problem op.einstein-from-the-field-theory)
E3. synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection
    (idea I3, problem op.positivity-of-values)

## Points to settle
E1 (the conformal action and the energy levels of a tube point).
(1) Clause (i). K_a = K_2 P_a K_2 off the cone of the origin, the closed form of K_a, the weight 3, and the
relations: is "maps solutions to solutions" proved for every solution or verified on instances? Recompute
[K_a, P_b] on a polynomial solution of your own and check the constants and signs. Is this clause standard
(the conformal covariance of free massless fields) and labelled so?
(2) Clause (ii). The argument that a form for which D is skew vanishes on polynomial solutions: does it cover
every kind of form listed, and is the conclusion worded as a statement about the real algebra acting on
polynomials and nothing more?
(3) Clause (iii). "A nonzero stable subspace contains the constants": complete? "L_n = Pol_n for n <= 2" is
labelled computed: recompute the span of K_a p at n = 0 to 1 by an exact rank of your own. Does any later
clause use generation for all n as if proved?
(4) Clause (iv). Is T_c for c not real well defined as stated (independent of the way the field is written as
a sum of coefficient functions times constant maps)? Check C_t(I_4 p) = -I_4 C_t p, C_t D = -t H C_t, the
denominators (no zero of Q(x) - 1 - 2t(x.e_0) at a real point), and "solves (F) on the whole of spacetime" at
a rational point of your own for a level-0 and a level-1 field. Is H = (P_{e_0} - K_{e_0})/2 the compact
generator with these sign conventions (decide by its spectrum or by the relations, not by name)? Is item (6),
that C_t is no element of the real group, proved as stated? Is the helicity assignment labelled argued at
every level that mentions helicity +2 or -2?
(5) Clause (v). Uniqueness of the invariant Hermitian form on levels 0 and 1 "proved", positivity "computed":
recompute the signature (24, 0, 16) or the helicity-one (16, 0, 8) by your own route. Is the sign statement
(a positive form and a positive energy together need the unit +I_4 on one helicity and -I_4 on the other)
correct, and is the comparison with field-theory.fock-space-maxwell-modes and with clause (v) of
synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature accurate
at the versions read? Those two are in `lineage.motivated_by`, not pinned: does any proved clause in fact need
one of them as a premise?
(6) Clause (vii) and the verdict. Are the hypotheses left over (irreducibility of the storey's helicity
modules, generation for all n, the units, positivity on all levels, existence of states) named in the formal
statement and in the one-liner? Is (SQ) defined inside the entity without reference to a run? Does any level
say or imply that (SQ) is constructed, or that (AF) or Premise (TT) is derived? Is the registered criterion
(RUN.md, K1.4) met by the wording?
(7) The transport label: clauses (i) to (vi) absent, (vii) convenient. Is "convenient" justified for (vii), or
should the whole result be transport-absent?
(8) Overlap with stored results: the reciprocal theorem (clause (iv) there), synthesis.tube-points-as-splits-
central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra, field-theory.twistor-attachment,
synthesis.attachment-conformal-energy-is-generated-by-z. Anything restated as new?

E2 (delay maps across a plane-fronted field).
(9) Clause (i). Verify Delta[xi](a) = 2 g chi (a.k) k for the stated xi by your own computation. The
displacement used does not vanish far from the front or at large transverse distance: is that said, and does
the conclusion drawn ("the profile at the impact point has no displacement-invariant value or sign") depend on
admitting such displacements? If it does, the entity must name that as a condition; say what an observer who
fixes the field far away (a reference impact parameter) would call invariant.
(10) Clause (iii), the classification. It is a statement about real-linear maps from harmonic POLYNOMIALS to
maps of N_k covariant under the transverse rotations. Is the proof complete (weights m on H_m against 0 and 4
on the maps of N_k)? Hypothesis (DL) then applies such a map to a profile that is harmonic near b but not a
polynomial (the logarithm): is the step from polynomials to such profiles a stated part of (DL) (dependence on
the Taylor expansion at b, continuity), or a gap? Are maps that are not linear in the profile, or that depend
on the front function chi, excluded by hypothesis and is that said?
(11) The eigenvalues: recompute D^4 f for f = log|y| at a rational point of your own and the stated
+-48 kappa/|b|^4 (the constant and the normalisation of kappa).
(12) The Reading and the verdict. It must say at every level: (DL) is not derived for any theory; the
coefficient of the fourth-derivative term is not computed for the stored model D here; model D is excluded only
under named hypotheses; (Q') is not derived. Does any sentence go beyond that? Is every statement about the
papers (Camanho, Edelstein, Maldacena and Zhiboedov; Gao and Wald; Papallo and Reall; Hollowood and Shore; de
Rham and Tolley) accurate and marked as prior art read in session through summaries, with nothing used as a
premise? Check at least the statement attributed to the first paper about four dimensions.
(13) The pin synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-
constraints@2: what is used of it (the definition of the two directions and of the displacements, or a proved
clause)? It brings thirteen postulates into the past cone. If only notation is used, say that the setting
should be made self-contained and the pin moved to `lineage.motivated_by` (the orchestrator rules in the fix
round), as was done on 14 December for comparison-only pins.
(14) The stored requirement of no signal outside the light cone (conventions, "Gravity and the graviton"):
read its wording. Does the entity's Reading attribute to it more than it says (which cone, at which order)?
(15) Is the result worth an entity as it stands (a classification by covariance plus a named hypothesis), and
is its title a name and not a claim? Subject and tags right?

E3 (the unseen form at four modes).
(16) Clause (i), copies. The claim is for every number of copies m and every rational flag of the 4m modes
adapted to the split, flags that mix the copies included. Is the proof complete for all m (which property of
sector projectors does it use: bidegree, the balanced part)? Verify one case yourself at m = 2 with a flag that
mixes the two copies, by any exact route (a module of the algebra is fine if GA.py is too slow at sixteen
generators), and say how you did it.
(17) Clause (iii). The statement on conditions closed under affine combinations is elementary (a line meets
such a set in nothing, one point or everything). Is it worded as elementary, and are its three instances
right? Does the entity use it to claim more than it gives (for example that no stored premise can separate
states from non-states), and is any such claim labelled argued with its scope?
(18) Clauses (iv) and (v). Check alpha_g for a g of your own; check U_+- = 1 - z z^dagger (even, self-adjoint,
square 1), U E_0 U^dagger = Pi_+-, and the value (1 +- c)/16, by your own computation. Is "(c) non-negative on
u E u^dagger for every even unitary u and every atom of every flag" proved equivalent to |c| <= 1 in both
directions?
(19) The clause with the unit I_4 adjoined (Cl_Q(5,7), the modes (f_2 - I_4 f_1)/2 and (f_4 - I_4 f_3)/2):
is the construction stated in the conventions' terms (which unit, where it lives, what "adjoined" means), is
the identity -f_1f_2f_3f_4 = product of the two parities right, and is the weight (1 - c)/4 right? Is it clear
that this clause leaves the setting of rational scalars and of the split?
(20) The verdict. The registered criterion (RUN.md, K3.3) lets independence be claimed only from a list of
premises given by id and version, each checked on both models. Does the entity claim independence of (P)
anywhere, and if so within that criterion? It should say plainly: the two functionals agree on everything the
recording premise names (read as naming sectors), for every number of copies; they are separated by a flag
record after one even unitary that is not a product of vectors of the split; whether such a map counts as
available is not decided by any stored premise that the entity lists. Is that what it says at every level,
with the Reading labelled argued?
(21) Pins: synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block@1,
synthesis.signed-directions-and-the-integer-clifford-algebra@2, tower.ladder-pairs-satisfy-car-vectors@4. What
is used of each? Is Premise (P) only compared with (it is in `lineage.motivated_by`)?
(22) Should this be a new result or an amendment of the stored four-mode theorem of 14 December? (A different
conclusion is a new result; say if you see it otherwise.)

All three.
(23) House style: no em dashes; none of "honest", "honestly", "load-bearing", "clever"; no agent, run or
method names, no "kill condition" and no labels K1.1 to K3.4 or I1 to I3 in store text; macros only from
store/notation.yaml; title at most 90 characters; sentence-case headings; Q(v) for the square of a vector.
(24) Credit and provenance fields as RUN.md requires; no `assumes` edge; status proved only where every clause
labelled proved has a complete proof.
