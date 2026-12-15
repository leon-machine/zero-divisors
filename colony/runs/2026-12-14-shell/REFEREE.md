# Referee brief, run 2026-12-14-shell

LAB = /home/claude/zero-divisors (branch run/2026-12-14-shell). Read colony/BRIEF.md (role: referee) and the
sections "Request", "Computed before this registration", "The five clauses", "Kill conditions", "Work not on main", "Imports", "How results are filed in
this run", "Language rules" and "Standards" of this run's RUN.md, and store/conventions.md (sections "The
imaginary units" and "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-14-shell/findings/ or work/. Read the store directly (store/claims/<id>/): the
entities under review and what they cite.

For each entity: check every proof step and every pin at its version; past cone with the cone tool at
`limit` 5000 (its default limit truncates, so a default-limit cone is not a check): no postulate unless named
as a hypothesis, and Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions) in no cone; run
the check (`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to verify/<your-name>/ and run it there with colony/runcheck.py);
recompute one key number or identity your own way in exact arithmetic (lib/GA.py, Fractions); hunt hidden
hypotheses, overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the
text, standard results presented as new, literature used as a premise without being a stored Fact, and any
sentence that says or implies that (TT) is DERIVED where the text only reduces it, and any sentence that presents textbook physics as new or that says the transport or its completion does work here which it does not do.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the
true weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other. Write colony/runs/2026-12-14-shell/verify/R1.md. No store edits, no
git state changes, no spawning, no full-store check, no killing processes. Reply in at most 20 lines: verdict
per entity with its fixes, and one overall sentence on whether the run's verdict "reduced, not derived" is the
right one.

## Entities
1. synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line
2. synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator
3. synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
In the points below "the pair" is entity 2, and the counter-models and the positive clause of points (7), (8)
are entity 3.

## Points to settle
(1) Novelty and the ledger. For each entity: which clauses are textbook physics (Dirac's energy projectors,
Wigner's little groups, the two-spinor and spinor-helicity forms, Penrose's massless fields as spinor powers,
the conformal covariance of massless free fields, Weinberg's gauge shift)? Does the title, one-liner and lay
level say so, and is the entity labelled transport-absent or transport-convenient with the reason? What does
it claim as new in the store, and is that claim true: search the store for an earlier statement of it.
(2) Entity 1, the type. Is "type N at m = 0, type P at m > 0" a correct use of the STORED definitions
(obj.transport.obstruction-types, transport.no-fourth-rule), with the module stated? Is the dependence on the
presentation (for instance Cl(1,3) as the even subalgebra of Cl(1,4), where the massive shell becomes a null
cone) stated in the formal clause and not only in a remark? Does any level say or imply that the completion
Cl(2,4) resolves anything in momentum space?
(3) Entity 1, the module of each field. The Dirac field in the even form has its mass term as a right
multiplication (conventions: D psi I sigma_3 = m psi e_0). Is the symbol stated in a module where it is a
one-sided multiplication, and is the passage between the ideal form and the even form proved or assumed?
(4) Entity 1, the powers. The photon line and the curvature line as second and fourth powers of the line of
vacua of k: which bilinear construction, covariant under what; which unit acts (left I_4, right I_4, I sigma_3)
and are two units identified anywhere, against the conventions' rule; is a chosen half of the kernel needed
and stated; both helicities; restricted to m = 0. Recompute the square of one vacuum element at a rational
null k of your own and compare with the stored photon line.
(5) Entity 1, the dictionary with one-relation.spacetime-manifold-vacuum-lines: theorem or figure of speech?
It must be labelled a reading if it is one.
(6) Entity 2, the pair. Any clause on what the Witt pair (k, k*) or the completion supplies for mode
operators: is "no number-valued commutator" proved in the generality stated (which algebra, which class of
elements), or only shown in examples? Check the trace identity h tr(NM) = tr(W[M,N]) if it appears: its
hypotheses, and one instance of your own.
(7) Entity 3, the counter-models: "x A x / Q^p on grade r in dimension n has zero gradient exactly when
n = 2r and p = r + 1". Check the proof and one case of your own (a dimension and grade not in the check).
Is the conclusion drawn from it (the sentence about massless fields needing the hyperbolic plane is a
reading and false as an implication) stated at the strength the counter-models support?
(8) Entity 3, the positive clause: the reciprocal on points acts on every solution of the massless spinor,
Maxwell and free first-order curvature equations with weights 2, 3, 5, and a mass m goes to -m/Q(x). Proved
for every solution or for a class (polynomial, plane wave)? Is this the classical conformal inversion
(Kelvin transform) restated, and labelled so? Does it "extend clause (viii)" of the stored curvature theorem
as claimed, and is that a maintainer decision rather than something the entity asserts about the stored one?
(9) Past cones at limit 5000: Premise (TT) in none; postulates that enter through unused clauses of pinned
theorems are named in the entity.
(10) Across the entities: duplicates, contradictions, pins of each other at the right version.
(11) Language: real geometric algebra throughout, no bare imaginary unit, no two-spinor indices outside a
labelled parenthetical, Gauge Theory Gravity wording, no em dashes, none of the words "honest", "honestly",
"load-bearing", no agent, run or method names in store text, titles at most 90 characters, the transport
ledger stated.
(12) Entity 1 states a closed form k R_k[h](B) = -Ric(B . k) at every k, and that on the cone k R_k[h] = 0
allows Ric = lambda k (k .), one dimension more than the free fields. Check both by your own computation and
say whether they agree with the stored curvature theorem and the stored first-order theorem, or correct them.
(13) The store already holds rungs.fact-null-momenta-invite-one-rung. Do the new entities cite it where they
say what is new, and is the request's phrase "never to momenta" contradicted anywhere in their text?
