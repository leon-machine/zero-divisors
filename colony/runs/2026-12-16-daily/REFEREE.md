# Referee brief, run 2026-12-16-daily

LAB = /home/claude/zero-divisors (branch run/2026-12-16-daily). Read colony/BRIEF.md (role: referee) and the
sections "Request", "The three ideas, and why these", "Kill conditions", "Not in scope", "How results are filed
in this run", "Language rules" and "Standards" of this run's RUN.md, and the graph's conventions
(`python3 colony/labcli.py conventions '{}'`; sections "The model", "Notation", "The language: geometric
algebra", "The imaginary units", "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-16-daily/findings/ or work/. Read the store directly (store/claims/<id>/: entity.md,
proof-main.tex, check.py, coverage.yaml): the entities under review and what they cite, at the pinned versions.

Two referees work in parallel: R1 has E1 and E2, R2 has E3 and E4. Your name (R1 or R2) and your entities are
in the message that started you. Write only in colony/runs/2026-12-16-daily/verify/<your name>/ and
colony/runs/2026-12-16-daily/verify/<your name>.md.

For each entity: check every proof step and every pin at its version (does the cited premise say what is used
of it?); past cone with the cone tool at `limit` 5000, read by id and not by status (restated Facts carry the
status proved; a default-limit cone truncates and is not a check): list the postulates in the cone, say through
which pin each enters and whether the result needs that pin as a premise or only compares with it, and say
whether Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions), Premise (P)
(synthesis.premise-positivity-of-values) or Premise (KF) (synthesis.krein-form-premise-indefinite-inner-
product-for-gauge-fields) is in the cone; read the orchestrator's gate logs
(colony/runs/2026-12-16-daily/gates/r1-lint-E<n>.log, r1-checkone-E<n>.log and r1-check4-E<n>.log; they are
complete when gates/r1-round.done exists) instead of rerunning check4; run the check
(`flock /tmp/gate-<0 for R1, 1 for R2>.lock python -m tp.checkone <id> --store store`) and break it with at
least two targeted perturbations of your own (copy check.py to your verify folder and run it there with
`python3 colony/runcheck.py <path>/check.py`); recompute one key number or identity per entity by your own
route in exact arithmetic (lib/GA.py, Fractions; scripts in your verify folder); hunt hidden hypotheses,
overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the text (proved
where only computed or argued), standard results presented as new, literature used as a premise without being
a stored Fact, statements attributed to a paper that the paper does not make (you may look a paper up with
WebSearch or WebFetch; ar5iv links work; do not make a point depend on opening a paper), tensor-index, matrix
or bare-imaginary-unit arguments where the algebra should do the work, "curved spacetime" language in place of
gauge fields on flat spacetime, and any sentence that says or implies that a premise is DERIVED, a hypothesis
CONSTRUCTED or a premise INDEPENDENT where the text only reduces, relocates or conditions it.

Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other or a stored result. No store edits, no git state changes, no spawning of
agents, no full-store check, no killing processes (a whole-store check by the orchestrator is running: leave it
alone, and keep your computations short and niced). Reply in at most 25 lines: verdict per entity with its
fixes, and for each idea one sentence on whether the entity's own verdict is the right one.

## Entities
E1. synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature
    (idea I1, problem op.gravitational-field-at-null-momentum) [R1]
E2. synthesis.dirac-line-one-loop-logarithms-at-gauge-parameter-one-and-the-contracted-vertex-identity
    (idea I2, problem op.qft-non-abelian-gauge-fields) [R1]
E3. synthesis.stored-contact-term-with-the-unit-generates-every-even-unitary-map-of-four-modes
    (idea I3, problem op.positivity-of-values) [R2]
E4. synthesis.stored-record-coupling-and-mode-phase-flows-against-the-unseen-form-at-four-modes
    (idea I3, problem op.positivity-of-values) [R2]

## Points to settle
E1 (the storey's helicity modules and the tube-point levels). This entity claims the most of the four: three of
the four hypotheses (H1) to (H4) of the stored theorem of 15 December "proved for every level", and (H3)
"computed". Treat each as a separate theorem.
(1) (H1), no proper submodule. The proof is by an identity of Euler type (the sum of raising times lowering
elements equals a product of number elements). Is the identity proved as stated, for every helicity and level,
and does the conclusion (the common kernel of the lowering elements is the lowest level; hence no proper
submodule) follow without a positive form? State exactly which scalars and which algebra act (the real fifteen
generators with a unit, sixteen generators, or the complexified algebra). Recompute the identity on a
polynomial of your own at helicity 2, level 2. Does the lowest level have dimension five at energy 3 for both
helicity-two modules?
(2) The test must be able to fail: the check says that the same test finds the submodules of reducible modules.
Verify one reducible case by your own computation.
(3) The uniqueness lemma ("a module generated by its lowest level with no proper submodule is unique"): is it
proved, for which category of modules, and over which scalars? Does the identification of the storey's modules
with the spaces V_t presuppose the identification of units that (H3) is said to compute (the unit carried by
the isomorphism against units identified beforehand)?
(4) (H2), generation of the polynomial solutions from the constants at every degree: is the argument valid for
every degree, or a computation to a finite degree with an inference? The entity says the stored count
(n+1)(n+5) "now holds for all n": is that proved here, and is it a statement the stored theorem of 15 December
left computed for n <= 5? Recompute one degree by an exact rank of your own.
(5) (H4), positivity of the invariant form on every level. The entity says the form is "the Fock form of that
model, positive by construction on polynomials". Is the Fock form invariant for the real conformal algebra in
the sense the stored theorem of 15 December needs (the same form as its clause (v), up to the constant), and is
positivity on every level then proved, or is it positivity of a different form? This is the unitarity of the
massless modules, a standard theorem: is it labelled standard, with the literature flagged as from memory, and
is anything used that is not proved inside the entity or pinned? Recompute the level-two signature (42, 0, 58)
or the level-one signature (24, 0, 16) by your own route.
(6) (H3), the dictionary and the sign: "storey charge +2 is V_{-I_4}", "-I_7 goes to +-I_4 on V_{+-I_4}". The
registered test K1.4 asks whether the sign is decided by anything stored or only relative to conventions. Does
the entity say plainly that the sign is relative to stated conventions (the orientation in which I_6 acts as
+I_7, the helicity convention of the curvature theorem, the polarisation), that a stored symmetry exchanges the
two assignments, and that no explicit map from states to fields is constructed? Is "computed" the right label,
and is any statement about stored entities (hawking.helicity-lift-joints-itemised, field-theory.orientation-
relocated, synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality) accurate at the versions
read? Two different units are never identified (conventions): is that kept?
(7) The verdict and the title. Title: "Storey helicity modules are the tube-point levels: one-particle part of
(SQ), not (H5)". The registered criterion (RUN.md, K1.6): title and one-liner say that (SQ) is reduced to the
hypotheses that remain, named, and must not say that (SQ) is constructed or that (AF) or (TT) is derived. The
one-liner lists three things not shown (completeness of the two spaces among the regular solutions, the ratio
of the two constants, the match with the form of (AF)). Is "are the tube-point levels" a claim of an
isomorphism that the entity proves (by the lemma), and is the title right given the three items? Propose the
exact title if not.
(8) Pins. synthesis.attachment-conformal-energy-is-generated-by-z@5 brings hawking.joint-j3-s-wave-reduction
and singularity.q-joint-quasi-freeness-s-wave into the past cone; the two curvature pins bring Premise (KF) and
others. For each pin: which stated facts does a proved clause use? Could the storey side be pinned to
field-theory.twistor-attachment@6 instead (a smaller cone), or made self-contained, without losing a fact the
proof uses? Give a ruling the fixer can apply: keep, replace (by what), or move to lineage.motivated_by.
(9) The transport label "transport-convenient": justified, or transport-absent?
(10) Overlap with the stored theorem of 15 December (synthesis.conformal-action-on-the-free-first-order-
curvature-and-the-energy-levels-of-a-tube-point@1): is this a new result or should it be an amendment of that
one? (That entity is in the open pull request #90 at version 1; a different or stronger conclusion is a new
result.)

E2 (the Dirac line at one loop).
(11) Hypothesis (RD), "the covariant one-loop rules at gauge parameter one extended to a Dirac line": is it
stated completely in the formal statement (the lines, the vertices, the signs, the unit and where it stands on
a massive line by the conventions' paragraph "Where the unit stands", the definition of "logarithm" as the
stored result of 9 December defines it)? Is it clearly a hypothesis and not derived?
(12) Recompute by your own route in exact arithmetic: the contraction identities used (sum over a of
e^a X e_a by grade), the averages, F_2 = C_F on the momentum term, 4 C_F on the mass term, the abelian part
(C_F - C/2) and the part with the three-quantum vertex (3/2) C of FV. Check the sign and normalisation against
the stored values Gh_2 = -1/2 C, GhV = 1/2 C, V_3 - G_2 = C at the pinned version, and the abelian limit
against the stored electrodynamics entities named in lineage. Is "FV - F_2 = C for every matter module and
mass" proved, and what exactly is the role of the mass?
(13) Clause on the running coefficient b = -11/3 C + 4/3 T "read from the Dirac vertex": labelled computed with
the reading argued. Does it use G_2 from the pinned result, and is it worded as a consistency statement and
not as a new derivation of b?
(14) The contracted vertex identity (the entity's last clause): "the vertex integrand contracted with its
momentum is, exactly and with the mass, a sum of differences of self-energy integrands, the tree vertex times
C/(Q(l)Q(l - k)), and a term that vanishes on the mass shell". Verify the identity at a rational point of your
own for both diagrams (the one with two Dirac lines and the one with the three-quantum vertex). What is the
last term, and is "vanishes on the mass shell" exact? Is it said that the last two terms are NOT identified
with one-loop functions of a ghost and a Dirac line (the entity says this is not treated), so that no
Slavnov-Taylor identity beyond the logarithms and this integrand identity is claimed (RUN.md, K2.5)?
(15) The pin synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-
tree-level@1: what is used of it, and what does it bring into the cone? Premise (KF) is in lineage: does any
proved clause need it?
(16) Standard physics: is it labelled so at every level (textbook values from memory, not read in session),
transport-absent, with the title a name and not a claim? Any matrix-trace or index argument where the Clifford
product should do the work?

E3 (the stored contact term with the unit) and E4 (the stored record coupling and mode phase flows).
(17) Both. Are these two entities one result or two? They share the setting (the functionals
x -> <(1 + c f1f2f3f4) x>_0 of the stored theorems of 14 and 15 December), hypothesis (W) and the verdict
("positivity reduced to named hypotheses, not derived"). Say whether they should stay separate (different
generators: a stored interaction of the field theory with the unit; the store's model coupling of a record
over the rationals) or be merged into one, and whether (W) is worded identically in both. If they stay
separate, each must cite the other only in lineage and must not restate the other's clauses.
(18) E3, the generator. "The exchange part of the stored contact term is m X with m = 3/20 + (1/5) I_4 the
stored scattering amplitude", at "the first configuration of the stored check of the contact term". Read
field-theory.contact-interactions-tower@4 and its check: is the element used here the stored term, at a
configuration the stored entity has? Is the dependence on one configuration stated at every level that quotes
numbers (the one-liner quotes m and the ranks 127 and 26 of 36)? Verify m and one nested commutator by your own
computation. Which unit is used and where does it act (rule U1: I_4 commutes with tower-plane elements)? Is it
said plainly that over the rational scalars the contact term generates no map?
(19) E3, the rank. "The Lie algebra generated by the term and the twelve bivectors of the split has dimension
127, everything that acts on the even subalgebra." State what "everything" is (which real Lie algebra, of what
dimension, acting on which space) and whether 127 is that dimension. Recompute the rank or a lower bound by
your own exact route if feasible in a few minutes; otherwise check the check's method and say what it proves.
"26 of 36 with the phase flows alone": what are the 36, and is the statement that the surviving cone there is
not the cone of states proved or computed?
(20) E3 and E4, from rank to positivity. Both say positivity on the even subalgebra follows from the rank under
their hypotheses, labelled argued. Is the argument complete as an argument (a connected group generated by the
exponentials, transitivity on the rank-one projectors of each block, weights non-negative on all of them
implies a positive functional on each block), and is it labelled argued at every level, title included? E3's
title says "positivity reduced to (W), (D)": is that within the criterion K3.3 of RUN.md (named hypotheses in
title or one-liner, no claim of derivation, no independence statement)?
(21) E4, clause (i). "The store's own model record coupling U = off_1 + on_1 R (the stored theorem on records
of unbounded length, version 1, written by hand there)". Read synthesis.records-of-unbounded-length-on-the-
tower-interference-factor-and-limit@1: is the coupling used here the stored one, on the modes as stored? That
entity has Premise (P) in its past cone and is in lineage only: does any proved clause of E4 need it as a
premise (then the pin and its postulates must be declared), or is the coupling restated self-contained?
Verify U = 1 + (1 - C)T^2 + ST with T = on_1(v_3w_4 - v_4w_3), T^3 = -T, and the weight (1 +- c)/16, by your
own computation.
(22) E4, clause (iii) and (iv). With the unit I_4: the quarter-period phase flow of two mode numbers gives
(1 +- c)/16 on a rational flag; maps generated by bilinear elements keep <Pi_+ g P_0 g^{-1}>_0 <= 1/32. Check
one instance of each. Is the bound proved for every such map or computed on a sample? Is it clear which
clauses are over the rationals and which adjoin the unit, in the conventions' terms?
(23) E4, the caveat. The entity's Reading is said to state that the element read is pure interference between
the two recorded branches, so hypothesis (M) is in tension with the recording premise (one-relation.recorded-
sectors-superselected-premise@1) in the recording limit. Is that caveat present at the levels where the
verdict is stated (one-liner or technical), or only in the Reading? Should it be in the one-liner?
(24) E4 says hypothesis (QF) of 15 December ("only maps that send flags to flags occur before a record")
contradicts the stored model of a record. Is that a proved statement about the stored model coupling, and is
it worded as a statement about a model coupling "written by hand" and not about a stored premise?
(25) Bravyi and Kitaev (arXiv:quant-ph/0003137): E4 says read in session through a summarising reader, E3 says
from memory. Are the statements attributed to the paper accurate as far as you can tell, marked as prior art,
and used nowhere as a premise?

All four.
(26) House style: no em dashes; none of "honest", "honestly", "load-bearing", "clever"; no agent, run or
method names, no "kill condition" and no labels K1.1 to K3.5 or I1 to I3 in store text; macros only from
store/notation.yaml; title at most 90 characters; sentence-case headings; Q(v) for the square of a vector.
(27) Credit and provenance fields as RUN.md requires; no `assumes` edge; status proved only where every clause
labelled proved has a complete proof; hypotheses named in the formal statement and in the title or one-liner.
(28) Nothing in any of the four may depend on one of the 21 open decisions being taken either way; a sentence
that anticipates a decision (for instance on the reading of the recording premise, or on the conventions for
the units of the two helicities) must be worded as a finding and listed as a decision, not as a convention.
