# Referee brief, run 2026-12-13-tt-top-down

LAB = /home/claude/zero-divisors (branch run/2026-12-13-tt-top-down). Read colony/BRIEF.md (role: referee) and the
sections "Request", "The three clauses of the build", "Kill conditions", "Imports", "How results are filed in
this run", "Language rules" and "Standards" of this run's RUN.md, and store/conventions.md (sections "The
imaginary units" and "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-13-tt-top-down/findings/ or work/. Read the store directly (store/claims/<id>/): the
entities under review and what they cite.

For each entity: check every proof step and every pin at its version; past cone with the cone tool at
`limit` 5000 (its default limit truncates, so a default-limit cone is not a check): no postulate unless named
as a hypothesis, and Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions) in no cone; run
the check (`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with two targeted
perturbations of your own (copy check.py to verify/<your-name>/ and run it there with colony/runcheck.py);
recompute one key number or identity your own way in exact arithmetic (lib/GA.py, Fractions); hunt hidden
hypotheses, overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the
text, standard results presented as new, literature used as a premise without being a stored Fact, and any
sentence that says or implies that (TT) is DERIVED where the text only reduces it.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the
true weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other. Write colony/runs/2026-12-13-tt-top-down/verify/R1.md. No store edits, no
git state changes, no spawning, no full-store check, no killing processes. Reply in at most 20 lines: verdict
per entity with its fixes, and one overall sentence on whether the run's verdict "reduced, not derived" is the
right one.

## Entities
1. synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum
2. synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
3. synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source

## Points to settle
(1) Entity 1, the field equation. Is the first-order equation of the free curvature derived from the stored
definition (obj.synthesis.gtg-flat-spacetime-gauge-fields and the stored R_k[h](B) = -(1/2) k ^ h(B . k)), or
assumed? Is "commutes with I_4, symmetric, trace-free" proved for every free first-order solution or only at
sampled momenta? Recompute the polynomial count at one degree n by your own exact rank computation and compare
with (n+1)(n+5); say plainly whether the match with the attachment's multiplicities is proved, computed for
n <= 3 only, or an identification that still rests on the imported Penrose transform.
(2) Entity 1, the bijection N_k -> mode line and the stabiliser: twice the angle under a rotation of m_1, m_2;
null rotations acting by displacements. Proved for every null k or computed at instances? Check one rational
null k of your own choosing that is not in the check.
(3) Entity 1: "no content beyond helicities +2 and -2" for the free first-order solutions modulo displacements.
Does it follow from the stored kernel clause (i), and is the passage from the kernel at each k to the space of
solutions stated with its hypotheses (which class of solutions: plane waves, polynomials, tempered)?
(4) Entity 2 is the run's verdict. Is every hypothesis named in the formal statement and in the one-liner? Is
the new hypothesis (states of positive norm on the free curvature, or however it is worded) compared with (TT)
clause by clause, and is the comparison right: which clauses of (TT) become theorems (commutator, one mode per
null momentum, both helicities, the polynomial representation, uniqueness of the form up to a constant), and
which are still assumed (that the free part has states at all; positivity; a cyclic annihilated vector;
locality and covariance)? Does it claim "equal strength", "weaker" or "stronger", and is that claim correct?
A strictly stronger hypothesis that implies (TT) is a reformulation, not a reduction in strength: the text
must say what is gained (which choices are no longer free) without saying the premise got weaker if it did not.
(5) Entity 2: where does positivity come from? Clause (iv) of the stored first-order theorem is a positive
residue of a classical bilinear. Does the entity use it as a norm of states? If so, is the step proved, or does
it need a self-adjoint generator or an energy hypothesis that should be named?
(6) Entity 2: uniqueness of the invariant positive form "up to one constant". Proved on the mode line at each k
from the stabiliser, or cited from a theorem about irreducible modules that is not stored?
(7) Entity 3, the degree-d identity P(grad)(1/Q) = (-2)^d d! H_P / Q^(d+1) with H_P the harmonic part of P.
Check the proof and recompute it at one degree with a polynomial of your own (not one in the check). Is
"zero only if P vanishes on the cone" right as stated (harmonic part against restriction to the cone)? Does
the conclusion "locality fixes the bracket at every degree" follow, and with which hypotheses (the imported
two-point function, the two-part form of the field, the weights)?
(8) Entity 3, the soft-source clause at rank three: is the pole form a named hypothesis; is the forced
vanishing of the couplings proved from it; is the exception stated (the momenta at which the rank drops)? Is
anything in it the known low-energy theorem cited from memory and presented as new? It must be labelled as
standard physics rederived (transport-absent) if so.
(9) Entity 3, the sign of the form: the claim that locality cannot supply positivity because the common sign of
the two weights drops out, and that the stored theorem's "c > 0" is a ratio. Check it against
synthesis.locality-of-the-attached-free-fields-fixes-their-statistics at its stored version: is this a
correction of that entity (then it is a decision for the maintainer, and entity 3 must not contradict a proved
stored clause without saying so), or only a clarification?
(10) Across the three: duplicates (the degree-4 polarisation sum appears in entities 2 and 3?), contradictions,
pins of each other at the right version, and whether entities 1 and 2 should be one.
(11) Language: real geometric algebra throughout, unit I_4, no bare imaginary unit, no two-spinor indices
outside a labelled parenthetical, Gauge Theory Gravity wording (never "curved spacetime"), no em dashes, none
of the words "honest", "honestly", "load-bearing", no agent, run or method names in store text, titles at most
90 characters, transport-essential / convenient / absent stated.
