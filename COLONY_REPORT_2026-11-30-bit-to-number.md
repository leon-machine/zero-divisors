# Report, runs 2026-11-30-integral-twists and 2026-11-30-bit-to-number

Request (Leon, 30 November 2026): look at the whole graph and all the open problems for ideas from number
theory, geometric algebra and the chain from the bit to geometry to number; report the most promising
cross-links before working on anything. The survey gave five ranked ideas. He said "do 1 first" and then "do
the rest as well". This report covers both runs; they share one branch and one pull request.

Outcome in one paragraph. Four results, each reviewed blind and accepted after fixes. No open problem moved
on its question. Every result is classical in substance or an exact enumeration; what each adds is a proof
inside the store where the store had a number, a comparison or nothing, and four leads of the survey are
closed as coincidences of number. Two of the survey's own claims were wrong or already stored and were
corrected on the way (below).

Method: one author per target (Claude Fable 5.2), kill conditions registered in each RUN.md and findings file
before computing; one blind referee per entity (Claude Opus 5.5), each recomputing the exact claims with code
of its own; one fix round; one blind second pass (Claude Opus 5.5) over all four entities and what the fix
rounds added, its small fixes applied centrally. Two server restarts stopped authors mid-work; each was
resumed from its saved files, except the author of the Sugawara entity, whose fix round was done by a second
author from the files and the referee's report.

First-pass verdicts: four SOUND WITH FIXES. Second pass: three ACCEPT WITH SMALL FIXES, one ACCEPT; nothing
returned to an author.

## What was established

### 1. synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third
(survey idea 1; bears on op.residue-killing-weights, which has not moved). Transport-absent.
- proved, given the stored theta import and nothing else: the partition function of the twist-one-third
  array at its self-dual window, cubed, is 1 + sqrt2; the entropy there is (1/3) ln(1 + sqrt2). The
  degree-three theta identity it needs is proved inside the entity by a rotor of order six acting on a
  lattice. The number is classical (Weber's value at the square root of -6; Ramanujan's class invariant
  g_6); the referee confirmed it by that classical route in exact arithmetic.
- proved: any duality r -> c/r of an array forces c = -12 B_2(delta), so the stored ground conic is the
  locus of possible self-dual windows (not in the parent result).
- proved: ln(1 + sqrt2) and ln 2 are independent over the rationals, so no content including a
  twist-one-third array (each at its own self-dual ratio, at the Hawking temperature) carries a rational
  number of bits. With the area law this excludes the third slope for every grouping; without it, only on
  the hypothesis that a unit carries whole bits, which is not stored and is entropy matching in other words.
- the classification "the passing twists are those with integer R + reverse(R) and positive duality
  constant": the "if" direction is proved; the "only if" is the stored uniqueness theorem plus inspection.
  The referee's caution is recorded in the entity: it is an agreement of two three-element lists under a
  definition chosen afterwards. That the foundation's integers select the twists is a Reading; no premise
  requires it (kill condition K4 fired).
- corrections to the survey: the self-duality of the three arrays was already stored in the parent result;
  the count unit is not derived (K3 fired).

### 2. synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels
(survey ideas 2 and 4; bears on op.qft-non-abelian-gauge-fields and op.qft-structural-inputs, neither
moved). Clauses (i)-(ii) transport-absent, (iii)-(v) transport-convenient; the build marks the entity
essential through its premises, which the extraction note explains.
- proved: for an invariant symmetric current tensor, the stored window remainder vanishes exactly when the
  bracket on dual channels, currents and channels is a Lie bracket; the Sugawara coefficients are then the
  Killing form's and the number current cannot be omitted. Both directions, checked by the referee on
  families not in the entity.
- proved and computed: for the sixteen channels the bracket is the scalar part plus one third of the
  bivector part; its Jacobi identity is the stored relation A_so(10) = -3 A_N; the algebra has dimension 78,
  72 roots of one length and the E_6 diagram. The check now runs the Jacobi identity on all 76076 triples
  of a basis.
- computed: of the five algebras of the chain only so(10) with the number generator has an exact split;
  gl(16) and the sum over the six multiplets also have one.
- argued: this is the finite-window form of the Goddard-Nahm-Olive theorem (paper not read).
- the algebra is a record of a cancellation, not a symmetry of the window; nothing is claimed about
  generations.
- closed as coincidences of number (kill condition KG3 fired for all three): the centre of order three of
  that algebra (its generator is the exponential of the fermion number, the identity on every window); the
  cyclic turn of the families' S_3 (it permutes separate composites); the third-turn of the unit bivectors
  of Cl(3,0) (it acts through the number operator, never as the scalar). The "two thirds of a turn per
  generation" arithmetic is already in the stored recurrence result, and its eighth-root part matches the
  mod-8 clock in modulus only (KG4 fired).

### 3. synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there
(survey idea 3; bears on op.positivity-of-values, not moved). Transport-absent.
- proved, with complete enumerations redone by the referee with independent code: the atoms of two modes
  with coefficients in Z[1/2] are exactly 24 (4 on one mode, infinitely many from three modes on); the
  stored eighteen contextual atoms are among them; there are 140 dyadic projectors and 1152 dyadic
  orthogonal matrices; over all 2,364,736 dyadic configurations of settings no dyadic atom exceeds the
  value 2 of the stored CHSH element.
- proved: over Z[1/2] three notions that coincide over Q separate, each strictly inside the next: mixtures
  of dyadic atoms with dyadic weights (value at most 2), states of (P) with dyadic values (every dyadic
  value of square below 8), non-negative additive weights on dyadic projectors (value 4, excluded by an
  atom with denominator 3). The first-pass referee found the notions were defined over different rings and
  one threshold was wrong at the boundary; corrected.
- proved: with one spectator mode a dyadic atom has value 9/4 and such atoms approach 2 sqrt2; no linear
  extension of the functional of value 4 to three modes is non-negative on the dyadic atoms there (verified
  completely in the second pass).
- corrections to the survey: "the switch-only world is Bell-local" is false as stated; the bound 2 is a
  property of the atoms of the two-mode algebra only (kill condition KR2 fired in the spectator form), and
  "one prime 1 mod 4 is enough" holds for the stored sector only (outside it the prime 3 suffices).
- what it gives op.positivity-of-values: a constraint on routes (a two-mode derivation of the bound from
  records on projectors must use projectors with an odd prime in the denominator), not progress.

### 4. synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring
(survey idea 5; bears on no open problem). Transport-absent. Classical structure theory restated; the
one-liner says so.
- proved: a code on which the stored form of blade squares vanishes is exactly a product-closed set of
  commuting blades of square one; with one half it gives orthogonal idempotents; the stored Gauss sum is
  the size of the code times the Gauss sum on the quotient, which fixes the dimension of a maximal code in
  every signature; the corner of such an idempotent is Cl(0,d), d = 0, 1, 2, so Cl_R(p,q) is a matrix
  algebra over it over every ring containing one half: the mod-8 clock at Z[1/2], with no use of the real
  classification or of periodicity.
- proved: primitive exactly when maximal over subrings of ordered fields (false over finite fields: twelve
  nontrivial idempotents of Cl(0,2) over Z/3); a half-dimensional code of even blades exists exactly at
  clock position zero; the extended Hamming code exhibited in Cl(8,0).
- the two edges it adds to the store: it derives what the stored Born-weights result computed for eight
  signatures, and what the stored blade-square result read off by comparison with the real classification.
- kept out of the entity (kill conditions KC2, KC3 fired): Construction A, theta series and MacWilliams'
  identity are textbook and are written up in findings/attack-C.md as a chain for the primer; there is no
  stored correspondence for sixteen components or twenty-four arrays (in the stored recurrence the whole
  24 is the eta function's).

## Links found in review, not filed
- The 24 dyadic atoms of two modes (entity 3) are exactly the idempotents of the six maximal codes of
  Cl(2,2) (entity 4). Neither entity states it; a one-line link for the maintainer.
- 1 + sqrt2 appears in entity 1 and in the stored Pell records of the CHSH values; no map between the two
  was found, and entity 1 says so.

## Decisions for Leon
Decided on 30 November 2026: D1, all four entities kept; D2, the parent result amended to version 3 (clause (iii)
keeps its enclosures and names the closed forms, a new Remark 3 cites the later result with no edge, one check
function gains three lines); D5, the chain and the table of rings go into the companion note T0a, where the
primer's section on the bit now lives. D3, D4 and the link of the 24 atoms remain open.

D1. Keep or drop each entity, given that all four are classical in substance. Recommended: keep 1 (it
    replaces a stored interval by a closed form and narrows the slope freedom conditionally) and 4 (it
    proves two things the store only computed or compared); 2 and 3 are sound and exact but optional.
D2. Entity 1: amend the parent result's clause (iii) and one-liner to the closed form (a stored entity:
    yours to approve); whether the hypothesis "a unit carries whole bits" is named anywhere in the store.
D3. Entity 2: import the Goddard-Nahm-Olive theorem as a Fact, or leave it as prior art (recommended: leave).
D4. Entity 4: add a founded_on edge to F3; re-point the stored Born-weights clause (i) and blade-square
    clause (iv) to it.
D5. The primer: whether the chain in findings/attack-C.md (bit, sign form, codes, Gauss sum, clock, Hamming
    code, lattices, theta series) and the ladder table of entity 3's Reading go into the section on the bit.
D6. The link between entities 3 and 4 (24 atoms as the idempotents of six maximal codes): add as a clause to
    one of them, or leave.

## Maintainer edits on the branch
- store/open_problems.yaml: a dated paragraph on op.residue-killing-weights, op.positivity-of-values,
  op.qft-non-abelian-gauge-fields and op.qft-structural-inputs, and the three entities that name a problem
  added to its list. No status changed, no attack item changed.
- No postulate, imported Fact or assumes edge was created; no stored entity was edited.

## Literature
Read through fetches (abstracts or bodies, as each extraction note says): Ablamowicz arXiv:1610.03583;
Calderbank, Rains, Shor and Sloane quant-ph/9605005; Nebe, Quebbemann, Rains and Sloane math/0311289;
Dymarsky and Shapere arXiv:2009.01244; Waegell and Aravind arXiv:1103.6058; Amy, Glaudell and Ross
(abstract); Okay, Chung and Ipek (abstract); Park and Shin hep-th/9703096; Corrigan and Goddard
arXiv:2009.05849; MathWorld pages on singular values (by the referee). One author reported that a fetch of
an arXiv page was refused by the session's permission system and that it then read the same paper through
the ar5iv copy; nothing rests on that paper beyond a prior-art citation. From memory, not read: Weber;
Schlafli; Goddard, Nahm and Olive; Peres 1991; Lubotzky, Phillips and Sarnak; Gleason; MacWilliams and
Sloane; Conway and Sloane; Lounesto; and the others each findings file lists. None is a premise.

## Gates
After the last edit, in the workspace (never rerun on Leon's machine):
- tp.lint on each of the four entities: 0 errors, 0 warnings.
- tp.checkone: 7, 5, 6 and 5 check functions pass (twists, Sugawara, dyadic atoms, codes).
- tp.mutants: exit 0 and no W413 on each, run after the last change to each check.py.
- Store layers 1, 2, 3, 5: 0 errors and the same 3 warnings as main (baseline-layers1235.log against
  final-layers1235.log).
- 468 unit tests pass (1 skipped).
- The full layer-4 run is left to CI.
Tokens: about 2.8M in all (authors about 1.85M, the five referee passes about 0.9M).
