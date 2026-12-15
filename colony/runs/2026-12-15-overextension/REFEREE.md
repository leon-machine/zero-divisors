# Referee brief, run 2026-12-15-overextension

LAB = /home/claude/zero-divisors (branch run/2026-12-15-overextension). Read colony/BRIEF.md (role: referee) and
the sections "Request", "Pre-test", "What the store already holds", "Prior art", "The six clauses", "Kill
conditions", "Imports", "How results are filed in this run", "Language rules" and "Standards" of this run's
RUN.md. You are blind: do NOT read colony/runs/2026-12-15-overextension/findings/ or work/. Read the store
directly (store/claims/<id>/, store/objects/, notes): the entities under review and what they cite.

For each entity: check every proof step and every pin at its version; past cone with the cone tool at
`limit` 5000 (its default limit truncates, so a default-limit cone is not a check): no postulate unless named
as a hypothesis, and list the postulates in each cone; run the check
(`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to colony/runs/2026-12-15-overextension/verify/R1/ and run it there
with colony/runcheck.py); recompute one key number or identity your own way in exact arithmetic (lib/GA.py,
Fractions); hunt hidden hypotheses, overclaiming at any level (title, one-liner, lay, technical, formal),
labels stronger than the text, standard results presented as new, literature used as a premise without being
a stored Fact, and any sentence that presents a stored result or a textbook statement as new, or that says the
transport principle explains, derives or predicts the BKL map where the text only relabels it.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the
true weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other. Write colony/runs/2026-12-15-overextension/verify/R1.md. No store edits,
no git state changes, no spawning, no full-store check, no killing processes. Reply in at most 20 lines:
verdict per entity with its fixes, and one overall sentence on whether the run's verdict (below) is right.

## Entities
1. synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal
2. synthesis.dewitt-form-on-integer-logarithmic-scales-modulo-2-is-the-blade-form

## The run's provisional verdict
Negative. The registered idea ("the transport as over-extension": one statement read over the reals, the
integers and the bits) does not hold as a principle. What holds is a dictionary in known mathematics: the
stored BKL law, with the relabellings of the axes, is the group of integer fractional linear maps of u; the
Kasner parametrisation is the stored point embedding of a line; the integers are an input (a scale and a
lattice are chosen, and the lattice is not the integer Clifford algebra of the foundation); the match modulo 2
is a general identity that uses no wall; nothing reaches the Einstein clauses.

## Points to settle
(1) Novelty, clause by clause, for both entities. Is each clause already stored under other words? Read at
least synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue (the form G on the logarithmic scales,
the reflection in a wall, the law), synthesis.bkl-bounces-no-framewise-invariant (Euclid's algorithm on
rational u, no continuous invariant), synthesis.bkl-bounce-invariant-holonomy-and-bound,
synthesis.kasner-curvature-wall-is-negative-weight-helicity, the primer and transport notes on the conformal
model of the real line (search the notes for "oldest" and "projective line"), obj.std-algebra.conformal-algebra,
note.transport.setting-totality-transported-reciprocal, synthesis.set-and-clear-of-a-bit-generate-the-hyperbolic-plane,
synthesis.integer-clifford-algebras-contain-no-switch, synthesis.blade-square-signs-f2-quadratic-form and
synthesis.signed-directions-and-the-integer-clifford-algebra. Does every level of each entity say what is
stored, what is textbook, and what is new to the store? Does a search of the store confirm each claim of
novelty?
(2) Entity 1, the group. "The three axes are null with equal products and are the Taub points"; "a bounce is
the versor action of an integer vector a_l"; "bounces alone generate a group that is trivial modulo 2"; "with
the relabellings of the axes the group is all fractional linear maps of u with integer coefficients and
determinant +-1, acting faithfully". Check the proofs and one rational u of your own. The exchanges of axes
are relabellings in the stored homogeneous class, not bounces: does any level (title, id, one-liner, lay) call
the whole group a group of bounces or of the dynamics?
(3) Entity 1, the line. "p(u) is the stored point embedding with n_0 = t_2, n_inf = 2 t_3"; the bounce as the
reflection of the base line; the exchange of two axes as the stored reciprocal u -> 1/u; an epoch as a unit
null rotation; the end of an era as that rotation followed by the transported reciprocal; the fixed points of
the reciprocal. Check in the stored conventions with your own numbers. Translation and reciprocal exist only
after the ordering convention on the weights: is that said? Is the statement presented at every level as a
dictionary entry, with the remark that every parametrisation of degree 2 of every conic is a point embedding
and that the store already holds the transport of a line as a classical remark?
(4) The scale. The entity uses a form that is half of (or minus a multiple of) the stored form G. With the
stored G is the stored reciprocal u -> 1/(2u), of order 4 with the exchange and outside the group? Check by
your own computation. Is the choice of scale stated as a choice, with what fixes it, at every level?
(5) Entity 1, the integers. "At least four integral completions of the era's lattice of least determinant, two
of them odd"; "the two axes that do not bounce are a set-and-clear switch, so by the stored theorem the ring
they generate has no homomorphism to any integer Clifford algebra Cl_Z(p,q)"; "the lattice of an orthonormal
frame has index 2 and is not preserved by the step of an epoch". Check each: exact statement, proof, and that
the stored no-switch theorem is applied with its hypotheses. Is the conclusion ("the integers of the match
are not the integers of premise (F3)") stated at the strength proved?
(6) Entity 1, the orbits. Is the proof that two irrational parameters share an orbit exactly when their
continued fractions share a tail complete as written, or does it lean on Serret's theorem from memory? Is the
converse for quadratic irrationals (Lagrange) cited as prior art and not used as a premise? Is every statement
about a sequence of bounces made under a named hypothesis that the approach follows the law at each bounce
(the store derives one bounce)?
(7) Entity 2. The identity G(x,x) = -2 e_2(x) on integer vectors; the map from classes modulo 2 to blades and
its compatibility with the reflections ("reflection = conjugation by 1 + e_R"): check for d = 3 by your own
computation and the proof for general d. The limits stated: the form does not tell Cl(3,0) from Cl(1,2), is
not the form of Cl(2,1), changes with the lattice, and uses no wall. Is the hypothesis (W_d) named wherever a
statement for d >= 4 depends on a wall form? The entity's prior-art attributions are from memory: say which
are safe to keep as "from memory" and which should be cut because they assert specifics nobody here has read.
Does any level present the identity as a link to premises (F1), (F2)?
(8) Overlap. Clause (iii)(b) of entity 1 and clause (iii) of entity 2 both say the bounce is the identity
modulo 2. Which entity should keep it; should one pin the other? Any other duplication or contradiction
(normalisation of the form, names of the space, orientation of u)?
(9) Past cones at limit 5000 for both entities: postulates named in the entity if any enter.
(10) Transport ledger: each entity states transport-essential, convenient or absent with a reason. Is
"convenient" for entity 1 right, or is it "absent" (the transport's trigger, an isotropic vector, is missing
on a definite line)?
(11) Language: real geometric algebra throughout, Gauge Theory Gravity wording, no em dashes, none of the
words "honest", "honestly", "load-bearing", no agent, run or method names, Q(v) for the square of a vector,
title at most 90 characters and a name not a statement; entity 1's id no longer matches its title: does it
matter for the store's rules?
(12) The verdict. From the store, not from the authors: is "negative; a dictionary in known mathematics; the
integers are an input; nothing reaches the Einstein clauses" the right verdict, or is something understated or
overstated? In particular: is there anything in the two entities that changes the record of
op.generic-weighted-limit, and what exactly?
