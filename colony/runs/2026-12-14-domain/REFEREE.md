# Referee brief, run 2026-12-14-domain

LAB = /home/claude/zero-divisors (branch run/2026-12-14-domain). Read colony/BRIEF.md (role: referee) and the
sections "Request", "What the store already holds", "The six clauses", "Kill conditions", "Imports", "How results are filed in
this run", "Language rules" and "Standards" of this run's RUN.md, and store/conventions.md (sections "The
imaginary units" and "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-14-domain/findings/ or work/. Read the store directly (store/claims/<id>/): the
entities under review and what they cite.

For each entity: check every proof step and every pin at its version; past cone with the cone tool at
`limit` 5000 (its default limit truncates, so a default-limit cone is not a check): no postulate unless named
as a hypothesis, and list the postulates in each cone; run
the check (`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to verify/<your-name>/ and run it there with colony/runcheck.py);
recompute one key number or identity your own way in exact arithmetic (lib/GA.py, Fractions); hunt hidden
hypotheses, overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the
text, standard results presented as new, literature used as a premise without being a stored Fact, and any sentence that presents a stored result or a textbook statement as new, or that says the state premises are consolidated where they are not.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the
true weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other. Write colony/runs/2026-12-14-domain/verify/R1.md. No store edits, no
git state changes, no spawning, no full-store check, no killing processes. Reply in at most 20 lines: verdict
per entity with its fixes, and one overall sentence on whether the run's verdict "reduced, not derived" is the
right one.

## Entities
1. synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra
2. synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point

## Points to settle
(1) Novelty. For each clause of each entity: is it already a stored result under other words (read the
entities named in RUN.md "What the store already holds", and also the stored de Sitter static-patch theorem
of 9 December and clause (i) of synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-
einstein-scale, which that list missed), or the textbook statement (the forward tube as the domain of positive
two-planes of R^{2,4} with compactified Minkowski space as its distinguished boundary; the vacuum as the
zero-energy vector of a positive-energy representation and its invariance)? Does each level of the entity say
so? What is claimed as new, and does a search of the store confirm that?
(2) Entity 1, the correspondence. "Every positive two-plane of R^{2,4} is P_m = span(Re X(m), Im X(m)) for
exactly one forward point and its conjugate", the formula for the central rotation Z_m and its equivariance,
and "Z_m acts as -/+ I_7 on the incidence lines L(m), L(mbar)": check the proofs, the units (which of I_4,
I_5, I_6, I_7 acts and where; no two identified), and one rational tube point of your own.
(3) Entity 1, the boundary. The claim that as the point tends to the real slice only the radical of the limit
plane is the stored point X(x) and the plane itself depends on the direction of approach: check it, and check
that no level says more (for instance that "geometry is the boundary of the domain of states" as a theorem).
(4) Entity 1, the adjoint. "The adjoint of h_m is A -> Z_m Abar Z_m^{-1}, the blade inverse of the split
(P_m, P_m-perp), that is the adjoint of (P)": proved for Cl(2,4) only? Is the statement about the open
problems ("for Cl(2,4) the split sub-question of op.positivity-of-values is the tube-point question of
op.which-capacity, up to the component; not for mode algebras outside Cl(2,4)") stated at that strength at
every level? The stored splits result leaves "a positive definite form on one isotropic subspace": is the
comparison with the tube (a proper subfamily) right?
(5) The signs. The two authors disagree and you are the tie-break. One says: one bit by a proved or stored
chain (tube component = s_0 of an adapted complex structure = the flag bit on a conjugate pair = Z against -Z
= the orientation assumed in (N+) = the sign eta, the last link argued through the stored reading of I_4 as
-I_7), and one independent second sign (the orientation on P_m-perp, the family, I_6 against I_4). The other
says: three independent orientations (of Z, of I_4, of E = e_+e_-), two held by premises and one by
convention, shown by single-generator reflections giving all eight patterns. Decide by your own exact
computation how many independent signs there are, which stored premise or convention holds each, and whether
entity 1's wording is right. Is the argued clause of
synthesis.z-adapted-witt-flags-energy-sign-follows-the-flag-bit settled, in part, or not?
(6) Entity 1, the de Sitter clause. "At rho^2 = 12/Lambda, H Z_m = u I_Lambda = G_n + G_n' (the two stored
horizon translations), the compact generator of the static patch's so(1,2) with the static boost, and only at
that scale; a zero-energy vector of it in a representation of that so(1,2) alone is a ground state of both
horizon translations." Check the algebra at one Lambda of your own. Check the analysis: is a vector
differentiated that is not known to be smooth; is the lowest-weight argument complete; is positivity of the
generator a named hypothesis? Is this clause already the stored static-patch theorem?
(7) Entity 2. "With Z or -Z of nonnegative generator, a zero-energy vector of one central rotation is fixed by
all of Spin^+(2,4)"; "one vector is the vacuum of every Z_rho"; "no zero-energy vector exists on modules or
on the stored oscillator space". Check the proof (the decomposition of Z into two nilpotent conjugates, the
form argument, no use of a theorem that is not stored), its hypotheses (which representations: unitary,
strongly continuous, on what space), and that the conclusion "names no tube point" is stated at the strength
proved. Is it the textbook invariance of the vacuum, and labelled so?
(8) Overlap. Entity 1's de Sitter clause and entity 2 were written to avoid each other: do they still
duplicate or contradict? Should entity 1 pin entity 2, or the reverse?
(9) The ledger and the verdict. From the store, not from the authors: of the state-selecting postulates in
RUN.md's Request, which would follow from one premise "the state is the vacuum of a tube point", on which
fields? The authors count two of ten carried (both already stored consequences), against seven or eight
untouched or independent. Give your own count in one table. Is "(R_Lambda) does not follow from the tube
point in the form its dependants use" right: look at the three entities that pin (R_Lambda).
(10) Past cones at limit 5000 for both entities: postulates named in the entity if any enter.
(11) Language: real geometric algebra throughout, no bare imaginary unit, units never identified, Gauge Theory
Gravity wording, no em dashes, none of the words "honest", "honestly", "load-bearing", no agent, run or method
names in store text, titles at most 90 characters, the transport ledger stated.
