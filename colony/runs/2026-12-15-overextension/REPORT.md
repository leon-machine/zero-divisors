# Report, run 2026-12-15-overextension

Request (Leon, 15 December 2026): a fresh attack on consolidating principles, taking the failed approaches
into account, with recent research and the chain from the bit to number; of the ideas reported back, the
first, "the transport as over-extension", to be registered with its kill conditions and run to a pull request.
Problem served: op.generic-weighted-limit.
Method: a survey of the store and of recent literature and an exact pre-test, all disclosed in RUN.md; six
clauses and five kill conditions committed before the attack round (commit 1dfe6e3f); one constructive and one
adversarial attacker (Claude Fable 5.2); one blind referee (Claude Opus 5.5); one fix round; gates rerun
centrally.

## Verdict
Negative. "The transport as over-extension" is not a principle of the series. What holds is a dictionary in
known mathematics, written in the store's terms: the stored BKL law together with the relabellings of the
axes is the group of integer fractional linear maps of u, and the stored Kasner parametrisation p(u) is the
stored point embedding of a line. The three readings that were to make it one statement do not hold:
- Reals (the transport). The completion theorem returns whatever space it is given, and every parametrisation
  of degree 2 of every conic is a point embedding. A definite line has no isotropic vector, so the case the
  transport exists to treat does not arise; only the classical 1/0 at the origin is repaired, which the store
  already holds and calls classical. The part of the era map that the model calls "the transported
  reciprocal" is an exchange of two axes, a relabelling: it carries no dynamics.
- Integers. They come from the three axes (the Taub lines fix the lattice up to scale), not from the
  transport and not from premise (F3): the lattice of the axes is not the lattice of an orthonormal frame
  (index 2, and the step of an epoch does not preserve that one), and its ring is not an integer Clifford
  algebra (it contains Cl_Z(2,1) with index 16 and contains a switch, which no integer Clifford algebra does).
- Bits. The agreement modulo 2 with the blade form of Cl(3,0) is the identity "half the DeWitt form is minus
  the second elementary symmetric function", true on Z^d in every dimension with no wall named; it does not
  tell Cl(3,0) from Cl(1,2), and the bounce itself is the identity modulo 2.
Three of five kill conditions fired; the two that did not fire as registered are empty in substance. Nothing
reaches the Einstein clauses, positivity, Premise (TT) or the number N.

## Corrections to what the orchestrator said when proposing the idea
- "The store does not hold it." It held most of it. The form on the logarithmic scales, "a wall reflects in
  its hyperplane" and the law as that reflection are in
  synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue; Euclid's algorithm on rational u and "no
  continuous invariant" are in synthesis.bkl-bounces-no-framewise-invariant; the transport of the real line,
  with the remark that it is the nineteenth-century projective resolution of 1/0, is in the primer and
  transport notes. The survey searched for Weyl groups, root lattices and continued fractions by name and
  missed the same content under "wall", "reflection" and "projective line". Third run in a row with this
  fault; the registration listed the wall entity to be read but did not read it.
- "The bounces generate PGL_2(Z)." Only one kind of generator is a bounce. In the stored homogeneous diagonal
  class the exchanges of axes carry no potential; they are relabellings. The three curvature bounces alone
  generate the subgroup of maps congruent to the identity modulo 2, which contains neither u -> u - 1 nor
  u -> 1/u. Translation and reciprocal exist only after the convention that orders the weights.
- "Rule 1 applied once to a bit." The lattice <2> plus a hyperbolic plane is the lattice of the three axes;
  nothing in the transport produces it. Which wall normalisation (the stored Maxwell wall on the same
  hyperplane gives another lattice, odd after scaling), which reflections count, and which integer hyperbolic
  plane (the set-and-clear plane, not the plane of the foundation's integer algebra) are choices of what is
  read on it. The referee corrected the attackers too: the scale of the form is not a choice (the dictionary
  holds for every multiple of the form with a rescaled frame); the choice is the dilation of the model's
  frame.
- "Modulo 2 it is the algebra of space", and the table of spinor types for D = 4 to 11 in the pre-test. The
  table is the blade form of Cl(d,0) read off Z^d by a general identity. It carries no information about
  walls, and for d >= 4 it stands only under the hypothesis (W_d), from memory.
- "Possibly a route to Einstein's equations." No. The nearest thing found (in the family
  sum x_i^2 - lambda (sum x_i)^2 the composite of a bounce and an exchange is unipotent exactly at
  lambda = 1) is a consequence of Einstein's kinetic term, not a route to it. Computed, not filed.
- Clause (C), the one the orchestrator most wanted tested ("integer translations and the transported
  reciprocal: Euclid's algorithm in the series' words"). True as an identity and filed as a dictionary entry.
  It explains nothing: see "Reals" above.

## What is filed (two new entities, both proved, both SOUND WITH FIXES by the blind referee, fixes applied)
1. synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model. For the
   stored law (its iteration along an approach being a hypothesis): the three axes are null with
   t_l t_m + t_m t_l = -1 for Q = -C and are the Taub points; a bounce is the versor action of the integer
   vector a_l = t_l - t_m - t_n; bounces alone are trivial modulo 2; bounces and relabellings generate all
   integer fractional linear maps of u of determinant +-1, faithfully; p(u) is the stored point embedding with
   n_0 = t_2, n_inf = 2 t_3, in which an epoch is a unit null rotation and the end of an era is that rotation
   followed by the stored reciprocal (a relabelling); two axes are a switch, with the index statements above;
   the era lattice has several integral completions; on unordered epochs with u > 1 the invariants of the law
   are exactly the functions on the orbits: the rational parameters are the orbit of the Taub points (stored),
   irrational ones share an orbit exactly when their continued fractions share a tail (Serret's theorem,
   proved here from the generators), and a periodic approach is fixed by an element of infinite order with a
   unit as eigenvalue. Labelled as known mathematics in the store's terms; transport-convenient.
2. synthesis.dewitt-form-on-integer-logarithmic-scales-modulo-2-is-the-blade-form. The identity behind the
   pre-test's match, with its limits stated in the entity: every dimension, no wall, not a signature, lost on
   the sublattices of the curvature vectors and of an orthonormal frame; the table for d = 3 to 10 under
   (W_d). Transport-absent. It pins entity 1 for the shared fact that the bounce is the identity modulo 2.
Both are bridge statements. Whether the store wants them is decision 2 below.

## Kill conditions
K1 (analogy only): NOT fired as registered; empty in substance. (B) and (C) are instances of the stored
   completion theorem and point embedding with every hypothesis met, and both hold for any conic and any null
   hyperplane.
K2 (the null step): FIRED. The integers are an input: the era lattice has several integral completions, and
   the lattice that carries the law is that of the axes, not that of the foundation's integer algebra.
K3 (stored or textbook): FIRED. Four pieces were already stored; the rest is textbook (the triangle group,
   Serret, Lagrange, the sign on an even lattice: all from memory). The one use of a stored theorem that is
   not a relabelling is the no-switch theorem, and it gives an obstruction.
K4 (modulo 2): NOT fired as registered: a canonical map compatible with the reflections exists (a vector goes
   to the blade of its odd coordinates; a reflection acts as conjugation by 1 + e_R). Empty in substance: the
   identity uses no wall.
K5 (Einstein): FIRED.

## What this means for the search for consolidating principles
Three have now been run (the mass shell as a zero divisor; the domain of states; the transport as
over-extension) and all three are negative, with one pattern: the structure was real, was known to physics
or mathematics, and was largely stored already; the transport entered as a way of writing it, never as the
reason for it. Each time the proposal came from matching a shape (a null cone, a hyperbolic plane, a form
over F_2) and not from a stored open problem's missing step. The by-products below came from the adversarial
side each time.
Recommendation: stop proposing principles from shape. Either work the open problems' own next steps (the
daily campaign's ranked threads), or test an idea first by the cheapest adversarial question, "what does the
transport do here that the standard account does not", before anything is registered.

## By-products worth keeping
- A test for any later claim made "over the integers of (F3)": the set-and-clear plane and the plane of the
  foundation's integer algebra give different lattices (index 2) and different reflection groups; the unit
  translation preserves only the first.
- One sentence for the record of op.generic-weighted-limit (the referee's wording, verify/R1.md section 12):
  under the law, the data a billiard-invariant statement may depend on are the orbits; for unordered
  irrational epochs, the tail of the continued fraction of u. Not a limit theorem; status stays partial.
- "The approach follows the law at each bounce" is a hypothesis in every stored BKL result (the store derives
  one Bianchi II bounce) and is nowhere a named hypothesis.
- Two store-wide gaps the referee found: synthesis.bkl-bounces-no-framewise-invariant has the indifference
  premise in its past cone through a remark and does not name it; and the build's derived transport ledger
  says "essential" for both new entities (any entity pinning an essential premise) where their texts,
  correctly by the conventions, say convenient and absent.
- Computed, not filed: the two-epoch era map on the lattice orthogonal to its axis is the stored Pell step
  (X, Y) -> (3X + 4Y, 2X + 3Y); forced by arithmetic (the same unit), no content.

## Decisions for Leon (none applied; draft texts in findings/ and verify/R1.md)
1. Record the principle as negative (both attackers and the referee).
2. Accept the two bridge entities, accept only the first, or keep both as findings only. The first carries
   the sentence for the open-problem record; the second exists to stop the modulo 2 match being proposed again.
3. Add the referee's sentence to the "known" section of op.generic-weighted-limit, or not.
4. Make "the approach follows the law at each bounce" one named hypothesis across the stored BKL results.
5. Name the indifference premise in synthesis.bkl-bounces-no-framewise-invariant, or cut the remark that
   brings it in.
6. The derived transport ledger against the entities' own ledger sentences: change the rule in tp/derive.py,
   add an override field, or leave it.
7. Adopt Q = -C on the space of logarithmic scales (the stored form is G = 2Q) as a convention, or leave both.
8. Whether the other two ideas reported on 15 December (entropies as logarithms of units; values on codes)
   are worth a run after this. On the evidence of three runs the orchestrator's recommendation is no for the
   first (it is a dictionary by construction) and a small, adversarial-first test for the second.

## Gates
Both entities: tp.lint 0 errors 0 warnings; tp.checkone 7 of 7 and 5 of 5; tp.mutants no function flagged
weak; check4 0 errors (gates/final-E1.log, final-E2.log). Whole store, layers 1 to 3 with the new entities:
0 errors, 0 warnings. Build: 2565 entities, 0 errors; both effective status proved, holding given the
indifference premise through the cone described above (148 and 168 entities). Unit tests: 468 run, OK. Layer 4
store-wide is left to CI on the pull request. Referee: verify/R1.md; both checks rerun, four perturbations
caught, one counterexample found to a clause as first written (the scale), fixed.
About 1.2M subagent tokens (attackers 0.46M and 0.47M with their fix rounds, referee 0.25M).

## Literature (prior art only, never a premise)
Read in part by the orchestrator before registration: Damour, Henneaux, Nicolai, Class. Quantum Grav. 20
(2003) R145 (the supermetric, eq. 3.15; wall forms not reached); Feingold, Kleinschmidt, Nicolai, J. Algebra
322 (2009) 1295 (an erratum exists, not read); Hainke, Koehl, Levy, Muenster J. Math. 8 (2015) 181
(introduction); Hartnoll, Yang, JHEP 07 (2025) 281 (sections 1 to 3). From memory, by the attackers: Misner
and Chitre on the minisuperspace billiard; the (2, 3, infinity) triangle group; Serret; Lagrange; Frenkel and
Kac on the sign on an even lattice. The run makes no claim about wavefunctions, automorphic forms or
L-functions.
