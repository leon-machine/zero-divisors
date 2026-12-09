# Referee brief, run 2026-12-09-promising

LAB = /home/claude/zero-divisors (branch run/2026-12-09-promising). Read colony/BRIEF.md (role: referee) and the
sections "Imports", "How results are filed", "Language rules" and "Standards" of this run's RUN.md, and
store/conventions.md ("Where the unit stands"). You are blind: do NOT read colony/runs/2026-12-09-promising/
findings/ or work/ (exception for RU below). Read the store directly (store/claims/<id>/), the entities under
review and what they cite.

For each DERIVED entity: check every proof step and every pin at its version; past cone (no postulate unless
named as a hypothesis); run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and
break it with two targeted perturbations of your own (copy check.py to verify/<your-name>/); recompute one key
number or identity your own way in exact arithmetic; hunt hidden hypotheses, overclaiming at any level (title,
one-liner, lay, technical, formal), labels stronger than the text, standard results presented as new, units
(a massive Dirac field's unit is right I sigma_3; left I_4 reverses the mass).
For each IMPORTED entity: open the source yourself (WebFetch the arXiv abstract or full text) and check the
stored statement says what the source says, in its scope and hypotheses, at the cited theorem number, and that
the GA restatement does not strengthen it. Stronger than the source: OVERSTATED; not confirmable: UNCLEAR.
Verdicts per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR. Say where entities duplicate or contradict
each other. Write colony/runs/2026-12-09-promising/verify/<your-name>.md. No store edits, no git state changes,
no spawning, no full-store check, no killing processes. Reply in at most 15 lines: verdict per entity.

## RH (lock 0): the horizon state
- synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons
- synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state
- import: synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard (Gerard,
  arXiv:1608.06739, Thm 7.5, Prop 7.4)
Points: (1) Double wedge: is the family of pure stationary doubly-KMS states larger than the stated sign
epsilon (a unit phase z in the cross block; the whole commutant of the wedge generator)? Is the uniqueness
clause ("null vacuum on either horizon iff beta = 8 pi M and one sign") stated against the full family? Is the
cross-block unit the right unit I sigma_3 for m > 0? (2) It realises the carrier clauses of (H_E), not (Had-K):
is that said at every level, and is the residue (HHI-D) (Hadamard property near the bifurcation sphere) named,
not implied? (3) De Sitter: check the dilation-gauge claim that the static flow acts on the generator field as
the carrier boost with kappa = H exactly; the isometric flux trace "for every Dirac state of any mass"; that
existence for m > 0 is conditional (spinor Bunch-Davies not imported); what remains of
synthesis.premise-univalence-outside-the-edge-premise. (4) Pins at versions another part of this run may raise
(r-on-the-eternal-hole@1, hadamard-scaling-limit-premise@8, bulk-hadamard-states-restrict@5,
imported-dimock@3): note them only.

## RU (lock 1): the unit audit (op.massive-dirac-unit-audit)
- synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (derived, in the store)
- nine drafted corrections (exception to blindness: read only these folders and diff each against
  store/claims/<id>/): colony/runs/2026-12-09-promising/work/UA/patches/* (4) and work/UB/patches/* (5)
- the classification tables only (the rows, not the reasoning around them) in findings/attack-UA.md and
  findings/attack-UB.md: 243 candidates sorted (a) restate, (b) no change, (c) unclear.
Points: (1) Recompute clauses (i)-(iii) of the two-units entity by your own GA computation. (2) For each patch:
is the restatement right, does the stored conclusion survive, are version, credit and amendments correct, do
added pins come with premise() calls in check.py (layer 4 flags a pin without one)? (3) The instantaneous-vacuum
patch: the old text called the two-level unit "the restriction of I_4", false for M != 0; check the replacement
Pauli triple over the right unit and that M_1^2/(16k^4) and the jump law stand. (4) Spot-check at least 15 rows
marked (b) across both halves, including every result on masses and mixing, the matter flag and the descent
spectrum: is I_4 really only on numbers of matrices, kernels, slot modules or at m = 0? (5) Any (b) that should be
(a), any stored conclusion that fails with the right unit.

## RK (lock 0): gauge fields
- synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms
- synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields
Points: (1) Self-energy: recompute the transverse coefficients (gauge loop -19/12, +11/6; ghost -1/12, -1/6;
sum -5/3 C; Dirac +4/3 T) and the three-point logs; two bookkeeping errors were fixed during drafting (an
overall 1/2 on the quartic-cubic term, the cyclic order of line momenta in the Dirac triangle): recheck both.
(2) Is "proved" justified where the three-point averages are evaluated at one su(2) configuration and the
general case is argued from uniqueness and colour? (3) Are Hypotheses (R) and (Sh) named at every level, and the
scope (vector-coupled one-mass Dirac loop, unbroken directions) stated? (4) Is the running coefficient
-11/3 C + 4/3 T presented as new or as agreement with stored background-gauge weights? (5) Chiral couplings:
the divergence identity, the necessity direction (points over span{1, I_5}), the counts 8 and 9 from the stored
charges, the -8 a^2 m^2 (k.w)/(DD') defect; prior art Duetsch-Scharf named and not presented as new.

## RW (lock 1): walls
- synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress
- synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion
- synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line
Points: (1) Residue: the exponents (-1/2, 1/2, 1/2) for every M, q, Lambda, the uniqueness of the Maxwell-stress
solution (sum p = 1/2, sum p^2 = 3/4, 8 pi rho s^2 = 1/4), static gauge only: said? (2) Killing-bounded module:
the principle is a definition made in the entity; is anything implied about its adoption or about
sheaf.tameness v2? Against sheaf.tameness v2 as stored, the counting function l^2 at a charged centre has zero
differential there while r at the neutral centre does not: does the entity claim the two centres are treated
alike, and is the charged centre then a tame wall in the stored sense? Check det h = l^2 + 2 eps mu nu beta^2 and
the signature claims. (3) Rung count: the proof extends the stored Stiefel-connectivity Fact beyond its literal
wording (proof paragraph S2): is the extension valid or does it need the Fact widened? Is the L^5(4) lower
bound's condition on the spin class named at every level? Recompute one stable relation (R^6 + 2L = R^2 + 6L on
L^5(4)) by your own route. Is "k = 4 on every side with p <= 4" correctly scoped?
